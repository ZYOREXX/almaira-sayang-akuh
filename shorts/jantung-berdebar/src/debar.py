"""Episode 7: kenapa jantung berdebar sebelum mulai olahraga.
Lensa rontgen di dada -> tubuh tembus pandang -> jantung besar dan EKG -> kaki yang masih diam -> dua pelari dari atas -> papan skor -> Dinda -> balok start lagi (berulang)."""
from tokoh import *
from kram import label, keys, back
from merek import CREAM, DARK, font, shadowed
NW,NH,S=360,640,3; W3,H3=NW*S,NH*S
TOTAL=48.0; BPM=148.
# ---------------------------------------------------------------- jadwal (detik)
MUNDUR=(1.0,1.5); PINDAI=(3.5,4.3)
DENGAR=4.5; SARAF=(6.6,9.1); ADRE=(9.3,12.7); DORONG=(12.7,13.4)
NAIK=(14.9,17.0); KAKI=18.6; ATAS=(20.9,21.3); PAN=(26.0,26.9)
HITUNG=(29.5,32.9); PADAM=(35.3,36.0); BALIK=38.1; START=(41.2,41.7)
SIAP=(45.4,45.9); MASUK=(46.7,47.3)
def bpm(t): return keys(t,[(PINDAI[1],82),(SARAF[0]+.8,82),(SARAF[1],112),(ADRE[1],138),(DORONG[1],67),(NAIK[0],67),(NAIK[1],148)]) if PINDAI[1]<=t<KAKI else 138. if PINDAI[0]<=t<PINDAI[1] else BPM
_T=np.arange(0,TOTAL+1/240,1/240); _F=np.concatenate([[0],np.cumsum([bpm(x)/60/240 for x in _T[:-1]])]); _F-=_F[-1]-round(_F[-1])      # fase berakhir di bilangan bulat supaya sambungannya mulus
_F0=_F[0]; _F=_F-_F0*np.clip((PINDAI[0]-_T)/PINDAI[0],0,1)
def fase(t): return float(np.interp(t,_T,_F))
def detak(a,b):
    """waktu semua detak di antara a dan b, dipakai juga oleh audio"""
    n0,n1=int(math.ceil(fase(a)-1e-6)),int(math.floor(fase(b)-1e-6)); return [float(np.interp(n,_F,_T)) for n in range(n0,n1+1)]
# ---------------------------------------------------------------- 1 dan 8. garis start
PUS=(136,300)
def lebar(t,k,lens=True,look=(0,0)):
    a=stadion().copy(); ph=fase(t); dinda(a,k,ph,'tegang','rapat',1.2*math.sin(t*3.2),look)
    if lens: c=DADA(k); lensa(a,c[0],c[1],25,1.18,ph)
    return a
def lens_kam(t,u,k=1.):
    """u 0 = lensa memenuhi layar, 1 = gambar lebar"""
    e=ease(u); s=2.7**(1-e)*(1+.022*degup(fase(t))*(1-e)); c=DADA(k); p=(lerp(PUS[0],c[0],e),lerp(PUS[1],c[1],e)); a=stadion().copy(); ph=fase(t); dinda(a,k,ph,'tegang','rapat',1.2*math.sin(t*3.2))
    b=kam(a,s,c,p).copy(); tint(b,np.clip((YY-462)/34.,0,1)+bayer(XX,YY)*.6>.4,(50,16,40),.55*min(1.,(1-e)*4))          # bawah digelapkan, tempat watermark
    lensa(b,p[0],p[1],25*(100/25.)**(1-e),1.18*e,ph); return b
def hook(t):
    if t<MUNDUR[1]: return lens_kam(t,prog(t,*MUNDUR))
    return lebar(t,1.,look=(-.8,.3) if 2.2<t<3.0 else (0,0))
def akhir(t):
    k=ease(prog(t,*SIAP))
    if t<MASUK[0]: return lebar(t,k,t>START[1]+.2,(-.6,.2) if 42.4<t<43.6 else (0,0))
    return lens_kam(t,1-prog(t,*MASUK))
