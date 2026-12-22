"""The real-world shot: a runner's legs on a track, cropped close."""
from functools import lru_cache
from art import *

GROUND=482; L1,L2=186,180
SKIN=np.array([(132,70,66),(172,102,86),(206,136,108),(232,170,136),(248,200,168),(255,222,194)],np.uint8)
SHORT=np.array([(24,30,50),(34,44,68),(46,60,88),(62,80,110),(84,104,134),(104,126,154)],np.uint8)
SOCK=np.array([(150,150,158),(182,180,184),(208,206,204),(230,228,222),(244,242,234),(252,250,244)],np.uint8)
SHIRT=np.array([(20,70,86),(28,94,108),(38,120,130),(56,148,152),(86,176,172),(120,200,192)],np.uint8)
OL=(62,26,40)
def dim(r): return (r*np.array([.70,.66,.74])).astype(np.uint8)

# ---------------------------------------------------------------- background (periodic, scrolls)
def _wrapdisk(a,x,y,rx,ry,col,**kw):
    for dx in (-a.shape[1],0,a.shape[1]): disk(a,x+dx,y,rx,ry,col,**kw)
@lru_cache(None)
def layers():
    rng=np.random.RandomState(3)
    yy,xx=np.mgrid[0:H,0:W]
    sky=np.zeros((H,W,3),np.uint8)
    cols=np.array([(92,184,196),(112,198,202),(138,212,208),(166,226,214),(194,236,224),(222,246,234)],np.uint8)
    sky[:]=cols[np.clip(np.round(yy/340*5+bayer(xx,yy)*.8),0,5).astype(int)]
    def layer():
        return np.zeros((H,W,3),np.uint8)
    cl=layer()
    for cx,cy,s in ((48,150,1.0),(268,96,.8),(322,214,.55),(150,54,.5)):
        for dx,dy,r in ((-20,4,13),(-4,-4,18),(16,0,15),(32,6,10),(2,8,20)): _wrapdisk(cl,cx+dx*s,cy+dy*s,r*s*1.2,r*s*.8,(208,234,230))
        for dx,dy,r in ((-20,2,12),(-4,-7,17),(16,-3,14),(30,4,9)): _wrapdisk(cl,cx+dx*s,cy+dy*s,r*s*1.2,r*s*.75,(248,251,242))
    mt=layer()
    X4=(np.arange(W)//3)*3
    h1=292-34*np.abs(np.sin(X4*np.pi/180+.4))-14*np.abs(np.sin(X4*np.pi/60+1.1))
    h2=322-26*np.abs(np.sin(X4*np.pi/120+2.0))-9*np.abs(np.sin(X4*np.pi/45))
    mt[(yy>=h1[None,:])]=(132,182,174); mt[(yy>=h1[None,:]+3)&(bayer(xx,yy)>.25)&(yy<h1[None,:]+22)]=(150,196,186)
    mt[(yy>=h2[None,:])]=(88,146,128); mt[(yy>=h2[None,:])&(yy<h2[None,:]+3)]=(112,168,142)
    tr=layer()
    for i in range(34):
        x=i*W/34+rng.uniform(-5,5); y=342+rng.uniform(-9,9); r=rng.uniform(13,23)
        _wrapdisk(tr,x,y,r,r*.92,(44,98,64),ol=(28,66,52))
        _wrapdisk(tr,x+2,y-3,r*.78,r*.7,(68,132,68)); _wrapdisk(tr,x+4,y-7,r*.5,r*.42,(104,166,76))
        for _ in range(9):
            px=int(x+rng.uniform(-r*.5,r*.7))%W; py=int(y-rng.uniform(0,r*.8)); tr[py:py+2,px:px+2]=(150,198,88)
    gr=layer()
    gr[356:384]=(86,148,68); gr[356:359]=(122,180,78); gr[381:384]=(52,100,56)
    for _ in range(260):
        x=rng.randint(0,W); y=rng.randint(358,380); gr[y:y+3,x]=(118,176,76) if rng.rand()>.5 else (62,118,60)
    for _ in range(16):
        x=rng.randint(2,W-2); y=rng.randint(360,378); gr[y:y+2,x:x+2]=(246,238,190)
    tk=layer()
    tk[384:]=(166,76,62)
    n=rng.rand(H,W); tm=yy>=384
    tk[tm&(n<.09)]=(142,60,54); tk[tm&(n>.92)]=(190,98,76); tk[tm&(n>.988)]=(214,132,100)
    tk[384:387]=(222,212,196)
    for y,t in ((414,3),(500,5),(590,8)):
        tk[y:y+t]=(232,224,206); tk[y+t:y+t+1]=(128,52,50)
    m=lambda a: a.any(2)
    return sky,[(cl,m(cl),.06),(mt,m(mt),.16),(tr,m(tr),.42),(gr,m(gr),.75),(tk,m(tk),1.0)]
def background(off):
    sky,ls=layers(); a=sky.copy()
    for img,mask,speed in ls:
        s=int(round(off*speed))%W
        r=np.roll(img,-s,axis=1); mm=np.roll(mask,-s,axis=1); a[mm]=r[mm]
    return a

# ---------------------------------------------------------------- limbs
def ik(hip,ankle):
    d=np.subtract(ankle,hip); D=float(np.hypot(*d)) or 1; u=d/D; D=min(D,L1+L2-1)
    a=(L1**2-L2**2+D*D)/(2*D); h=math.sqrt(max(L1**2-a*a,0))
    knee=np.array(hip)+u*a+np.array([u[1],-u[0]])*h
    return knee,np.array(hip)+u*D
import math
def limb(a,p0,p1,uf,f,ub,b,ramp_,knot=0.,urange=(0,1),define=False,fold=False,mask=None):
    """shaded tapered limb. With `mask` given it is added to that union and not outlined."""
    p0=np.array(p0,float); d=np.array(p1,float)-p0; L=float(np.hypot(*d)); d/=L; n=np.array([d[1],-d[0]])
    def smooth(u,xp,fp): return sum(np.interp(np.asarray(u)+o,xp,fp) for o in (-.06,-.03,0,.03,.06))/5
    def front(u): return smooth(u,uf,f)
    def back(u): return smooth(u,ub,b)+knot*(12*np.exp(-((u-.30)/.13)**2)-5*np.exp(-((u-.57)/.13)**2))
    us=np.linspace(urange[0],urange[1],48)
    pts=[p0+d*L*u+n*front(u) for u in us]+[p0+d*L*u-n*back(u) for u in us[::-1]]
    m=poly_mask(H,W,pts)
    ys,xs=np.nonzero(m)
    if not len(ys): return
    rx=xs-p0[0]; ry=ys-p0[1]
    u=np.clip((rx*d[0]+ry*d[1])/L,0,1); o=rx*n[0]+ry*n[1]
    c=np.clip((o+back(u))/np.maximum(front(u)+back(u),1),0,1)
    lum=np.interp(c,[0,.08,.3,.55,.8,.93,1],[.12,.3,.55,.72,.93,.9,.6])
    if define:
        lum-=.22*np.exp(-((c-.46-.22*np.clip(u-.2,0,1))/.04)**2)*((u>.12)&(u<.56))
        lum-=.14*np.exp(-((c-.30)/.035)**2)*((u>.55)&(u<.95))
    if knot>0:
        r=np.hypot((u-.29)*L,o+back(.29)*.55)
        lum+=knot*(.34*np.exp(-(r/11.)**2)-.36*np.exp(-((r-23)/6.)**2))
    if fold: lum-=.10*(np.sin(u*17+c*4)>.9)
    lv=np.clip(np.round(lum*(len(ramp_)-1)+bayer(xs,ys)*.8),0,len(ramp_)-1).astype(int)
    if mask is None: a[grow(m)&~m]=OL
    else: mask|=m
    a[ys,xs]=ramp_[lv]
    if knot>.3:                                     # taut skin streaks over the knot
        for du,ln in ((.19,18),(.29,26),(.40,17)):
            q=p0+d*L*du-n*(back(du)-12)
            stroke(a,np.array([q+d*s+n*.25*s for s in np.arange(-ln/2,ln/2,.6)]),0,tuple(int(v) for v in ramp_[1]))
def rot(pts,ang,o):
    c,s=math.cos(ang),math.sin(ang)
    return [(o[0]+1.32*(x*c-y*s),o[1]+1.32*(x*s+y*c)) for x,y in pts]
def shoe(a,ankle,ang,far=False):
    k=(lambda c:tuple(int(v*.7) for v in c)) if far else (lambda c:c)
    shape(a,rot([(-20,12),(-19,23),(-12,27),(38,27),(50,21),(47,15),(20,16)],ang,ankle),k((44,44,58)),OL)
    shape(a,rot([(-20,12),(-19,20),(40,21),(48,17),(46,14)],ang,ankle),k((246,240,228)))
    shape(a,rot([(-20,13),(-19,-4),(-8,-10),(8,-8),(20,2),(36,6),(46,11),(47,16),(10,17)],ang,ankle),k((228,226,220)),OL)
    shape(a,rot([(-20,13),(-19,6),(10,11),(44,13),(47,16),(10,17)],ang,ankle),k((208,206,206)))
    shape(a,rot([(-17,-2),(-10,-7),(-4,2),(-8,14),(-18,13)],ang,ankle),k((190,190,196)))
    shape(a,rot([(-6,13),(10,3),(17,4),(30,14),(22,15),(13,9),(4,14)],ang,ankle),k((228,96,70)))
    shape(a,rot([(-9,-9),(8,-8),(14,-3),(2,-3),(-8,-5)],ang,ankle),k((88,88,104)),OL)
    for x in (6,12,18):
        p=rot([(x,-4+x*.4),(x+7,-1+x*.28)],ang,ankle); stroke(a,spline(p),0,k((110,110,126)))
UF,F=[0,.08,.3,.6,.9,1],[25,23,20,16,13,13]
UB,B_=[0,.08,.18,.30,.44,.6,.8,1],[21,27,37,44,36,21,13,13]
def leg(a,hip,ankle,ang,knot=0.,far=False,pelvis=None):
    knee,ankle=ik(hip,ankle)
    sk,sh,so=(dim(SKIN),dim(SHORT),dim(SOCK)) if far else (SKIN,SHORT,SOCK)
    lay=np.zeros_like(a); m=np.zeros(a.shape[:2],bool)
    limb(lay,hip,knee,[0,.5,.86,1],[44,35,26,24],[0,.5,.86,1],[44,36,24,23],sk,mask=m)
    yy,xx=np.mgrid[0:H,0:W]; kd=((xx-knee[0])**2+(yy-knee[1])**2<=23**2)&~m
    lay[kd]=sk[3]; m|=kd
    limb(lay,knee,ankle,UF,F,UB,B_,sk,knot=knot,define=True,mask=m)
    a[grow(m)&~m]=OL; a[m]=lay[m]
    disk(a,knee[0]+9,knee[1]-3,7,11,tuple(int(v) for v in sk[4]))
    disk(a,knee[0]+10,knee[1]-5,3,5,tuple(int(v) for v in sk[5]))
    shoe(a,ankle,ang,far)
    limb(a,knee,ankle,UF,F,UB,B_,so,urange=(.80,1))
    k2=lambda u: tuple(np.add(knee,np.subtract(ankle,knee)*u))
    stroke(a,spline([tuple(np.add(k2(.83),(-13,0))),tuple(np.add(k2(.83),(13,0)))]),1,(96,104,130))
    lay=np.zeros_like(a); m=np.zeros(a.shape[:2],bool)
    limb(lay,hip,knee,[0,.3,.66,1],[47,44,40,25],[0,.3,.66,1],[47,45,42,25],sh,urange=(0,.60),fold=True,mask=m)
    if pelvis is not None:
        limb(lay,(pelvis[0],pelvis[1]-56),(pelvis[0]+4,pelvis[1]+36),[0,.5,.85,1],[41,48,45,32],[0,.45,.75,1],[42,56,54,34],sh,mask=m)
    a[grow(m)&~m]=OL; a[m]=lay[m]
    t2=lambda u,o: (hip[0]+(knee[0]-hip[0])*u+o, hip[1]+(knee[1]-hip[1])*u)
    stroke(a,spline([t2(.02,14),t2(.3,16),t2(.56,15)]),1,(214,218,228) if not far else (130,136,160))
    return knee,ankle

def person(a,hip,near,far,ang_n,ang_f,knot,lean):
    """legs only, cropped at the waist like a close-up"""
    hx,hy=hip
    leg(a,(hx+12,hy-4),far,ang_f,far=True)
    knee,ank=leg(a,hip,near,ang_n,knot,pelvis=hip)
    limb(a,(hx+lean*110,-90),(hx+4,hy-40),[0,.55,.9,1],[48,40,45,43],[0,.55,.9,1],[52,42,47,45],SHIRT,fold=True)
    calf=knee+(ank-knee)*.29
    d=(ank-knee)/np.hypot(*(ank-knee)); return calf-np.array([d[1],-d[0]])*22

def runpose(p):
    """p: cycle position; returns ankle offset from hip-x and foot angle"""
    p%=1
    if p<.42:
        u=p/.42; return (74-164*u, GROUND-34-24*max(0,u-.65)/.35), max(0,u-.55)*1.4
    u=(p-.42)/.58
    lift=math.sin(math.pi*u)
    return (-90+164*ease(u), GROUND-34-24*(1-u)-96*lift), .63*(1-u)+.8*lift*(1-u)-.12*u
HX=176
def jog_args(p):
    (nx,ny),an=runpose(p); (fx,fy),af=runpose(p+.5)
    hy=100+8*abs(math.sin(2*math.pi*p))
    return dict(hip=(HX,hy),near=(HX+nx,ny),far=(HX+fx,fy),ang_n=an,ang_f=af,knot=0.,lean=.16)
CRAMP_POSE=dict(hip=(HX,108),near=(HX-54,GROUND-68),far=(HX+44,GROUND-34),ang_n=.95,ang_f=0.,knot=1.,lean=.24)
STRETCH_POSE=dict(hip=(HX+10,152),near=(HX-136,GROUND-34),far=(HX+104,GROUND-34),ang_n=0.,ang_f=0.,knot=0.,lean=.22)
def blend(a,b,k):
    f=lambda x,y: tuple(lerp(p,q,k) for p,q in zip(x,y)) if isinstance(x,tuple) else lerp(x,y,k)
    return {key:f(a[key],b[key]) for key in a}

def scene(off,pose,shake=(0,0),sweat=0.,t=0.,dust=None):
    a=background(off)
    for x,r in ((pose['near'][0]-10,70),(pose['far'][0],52)):
        disk(a,x+10,GROUND+5,r,7,(96,40,44),al=.55)
    pz=dict(pose)
    pz['near']=(pose['near'][0]+shake[0],pose['near'][1]+shake[1]); pz['hip']=(pose['hip'][0],pose['hip'][1]+shake[1]*.5)
    calf=person(a,**pz)
    if dust is not None:
        for i in range(7):
            u=(dust+i/7)%1
            disk(a,pz['near'][0]-26-u*74-i*3,GROUND-3-u*18-(i%3)*3,5*(1-u)+1,4*(1-u)+1,(214,170,140),al=.7*(1-u))
    if sweat>0:
        for i in range(9):
            u=(t*1.4+i*.37)%1; ang=-2.6+i*.55
            x=calf[0]+math.cos(ang)*(44+u*56); y=calf[1]+math.sin(ang)*(44+u*48)+u*u*30
            if u<.8*sweat:
                disk(a,x,y,3,4,(196,236,250),ol=(44,104,140))
        for i,(dx,dy) in enumerate(((-72,-34),(-80,8),(-64,50),(54,-52))):
            if int(t*12+i)%3:
                x,y=calf[0]+dx,calf[1]+dy; v=np.array([dx,dy])/np.hypot(dx,dy)
                stroke(a,np.array([(x+v[0]*s,y+v[1]*s) for s in np.arange(0,14,.6)]),1,(255,252,236),OL)
    return a,calf
def brackets(a,c,s,col=(255,250,232)):
    x,y=c
    for sx in (-1,1):
        for sy in (-1,1):
            cx,cy=x+sx*s,y+sy*s
            stroke(a,np.array([(cx-sx*i,cy) for i in np.arange(0,16,.6)]+[(cx,cy-sy*i) for i in np.arange(0,16,.6)]),1,col,OL)
