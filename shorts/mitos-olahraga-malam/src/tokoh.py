"""Tokoh dan tempat episode 6: kasur bersepatu, Mas Melek, Domba, Pak Bulan, bukit malam, dan gedung badan (otak, jantung, suhu)."""
import os, sys, math
from functools import lru_cache
HERE=os.path.dirname(os.path.abspath(__file__))
for p in ('kram-olahraga','nyeri-perut-samping'): sys.path.insert(0,os.path.join(HERE,'..','..',p,'src'))
from bentuk import *
from PIL import Image, ImageDraw
sys.path.insert(0,os.path.join(HERE,'..','..','merek')); import merek
YY,XX=np.mgrid[0:H,0:W]; DK=(34,22,48); INK=(22,24,52)
SKIN=R('7a4434','a4674a','c88a62','e4ac80','f4c89c','fde0ba'); HR=R('16121e','261e2c','3a2e3c','54424e'); JR=R('0e5a50','178070','2aa886','62cc9c','aaecc0')
WOL=R('8e8cb4','bcb8d4','e0dcea','f6f2f4','ffffff'); KYU=R('4e2a34','74404a','9c5c56','c07e66'); SEL=R('a03a2c','cc5836','ee8044','fca862','ffcc8c'); BNT=R('a8aed0','ced4e8','eef0f8','ffffff')
SPT=R('9c1e3c','cc2f48','ee5458','ff8c7c'); KKI=R('4e2a34','74404a','9c5c56','c07e66')
rgb=lambda c: tuple(int(v) for v in c)
def ell(x,y,rx,ry): return ((XX-x)/rx)**2+((YY-y)/ry)**2<=1
def tub(a,pts,r,ramp,ol=OL):
    t=np.zeros((*a.shape[:2],3),np.uint8); stroke(t,spline(pts) if len(pts)>2 else np.linspace(pts[0],pts[1],max(int(np.hypot(*np.subtract(pts[1],pts[0]))*1.7),2)),r,(255,)*3); blob(a,t.any(2),ramp,r+1,ol=ol)
def ik2(p,q,l1,l2,s=1):
    d=np.subtract(q,p); D=max(min(float(np.hypot(*d)),l1+l2-.5),1.); u=d/max(np.hypot(*d),1e-6); c=(l1*l1-l2*l2+D*D)/(2*D); h=math.sqrt(max(l1*l1-c*c,0)); return np.array(p)+u*c+np.array([u[1],-u[0]])*h*s
def rot(o,an,k=1.):
    c,s=math.cos(an)*k,math.sin(an)*k; return lambda p:[(o[0]+x*c-y*s,o[1]+x*s+y*c) for x,y in p]
def rr(x0,y0,x1,y1,r):                                                        # persegi bersudut bulat
    return [(cx+r*math.cos(q),cy+r*math.sin(q)) for cx,cy,q0 in ((x1-r,y1-r,0),(x0+r,y1-r,1),(x0+r,y0+r,2),(x1-r,y0+r,3)) for q in np.linspace(q0*math.pi/2,(q0+1)*math.pi/2,5)]
# ---------------------------------------------------------------- langit dan bukit
SKY=R('10143a','161f4c','1e2e60','28446f','386080','548494'); GY=432
@lru_cache(None)
def _langit():
    a=np.zeros((H,W,3),np.uint8); lv=np.clip(np.round(YY/430*5+bayer(XX,YY)*.85),0,5).astype(int); a[:]=SKY[lv]; return a
def bintang(a,t,seed=1,n=46,y1=300):
    r=np.random.RandomState(seed)
    for i in range(n):
        x,y=r.randint(3,W-3),r.randint(4,y1); k=.5+.5*math.sin(t*1.5+i*2.1); a[y,x]=mix((120,140,190),(240,244,255),k)
        if i%6==0 and k>.5: a[y-1:y+2,x]=(214,224,248); a[y,x-1:x+2]=(214,224,248)
