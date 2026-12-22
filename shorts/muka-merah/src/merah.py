"""Episode 9: muka merah saat olahraga.
Kamera selfie salah kira -> pabrik otot -> jalan tol darah ke kulit -> peta aliran darah di muka -> tiga warna kulit -> ngadem -> ponsel darurat -> kembali ke kamera."""
from rara import *
from kram import label, keys, back
from merek import CREAM, DARK, font, shadowed
NW,NH,S=360,640,3; W3,H3=NW*S,NH*S
TOTAL=47.6
# ---------------------------------------------------------------- jadwal (detik), dipakai juga oleh audio
MERAH=(.15,1.0); DING=1.05; TOMAT=(1.15,1.45); JEPRET=3.45; GESER=(3.6,4.05)
KIRIM=[4.3+i*.56 for i in range(8)]; JENIS=[1,1,0,1,1,1,0,1]; TIBA=1.35; IRIS=(11.0,11.7)
LEBAR=(14.2,15.1); BELAH=(20.5,21.1); TINGKAT=(22.6,24.3,26.0); LARUT=(29.4,29.9)
MODE=(31.5,33.95); LEMPAR=(35.3,35.7); SEMPROT=(36.4,37.0,37.6); KIPAS=(37.9,38.3); PONSEL=(40.7,41.15)
NOTIF=(41.5,42.3,43.1); TELP=44.0; BUKA=(45.3,45.9)
# ---------------------------------------------------------------- 1. selfie
def kasih(t): return lerp(.35,1.,ease(prog(t,*MERAH)))
def selfie_(t,awal=False):
    tm=0. if awal else back(prog(t,*TOMAT)) if t>TOMAT[0] else 0.; lk=0. if awal else ease(prog(t,1.9,2.05))*(1-ease(prog(t,2.7,2.85)))
    a=selfie(t,.35 if awal else kasih(t),'ngos',any(0<t-z<.12 for z in (.7,3.0)) and not awal,lk*.9,tm,1.2*math.sin(t*5),1.,.5+.5*math.sin(t*9)); bilah(a,t,0<t-JEPRET<.2)
    j=0 if t<DING or awal else 6*math.exp(-9*(t-DING)); kotak_deteksi(a,80-j,150-j,280+j,374+j,(255,220,90) if t<DING or awal else (255,110,84))
    if 0<=t-JEPRET<.16: tint(a,YY<468,(255,255,255),1-(t-JEPRET)/.16*.8)
    return a
# ---------------------------------------------------------------- 2. pabrik
def pabrik_(t):
    B=[]; jp=jg=0
    for z,p in zip(KIRIM,JENIS):
        u=t-z
        if u<0: continue
        if u>=TIBA: jp+=p; jg+=1-p; continue
        xe=204 if p else 310
        if u<.2: x,y=52,lerp(200,221,(u/.2)**2)
        elif u<1.0: k=(u-.2)/.8; x,y=lerp(52,xe-(0 if p else 62),k),221
        else: k=(u-1.0)/.35; x,y=(xe,lerp(221,282,k*k)) if p else (lerp(248,310,k),221-22*math.sin(math.pi*min(k*1.1,1))+61*k*k)
        B.append((x,y,(prog(u,.9,1.1) if p else 0.)))
    ny=clamp(sum(p*prog(t,z+TIBA,z+TIBA+.4) for z,p in zip(KIRIM,JENIS))/6); return pabrik(t,B,jp,jg,ny)
def hitung(t): return sum(p and t>=z+TIBA for z,p in zip(KIRIM,JENIS)),sum((not p) and t>=z+TIBA for z,p in zip(KIRIM,JENIS))
# ---------------------------------------------------------------- 3. jalan tol
V0,V1=.15,.27
def arus(t):
    T1=LEBAR[0]; A=[]; F=[]
    def jejak(s,j,v):
        s=s%1 if s>=0 else -1
        if s<0: return
        if s<.42: x,y,p=-j,lerp(478,236,s/.42),1.
        elif s<.58: k=(s-.42)/.16; x,y,p=-j*math.cos(math.pi*k),236-10*math.sin(math.pi*k),clamp(1-k*2.4)
        else: x,y,p=j,lerp(236,478,(s-.58)/.42),0.
        if y<456: A.append((x,y,p))
        g=(s-.46)/v
        if 0<g<1.3: F.append((x*.0-j*math.cos(math.pi*.25),g))
    base=V0*(t-IRIS[0])+(V1-V0)*max(0,t-T1-.4)
    for i in range(6): jejak(base+i/6,.5,V1)
    if t>T1+.3:
        for j in (.2,.8):
            for i in range(6): u=V1*(t-T1-.3)-i/6-(.05 if j>.5 else .1); jejak(u,j,V1) if u>=0 else None
    return A,F
