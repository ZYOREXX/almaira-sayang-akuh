"""Tokoh dan tempat episode 5: Neng Es (tampak depan dan di sepeda), Bang Es Batu, Mentega, kru darah, warung es, perosotan, dan kolam lambung."""
import os, sys, math
from functools import lru_cache
HERE=os.path.dirname(os.path.abspath(__file__))
for p in ('kram-olahraga','nyeri-perut-samping'): sys.path.insert(0,os.path.join(HERE,'..','..',p,'src'))
from bentuk import *
YY,XX=np.mgrid[0:H,0:W]; DK=(44,24,44)
SKIN=R('8a4a40','b4705a','d69a7c','eebc9a','fad6b6','ffe8d0'); HIJ=R('7a2246','a83458','d4506a','ee7884','fba6a4','ffd0c6'); JER=R('1c2448','28366a','3a4e8c','5470b0','7c98d0'); CAP=(94,30,64)
ICE=R('3c86b8','62b0d8','92d4ee','c0ecf8','e8fbff'); BUT=R('b0701c','dca032','f6ca54','fde488','fff6c4'); RED=R('6c1024','a01c30','d0383c','ee6452','ffa084')
rgb=lambda c: tuple(int(v) for v in c)
def ell(x,y,rx,ry): return ((XX-x)/rx)**2+((YY-y)/ry)**2<=1
def tub(a,pts,r,ramp,ol=OL):
    t=np.zeros((*a.shape[:2],3),np.uint8); stroke(t,spline(pts) if len(pts)>2 else np.linspace(pts[0],pts[1],max(int(np.hypot(*np.subtract(pts[1],pts[0]))*1.7),2)),r,(255,)*3); blob(a,t.any(2),ramp,r+1,ol=ol)
# ---------------------------------------------------------------- warung es malam
@lru_cache(None)
def _warung():
    a=np.zeros((H,W,3),np.uint8); lv=np.clip(np.round(YY/520*4+bayer(XX,YY)*.8),0,4).astype(int); a[:]=R('1a1a3c','232250','302c64','403a78','52488a')[lv]
    n=np.random.RandomState(2)
    for _ in range(34): x,y=n.randint(4,W-4),n.randint(50,250); a[y:y+1+n.randint(2),x]=(196,196,232)
    for x,h,w in ((0,150,46),(44,110,40),(262,128,44),(304,176,60)):                       # rumah jauh
        a[430-h-60:470,x:x+w]=(36,30,72); 
        for j in range(3):
            for k in range(2): 
                if n.rand()>.4: a[430-h-40+j*34:430-h-26+j*34,x+8+k*18:x+17+k*18]=(236,186,96)
    shape(a,[(0,452),(W,452),(W,H),(0,H)],(74,54,104)); 
    # meja gerobak
    m=pmask(a,[(0,486),(W,486),(W,H),(0,H)]); blob(a,m,R('5a2c40','7e4048','a65a50','c67a5c'),26,ol=OL,tex=lambda x,y:-.10*((y-486)%30<2)); a[486:493]=(236,196,140); a[493:495]=OL
    for x,c in ((26,('8a1c34','c83a44','f07860')),(332,('1c6a4a','34a068','7cd890'))):       # stoples sirup
        blob(a,pmask(a,[(x-19,424),(x+19,424),(x+21,486),(x-21,486)]),R(*c),14); shape(a,[(x-15,414),(x+15,414),(x+15,424),(x-15,424)],(232,226,214),OL); line(a,[(x+11,432),(x+11,470)],1,(255,244,232))
    # atap belang
    for i in range(-1,10):
        c=(232,84,88) if i%2 else (250,240,222); x=i*40; m=pmask(a,[(x,0),(x+40,0),(x+40,30),(x,30)])|ell(x+20,30,20,13); a[grow(m)&~m&(YY>28)]=OL; a[m]=c; s=m&(YY>26); a[s]=(a[s]*.84).astype(np.uint8)
    return a
def warung(t):
    a=_warung().copy(); q=spline([(0,56),(90,76),(180,82),(270,76),(360,56)]); stroke(a,q,0,(24,20,44))
    for i in range(7):
        x=24+i*52; y=float(np.interp(x,q[:,0],q[:,1]))+7; on=.75+.25*math.sin(t*3+i*1.7); disk(a,x,y,12,12,(255,206,110),al=.20*on); disk(a,x,y,4,5,(255,232,160) if on>.6 else (240,196,110),ol=OL)
    return a