P_=720
@lru_cache(None)
def _lapis(k):
    """lapisan bukit berulang tiap 720 piksel: warna dan mask"""
    y,x=np.mgrid[0:H,0:P_]; a=np.zeros((H,P_,3),np.uint8); w=2*math.pi*x/P_
    if k==0: top=338+22*np.sin(w*2+1)+10*np.sin(w*5); rp=R('1c3c5a','24506a','306a78','44848a')
    elif k==1: top=384+16*np.sin(w*3)+8*np.sin(w*7+2); rp=R('14424a','1c5c56','2a7a62','48987a')
    else: top=np.full(x.shape,GY-8.)+2*np.sin(w*12); rp=None
    m=y>top
    if rp is not None:
        lum=1-np.clip((y-top)/70.,0,1)*.9; a[:]=rp[np.clip(np.round(lum*3+bayer(x,y)*.9),0,3).astype(int)]; a[m&(y<top+2)]=rgb(rp[3])
        r=np.random.RandomState(k+3)
        for i in range(9 if k else 12):                                      # pohon bulat dan rumah kecil
            cx=int((i+.5)*P_/(9 if k else 12)+r.randint(-14,14)); ty=int(top[0,cx%P_]); s=(15 if k else 9)+r.randint(0,6)
            if i%4==2:
                w2=s; hh=(y>ty-w2)&(y<ty+6)&(np.abs(x-cx)<w2); rf=(y>ty-w2*1.9)&(y<=ty-w2)&(np.abs(x-cx)<(y-(ty-w2*1.9))*1.35); a[hh]=rgb(rp[1]); a[rf]=(92,50,84) if k else (56,48,92); m=m|hh|rf
                for q in (-1,1): win=(np.abs(x-cx-q*w2*.45)<w2*.2)&(np.abs(y-(ty-w2*.5))<w2*.24); a[win]=(255,214,120)
            else: c=((x-cx)/s)**2+((y-(ty-s*1.1))/(s*1.25))**2<=1; l=np.clip((x-cx)/s*.5-(y-ty+s)/s*.4+.5,0,1); a[c]=rp[np.clip(np.round(l*2+bayer(x,y)*.8),0,2).astype(int)][c]; m=m|c
    else:
        lum=np.clip((y-GY+8)/52.,0,1); jl=R('c49a7a','ac7e6c','8a6062','6a4a5a'); a[:]=jl[np.clip(np.round(lum*3+bayer(x,y)*.7),0,3).astype(int)]
        r=np.random.RandomState(8)
        for i in range(60): cx,cy=r.randint(4,P_-10),r.randint(GY,GY+38); a[cy:cy+2,cx:cx+r.randint(3,9)]=(228,190,150) if i%2 else (112,78,88)
        g=y>GY+44+3*np.sin(w*30)+2*np.sin(w*77); dl=np.clip((y-GY-40)/150.,0,1); gr=R('2c6a5c','1f4f50','183c48','122c40','0e2038'); a[g]=gr[np.clip(np.round(dl*4+bayer(x,y)*.8),0,4).astype(int)][g]; e=g&~np.roll(g,3,0); a[e]=(92,170,122)
        for i in range(70): cx,cy=r.randint(4,P_-6),r.randint(GY+62,H-6); a[cy:cy+4,cx]=(48,112,98); a[cy+1:cy+4,cx+2]=(36,88,86)
        up=(y>top-1)&(y<=GY-4); a[up]=(120,190,130); a[(y>GY-4)&(y<=GY-2)]=(56,120,98)
    return a,m
def bukit(t,off):
    a=_langit().copy(); bintang(a,t,3,40,290)
    return a
def bukit_depan(a,off):
    for k,f in ((0,.18),(1,.45),(2,1.)):
        L,m=_lapis(k); i=(np.arange(W)+int(round(off*f)))%P_; mm=m[:,i]; a[mm]=L[:,i][mm]
# ---------------------------------------------------------------- Pak Bulan (bisa jadi jam)
MN=R('b09a86','d8c49c','f4e4b4','fff4d0','fffcec')
def bulan(a,x,y,r,mata='biasa',jam=None,al=1.):
    disk(a,x,y,r*1.5,r*1.5,(90,130,170),al=.16); disk(a,x,y,r*1.24,r*1.24,(140,170,190),al=.18); blob(a,ell(x,y,r,r),MN,r*.9,ol=(86,74,96),amb=.10)
    if jam is None:
        for dx,dy,q in ((-.5,-.45,.17),(.52,.40,.2),(.2,-.68,.11)): disk(a,x+dx*r,y+dy*r,r*q,r*q*.9,rgb(MN[1]))
    else:
        disk(a,x,y,r*.84,r*.84,(255,252,238),ol=(170,140,120))
        for i in range(12): q=i*math.pi/6; line(a,[(x+math.cos(q)*r*.68,y+math.sin(q)*r*.68),(x+math.cos(q)*r*.78,y+math.sin(q)*r*.78)],1 if i%3==0 else 0,DK)
        q0=-math.pi/2; q=q0+2*math.pi*jam/60.
        if jam>.5: tint(a,pmask(a,[(x,y)]+[(x+math.cos(v)*r*.64,y+math.sin(v)*r*.64) for v in np.linspace(q0,q,30)]),(238,84,76),.62)
        line(a,[(x,y),(x+math.cos(-2.6)*r*.38,y+math.sin(-2.6)*r*.38)],2,DK); line(a,[(x,y),(x+math.cos(q)*r*.62,y+math.sin(q)*r*.62)],1,(190,36,60)); disk(a,x,y,4,4,DK); return
    for s in (-1,1):
        ex,ey=x+s*r*.34,y-r*.05
        if mata=='tidur': line(a,[(ex-r*.15,ey),(ex,ey+r*.09),(ex+r*.15,ey)],1,DK)
        elif mata=='kaget': disk(a,ex,ey,r*.16,r*.19,(255,255,250),ol=DK); disk(a,ex,ey,r*.06,r*.07,DK)
        else: disk(a,ex,ey,r*.08,r*.12,DK)
        disk(a,x+s*r*.58,y+r*.22,r*.13,r*.08,(246,170,140))
    if mata=='kaget': disk(a,x,y+r*.38,r*.10,r*.14,(120,40,60),ol=DK)
    else: line(a,[(x-r*.16,y+r*.28),(x,y+r*.38),(x+r*.16,y+r*.28)],1,DK)
