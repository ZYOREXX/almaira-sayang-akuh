"""Episode 10: isotonik tiap habis olahraga?
Gula dituang dari botol -> toples jatah sehari -> balapan di atas jam -> mesin minuman -> balon air -> dapur lagi (berulang)."""
from botol import *
from kram import label, keys, back
from merek import CREAM, DARK, font, shadowed
NW,NH,S=360,640,3; W3,H3=NW*S,NH*S
TOTAL=45.4
# ---------------------------------------------------------------- jadwal (detik), dipakai juga oleh audio
PINDAH=(1.15,1.5); PENUH=2.75; GESER=(3.6,4.1); TUANG=(4.75,5.55); ANTRE=(7.0,7.45,7.9); TUTUP=(9.8,10.6)
MENIT=[(10.9,0),(13.3,30),(14.3,30),(16.6,60),(17.5,60),(22.9,125)]; SEJAM=16.6; GULUNG=(23.4,24.1)
TEKAN=(26.4,28.95,31.35); OMBAK=(33.4,34.0); ISI=(34.1,36.7); KEMPES=(37.1,38.1); TURUN=(38.8,39.3); TOS=(40.0,41.6); AMBIL=(43.0,44.3); BUTIR=44.35
AG=-1.95
# ---------------------------------------------------------------- 1. gula dari botol
def hook(t,ambil=1.):
    """t bisa sedikit negatif: keadaan tepat sebelum hook, buat sambungan"""
    a=meja().copy(); cx=lerp(166,278,ease(prog(t,*PINDAH))); cy=262+3*math.sin(t*5); g1=clamp(.35+.65*(t/1.15)); g2=clamp((t-1.5)/1.25)
    sendok(a,84,410,g1 if t>=0 else max(0.,.35+t*.55)); sendok(a,196,410,g2); an=AG+.04*math.sin(t*9); mx,my=mulut_botol(cx,cy,1.25,an); my+=4
    if t<PENUH and not PINDAH[0]<t<PINDAH[1]:
        x0=84 if t<PINDAH[0] else 196; top=408-22*(g1 if t<PINDAH[0] else g2); r=np.random.RandomState(int((t+10)*30)); n=130; q=r.rand(n); sp=1.5+4.5*q
        ys=my+(top-my)*q; xs=mx+(x0-mx)*np.sqrt(q)*1.0+r.randn(n)*sp*.5; m=(np.abs(XX-(mx+(x0-mx)*np.sqrt(np.clip((YY-my)/(top-my),0,1))))<2.6)&(YY>=my)&(YY<top); a[m]=(250,252,255); a[m&(XX%2==0)&(YY%3==0)]=(206,214,232); butir(a,list(zip(xs,ys))); butir(a,[(x0+r.uniform(-20,20),top-abs(r.uniform(0,9))) for _ in range(14)])
    botol(a,cx,cy,1.25,an,10,'',False); tangan_pegang(a,cx+10,cy+4,an); return a
# ---------------------------------------------------------------- 2. toples jatah gula
def loncat(t,z): u=t-z; return None if u<0 else (0 if u>.55 else -58*math.sin(math.pi*u/.55)*(1-u*.4)),(1-ease(prog(t,z,z+.5)))*120
def dapur_toples(t):
    a=meja().copy(); isi=sum(ease(prog(t,z+.15,z+.6)) for z in TUANG); toples(a,96,428,isi,t,1.6*math.sin(t*40)*max([0]+[1-prog(t,z+.2,z+.6) for z in TUANG if t>=z+.2]))
    for z in TUANG:
        u=t-z
        if -.6<u<.9:
            k=ease(prog(u,-.6,-.1)); o=ease(prog(u,.55,.9)); an=ease(prog(u,-.05,.2)); x=lerp(-60,92,k)-0*o; y=lerp(232,246,k)-190*o; tub(a,[(x+20,y+1),(x+48,y-8+an*10),(x+74,y-12+an*18)],4,LG); blob(a,ell(x,y+an*3,30,11),LG,9,ol=OL2); u<.12 and sendok(a,x,y,1.-.0,1.)
            if .02<u<.55: r=np.random.RandomState(int(t*30)); top=428-8-isi*32; [disk(a,x+r.uniform(-13,13),lerp(y+8,top,r.rand()),1.3,1.6,(250,252,255)) for _ in range(60)]
    for z,f,x in zip(ANTRE,(esteh,donat,permen),(190,246,319)):
        q=loncat(t,z)
        if q[0] is not None: f(a,x+q[1],428+q[0]-1.5*abs(math.sin(t*4+x)),t,'kaget' if t<z+.7 else 'nangis')
    if 8.5<t<TUTUP[0]: k=back(prog(t,8.5,8.75)); w,h=66*k,17*k; blob(a,pmask(a,rr(250-w,322-h,250+w,322+h,8)),R('e8e0ec','fffaf4','ffffff'),6,ol=OL2); k>.9 and (shape(a,[(236,338),(250,338),(238,350)],(255,250,244),OL2),line(a,[(238,337),(248,337)],1,(255,252,248)))
    return a