# ---------------------------------------------------------------- gelas
def gelas(a,x,y,k=1.,isi=1.,mouth=None):
    """x,y tengah gelas"""
    tp,bt,h=24*k,18*k,34*k; Pm=lambda u:tp+(bt-tp)*u
    tip=mouth or (x+13*k,y-62*k); line(a,[(x-5*k,y+24*k),((x+tip[0])/2-2,(y+tip[1])/2),tip],2,(250,240,222),OL)
    g=pmask(a,[(x-tp,y-h),(x+tp,y-h),(x+bt,y+h),(x-bt,y+h)]); a[grow(g)&~g]=OL; tint(a,g,(170,214,236),.45)
    u=.22+(1-isi)*.7; w=pmask(a,[(x-Pm(u),y-h+2*h*u),(x+Pm(u),y-h+2*h*u),(x+bt,y+h),(x-bt,y+h)]); tint(a,w,(74,164,218),.75)
    if isi>.3:
        for dx,dy,r in ((-9,-14,8),(8,-17,8),(1,0,8)):
            c=[(x+dx*k+math.cos(q+dx)*r*k*1.25,y+dy*k+math.sin(q+dx)*r*k*1.25) for q in (0,1.57,3.14,4.71)]; shape(a,c,(206,240,250),(92,158,196)); line(a,[c[0],c[1]],0,(255,255,255))
    line(a,[(x+tp-6*k,y-h+6),(x+bt-4*k,y+h-6)],1,(244,252,255))
# ---------------------------------------------------------------- Neng Es tampak depan
def neng(a,mata='biasa',mulut='senyum',look=(0,0),g=(262,410),sip=0.,bob=0.,tilt=0.,blink=False,isi=1.):
    """sip 0..1 mengangkat gelas ke mulut"""
    cx,cy=180,268+bob; co,si=math.cos(tilt),math.sin(tilt); Q=lambda p:[(cx+x*co-y*si,cy+x*si+y*co) for x,y in p]
    blob(a,pmask(a,closed([(44,660),(56,520),(84,452+bob),(130,424+bob),(230,424+bob),(276,452+bob),(304,520),(316,660)])),JER,46)
    for s in (-1,1): line(a,[(180+s*92,462+bob),(180+s*104,530),(180+s*108,640)],3,(250,240,226),OL)
    blob(a,pmask(a,closed(Q([(0,-98),(46,-84),(70,-36),(68,18),(80,82),(92,150),(52,186),(0,196),(-52,186),(-92,150),(-80,82),(-68,18),(-70,-36),(-46,-84)]))),HIJ,34)
    for q in ([(-58,64),(-30,104),(20,118),(64,104)],[(-70,104),(-30,146),(30,154),(78,130)],[(56,30),(66,70),(62,100)],[(-40,170),(0,178),(36,172)]): line(a,Q(q),1,rgb(HIJ[1]))
    f=pmask(a,closed(Q([(0,-60),(34,-50),(50,-18),(49,18),(36,46),(14,60),(-14,60),(-36,46),(-49,18),(-50,-18),(-34,-50)]))); blob(a,f,SKIN,34,amb=.20)
    b=f&(( -(XX-cx)*si+(YY-cy)*co)<-40+((XX-cx)/50.)**2*9); a[b]=CAP
    for s in (-1,1):
        disk(a,*Q([(s*33,22)])[0],9,5,(250,150,130))
        ex,ey=Q([(s*21,-6)])[0]
        if blink or mata in ('lega','merem'): line(a,Q([(s*21-10,-3),(s*21,-9 if mata=='lega' else 1),(s*21+10,-3)]),1,DK)
        else:
            k=1.18 if mata=='kaget' else 1.; disk(a,ex,ey,11*k,13*k,(255,253,248),ol=DK); r=.36 if mata=='kaget' else .60; px,py=ex+look[0]*5,ey+look[1]*5; disk(a,px,py,11*r,13*r,(66,34,40)); disk(a,px+2,py-3,2,2,(255,255,255))
            for q in (0,1): line(a,Q([(s*(29+q*2),-14+q*5),(s*(35+q),-18+q*5)]),1,DK)
        br={'kaget':(-34,-31),'biasa':(-25,-28),'lega':(-24,-28),'sebal':(-20,-28),'merem':(-24,-27)}.get(mata,(-25,-28)); line(a,Q([(s*11,br[0]),(s*22,br[1]-2),(s*32,br[1]+3)]),1,(78,40,44))
    line(a,Q([(-4,14),(0,17),(4,14)]),1,rgb(SKIN[1]))
    if mulut=='senyum': shape(a,closed(Q([(-14,29),(0,32),(14,29),(8,41),(-8,41)])),(150,36,52),DK); line(a,Q([(-9,31),(0,33),(9,31)]),1,(255,250,244))
    elif mulut=='o': disk(a,*Q([(0,36)])[0],7,9,(130,30,46),ol=DK)
    elif mulut=='gigil': 
        p=Q([(-15,30),(15,30),(15,41),(-15,41)]); shape(a,p,(255,250,244),DK); [line(a,Q([(i,31),(i,40)]),0,DK) for i in (-9,-3,3,9)]; line(a,Q([(-14,35),(14,35)]),0,DK)
    elif mulut=='sip': disk(a,*Q([(0,34)])[0],6,5,(196,80,84),ol=DK)
    elif mulut=='datar': line(a,Q([(-10,35),(10,34)]),1,DK)
    e=ease(sip); gx,gy=lerp(g[0],214,e),lerp(g[1],372,e)+bob; mt=Q([(1,34)])[0]
    tub(a,[(306,640),(lerp(300,290,e),lerp(520,500,e)),(gx+22,gy+26)],19,JER); gelas(a,gx,gy,1.,isi,None if e<.55 else (lerp(gx+13,mt[0],prog(e,.55,1)),lerp(gy-62,mt[1],prog(e,.55,1))))
    blob(a,ell(gx+24,gy+12,13,17),SKIN,12)
    for i in range(4): tub(a,[(gx+24,gy+1+i*8),(gx+4,gy+3+i*8)],4,SKIN)