def tol_(t):
    e=ease(prog(t,*LEBAR)); A,F=arus(t); a=tol(t,e,A,ease(prog(t,LEBAR[0]-.25,LEBAR[0]+.3))); w=lerp(30,138,e)
    for x,g in F:
        X=180+x*w; r=9*(1-g/1.3)+1.5; api(a,X+3*math.sin(g*8),184-30*g,r,t+x*5)
        for q in (-1,1): m=(np.abs(XX-(X+q*13+3*np.sin(YY/5.+t*8)))<1.4)&(np.abs(YY-(176-34*g))<8*(1-g/1.3)); tint(a,m,(255,150,90),.8)
    if e>.9:
        for i in range(7): x=24+i*52; q=(t*.6+i*.31)%1; tetes(a,x,193+3*q,1+3.4*q)
    return a
# ---------------------------------------------------------------- 4. peta aliran darah
MX,MY,MZ=176,288,1.8
def deras(t): return sum(v*ease(prog(t,z,z+.5)) for z,v in zip(TINGKAT,(.34,.33,.33)))
def peta_(t):
    b=np.full((H,W,3),40,np.uint8); bahu(b,MX,MY,MZ); M=muka(b,MX,MY,MZ,mood='ngos',ay=.5+.5*math.sin(t*10),kedip=any(0<t-z<.12 for z in (23.4,28.1))); g=deras(t); o=peta(b,M,g+.03*math.sin(t*7)*(g>.1),MX,MY,MZ)
    d=YY>=462; tint(o,d,(8,6,20),.72); skala(o,326,196,396); sepeda_kecil(o,58,436,t,.8+1.3*g); return o
# ---------------------------------------------------------------- 5. tiga warna kulit
ORG=((S1,H1,'kuncir',KA),(S2,H2,'hijab',KB),(S3,H2,'cepak',KC))
@lru_cache(None)
def trio_(peta_nya,kd):
    a=(np.full((H,W,3),40,np.uint8) if peta_nya else taman().copy()); Z=.92; o=None; f=[]
    for i,(Sk,RB,g,K) in enumerate(ORG):
        x,y=64+i*116,322; bahu(a,x,y,Z,Sk,K,g=='hijab'); M=muka(a,x,y,Z,Sk,RB,g,0. if peta_nya else (1.,.8,.34)[i],'ngos',0.,kd==i,0.,K); f.append((M,x,y,g!='hijab'))
    if peta_nya:
        A=[peta(a,M,1.,x,y,Z,tl) for M,x,y,tl in f]; a=np.where((XX<122)[...,None],A[0],np.where((XX<238)[...,None],A[1],A[2]))
        for (M,x,y,tl),A_ in zip(f,A): a[M['muka']]=A_[M['muka']]
    m=YY>=452; a[m]=(92,54,40) if not peta_nya else (30,18,70); a[452:455]=(190,130,84) if not peta_nya else (92,30,152); m=YY>=470; a[m]=(34,18,24) if not peta_nya else (12,8,30); return a
def trio(t):
    p=t<MODE[0] or t>=MODE[1]; a=trio_(p,next((i for i,z in enumerate((32.3,32.9,33.4)) if 0<t-z<.12),-1)).copy()
    if not p: [uap(a,64+i*116,262,t+i*.3,1,40,.8) for i in range(3)]; [tetes(a,64+i*116+u,310+26*((t*.6+i*.3)%1),3.4) for i,u in enumerate((-30,24,30))]
    for z in MODE:
        if 0<=t-z<.1: tint(a,YY<470,(255,255,255),.55)
    return a
