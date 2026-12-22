"""Episode 5: mitos minum air es bikin lemak beku.
Neng membeku di warung -> pecah -> meluncur ke lambung -> kolam yang cepat hangat -> termometer raksasa -> layar belah sepeda -> warung lagi (berulang)."""
from tokoh import *
import kram as KR
from kram import label, keys, zoomed, back, merek
from merek import CREAM, DARK, font, shadowed
NW,NH,S=360,640,3; W3,H3=NW*S,NH*S
TOTAL=46.0; BEAT=.42
# ---------------------------------------------------------------- jadwal (detik)
RETAK=(.42,.78,1.10); PECAH=1.40; PUSH=(4.1,4.6); TERJUN=(4.6,8.4); CEBUR=8.4; DINGIN=(8.6,10.9); KRU=12.9; HANGAT=(13.6,18.0)
UK=(19.5,20.2); GAR=(20.6,21.2); TURUN=(23.6,24.7); SEDIH=25.3; LEPAS=27.4; BEL=(29.4,30.1); PANEL=(30.2,30.7); BALAP=(33.0,38.4); KO=None
AKHIR=(41.2,41.9); SIP=(42.7,43.3); FROST=(44.3,45.7)
M1,M2=52.0,63.8                                                           # menit bertahan, minuman 37 dan 4 derajat
menit=lambda t: 63.8*prog(t,*BALAP)
KO=BALAP[0]+(BALAP[1]-BALAP[0])*M1/M2
def suhu(t): return 37-16*ease(prog(t,*DINGIN))+16*ease(prog(t,*HANGAT))
def raksa(t):
    if t<TURUN[0]: return 37+.25*math.sin(t*3)
    if t<TURUN[1]: return 37-16*prog(t,*TURUN)**2
    v=t-TURUN[1]; return 21+2.2*math.exp(-v*3.4)*abs(math.sin(v*11))
def kayuh(t): return 1.19*(t-PANEL[0])                                    # satu putaran = 2 ketukan musik
# ---------------------------------------------------------------- 1 dan 7. warung
def beku(t):
    a=warung(0.); j=0 if t<.02 else 1.2*math.sin(t*46)*prog(t,.1,.9); neng(a,'kaget','gigil',look=(math.sin(t*2*math.pi/.62),.1),sip=0); r=0
    for i,c in enumerate(RETAK): r=max(r,(.34,.66,1.)[i]*back(prog(t,c,c+.07))) if t>=c else r
    esin(a,None,r); return np.roll(a,int(round(j)),1) if j else a
def neng_wajah(t):
    b=1.6*math.sin(t*2*math.pi/1.68)
    if t<2.05: return dict(mata='kaget',mulut='o',look=(0,0),bob=-5*math.sin(prog(t,PECAH,PECAH+.35)*math.pi))
    if t<3.0: return dict(mata='biasa',mulut='datar',look=(1,.5),bob=b,tilt=.05*ease(prog(t,2.05,2.3)))
    e=ease(prog(t,3.0,3.45)); return dict(mata='biasa' if t<3.3 else 'merem',mulut='sip' if t>3.3 else 'datar',look=(.4,.8),bob=b*(1-e),sip=e,tilt=.05*(1-e),isi=1-.35*prog(t,3.5,4.4))
_pre=lru_cache(None)(lambda: beku(PECAH-1/30))
def hook(t):
    if t<PECAH: return beku(t)
    a=warung(t); neng(a,**neng_wajah(t)); u=t-PECAH
    if u<.8: pecah(a,_pre(),u)
    if u<.12: a[:]=(a*(.45+u*4)+np.array([240,252,255])*(.55-u*4)).clip(0,255).astype(np.uint8)
    return a
def akhir(t):
    a=warung(t*prog(TOTAL-t,0,1)); e=ease(prog(t,SIP[0],SIP[0]+.45))*(1-ease(prog(t,SIP[1]+.35,SIP[1]+.8))); b=1.6*math.sin(t*2*math.pi/1.68)*(1-prog(t,FROST[0],FROST[0]+.3)); fr=t>=FROST[0]
    mata='lega' if t<SIP[0] or SIP[1]+.6<t<FROST[0] else 'biasa' if t<SIP[0]+.3 else 'merem'
    neng(a,'kaget' if fr else mata,('gigil' if t>FROST[0]+.7 else 'o') if fr else ('sip' if e>.7 else 'senyum'),look=(math.sin((t-TOTAL)*2*math.pi/.62),.1 if t>FROST[0]+.7 else .9) if fr else (.3,.4),sip=e,bob=b)
    if fr: k=prog(t,*FROST); lv=664-560*ease(k); esin(a,YY>lv+9*np.sin(XX/13.+1)+6*np.sin(XX/5.3)+4*np.sin(XX/29.))
    return a