# ---------------------------------------------------------------- Mas Melek di atas kasur bersepatu
def kepala(a,Q,mata='melek',mulut='gigi',look=(0,0),an=0.):
    """Q memetakan koordinat kepala (pusat 0,0)"""
    P=lambda x,y: Q([(x,y)])[0]
    for s in (-1,1): disk(a,*P(s*29,3),6,8,rgb(SKIN[2]),ol=OL)
    n=np.random.RandomState(5); hair=np.zeros((H,W),bool)
    for q in np.linspace(math.pi*1.02,math.pi*1.98,9): c=P(math.cos(q)*25,math.sin(q)*25-4); hair|=ell(*c,12,12)
    c=P(0,-22); hair|=ell(*c,20,14); blob(a,hair,HR,10)
    blob(a,pmask(a,closed(Q([(0,-28),(20,-24),(29,-4),(27,16),(14,31),(0,34),(-14,31),(-27,16),(-29,-4),(-20,-24)]))),SKIN,24,amb=.12)
    fr=np.zeros((H,W),bool)
    for q in (-18,-7,5,16): fr|=ell(*P(q,-25+abs(q)*.25),9,8)
    blob(a,fr,HR,8,ol=None)
    shape(a,Q([(-29,-17),(0,-21),(29,-17),(28,-10),(0,-14),(-28,-10)]),(250,242,226),OL); line(a,Q([(-28,-13),(0,-17),(28,-13)]),0,(226,64,72))   # ikat kepala
    for s in (-1,1):
        e=P(s*12,3)
        if mata=='tidur': line(a,Q([(s*12-8,2),(s*12,7),(s*12+8,2)]),1,DK)
        else:
            k=1.12 if mata=='melek' else .92; disk(a,*e,10*k,11*k,(255,253,248),ol=DK); r=.34 if mata=='melek' else .5; disk(a,e[0]+look[0]*4,e[1]+look[1]*4,10*r,11*r,DK)
            if mata=='melek': line(a,[(e[0]-8*k,e[1]+7),(e[0]-5,e[1]+9)],0,(206,60,60)); line(a,Q([(s*12-7,17),(s*12,19),(s*12+7,16)]),0,rgb(SKIN[1]))
            line(a,Q([(s*5,-9 if mata=='melek' else -8),(s*13,-13 if mata=='melek' else -10),(s*21,-9)]),1,rgb(HR[1]))
        disk(a,*P(s*21,15),5,3,(238,140,112))
    line(a,Q([(-3,13),(0,16),(3,13)]),1,rgb(SKIN[1]))
    if mulut=='gigi': shape(a,Q([(-11,21),(11,21),(9,28),(-9,28)]),(255,252,246),DK); [line(a,Q([(i,21),(i,28)]),0,DK) for i in (-4,4)]
    elif mulut=='o': disk(a,*P(0,24),6,7,(130,30,50),ol=DK)
    elif mulut=='datar': line(a,Q([(-7,24),(7,23)]),1,DK)
    else: line(a,Q([(-6,23),(0,26),(6,23)]),1,DK)
def _gal(p):
    """lintasan kaki berlari: 0..1 -> (dx, naik)"""
    p%=1
    if p<.42: return 34-68*p/.42,0.
    u=(p-.42)/.58; return -34+68*ease(u),26*math.sin(u*math.pi)
def sepatu(a,x,y,an=0.,far=False):
    Q=rot((x,y),an); sh=(SPT*.72).astype(np.uint8) if far else SPT
    blob(a,pmask(a,closed(Q([(-11,-14),(1,-15),(6,-8),(17,-6),(20,1),(-12,1)]))),sh,7); shape(a,Q([(-13,0),(21,0),(20,5),(-12,5)]),(222,218,234) if far else (255,250,240),OL); line(a,Q([(-1,-11),(4,-8)]),0,(255,250,240))
