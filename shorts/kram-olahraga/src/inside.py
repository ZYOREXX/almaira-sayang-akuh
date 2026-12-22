"""Cross-section of the calf: skin to muscle to spinal cord, all drawn procedurally."""
from functools import lru_cache
from art import *

WH=1100
BG=(11,20,23)
X=np.arange(W)
SURF=232+2.2*np.sin(X/23)+1.2*np.sin(X/7.3)
BASEM=298+7*np.sin(X/12.5)+3*np.sin(X/33+1)
MT,MB,MID,NF=411,600,505.5,7
G=np.exp(-((X-180)/92.)**2)                       # where the knot forms

def _fascia(a,y0,y1):
    a[y0:y1]=(228,208,182); a[y0]=(150,104,100); a[y1-1]=(150,104,100)
    a[y0+2,::3]=(188,158,140); a[y0+4,1::4]=(188,158,140)
def _connective(a,y0,y1,rng):
    a[y0:y1]=(100,24,48)
    for i in range(int((y1-y0)*1.1)):
        x0=rng.randint(-30,350); yy=rng.randint(y0,y1); ph=rng.rand()*6; L=rng.randint(16,60)
        u=np.arange(L); pts=np.stack([x0+u,yy+2.5*np.sin(u/9+ph)],1)
        stroke(a[y0:y1],pts-[0,y0],0,[(132,40,66),(78,12,36),(152,56,80)][i%3])
    for _ in range((y1-y0)//5):
        x=rng.randint(0,W); yy=rng.randint(y0+4,max(y0+5,y1-4)); disk(a,x,yy,3,2.4,(214,160,86),ol=(120,50,50))

@lru_cache(None)
def world():
    rng=np.random.RandomState(7)
    a=np.zeros((WH,W,3),np.uint8); a[:]=BG
    for _ in range(170): a[rng.randint(0,222),rng.randint(0,W)]=(28,46,50)
    YY=np.arange(WH)[:,None]
    # ---- dermis
    derm=(YY>=SURF[None,:])&(YY<346); n=rng.rand(WH,W)
    a[derm]=(170,66,100); a[derm&(n<.10)]=(148,48,86); a[derm&(n>.93)]=(196,98,126)
    for i in range(80):
        x0=rng.randint(-20,350); y0=rng.randint(304,342); ph=rng.rand()*6; u=np.arange(rng.randint(14,40))
        stroke(a,np.stack([x0+u,y0+2.2*np.sin(u/6+ph)],1),0,(200,104,132) if i%3 else (138,38,76))
    for cx in range(22,360,42):                                     # capillary loops
        top=BASEM[cx]+8
        p=spline([(cx-9,347),(cx-8,top+10),(cx-4,top),(cx+3,top),(cx+7,top+10),(cx+9,347)])
        stroke(a,p,2,(132,18,40),(74,6,26)); stroke(a,p+[-1,-1],0,(196,58,70))
    for x,y in ((62,327),(196,333),(318,326)):                      # receptors
        disk(a,x,y,8,9,(226,190,150),ol=(110,48,60)); disk(a,x,y,5,6,(240,214,170)); disk(a,x+1,y+1,2.4,3,(176,36,52))
    nv=spline([(-4,341),(50,336),(110,343),(170,337),(232,344),(300,335),(364,340)])
    stroke(a,nv,1,(214,164,52),(112,70,20))
    for x in (38,128,214,286):
        y=nv[np.argmin(abs(nv[:,0]-x)),1]; disk(a,x,y,4,3.4,(246,206,84),ol=(130,84,24)); disk(a,x-1,y-1,1.4,1.2,(255,246,190))
    # ---- epidermis
    ep=np.zeros_like(a); ep[:]=(146,42,82)
    for row,y0 in enumerate(range(236,314,8)):
        for x0 in range(-4+5*(row%2),368,10):
            x=x0+rng.uniform(-1.2,1.2); y=y0+rng.uniform(-1,1); xi=int(clamp(x,0,W-1))
            d=clamp((y-SURF[xi])/(BASEM[xi]-SURF[xi]))
            col=mix((238,166,182),(214,108,140),d*2) if d<.5 else mix((214,108,140),(166,52,94),d*2-1)
            disk(ep,x,y,4.8,4.1,col,ol=mix(col,(70,6,40),.45))
            disk(ep,x+rng.uniform(-1,1),y+.5,1.6,1.5,mix(col,(96,10,60),.55))
            disk(ep,x-2,y-2,.9,.7,mix(col,(255,240,240),.55))
    em=(YY>=SURF[None,:])&(YY<BASEM[None,:]); a[em]=ep[em]
    stroke(a,np.stack([X,BASEM],1).astype(float).repeat(1,0),1,(240,208,192),(128,40,72))
    for row in range(3):                                            # flaky surface layer
        for x0 in range(-8+row*4,370,13):
            y=SURF[int(clamp(x0,0,W-1))]-3+row*3+rng.uniform(-1,1)
            col=[(232,190,144),(214,162,120),(192,136,102)][(row+x0//13)%3]
            disk(a,x0,y,8,1.7,col,ol=(116,66,58))
    # ---- artery (cells are animated on top)
    for y0,y1,c in ((346,349,(196,66,74)),(349,351,(122,16,34)),(351,369,(92,8,28)),(369,371,(122,16,34)),(371,373,(176,50,62))): a[y0:y1]=c
    for x in range(0,W,9): a[347,x:x+4]=(236,128,122); a[372,x+4:x+7]=(214,96,96)
    # ---- fat lobules (voronoi)
    seeds=np.array([(x+rng.uniform(-5,5)+8*(r%2),378+r*14+rng.uniform(-3,3)) for r in range(3) for x in range(-8,376,18)])
    yy=np.arange(373,405)[:,None,None]; xx=X[None,:,None]
    d=np.hypot(xx-seeds[None,None,:,0],(yy-seeds[None,None,:,1])*1.15)
    idx=np.argsort(d,axis=2)[:,:,:2]; d1=np.take_along_axis(d,idx[:,:,:1],2)[:,:,0]; d2=np.take_along_axis(d,idx[:,:,1:],2)[:,:,0]
    cols=np.array([(236,196,92),(222,172,72),(244,212,118)],np.uint8)
    reg=a[373:405]; reg[:]=cols[idx[:,:,0]%3]
    rel=(X[None,:]-seeds[idx[:,:,0],0])+(np.arange(373,405)[:,None]-seeds[idx[:,:,0],1])
    reg[rel<-6]=(252,230,152); reg[rel>7]=(196,138,62); reg[(d2-d1)<1.7]=(166,72,90)
    _fascia(a,405,411)
    a[MT:MB]=(110,20,34)
    _fascia(a,600,608)
    _connective(a,608,724,rng)
    for x0,y0,x1,y1 in ((-4,646,150,706),(364,652,300,720)):        # blood vessels
        p=spline([(x0,y0),((x0+x1)/2,y0+12),(x1,y1),(x1+10,736)])
        stroke(a,p,4,(150,26,44),(70,6,24)); stroke(a,p+[-1,-2],0,(214,84,86))
    _connective(a,724,WH,rng)
    _cord(a,rng)
    return a

CX,CY=180,842
def _cord(a,rng):
    disk(a,CX,CY,162,118,(240,218,198),ol=(120,70,80))
    wm=np.zeros_like(a); wm[:]=(202,148,150)
    for r,y in enumerate(range(CY-114,CY+120,7)):
        for x in range(CX-156+4*(r%2),CX+160,8):
            col=(236,204,192) if rng.rand()>.2 else (226,188,180)
            disk(wm,x+rng.uniform(-1,1),y+rng.uniform(-1,1),2.8,2.6,col,ol=(178,110,122))
    yy,xx=np.mgrid[0:WH,0:W]; m=((xx-CX)/155.)**2+((yy-CY)/111.)**2<=1; a[m]=wm[m]
    right=[(180,830),(196,822),(216,788),(234,768),(248,780),(234,808),(240,828),(270,850),(284,886),(268,916),(234,920),(208,894),(196,868),(180,858)]
    for side in (right,[(360-x,y) for x,y in right]):
        gm=poly_mask(WH,W,side); a[grow(grow(gm))&~gm&m]=(142,62,98); a[gm]=(176,94,120)
    gm=np.all(a==(176,94,120),axis=2)
    ys,xs=np.nonzero(gm)
    for i in rng.choice(len(ys),170,replace=False): disk(a,xs[i],ys[i],1.6,1.4,(150,66,100) if i%2 else (204,128,146))
    shape(a,[(177,955),(183,955),(180,894)],(108,34,66))
    disk(a,CX,CY+1,4,4,(70,14,38),ol=(236,200,190))

# ================================================================ moving parts
def muscle_edges(k,t):
    """boundaries of the NF fibres for contraction k[i] in 0..1: array (NF+1, W)"""
    t0=(MB-MT)/NF
    th=t0*(1+.44*k[:,None]*G[None,:])
    top=MID-th.sum(0)/2
    B=np.concatenate([top[None,:],top+np.cumsum(th,0)],0)
    w=np.concatenate([k[:1],(k[1:]+k[:-1])/2,k[-1:]])
    B+=w[:,None]*1.8*np.sin(X[None,:]*.085+np.arange(NF+1)[:,None]*1.9+t*19)*G[None,:]
    return B

class Warp:
    """maps rest-pose world points onto the deformed tissue"""
    def __init__(s,B): s.top=B[0]; s.bot=B[-1]
    def y(s,x,y):
        xi=np.clip(np.round(x).astype(int),0,W-1); y=np.asarray(y,float)
        top,bot=s.top[xi],s.bot[xi]
        return np.where(y<MT,y-(MT-top),np.where(y>MB,y+(bot-MB),top+(y-MT)/(MB-MT)*(bot-top)))
    def pts(s,xy,cy): return np.stack([xy[:,0],s.y(xy[:,0],xy[:,1])-cy],1)
    def p(s,x,y,cy): return (x,float(s.y(np.array(x),y))-cy)

REST=np.array([(96,18,32),(130,28,42),(160,42,52),(186,62,62),(212,98,84)],float)
CRAMP=np.array([(112,12,24),(160,24,32),(200,40,36),(232,76,46),(252,134,72)],float)
def xl(y): return 24+17*((y-MID)/95.)**2
def render(k,t,cy,B):
    base=world()
    wy=(np.arange(H)+int(round(cy)))[:,None]
    top,bot=B[0],B[-1]
    src=np.where(wy<top[None,:],wy+(MT-top[None,:]),np.where(wy>=bot[None,:],wy-(bot[None,:]-MB),MT))
    img=base[np.clip(np.round(src).astype(int),0,WH-1),X[None,:]]
    rows=np.nonzero(((wy[:,0]>=top.min()-1)&(wy[:,0]<bot.max()+1)))[0]
    if len(rows):
        y=wy[rows]
        idx=(y[None,:,:]>=B[1:-1][:,None,:]).sum(0)
        tp=B[idx,X[None,:]]; bt=B[idx+1,X[None,:]]
        v=np.clip((y-tp)/np.maximum(bt-tp,1),0,1)
        period=7.*(1-.46*k[:,None]*G[None,:])
        ph=np.cumsum(1/period,1); ph-=ph[:,180:181]
        f=np.mod(ph[idx,X[None,:]]+idx*.37,1.)
        lum=np.clip(1-((v-.36)/.66)**2,0,1)*3.9+.1
        lum-=np.where(f<.26,.85,0)
        lum+=np.where((f>.55)&(f<.66),.45,0)
        xs=np.broadcast_to(X[None,:],idx.shape); ys=np.broadcast_to(y,idx.shape)
        lv=np.clip(np.round(lum+bayer(xs,ys)*.9),0,4).astype(int)
        kk=k[idx]*np.clip(G[None,:]*1.2,0,1)
        col=(REST[lv]*(1-kk[...,None])+CRAMP[lv]*kk[...,None]).astype(np.uint8)
        col[(y-tp)<1.3]=(58,6,20); col[((y-tp)>=1.3)&((y-tp)<2.3)]=(214,132,120)
        edge=xl(y)+2*np.sin(y*.9)
        ten=(xs<edge)|(xs>W-edge)
        tl=np.array([(198,168,150),(226,204,180),(244,232,208)],np.uint8)
        tc=tl[((ys//3+(xs//11))%3)]
        tc[(ys%5)==0]=(170,128,120)
        col=np.where(ten[...,None],tc,col)
        col[(np.abs(xs-edge)<1.2)|(np.abs(xs-(W-edge))<1.2)]=(92,30,44)
        inside=(y>=top[None,:])&(y<bot[None,:])
        sub=img[rows]; sub[inside]=col[inside]; img[rows]=sub
    return img

_rn=np.random.RandomState(11)
NUC=[(i,x+_rn.uniform(-12,12),(.14 if (j+i)%2 else .86)) for i in range(NF) for j,x in enumerate(range(72,300,54))]
def nuclei(img,B,cy,k):
    for i,x,v in NUC:
        x2=x+(180-x)*.16*k[i]; xi=int(clamp(x2,0,W-1))
        y=B[i,xi]+(B[i+1,xi]-B[i,xi])*v-cy
        disk(img,x2,y,5,1.9,(78,20,70),ol=(44,4,36)); disk(img,x2-1,y-.6,1.6,.7,(170,92,150))
def capillaries(img,B,cy,t):
    for line,speed in ((2,26),(5,-20)):
        p=np.stack([X,B[line]-cy],1).astype(float)
        stroke(img,p,2,(108,12,34),(56,4,22))
        for n in range(17):
            x=int(np.mod(n*23+t*speed,W))
            if xl(B[line,x])+4<x<W-xl(B[line,x])-4: disk(img,x,B[line,x]-cy,2.2,1.7,(222,58,62))

def rbc(img,x,y,r=4.2):
    disk(img,x,y,r,r*.78,(208,38,50),ol=(92,4,24)); disk(img,x,y,r*.45,r*.32,(146,14,36)); disk(img,x-1.6,y-1.4,1.1,.8,(246,120,112))
def droplet(img,x,y,s=1.):
    shape(img,[(x,y-5*s),(x+3.2*s,y+1),(x,y+3.5*s),(x-3.2*s,y+1)],(116,196,238),(20,84,132)); disk(img,x-1,y,1,1.2,(226,248,255))
def salt(img,x,y):
    disk(img,x,y,3,3,(244,246,238),ol=(96,110,120)); disk(img,x-1,y-1,1,1,(255,255,255))
_fl=np.random.RandomState(5)
CELLS=[(_fl.uniform(0,420),_fl.uniform(354,367),_fl.uniform(34,52)) for _ in range(46)]
WATER=[(i*31+_fl.uniform(-6,6),_fl.uniform(355,366),_fl.uniform(36,48)) for i in range(14)]
SALT=[(i*37+15+_fl.uniform(-6,6),_fl.uniform(355,366),_fl.uniform(36,48)) for i in range(12)]
def flow(x0,speed,t): return np.mod(x0+speed*t,420)-30
def blood(img,warp,cy,t):
    for x0,y0,v in CELLS:
        x=flow(x0,v,t); rbc(img,*warp.p(x,y0,cy))
    for x0,y0,v in WATER: droplet(img,*warp.p(flow(x0,v,t),y0,cy))
    for x0,y0,v in SALT: salt(img,*warp.p(flow(x0,v,t),y0,cy))

# ---------------------------------------------------------------- nerves, spindle, tendon organ, motor neuron
MOTOR_C=((250,204,72),(140,90,20)); GAS_C=((255,142,58),(132,48,16)); REM_C=((74,206,194),(10,80,90))
SOMA=(244,884); SPIN=(112,505); GTO=(322,505); INTER=(132,884)
PATHS={
 'motor':spline([SOMA,(270,846),(282,790),(262,720),(224,662),(206,606),(198,558),(210,516)]),
 'b1':spline([(198,558),(178,556),(160,546)]),'b2':spline([(210,516),(236,500),(250,478)]),
 'b3':spline([(206,606),(236,580),(264,568)]),'b4':spline([(210,516),(196,486),(170,464)]),
 'gas':spline([SPIN,(130,534),(150,586),(170,644),(152,702),(122,752),(132,796),(166,818),(204,850),(230,872)]),
 'rem':spline([GTO,(312,546),(286,594),(240,634),(184,690),(104,730),(78,784),(90,840),INTER]),
 'inh':spline([INTER,(160,906),(198,912),(230,894)])}
def nerves(img,warp,cy):
    for name in ('gas','rem','inh','motor','b1','b2','b3','b4'):
        col,ol=GAS_C if name=='gas' else REM_C if name in ('rem','inh') else MOTOR_C
        xy=warp.pts(PATHS[name],cy)
        stroke(img,xy,1.6 if name=='motor' else 1,col,ol)
    for name in ('b1','b2','b3','b4'):
        x,y=warp.pts(PATHS[name][-1:],cy)[0]
        for dx,dy in ((0,0),(-5,3),(5,3),(3,-4)): disk(img,x+dx,y+dy,2.6,2.2,MOTOR_C[0],ol=MOTOR_C[1])
def pulses(img,warp,cy,name,phases,col):
    """phases: position 0..1 of each impulse along the path"""
    p=PATHS[name]
    for s in phases:
        if not 0<=s<=1: continue
        i=int(s*(len(p)-1)); x,y=warp.pts(p[i:i+1],cy)[0]
        disk(img,x,y,7,7,col,al=.34); disk(img,x,y,4,4,col); disk(img,x,y,2,2,(255,252,226))
def spindle(img,warp,cy,glow):
    x,y=warp.p(*SPIN,cy)
    if glow>0: disk(img,x,y,56,22,GAS_C[0],al=.30*glow)
    pts=[(x+u*46,y-13*(1-u*u)) for u in np.linspace(-1,1,21)]+[(x+u*46,y+13*(1-u*u)) for u in np.linspace(1,-1,21)]
    shape(img,pts,(214,178,198),(96,40,84))
    for dy in (-5,0,5):
        u=np.linspace(-38,38,90); stroke(img,np.stack([x+u,y+dy*(1-(u/44)**2)],1),1,(176,62,92),(126,36,70))
    u=np.linspace(-19,19,240)
    coil=np.stack([x+u+2.4*np.cos(u*.95),y+9.5*np.sin(u*.95)*(1-(u/30)**2)],1)
    stroke(img,coil,.6,mix(GAS_C[0],(255,236,190),glow*.6))
    disk(img,x,y+8,3.4,2.8,GAS_C[0],ol=GAS_C[1])
def tendon_organ(img,warp,cy,glow):
    x,y=warp.p(*GTO,cy)
    if glow>0: disk(img,x,y,27,40,REM_C[0],al=.34*glow)
    disk(img,x,y,14,27,(240,226,204),ol=(122,78,84))
    for dx in (-8,-3,3,8):
        u=np.linspace(-20,20,60); stroke(img,np.stack([x+dx+2*np.sin(u/5+dx),y+u],1),0,(196,160,142))
    c=mix(REM_C[0],(214,255,246),glow*.6)
    for br in ([(0,22),(-4,10),(5,0),(-3,-10),(4,-19)],[(-4,10),(-9,0),(-6,-8)],[(5,0),(9,-9),(7,-14)]):
        stroke(img,spline([(x+a,y+b) for a,b in br]),.7,c,REM_C[1])
def neuron(img,warp,cy,fire,gas,rem):
    sx,sy=warp.p(*SOMA,cy)
    body=mix((232,176,86),(255,240,170),fire)
    if fire>0: disk(img,sx,sy,34,30,(255,226,120),al=.34*fire)
    for ex,ey,mx,my in ((-30,-22,-16,-6),(-34,6,-18,10),(-8,30,2,18),(24,26,14,8),(34,-4,18,-10),(-12,-30,-10,-12)):
        stroke(img,spline([(sx,sy),(sx+mx,sy+my),(sx+ex,sy+ey)]),1.6,body,(128,76,32))
    disk(img,sx,sy,15,13,body,ol=(128,76,32))
    disk(img,sx-2,sy+1,5.5,5,mix((150,70,120),(232,130,160),fire),ol=(96,30,80)); disk(img,sx-3,sy,1.6,1.6,(96,20,70))
    for (bx,by),c,g in (((230,872),GAS_C,gas),((230,894),REM_C,rem)):
        x,y=warp.p(bx,by,cy)
        if g>0: disk(img,x,y,10,10,c[0],al=.45*g)
        disk(img,x,y,4.6,4.2,c[0],ol=c[1]); disk(img,x-1,y-1,1.3,1.2,(255,250,230))
    x,y=warp.p(*INTER,cy)
    for ex,ey in ((-14,-8),(-12,12),(4,16),(12,-12)): stroke(img,spline([(x,y),(x+ex,y+ey)]),.8,(96,186,180),REM_C[1])
    disk(img,x,y,8,7,(122,208,198),ol=REM_C[1]); disk(img,x,y,3,2.8,(30,120,130))
