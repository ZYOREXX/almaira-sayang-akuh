"""Episode 8: sit-up 100x sehari, kenapa perut masih buncit.
Cermin harapan/kenyataan -> masuk pusar -> geng otot di bawah kasur lemak -> balai 1984 -> buku lab -> kolam lemak -> kamar -> cermin lagi (berulang)."""
from perut import *
from kram import label, keys, back
from merek import CREAM, DARK, font, shadowed
NW,NH,S=360,640,3; W3,H3=NW*S,NH*S
TOTAL=48.0
# ---------------------------------------------------------------- jadwal (detik), dipakai juga oleh audio
GESER=[(0,180),(.45,180),(.95,322),(1.2,322),(1.45,36),(3.5,36)]           # garis pembatas harapan | kenyataan
JATUH=1.45; COLEK=(2.25,2.55); ZOOM=(3.5,4.3)
DORONG=[8.35+i*.95 for i in range(4)]; RETRO=(12.4,12.9); HITUNG=(13.6,17.0); BUKU=(19.8,20.3)
BARIS=(20.4,20.9,21.4); SUSUT=(23.3,24.5); TUMPAH=(28.0,28.8)
SEROK=[29.2+i*1.35 for i in range(4)]; KERAN=35.0; KECIL=(36.9,37.4); SURUT=(37.6,41.0); KAMAR=(42.3,42.8); BALIK=(46.7,47.2)
# ---------------------------------------------------------------- 1. cermin
def goyang(t): return sum(A*math.exp(-1.9*(t-z))*math.sin(2*math.pi*3.1*(t-z)) for z,A in ((JATUH,11),(COLEK[1],8)) if t>=z)
def cermin_(t,sx=None):
    sx=keys(t,GESER) if sx is None else sx; g=goyang(t); ck=ease(prog(t,*COLEK))*(1-ease(prog(t,2.75,3.0))); n=1.2*math.sin(t*2.6)
    r=di_cermin(t,False,m='kaget',goy=g,kd=any(0<t-z<.12 for z in (2.0,3.2)),nap=n,colek=ck,look=.8*ck)
    if sx<=CX0+3: return r
    a=di_cermin(t,True,m='pede',nap=n); o=np.where((XX<sx)[...,None],a,r); y=(YY>CY0)&(YY<CY1)
    if sx<CX1-2: o[y&(np.abs(XX-sx)<2)]=(255,255,255); o[y&((XX-sx).astype(int)==-3)]=(60,50,50); o[y&((XX-sx).astype(int)==3)]=(60,50,50); disk(o,sx,330,11,11,(255,255,255),ol=(60,50,50)); [shape(o,[(sx+q*8,330),(sx+q*3,325),(sx+q*3,335)],(60,50,50)) for q in (-1,1)]
    return o
# ---------------------------------------------------------------- 2. di dalam perut
def dorong(t): return max([0]+[math.sin(math.pi*prog(t,z,z+.75)) for z in DORONG])
def dalam_(t): return dalam(t,dorong(t),ease(prog(t,DORONG[0],DORONG[-1]+.5)),1.,1.5*math.sin(t*9)*dorong(t))
def zoom(t):
    e=ease(prog(t,*ZOOM)); r=cermin_(ZOOM[0]-.01); a=kam(r,9.5**e,PSR,(lerp(PSR[0],180,e),lerp(PSR[1],270,e))).copy()
    if e>.2: tint(a,np.clip((YY-462)/34.,0,1)+bayer(XX,YY)*.6>.4,(24,12,12),.75*min(1,(e-.2)*3))
    if e<.62: return a
    return np.where((bayer(XX,YY)+.5<(e-.62)/.38)[...,None],dalam_(t),a)
# ---------------------------------------------------------------- 3. 1984, 4. buku lab
def hit(t): return 5004*ease(prog(t,*HITUNG))
def balai_(t): n=hit(t); return usang(balai(t,n,abs(math.sin(t*22)) if HITUNG[0]<t<HITUNG[1] else 0.),t)
def buku_(t): return buku(t,sum(prog(t,z,z+.35) for z in BARIS),ease(prog(t,*SUSUT)))
# ---------------------------------------------------------------- 5 dan 6. kolam lemak
def tinggi(t):
    y=308+sum(6*ease(prog(t,z+.35,z+.7)) for z in SEROK); y-=12*ease(prog(t,KERAN+.4,KECIL[0]+.2)); return lerp(y,455,ease(prog(t,*SURUT)))