def kasur(a,x,p=0.,pitch=0.,up=0.,kaki=1.,duduk=1.,mata='melek',mulut='gigi',look=(0,0),angin=0.,t=0.,lari=1.,dada=0.):
    """x tengah kasur; up = tinggi lompatan; kaki 0 = kaki kayu biasa, 1 = bersepatu; duduk 0 = rebah"""
    by=GY-60-up; Q=rot((x,by),pitch); P=lambda u,v: Q([(u,v)])[0]
    def leg(u,ph,far):
        hp=P(u,4); dx,li=_gal(p+ph)
        if lari<1: dx,li=dx*lari+(1-lari)*(4 if far else 0),li*lari
        ft=(hp[0]+dx*.9+(8 if up>4 else 0),GY-4-li-up*(.82+.1*math.sin(ph*9)))
        if kaki<1: ft=(lerp(hp[0],ft[0],kaki),lerp(by+16,ft[1],kaki))
        rp=(KKI*.72).astype(np.uint8) if far else KKI
        if kaki<.05: shape(a,[(hp[0]-5,hp[1]),(hp[0]+5,hp[1]),(hp[0]+4,GY-2),(hp[0]-4,GY-2)],rgb(rp[2]),OL); return
        an=(ft[0]-4,ft[1]-9); kn=ik2(hp,an,28,28,-1 if u>0 else 1); tub(a,[hp,tuple(kn),an],5,rp); sepatu(a,ft[0],ft[1],(-.5 if li>12 else 0)*lari,far)
    for u,ph in ((-70,.14),(86,.64)): leg(u,ph,True)
    # rangka, sandaran, kasur, bantal
    blob(a,pmask(a,Q(rr(-112,-84,-93,10,7))),KYU,8); blob(a,pmask(a,Q(rr(97,-46,114,10,7))),KYU,8)
    shape(a,Q([(-104,-10),(104,-10),(104,8),(-104,8)]),rgb(KYU[2]),OL); line(a,Q([(-100,-6),(100,-6)]),0,rgb(KYU[3]))
    blob(a,pmask(a,Q(rr(-94,-34,95,-8,9))),BNT,10)
    bl=1-duduk; blob(a,pmask(a,Q(rr(-92,-58+16*bl,-44,-32,9))),BNT,10)
    # badan: berputar di pinggul dari rebah ke duduk
    th=lerp(-1.42,-.06,duduk); B=lambda pts: Q(rot((-22,-38+4*bl),th)(pts)); 
    blob(a,pmask(a,closed(B([(-22,4),(-24,-34),(-15,-56),(0,-60),(15,-56),(24,-34),(22,4)]))),JR,18); line(a,B([(-10,-57),(0,-50),(10,-57)]),1,(255,250,236))
    hc=B([(0,-84)])[0]; kepala(a,rot(hc,th*.93+pitch),mata,mulut,look)
    if dada>0:                                                              # jantung berdegup di dada
        c=B([(4,-32)])[0]; s=7+5*dada; 
        for q in (-1,1): disk(a,c[0]+q*s*.5,c[1]-s*.3,s*.62,s*.62,(255,96,96))
        shape(a,[(c[0]-s*1.05,c[1]-s*.05),(c[0]+s*1.05,c[1]-s*.05),(c[0],c[1]+s*1.15)],(255,96,96))
    # selimut
    L=lerp(-66,-30,duduk); w=lambda i: angin*5*math.sin(t*22+i*1.3)
    top=[(L,-38-10*bl),(-10,-54),(30,-58+w(1)*.4),(70,-56+w(2)*.4),(97,-42)]; hem=[(102+angin*8,-6+w(3))]+[(102-(102-L-4)*i/6,-2+(5 if i%2 else -2)+w(i)) for i in range(1,7)]
    pts=top+hem; m=pmask(a,closed(Q(pts))); blob(a,m,SEL,16)
    c,s=math.cos(-pitch),math.sin(-pitch); u=(XX-x)*c-(YY-by)*s; v=(XX-x)*s+(YY-by)*c
    ck=m&((np.mod(u+4*np.sin(v*.12),26)<4)|(np.mod(v,17)<3)); a[ck]=np.clip(a[ck]*.55+np.array([255,236,190])*.45,0,255).astype(np.uint8)
    if duduk>.5:                                                            # dua tangan mencengkeram selimut
        for s0,hx in ((-1,-8),(1,26)): sh_=B([(s0*19,-48)])[0]; hd=P(hx,-56+w(1)*.3); el=((sh_[0]+hd[0])/2+s0*9,(sh_[1]+hd[1])/2+7); tub(a,[sh_,el,hd],6,SKIN); tub(a,[sh_,(lerp(sh_[0],el[0],.7),lerp(sh_[1],el[1],.7))],8,JR); disk(a,*hd,6,6,rgb(SKIN[3]),ol=OL)
    for u,ph in ((-86,0.),(70,.5)): leg(u,ph,False)
    return hc
