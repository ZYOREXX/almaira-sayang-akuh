"""Tokoh dan latar episode 4: Si Lemak, awan CO2, tetes air, oksigen, muffin, wajah pelari dari dekat, dan tempat-tempatnya."""
import os, sys, math
from functools import lru_cache
HERE=os.path.dirname(os.path.abspath(__file__))
for p in ('kram-olahraga','nyeri-perut-samping'): sys.path.insert(0,os.path.join(HERE,'..','..',p,'src'))
from bentuk import *
import pelari as P, dalam as D
YY,XX=np.mgrid[0:H,0:W]
FAT=R('9a5418','cf8426','efae3c','fbd062','ffe694','fff6cc'); CLD=R('6f86a0','9fb4c8','c6d6e2','e2ecf2','f8fcfd'); WTR=R('1e5a96','2f84c4','56aee4','94d6f6','dcf6ff')
OXY=R('8c1f3c','c0344c','e65c62','fa9288','ffd0c0'); DK=(52,28,40)
rgb=lambda c: tuple(int(v) for v in c)
def ell(x,y,rx,ry): return ((XX-x)/rx)**2+((YY-y)/ry)**2<=1
def face(a,x,y,r,kind,look=(0,0),blush=(250,140,96)):
    """wajah yang sama untuk Si Lemak dan awannya, supaya kelihatan itu orang yang sama"""
    e=r*.36; er=r*.20
    if blush is not None:
        for s in (-1,1): disk(a,x+s*r*.60,y+r*.16,r*.13,r*.08,blush)
    for s in (-1,1):
        cx,cy=x+s*e,y-r*.10
        if kind in ('senang','lega'): line(a,[(cx-er*.8,cy+er*.3),(cx,cy-er*.5),(cx+er*.8,cy+er*.3)],1,DK)
        elif kind=='ngantuk': line(a,[(cx-er*.8,cy),(cx,cy+er*.5),(cx+er*.8,cy)],1,DK)
        elif kind=='kejepit': line(a,[(cx-s*-er*.8,cy-er*.8),(cx-s*er*.6,cy)],1,DK); line(a,[(cx-s*er*.6,cy),(cx+s*er*.8,cy+er*.8)],1,DK)
        else:
            k=1.25 if kind=='kaget' else 1.; disk(a,cx,cy,er*k,er*1.12*k,(255,253,246),ol=DK)
            q=.38 if kind=='kaget' else .62; disk(a,cx+look[0]*er*.4,cy+look[1]*er*.4,er*q,er*q,DK); disk(a,cx+look[0]*er*.4+1,cy+look[1]*er*.4-1,max(er*.18,.8),max(er*.18,.8),(255,255,255))
    my=y+r*.30
    if kind=='senang': m=closed([(x-r*.22,my-r*.06),(x,my-r*.02),(x+r*.22,my-r*.06),(x+r*.13,my+r*.17),(x-r*.13,my+r*.17)]); shape(a,m,(150,36,48),DK); disk(a,x,my+r*.11,r*.09,r*.05,(244,116,112))
    elif kind in ('kaget','kejepit'): disk(a,x,my+r*.05,r*.15,r*.19,(130,28,44),ol=DK); disk(a,x,my+r*.14,r*.09,r*.07,(244,116,112))
    elif kind=='sebal': line(a,[(x-r*.18,my+r*.10),(x,my),(x+r*.18,my+r*.10)],1,DK)
    else: line(a,[(x-r*.17,my-r*.02),(x,my+r*.08),(x+r*.17,my-r*.02)],1,DK)
def koper(a,x,y,k=1.):
    line(a,[(x-6*k,y-24*k),(x-6*k,y-31*k),(x+6*k,y-31*k),(x+6*k,y-24*k)],1,(90,48,36),OL)
    blob(a,pmask(a,[(x-17*k,y-24*k),(x+17*k,y-24*k),(x+17*k,y),(x-17*k,y)]),R('5a2a30','843c3c','b05248','cc7058','e49a78'),6)
    for s in (-1,1): shape(a,[(x+s*10*k-2,y-24*k),(x+s*10*k+2,y-24*k),(x+s*10*k+2,y),(x+s*10*k-2,y)],(244,206,120))