def pose_serok(u):
    """u 0..1: jongkok menciduk di tepi, angkat, buang ke belakang"""
    c=keys(u,[(0,.35),(.28,.62),(.55,-.05),(.72,-.24),(1,.35)]); e1=keys(u,[(0,30),(.28,38),(.55,4),(.72,-22),(1,30)]); e2=keys(u,[(0,-22),(.28,-14),(.55,-44),(.72,-46),(1,-22)])
    hx=keys(u,[(0,46),(.28,54),(.55,10),(.72,-38),(1,46)]); hy=keys(u,[(0,-6),(.28,8),(.55,-62),(.72,-62),(1,-6)]); tw=keys(u,[(0,.1),(.28,.7),(.5,.1),(.62,-.6),(.78,-1.9),(1,.1)])
    return dict(cond=c,kaki=[((10,24),(6,46)),((-8,24),(-15,46))],tangan=[((e1,e2),(hx,hy)),((e1-2,e2+4),(hx-2,hy+3))],bawa=ember(tw,1. if .25<u<.7 else 0.))
def kolam_(t):
    a=dasar_kolam().copy(); yw=tinggi(t); muncul=t>SURUT[1]-.35; geng(a,t,'keren' if muncul else 'semangat',1. if muncul else 0.)
    kr=1.-.86*ease(prog(t,*KECIL)); kb=ease(prog(t,KERAN,KERAN+.35))
    if t>=KERAN:
        keran(a,kr if t>KERAN+.4 else 0.,t,yw,(1-kb)*74)
    cairan(a,yw,t); pompa(a,ease(prog(t,KECIL[1],SURUT[0]+.1)),t)
    for i,(n,c) in enumerate((('PERUT',(214,72,74)),('PAHA',(60,132,176)),('PIPI',(94,150,84)))): ban(a,137+i*65,min(yw,372),n,c,1.5*math.sin(t*3+i*1.4)*(yw<372))
    if t<KERAN+.1:
        i=max([k for k,z in enumerate(SEROK) if t>=z],default=-1); u=0. if i<0 else prog(t,SEROK[i],SEROK[i]+1.3); mini(a,54,240,pose_serok(u))
        if .7<u<.95:
            for q in range(6): v=(u-.7)/.25; disk(a,16-v*(8+q*5),182+q*2-14*v+60*v*v,2.6,2.6,P2(LK[2+q%2]),ol=OLK)
    elif t<KECIL[0]: mini(a,54,240,dict(cond=0.,kaki=[((4,24),(6,46)),((-5,24),(-8,46))],tangan=[((-14,-20),(6,-8)),((14,-22),(24,-44+2*math.sin(t*14)))],look=1,ngos=True))
    else: x,y=titisan(t,54,240); mini(a,x,y,{**lari(t,x,y,lerp(1.,.25,ease(prog(t,*SURUT)))),'look':.6})
    if muncul:
        for i,(x,y) in enumerate(((122,396),(196,392),(270,398),(330,420))): kerlip(a,x,y,2+5*abs(math.sin(t*6+i*1.7)))
    return a
def kamar_(t): return kamar(t,.5-.5*math.cos(2*math.pi*(t-KAMAR[0])/1.62))
# ---------------------------------------------------------------- perpindahan
def usap(a,b,k):
    """garis retro miring menyapu layar"""
    x=lerp(-150,W+260,k); d=XX+YY*.35; o=np.where((d<x)[...,None],b,a); q=d-x
    for i,c in enumerate(((122,52,48),(226,132,56),(196,84,48))): o[(q>=i*14)&(q<i*14+14)]=c
    return o