def debu(a,x,t,k=1.):
    for i in range(6): q=(t*2.4+i/6)%1; disk(a,x-q*60-(i%3)*9,GY-2-q*16-(i%2)*5,(4+7*q)*k,(3+6*q)*k,(222,196,176),al=.6*(1-q))
def zzz(a,x,y,t):
    for i in range(3):
        q=(t*.45+i/3)%1; s=3+4*q; px,py=x+q*26+4*math.sin(q*6),y-q*52; line(a,[(px-s,py-s),(px+s,py-s),(px-s,py+s),(px+s,py+s)] if False else [(px-s,py-s),(px+s,py-s)],1,(236,244,255),INK); line(a,[(px+s,py-s),(px-s,py+s)],1,(236,244,255)); line(a,[(px-s,py+s),(px+s,py+s)],1,(236,244,255))
# ---------------------------------------------------------------- pagar dengan papan jam
def pagar(a,x,papan=None,ok=None):
    """papan = tulisan di papan; digambar di lapisan seni supaya tokoh bisa lewat di depannya"""
    if x<-60 or x>W+60: return
    for s in (-1,1): blob(a,pmask(a,[(x+s*20-5,GY-46),(x+s*20,GY-52),(x+s*20+5,GY-46),(x+s*20+5,GY+3),(x+s*20-5,GY+3)]),KYU,5)
    for y in (GY-38,GY-20): blob(a,pmask(a,[(x-32,y-4),(x+32,y-5),(x+32,y+4),(x-32,y+4)]),R('74404a','9c5c56','c07e66','dc9c7c'),5)
    if papan:
        line(a,[(x,GY-40),(x,GY-104)],3,rgb(KYU[2]),OL); c=(52,86,120) if ok is None else (34,120,92) if ok else (176,44,62); shape(a,[(x-47,GY-144),(x+47,GY-144),(x+47,GY-106),(x-47,GY-106)],c,OL); line(a,[(x-44,GY-141),(x+44,GY-141)],0,(240,244,240))
        im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); d.fontmode='1'; d.text((int(x)-8*len(papan),GY-132),papan,fill=255,font=merek.font(16)); m=np.asarray(im)>0; sh=np.zeros_like(m); sh[2:,:]=m[:-2]; a[sh]=OL; a[m]=(250,246,232)
# ---------------------------------------------------------------- Domba
def _wol(a,x,y,rx,ry,an=0.,ramp=WOL):
    m=np.zeros((H,W),bool); Q=rot((x,y),an)
    for i in range(11): q=i*2*math.pi/11; c=Q([(math.cos(q)*rx*.74,math.sin(q)*ry*.68)])[0]; m|=ell(*c,rx*.36,ry*.42)
    m|=ell(x,y,rx*.8,ry*.75); blob(a,m,ramp,max(rx*.55,4))
def _mukad(a,x,y,s,mata,ikat=True):
    fc=R('2c2440','40345a','584a74','7a6a94'); 
    for q in (-1,1): blob(a,ell(x+q*13*s,y-3*s,7*s,4*s),fc,4)
    blob(a,pmask(a,closed([(x-11*s,y-10*s),(x+11*s,y-10*s),(x+11*s,y+6*s),(x+7*s,y+15*s),(x-7*s,y+15*s),(x-11*s,y+6*s)])),fc,9*s)
    _wol(a,x,y-11*s,13*s,7*s)
    if ikat: line(a,[(x-12*s,y-5*s),(x+12*s,y-5*s)],1.6*s,(238,84,76),OL)
    for q in (-1,1):
        ex,ey=x+q*5.5*s,y+1.5*s
        if mata=='tidur': line(a,[(ex-3.5*s,ey),(ex,ey+2*s),(ex+3.5*s,ey)],1,(250,246,240))
        elif mata=='senang': line(a,[(ex-3.5*s,ey+1*s),(ex,ey-2*s),(ex+3.5*s,ey+1*s)],1,(250,246,240))
        elif mata=='pusing': line(a,[(ex-3*s,ey-3*s),(ex+3*s,ey+3*s)],1,(250,246,240)); line(a,[(ex+3*s,ey-3*s),(ex-3*s,ey+3*s)],1,(250,246,240))
        else: disk(a,ex,ey,4.2*s,4.8*s,(255,253,248)); disk(a,ex+1*s,ey+.5*s,2*s,2.4*s,DK)
    if mata in('biasa','senang'): line(a,[(x-3*s,y+9*s),(x,y+11*s),(x+3*s,y+9*s)],1,(250,200,200))
    else: disk(a,x,y+10*s,2.4*s,2*s,(250,170,170))
