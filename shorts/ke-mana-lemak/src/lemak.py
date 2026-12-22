"""Episode 4: ke mana lemak pergi?
Hook di mulut -> mundur ke kos sel lemak -> salah pintu tiga kali -> dapur sel -> hitungan 10 kg -> paru -> dua jebakan -> hook lagi (berulang)."""
from tokoh import *
import kram as KR
from kram import label, keys, mixim, zoomed, back, merek
from merek import CREAM, DARK, font, shadowed
NW,NH,S=360,640,3; W3,H3=NW*S,NH*S
TOTAL=48.0; CAD=1.45
# ---------------------------------------------------------------- jadwal (detik)
POP,JADI=.95,1.45; REW=(3.0,3.6)
ALARM,KEMAS=6.1,7.3; LOR=(8.5,9.2); TIBA=(10.0,12.4,14.8); CAP=tuple(x+1.05 for x in TIBA)
DAP=(16.7,17.4); CEBUR=18.7; O2=(19.4,19.75,20.1,20.45); BOOM=21.9; HIT=(24.4,25.1); UBAH0,UBAHD=26.2,.2; PAR=(30.9,31.6); NAP=(35.6,36.3); LARI=(39.9,40.6); MUF=43.1; AKHIR=(46.9,47.4)
SCENE=(LOR,DAP,HIT,PAR,NAP,LARI,AKHIR)
UBAH=tuple(UBAH0+i*UBAHD for i in range(10))
def napas_paru(t): return .5-.5*math.cos(2*math.pi*(t-PAR[1])/1.5)         # 0 kosong, 1 penuh
HEMB=tuple(PAR[1]+.75+1.5*i for i in range(3))
CEPAT=tuple(NAP[1]+.1+i*.24 for i in range(8))
def fase(t): return CAD*(t-LARI[0])
def langkah(a,b): return [LARI[0]+k/(2*CAD) for k in range(40) if a<=LARI[0]+k/(2*CAD)<b]
HEL=tuple(LARI[1]+.1+i*(2/CAD) for i in range(5))
# ---------------------------------------------------------------- 1. hook
def hook(t):
    a=P.latar(70*t); by=5*math.sin(2*math.pi*CAD*t*1.0); c=(118,300+by)
    if t<POP:                                                             # t negatif = ujung video
        k=ease(prog(t,-.55,-.1)); j=math.sin(t*2*math.pi*3.2)*(1-prog(t,.7,POP)); st=ease(prog(t,.55,POP-.05))
        m=wajah(a,c,1.9,'tutup',.5+.5*k+.12*j,'melotot',sw=t*CAD,tilt=-.03*k+.02*j)
        r=lerp(5,42,k); x=lerp(m[0]+4,m[0]+50+5*j+20*st,k); y=m[1]-4*st+2*j; keluar(a,m,x,y,r,'kaget' if t<.6 else 'kejepit',t)
        if k>.9:
            for i in range(5): u=(t*1.5+i*.37)%1; disk(a,c[0]-20+i*19,c[1]-128-u*22,2.4,3.4,(196,236,250),ol=(44,104,140)) if u<.8 else None
        return a
    q=prog(t,POP,POP+.3); m=wajah(a,c,1.9,'tiup',1-q,'melotot' if t<2. else 'biasa',buka=1.5-.5*q,sw=t*CAD,tilt=-.03+.05*math.sin(q*math.pi))
    u=prog(t,POP,JADI); x=lerp(m[0]+70,262,ease(u)); y=m[1]-lerp(0,72,ease(u))-20*math.sin(u*math.pi)
    if t<JADI: w=.28*math.sin(u*14)*(1-u); lemak(a,x,y,42,'kaget',1+w,1-w,L=(x-50,y-34),Rr=(x+50,y-34))
    else:
        v=t-JADI; r=44*back(prog(t,JADI,JADI+.3)) if v<.3 else 44; yy=y-7*v+4*math.sin(v*3.4); awan(a,x+3*math.sin(v*2.2),yy,r,'kaget' if v<.45 else 'senang')
        if v<.4:
            for i in range(10): an=i*math.pi/5; rr=40+110*v; disk(a,x+math.cos(an)*rr,y+math.sin(an)*rr*.9,8*(1-v/.4)+1,7*(1-v/.4)+1,rgb(FAT[3]) if i%2 else (248,252,253),ol=OL)
    return a