# ---------------------------------------------------------------- 2. tubuh tembus pandang
JLR_J=[(CX,226),(CX,262),(CX,304),(CX+3,322),(JX-2,334)]; JLR_A=[(CX,226),(CX,300),(CX,372),(CX+10,388),(CX+28,396)]
def tubuh(t):
    a=dasar_tubuh().copy(); ph=fase(t); ny=ease(prog(t,DENGAR+.8,DENGAR+1.2)); kd=.75+.25*math.sin(t*7)
    line(a,[(CX,228)]+SPN[1:],1.4,(196,150,70)); 
    for q in (-1,1): line(a,[(CX,372),(CX+q*10,388),(CX+q*28,396)],0,(196,150,70))
    line(a,JLR_J[2:],0,(196,150,70)); otak(a,CX,198,.98,ny*kd)
    if DENGAR<=t<SARAF[0]:                                                 # suara aba-aba masuk telinga
        for i in range(4):
            u=(t-DENGAR)*1.3-i*.34
            if 0<u<1: x=lerp(18,128,u); R0=9+u*10; q=np.arctan2(YY-220,XX-x+R0); tint(a,(np.abs(np.hypot(XX-x+R0,YY-220)-R0-6)<1.6)&(np.abs(q)<.8),YL,.95)
    su=t-SARAF[0]
    if su>0:
        line(a,JLR_J,1.6,mix((196,150,70),YL,min(su*3,1))); pulsa(a,JLR_J,[(su*1.25-i*.3)%1.4 if su*1.25>i*.3 else -1 for i in range(4)],YL)
    av=t-ADRE[0]
    if av>0:
        line(a,JLR_A,1.2,mix((196,150,70),YL,min(av*3,1))); line(a,[(2*CX-x,y) for x,y in JLR_A],1.2,mix((196,150,70),YL,min(av*3,1)))
        for P in (JLR_A,[(2*CX-x,y) for x,y in JLR_A]): pulsa(a,P,[av*1.4-i*.25 for i in range(3)],YL,2.2)
    k=ease(prog(t,ADRE[0]+.7,ADRE[0]+1.0)); 
    line(a,[(CX-9,470),(CX-9,390),(CX-10,372),(CX-4,364)],3.2,(60,92,168),(14,30,46)); line(a,[(CX-20,400),(CX-9,396)],2.2,(60,92,168),(14,30,46)); line(a,[(CX+20,400),(CX+4,404),(CX-9,404)],2.2,(60,92,168),(14,30,46))
    for q in (-1,1): adrenal(a,q,k*(.6+.4*math.sin(t*9)))
    if av>1.0:                                                            # tetes adrenalin ikut darah ke jantung
        for P,o in ((VENA,0.),([(CX+20,400),(CX+4,404),(CX-9,404),(CX-9,388),(CX-10,372),(CX-4,366)],.13)): pulsa(a,P,[((av-1.0)*.95-i*.2-o)%1.05 if (av-1.0)*.95>i*.2+o else -1 for i in range(5)],(255,150,60),2.4)
    b=degup(ph); g=max(prog(t,SARAF[0]+.7,SARAF[1]),0); tint(a,ell(JX,JY,36+6*b,38+6*b),(255,110,90),.16+.16*g*b); jantung(a,JX,JY,.40+.04*g,0.,b*(1+.5*g),(14,30,46))
    return a