def lemak(a,x,y,r,kind='senang',sx=1.,sy=1.,L=None,Rr=None,walk=None,look=(0,0),bag=False):
    """Si Lemak. x,y = tengah badan; L,Rr = posisi tangan; walk = fase langkah atau None"""
    ft=y+r*sy*.92
    if walk is not None:
        for s in (-1,1):
            q=math.sin(2*math.pi*walk+(0 if s>0 else math.pi)); u=max(0,math.cos(2*math.pi*walk+(0 if s>0 else math.pi)))
            fx,fy=x+s*r*.28+q*r*.30,ft+r*.32-u*r*.18; line(a,[(x+s*r*.28,ft-r*.1),(fx,fy)],max(r*.07,1),rgb(FAT[1]),OL); disk(a,fx+r*.10,fy,r*.21,r*.11,(120,62,34),ol=OL)
    if bag: koper(a,x-r*1.28,ft+r*.38,r/44)
    pts=[(x+px*r*sx,y+py*r*sy) for px,py in ((0,-1.02),(.52,-.88),(.90,-.42),(1.02,.16),(.86,.68),(.46,.94),(0,1.),(-.46,.94),(-.86,.68),(-1.02,.16),(-.90,-.42),(-.52,-.88))]
    m=pmask(a,closed(pts)); blob(a,m,FAT,r*.85)
    disk(a,x+r*.46*sx,y-r*.60*sy,r*.15,r*.09,(255,252,232))
    line(a,[(x-r*.05,y-r*sy),(x-r*.10,y-r*sy*1.20),(x+r*.10,y-r*sy*1.28),(x+r*.14,y-r*sy*1.12)],1,rgb(FAT[2]),OL)     # jambul
    face(a,x+look[0]*r*.10,y,r,kind,look)
    for s,g in ((-1,L),(1,Rr)):
        if g is None: g=(x+s*r*1.16,y+r*.42)
        s0=(x+s*r*.90*sx,y+r*.12); mid=((s0[0]+g[0])/2+s*r*.10,(s0[1]+g[1])/2+r*.10); line(a,[s0,mid,g],max(r*.08,1),rgb(FAT[2]),OL); disk(a,g[0],g[1],r*.15,r*.15,rgb(FAT[3]),ol=OL)
def awan(a,x,y,r,kind='lega',al=1.,teks=False,look=(0,0)):
    """awan CO2: karbon dioksida, wujud baru Si Lemak"""
    if r<1.5: return
    if al<1: b=a.copy(); awan(b,x,y,r,kind); a[:]=(a*(1-al)+b*al).astype(np.uint8); return
    m=ell(x,y-r*.18,r*.74,r*.66)|ell(x-r*.70,y+r*.16,r*.50,r*.44)|ell(x+r*.70,y+r*.14,r*.52,r*.46)|ell(x,y+r*.30,r*.86,r*.36)
    if r<9: a[grow(m)&~m]=(70,92,120); a[m]=CLD[3]; a[m&(YY>y+r*.2)]=CLD[2]; return
    blob(a,m,CLD,r*.5,ol=(56,76,104))
    if kind: face(a,x,y+r*.02,r*.86,kind,look,(244,170,170) if r>14 else None)
def tetes(a,x,y,r,kind=None):
    m=pmask(a,closed([(x,y-r*1.5),(x+r*.55,y-r*.5),(x+r*.95,y+r*.25),(x+r*.55,y+r*.92),(x,y+r*1.05),(x-r*.55,y+r*.92),(x-r*.95,y+r*.25),(x-r*.55,y-r*.5)])); blob(a,m,WTR,max(r*.8,2),ol=(18,52,96))
    if r>7: disk(a,x+r*.38,y-r*.25,r*.14,r*.24,(244,254,255))
    if kind: face(a,x,y+r*.2,r*.85,kind,blush=None)
def oksigen(a,x,y,r,an=0.,kind='senang'):
    dx,dy=math.cos(an)*r*.72,math.sin(an)*r*.72
    for s in (1,-1): blob(a,ell(x+s*dx,y+s*dy,r,r),OXY,r*.9)
    if kind: face(a,x,y,r*1.15,kind,blush=None)