def gelap(o): tint(o,(YY>=468)&(o.mean(2)>70),(36,20,20),.78); return o                 # alas gelap untuk logo saat adegan bergeser
def jatuh(a,b,k):
    """buku jatuh ke meja dari atas"""
    e=ease(min(k/.7,1)); s=int(round((1-e)*H)); 
    if k>.7: s=int(round(10*math.sin((k-.7)/.3*math.pi)*(1-k)*2))
    return gelap(np.concatenate([b[s:],a[:s]] if s>=0 else [b[:1].repeat(-s,0),b[:s]])) if s else b
def tumpah(a,b,k):
    """lemak cair naik memenuhi layar, lalu turun jadi isi kolam"""
    up=k<.5; e=ease(k*2 if up else (k-.5)*2); y=(lerp(H+10,-20,e) if up else lerp(-20,H+10,e))+5*np.sin(XX/22.+k*9); o=(a if up else b).copy(); m=YY>=y if up else YY>=y
    if not up: m=YY<lerp(H+10,-20,1-e)+5*np.sin(XX/22.+k*9); m=~m
    c=LK[np.clip(np.round(2.2+bayer(XX,YY)*.8-(np.mod(XX*.5+YY,60)<30)*.4),0,3).astype(int)]; o[m]=c[m]; o[(np.abs(YY-y)<2.5)]=P2(LK[4]); d=m&(YY>462); tint(o,d,(70,36,10),.72); return o
def native(t):
    if t<ZOOM[0]: return cermin_(t)
    if t<ZOOM[1]: return zoom(t)
    if t<RETRO[0]: return dalam_(t)
    if t<RETRO[1]: return usap(dalam_(t),balai_(t),prog(t,*RETRO))
    if t<BUKU[0]: return balai_(t)
    if t<BUKU[1]: return jatuh(balai_(t),buku_(t),prog(t,*BUKU))
    if t<TUMPAH[0]: return buku_(t)
    if t<TUMPAH[1]: return tumpah(buku_(t),kolam_(t),prog(t,*TUMPAH))
    if t<KAMAR[0]: return kolam_(t)
    if t<KAMAR[1]: k=ease(prog(t,*KAMAR)); s=int(round(k*H)); return gelap(np.concatenate([kolam_(t)[s:],kamar_(t)[:s]])) if s else kolam_(t)
    if t<BALIK[0]: return kamar_(t)
    if t<BALIK[1]: k=ease(prog(t,*BALIK)); s=int(round(k*W)); return np.concatenate([cermin_(0.,180)[:,W-s:],kamar_(t)[:,:W-s]],1)
    return cermin_(t-TOTAL,180)