# ---------------------------------------------------------------- 2. kos
def kosan(t):
    al=prog(t,ALARM,ALARM+.1)*(1-prog(t,KEMAS+.7,KEMAS+.9)); a=kos(t,al); x,y=180,408
    if t<ALARM+.15:
        sofa(a,x,y); b=.03*math.sin(t*2.6); lemak(a,x,y-52,44,'ngantuk' if t<5.2 else 'biasa',1+b,1-b,L=(x-52,y-40),Rr=(x+50,y-46)); sandaran(a,x,y)
        if t<5.4:
            for i in range(3): u=(t*.6+i/3)%1; zx,zy,z=x+44+u*26,y-104-u*40,3+4*u; line(a,[(zx-z,zy-z),(zx+z,zy-z)],1,(120,72,52)); line(a,[(zx+z,zy-z),(zx-z,zy+z)],1,(120,72,52)); line(a,[(zx-z,zy+z),(zx+z,zy+z)],1,(120,72,52))
        return a
    sofa(a,x,y); sandaran(a,x,y); u=prog(t,ALARM+.15,ALARM+.6)
    if t<KEMAS: hp=46*math.sin(u*math.pi); lemak(a,x,y-52-hp,44,'kaget',1-.10*math.sin(u*math.pi),1+.14*math.sin(u*math.pi),L=(x-44,y-104-hp),Rr=(x+44,y-104-hp))
    else:
        k=ease(prog(t,KEMAS,LOR[0]+.4)); xx=lerp(180,246,k); lemak(a,xx,y-30-abs(math.sin(t*9))*3,40,'biasa',walk=t*2.1,look=(.8,0),bag=True,L=(xx-50,y-22))
    return a
# ---------------------------------------------------------------- 3. lorong
_X=[(LOR[0],-70)]
for i,x in enumerate(TIBA): _X+=[(x-.05,i*JARAK+118),(x+1.55,i*JARAK+118)]
_X+=[(DAP[1]+.4,2*JARAK+118+230)]
def lor_x(t):
    x=keys(t,_X)
    for i,h in enumerate(TIBA): x-=26*math.sin(math.pi*prog(t,h+.62,h+1.4)) if h+.62<t<h+1.4 else 0
    return x