def muffin(a,x,y,k=1.,f=None,kind='senang'):
    if f is not None:
        for s in (0,.5):
            q=math.sin(2*math.pi*(f+s)); u=max(0,math.cos(2*math.pi*(f+s))); fx,fy=x+q*15*k,y+52*k-u*12*k; line(a,[(x+q*4*k,y+28*k),(fx,fy)],2,(92,50,36),OL); disk(a,fx+3*k,fy,7*k,4*k,(240,240,236),ol=OL)
    m=pmask(a,[(x-27*k,y+2*k),(x+27*k,y+2*k),(x+20*k,y+33*k),(x-20*k,y+33*k)]); blob(a,m,R('8a3248','b84a5c','dc7078','f49a94','ffc8b8'),10)
    for i in range(-3,4): line(a,[(x+i*7.4*k,y+5*k),(x+i*5.6*k,y+32*k)],0,(160,60,80))
    m=ell(x,y-7*k,31*k,20*k)|ell(x-16*k,y+1*k,17*k,11*k)|ell(x+16*k,y+1*k,17*k,11*k); blob(a,m,R('6a3418','96522a','c07a3c','dea258','f4c884'),15*k)
    for px,py in ((-14,-16),(-2,-23),(13,-17),(23,-6),(-24,-5)): disk(a,x+px*k,y+py*k,2.6*k,2.2*k,(74,34,30))
    face(a,x,y+1*k,25*k,kind)
def petir(a,x,y,r,al=1.):
    if al<=0: return
    shape(a,[(x+q*r,y+w*r) for q,w in ((.25,-1),(-.55,.15),(-.05,.15),(-.25,1),(.6,-.2),(.08,-.2))],(255,226,84),OL)
def silang(a,x,y,k,r=34):
    """cap X merah, mendarat membesar lalu pas"""
    if k<=0: return
    r=r*(1+1.1*(1-min(k,1)))
    for c,w in ((OL,7),((250,246,232),6),((222,56,60),4)):
        for s in (-1,1): stroke(a,np.linspace((x-r,y-s*r),(x+r,y+s*r),int(r*3)),w,c)