# ---------------------------------------------------------------- balok es yang mengurung Neng
_P=[(40,176),(66,142),(180,132),(292,140),(326,172),(336,420),(342,660),(18,660),(26,420)]
@lru_cache(None)
def balok():
    m=np.zeros((H,W),bool)|poly_mask(H,W,_P); n=np.random.RandomState(9); d=edt(np.pad(m,((0,1),(0,0)),mode='edge'))[:H]
    from scipy.spatial import cKDTree
    S=np.stack([n.uniform(16,344,64),n.uniform(130,650,64)],1); _,i=cKDTree(S).query(np.stack([XX.ravel(),YY.ravel()],1)); return m,d,i.reshape(H,W),S
def esin(a,mask=None,retak=0.):
    m,d,cell,S=balok(); g=m if mask is None else m&mask
    if not g.any(): return
    f=.34+.26*np.exp(-d/13.)+.05*np.sin((XX+YY*.6)/23.); f=np.where(((XX+YY*.55)%120<11)&(d>9),f+.24,f)
    tc=np.array([150,222,246])-np.clip((YY-420)/220.,0,1)[...,None]*np.array([80,80,60]); a[g]=(a*(1-f[...,None])+tc*f[...,None])[g].astype(np.uint8)
    a[grow(g)&~g]=(28,70,120); e=g&(d<3.2); a[e]=(232,251,255); e=g&(d>=8)&(d<9.2); a[e]=(196,240,252)
    if mask is not None: r=g&~np.roll(g,3,0); a[r]=(248,255,255)
    if retak>0:
        ed=(cell!=np.roll(cell,1,0))|(cell!=np.roll(cell,1,1)); r=np.hypot(XX-262,YY-215); c=ed&g&(r<retak*430); a[np.roll(c,1,0)&g]=(70,140,190); a[c]=(250,255,255)
def pecah(a,pre,u):
    """pecahan balok melayang; pre = gambar tepat sebelum pecah; u detik"""
    m,d,cell,S=balok()
    for i in range(len(S)):
        c=m&(cell==i); ys,xs=np.nonzero(c)
        if not len(ys): continue
        v=np.array([S[i][0]-180,S[i][1]-330.]); v=v/(np.hypot(*v)+30)*(300+(i*53)%190); dx=v[0]*u; dy=v[1]*u-150*u+900*u*u; sh=max(.15,.96-u*.8); cx,cy=S[i]; q=((i*37)%11-5)*.55*u; keep=np.ones(len(xs),bool); ax,ay=(xs-cx)*sh,(ys-cy)*sh
        x=np.round(cx+ax*math.cos(q)-ay*math.sin(q)+dx).astype(int); y=np.round(cy+ax*math.sin(q)+ay*math.cos(q)+dy).astype(int); k=(x>=0)&(x<W)&(y>=0)&(y<H); col=pre[ys[keep][k],xs[keep][k]]; a[y[k],x[k]]=(col*.35+np.array([190,238,250])*.65).astype(np.uint8)
