"""Dunia luar: pelari setengah badan dari samping. Kaki dan lintasan memakai gambar episode 2."""
from bentuk import *
import outside as O
SK,SH=O.SKIN,O.SHIRT
HAIR=R('1a1014','2a1a1e','3e2628','573634','71493f'); BAND=R('7c2430','a8323a','d84a44','f0705a','ff9c7c')
HX,HY=220,450; TL=208                                                   # pinggul dan panjang badan
def ik2(p,q,l1,l2,s):
    d=np.subtract(q,p).astype(float); D=np.hypot(*d) or 1; u=d/D; D=min(D,l1+l2-1)
    x=(l1*l1-l2*l2+D*D)/(2*D); h=math.sqrt(max(l1*l1-x*x,0)); return np.array(p)+u*x+np.array([u[1],-u[0]])*h*s
UPF,UPB=[0,.12,.35,.6,1],[0,.12,.3,.6,1]
def arm(a,sh,el,ha,far,grip=False):
    sk=O.dim(SK) if far else SK
    lay=np.zeros_like(a); m=np.zeros(a.shape[:2],bool)
    u=np.subtract(el,sh)/np.hypot(*np.subtract(el,sh)); s0=np.array(sh)-u*17
    O.limb(lay,s0,el,[0,.03,.08,.16,.4,.65,1],[4,12,18,22,20,17,14],[0,.03,.08,.16,.4,.65,1],[4,12,18,22,19,16,14],sk,mask=m)
    O.limb(lay,el,ha,[0,.2,.5,1],[14,16,14,9],[0,.2,.5,1],[14,15,12,9],sk,mask=m)
    yy,xx=np.mgrid[0:H,0:W]; e=((xx-el[0])**2+(yy-el[1])**2<=13**2)&~m; lay[e]=sk[3]; m|=e
    a[grow(m)&~m]=OL; a[m]=lay[m]
    d=np.subtract(ha,el); d=d/np.hypot(*d); n=np.array([d[1],-d[0]])
    if grip:                                                            # telapak menekan sisi perut, jari ke depan
        c=np.array(ha)+d*9
        blob(a,pmask(a,closed([tuple(c-d*13+n*9),tuple(c+n*13),tuple(c+d*11+n*11),tuple(c+d*13-n*9),tuple(c-n*13),tuple(c-d*13-n*8)])),sk,8)
        for i,o in enumerate((10,3.5,-3,-9)):
            q=c+d*9+n*o; stroke(a,np.linspace(q,q+d*(15-abs(i-1.3)*2.5)+n*.8,20),3,tuple(int(v) for v in sk[4]),OL)
        stroke(a,np.linspace(c+n*11,c+n*21+d*5,16),3,tuple(int(v) for v in sk[4]),OL)
    else:                                                               # kepalan
        c=np.array(ha)+d*8
        blob(a,pmask(a,closed([tuple(c-d*11+n*8),tuple(c+n*13),tuple(c+d*13+n*9),tuple(c+d*13-n*8),tuple(c-n*12),tuple(c-d*11-n*8)])),sk,9)
        for o in (-5,1,7): stroke(a,np.linspace(c+d*4+n*o,c+d*12+n*o,9),0,tuple(int(v) for v in sk[1]))
        stroke(a,np.linspace(c+n*7-d*3,c+n*1+d*7,12),2,tuple(int(v) for v in sk[4]),tuple(int(v) for v in sk[1]))
    if not far:                                                         # gelang jam
        w=np.array(ha)-d*8; stroke(a,np.linspace(w-n*10,w+n*10,26),2,(40,44,60),OL); disk(a,w[0]+n[0]*4,w[1]+n[1]*4,4,4,(120,220,196),ol=(24,28,40))
def head(a,c,tilt,face,puff=0.):
    co,si=math.cos(tilt),math.sin(tilt)
    P=lambda pts: [(c[0]+x*co-y*si,c[1]+x*si+y*co) for x,y in pts]
    skin=[(8,-46),(24,-39),(31,-27),(33,-17),(30,-10),(36,-1),(43,8),(39,13),(32,14),(35,19),(36,23)]+([(29,27),(33,34)] if face!='lari' else [(31,26),(34,30)])+[(32,36),(33,43),(26,50),(14,50),(1,43),(-10,33),(-17,18),(-20,-4),(-18,-32),(-4,-47)]
    blob(a,pmask(a,closed(P(skin))),SK,24)
    blob(a,pmask(a,closed(P([(31,-31),(27,-46),(12,-57),(-10,-59),(-30,-50),(-43,-32),(-45,-8),(-39,8),(-29,17),(-21,14),(-18,6),(-17,-4),(-9,-9),(-4,-20),(12,-27)]))),HAIR,18,tex=lambda x,y:.16*np.sin(x*.9+y*.35))
    blob(a,pmask(a,P([(34,-31),(32,-21),(-4,-14),(-44,-7),(-46,-18),(-6,-25)])),BAND,7)
    e=closed(P([(-14,-6),(-7,-9),(-1,-4),(-3,5),(-8,13),(-13,8)])); blob(a,pmask(a,e),SK,6)
    line(a,P([(-10,-3),(-5,-3),(-6,4)]),0,tuple(SK[1]))
    dk=(48,24,34)
    if face=='lari':
        shape(a,P([(17,-8),(23,-12),(29,-9),(28,-4),(20,-3)]),(250,248,240),dk); disk(a,*P([(26,-7)])[0],2.4,3.6,dk); line(a,P([(15,-16),(23,-20),(31,-17)]),1,(60,34,34))
        shape(a,P([(24,22),(35,21),(33,28),(26,28)]),(96,22,36),dk)
    elif face=='sakit':
        line(a,P([(16,-3),(23,-6),(29,-3)]),1,dk); line(a,P([(16,-10),(23,-7),(29,-4)]),1,dk); line(a,P([(12,-15),(22,-15),(32,-9)]),1,(60,34,34))
        for dy in (-9,-4): line(a,P([(11,dy),(7,dy-2)]),0,tuple(SK[1]))
        shape(a,P([(19,19),(35,19),(34,31),(20,30)]),(250,248,240),dk); line(a,P([(19,25),(34,25)]),0,(150,110,120))
        for x in (23,27,31): line(a,P([(x,20),(x,30)]),0,(170,140,150))
    else:                                                               # tiup napas pelan
        line(a,P([(17,-5),(23,-3),(29,-5)]),1,dk); line(a,P([(15,-14),(23,-17),(31,-14)]),1,(60,34,34))
        disk(a,*P([(33,24)])[0],3.4,3.6,(96,22,36),ol=dk)
    line(a,P([(37,9),(35,12)]),0,tuple(SK[1]))