# ---------------------------------------------------------------- 6. ngadem
def adem(t):
    a=teduh().copy(); m=1-.85*ease(prog(t,SEMPROT[0],40.2)); kp=back(prog(t,*KIPAS)) if t>KIPAS[0] else 0.; sm=max([0]+[1-prog(t,z,z+.3) for z in SEMPROT if t>=z]); x,y,z=176,284,1.6
    ang=ease(prog(t,KIPAS[1],KIPAS[1]+.4)); lega=t>SEMPROT[1]; bahu(a,x,y,z); muka(a,x,y,z,merah=m,mood='lega' if lega else 'ngos',ay=ang*(-8+3*math.sin(t*17)))
    m2=YY>=452; a[m2]=(74,56,58); a[452:455]=(150,120,110); a[YY>=470]=(30,24,32)
    xs=314+60*ease(prog(t,38.3,38.7)); semprot(a,xs,300,sm)
    for z0 in SEMPROT:
        u=t-z0
        if 0<=u<.5:
            for i in range(16): v=.4+.6*((i*37)%16)/16; an=math.pi+((i*7)%16-8)*.045; d=150*v*min(u/.28,1); tetes(a,xs-22+d*math.cos(an),291+d*math.sin(an)+26*u*u,1.5+(i%3)*.6)
    if t>SEMPROT[0]+.25: [tetes(a,x+u,y+v+4*((t*.5+i*.3)%1),2.8) for i,(u,v) in enumerate(((-44,-22),(38,-34),(-30,34),(50,24),(8,-40),(20,46)))]
    if kp>0: kipas(a,lerp(-60,46,kp),350,t,1.25); [tint(a,(np.abs(YY-(312+i*20+3*np.sin(XX/9.-t*20)))<1)&(XX>76)&(XX<76+60*((t*2.4+i*.4)%1)),(236,255,250),.8) for i in range(4)]
    return a
# ---------------------------------------------------------------- 7. ponsel darurat
def ikon(a,k,x,y):
    if k==0: 
        for i in range(60): an=i*.21; r=1+i*.19; a[int(y+r*math.sin(an)),int(x+r*math.cos(an))]=(232,72,64); a[int(y+r*math.sin(an))+1,int(x+r*math.cos(an))]=(232,72,64)
    elif k==1: disk(a,x-8,y+3,5,5,P2(S1[3]),ol=OL2); tub(a,[(x-3,y+5),(x+8,y+5)],3,KA); [line(a,[(x-9+i*6,y-9),(x-6+i*6,y-5)],1,(232,72,64)) for i in range(3)]
    else: disk(a,x,y,10,10,(255,255,255),ol=(232,72,64)); line(a,[(x,y),(x,y-7)],1,(40,30,50)); line(a,[(x,y),(x,y+6)],1,(232,72,64)); 
def layar_darurat(a,t,dy=0):
    x0,y0,x1,y1=ponsel(a,dy); m=pmask(a,rr(x0,y0,x1,y1+30,14)); a[m]=R('5c1a30','6e2038','84283e')[np.clip(np.round((YY-160)/150.+bayer(XX,YY)*.8),0,2).astype(int)][m]; shape(a,rr(150,y0+4,210,y0+12,4),(20,18,28))
    for i,z in enumerate(NOTIF):
        if t<z: continue
        k=back(prog(t,z,z+.25)); y=int(210+i*62+dy); w=int(122*max(k,.05)); shape(a,rr(180-w,y-23,180+w,y+23,9),(252,244,238),(60,14,30)); k>.9 and ikon(a,i,78,y)
    if t>=TELP: s=1+.04*math.sin((t-TELP)*14); y=int(402+dy); blob(a,pmask(a,rr(180-104*s,y-20*s,180+104*s,y+20*s,18)),R('0e6a48','1c9460','38bc7c','70dca0'),16)
def darurat(t):
    a=teduh().copy(); tint(a,YY>=0,(24,12,24),.5); layar_darurat(a,t,int(round((1-ease(prog(t,*PONSEL)))*340))); a[YY>=470]=(22,18,28); return a