# ---------------------------------------------------------------- wajah pelari dari dekat
def wajah(a,c,s=1.9,mulut='biasa',pipi=0.,mata='biasa',buka=1.,sw=0.,tilt=0.,t=0.):
    """kepala dan bahu menghadap kanan; titik wajahnya sama dengan pelari episode 3"""
    co,si=math.cos(tilt)*s,math.sin(tilt)*s; Q=lambda pts:[(c[0]+x*co-y*si,c[1]+x*si+y*co) for x,y in pts]; cx,cy=c; SK=P.SK
    blob(a,pmask(a,closed([(cx-190,660),(cx-176,cy+215),(cx-124,cy+166),(cx-66,cy+134),(cx-18,cy+110),(cx+22,cy+118),(cx+58,cy+150),(cx+78,cy+210),(cx+84,660)])),P.SH,46)
    blob(a,pmask(a,closed(Q([(-20,12),(-22,44),(-30,64),(-4,74),(20,66),(16,46),(18,30)]))),(SK*np.array([.86,.80,.82])).astype(np.uint8),30)
    line(a,Q([(-34,62),(-16,74),(6,76),(24,66)]),3,rgb(P.COR[3]),OL)
    line(a,[(cx+34,cy+165),(cx+26,cy+215),(cx+30,660)],1,rgb(P.SH[1])); line(a,[(cx-70,cy+185),(cx-60,cy+240),(cx-64,660)],1,rgb(P.SH[1]))
    for i,(ln,dy) in enumerate(((44,0),(34,9))): line(a,Q([(-43-ln*k,-12+dy*k+7*k*math.sin(4*math.pi*sw-k*3.2+i)) for k in (0,.33,.66,1)]),3,rgb(P.BAND[2-i]),OL)
    p=pipi; skin=[(8,-46),(24,-40),(31,-28),(33,-17),(31,-9),(36,0),(42,8),(38,14),(33+2*p,16),(36+3*p,21),(34+4*p,27),(33+5*p,33),(33+5*p,41),(25+3*p,49),(12,48+3*p),(0,41+3*p),(-10,31),(-17,18),(-20,-4),(-18,-32),(-4,-47)]
    blob(a,pmask(a,closed(Q(skin))),SK,14*s)
    if p>.05: blob(a,pmask(a,closed(Q([(20+math.cos(u)*(9+5*p),29+math.sin(u)*(8+5*p)) for u in np.linspace(0,2*np.pi,9)[:-1]]))),SK[1:],12*s,ol=None,amb=.06); disk(a,*Q([(20,28)])[0],5*s*p,3*s*p,(246,148,124))
    blob(a,pmask(a,closed(Q([(32,-30),(33,-43),(24,-54),(8,-61),(-14,-61),(-33,-51),(-45,-33),(-47,-10),(-42,8),(-33,20),(-24,19),(-19,8),(-17,-4),(-9,-8),(-4,-20),(12,-26)]))),P.HAIR,11*s)
    for q in ([(24,-50),(6,-52),(-12,-46)],[(16,-56),(-6,-57),(-22,-50)],[(-24,-46),(-34,-34),(-38,-22)],[(-36,-2),(-33,8),(-28,13)]): line(a,Q(q),1,rgb(P.HAIR[4]))
    blob(a,pmask(a,Q([(34,-32),(33,-20),(-4,-12),(-45,-5),(-48,-17),(-6,-25)])),P.BAND,5*s)
    blob(a,pmask(a,closed(Q([(-15,-7),(-7,-10),(0,-4),(-2,6),(-8,14),(-14,8)]))),SK,4*s); line(a,Q([(-10,-3),(-5,2),(-8,8)]),1,rgb(SK[1]))
    ex,ey=Q([(22,-3)])[0]
    if mata=='melotot':
        disk(a,ex,ey,8.5*s*.8,9.5*s*.8,(253,251,244),ol=DK); disk(a,ex+3*s,ey+2.5*s,2.3*s,2.6*s,DK); disk(a,ex+3*s+1,ey+1.6*s,1.4,1.4,(255,255,255)); line(a,Q([(10,-18),(20,-21),(31,-17)]),2,(66,34,34))
    elif mata=='pusing':
        th=np.linspace(0,5*np.pi,90); rr=th/(5*np.pi)*7.5*s*.8; disk(a,ex,ey,8.5*s*.8,9*s*.8,(253,251,244),ol=DK); stroke(a,np.stack([ex+rr*np.cos(th+t*9),ey+rr*np.sin(th+t*9)],1),0,DK); line(a,Q([(11,-14),(21,-18),(31,-13)]),2,(66,34,34))
    elif mata=='merem': line(a,Q([(14,-3),(22,1),(30,-3)]),1,DK); line(a,Q([(12,-14),(21,-17),(31,-14)]),2,(66,34,34))
    else: disk(a,ex,ey,6*s*.8,6.5*s*.8,(253,251,244),ol=DK); disk(a,ex+2*s,ey+.6*s,2.6*s,3.2*s,DK); disk(a,ex+2.4*s,ey-.6*s,1.4,1.4,(255,255,255)); line(a,Q([(11,-14),(21,-17),(31,-13)]),2,(66,34,34))
    m=Q([(35+4*p,27)])[0]
    if mulut=='tiup': disk(a,m[0]-1,m[1],3.2*s*buka,3.8*s*buka,(110,26,40),ol=DK)
    elif mulut=='senyum': line(a,Q([(20,26),(28,31),(35,25)]),1,DK)
    elif mulut=='biasa': line(a,Q([(24,28),(35,27)]),1,DK)
    return m
def keluar(a,m,x,y,r,kind,t):
    """Si Lemak terjepit di mulut: badan melar dari bibir"""
    mx,my=m; disk(a,mx-4,my,11,17,(110,26,40),ol=DK)
    top=spline([(mx-8,my-12),(mx+8,my-12),(lerp(mx,x,.45),lerp(my,y,.4)-r*.62),(x-r*.35,y-r*.92),(x+r*.2,y-r)]); bot=spline([(x+r*.2,y+r),(x-r*.35,y+r*.92),(lerp(mx,x,.45),lerp(my,y,.4)+r*.62),(mx+8,my+12),(mx-8,my+12)])
    m1=poly_mask(H,W,np.concatenate([top,bot]))|ell(x,y,r,r); blob(a,m1,FAT,r*.8); disk(a,x+r*.44,y-r*.58,r*.16,r*.10,(255,252,232)); face(a,x+r*.08,y,r,kind,(.7,-.2))
    line(a,[(x-r*.05,y-r),(x-r*.10,y-r*1.2),(x+r*.10,y-r*1.28),(x+r*.14,y-r*1.12)],1,rgb(FAT[2]),OL)
    for s in (-1,1): blob(a,pmask(a,closed([(mx-13,my+s*11),(mx-5,my+s*17),(mx+5,my+s*17),(mx+8,my+s*12),(mx+2,my+s*8),(mx-8,my+s*8)])),R('8a3a3c','b85850','d87a68','f09c84'),5)   # bibir
    for s in (-1,1): q=math.sin(t*13+s)*4; line(a,[(x+r*.1,y+s*r*.95),(x+r*.55,y+s*r*1.25+q),(x+r*.98,y+s*r*1.28-q)],3,rgb(FAT[2]),OL); disk(a,x+r*1.0,y+s*r*1.28-q,r*.15,r*.15,rgb(FAT[3]),ol=OL)