# ---------------------------------------------------------------- Bang Es Batu
def batu(a,x,y,s,an=0.,kind='keren',mata=True,arms=None):
    if s<3: return
    co,si=math.cos(an),math.sin(an); Q=lambda p:[(x+(u*co-v*si)*s,y+(u*si+v*co)*s) for u,v in p]
    if arms is not None:
        for q,g in ((-1,arms[0]),(1,arms[1])): line(a,[Q([(q*.9,.15)])[0],Q([(q*1.35,.35)])[0],g],max(s*.08,1),rgb(ICE[2]),(36,84,130)); disk(a,*g,s*.17,s*.17,rgb(ICE[3]),ol=(36,84,130))
    shape(a,Q([(-.9,-.8),(-.55,-1.18),(1.2,-1.18),(.9,-.8)]),(236,252,255),(36,84,130)); shape(a,Q([(.9,-.8),(1.2,-1.18),(1.2,.62),(.9,.9)]),rgb(ICE[1]),(36,84,130))
    blob(a,pmask(a,closed(Q([(-.82,-.84),(0,-.86),(.82,-.84),(.92,0),(.82,.86),(0,.9),(-.82,.86),(-.92,0)]))),ICE,s*.6,ol=(36,84,130)); line(a,Q([(-.66,-.30),(-.62,-.62),(-.36,-.66)]),1,(255,255,255))
    if mata: kacamata(a,*Q([(0,-.16)])[0],s,an)
    if kind=='keren': line(a,Q([(-.22,.36),(.08,.46),(.36,.30)]),1,DK)
    elif kind=='wuhu': shape(a,closed(Q([(-.32,.28),(0,.32),(.32,.28),(.18,.68),(-.18,.68)])),(150,36,60),DK)
    else: line(a,Q([(-.30,.46),(-.15,.38),(0,.46),(.15,.38),(.30,.46)]),1,DK)
def kacamata(a,x,y,s,an=0.):
    co,si=math.cos(an),math.sin(an); Q=lambda p:[(x+(u*co-v*si)*s,y+(u*si+v*co)*s) for u,v in p]
    for q in (-1,1): shape(a,Q([(q*.08,-.20),(q*.72,-.20),(q*.64,.16),(q*.20,.18)]),(28,24,48),(12,10,26)); line(a,Q([(q*.40-.12,-.08),(q*.40+.02,-.14)]),0,(170,200,240))
    line(a,Q([(-.74,-.20),(.74,-.20)]),1,(28,24,48))
# ---------------------------------------------------------------- Mentega: lemak perut yang sudah siap main salju
def mentega(a,x,y,k=1.,kind='siap',salju=True,L=None,Rr=None):
    """y = telapak kaki"""
    by=y-14*k; w,h=32*k,42*k
    for s in (-1,1):
        line(a,[(x+s*13*k,by),(x+s*14*k,y-5*k)],3*k,rgb(BUT[1]),OL); disk(a,x+s*15*k,y-4*k,8*k,5*k,(86,66,120) if salju else (120,72,52),ol=OL)
        if salju: line(a,[(x+s*15*k-10*k,y+3*k),(x+s*15*k+10*k,y+3*k)],1,(226,240,250),OL)
    shape(a,[(x-w,by-h),(x-w+13*k,by-h-12*k),(x+w+13*k,by-h-12*k),(x+w,by-h)],(255,246,200),OL); shape(a,[(x+w,by-h),(x+w+13*k,by-h-12*k),(x+w+13*k,by-12*k),(x+w,by)],rgb(BUT[1]),OL)
    blob(a,pmask(a,closed([(x-w+2,by-h+1),(x,by-h),(x+w-2,by-h+1),(x+w,by-h/2),(x+w-2,by-1),(x,by),(x-w+2,by-1),(x-w,by-h/2)])),BUT,14*k)
    if salju:                                                               # kupluk dan syal
        blob(a,pmask(a,closed([(x-w*.86,by-h+3*k),(x-w*.72,by-h-20*k),(x+6*k,by-h-30*k),(x+w*.98,by-h-19*k),(x+w*1.12,by-h+1*k)])),R('163a68','245a94','3a80be','6cacdc'),14*k); line(a,[(x-w*.94,by-h+2*k),(x+5*k,by-h+5*k),(x+w*1.18,by-h-1*k)],3*k,(248,244,232),OL); disk(a,x+6*k,by-h-32*k,7*k,7*k,(248,244,232),ol=OL)
        line(a,[(x-w,by-7*k),(x,by-3*k),(x+w+9*k,by-12*k)],4*k,(214,64,78),OL); line(a,[(x+w*.5,by-4*k),(x+w*.6,by+11*k)],4*k,(214,64,78),OL)
    ey=by-h*.60
    for s in (-1,1):
        cx=x+s*12*k
        if kind=='siap': disk(a,cx,ey,6*k,7*k,(255,253,246),ol=DK); disk(a,cx+1*k,ey-2*k,3.2*k,3.8*k,DK); disk(a,cx+2*k,ey-3.4*k,1.2,1.2,(255,255,255))
        elif kind=='sedih': disk(a,cx,ey,6*k,7*k,(255,253,246),ol=DK); disk(a,cx,ey+2.2*k,3.2*k,3.6*k,DK); line(a,[(cx-s*6*k,ey-11*k),(cx+s*6*k,ey-7*k)],1,DK)
        else: line(a,[(cx-6*k,ey+1),(cx,ey-4*k),(cx+6*k,ey+1)],1,DK)
        disk(a,x+s*22*k,ey+8*k,4*k,2.6*k,(248,146,92))
    my=ey+12*k
    if kind=='sedih': line(a,[(x-6*k,my+3*k),(x,my-1*k),(x+6*k,my+3*k)],1,DK)
    else: shape(a,closed([(x-7*k,my-2*k),(x,my-1*k),(x+7*k,my-2*k),(x+4*k,my+5*k),(x-4*k,my+5*k)]),(150,36,48),DK)
    for s,g in ((-1,L),(1,Rr)):
        if g is None: g=(x+s*(w+12*k)+(8*k if s>0 else 0),by-10*k)
        line(a,[(x+s*w*(1. if s<0 else 1.25),by-h*.36),(x+s*(w+8*k),by-h*.2),g],3*k,rgb(BUT[2]),OL); disk(a,*g,5*k,5*k,(214,64,78) if salju else rgb(BUT[3]),ol=OL)