def buka(t):
    """layar ponsel membesar jadi kamera lagi"""
    k=ease(prog(t,*BUKA)); a=darurat(BUKA[0]-.01).copy(); q=selfie_(t-TOTAL,True); x0,x1=int(lerp(46,0,k)),int(lerp(314,W,k)); y0,y1=int(lerp(160,0,k)),int(lerp(468,H,k)); h,w=y1-y0,x1-x0
    vis=int(lerp(414,H,k)); im=np.asarray(Image.fromarray(q[:vis]).resize((w,h),Image.NEAREST)); a[y0:y1,x0:x1]=im; return a
# ---------------------------------------------------------------- perpindahan
def gelap(o): tint(o,(YY>=470)&(o.mean(2)>60),(24,14,22),.8); return o
def naik(a,b,k): s=int(round(ease(k)*H)); return gelap(np.concatenate([a[s:],b[:s]])) if s else a
def iris(a,b,k):
    if k<.5: c,r,o=(160,390),lerp(420,0,ease(k*2)),a
    else: c,r,o=(180,300),lerp(0,460,ease(k*2-1)),b
    d=np.hypot(XX-c[0],YY-c[1]); o=o.copy(); o[d>=r]=(26,8,24); o[(d>=r)&(d<r+4)]=(255,170,90); return o
def belah(a,b,k):
    e=ease(k); o=b.copy(); u=int(e*204); v=int(e*(H-204)); o[:204-u]=a[u:204]; 
    if v<H-204: o[204+v:]=a[204:H-v]
    return gelap(o)