# ---------------------------------------------------------------- 2. perosotan
def kam(t): return keys(t,[(TERJUN[0]-.5,0),(TERJUN[0],0)]) if t<TERJUN[0] else TB*(lambda u:u*u*(1.6-.6*u))(prog(t,TERJUN[0],TERJUN[1]-.35))
def meluncur(t):
    c=kam(t); y0=int(round(c)); a=dunia()[y0:y0+H].copy(); u=prog(t,*TERJUN)
    yy=np.arange(H); wx=cx_(yy+y0)+8*np.sin((yy+y0)/118.+.6); by=lerp(120,300,ease(prog(t,TERJUN[0]-.3,TERJUN[0]+1.2)))
    if t>TERJUN[1]-.35: by=lerp(300,AIR,prog(t,TERJUN[1]-.35,TERJUN[1])**2)
    head=by+26; top=max(0,-y0-10) if t<TERJUN[0] else 0
    for w,col in ((27,(56,140,204)),(20,(104,196,236)),(8,(198,240,252))):                                 # aliran air es di belakangnya
        ww=w*np.clip((head-yy)/40.,0,1)**.5+2*np.sin(yy*.09-t*21); m=(np.abs(XX-(wx+(3 if w<20 else 0))[:,None])<ww[:,None])&(YY<head)&(YY>=top); a[m]=col
    bx=float(np.interp(by,yy,wx)); an=.32*math.cos((by+y0)/118.+.6)+.06*math.sin(t*17)
    batu(a,bx,by,32,an,'wuhu' if u>.12 else 'keren',arms=((bx-50,by-30+4*math.sin(t*15)),(bx+52,by-34+4*math.cos(t*15))))
    for i in range(9): q=(t*2.6+i*.23)%1; sx=bx+(-1)**i*(24+i*3+q*14); disk(a,sx,by-10-q*150,2.4,3.6,(206,240,252),ol=(44,104,160))
    v=prog(t,5.2,6.4)
    if v>0:
        for i in range(8): q=(t*3.4+i*.31)%1; x=(20,338,40,322,12,346,30,330)[i]; line(a,[(x,(1-q)*700-60),(x,(1-q)*700-60+44)],1,(214,168,196))
    return a
# ---------------------------------------------------------------- 3. kolam lambung
def kolam(t):
    a=dunia()[TB:TB+H].copy(); T=suhu(t); cold=prog(T,37,21); y0=lerp(452,AIR,ease(prog(t,CEBUR-.05,CEBUR+.7))); m=prog(t,HANGAT[0],HANGAT[1]-.3); s=32*(1-.94*m**1.5)
    x=180+7*math.sin(t*1.3); b=3*math.sin(t*2.4); hot=prog(t,KRU+.4,KRU+.8)*(1-prog(t,HANGAT[1],HANGAT[1]+.4)); e=back(prog(t,KRU,KRU+.5))*(1-ease(prog(t,HANGAT[1]+.3,HANGAT[1]+.8)))
    kind='keren' if t<KRU+.3 else 'cemas'
    if s>5: batu(a,x,y0-4+b+(30*(1-prog(t,CEBUR,CEBUR+.5))),s,.06*math.sin(t*1.8),kind,mata=s>13,arms=((x-s*1.55,y0+2+b),(x+s*1.6,y0+2+b)))
    air(a,y0,cold,t)
    if s<=13: kacamata(a,x,y0-1+b*.6,27,.10*math.sin(t*2.2))
    if t<CEBUR+.7:
        w=(t-CEBUR)/.7
        for i in range(16): q=-math.pi*(i+.5)/16; r=20+150*w; px=x+math.cos(q)*r; py=y0+math.sin(q)*r*1.3+190*w*w; disk(a,px,py,6*(1-w*.6),8*(1-w*.6),(176,230,248),ol=(44,104,160)) if py<y0+10 else None
    for i in range(5):                                                     # uap dingin lalu uap hangat
        q=(t*.42+i*.2)%1; px=88+i*46+6*math.sin(q*6+i); py=y0-8-q*74; disk(a,px,py,7+7*q,4+4*q,mix((255,236,214),(224,246,255),cold),al=.55*(1-q)*(prog(t,CEBUR+.6,CEBUR+1.2)))
    if e>0:
        for sd in (-1,1):
            for j,(dy,r) in enumerate(((-86,24),(-6,21))): kru(a,180+sd*(lerp(236,150 if j else 122,e)),y0-32+dy+3*math.sin(t*5+j+sd),r,-sd,t+j*.3+sd,hot)
    if t>DINGIN[1]+.2 and t<UK[1]: k=back(prog(t,HANGAT[0]-.3,HANGAT[0]+.1)); 
    if t>HANGAT[0]-.3: jam(a,180,206,30*k,.42*prog(t,HANGAT[0],HANGAT[1]))
    return a