def torso(a,hip,lean,puff=0.):
    top=np.array([hip[0]+math.sin(lean)*TL,hip[1]-math.cos(lean)*TL]); bot=np.array(hip)+[2,6]
    m=np.zeros(a.shape[:2],bool); lay=np.zeros_like(a)
    O.limb(lay,top,bot,[0,.07,.25,.45,.7,1],[17,33,46+4*puff,43+3*puff,38,41],[0,.07,.25,.45,.7,1],[22,38,44+2*puff,39,35,43],SH,mask=m)
    blob(a,m,SH,34)
    d=(bot-top)/np.hypot(*(bot-top)); n=np.array([d[1],-d[0]]); at=lambda u,o: tuple(top+(bot-top)*u+n*o)
    for w,c in ((5,(244,246,236)),(3,(240,116,84))): stroke(a,spline([at(.34,-22),at(.55,-12),at(.8,-6),at(.985,-4)]),w,c)
    for p in ([at(.72,30),at(.76,14),at(.77,4)],[at(.84,34),at(.87,20),at(.86,8)],[at(.7,-30),at(.75,-20)]): line(a,p,0,tuple(SH[1]))
    hem=[at(.985,-42),at(.99,0),at(.985,41)]; line(a,hem,1,tuple(SH[1]))
    return top,at
def person(a,pose,face,shake=(0,0),puff=0.):
    hip=(pose['hip'][0]+shake[0],pose['hip'][1]+shake[1]); lean=pose['lean']
    top=np.array([hip[0]+math.sin(lean)*TL,hip[1]-math.cos(lean)*TL]); sh=top+np.array([-2,24])
    def fk(th,fl): el=sh+126*np.array([math.sin(th),math.cos(th)]); return el,el+100*np.array([math.sin(th+fl),math.cos(th+fl)])
    el,ha=fk(*pose['fa']); arm(a,sh+[8,0],el+[8,0],ha+[8,0],True)
    O.leg(a,(hip[0]+12,hip[1]-4),pose['far'],0,far=True); O.leg(a,hip,pose['near'],0,pelvis=(hip[0],hip[1]+18))
    nk=top+np.array([10+14*math.sin(lean),-22]); hc=nk+np.array([12+20*math.sin(pose['ht']),-38+10*math.sin(pose['ht'])])
    O.limb(a,hc+[-12,20],top+[2,16],[0,.5,1],[19,21,30],[0,.5,1],[17,20,36],SK)
    _,at=torso(a,hip,lean,puff); head(a,hc,pose['ht'],face)
    spot=np.array(at(.60,-6))
    el,ha=fk(*pose['na']); k=pose.get('grip',0.)
    if k>0:
        tgt=spot+np.array([-15,0]); ha=ha+(tgt-ha)*k; el2=ik2(sh,ha,126,100,-1); el=el+(el2-el)*k if k<1 else el2
    if k<.55: line(a,[at(.02,-20),at(.12,-14),at(.2,-2),at(.13,12),at(.03,14)],1,tuple(SH[1]))
    arm(a,sh,el,ha,False,k>.55)
    return spot
def jog(p):
    (nx,ny),_=O.runpose(p); (fx,fy),_=O.runpose(p+.5); w=math.cos(2*math.pi*p); dy=HY-100
    return dict(hip=(HX,HY+8*abs(math.sin(2*math.pi*p))-4),near=(HX+nx,ny+dy),far=(HX+fx,fy+dy),lean=.13,ht=.03,na=(-.12-.62*w,1.62-.12*w),fa=(-.12+.62*w,1.62+.12*w),grip=0.)
PAIN=dict(hip=(HX-22,HY+10),near=(HX-60,O.GROUND+HY-134),far=(HX+66,O.GROUND+HY-134),lean=.30,ht=.34,na=(-.5,1.9),fa=(.32,1.0),grip=1.)
def stand(p,grip=1.):
    """jalan pelan sambil menekan sisi yang nyeri"""
    w=math.sin(2*math.pi*p); g=O.GROUND+HY-134
    return dict(hip=(HX,HY+3*abs(w)),near=(HX+44*w,g-10*max(0,math.cos(2*math.pi*p))),far=(HX-44*w,g-10*max(0,-math.cos(2*math.pi*p))),lean=.10,ht=.06,na=(-.5,1.9),fa=(.05+.22*w,.5),grip=grip)
def scene(off,pose,face,shake=(0,0),puff=0.):
    a=O.background(off); spot=person(a,pose,face,shake,puff); return a,spot