# ---------------------------------------------------------------- 3. jantung besar + EKG
def besar(t):
    a=dasar_dada().copy(); ph=fase(t); b=degup(ph); n=prog(t,*NAIK); x,y=176,286
    tint(a,np.hypot(XX-x,YY-y)<100+16*b,(255,110,90),.05+.10*n*b); jantung(a,x,y,1.28,0.,b*(1+.4*n))
    xy=spline([(x-2*1.28,y-22*1.28),(x-6*1.28,y-46*1.28),(x+6*1.28,y-66*1.28),(x+24*1.28,y-68*1.28),(x+37*1.28,y-54*1.28)])
    for i in range(5):                                                     # darah keluar lewat aorta, satu gelombang tiap detak
        u=(ph%1)*1.25-i*.07
        if 0<u<1: p=xy[int(u*(len(xy)-1))]; disk(a,p[0],p[1],3.4,3.4,(255,214,196)); 
    a[pmask(a,rr(14,398,346,472,6))]=(8,20,26); g=(YY>400)&(YY<471)&(XX>16)&(XX<345); a[g&((XX%16==0)|(YY%16==0))]=(18,50,52)
    X=np.arange(18,344); ys=np.array([[446-ekg(fase(max(t-(343-u-v/6.)/92.,PINDAI[1]))) for v in range(7)] for u in X])   # kertas EKG bergeser, sekarang ada di kanan
    for i,u in enumerate(X): a[int(round(ys[i].min())):int(round(ys[i].max()))+2,u]=(110,250,170)
    disk(a,343,ys[-1,-1],3,3,(230,255,240)); return a
# ---------------------------------------------------------------- 5. dari atas, 6. papan skor, 7. Dinda dari depan
def dua(t): return atas(t,(t-ATAS[0])*148/60.,(t-ATAS[0])*108/60.)
def skor(t): u=prog(t,*HITUNG)*135; return papan(t,u,u,t*1.7)
@lru_cache(None)
def _latar():
    a=kam(stadion(),1.7,(120,300),(180,330)).copy(); r=np.asarray(Image.fromarray(a).resize((90,160),Image.BOX).resize((W,H),Image.NEAREST)); return r.copy()
def orang(t):
    a=_latar().copy(); k=t>=BALIK+.35; kd=any(0<t-z<.13 for z in (BALIK+.25,39.6,40.7)); f=fase(t); u=back(prog(t,PADAM[1]+.1,PADAM[1]+.4)); g=abs(math.cos(math.pi*prog(t,BALIK,BALIK+.4)))
    for x,y,r_ in ((240,212,4),(232,196,6)): 
        if u>.5: disk(a,x,y,r_,r_*.9,(255,250,240),ol=OL2)
    depan(a,f,'mantap' if k else 'cemas',2.5*math.sin(t*2.1),kd)
    pembatas(a)
    if u>0: awan(a,180,156,118*max(g,.12) if BALIK<t<BALIK+.4 else 118,34,max(u,.05))
    return a
# ---------------------------------------------------------------- perpindahan
def pindai(t):
    """palang pemindai turun: di atasnya sudah tembus pandang"""
    y=lerp(-20,H+20,ease(prog(t,*PINDAI))); a=np.where((YY<y)[...,None],tubuh(t),hook(t)); d=np.abs(YY-y); tint(a,(YY<y)&(YY>y-46)&(bayer(XX,YY)+.5>(y-YY)/46.),(150,250,240),.35); a[d<4]=(214,255,250); a[(d>=4)&(d<6)]=(90,210,210); return a
def lingkar(a,b,k,c):
    """detak membesar jadi lingkaran yang membuka adegan baru"""
    d=np.hypot(XX-c[0],YY-c[1]); r=440*k; o=np.where((d<r)[...,None],b,a); o[(np.abs(d-r)<5)&(YY<476)]=CR; o[(np.abs(d-r-18)<2)&(YY<476)]=(255,206,180); return o
def titik(a,b,k):
    """papan LED padam titik demi titik"""
    cx,cy=XX//8,YY//8; h=np.mod(np.sin(cx*12.9898+cy*78.233)*43758.5453,1); r=np.clip((k*1.7-h*.7)/1.,0,1)*6.2; m=np.hypot(XX-cx*8-3.5,YY-cy*8-3.5)<r; return np.where(m[...,None],b,a)