# ---------------------------------------------------------------- kru darah dengan pengering rambut
def kru(a,x,y,r,s,t,on=1.):
    """s = arah tiupan (+1 kanan)"""
    blob(a,ell(x,y,r,r*.94),RED,r*.8); disk(a,x-s*r*.30,y+r*.32,r*.30,r*.22,rgb(RED[1]))
    m=ell(x,y-r*.56,r*.86,r*.56)&(YY<y-r*.46); blob(a,m,R('b87818','eab030','ffd860','fff0a8'),r*.5); line(a,[(x-r*1.0,y-r*.46),(x+r*1.0,y-r*.46)],2,(255,216,96),OL)
    for q in (-1,1): disk(a,x+s*r*.18+q*r*.27,y-r*.10,r*.17,r*.21,(255,253,246),ol=DK); disk(a,x+s*r*.26+q*r*.27,y-r*.08,r*.09,r*.12,DK)
    line(a,[(x+s*r*.02,y+r*.26),(x+s*r*.20,y+r*.36),(x+s*r*.40,y+r*.26)],1,DK)
    hx,hy=x+s*r*1.45,y+r*.12; line(a,[(x+s*r*.8,y+r*.34),(hx-s*3,hy+r*.52)],2,rgb(RED[2]),OL); shape(a,[(hx-s*5,hy),(hx+s*2,hy),(hx-s*1,hy+r*.72),(hx-s*8,hy+r*.72)],(70,60,110),OL)
    blob(a,ell(hx,hy-1,r*.42,r*.36),R('4a3a80','6e58ac','9a84d4','c8b8f0'),r*.3); shape(a,[(hx+s*r*.3,hy-r*.22),(hx+s*r*.82,hy-r*.30),(hx+s*r*.82,hy+r*.26),(hx+s*r*.3,hy+r*.18)],(236,232,244),OL)
    if on>0:
        for i in range(5):
            u=(t*1.5+i/5)%1; px=hx+s*(r*.95+u*46); py=hy+math.sin(u*7+i*2+t*3)*5*u+(i%3-1)*8*u; disk(a,px,py,2.2+3.4*u,2+2.6*u,(226,64,58) if i%2 else (255,252,232),al=.9*on*(1-u*.8))
# ---------------------------------------------------------------- dunia vertikal: kerongkongan lalu lambung
TB=1000; TW=TB+H                                                          # tinggi perosotan; tinggi dunia
def cx_(y): return 180+44*np.sin(np.asarray(y)/118.+.6)*np.clip((TB+40-np.asarray(y))/160.,0,1)
AIR=376                                                                   # permukaan air di layar lambung
@lru_cache(None)
def dunia():
    y,x=np.mgrid[0:TW,0:W]; a=np.zeros((TW,W,3),np.uint8); n=np.random.RandomState(4).rand(TW,W)
    lum=.42+.14*np.sin(x*.05+np.sin(y*.02)*2)+.10*np.sin(y*.045+x*.03); a[:]=R('3a1a40','4c2450','603060','743c6c')[np.clip(np.round(lum*3+bayer(x,y)*.8),0,3).astype(int)]; a[n<.012]=(148,84,120)
    for i in range(15):                                                   # tulang belakang samar di kiri, rusuk di kanan
        yy=40+i*74
        if yy<TB-60: blob(a,((x-22)/20.)**2+((y-yy)/24.)**2<=1,R('6a4a6c','84607e','9c7a90','b494a2'),14,ol=(44,18,50)); m=((x-350)/26.)**2+((y-yy-26)/12.)**2<=1; blob(a,m,R('6a4a6c','84607e','9c7a90','b494a2'),9,ol=(44,18,50))
    c=cx_(y); d=np.abs(x-c); lam=y>TB+24
    blob(a,(d<66)&(y<TB+70),R('6c1c38','98304a','c44c5c','e47472','f6a08e'),18,tex=lambda X,Y:.10*np.sin(Y*.42+np.abs(X-cx_(Y))*.06))
    # lambung: rongga besar dengan lipatan
    out=((x-180)/178.)**2+((y-(TB+330))/300.)**2<=1; blob(a,out,R('6c1c38','98304a','c44c5c','e47472','f6a08e'),24,tex=lambda X,Y:.08*np.sin(X*.3+Y*.3))
    inn=((x-180)/150.)**2+((y-(TB+322))/262.)**2<=1; ang=np.arctan2(y-(TB+322),x-180); rr=np.hypot((x-180)/150.,(y-(TB+322))/262.)
    lum=.80-.34*rr**3+.12*np.sin(ang*26+np.sin(rr*9)*1.2)*rr; k=np.clip(np.round(lum*5+bayer(x,y)*.8),0,5).astype(int); a[inn]=R('8a3048','b04c54','d47060','ee9674','fbbc92','ffdcb4')[k][inn]
    ch=(d<40)&(y<TB+74); lum=.34+.5*np.clip(1-np.abs(x-c-8)/40.,0,1)+.07*np.sin(y*.21); k=np.clip(np.round(lum*4+bayer(x,y)*.8),0,4).astype(int); a[ch]=R('5a1834','82283e','ae4452','d2686a','f0948a')[k][ch]
    return a