def lorong(t):
    x=lor_x(t); cam=max(-60,keys(t,_X)-118); 
    if t>TIBA[2]: cam=min(cam,2*JARAK+120)
    a=tembok(cam+JARAK); n=0
    for i,j in enumerate(('air','wc','otot')):
        o=back(prog(t,TIBA[i]+.25,TIBA[i]+.6)) if t>TIBA[i]+.25 else 0.; o*=1-ease(prog(t,CAP[i]+.45,CAP[i]+.6)); pintu(a,i*JARAK+252-cam,j,clamp(o),t)
    i=max([k for k in range(3) if t>=TIBA[k]-.05]+[0]); near=TIBA[i]-.05<=t<TIBA[i]+1.55; sx=x-cam; v=abs(lor_x(t+.02)-lor_x(t-.02))/.04
    hop=0; kind='biasa'; L=None; Rr=None
    if near:
        s=t-TIBA[i]; kind='senang' if s<.55 else 'kaget' if s<1.1 else 'sebal'; hop=16*math.sin(math.pi*prog(s,.62,1.0))
        if s<.4: Rr=(sx+54,LT-78)
    if t>CAP[2]+.5: kind='sebal'
    disk(a,sx,LT+9,40,5,(56,22,34),al=.5); lemak(a,sx,LT-46-hop-abs(math.sin(x*.07))*3*(v>20),42,kind,walk=x/70. if v>20 else 0.,look=(.8,0) if kind!='sebal' else (0,.4),bag=True,L=(sx-52,LT-38-hop) if L is None else L,Rr=Rr)
    if near:
        s=t-TIBA[i]; dx=i*JARAK+252-cam
        e=1.05 if i==2 else 1.3
        if .55<s<e:
            u=prog(s,.55,e)
            if i==0:
                for k in range(12): w=(u*1.5+k*.083)%1; tetes(a,dx-40-w*(70+k%4*24),LT-120+k%5*16+w*w*90-30*w,3+k%3*1.5)
            elif i==1:
                for k in range(4): line(a,[(dx-46-u*20,LT-120+k*18),(dx-66-u*30,LT-120+k*18+3)],1,(236,250,252),OL)
            else: g=math.sin(math.pi*u); blob(a,ell(dx-30-46*g,LT-70,17,16),D.MUS,14); line(a,[(dx-14,LT-68),(dx-34-46*g+14,LT-69)],8,rgb(D.MUS[3]),OL); [line(a,[(dx-44-46*g+q*6,LT-80),(dx-46-46*g+q*6,LT-68)],0,rgb(D.MUS[1])) for q in range(3)]
        if t>=CAP[i]: silang(a,dx,LT-92,prog(t,CAP[i]-.001,CAP[i]+.10))
    return a
# ---------------------------------------------------------------- 4. dapur
def masak(t):
    pan=prog(t,CEBUR+.3,CEBUR+.6); boil=prog(t,O2[0],BOOM); a=dapur(t,.55+.8*boil if t<BOOM else .35); sh=1.6*boil*(t<BOOM)*math.sin(t*50); X=180+sh; Y=356
    kuali_belakang(a,X,Y,t<BOOM); u=prog(t,CEBUR-.75,CEBUR)
    if t<CEBUR-.75: xx=lerp(-60,44,ease(prog(t,DAP[0]+.1,CEBUR-.8))); 
    if t<BOOM:
        if t<CEBUR: x,y=(xx,LT-44) if u<=0 else (lerp(44,180,u),lerp(LT-44,Y-18,u)-150*math.sin(u*math.pi)); lemak(a,x,y,40,'biasa' if u<=0 else 'kaget',walk=t*2. if u<=0 else .1,look=(.8,-.2),L=None if u<=0 else (x-46,y-34),Rr=None if u<=0 else (x+46,y-34))
        else: b=5*math.sin((t-CEBUR)*6); s_=boil*.12*math.sin(t*22); lemak(a,X,Y-22+b,42,'lega' if boil<.55 else 'kaget',1+s_,1-s_,L=(X-58,Y-6),Rr=(X+58,Y-6))
        for i,o in enumerate(O2):
            v=(t-o+.55)/.55; sx=(-30,390,60,310)[i]; tx=(110,250,140,222)[i]
            if 0<=v<1: oksigen(a,lerp(sx,tx,v),lerp(190,Y,v*v)-60*math.sin(v*math.pi),13,t*5+i)
            elif v>=1 and boil<1: bx=tx+sh; oksigen(a,bx,Y+4+3*math.sin(t*7+i),11,t*2+i,None)
        if boil>0:
            for i in range(10): w=(t*1.8+i*.137)%1; disk(a,X-70+i*15.5,Y+6-w*34*boil,(3.5+i%3)*(1-w*.5),(3.5+i%3)*(1-w*.5),rgb(FAT[4]),ol=rgb(FAT[1]))
    kuali_depan(a,X,Y)
    if CEBUR<=t<CEBUR+.45: w=(t-CEBUR)/.45; [disk(a,180+(i-4.5)*13*(1+w),Y-60*math.sin(w*math.pi)*(1-abs(i-4.5)/8),4,5,rgb(FAT[3]),ol=OL) for i in range(10)]
    for i in range(5):                                                    # energi memancar
        w=(t-O2[1]-i*.36)/.7
        if 0<w<1: an=-2.7+i*.56; petir(a,180+math.cos(an)*(96+60*w),Y-40+math.sin(an)*(70+90*w),11)
    if t>=BOOM:
        v=t-BOOM; e=1-(1-prog(v,0,.55))**3
        for i in range(6): an=-2.75+i*.47; x=180+math.cos(an)*lerp(10,(150,128,94,94,122,146)[i],e); y=Y-20+math.sin(an)*lerp(10,(120,200,146,216,170,96)[i],e)-6*v+4*math.sin(t*3+i); awan(a,x,y,(24,28,24,30,26,22)[i]*min(1,e*1.3),'senang' if i%2 else 'lega')
        for i in range(2): x=180+(-1)**i*lerp(8,64,e); w=min(v/.6,1); tetes(a,x,Y-10-46*math.sin(w*math.pi/2)+3*math.sin(t*4+i),13,'senang')
        if v<.25: r=60+500*v; m=ell(180,Y-20,r,r)&~ell(180,Y-20,r*.8,r*.8); a[m]=(255,246,206)
    return a