def domba(a,x,y,s=1.,p=0.,mata='biasa',lompat=0.,an=0.):
    """berkaki empat, menghadap kanan; y = tanah; p siklus langkah"""
    by=y-34*s-lompat; LG_=R('2c2440','40345a','584a74')
    for i,(u,ph) in enumerate(((-13,.5),(17,0.),(-19,0.),(11,.5))):
        q=(p+ph)*2*math.pi; dx=math.sin(q)*6*s*(1 if lompat<2 else 0); li=max(0,math.cos(q))*4*s; f=(x+u*s+dx+(0 if lompat<2 else (-12 if u<0 else 12)*s),y-li-lompat-(0 if lompat<2 else 6*s)); tub(a,[(x+u*s,by+8*s),(f[0],f[1]-2)],3*s,LG_); disk(a,f[0]+1,f[1]-1,4*s,2.6*s,rgb(LG_[0]))
    _wol(a,x,by,29*s,21*s,an); _wol(a,x-29*s,by-3*s,7*s,6*s); _mukad(a,x+27*s,by-12*s,s,mata)
def domba_tegak(a,x,y,s=1.,mata='biasa',kiri=None,kanan=None,kk=0.):
    """berdiri dua kaki untuk adegan olahraga; kiri/kanan = letak tangan; kk = langkah di tempat"""
    LG_=R('2c2440','40345a','584a74'); b=abs(math.sin(kk*math.pi))*3*s; by=y-40*s-b
    for q in (-1,1):
        li=max(0,q*math.sin(kk*math.pi))*13*s; f=(x+q*11*s+li*.4,y-li); tub(a,[(x+q*10*s,by+14*s),(x+q*12*s+li*.7,(by+14*s+f[1])/2),(f[0],f[1]-3*s)],3.4*s,LG_); sepatu_kecil(a,f[0],f[1],s)
    kiri=kiri or (x-30*s,by+2*s); kanan=kanan or (x+30*s,by+2*s)
    _wol(a,x,by,25*s,27*s); _mukad(a,x,by-30*s,s*1.05,mata)
    for q,g in ((-1,kiri),(1,kanan)): el=ik2((x+q*18*s,by-8*s),g,20*s,20*s,q if g[1]>by-20*s else -q); tub(a,[(x+q*18*s,by-8*s),tuple(el),g],3.4*s,LG_); disk(a,*g,4.2*s,4.2*s,rgb(LG_[0]),ol=OL)
def sepatu_kecil(a,x,y,s): shape(a,[(x-6*s,y-6*s),(x+3*s,y-6*s),(x+10*s,y-2*s),(x+10*s,y+1),(x-6*s,y+1)],rgb(SPT[2]),OL); line(a,[(x-6*s,y+2),(x+10*s,y+2)],0,(255,250,240))
def barbel(a,x,y,w=54,an=0.):
    Q=rot((x,y),an); line(a,Q([(-w,0),(w,0)]),1,(210,216,232),OL)
    for q in (-1,1):
        for d,h_,c in ((.74,22,(238,84,76)),(.90,16,(250,190,80))): c0=Q([(q*w*d-3,-h_),(q*w*d+3,-h_),(q*w*d+3,h_),(q*w*d-3,h_)]); shape(a,c0,c,OL)
# ---------------------------------------------------------------- gedung badan
FL=((168,266),(272,370),(376,474)); RX0,RX1=44,316                       # lantai: otak, jantung, suhu
def _ruang(a,i,on):
    y0,y1=FL[i]; m=(YY>=y0)&(YY<y1)&(XX>=RX0)&(XX<RX1); hang=(('5a4a8c','7a64ac','9c84c8'),('8c3a50','b4546a','d87a86'),('9c5428','c87838','ec9e54'))[i]; ding=(('1e2650','28346a','344480'),)*3
    lu=R(*hang); ld=R(*ding[i]); lum=.75-.45*np.abs(XX-180)/140.+.15*(YY-y0)/98.; k=np.clip(np.round(lum*2+bayer(XX,YY)*.8),0,2).astype(int)
    c=(lu[k]*on+ld[k]*(1-on)); fl=(YY>y1-14); c=np.where(fl[...,None],c*.62+np.array([20,10,20]),c); a[m]=np.clip(c,0,255).astype(np.uint8)[m]
    s=m&(np.mod(XX+(i*13),34)<2)&~fl; a[s]=(a[s]*.88).astype(np.uint8)
    wx=RX1-44; shape(a,[(wx,y0+16),(wx+32,y0+16),(wx+32,y0+56),(wx,y0+56)],(40,64,120),(232,226,240)); line(a,[(wx+16,y0+16),(wx+16,y0+56)],0,(232,226,240)); disk(a,wx+9,y0+27,4,4,(255,246,206))
    if on<.6: tint(a,pmask(a,[(wx,y0+56),(wx+32,y0+56),(wx-26,y1-2),(wx-88,y1-2)])&m,(150,190,236),.24*(1-on))
    lx=180; line(a,[(lx,y0),(lx,y0+9)],0,DK); shape(a,[(lx-9,y0+15),(lx-4,y0+9),(lx+4,y0+9),(lx+9,y0+15)],(74,60,96),OL); disk(a,lx,y0+16,4,3,(255,240,170) if on>.5 else (90,100,140))
    if on>.5: tint(a,pmask(a,[(lx-8,y0+17),(lx+8,y0+17),(lx+64,y1-14),(lx-64,y1-14)])&m,(255,244,190),.20*on)