def air(a,y0,cold,t,deep=(0,0)):
    """air lambung di layar; y0 permukaan; cold 0..1 warna dingin"""
    wv=y0+2.2*np.sin(XX/19.+t*3)+1.4*np.sin(XX/9.-t*4.3); inn=(((XX-180)/150.)**2+((YY-322)/262.)**2<=1); m=inn&(YY>wv)
    c1=np.array(mix((250,170,110),(86,186,226),cold)); c2=np.array(mix((214,112,84),(30,92,168),cold)); b=4*cold*(1-cold)*np.array([34,-14,34]); c1=np.clip(c1+b,0,255); c2=np.clip(c2+b,0,255); u=np.clip((YY-y0)/210.+bayer(XX,YY)*.12,0,1); u=(np.round(u*5)/5)[...,None]; a[m]=(a*.18+(c1*(1-u)+c2*u)*.82)[m].astype(np.uint8)
    a[inn&(YY>wv)&(YY<wv+3)]=mix((255,232,196),(226,250,255),cold)
    for i in range(7): x=70+(i*37+t*14)%220; y=y0+26+(i*41)%120; q=inn&(np.abs(YY-y)<1)&(np.abs(XX-x)<9+i%3*4); a[q]=mix((255,206,150),(150,220,244),cold)
def jam(a,x,y,r,u):
    disk(a,x,y,r,r,(250,246,232),ol=OL); disk(a,x,y,r-4,r-4,(255,253,244))
    for i in range(12): q=i*math.pi/6; disk(a,x+math.cos(q)*(r-7),y+math.sin(q)*(r-7),1.2,1.2,DK)
    q=u*2*math.pi-math.pi/2; w=[(x,y)]+[(x+math.cos(v)*(r-8),y+math.sin(v)*(r-8)) for v in np.linspace(-math.pi/2,q,24)]
    if u>.02: tint(a,pmask(a,w),(250,150,96),.7)
    line(a,[(x,y),(x+math.cos(q)*(r-9),y+math.sin(q)*(r-9))],1,(206,52,60)); disk(a,x,y,3,3,DK)
# ---------------------------------------------------------------- termometer raksasa
ty=lambda T: 108+(40-T)*7.6
@lru_cache(None)
def _skala():
    a=np.zeros((H,W,3),np.uint8); lv=np.clip(np.round((YY-60)/380*6+bayer(XX,YY)*.9),0,6).astype(int); a[:]=R('b4504c','9c4a60','7a4470','584480','3e5494','3a78b0','5ca4cc')[lv]
    m=YY>438+5*np.sin(XX/31.)+3*np.sin(XX/12.); blob(a,m,R('86b8d8','b4dcee','d8f2fa','f6fdff'),30,ol=(46,96,146))
    lt=YY>482+4*np.sin(XX/23.+1)+2*np.sin(XX/7.); lv=np.clip(np.round((YY-480)/150*4+bayer(XX,YY)*.9),0,4).astype(int); a[lt]=R('3c86b8','30709e','285c8a','204a76','1a3c64')[lv][lt]; a[lt&~np.roll(lt,7,0)]=(126,188,220); a[lt&~np.roll(lt,2,0)]=(46,96,146)
    for x,yy,w in ((250,560,34),(110,590,26),(300,612,22),(40,556,18)): a[yy:yy+2,x-w:x+w]=(92,160,200)
    for x,r in ((14,26),(330,40)): blob(a,ell(x,448,r,20)&(YY<460),R('86b8d8','b4dcee','d8f2fa','f6fdff'),12,ol=None)
    b=R('5a86b0','86b4d4','b4dcee','e4f8ff'); blob(a,pmask(a,closed([(214,ty(10)+2),(360,ty(10)),(372,ty(10)+30),(330,ty(10)+58),(258,ty(10)+44),(216,ty(10)+20)])),b,16,ol=(34,64,118)); line(a,[(216,ty(10)+1),(290,ty(10)-1),(360,ty(10))],3,(248,254,255))      # tebing salju
    for x,h in ((236,24),(262,16),(296,26),(326,18)): shape(a,[(x-5,ty(10)+34),(x+5,ty(10)+34),(x,ty(10)+44+h)],(196,236,248),(34,64,118))
    return a
