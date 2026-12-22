"""Episode 11: kenapa otot kedutan habis olahraga?
Betis di sofa dan kucing -> saraf dan serat otot -> layar USG -> ruang ganti -> barisan tersangka -> klinik -> sofa lagi (berulang)."""
from oren import *
from kram import label, keys, back
from merek import CREAM, DARK, font, shadowed
NW,NH,S=360,640,3; W3,H3=NW*S,NH*S
TOTAL=48.4
# ---------------------------------------------------------------- jadwal (detik), dipakai juga oleh audio
BETIS=[-.9,-.7,0.,.2,.78,.98,1.18,1.9,2.1,2.62,2.8,3.14]; TEPUK=(1.18,2.62); MASUK=(3.3,3.8)
PERINTAH=(4.5,5.45,6.4); KUPLUK=(7.2,7.65); LETUP=(8.4,9.15,9.4,10.35,10.95,11.15,11.95); SAPU=(12.4,13.0)
JAM=(13.7,19.7); HITUNG=[13.95,14.25,14.4,14.95,15.5,15.65,16.1,16.55,16.7,17.2,17.45,17.9,18.05,18.4,18.75,19.1,19.4]; MOSAIK=(20.9,21.5)
KILAT=[(22.3,0),(22.75,0),(23.2,0),(23.65,0),(24.2,1)]; PADAM=(27.4,28.0); SOROT=[(28.0,64),(30.9,64),(31.25,180),(33.9,180),(34.2,296)]; CAP=(29.7,32.8,35.2); JEJAK=(36.4,37.1)
BARIS=(37.6,38.8,40.0); CAKAR=(42.3,42.85); BANGUN=47.2; DUDUK=47.55
def denyut(t,Z,tau=.075): return max([0.]+[math.exp(-(t-z)/tau)*min(1,(t-z)/.02+.4) for z in Z if 0<=t-z<.6])
# ---------------------------------------------------------------- 1 dan 7. sofa
def hook(t,naik=0.):
    a=dasar_ruang().copy(); b=12*denyut(t,BETIS); st=11*denyut(t,(TEPUK[1]+.03,),.12); sofa_kaki(a,b,st,1.5*math.sin(t*40)*(b>1)); p=None
    for z in TEPUK:
        if -.3<t-z<.42: k=ease(prog(t,z-.16,z)) if t<z else 1-ease(prog(t,z+.08,z+.4)); p=(lerp(212,218,k),lerp(404,343,k))
    m='kaget' if 0<t-TEPUK[1]<.5 else 'buru'; oren(a,188,450-naik,.92,m,(.55+.25*math.sin(t*3),-1),p,t*2*math.pi*.9,miring=.05*math.sin(t*3)); garis_kedut(a,b); return a
def akhir(t):
    if t>=DUDUK: k=prog(t,DUDUK,DUDUK+.3); return hook(t-TOTAL,34*math.sin(math.pi*k))
    a=dasar_ruang().copy(); b=12*denyut(t,(BANGUN,)); sofa_kaki(a,b); oren_tidur(a,204,450,1.,t*2.1,'tidur' if t<BANGUN+.05 else 'kaget'); t<BANGUN and zzz(a,170,394,t); garis_kedut(a,b); return a
# ---------------------------------------------------------------- 2. saraf
def saraf_(t):
    a=dasar_saraf().copy(); us=[]; otk=0.; tr=0.; ny=0.
    for z in PERINTAH:
        u=t-z
        if 0<=u<1.2: otk=max(otk,math.exp(-u/.22)); u<.36 and us.extend([(0,u/.36),(0,u/.36-.16)]); .36<=u<.62 and us.extend([(j,(u-.36)/.26) for j in (1,2,3)]); u>=.6 and (tr:=max(tr,math.sin(math.pi*min(1,(u-.6)/.55)))) ; u>=.58 and (ny:=max(ny,math.exp(-(u-.58)/.12)))
    lt=0.
    for z in LETUP:
        u=t-z
        if 0<=u<.8: lt=max(lt,math.exp(-u/.09)); .03<=u<.2 and us.extend([(j,(u-.03)/.17) for j in (1,2,3)]); u>=.18 and (tr:=max(tr,math.exp(-(u-.18)/.1))); u>=.18 and (ny:=max(ny,math.exp(-(u-.18)/.1)))
    saraf(a,t,tr,ny,otk,ease(prog(t,*KUPLUK)),us,lt); return a