# ---------------------------------------------------------------- 3. balapan di atas jam
def jam(t):
    m=keys(t,MENIT); mal=int(round(8*ease(prog(t,SEJAM+.3,SEJAM+2.4)))); a=muka_jam(mal).copy(); sapuan(a,0,min(m,60),(110,190,236)); m>60 and sapuan(a,0,m-60,(255,140,60)); jarum(a,m); lap2=m>60 or t>MENIT[4][0]
    ma=m if not lap2 else 60+(m-60)*.56; jln=any(p[0]<t<q[0] for p,q in zip(MENIT,MENIT[1:]) if q[1]>p[1]); L=[]
    for nm,mn,r in (('g',ma,124),('b',m,117)):
        x,y,ar=di_jam(mn+(2 if nm=='g' else -2)*(1 if not lap2 or nm=='g' else 1-prog(m,60,75)),r); lj=5 if nm=='b' and lap2 else 3.4 if nm=='b' or not lap2 else 2; b=abs(math.sin(t*lj*math.pi))*3 if jln else 0; L.append((y,nm,x,y-b,ar,lj))
    for _,nm,x,y,ar,lj in sorted(L):
        ph=t*lj*2*math.pi if jln else 0; kaki(a,x,y,ph,ar,P2(AIRR[1] if nm=='g' else BR[2]),1.15)
        if nm=='g': gelas(a,x,y-17,.5,'capek' if lap2 and m>66 else 'senang',.1*ar if jln else 0.,8 if not lap2 else 6)
        else:
            if lap2 and jln: [line(a,[(x-ar*(16+i*7),y-30+i*11),(x-ar*(28+i*7),y-30+i*11)],0,(255,220,150)) for i in range(3)]
            botol(a,x,y-24,.4,.12*ar if jln else 0.,10,'galak' if lap2 else 'senang')
    if lap2 and m>66: x,y,ar=di_jam(ma+2,124); [tetes_(a,x+u,y-40-6*((t*2+i*.4)%1)) for i,u in enumerate((-14,14))]
    if 0<t-SEJAM<.5: k=(t-SEJAM)/.5; d=np.hypot(XX-JX,YY-JY); tint(a,np.abs(d-(JD+70*k))<4*(1-k)+1,(255,236,150),.8)
    return a
def tetes_(a,x,y): shape(a,closed([(x,y-4),(x+2.4,y),(x,y+2.4),(x-2.4,y)]),(150,214,244),(52,104,150))
# ---------------------------------------------------------------- 4. mesin minuman
def mesin_(t):
    n=sum(t>=z for z in TEKAN)-1; tk=n if n>=0 and t-TEKAN[n]<.18 else -1; J=[(j,(t-z-.25)/.42) for j,z in zip(('air','iso','iso2'),TEKAN) if t>z+.25]; a=mesin(t,tk,J,n)
    for i,(yy,s) in enumerate(((216,'30 MENIT'),(280,'2 JAM'),(344,'PANAS TERIK'))): huruf(a,245,yy+(2 if tk==i else 0),s,8,(70,30,20) if n==i else (250,246,240),None)
    Y=(218,282,346); hx=keys(t,[(24.6,400),(25.6,262),(27.2,262),(27.7,300),(28.6,262),(29.7,262),(30.2,300),(31.0,262),(32.2,262),(32.8,410)]); hy=keys(t,[(24.6,330),(25.6,Y[0]+22),(27.2,Y[0]+22),(28.6,Y[1]+22),(29.7,Y[1]+22),(31.0,Y[2]+22),(32.2,Y[2]+22),(32.8,400)]); d=max([0]+[1-abs(t-z-.06)/.14 for z in TEKAN if abs(t-z-.06)<.14]); telunjuk(a,hx,hy-7*d-(-4))
    return gelap(a)
# ---------------------------------------------------------------- 5. balon air
def balon_(t):
    k=lerp(.1,1.,ease(prog(t,*ISI)))-.52*ease(prog(t,*KEMPES)); a=kebun().copy(); balon(a,t,k,'kaget' if .62<k and t<KEMPES[0]+.4 else 'senang')
    if t>KEMPES[0]:
        yb=198+lerp(20,92,k)*2.1
        for i in range(9):
            q=(t*1.8+i/9.)%1
            if t<KEMPES[1]+.1: disk(a,180+(i%3-1)*(4+5*q),lerp(yb,446,q*q),2,3.4,(120,200,244),ol=(30,90,150))
        for i in range(6):
            q=(t*2.2+i/6.)%1; t<KEMPES[1]+.2 and disk(a,180+(-1)**i*(6+26*q),446-22*math.sin(math.pi*q),1.6,1.8,(170,224,250),ol=(30,90,150))
    return a