# ---------------------------------------------------------------- 2. kos sel lemak
@lru_cache(None)
def _kos():
    a=np.zeros((H,W,3),np.uint8); a[:]=(120,48,60); n=np.random.RandomState(5).rand(H,W); a[n<.05]=(102,38,52); a[n>.96]=(142,62,70)
    nb=R('a86a34','cc9048','e8b464','f6d088','fde8b4')
    for x,y,r in ((-10,60,74),(120,18,66),(262,30,82),(372,150,70),(-30,214,66),(386,300,62),(-26,372,70),(376,446,76),(-16,540,86),(120,606,78),(258,598,74),(368,600,60)):
        m=ell(x,y,r,r*.97); blob(a,m,nb,24); disk(a,x+(-1 if x>180 else 1)*r*.78,y+r*.30,r*.10,r*.26,(120,66,132),ol=OL)
    m=ell(180,312,166,184); blob(a,m,R('c89248','e6b866','f6d48c','fde6b0','fff2cc'),14); q=ell(180,312,156,174); a[q]=(253,234,186); a[q&((XX//14+YY//14)%2==0)]=(251,228,172)        # wallpaper
    f=q&(YY>404); blob(a,f,R('8a5030','a8683c','c4844c','d89c60'),20,ol=OL,tex=lambda x,y:-.10*((y-404)%14<1)); 
    disk(a,36,300,13,44,(126,70,140),ol=OL); disk(a,39,292,6,28,(170,112,180))                                      # inti sel, terdesak ke tepi
    shape(a,[(222,190),(284,190),(284,238),(222,238)],(130,80,52),OL); shape(a,[(227,195),(279,195),(279,233),(227,233)],(150,212,216)); shape(a,[(227,226),(240,212),(252,224),(264,208),(279,224),(279,233),(227,233)],(96,164,110)) # lukisan
    return a
def kos(t,lampu=0.):
    a=_kos().copy()
    line(a,[(180,140),(180,168)],1,(120,70,50),OL); on=lampu>0 and int(t*5)%2==0
    disk(a,180,176,13,10,(255,70,60) if on else (150,60,60),ol=OL); 
    if on: m=ell(180,312,156,174); tint(a,m,(255,96,80),.20); disk(a,184,172,4,3,(255,220,210))
    return a
def sofa(a,x,y):
    c=R('1e4a5c','2c6a7c','3c8a98','5cacb4','8cd0d0')
    blob(a,pmask(a,closed([(x-78,y-66),(x-60,y-86),(x,y-90),(x+60,y-86),(x+78,y-66),(x+76,y),(x-76,y)])),c,18); blob(a,pmask(a,closed([(x-66,y-34),(x+66,y-34),(x+68,y-2),(x-68,y-2)])),c,12)
def sandaran(a,x,y):
    c=R('1e4a5c','2c6a7c','3c8a98','5cacb4','8cd0d0')
    for s in (-1,1): blob(a,pmask(a,closed([(x+s*62,y-46),(x+s*84,y-50),(x+s*92,y-36),(x+s*88,y),(x+s*66,y)])),c,11); shape(a,[(x+s*70-4,y),(x+s*70+4,y),(x+s*70+3,y+9),(x+s*70-3,y+9)],(90,48,36),OL)
# ---------------------------------------------------------------- 3. lorong pintu
LT=440; JARAK=280
@lru_cache(None)
def _tembok():
    a=np.zeros((H,JARAK,3),np.uint8); a[:]=(150,58,74); y,x=np.mgrid[0:H,0:JARAK]
    a[((x//20)%2==0)]=(158,66,80); a[y>330]=(112,40,60); a[(y>326)&(y<=332)]=(232,188,120); a[(y>330)&(x%35<2)]=(92,30,50); a[y>LT-6]=(232,188,120); a[y>=LT]=(96,50,58)
    a[(y>=LT)&(((x+(y-LT)*2)//35+(y-LT)//24)%2==0)]=(112,62,66); a[(y>=LT)&(y<LT+2)]=OL; a[y<64]=(122,44,62); a[(y>=64)&(y<68)]=(232,188,120)
    return a
def tembok(cam): return np.tile(_tembok(),(1,4,1))[:,int(cam)%JARAK:int(cam)%JARAK+W].copy()
def pintu(a,x,jenis,o,t=0.):
    """pintu setinggi 170; o = seberapa terbuka"""
    if x<-120 or x>W+120: return
    y0=LT-176; shape(a,[(x-52,y0-8),(x+52,y0-8),(x+52,LT),(x-52,LT)],(236,200,140),OL); inn=pmask(a,[(x-43,y0),(x+43,y0),(x+43,LT),(x-43,LT)])
    a[inn]={'air':(24,72,116),'wc':(74,110,120),'otot':(84,20,34)}[jenis]
    b=a.copy()
    if jenis=='air':
        for i in range(16): u=(t*1.6+i*.31)%1; tetes(b,x-36+(i*29)%74,y0-10+u*190,3+i%3)
    elif jenis=='wc':
        for i in range(8): b[(YY>y0+i*22)&(YY<y0+i*22+2)]=(96,134,142)
        c=R('8c98a8','b8c2cc','dce2e6','f4f6f4','ffffff'); blob(b,pmask(b,closed([(x-24,LT-104),(x+24,LT-104),(x+24,LT-56),(x-24,LT-56)])),c,8); blob(b,pmask(b,closed([(x-30,LT-56),(x+30,LT-56),(x+24,LT-26),(x+13,LT-14),(x+15,LT-3),(x-15,LT-3),(x-13,LT-14),(x-24,LT-26)])),c,12); disk(b,x,LT-55,29,7,(250,250,248),ol=OL); disk(b,x,LT-55,21,4,(90,176,206)); disk(b,x+13,LT-94,3,3,(220,180,90),ol=OL)
    else:
        for x_ in range(-40,44,9): line(b,[(x+x_,y0),(x+x_+3,LT)],1,(120,30,42))
        sk=D.MUS; blob(b,pmask(b,closed([(x+40,LT-24),(x-6,LT-14),(x-30,LT-28),(x-34,LT-60),(x-30,LT-104),(x-10,LT-108),(x-8,LT-74),(x+6,LT-84),(x+26,LT-80),(x+46,LT-62)])),sk,18); blob(b,ell(x-22,LT-116,15,14),sk,12); line(b,[(x-8,LT-46),(x+8,LT-56),(x+26,LT-50)],1,rgb(sk[1]))
    a[inn]=b[inn]
    w=86*(1-.86*ease(clamp(o)))                                           # daun pintu berputar di engsel kanan
    x1=x+43; x0=x1-w; k=12*ease(clamp(o))
    shape(a,[(x0,y0-k),(x1,y0),(x1,LT),(x0,LT+k*.6)],(104,66,120),OL)
    if w>24:
        for ya,yb in ((14,74),(92,160)): shape(a,[(x0+w*.14,y0+ya),(x1-w*.14,y0+ya),(x1-w*.14,y0+yb),(x0+w*.14,y0+yb)],(128,86,144),(78,46,96))
        disk(a,x0+w*.10+1,LT-84,3,3,(250,214,110),ol=OL)
    # papan tanda
    yy=y0-46; line(a,[(x,yy+26),(x,y0-8)],2,(236,200,140),OL); disk(a,x,yy,27,27,(250,246,230),ol=OL)
    if jenis=='air': tetes(a,x,yy+3,13)
    elif jenis=='wc': c=(74,92,130); shape(a,[(x-9,yy-17),(x+9,yy-17),(x+9,yy-1),(x-9,yy-1)],c); shape(a,[(x-14,yy+1),(x+14,yy+1),(x+7,yy+11),(x+7,yy+17),(x-7,yy+17),(x-7,yy+11)],c)
    else: blob(a,pmask(a,closed([(x+17,yy+12),(x-6,yy+14),(x-16,yy+6),(x-14,yy-12),(x-5,yy-14),(x-5,yy-1),(x+2,yy-6),(x+12,yy-5),(x+18,yy+2)])),D.MUS,7)
# ---------------------------------------------------------------- 4. dapur sel
@lru_cache(None)
def _dapur():
    a=np.zeros((H,W,3),np.uint8); a[:]=(98,34,46); n=np.random.RandomState(8).rand(H,W); a[n<.05]=(82,26,40); a[n>.96]=(116,44,54)
    for i in range(6):                                                    # lipatan dalam mitokondria
        y=66+i*62; s=1 if i%2 else -1; x0=-20 if s>0 else 380; line(a,[(x0,y),(x0+s*70,y-8),(x0+s*128,y+6),(x0+s*150,y+22),(x0+s*124,y+36),(x0+s*66,y+24),(x0,y+34)],7,(160,66,60),(66,18,34))
    m=YY>LT; blob(a,m,R('5a2430','7a3438','98463e','b05c48'),40,tex=lambda x,y:-.12*(((x+(y-LT)*1.4)//40+(y-LT)//26)%2)); a[(YY>=LT)&(YY<LT+4)]=(240,196,120); return a
def dapur(t,api=1.):
    a=_dapur().copy()
    for x in (112,248): shape(a,[(x-7,LT-34),(x+7,LT-34),(x+10,LT+6),(x-10,LT+6)],(74,78,104),OL)
    for i in range(9):
        h=(22+12*math.sin(t*11+i*2.1))*api; x=126+i*13.5
        for k,c in ((1.,(236,92,48)),(.62,(255,184,64)),(.3,(255,244,180))): 
            if h*k>2: shape(a,[(x-8*k,LT),(x+8*k,LT),(x+5*k,LT-h*k*.6),(x+math.sin(t*9+i)*3,LT-h*k*1.3),(x-5*k,LT-h*k*.6)],c)
    return a
def kuali_belakang(a,x=180,y=356,isi=True):
    disk(a,x,y,92,17,(44,46,66),ol=OL); disk(a,x,y+2,84,13,(250,176,72) if isi else (30,32,48))
    if isi: disk(a,x,y+4,70,9,(255,212,110))
def kuali_depan(a,x=180,y=356):
    m=pmask(a,closed([(x-93,y),(x-88,y+30),(x-60,y+58),(x,y+66),(x+60,y+58),(x+88,y+30),(x+93,y)]))&(((XX-x)/92.)**2+((YY-y)/17.)**2>1)|(pmask(a,[(x-92,y),(x+92,y),(x+88,y+30),(x-88,y+30)])&(((XX-x)/92.)**2+((YY-y)/17.)**2>1)&(YY>y))
    blob(a,m,R('22243a','343850','4c526e','6a7292','98a2bc'),30)
    for s in (-1,1): line(a,[(x+s*92,y+8),(x+s*108,y+6),(x+s*108,y+24),(x+s*88,y+24)],2,(98,104,132),OL)
# ---------------------------------------------------------------- 5. hitungan 10 kg
@lru_cache(None)
def rak():
    a=np.zeros((H,W,3),np.uint8); lv=np.clip(np.round(YY/H*4+bayer(XX,YY)*.8),0,4).astype(int); a[:]=R('16283c','1a3046','1e3850','22405a','264864')[lv]
    for y in (296,392): shape(a,[(22,y),(338,y),(338,y+9),(22,y+9)],(176,116,72),OL); line(a,[(23,y+1),(337,y+1)],0,(226,168,108))
    return a
def toples(a,x,y,isi=1.):
    """1 kg lemak dalam toples; y = dasar"""
    shape(a,[(x-21,y-50),(x+21,y-50),(x+21,y),(x-21,y)],(150,190,204),OL); blob(a,pmask(a,[(x-18,y-42),(x+18,y-42),(x+18,y-3),(x-18,y-3)]),FAT,12,ol=None); shape(a,[(x-23,y-58),(x+23,y-58),(x+23,y-49),(x-23,y-49)],(206,78,70),OL); line(a,[(x-14,y-38),(x-14,y-12)],1,(255,252,232)); face(a,x+1,y-22,17,'biasa',blush=None)