def otak(a,x,y,t,bangun):
    PK=R('a8486c','d0688a','ee92a4','fcbcc0','ffdcd8'); w=bangun; b=2*math.sin(t*15)*w; y=y+(1-w)*14+b; m=np.zeros((H,W),bool)
    for dx,dy,r in ((-20,-4,15),(-9,-15,15),(9,-15,15),(20,-4,15),(-13,8,14),(13,8,14),(0,-2,18)): m|=ell(x+dx,y+dy,r,r*(1-.12*(1-w)))
    blob(a,m,PK,16); 
    for q in ([(-1,-28),(1,-20),(-1,-13)],[(-24,-14),(-16,-18),(-12,-12)],[(24,-14),(16,-18),(12,-12)],[(-30,2),(-24,6)],[(30,2),(24,6)]): line(a,[(x+u,y+v) for u,v in q],0,rgb(PK[0]))
    for s in (-1,1):
        if w>.5: disk(a,x+s*10,y-1,9,10,(255,253,248),ol=DK); disk(a,x+s*10+2*math.sin(t*9),y-1,3,3.4,DK)
        else: line(a,[(x+s*10-6,y),(x+s*10,y+4),(x+s*10+6,y)],1,DK)
    if w>.5: shape(a,[(x-8,y+13),(x+8,y+13),(x+6,y+18),(x-6,y+18)],(255,252,246),DK)
    else: line(a,[(x-4,y+12),(x,y+14),(x+4,y+12)],1,DK); blob(a,pmask(a,closed([(x-26,y-18),(x-6,y-38),(x+18,y-34),(x+44,y-14),(x+36,y-12),(x+22,y-22),(x+14,y-20),(x-10,y-17)])),R('245a94','3a80be','6cacdc'),8); disk(a,x+42,y-11,5,5,(250,246,236),ol=OL)
def jantung(a,x,y,t,cepat,bangun):
    HT=R('7c1430','b02440','dc4450','f47468','ffaa94'); ph=t*cepat; k=1+.10*abs(math.sin(ph*math.pi)); s=25*k*(1 if bangun>.5 else .96); y=y+(1-bangun)*12
    hid=(math.sin(ph*2*math.pi),-math.sin(ph*2*math.pi))
    if bangun>.5: 
        for q in (-1,1): g=(x+q*44,y+6+hid[q>0]*11); tub(a,[(x+q*20,y-2),(x+q*36,y-8),g],4,HT); line(a,[g,(g[0]+q*8,g[1]+16+hid[q>0]*5)],1,(250,226,180),OL)
    m=ell(x-s*.46,y-s*.30,s*.62,s*.62)|ell(x+s*.46,y-s*.30,s*.62,s*.62)|pmask(a,[(x-s*1.02,y-s*.05),(x+s*1.02,y-s*.05),(x,y+s*1.12)]); blob(a,m,HT,18)
    for q in (-1,1):
        if bangun>.5: disk(a,x+q*9,y-6,7,8,(255,253,248),ol=DK); disk(a,x+q*9,y-5,3,3.4,DK); line(a,[(x+q*4,y-16),(x+q*15,y-18)],1,DK)
        else: line(a,[(x+q*9-5,y-6),(x+q*9,y-2),(x+q*9+5,y-6)],1,DK)
    if bangun>.5: shape(a,closed([(x-7,y+5),(x,y+4),(x+7,y+5),(x+4,y+12),(x-4,y+12)]),(110,16,44),DK)
    else: line(a,[(x-4,y+5),(x,y+7),(x+4,y+5)],1,DK)
def drum(a,x,y1):
    for q in (-1,1): blob(a,pmask(a,[(x+q*56-19,y1-34),(x+q*56+19,y1-34),(x+q*56+16,y1-12),(x+q*56-16,y1-12)]),R('245a94','3a80be','6cacdc'),9); blob(a,ell(x+q*56,y1-34,19,5),BNT,5)