# ---------------------------------------------------------------- 3. USG
def usg_(t):
    a=dasar_usg().copy(); r=np.random.RandomState(21); P=[(r.randint(50,214),r.randint(40,122)) for _ in HITUNG]; L=[(x,y,math.exp(-((t-z-.05)/.07)**2)+.5*math.exp(-((t-z-.2)/.06)**2)) for (x,y),z in zip(P,HITUNG) if -.1<t-z<.5]
    layar_usg(a,t,L,0); paha_probe(a,t,7*denyut(t,HITUNG),7*math.sin(t*.9)); return a
# ---------------------------------------------------------------- 4. ruang ganti
SIT=lambda n: dict(cond=.05+.012*math.sin(n),kaki=[((25,0),(27,24)),((22,1),(20,24))],tangan=[((9,-18),(21,-8)),((12,-20),(24,-10))],perut=.1)
G1=R('2c7a4c','44a464','74cc88','b0ecb4','dcfadc'); G2=R('1c4a8c','2c68b8','5490dc','94bcf0','c8dcfa'); B1=R('1a1420','2c2434','443a50','64586e'); B2=R('3c1c10','5c3018','844a28','a86c44'); S2_=R('8a4c3a','b06c4c','d49464','eeb684','fad0a0','ffe6c4'); C2=R('5c1c24','842c34','b04448','d47070')
def ganti(t):
    a=ruang_ganti().copy(); D=[[z for z,o in KILAT if o==i] for i in (0,1)]; E=[D[0]+[25.1,25.35,25.95,26.2,26.9],D[1]+[25.6]]
    for i,(x,sg,nv,hb,sk) in enumerate(((84,G1,NVY,B1,None),(236,G2,C2,B2,S2_))):
        k=denyut(t,E[i],.1); p=SIT(t*3+i); kd=(t+i*1.3)%2.6<.12; p.update(look=0,kedip=kd); orang(a,x,388,p,1.75,sg,nv,hb,sk)
        if k>.1: X,Y=x+22,381; [line(a,[(X+u*12,Y-9+2*abs(u)),(X+u*17,Y-17+abs(u)*3)],1,(255,240,150)) for u in (-1,0,1)]
        for j,z in enumerate(D[i]):
            if t>=z: q=ease(prog(t,z,z+.4)); kilat(a,lerp(x+22,(x-24+j*18) if i==0 else x+4,q),lerp(372,226,q)-22*math.sin(math.pi*q),lerp(.5,.85,q)+.12*max(0,1-abs(t-z-.42)/.1))
    bola_tangan(a,184,394,13); return a
# ---------------------------------------------------------------- 5. barisan tersangka
def baris(t):
    a=dasar_baris().copy(); x=keys(t,SOROT); C=[t>=z for z in CAP]; M=('nyengir' if C[0] else 'datar','takut','datar' if t<34 else 'takut')
    for i,(j,u) in enumerate((('latihan',64),('garam',180),('kopi',296))): on=abs(x-u)<30; tersangka(a,j,u,434-(1.5*abs(math.sin(t*16)) if on and M[i]=='takut' else 0),M[i],t,max(-1,min(1,(x+44-u)/40.)))
    ox=keys(t,[(28.0,118),(30.9,118),(31.4,236),(33.9,236),(34.4,240)]); jl=any(p<t<q for p,q in ((30.9,31.4),(33.9,34.4))); oren(a,ox,459-3*abs(math.sin(t*14))*jl,.62,'serius',(-1 if ox-x>0 else 1,-.7),ekor=t*4,topi='detektif',pegang=((ox-26,425+2*math.sin(t*3)),lup(13)) if t<34.0 else None,cakar=None if t<34.0 else (ox+25,425+2*math.sin(t*3)))
    if t>=34.0: h=(ox+25,425+2*math.sin(t*3)); lup(13,1)(a,*h); disk(a,*h,4,3.7,P2(PT[2]),ol=OL2)
    terang=ease(prog(t,CAP[2]+.5,CAP[2]+.8)); sorot(a,[(x,58)],.52*(1-terang))
    for i,(u,(s1,s2,c)) in enumerate(zip((64,180,296),(('COCOK','',(40,150,80)),('BELUM','PASTI',(200,60,50)),('BELUM','PASTI',(200,60,50))))): t>=CAP[i] and cap(a,u,(312,326,330)[i],s1,s2,c,prog(t,CAP[i],CAP[i]+.12))
    return a
# ---------------------------------------------------------------- 6. klinik
def klinik(t):
    a=dasar_klinik().copy(); n=sum(t>=z for z in BARIS)-1; ty=keys(t,[(37.2,250),(BARIS[0],200),(BARIS[1]-.25,200),(BARIS[1],280),(BARIS[2]-.25,280),(BARIS[2],352),(CAKAR[1],352)])
    for j,z in enumerate(BARIS):
        k=back(prog(t,z,z+.25))
        if k>0: b=np.zeros((H,W,3),np.uint8); ikon(b,j,154,(200,280,356)[j],t); b=kam(b,max(k,.05),(154,(200,280,356)[j]),(154,(200,280,356)[j])); m=b.any(2); a[m]=b[m]
    h=(108,lerp(306,344,(ty-200)/152)); oren(a,62,452,.95,'senang',(1,-.4+.6*(ty-200)/152),h,t*3,'dokter',True); tongkat(132,ty)(a,*h); disk(a,*h,6.2,5.8,P2(PT[2]),ol=OL2); return a