# ---------------------------------------------------------------- 5. 10 toples
def hitung(t):
    a=rak().copy()
    for i in range(10):
        x,y=52+(i%5)*64,(296,392)[i//5]; k=t-UBAH[i]
        if k<0: q=min(.25,max(0,k+.12))*2; toples(a,x+(2*math.sin(t*60) if k>-.12 else 0),y); continue
        g=back(prog(k,0,.22)) if k<.22 else 1; bob=3*math.sin(t*2.6+i)
        if i<8: awan(a,x,y-30+bob,25*g,'lega')
        elif i==8: awan(a,x-11,y-44+bob,15*g,None); tetes(a,x+11,y-15,10*g)               # 0,4 kg jadi gas, 0,6 kg jadi air
        else: tetes(a,x,y-20,17*g,'senang')
        if k<.3: [disk(a,x+math.cos(q*1.05)*(20+60*k),y-26+math.sin(q*1.05)*(20+60*k),4*(1-k/.3)+.6,4*(1-k/.3)+.6,(255,246,206)) for q in range(6)]
    return a
def kilo(t):
    n=sum(1 for u in UBAH if t>=u); return (min(n,8)+(.4 if n>=9 else 0)),(0 if n<9 else .6 if n<10 else 1.6)
# ---------------------------------------------------------------- 6. paru
JALUR=[spline(q) for q in ([(206,500),(204,400),(196,300),(168,250),(112,214),(92,250)],[(206,500),(204,400),(214,300),(226,240),(258,212),(272,250)])]
KEL=[spline(q) for q in ([(92,250),(112,214),(150,152),(180,122),(180,50),(180,-34)],[(272,250),(250,212),(212,152),(180,122),(180,50),(180,-34)])]
def paru(t):
    b=napas_paru(t); a=D.panel(b,0,.0,0.,t); a[YY>560]=(a[YY>560]*.9).astype(np.uint8)
    for i in range(12):
        s=PAR[0]+i*.36
        for tab,t0,d in ((JALUR,s,1.3),):
            u=(t-t0)/d
            if 0<=u<1: q=tab[i%2]; x,y=q[int(ease(u)*(len(q)-1))]; awan(a,x,y,11 if y>330 else 12,'lega')
    for h in HEMB:
        for i in range(6):
            u=(t-h-(i//2)*.13)/.85
            if 0<=u<1: q=KEL[i%2]; x,y=q[int((u**1.3)*(len(q)-1))]; awan(a,x+(-1)**i*3,y,13,'senang')
    return a
# ---------------------------------------------------------------- 7. napas dicepetin
def ngos(t):
    a=P.latar(30); tired=prog(t,38.0,38.3); q=[(t-c)/.24 for c in CEPAT if 0<=t-c<.24]; k=math.sin(q[0]*math.pi) if q else 0; tl=.07*math.sin(t*5)*tired
    c=(118+8*math.sin(t*5)*tired,300-4*k); m=wajah(a,c,1.9,'tiup',.55*(1-k) if tired<1 else 0.,'pusing' if tired>.5 else 'biasa',buka=.7+.6*k,sw=.2,tilt=tl,t=t)
    for i,h in enumerate(CEPAT):
        u=(t-h)/.8
        if 0<u<1: disk(a,m[0]+14+u*112,m[1]-u*(10+i%3*16),4+9*u,(4+9*u)*.75,(246,252,252),al=.8*(1-u))
    if tired>0:
        for i in range(5):
            an=t*4+i*2*math.pi/5; x,y=c[0]-6+82*math.cos(an),c[1]-122+17*math.sin(an); r=8*tired; pts=[(x+math.cos(n*math.pi/5-math.pi/2)*(r if n%2==0 else r*.45),y+math.sin(n*math.pi/5-math.pi/2)*(r if n%2==0 else r*.45)) for n in range(10)]; shape(a,pts,(255,222,90),OL)
    return a
# ---------------------------------------------------------------- 8. lari, lalu muffin
def jogging(t):
    f=fase(t); off=P.JOG_V*f; a,J=P.scene(off,P.jog(f),'lari'); mx,my=J['mouth']
    for i,h in enumerate(HEL):
        u=(t-h)/1.5
        if 0<u<1: awan(a,mx+16+u*96,my-4-u*46+4*math.sin(u*7),7+13*u,'lega' if u>.3 else None,al=1 if u<.8 else (1-u)/.2)
    if t>MUF-.1:
        k=back(prog(t,MUF-.1,MUF+.6)); x=lerp(-60,64,k); muffin(a,x,392-abs(math.sin(2*math.pi*f))*7,1.0,f*1.5,'senang')
    return a
# ================================================================ gabungan
def dive(a,b,ca,cb,k,za=6,zb=2.):
    e=ease(k); A=zoomed(a,math.exp(math.log(za)*e),(lerp(180,ca[0],min(1,e*1.6)),lerp(320,ca[1],min(1,e*1.6)))); B=zoomed(b,math.exp(math.log(zb)*(1-e)),cb); return mixim(A,B,prog(e,.35,.85))
def native(t):
    if t<REW[0]: return hook(t)
    if t<REW[1]:                                                          # kaset diputar mundur ke dalam perut
        k=prog(t,*REW); a=hook(lerp(REW[0],0.,ease(prog(k,0,.7)))) if k<.6 else kosan(REW[1]); rng=np.random.RandomState(int(t*30))
        for _ in range(9): y=rng.randint(0,NH-12); h=rng.randint(1,8); a[y:y+h]=np.roll(a[y:y+h],rng.randint(-14,15),axis=1)
        return a
    for (k0,k1),A,B,ca,cb,za,zb in ((LOR,kosan,lorong,(300,320),(120,400),6,2.),(DAP,lorong,masak,(300,360),(120,380),6,2.),(HIT,masak,hitung,(180,200),(180,330),6,2.),(PAR,hitung,paru,(120,270),(180,300),6,2.),(NAP,paru,ngos,(180,60),(200,350),6,2.),(LARI,ngos,jogging,(210,350),(200,250),4,2.),(AKHIR,jogging,lambda t:hook(t-TOTAL),(224,150),(200,350),5,1.6)):
        if t<k0: return A(t)
        if t<k1: return dive(A(t),B(t),ca,cb,prog(t,k0,k1),za,zb)
    return hook(t-TOTAL)
YEL,GRN,BLU=(255,214,96),(150,236,190),(160,220,250)
def angka(d,s,x,y,size,col): shadowed(d,(x*S,y*S),s,font(size),1.,anchor='mm',col=col)
def overlay(t,ov,d):
    def mk(a,b,k,s):
        if a<=t<b: merek.time_marker(ov,k,s)
    L=lambda t0,t1,lines,x,y,target=None,**k: label(d,t,t0,t1,lines,x,y,target,**k)
    tt=t-TOTAL if t>=AKHIR[1] else t
    L2=lambda *q,**k: label(d,tt,*q,**k)
    L2(-9,1.5,['LEMAKMU KELUAR','LEWAT MULUT?!'],180,92,None,size=48,plate=True,col=YEL)      # tampil penuh sejak frame pertama
    L(1.5,3.0,['IYA. BENTUKNYA','SUDAH JADI GAS.'],180,96,None,size=32,plate=True)
    mk(*REW,'<<','MUNDUR')
    L(3.75,6.0,['SI LEMAK, NGEKOS','DI SEL LEMAK'],180,66,None,size=32,plate=True)
    L(6.3,8.5,['TUBUH BUTUH ENERGI:','WAKTUNYA PINDAHAN'],180,66,None,size=32,plate=True)
    for i,(q,s) in enumerate((('LEWAT KERINGAT?','CUMA SEDIKIT'),('LEWAT WC?','SEDIKIT JUGA'),('JADI OTOT?','NGGAK BISA'))):
        L(TIBA[i]-.15,TIBA[i]+1.9,[q],180,104,None,size=32,plate=True)
        L(CAP[i],TIBA[i]+1.9,[s],180,134,None,size=32,plate=True,col=(255,150,124))
    L(17.5,19.1,['DAPUR SEL','(MITOKONDRIA)'],180,92,None,size=32,plate=True)
    L(19.3,21.8,['LEMAK + OKSIGEN:','ENERGINYA LEPAS'],180,92,None,size=32,plate=True)
    L(22.3,24.6,['LEMAKNYA JADI','GAS CO2 DAN AIR'],180,78,None,size=32,plate=True)
    if HIT[0]+.35<=t<PAR[0]:
        g,w=kilo(t)
        if t<UBAH[0]: L(HIT[0]+.35,99,['KALAU LEMAK','TURUN 10 KG'],180,120,None,size=48,plate=False)
        else:
            f=lambda v:('%.1f'%v).replace('.',','); 
            if t<UBAH[9]+.5: angka(d,f(g)+' KG',180,118,72,CREAM); L(UBAH[0],99,['JADI GAS CO2'],180,154,None,size=32)
            else: angka(d,'84%',180,112,120,YEL); L(UBAH[9]+.5,99,['KELUAR LEWAT NAPAS'],180,154,None,size=32); L(UBAH[9]+.95,99,['16% JADI AIR:','PIPIS, KERINGAT, DLL.'],180,196,None,size=24,col=BLU)
    L(31.8,35.5,['PARU = PINTU','KELUAR UTAMA'],180,440,None,size=32,plate=True)
    L(36.4,38.0,['NAPAS DICEPETIN,','CEPAT KURUS?'],180,84,None,size=32,plate=True)
    L(38.1,39.95,['NGGAK. CUMA PUSING.'],180,96,None,size=32,plate=True,col=YEL)
    L(40.7,43.0,['JOGGING 1 JAM:','KARBON KELUAR +20%'],180,62,None,size=32,plate=True)
    L(43.3,45.4,['1 MUFFIN 100 G =','20% ENERGI SEHARI'],180,62,None,size=32,plate=True,col=YEL)
    L(45.5,46.95,['JADI: GERAK, MAKAN','SECUKUPNYA'],180,62,None,size=32,plate=True)
    L(43.6,46.9,['SUMBER: MEERMAN & BROWN, BMJ 2014'],180,99,None,size=16,plate=True)
def frame(t):
    big=Image.fromarray(native(t)).resize((W3,H3),Image.NEAREST).convert('RGBA'); ov=Image.new('RGBA',(W3,H3),(0,0,0,0)); d=ImageDraw.Draw(ov)
    overlay(t,ov,d); merek.mark(ov); return Image.alpha_composite(big,ov).convert('RGB')