# ---------------------------------------------------------------- 4. termometer
def ukur(t):
    T=raksa(t); a=skala(T,t); g=ty(10)
    garis(a,10,ease(prog(t,*GAR)),(214,244,255))
    if t>TURUN[1]: garis(a,21,ease(prog(t,TURUN[1],TURUN[1]+.3)),(255,226,150))
    x=288; hop=0; kind='siap'; L=Rr=None
    if t<TURUN[1]+.1: hop=9*abs(math.sin((t-GAR[0])*math.pi/BEAT)) if t>GAR[1] else 0; L=(x-46,g-66-hop-5*math.sin(t*15)); Rr=(x+54,g-70-hop+5*math.sin(t*15))
    elif t<SEDIH: kind='siap'
    elif t<LEPAS: kind='sedih'; L=(x-36,g-14); Rr=(x+40,g-14)
    else: kind='lega'; hop=0
    if t>=LEPAS:
        u=t-LEPAS; mentega(a,x,g,1.,'lega',False,L=(x-46+3*math.sin(t*6),g-52),Rr=(x+52-3*math.sin(t*6),g-56))
        if u<1.2:                                                         # kupluk dan syal dilempar
            hx,hy=x-6-120*u,g-88-130*u+240*u*u; blob(a,ell(hx,hy,24,15),R('163a68','245a94','3a80be','6cacdc'),10); disk(a,hx,hy-16,6,6,(248,244,232),ol=OL); line(a,[(hx+50,hy+10),(hx+66,hy+18+6*math.sin(u*12)),(hx+84,hy+8)],4,(214,64,78),OL)
    else: mentega(a,x,g-hop,1.,kind,True,L=L,Rr=Rr)
    if t>TURUN[1] and t<TURUN[1]+.5: u=(t-TURUN[1])/.5; [line(a,[(92+math.cos(q)*(28+20*u),ty(21)+math.sin(q)*(12+18*u)),(92+math.cos(q)*(36+26*u),ty(21)+math.sin(q)*(18+24*u))],1,(255,240,190)) for q in np.arange(8)*math.pi/4+.4]
    return a
# ---------------------------------------------------------------- 5. layar belah
def belah(t):
    a=np.zeros((H,W,3),np.uint8); a[:]=(34,28,62); a[(XX+YY)%24<2]=(40,34,72); k1=1-back(prog(t,PANEL[0]-.1,PANEL[1])); k2=1-back(prog(t,PANEL[0]+.12,PANEL[1]+.22)); m=menit(t); p=kayuh(t); pk=kayuh(KO)
    sl=lambda q: min(p,pk+.35*(1-math.exp(-max(0,t-KO)*3)))
    A=sepeda(1,sl(0) if t>KO else p,t,capek=prog(t,KO,KO+.5) if t>KO else prog(m,10,50),henti=t>KO); B=sepeda(0,p if t<BALAP[1] else kayuh(BALAP[1])+.35*(1-math.exp(-(t-BALAP[1])*3)),t,capek=.75*prog(m,24,64))
    for img,y0,k in ((A,134,k1),(B,314,-k2)):
        dx=int(round(k*W)); h=174 if y0<300 else H-y0; r=a[y0:y0+h].copy()          # panel bawah: lantainya terus sampai tepi
        if abs(dx)<W:
            if dx>=0: r[:,dx:]=img[:h,:W-dx]
            else: r[:,:W+dx]=img[:h,-dx:]
        a[y0:y0+h]=r
    for y in (127,307): a[y:y+8]=(250,240,222); a[y]=OL; a[y+7]=OL
    return a
# ================================================================ gabungan
_B8=np.kron(np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.,np.ones((10,10))); _D=np.tile(_B8,(16,9))[:H,:W]*.45+(YY/H)*.55
def larut(a,b,k): return np.where((_D<k*1.02)[...,None],b,a)              # larut kotak-kotak dari atas
def native(t):
    if t<PUSH[0]: return hook(t)
    if t<PUSH[1]:                                                          # kamera turun mengikuti air
        k=ease(prog(t,*PUSH)); s=int(round(k*H)); return np.concatenate([hook(t)[s:],meluncur(t)[:s]])[:H]
    if t<CEBUR: return meluncur(t)
    for (k0,k1),A,B in ((UK,kolam,ukur),(BEL,ukur,belah),(AKHIR,belah,akhir)):
        if t<k0: return A(t)
        if t<k1: return larut(A(t),B(t),prog(t,k0,k1))
    return akhir(t)