# ---------------------------------------------------------------- 6. dapur, tos, lalu botolnya diambil lagi
def akhir(t):
    if t>=AMBIL[1]: return hook(t-TOTAL)
    a=meja().copy(); k=ease(prog(t,*AMBIL)); tos=max([0]+[math.sin(math.pi*prog(t,z,z+.4)) for z in TOS]); gx=lerp(112,-90,ease(prog(t,AMBIL[0],AMBIL[0]+.5)))
    sp=ease(prog(t,AMBIL[0]+.35,AMBIL[1])); sp>0 and (sendok(a,lerp(-150,84,sp),410,0.),sendok(a,lerp(-38,196,sp),410,0.))
    gelas(a,gx+tos*13,372-9*tos,1.5,'senang',.12*tos-.25*(gx<100),8); cx=lerp(246,166,k); cy=lerp(338,262,k); an=AG*ease(prog(t,AMBIL[0]+.3,AMBIL[1])); botol(a,cx-tos*13,cy-9*tos,1.25,an-.12*tos,10,'senang' if k<.12 else '',k<.12)
    if k>=.12: u=t-AMBIL[0]-.3; blob(a,pmask(a,[rot((cx-20+90*u,cy-70-190*u+330*u*u),u*9)([p])[0] for p in ((-13,-9),(13,-9),(13,9),(-13,9))]),TT,7,ol=OL2)
    if tos>.8: [line(a,[(180+16*math.cos(q),340+16*math.sin(q)),(180+25*math.cos(q),340+25*math.sin(q))],1,(255,190,70)) for q in np.arange(-2.8,0,.55)]
    if t>AMBIL[0]-.45: h=ease(prog(t,AMBIL[0]-.45,AMBIL[0])); tangan_pegang(a,lerp(420,cx+10,h),cy+4,an)
    return a
# ---------------------------------------------------------------- perpindahan
def gelap(o): tint(o,(YY>=470)&(o.mean(2)>60),(24,16,22),.8); return o
def geser(a,b,k): s=int(round(ease(k)*W)); return np.concatenate([a[:,s:],b[:,:s]],1) if s else a
def tutup(a,b,k):
    """tutup botol membesar, lalu menyusut jadi muka jam"""
    big=k<.5; o=(a if big else b).copy(); r=lerp(6,440,ease(k*2)) if big else lerp(440,0,ease(k*2-1)); cx,cy=(96,270) if big else (JX,JY); d=np.hypot(XX-cx,YY-cy); m=d<r; an=np.arctan2(YY-cy,XX-cx); o[m]=P2(TT[1]); o[m&(d>r-14)&(np.mod(an*24/math.pi,2)<1)]=P2(TT[0]); o[m&(np.abs(d-r*.72)<2)]=P2(TT[2]); tint(o,m&(YY>=466),(40,18,14),.7); return o
def gulung(a,b,k): return gelap(tirai((a if k<.5 else b).copy(),ease(k*2) if k<.5 else 1-ease(k*2-1)))
def ombak(a,b,k):
    x=lerp(W+40,-90,ease(k)); e=x+14*np.sin(YY/26.+k*12)+6*np.sin(YY/11.-k*9); o=np.where((XX>e+70)[...,None],b,a); m=(XX>e)&(XX<=e+70); o[m]=P2(AIRR[2]); o[m&(XX<e+5)]=(240,252,255); o[m&(XX>e+40)]=P2(AIRR[1]); return gelap(o)
def turun(a,b,k): s=int(round(ease(k)*H)); return gelap(np.concatenate([b[H-s:],a[:H-s]])) if s else a
def native(t):
    if t<GESER[0]: return hook(t)
    if t<GESER[1]: return geser(hook(t),dapur_toples(t),prog(t,*GESER))
    if t<TUTUP[0]: return dapur_toples(t)
    if t<TUTUP[1]: return tutup(dapur_toples(t),jam(t),prog(t,*TUTUP))
    if t<GULUNG[0]: return jam(t)
    if t<GULUNG[1]: return gulung(jam(t),mesin_(t),prog(t,*GULUNG))
    if t<OMBAK[0]: return mesin_(t)
    if t<OMBAK[1]: return ombak(mesin_(t),balon_(t),prog(t,*OMBAK))
    if t<TURUN[0]: return balon_(t)
    if t<TURUN[1]: return turun(balon_(t),akhir(t),prog(t,*TURUN))
    return akhir(t)