def api(a,x,y1,t,k):
    """tungku pemanas; k 1 = berkobar, 0 = bara tidur"""
    TK=R('3a3450','565070','7a7496','a8a2be'); blob(a,pmask(a,[(x-48,y1-62),(x+48,y1-62),(x+52,y1-12),(x-52,y1-12)]),TK,14); shape(a,[(x-34,y1-52),(x+34,y1-52),(x+36,y1-16),(x-36,y1-16)],(38,20,44),OL)
    h_=lerp(17,64,k); f=lambda q: math.sin(t*13+q*2)*3*k
    fl=closed([(x-24*lerp(.7,1.15,k),y1-18),(x-26*lerp(.6,1.1,k),y1-18-h_*.4),(x-13+f(1),y1-18-h_*.82),(x-6,y1-18-h_*.6),(x+2+f(2),y1-18-h_*1.1),(x+9,y1-18-h_*.62),(x+18+f(3),y1-18-h_*.8),(x+26*lerp(.6,1.1,k),y1-18-h_*.36),(x+24*lerp(.7,1.15,k),y1-18)])
    blob(a,pmask(a,fl),R('c8342c','ee5c30','fc9038','ffc658','fff0a0'),16,ol=(110,24,40),amb=.05); ey=y1-18-h_*.36
    for q in (-1,1):
        if k>.5: disk(a,x+q*9,ey,6,7,(255,253,248),ol=DK); disk(a,x+q*9,ey+1,2.6,3,DK); line(a,[(x+q*3,ey-11),(x+q*13,ey-13)],1,DK)
        else: line(a,[(x+q*7-4,ey),(x+q*7,ey+3),(x+q*7+4,ey)],1,DK)
    if k>.5: disk(a,x,ey+12,5,4,(130,24,40),ol=DK)
    px=x+78; T=lerp(.35,.95,k); shape(a,[(px-5,y1-78),(px+5,y1-78),(px+5,y1-22),(px-5,y1-22)],(236,238,248),OL); disk(a,px,y1-20,9,9,(236,238,248),ol=OL); col=mix((90,150,220),(236,60,66),k); disk(a,px,y1-20,6,6,col); shape(a,[(px-2,y1-22-52*T),(px+2,y1-22-52*T),(px+2,y1-20),(px-2,y1-20)],col)
@lru_cache(None)
def luar():
    a=_langit().copy(); bintang(a,0,5,34,300); L,m=_lapis(0); a[m[:,:W]]=L[:,:W][m[:,:W]]; L,m=_lapis(1); a[m[:,100:100+W]]=L[:,100:100+W][m[:,100:100+W]]
    g=YY>474; gr=R('2c6a5c','1f4f50','183c48','122c40','0e2038'); a[g]=gr[np.clip(np.round((YY-474)/140.*4+bayer(XX,YY)*.8),0,4).astype(int)][g]; a[(YY>474)&(YY<478)]=(92,170,122)
    TB_=R('b87a5c','d89c74','f0bc90','ffdcb4'); blob(a,pmask(a,[(34,158),(326,158),(326,480),(34,480)]),TB_,12)
    for y in range(162,478,10): r=(YY==y)&(XX>36)&(XX<324); a[r]=(a[r]*.86).astype(np.uint8)
    return a
def gedung(t,on,cepat,bangun,panas,geter=0.):
    """on, bangun: tiga nilai (otak, jantung, suhu)"""
    a=luar().copy()
    # atap dengan ikat kepala, jadi terbaca sebagai badan yang habis olahraga
    blob(a,pmask(a,closed([(28,160),(40,132),(90,122),(180,119),(270,122),(320,132),(332,160)])),R('2a2036','40324a','5c4a60','7e6a7c'),18); shape(a,[(28,148),(180,143),(332,148),(334,166),(180,161),(26,166)],(250,242,226),OL); line(a,[(30,157),(180,152),(330,157)],1,(238,84,76))
    for i in range(3): _ruang(a,i,on[i])
    otak(a,150,220,t,bangun[0]); drum(a,150,FL[1][1]); jantung(a,150,FL[1][1]-52,t,cepat,bangun[1]); api(a,140,FL[2][1],t,panas)
    for i in range(3):
        if on[i]<.5: m=(YY>=FL[i][0])&(YY<FL[i][1])&(XX>=RX0)&(XX<RX1); tint(a,m,(20,30,84),.30)
    if bangun[0]>.5 or panas>.5:
        for i in range(5): q=(t*1.1+i*.2)%1; s=-1 if i%2 else 1; disk(a,180+s*(150+q*14),150+q*70+i*4,3,4.4,(170,222,246),ol=(44,104,140))
    if geter: a=np.roll(a,int(round(geter*math.sin(t*43)*1.4)),1)
    return a
# ---------------------------------------------------------------- 23 bintang berbentuk domba
DB=[(96,300),(84,276),(92,250),(114,236),(136,226),(160,232),(184,224),(208,232),(226,248),(248,232),(274,234),(290,254),(276,274),(250,276),(236,292),(222,312),(224,358),(204,358),(202,318),(158,320),(132,360),(112,358),(112,316)]