def geser(atas_,bawah,k): s=int(round(k*H)); return np.concatenate([atas_[H-s:],bawah[:H-s]])[:H] if s else bawah
def native(t):
    if t<PINDAI[0]: return hook(t)
    if t<PINDAI[1]: return pindai(t)
    if t<DORONG[0]: return tubuh(t)
    if t<DORONG[1]:
        u=prog(t,*DORONG); e=ease(u); a=kam(tubuh(DORONG[0]-.01),3.1**e,(JX,JY),(lerp(JX,176,e),lerp(JY,286,e)))
        if e<.55: return a
        b=besar(t); m=bayer(XX,YY)+.5<(e-.55)/.45; return np.where(m[...,None],b,a)
    if t<KAKI: return besar(t)
    if t<ATAS[0]: return kaki(prog(t,KAKI,ATAS[0]+.4),fase(t))
    if t<ATAS[1]: return lingkar(kaki(prog(t,KAKI,ATAS[0]+.4),fase(t)),dua(t),ease(prog(t,*ATAS)),(168,330))
    if t<PAN[0]: return dua(t)
    if t<PAN[1]: return geser(skor(t),dua(t),ease(prog(t,*PAN)))
    if t<PADAM[0]: return skor(t)
    if t<PADAM[1]: return titik(skor(t),orang(t),prog(t,*PADAM))
    if t<START[0]: return orang(t)
    if t<START[1]:
        k=ease(prog(t,*START)); s=int(round(k*W)); a,b=orang(START[0]),akhir(t); return np.concatenate([a[:,s:],b[:,:s]],1)
    return akhir(t)