YEL,COL,HOT,GRN=(255,214,96),(170,222,252),(255,160,130),(160,240,180)
HOOK=['HABIS OLAHRAGA LANGSUNG','MINUM ISOTONIK?!']
def overlay(t,ov,d):
    L=lambda t0,t1,lines,x,y,**k: label(d,t,t0,t1,lines,x,y,None,**k); K=lambda s,x,y,c=CREAM,z=24,p=True: label(d,9,0,99,[s],x,y,None,size=z,plate=p,col=c)
    if t<GESER[0]+.2: label(d,9,0,99 if t<GESER[0] else 9.2-(t-GESER[0]),HOOK,180,94,None,size=40,plate=True)
    if t>=AMBIL[1]-.1: label(d,t,AMBIL[1]-.1,99,HOOK,180,94,None,size=40,plate=True)
    L(1.55,GESER[0]+.1,['ISI 500 ML, GULANYA','SEKITAR 2 SENDOK MAKAN'],180,143,size=32,plate=True,col=YEL)
    L(GESER[1],6.4,['JATAH GULA SEHARI','CUMA 4 SENDOK MAKAN'],180,99,size=32,plate=True)
    L(6.5,TUTUP[0]+.1,['SEBOTOL ISOTONIK UDAH','NGABISIN SETENGAHNYA'],180,99,size=32,plate=True,col=YEL)
    if 8.75<=t<TUTUP[0]: d.text((250*S,322*S),'KITA GIMANA?',font=font(24),fill=(60,30,60),anchor='mm')
    if GESER[1]<=t<TUTUP[0]: [d.text((160*S,(421-i*32)*S),str(i),font=font(24),fill=(90,60,80),anchor='mm') for i in range(1,5)]
    L(TUTUP[1],13.6,['KALAU OLAHRAGANYA','GAK SAMPAI 1 JAM...'],180,99,size=32,plate=True)
    L(13.7,16.6,['AIR PUTIH SAMA ISOTONIK','HASILNYA NYARIS SAMA'],180,99,size=32,plate=True,col=COL)
    L(17.0,19.9,['LEWAT 1 JAM, BARU DEH','ISOTONIK KEPAKE'],180,99,size=32,plate=True,col=HOT)
    L(20.0,GULUNG[0]+.1,['GULANYA JADI TENAGA, GARAMNYA','BANTU NAHAN CAIRAN DI BADAN'],180,99,size=32,plate=True)
    if TUTUP[1]<=t<GULUNG[0]: m=keys(t,MENIT); K('%d MENIT'%(int(round(m/5))*5),JX,322,COL if m<=60 else HOT)
    if GULUNG[1]-.1<=t<OMBAK[0]:
        n=sum(t>=z for z in TEKAN)-1; K('MAU OLAHRAGA APA?',180,162,(120,240,230),24,False)
    L(GULUNG[1],25.9,['JADI PILIHNYA GINI'],180,107,size=40,plate=True)
    L(26.0,28.4,['30 MENIT?','AIR PUTIH UDAH CUKUP'],180,99,size=32,plate=True,col=COL)
    L(28.5,30.8,['LEBIH DARI SEJAM?','ISOTONIK BOLEH'],180,99,size=32,plate=True,col=HOT)
    L(30.9,OMBAK[0]+.1,['PANAS TERIK, KERINGET DERES?','ISOTONIK JUGA BOLEH'],180,99,size=32,plate=True,col=HOT)
    L(OMBAK[1],36.6,['AIR PUTIH JUGA ADA BATASNYA,','KEBANYAKAN BISA BAHAYA'],180,99,size=32,plate=True)
    L(36.7,TURUN[0]+.1,['MINUM PAS HAUS,','GAK USAH DIPAKSA'],180,99,size=32,plate=True,col=GRN)
    L(TURUN[1],AMBIL[0]+.3,['AIR PUTIH BUAT TIAP HARI,','ISOTONIK BUAT YANG LAMA'],180,99,size=32,plate=True,col=GRN)
    L(TURUN[1]+1.,AMBIL[0]+.3,['SUMBER: ACSM 1996, SNI 01-4452-1998,','KEMENKES, HARVARD HEALTH 2012'],180,143,size=16,plate=True)
def frame(t):
    big=Image.fromarray(native(t)).resize((W3,H3),Image.NEAREST).convert('RGBA'); ov=Image.new('RGBA',(W3,H3),(0,0,0,0)); d=ImageDraw.Draw(ov)
    overlay(t,ov,d); merek.mark(ov); return Image.alpha_composite(big,ov).convert('RGB')