def skala(T,t):
    a=_skala().copy(); x=92
    for i in range(16): u=(t*.12+i*.137)%1; px=(i*61+14*math.sin(t+i))%W; py=250+u*200; disk(a,px,py,1.6,1.6,(236,248,255),al=min(1,(py-250)/70.))
    m=(np.abs(XX-x)<21)&(YY>88)&(YY<420)|ell(x,88,21,21)|ell(x,428,36,36); blob(a,m,R('8a94b8','bcc6dc','e2e8f2','fafcff'),14)
    g=(np.abs(XX-x)<11)&(YY>92)&(YY<420)|ell(x,428,27,27); a[g]=(62,50,92); mk=g&(YY>ty(T)); k=prog(T,37,21); hot=np.array(mix((70,150,226),(236,64,70),prog(T,20,36))); a[mk]=hot; a[mk&(XX<x-5)&(YY<416)]=np.clip(hot*.78,0,255).astype(np.uint8); disk(a,x+8,418,6,5,(255,226,220))
    a[mk&(YY<ty(T)+3)]=(255,240,230)
    for d in range(0,41,2):
        y=int(round(ty(d))); w=9 if d%10==0 else 5; a[y:y+2,x+12:x+12+w]=(62,50,92)
    return a
def garis(a,T,k,col):
    """garis penanda putus-putus dari termometer ke kanan"""
    y=int(round(ty(T))); x1=int(116+k*92)
    for x in range(116,x1,10): a[y-1:y+2,x:x+6]=col; a[y+2:y+3,x:x+6]=DK
# ---------------------------------------------------------------- layar belah: sepeda statis
def ik2(p,q,l1,l2,s=1):
    d=np.subtract(q,p); D=max(min(float(np.hypot(*d)),l1+l2-.5),1.); u=d/np.hypot(*d); c=(l1*l1-l2*l2+D*D)/(2*D); h=math.sqrt(max(l1*l1-c*c,0)); return np.array(p)+u*c+np.array([u[1],-u[0]])*h*s