YEL,COL,HOT,GRN=(255,214,96),(170,222,252),(255,160,130),(160,240,180)
def overlay(t,ov,d):
    L=lambda t0,t1,lines,x,y,**k: label(d,t,t0,t1,lines,x,y,None,**k)
    def big(s,x,y,size,col,plate=True):
        if plate: w=font(size).getlength(s)/2+12; h=size/2+10; d.rectangle((x*S-w,y*S-h,x*S+w,y*S+h),fill=DARK+(235,))
        shadowed(d,(x*S,y*S),s,font(size),1.,anchor='mm',col=col)
    def angka(s,x,y,size,col,kecil=32):
        f,g=font(size),font(kecil); w,v=f.getlength(s),g.getlength('/MENIT'); tot=w+v+10; x0=x*S-tot/2; d.rectangle((x0-14,y*S-size/2-10,x0+tot+12,y*S+size/2+8),fill=DARK+(235,))
        shadowed(d,(x0+w/2,y*S),s,f,1.,anchor='mm',col=col); shadowed(d,(x0+w+10+v/2,y*S+size/2-kecil/2-4),'/MENIT',g,1.,anchor='mm',col=col)
    if t<PINDAI[0]+.2: label(d,9,0,99 if t<PINDAI[0] else 9.2-(t-PINDAI[0]),['BELUM LARI,','KOK UDAH DEG-DEGAN?!'],180,101,None,size=48,plate=True,col=CREAM)
    if t>MASUK[0]-.75: label(d,t,MASUK[0]-.75,99,['BELUM LARI,','KOK UDAH DEG-DEGAN?!'],180,101,None,size=48,plate=True,col=CREAM)
    if 1.6<=t<PINDAI[0]: big('148 DETAK/MENIT',180,153,32,HOT)
    L(DENGAR,SARAF[0]-.05,['BEGITU DENGER ABA-ABA,','OTAK KASIH KODE: SIAP TEMPUR'],180,104,size=32,plate=True)
    L(SARAF[0]+.05,ADRE[0]-.05,['JANTUNG LANGSUNG','DIKABARIN LEWAT SARAF'],180,104,size=32,plate=True,col=YEL)
    L(ADRE[0]+.05,DORONG[0]+.1,['HABIS ITU ADRENALIN','NYUSUL LEWAT DARAH'],180,104,size=32,plate=True,col=HOT)
    if ADRE[0]+.8<=t<DORONG[0]: L(ADRE[0]+.8,DORONG[0],['KELENJAR DI ATAS GINJAL'],184,462,size=24,plate=True,col=HOT)
    if t>=DORONG[1] and t<KAKI:
        L(DORONG[1],NAIK[0]+.1,['PELARI SPRINT LAGI SANTAI:'],180,99,size=32,plate=True); L(NAIK[0]+.15,KAKI,['PAS MAU START:'],180,99,size=32,plate=True,col=HOT)
        n=int(round(bpm(t))); angka(str(n),180,134,80,mix(COL,YEL,(n-67)/81.))
    L(KAKI+.05,ATAS[0]+.1,['DARAH UDAH DIPOMPA DULUAN,','PADAHAL KAKINYA MASIH DIEM'],180,102,size=32,plate=True)
    if ATAS[1]<=t<PAN[0]+.05:
        angka('148',93,214,64,YEL,24); angka('108',266,214,64,GRN,24); L(ATAS[1],PAN[0]+.05,['SPRINTER'],93,240,size=24,plate=True); L(ATAS[1]+.3,PAN[0]+.05,['JARAK JAUH'],266,240,size=24,plate=True)
        L(ATAS[1]+.9,PAN[0]+.05,['MAKIN NGEBUT LARINYA NANTI,','MAKIN KENCENG DEG-DEGANNYA'],180,106,size=32,plate=True)
    L(PAN[1],28.35,['TERUS, ADA GUNANYA?'],180,102,size=40,plate=True,col=YEL)
    L(28.4,31.4,['ADA. 15 ORANG NGAYUH 2 KALI,','SAMPAI NGGAK KUAT LAGI'],180,104,size=32,plate=True)
    L(33.0,PADAM[0]+.1,['YANG SEMPAT DEG-DEGAN DULU,','KUATNYA LEBIH LAMA'],180,104,size=32,plate=True,col=GRN)
    if PAN[1]<=t<PADAM[0]+.15:
        u=prog(t,*HITUNG)*135
        for y,s,mx,col in ((170,'DADAKAN',119,LA),(304,'PAKAI ABA-ABA',135,LH)):
            shadowed(d,((232)*S,(y+20)*S),s,font(40 if len(s)<9 else 32),1.,anchor='mm',col=col); shadowed(d,(232*S,(y+56)*S),'%d DETIK'%int(min(u,mx)),font(48),1.,anchor='mm',col=col)
    L(PADAM[1]-.1,BALIK+1.0,['JADI KALAU DEG-DEGAN LAGI,'],180,97,size=32,plate=True); L(BALIK+1.1,START[0]+.05,['INGET: BADANMU LAGI SIAP-SIAP'],180,97,size=32,plate=True,col=GRN)
    if PADAM[1]+.45<=t<START[0]:
        s=['DUH, TAKUT GAGAL'] if t<BALIK+.05 else ['OKE, BADANKU SIAP'] if t>BALIK+.35 else []
        for i,l in enumerate(s): d.text((540,156*S),l,font=font(32),fill=(178,48,60) if t<BALIK+.05 else (28,110,84),anchor='mm')
    L(START[1],45.3,['TAPI KALAU SAMPAI NYERI DADA,','SESAK, ATAU MAU PINGSAN:','BERHENTI, TERUS PERIKSA'],180,110,size=32,plate=True,col=HOT)
    L(START[1]+.3,45.3,['SUMBER: MCARDLE 1967, FRENCH 2007,','MIYAMOTO 2022, MOORE 2015, NHS'],180,166,size=16,plate=True)
def frame(t):
    big=Image.fromarray(native(t)).resize((W3,H3),Image.NEAREST).convert('RGBA'); ov=Image.new('RGBA',(W3,H3),(0,0,0,0)); d=ImageDraw.Draw(ov)
    overlay(t,ov,d); merek.mark(ov); return Image.alpha_composite(big,ov).convert('RGB')