def lempar(a,b,k):
    s=int(round(ease(k)*W)); o=np.concatenate([a[:,s:],b[:,:s]],1) if s else a; n=int(16*math.sin(math.pi*k)); 
    return o if n<2 else gelap((sum(o[:,np.clip(np.arange(W)-i*n//2,0,W-1)].astype(int) for i in range(3))//3).astype(np.uint8))
def native(t):
    if t<GESER[0]: return selfie_(t)
    if t<GESER[1]: return naik(selfie_(t),pabrik_(t),prog(t,*GESER))
    if t<IRIS[0]: return pabrik_(t)
    if t<IRIS[1]: return iris(pabrik_(t),tol_(t),prog(t,*IRIS))
    if t<BELAH[0]: return tol_(t)
    if t<BELAH[1]: return belah(tol_(t),peta_(t),prog(t,*BELAH))
    if t<LARUT[0]: return peta_(t)
    if t<LARUT[1]: return np.where((bayer(XX,YY)+.5<prog(t,*LARUT))[...,None],trio(t),peta_(t))
    if t<LEMPAR[0]: return trio(t)
    if t<LEMPAR[1]: return lempar(trio(t),adem(t),prog(t,*LEMPAR))
    if t<PONSEL[0]: return adem(t)
    if t<BUKA[0]:
        if t<PONSEL[1]: return np.where((bayer(XX,YY)+.5<prog(t,*PONSEL)*1.6)[...,None],darurat(t),adem(t))
        return darurat(t)
    if t<BUKA[1]: return gelap(buka(t))
    return selfie_(t-TOTAL,True)
YEL,COL,HOT,GRN=(255,214,96),(170,222,252),(255,160,130),(160,240,180)
HOOK=['HABIS LARI, KOK MUKA','KAYAK TOMAT?!']
def overlay(t,ov,d):
    L=lambda t0,t1,lines,x,y,**k: label(d,t,t0,t1,lines,x,y,None,**k); K=lambda s,x,y,c=CREAM,z=24: label(d,9,0,99,[s],x,y,None,size=z,plate=True,col=c)
    if t<GESER[0]+.2: label(d,9,0,99 if t<GESER[0] else 9.2-(t-GESER[0]),HOOK,180,97,None,size=48,plate=True)
    if t>=BUKA[1]-.15: label(d,t,BUKA[1]-.15,99,HOOK,180,97,None,size=48,plate=True)
    if t<GESER[0] or t>=BUKA[1]: (K('WAJAH 99%',124,388,YEL) if t<DING or t>=BUKA[1] else K('TOMAT 99%',124,388,HOT))
    L(GESER[1],6.6,['OTOTMU LAGI KERJA KERAS,','KAYAK PABRIK'],180,99,size=32,plate=True)
    L(6.7,9.3,['DARI 8 ENERGI, CUMA 2','YANG JADI GERAK'],180,99,size=32,plate=True)
    L(9.4,IRIS[0]+.1,['SISANYA? JADI PANAS'],180,104,size=40,plate=True,col=HOT)
    if GESER[1]<=t<IRIS[0]: p,g=hitung(t); K('PANAS %d'%p,140,316,HOT); K('GERAK %d'%g,310,309,GRN)
    L(IRIS[1],14.0,['PANASNYA HARUS DIBUANG,','KURIRNYA DARAH'],180,99,size=32,plate=True)
    L(14.1,16.8,['MAKANYA PEMBULUH DARAH','DI KULIT MELEBAR'],180,99,size=32,plate=True,col=YEL)
    L(16.9,BELAH[0]+.1,['BIASANYA SEGELAS SEMENIT,','PAS KEPANASAN BISA 6-8 LITER'],180,99,size=32,plate=True)
    if IRIS[1]<=t<BELAH[0]: K('KULIT',40,226,CREAM)
    L(BELAH[1],24.1,['12 ORANG NGAYUH SEPEDA,','ALIRAN DARAH MUKANYA DIUKUR'],180,99,size=32,plate=True)
    L(24.2,26.8,['MAKIN BERAT NGAYUHNYA,','MAKIN DERES ALIRANNYA'],180,99,size=32,plate=True,col=YEL)
    L(26.9,LARUT[0]+.1,['YANG KALEM CUMA BIBIR'],180,107,size=32,plate=True,col=COL)
    if BELAH[1]<=t<LARUT[0]:
        n=sum(t>=z for z in TINGKAT); K(('SANTAI','120 DETAK','140 DETAK','160 DETAK')[n],58,374,(CREAM,YEL,(255,180,100),HOT)[n]); K('DERES',316,184,YEL)
    L(LARUT[1]-.1,MODE[0],['MUKA TEMENMU','GAK KELIATAN MERAH?'],180,99,size=32,plate=True)
    L(MODE[0]+.05,MODE[1],['DI KULIT GELAP, MERAHNYA','EMANG SUSAH KELIATAN'],180,99,size=32,plate=True)
    L(MODE[1]+.05,LEMPAR[0]+.1,['BUKAN BERARTI DIA','GAK KEPANASAN'],180,99,size=32,plate=True,col=YEL)
    L(LEMPAR[1],38.4,['BIAR CEPET ADEM: NEPI,','BASAHIN MUKA, KIPASIN'],180,99,size=32,plate=True,col=GRN)
    L(38.5,PONSEL[0]+.1,['DI UJI KECIL, ALIRAN DARAH','DI MUKA TURUN 64%'],180,99,size=32,plate=True)
    L(PONSEL[1]-.1,BUKA[0],['KALAU ADA TANDA INI,','JANGAN DITUNGGU'],180,91,size=32,plate=True,col=HOT)
    L(NOTIF[1],BUKA[0],['SUMBER: HAYASHI 2021, CHARKOUDIAN 2003,','WENDT 2007, MIYAZAWA 2012, NHS'],180,133,size=16,plate=True)
    if PONSEL[1]<=t<BUKA[0]:
        for z,y,s in zip(NOTIF,(210,272,334),('BINGUNG, NGELANTUR','KEJANG, PINGSAN','30 MENIT GAK PULIH')):
            if t>=z+.2: d.text((98*S,(y+1)*S),s,font=font(32),fill=(60,20,34),anchor='lm')
        if t>=TELP: d.text((180*S,403*S),'TELEPON 119',font=font(40),fill=(255,255,255),anchor='mm')
def frame(t):
    big=Image.fromarray(native(t)).resize((W3,H3),Image.NEAREST).convert('RGBA'); ov=Image.new('RGBA',(W3,H3),(0,0,0,0)); d=ImageDraw.Draw(ov)
    overlay(t,ov,d); merek.mark(ov); return Image.alpha_composite(big,ov).convert('RGB')