YEL,COL,HOT,GRN=(255,214,96),(170,222,252),(255,160,130),(160,240,180)
HOOK=['SIT-UP 100X SEHARI,','KOK MASIH BUNCIT?!']
def overlay(t,ov,d):
    L=lambda t0,t1,lines,x,y,**k: label(d,t,t0,t1,lines,x,y,None,**k)
    if t<ZOOM[0]+.2: label(d,9,0,99 if t<ZOOM[0] else 9.2-(t-ZOOM[0]),HOOK,180,97,None,size=48,plate=True)
    if t>=BALIK[0]: label(d,t,BALIK[0]-.25,99,HOOK,180,97,None,size=48,plate=True)
    sx=180 if t>=BALIK[1] else keys(t,GESER) if t<ZOOM[0] else -1
    if sx>0:
        if sx-CX0>66: label(d,9,0,99,['HARAPAN'],(CX0+sx)/2,452,None,size=24,plate=True,col=YEL)
        if CX1-sx>76: label(d,9,0,99,['KENYATAAN'],(sx+CX1)/2,452,None,size=24,plate=True,col=HOT)
    L(ZOOM[1]-.15,8.1,['SIXPACK-MU SEBENERNYA','UDAH ADA DI SINI'],180,104,size=32,plate=True)
    L(5.0,8.1,['CUMA KETUTUP LEMAK'],180,152,size=32,plate=True,col=YEL)
    L(5.0,RETRO[0]+.1,['LEMAK'],150,266,size=24,plate=True,col=YEL)
    L(4.6,RETRO[0]+.1,['OTOT PERUT'],180,452,size=24,plate=True,col=HOT)
    L(8.2,RETRO[0]+.1,['LATIHAN PERUT 6 MINGGU:'],180,104,size=32,plate=True)
    L(9.2,RETRO[0]+.1,['OTOTNYA MAKIN KUAT,','LEMAKNYA SEGITU-GITU AJA'],180,132,size=32,plate=True,col=YEL)
    L(RETRO[1],16.2,['ADA YANG LEBIH NEKAT.','TAHUN 1984, 13 ORANG NYOBA'],180,104,size=32,plate=True)
    L(16.3,BUKU[0]+.15,['5.004 KALI SIT-UP','DALAM 27 HARI'],180,102,size=40,plate=True,col=YEL)
    if HITUNG[0]<=t<BUKU[0]: label(d,9,0,99,['HARI KE-%d'%max(1,int(round(27*ease(prog(t,*HITUNG)))))],180,282,None,size=24,plate=True)
    L(BUKU[1],23.6,['LEMAKNYA DIAMBIL DIKIT','DARI 3 TEMPAT, TERUS DIUKUR'],180,104,size=32,plate=True)
    for i,(nm,p,q) in enumerate(BRS):
        if BARIS[i]+.2<=t<TUMPAH[0]:
            c=(96,60,52); f=font(24); d.text((233*S,(YB[i]-14)*S),nm.upper(),font=f,fill=c,anchor='lm')
            if t>=SUSUT[0]: d.text((233*S,(YB[i]+6)*S),'-%d%%'%int(round((1-q/p)*100*prog(t,*SUSUT))),font=font(40),fill=(200,52,52),anchor='lm')
    L(24.0,26.2,['SEMUANYA NGECIL DIKIT,','SELISIHNYA GAK BERARTI'],180,104,size=32,plate=True,col=YEL)
    L(26.3,TUMPAH[0]+.1,['LINGKAR PINGGANGNYA?','GAK BERUBAH'],180,104,size=32,plate=True,col=HOT)
    L(TUMPAH[1],31.6,['SOALNYA LEMAK TUH','KAYAK AIR KOLAM'],180,104,size=32,plate=True)
    L(31.7,KERAN,['DISEROK DI SISI PERUT,','YANG TURUN SEMUANYA'],180,104,size=32,plate=True,col=YEL)
    L(KERAN+.1,38.1,['BIAR SURUT: ENERGI KELUAR','LEBIH BANYAK DARI YANG MASUK'],180,99,size=32,plate=True)
    L(38.2,40.6,['MAKAN SECUKUPNYA,','BANYAKIN GERAK'],180,99,size=32,plate=True,col=GRN)
    L(40.7,KAMAR[0]+.1,['NAH, KELIATAN DEH','SIXPACK-NYA'],180,99,size=32,plate=True,col=YEL)
    if KERAN+.4<=t<KAMAR[0]: label(d,9,0,99,['MAKAN'],310,178,None,size=24,plate=True,col=YEL)
    if KECIL[0]<=t<KAMAR[0]: label(d,9,0,99,['GERAK'],54,146,None,size=24,plate=True,col=GRN)
    L(KAMAR[1],BALIK[0]-.05,['SIT-UP TETEP BAGUS BUAT OTOT,','TAPI JANGAN CUMA ITU, YA'],180,99,size=32,plate=True,col=GRN)
    L(KAMAR[1]+1.0,BALIK[0]-.05,['ADA STUDI KECIL YANG HASILNYA','BEDA, JADI MASIH DITELITI'],180,144,size=24,plate=True)
    L(KAMAR[1]+1.0,BALIK[0]-.05,['SUMBER: KATCH 1984, VISPUTE 2011,','RAMIREZ-CAMPILLO 2022, BROBAKKEN 2023'],180,178,size=16,plate=True)
def frame(t):
    big=Image.fromarray(native(t)).resize((W3,H3),Image.NEAREST).convert('RGBA'); ov=Image.new('RGBA',(W3,H3),(0,0,0,0)); d=ImageDraw.Draw(ov)
    overlay(t,ov,d); merek.mark(ov); return Image.alpha_composite(big,ov).convert('RGB')