@lru_cache(None)
def _ruang(kind):
    a=np.zeros((H,W,3),np.uint8); a[:]=(222,120,84) if kind else (62,124,168); a[((XX//30)%2==0)]=(228,130,90) if kind else (70,134,178)
    a[YY>160]=(146,66,62) if kind else (40,78,122); a[(YY>157)&(YY<=160)]=(250,220,170) if kind else (198,232,244); a[(YY>160)&((XX+(YY-160)*2)%64<2)]=(124,52,54) if kind else (32,62,104)
    shape(a,[(16,30),(98,30),(98,104),(16,104)],(250,240,222),OL); shape(a,[(21,35),(93,35),(93,99),(21,99)],(255,206,112)); return a
def sepeda(kind,p,t,capek=0.,henti=False,isi=1.):
    """satu panel 360x190. kind 1 = minum hangat, 0 = minum dingin; p putaran kayuh"""
    a=_ruang(kind).copy(); [shape(a,[(57+math.cos(q)*20,67+math.sin(q)*20),(57+math.cos(q+.16)*28,67+math.sin(q+.16)*28),(57+math.cos(q+.32)*20,67+math.sin(q+.32)*20)],(255,240,170)) for q in t*.5+np.arange(8)*math.pi/4]; disk(a,57,67,17,17,(255,246,190),ol=(240,150,60)); line(a,[(57,35),(57,99)],1,(250,240,222)); line(a,[(21,67),(93,67)],1,(250,240,222))
    bx,by=160,140; disk(a,bx+10,170,86,6,(40,20,40),al=.4); FR=(48,44,78)
    line(a,[(bx-52,168),(bx+92,168)],4,FR,OL); hip=np.array([bx-30,82.]); hd=np.array([bx+52,66.])
    line(a,[(bx-14,168),(bx-34,94)],4,(236,232,240),OL); line(a,[(bx+66,168),(bx+54,70)],4,(236,232,240),OL); line(a,[(bx-18,152),(bx+62,130)],5,(236,232,240),OL); line(a,[(bx-48,90),(bx-16,88)],5,FR,OL)
    fx,fy=bx+62,142; disk(a,fx,fy,25,25,FR,ol=OL); disk(a,fx,fy,19,19,(110,108,150)); 
    for i in range(3): q=p*2*math.pi*1.7+i*2.094; line(a,[(fx,fy),(fx+math.cos(q)*18,fy+math.sin(q)*18)],1,FR)
    disk(a,fx,fy,5,5,(240,190,80),ol=OL); line(a,[(bx+54,70),(bx+42,58),(bx+62,54)],3,FR,OL)
    lean=ease(capek)*26 if henti else 3*capek; bob=1.2*math.sin(p*4*math.pi); sh=np.array([bx+20+lean*.6,50+lean*.7+bob]); hand=np.array([bx+50,56.])
    def kaki(ph,r1,r2,sock):
        q=ph*2*math.pi; ped=np.array([bx+math.cos(q)*17,by+math.sin(q)*17]); an=ped+(-3,-7); kn=ik2(hip,an,42,40,1); tub(a,[tuple(hip),tuple(kn)],11,r1); tub(a,[tuple(kn),tuple(an)],8,r2); blob(a,pmask(a,closed([tuple(ped+(-11,-9)),tuple(ped+(2,-9)),tuple(ped+(15,-2)),tuple(ped+(14,3)),tuple(ped+(-11,3))])),sock,5); line(a,[tuple(ped+(-7,5)),tuple(ped+(9,5))],1,FR)
    dk=(JER*.68).astype(np.uint8); kaki(p+.5,dk,dk,R('8a8aa0','b4b4c4','d0d0da')); disk(a,bx,by,8,8,(240,190,80),ol=OL)
    kaki(p,JER,JER,R('a8a8b8','dadae2','f6f6f6','ffffff')); tub(a,[tuple(hip),((hip[0]+sh[0])/2-5,(hip[1]+sh[1])/2-2),tuple(sh)],18,R('8c3a50','c85c6a','f2f0ee','ffffff') if False else JER)
    el=ik2(sh,hand,28,28,-1); tub(a,[tuple(sh+(2,4)),tuple(el),tuple(hand)],7,JER); disk(a,*hand,6,6,rgb(SKIN[3]),ol=OL)
    hx,hy=sh[0]+13+lean*.25,sh[1]-20+lean*.3
    blob(a,pmask(a,closed([(hx-24,hy-2),(hx-14,hy-23),(hx+6,hy-25),(hx+18,hy-14),(hx+15,hy+17),(hx+8,hy+36),(hx-14,hy+44),(hx-34,hy+36),(hx-26,hy+18)])),HIJ,16)
    blob(a,pmask(a,closed([(hx+3,hy-15),(hx+15,hy-15),(hx+20,hy-4),(hx+24,hy+2),(hx+20,hy+6),(hx+19,hy+14),(hx+10,hy+18),(hx+1,hy+10),(hx-1,hy-4)])),SKIN,10,amb=.05)
    if henti: [line(a,[(hx+8,hy-6+q*3),(hx+15,hy-3-q*3)],1,DK) for q in (-1,1)]; disk(a,hx+17,hy+11,3,4,(140,30,46),ol=DK); disk(a,hx+19,hy+15,2.4,4,(244,120,120))
    else: 
        disk(a,hx+12,hy-3,4,5,(255,253,248),ol=DK); disk(a,hx+13.5,hy-2.5,2,3,DK)
        if capek>.45: disk(a,hx+17,hy+10,2.6,3.4,(140,30,46),ol=DK); line(a,[(hx+7,hy-12),(hx+16,hy-9)],1,DK)
        else: line(a,[(hx+11,hy+9),(hx+15,hy+11),(hx+19,hy+8)],1,DK)
    ns=int(round(1+capek*6))
    for i in range(ns): u=(t*1.3+i*.29)%1; disk(a,hx-14+i*7-u*16*(1 if i%2 else -1),hy-28-u*14+u*u*34,2.4,3.4,(206,240,252),ol=(44,104,140))
    # gelas di samping sepeda
    x,y=290,128; line(a,[(x,y+22),(x,168)],3,(236,232,240),OL); line(a,[(x-22,y+22),(x+22,y+22)],3,(236,232,240),OL); gelas2(a,x,y,kind,t); return a
def gelas2(a,x,y,hot,t):
    g=pmask(a,[(x-15,y-24),(x+15,y-24),(x+12,y+18),(x-12,y+18)]); a[grow(g)&~g]=OL; a[g]=(238,232,226) if hot else (206,236,246); w=g&(YY>y-15); a[w]=(240,176,120) if hot else (84,172,224)
    if not hot: [shape(a,[(x+dx-6,y+dy-5),(x+dx+5,y+dy-6),(x+dx+6,y+dy+5),(x+dx-5,y+dy+6)],(222,246,252),(92,158,196)) for dx,dy in ((-5,-12),(6,-9))]
    else:
        for i in (-1,1): line(a,[(x+i*6+3*math.sin(t*4+j*1.3+i),y-30-j*5) for j in range(4)],1,(255,240,226))