# ---------------------------------------------------------------- perpindahan
def gelap(o): tint(o,(YY>=467)&(o.mean(2)>58),(22,18,28),.84); return o
def masuk(t,k):
    s=1+13*k**2.2; j=min(1,ease(min(1,k*1.5))); a=kam(hook(t),s,(lerp(180,KX,j),lerp(300,KYY-34,j)),(180,300)); b=saraf_(t); m=bayer(XX,YY)+.5<prog(k,.68,1.)*1.05; a[m]=b[m]; return gelap(a)
def sapu(a,b,k): x=lerp(-20,W+20,ease(k)); o=np.where((XX<x)[...,None],b,a); m=np.abs(XX-x)<3; o[m]=(210,250,255); tint(o,(XX<=x)&(XX>x-46)&(bayer(XX,YY)<(XX-x+46)/60.),(120,220,240),.5); return gelap(o)
def mosaik(a,b,k):
    n=(1,4,8,16,30,40,30,16,8,4,1)[int(min(k,.999)*11)]; o=(a if k<.5 else b)
    if n==1: return o.copy()
    iy=np.minimum(np.arange(H)//n*n+n//2,H-1); ix=np.minimum(np.arange(W)//n*n+n//2,W-1); q=o[iy][:,ix].copy(); q[472:]=o[472:]; return gelap(q)
def padam(a,b,k): o=(a if k<.55 else b).copy(); al=min(1,k*2.6) if k<.55 else 1-prog(k,.7,.8); o=(o*(1-al*.94)).astype(np.uint8); return o
@lru_cache(None)
def urut_jejak(): r=np.random.RandomState(3); P=[(x+(28 if j%2 else 0),y) for j,y in enumerate(range(20,660,54)) for x in range(-6,390,58)]; return [P[i] for i in r.permutation(len(P))]
def tapak(o,x,y,s,c): 
    for u,v,rx,ry in ((0,8,19,15),(-20,-8,8,10),(-7,-19,8,11),(8,-19,8,11),(21,-8,8,10)): o[ell(x+u*s,y+v*s,rx*s,ry*s)]=c
def jejak(a,b,k):
    P=urut_jejak(); n=len(P); u=k*2 if k<.5 else 2-k*2; o=(a if k<.5 else b).copy(); m=int(n*min(1,u*1.25)); 
    for i in range(m): tapak(o,*P[i],1.55,P2(OR[3 if i%2 else 2]))
    if u>.86: o[:]=P2(OR[3]); [tapak(o,*P[i],1.,P2(OR[2])) for i in range(0,n,2)]
    return gelap(o)
def cakar(a,b,k):
    o=a.copy(); q=ease(min(1,k*1.25)); w=54*ease(prog(k,.25,1.)); m=np.zeros((H,W),bool); e=np.zeros((H,W),bool)
    for i in range(4): L=XX-(70+i*92)+(YY-320)*.32+7*np.sin(YY/60.+i); rch=YY<(q*1.4-i*.1)*H; ww=2+w*np.clip(np.sin(np.clip(YY/H,0,1)*math.pi*.94+.1),.2,1); m|=(np.abs(L)<ww)&rch; e|=(np.abs(L)<ww+3)&rch
    if k>.9: m[:]=True
    o[e]=(255,248,232); o[m]=b[m]; return gelap(o)
def native(t):
    if t<MASUK[0]: return hook(t)
    if t<MASUK[1]: return masuk(t,prog(t,*MASUK))
    if t<SAPU[0]: return saraf_(t)
    if t<SAPU[1]: return sapu(saraf_(t),usg_(t),prog(t,*SAPU))
    if t<MOSAIK[0]: return usg_(t)
    if t<MOSAIK[1]: return mosaik(usg_(t),ganti(t),prog(t,*MOSAIK))
    if t<PADAM[0]: return ganti(t)
    if t<PADAM[1]: return padam(ganti(t),baris(t),prog(t,*PADAM))
    if t<JEJAK[0]: return baris(t)
    if t<JEJAK[1]: return jejak(baris(t),klinik(t),prog(t,*JEJAK))
    if t<CAKAR[0]: return klinik(t)
    if t<CAKAR[1]: return cakar(klinik(t),akhir(t),prog(t,*CAKAR))
    return akhir(t)
YEL,COL,HOT,GRN=(255,214,96),(170,222,252),(255,160,130),(160,240,180)
HOOK=['BETIS KEDUTAN SENDIRI','HABIS OLAHRAGA?!']
def overlay(t,ov,d):
    L=lambda t0,t1,lines,x=180,y=99,**k: label(d,t,t0,t1,lines,x,y,None,**{**dict(size=32,plate=True),**k}); K=lambda s,x,y,c=CREAM,z=24,p=True: label(d,9,0,99,[s],x,y,None,size=z,plate=p,col=c)
    if t<MASUK[0]+.2: label(d,9,0,99 if t<MASUK[0] else 9.2-(t-MASUK[0]),HOOK,180,94,None,size=40,plate=True)
    if t>=BANGUN+.12: label(d,t,BANGUN+.12,99,HOOK,180,94,None,size=40,plate=True)
    if t<MASUK[0] and any(0<=t-z<.24 for z in BETIS): K('KEDUT!',268,344,YEL)
    L(MASUK[1],7.3,['BIASANYA OTAK YANG NYURUH,','SARAF NGANTER, OTOT GERAK'])
    L(7.4,10.1,['HABIS LATIHAN BERAT, SARAFNYA','SUKA NYALA SENDIRI'],col=YEL)
    L(10.2,SAPU[0]+.1,['SEKUMPULAN SERAT KETARIK,','ITU YANG NAMANYA KEDUTAN'])
    if MASUK[1]+.2<=t<SAPU[0]: K('OTAK',256,190); K('SARAF',244,250); K('SERAT OTOT',58,300)
    L(SAPU[1],16.5,['57 ATLET DICEK PAKAI USG,','45 MENIT HABIS LATIHAN'])
    L(16.6,MOSAIK[0]+.1,['ADA YANG KEDUTAN 17 KALI','DALAM 2 MENIT, PADAHAL SEHAT'],col=YEL)
    if SAPU[1]<=t<MOSAIK[0]: s=int(round(120*prog(t,*JAM))); K('%d:%02d'%(s//60,s%60),80,169,COL); K('KEDUTAN %d'%sum(t>=z for z in HITUNG),262,169,YEL)
    L(MOSAIK[1],24.7,['YANG PALING SERING KEDUTAN:','OTOT YANG BARU DIPAKE'])
    L(24.8,PADAM[0]+.1,['PAHA PELARI 4 KALI LEBIH','SERING DARI PEMAIN BOLA TANGAN'],col=YEL)
    if MOSAIK[1]<=t<PADAM[0]: K('PELARI',84,196); K('BOLA TANGAN',240,196)
    L(PADAM[1]+.1,30.8,['TERSANGKA PALING COCOK:','LATIHAN BERAT'],col=GRN)
    L(30.9,33.8,['KURANG ELEKTROLIT SERING','DITUDUH, BUKTINYA BELUM KUAT'],col=HOT)
    L(33.9,JEJAK[0]+.1,['KOPI? HASIL RISETNYA','BEDA-BEDA'],col=HOT)
    if PADAM[1]+.1<=t<JEJAK[0]:
        x=keys(t,SOROT); al=t>CAP[2]+.6
        for s,u in (('LATIHAN BERAT',64),('KURANG GARAM',180),('KOPI',296)): (al or abs(x-u)<30) and K(s,u,(286 if u==64 else 300),CREAM)
    L(JEJAK[1],CAKAR[0]+.1,['SERING KEDUTAN PLUS INI?','CEK KE DOKTER'],col=HOT)
    if JEJAK[1]<=t<CAKAR[0]:
        for j,(z,s) in enumerate(zip(BARIS,('MAKIN LEMAH','OTOT MENGECIL','GAK ILANG-ILANG'))): t>=z+.1 and d.text((186*S,(200,280,356)[j]*S),s,font=font(24),fill=(50,44,70),anchor='lm')
    L(CAKAR[1],BANGUN-.05,['BIASANYA ILANG SENDIRI,','ISTIRAHATIN AJA DULU'],col=GRN)
    L(CAKAR[1]+1.,BANGUN-.05,['SUMBER: FERMONT 2010, CZELL 2016,','LEITE 2014, MILLER 2022, CLEVELAND CLINIC'],y=143,size=16)
def frame(t):
    big=Image.fromarray(native(t)).resize((W3,H3),Image.NEAREST).convert('RGBA'); ov=Image.new('RGBA',(W3,H3),(0,0,0,0)); d=ImageDraw.Draw(ov)
    overlay(t,ov,d); merek.mark(ov); return Image.alpha_composite(big,ov).convert('RGB')