YEL,COL,HOT=(255,214,96),(170,232,252),(255,170,130)
def overlay(t,ov,d):
    L=lambda t0,t1,lines,x,y,target=None,**k: label(d,t,t0,t1,lines,x,y,target,**k)
    def big(s,x,y,size,col,plate=False):
        if plate: w=font(size).getlength(s)/2+12; h=size/2+10; d.rectangle((x*S-w,y*S-h,x*S+w,y*S+h),fill=DARK+(235,))
        shadowed(d,(x*S,y*S),s,font(size),1.,anchor='mm',col=col)
    if t<PECAH or t>FROST[0]+.55: label(d,9 if t<PECAH else t,FROST[0]+.55 if t>PECAH else 0,99,['MINUM AIR ES =','LEMAK BEKU?!'],180,97,None,size=48,plate=True,col=COL)
    if PECAH+.05<=t<3.0: z=int(96*(1+.5*(1-prog(t,PECAH+.05,PECAH+.2)))); al=1-prog(t,2.85,3.0); shadowed(d,(540,330),'MITOS!',font(z//8*8),al,anchor='mm',col=YEL)
    L(4.9,8.2,['AIR ES, 4°C,','MELUNCUR KE LAMBUNG'],180,102,None,size=32,plate=True)
    if DINGIN[0]<=t<UK[0]+.15:
        T=suhu(t); big('%d°C'%round(T),180,145,96,tuple(int(v) for v in mix(COL,HOT,prog(T,21,37))),True)
        L(DINGIN[0],12.8,['SUHU LAMBUNG'],180,114,None,size=32,plate=True); L(DINGIN[1]+.05,12.8,['PALING DINGIN SEGINI'],180,175,None,size=24,plate=True,col=COL)
        L(KRU+.05,16.0,['TUBUH LANGSUNG','NGANGETIN'],180,95,None,size=32,plate=True); L(16.2,19.6,['20-30 MENIT,','HANGAT LAGI'],180,95,None,size=32,plate=True)
    L(20.4,23.4,['LEMAK PERUT BARU','MULAI BEKU DI ±10°C'],234,98,None,size=32,plate=True)
    L(23.5,25.2,['LAMBUNG KENA ES:'],234,98,None,size=32,plate=True)
    L(SEDIH,LEPAS-.1,['NGGAK NYAMPE!'],234,100,None,size=48,plate=True,col=YEL)
    L(LEPAS+.05,29.4,['LEMAKMU TETAP','ANGET DAN LENTUR'],234,98,None,size=32,plate=True)
    if UK[1]-.1<=t<BEL[0]+.2:
        if t>=GAR[0]+.4: big('10°C',160,ty(10)-12,32,COL)
        if t>=TURUN[1]+.1: big('21°C',182,ty(21)-14,48,YEL)
        elif t<TURUN[0]: big('37°C',176,ty(37)+24,48,HOT)
    L(30.3,32.6,['TAPI PAS PANAS-PANASAN,','ES ADA GUNANYA'],180,102,None,size=32,plate=False)
    if PANEL[1]<=t<AKHIR[0]+.1:
        for s,y,c in (('MINUM 37°C',148,HOT),('MINUM 4°C',328,COL)): L(PANEL[1],99,[s],282 if y<300 else 270,y,None,size=24,plate=True,col=c)
    if BALAP[0]<=t<AKHIR[0]+.1:
        m=menit(t); L(BALAP[0]-.2,38.6,['SIAPA PALING LAMA?'],180,102,None,size=32)
        for v,y,on in ((min(m,M1),170,m>=M1),(m,350,m>=M2)): big('%d MNT'%round(v),290 if y<300 else 270,y,32,YEL if on else CREAM)
        L(38.7,AKHIR[0]+.1,['TAHAN 23% LEBIH LAMA'],180,86,None,size=32,col=YEL); L(38.9,AKHIR[0]+.1,['8 ORANG, RUANGAN 35°C,','SUHU INTI SEMPAT TURUN 0,5°C'],180,104,None,size=24)
    L(42.0,43.9,['MINUM ES? BOLEH.'],180,100,None,size=32,plate=True,col=COL)
    L(42.7,44.75,['BAKAR LEMAK? TETAP GERAK'],180,122,None,size=32,plate=True)
    L(42.2,44.75,['SUMBER: SUN 1988, LEE 2008, SAJJADI 2017'],180,143,None,size=16,plate=True)
def frame(t):
    big=Image.fromarray(native(t)).resize((W3,H3),Image.NEAREST).convert('RGBA'); ov=Image.new('RGBA',(W3,H3),(0,0,0,0)); d=ImageDraw.Draw(ov)
    overlay(t,ov,d); merek.mark(ov); return Image.alpha_composite(big,ov).convert('RGB')
