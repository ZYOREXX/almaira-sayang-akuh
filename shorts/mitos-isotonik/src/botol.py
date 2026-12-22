"""Benda dan tempat episode 10: botol isotonik, gula, sendok, jam balap, mesin minuman, dan balon air."""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','..','jantung-berdebar','src'))
from tokoh import *
P2=rgb
BR=R('123a7a','1c58b0','3480d8','62acf0','a4d8fc','e2f6ff'); TT=R('b84a1c','e0702c','f89c48','ffd08c'); GL=R('b4bcd0','d2d8e6','eceff6','ffffff'); AIRR=R('3c90c0','62b4dc','94d4f0','c8eefc')
KY=R('5a3620','7c4e2c','a06c3e','c48e58','dcae78'); KRM=R('f0d8b0','f8e8c8','fdf3dc'); LG=R('6c7088','9ca2b8','c8cede','eef0f8'); KT=R('a8603c','cc8456','eaae7c','fad0a4')
def ellq(h,w,x,y,rx,ry): yy,xx=np.mgrid[0:h,0:w]; return ((xx-x)/rx)**2+((yy-y)/ry)**2<=1
def tempel(a,t,m,cx,cy):
    h,w=m.shape; x,y=int(round(cx-w/2)),int(round(cy-h/2)); x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W),min(y+h,H)
    if x0>=x1 or y0>=y1: return
    q=m[y0-y:y1-y,x0-x:x1-x]; a[y0:y1,x0:x1][q]=t[y0-y:y1-y,x0-x:x1-x][q]
def tulis(t,cx,cy,s,size,col,sh):
    c=np.zeros((H,W,3),np.uint8); huruf(c,180,320,s,size,col,sh); m=c.sum(2)>0; ys,xs=np.nonzero(m); dy,dx=int(cy)-320,int(cx)-180; k=(ys+dy>=0)&(ys+dy<t.shape[0])&(xs+dx>=0)&(xs+dx<t.shape[1]); t[ys[k]+dy,xs[k]+dx]=c[ys[k],xs[k]]
def wajah(t,cx,cy,s,mood,ph=0.):
    """muka kecil buat botol dan gelas"""
    for q in (-1,1):
        ex=cx+q*8*s
        if mood=='capek': line(t,[(ex-4*s,cy-1*s),(ex,cy+2*s),(ex+4*s,cy-1*s)],0,DK)
        elif mood=='nangis': line(t,[(ex-4*s,cy-2*s),(ex,cy+1*s),(ex+4*s,cy-2*s)],0,DK); disk(t,ex,cy+7*s,1.6*s,3*s,(90,170,230))
        else: disk(t,ex,cy,4.4*s,5*s,(255,255,255),ol=DK); disk(t,ex+1.2*s*math.cos(ph),cy+.6*s,2.2*s,2.9*s,DK); mood=='galak' and line(t,[(ex-q*4*s,cy-5*s),(ex+q*5*s,cy-8*s)],0,DK)
    y=cy+8*s
    if mood=='senang': shape(t,closed([(cx-5*s,y),(cx,y+1*s),(cx+5*s,y),(cx+2.5*s,y+5*s),(cx-2.5*s,y+5*s)]),(130,24,50),DK)
    elif mood in('capek','kaget'): disk(t,cx,y+2*s,2.6*s,3*s,(130,24,50),ol=DK)
    elif mood=='nangis': line(t,[(cx-4*s,y+3*s),(cx,y),(cx+4*s,y+3*s)],0,DK)
    else: line(t,[(cx-4*s,y+1*s),(cx+1*s,y+2*s),(cx+5*s,y)],0,DK)
@lru_cache(None)
def sprite_botol(s,isi,mood,tutup):
    """botol isotonik biru, tegak. isi 0..10"""
    h,w=int(190*s),int(84*s); t=np.zeros((h,w,3),np.uint8); cx=w/2; O=lambda u,v:(cx+u*s,h/2+v*s)
    pts=[O(-9,-66),O(9,-66),O(10,-54),O(20,-42),O(26,-26),O(25,-6),O(22,8),O(25,22),O(26,60),O(20,70),O(-20,70),O(-26,60),O(-25,22),O(-22,8),O(-25,-6),O(-26,-26),O(-20,-42),O(-10,-54)]
    B=pmask(t,closed(pts)); blob(t,B,GL,18*s,ol=OL2); yy=np.mgrid[0:h,0:w][0]; yi=h/2+(66-isi*11.2)*s
    I=B&(yy>=yi)&~(~B&grow(~B)); t2=np.zeros_like(t); blob(t2,B,BR,22*s,ol=None,amb=.06); t[I]=t2[I]; isi<10 and line(t,[O(-24,66-isi*11.2),O(24,66-isi*11.2)],0,P2(BR[5]))
    lb=pmask(t,[O(-26,-20),O(26,-20),O(24,26),O(-24,26)])&B; t[lb]=P2(TT[1]); t[lb&(yy<h/2-14*s)]=(255,250,240); t[lb&(yy>h/2+20*s)]=(255,250,240)
    if mood: wajah(t,cx,h/2-1*s,s*1.0,mood)
    elif s>=1: tulis(t,cx+1,h/2+4*s,'ISO',24 if s>=1.2 else 16,(255,250,240),(120,40,20))
    disk(t,*O(-17,-30),2.4*s,6*s,(255,255,255))
    if tutup: blob(t,pmask(t,[O(-12,-82),O(12,-82),O(12,-64),O(-12,-64)]),TT,6*s,ol=OL2); [line(t,[O(u,-79),O(u,-67)],0,P2(TT[0])) for u in (-7,-2,3,8)]
    else: disk(t,*O(0,-66),9*s,2.6*s,(120,140,170),ol=OL2)
    m=(t.sum(2)>0); return t,m
def botol(a,cx,cy,s=1.,ang=0.,isi=10,mood='',tutup=True):
    t,m=sprite_botol(s,int(isi),mood,tutup)
    if abs(ang)>.02:
        im=Image.fromarray(np.dstack([t,m*255]).astype(np.uint8)).rotate(-math.degrees(ang),Image.NEAREST,expand=True); q=np.asarray(im); t,m=q[:,:,:3],q[:,:,3]>0
    tempel(a,t,m,cx,cy)
def mulut_botol(cx,cy,s,ang): return cx+66*s*math.sin(ang),cy-66*s*math.cos(ang)
@lru_cache(None)
def sprite_gelas(s,mood,isi=8):
    """gelas air putih dengan ikat kepala"""
    h,w=int(110*s),int(84*s); t=np.zeros((h,w,3),np.uint8); cx=w/2; O=lambda u,v:(cx+u*s,h/2+v*s); P=[O(-24,-36),O(24,-36),O(18,34),O(-18,34)]
    G=pmask(t,P); blob(t,G,GL,14*s,ol=OL2); yy=np.mgrid[0:h,0:w][0]; yi=h/2+(32-isi*7)*s; I=pmask(t,[O(-21,-34),O(21,-34),O(15.5,31),O(-15.5,31)])&(yy>=yi); t2=np.zeros_like(t); blob(t2,G,AIRR,18*s,ol=None,amb=.05); t[I]=t2[I]
    line(t,[(cx-19*s,yi),(cx+19*s,yi)],0,(240,252,255)); line(t,[O(-17,-20),O(-14,18)],max(s*.8,.6),(255,255,255)); wajah(t,cx+1*s,h/2+2*s,s*1.0,mood)
    return t,(t.sum(2)>0)
def gelas(a,cx,cy,s=1.,mood='senang',ang=0.,isi=8):
    t,m=sprite_gelas(s,mood,isi)
    if abs(ang)>.02: q=np.asarray(Image.fromarray(np.dstack([t,m*255]).astype(np.uint8)).rotate(-math.degrees(ang),Image.NEAREST,expand=True)); t,m=q[:,:,:3],q[:,:,3]>0
    tempel(a,t,m,cx,cy)
def kaki(a,x,y,p,arah,c,s=1.):
    """kaki dan tangan mungil yang lari; (x,y) = bawah badan"""
    for o in (0,math.pi):
        q=p+o; f=(x+arah*9*s*math.sin(q),y+11*s-max(0,5*s*math.cos(q))); k=((x+f[0])/2+arah*2*s,(y+f[1])/2); line(a,[(x+(3 if o else -3)*s,y-1),k,f],1.1*s,c,OL2); shape(a,[(f[0]-arah*2,f[1]-2),(f[0]+arah*5*s,f[1]-1),(f[0]+arah*5*s,f[1]+2*s),(f[0]-arah*3,f[1]+2*s)],(250,250,250),OL2)
def tangan_pegang(a,x,y,ang,S=None):
    """tangan memegang botol dari kanan: lengan masuk dari tepi layar"""
    S=KT if S is None else S; tub(a,[(W+30,y+58),(x+62,y+22),(x+22,y+6)],21,S)
    for i in range(4): b=rot((x,y),ang*.35); p,q=b([(20,-20+i*13),(-14,-17+i*12)]); tub(a,[p,q],7,S); disk(a,q[0]-1,q[1],3.4,3,P2(S[3]))
def butir(a,pts,col=(255,255,255)):
    for x,y in pts:
        x,y=int(x),int(y)
        if 0<=x<W-1 and 0<=y<H-1: a[y,x]=col; a[y,x+1]=(214,220,234)
GU=R('b8bcd4','d4d8e8','eef0f8','ffffff')
def sendok(a,x,y,gula=0.,s=1.):
    """sendok makan dari samping-atas; gula 0..1 = tinggi gundukan"""
    tub(a,[(x+24*s,y+1),(x+52*s,y-7*s),(x+76*s,y-10*s)],3.4*s,LG); blob(a,ell(x,y,29*s,11*s),LG,9*s,ol=OL2); disk(a,x,y-1.5,23*s,7*s,P2(LG[1]))
    if gula>.02:
        h=22*s*gula; m=pmask(a,closed([(x-23*s,y+1),(x-14*s,y-h*.62),(x,y-h),(x+14*s,y-h*.62),(x+23*s,y+1),(x,y+5*s)])); blob(a,m,GU,16*s,ol=(130,136,164))
        r=np.random.RandomState(4)
        for i in range(int(26*gula)): u,v=r.uniform(-17,17),r.uniform(-.6,.05); X,Y=int(x+u*s*(1+v)),int(y+v*h); 0<=X<W and 0<=Y<H and a.__setitem__((Y,X),(168,176,204))
@lru_cache(None)
def meja():
    """dapur krem, meja kayu gelap di bawah"""
    a=np.zeros((H,W,3),np.uint8); a[:]=KRM[np.clip(np.round(2.2-YY/330.+bayer(XX,YY)*.8),0,2).astype(int)]
    for j in range(0,430,36):
        a[j:j+1]=(232,204,164)
        for i in range(-1,8): x=i*60+(30 if (j//36)%2 else 0); 0<=x<W and a.__setitem__((slice(j,min(j+36,430)),x),(232,204,164))
    blob(a,pmask(a,rr(-6,206,96,214,2)),KY,4); [line(a,[(x,214),(x,226)],1,P2(KY[0])) for x in (14,78)]
    for x,c in ((22,(222,96,72)),(48,(240,184,72)),(74,(96,160,120))): blob(a,pmask(a,rr(x-11,176,x+11,206,4)),np.array([mix(c,(40,16,40),.35),c,mix(c,(255,255,255),.35)],np.uint8),6,ol=OL2); shape(a,rr(x-9,171,x+9,177,1),(250,244,232),OL2)
    m=YY>=424; a[m]=P2(KY[2]); a[424:427]=P2(KY[4]); a[427:436]=P2(KY[3]); r=np.random.RandomState(1)
    for i in range(30): x,y=r.randint(0,W),r.randint(440,470); a[y:y+1,x:x+r.randint(20,60)]=P2(KY[1])
    d=YY>=462; k=np.clip((YY-462)/22.,0,1)+bayer(XX,YY)*.5; a[d&(k>.3)]=(46,26,24); a[YY>=488]=(38,20,22); return a
# ---------------------------------------------------------------- jam balap
JX,JY,JR,JD=180,292,146,92
@lru_cache(None)
def muka_jam(malam8):
    k=malam8/8.; a=np.zeros((H,W,3),np.uint8); S1_=R('78b8e0','9cd0ec','c4e6f4'); S2_=R('2c2050','6a3468','d8705c'); i=np.clip(np.round(YY/230.+bayer(XX,YY)*.8),0,2).astype(int); a[:]=(S1_[i]*(1-k)+S2_[i]*k).astype(np.uint8)
    g=mix((120,188,108),(44,62,84),k); g2=mix((92,160,92),(34,46,70),k)
    m=YY>=250; a[m]=g; r=np.random.RandomState(3)
    for j in range(16): x,y=r.randint(0,W),r.randint(258,470); disk(a,x,y,r.randint(8,20),3,g2)
    for x in range(-6,W+20,30): b=r.randint(14,26); m=ell(x,250,19,b)&(YY<=252); a[m]=mix((70,138,96),(30,40,66),k)
    d=np.hypot(XX-JX,YY-JY); T_=mix((206,104,78),(150,62,84),k); a[d<=JR+5]=(250,244,230); m=d<=JR; a[m]=T_; tint(a,m&(bayer(XX,YY)>.2),mix(T_,(0,0,0),.12),.5); a[np.abs(d-(JD+JR)/2)<.8]=(250,232,214)
    a[d<=JD+4]=(250,244,230); m=d<=JD; a[m]=mix((255,250,236),(236,224,220),k)
    for q in range(60):
        an=q*math.pi/30; r0=JD-(12 if q%5==0 else 6); line(a,[(JX+r0*math.sin(an),JY-r0*math.cos(an)),(JX+(JD-2)*math.sin(an),JY-(JD-2)*math.cos(an))],1 if q%5==0 else 0,(70,60,84))
    for n,s in ((0,'60'),(15,'15'),(30,'30'),(45,'45')): an=n*math.pi/30; huruf(a,JX+(JD-24)*math.sin(an)+1,JY-(JD-24)*math.cos(an)+1,s,16,(70,60,84))
    d_=YY>=462; tint(a,d_&(np.clip((YY-462)/24.,0,1)+bayer(XX,YY)*.5>.3),(16,14,26),.84); return a
def di_jam(menit,r): an=menit*math.pi/30; return JX+r*math.sin(an),JY-r*math.cos(an),(1 if math.cos(an)>=-.05 else -1)
def jarum(a,menit,col=(222,64,64)):
    an=menit*math.pi/30; e=(JX+(JD-14)*math.sin(an),JY-(JD-14)*math.cos(an)); line(a,[(JX-12*math.sin(an),JY+12*math.cos(an)),e],1.6,col,(90,20,40)); disk(a,JX,JY,6,6,col,ol=(90,20,40))
def sapuan(a,m0,m1,col):
    """bidang waktu yang sudah lewat"""
    an=np.mod(np.arctan2(XX-JX,JY-YY)/(2*math.pi)*60,60); d=np.hypot(XX-JX,YY-JY); m=(d<JD-1)&(an>=m0)&(an<m1); tint(a,m,col,.42)
# ---------------------------------------------------------------- mesin minuman
NEO=R('14102c','1e1840','2c2458','3c3274')
@lru_cache(None)
def dasar_mesin():
    a=np.zeros((H,W,3),np.uint8); a[:]=NEO[np.clip(np.round(1.6-np.hypot((XX-180)/300.,(YY-300)/380.)*2+bayer(XX,YY)*.7),0,3).astype(int)]
    r=np.random.RandomState(7)
    for i in range(9): x=r.randint(0,W); w=r.randint(26,52); h=r.randint(70,190); a[448-h:448,max(x,0):x+w]=(18,14,36); [a.__setitem__((slice(y,y+3),slice(xx,xx+3)),(236,190,110)) for y in range(456-h,440,11) for xx in range(x+4,min(x+w-4,W-3),9) if r.rand()<.24 and xx>0]
    a[446:]=(26,20,44); a[446:449]=(70,58,110)
    blob(a,pmask(a,rr(44,142,316,452,14)),R('8c1c3c','b82c4c','dc4a5c','f47c78'),16); shape(a,rr(58,178,180,396,7),(16,30,54),OL2); shape(a,rr(188,178,302,396,7),(120,20,46),OL2)
    shape(a,rr(58,150,302,172,6),(30,14,40),OL2)
    for y in (246,318,390): a[y:y+4,60:179]=(120,160,196)
    tint(a,(XX>60)&(XX<178)&(YY>180)&(YY<394)&((XX+YY)%120<26),(120,190,230),.14)
    shape(a,rr(66,406,294,440,6),(20,10,26),OL2); a[408:411,70:290]=(60,30,56)
    d=YY>=466; a[d]=(14,10,26); return a
def mesin(t,tekan,jatuh,nyala):
    """tekan: tombol yang ditekan (0..2 atau -1), jatuh: daftar (jenis,k), nyala: lampu tombol"""
    a=dasar_mesin().copy()
    for j,y in enumerate((218,290,362)):
        for i in range(3):
            x=80+i*39
            if j==0: t_,m=sprite_gelas(.48,'senang',8); tempel(a,t_,m,x,y+11)
            else: t_,m=sprite_botol(.36,10,'galak' if j==1 else 'senang',True); tempel(a,t_,m,x,y+2)
    for i,y in enumerate((216,280,344)):
        on=nyala==i; dn=2 if tekan==i else 0; c=R('b88020','e0a830','fcd060','fff0b0') if on else R('4a4a70','68688c','8c8cac','b4b4cc'); shape(a,rr(196,y-20,294,y+24,8),(70,10,32)); blob(a,pmask(a,rr(196,y-22+dn,294,y+20+dn,8)),c,9)
    for jn,k in jatuh:
        if k<=0: continue
        y=lerp(300,424,min(1,k)**2)-(6*abs(math.sin((k-1)*9))*math.exp(-3*(k-1)) if k>1 else 0); b=np.zeros((H,W,3),np.uint8); q=b.copy()
        if jn=='air': t_,m=sprite_gelas(.42,'senang',8); X=130
        else: t_,m=sprite_botol(.36,10,'senang',True); X=230 if jn=='iso2' else 180
        if y>398 or k>=.9:
            if jn!='air': im=np.asarray(Image.fromarray(np.dstack([t_,m*255]).astype(np.uint8)).rotate(90,Image.NEAREST,expand=True)); t_,m=im[:,:,:3],im[:,:,3]>0
            tempel(a,t_,m,X,423)
    return a
def telunjuk(a,x,y,S=None):
    S=KT if S is None else S; tub(a,[(x+70,y+130),(x+44,y+64)],20,S); blob(a,ell(x+30,y+44,23,21),S,18); tub(a,[(x+18,y+34),(x+2,y+6)],7,S); disk(a,x+2,y+4,3.6,4,P2(S[3])); [tub(a,[(x+18+i*11,y+30+i*4),(x+12+i*11,y+42+i*5)],6,S) for i in range(1,3)]
# ---------------------------------------------------------------- balon air
@lru_cache(None)
def kebun():
    a=np.zeros((H,W,3),np.uint8); L=R('f8c870','fcdc98','feeec4'); a[:]=L[np.clip(np.round(YY/200.+bayer(XX,YY)*.8),0,2).astype(int)]
    for i in range(9): x=i*44-4; blob(a,pmask(a,[(x,262),(x+18,246),(x+36,262),(x+36,470),(x,470)]),R('c47848','dc9860','f0b880','fcd8a8'),10,ol=(120,64,40))
    a[300:310]=(196,120,72); a[400:410]=(196,120,72)
    m=YY>=440; a[m]=(96,150,84); [line(a,[(x,446),(x+3,434),(x+5,446)],1,(70,124,72)) for x in range(-4,W,13)]; d=YY>=466; tint(a,d&(np.clip((YY-466)/18.,0,1)+bayer(XX,YY)*.5>.3),(22,30,28),.84); return a
def balon(a,t,k,mood):
    """balon air di ujung keran; k 0..1 = seberapa penuh"""
    g=math.sin(t*5.)*(2+5*k); tub(a,[(W+10,170),(196,170),(180,174),(180,190)],8,LG); tub(a,[(214,162),(214,150)],3,LG); blob(a,pmask(a,rr(196,142,232,151,3)),R('8c1c3c','b82c4c','dc4a5c','f47c78'),5)
    r=lerp(20,92,k); cy=198+r*1.06; x=180+g; w=r*(1+.03*math.sin(t*7)); m=pmask(a,closed([(180-6,192),(180+6,192),(180+9,200),(x+w*.72,cy-r*.42),(x+w,cy+r*.18),(x+w*.72,cy+r*.8),(x,cy+r*1.04),(x-w*.72,cy+r*.8),(x-w,cy+r*.18),(x-w*.72,cy-r*.42),(180-9,200)])); blob(a,m,R('1c6ca8','3494d0','5cb8ec','94dafc','d4f4ff'),r*.95,ol=(20,54,100)); disk(a,x+r*.42,cy-r*.3,r*.13,r*.2,(255,255,255)); shape(a,rr(171,186,189,194,2),(24,96,150),(20,54,100))
    b=a.copy(); wajah(a,x,cy+r*.2,max(r/26.,.8),mood,t)
    if k>.8: 
        for i in range(5): q=(t*1.4+i*.2)%1; an=-math.pi*.15-i*.68; disk(a,x+(r+4+q*20)*math.cos(an),cy+(r+4+q*20)*math.sin(an)+26*q*q,2.4,3,(120,200,244),ol=(30,90,150))

# ---------------------------------------------------------------- toples jatah gula dan yang antre
def toples(a,x,y0,isi,t,goy=0.):
    """toples kaca bergaris empat; isi 0..4 sendok. y0 = alas"""
    x=x+goy; h=150; shape(a,rr(x-52,y0-h,x+52,y0,14),(214,234,240),OL2); tint(a,pmask(a,rr(x-48,y0-h+4,x+48,y0-4,12)),(236,248,250),.7)
    if isi>.02:
        yi=y0-8-isi*32; w=yi+2.4*np.sin(XX/9.+1)+1.2*np.sin(XX/4.3); m=pmask(a,rr(x-47,y0-h+4,x+47,y0-4,12))&(YY>=w); g=np.zeros_like(a); blob(g,pmask(a,rr(x-47,y0-h-20,x+47,y0-4,12)),GU,26,ol=None,amb=.05); a[m]=g[m]; r=np.random.RandomState(8); q=m&(r.rand(H,W)<.05); a[q]=(172,180,206)
    for i in range(1,5): yy=int(y0-8-i*32); a[yy:yy+2,int(x)+26:int(x)+50]=(90,70,96)
    blob(a,pmask(a,rr(x-48,y0-h-14,x+48,y0-h+3,4)),TT,7,ol=OL2) if isi<0 else None
    line(a,[(x-40,y0-h+18),(x-40,y0-44)],2,(255,255,255)); shape(a,rr(x-54,y0-h-4,x+54,y0-h+4,3),(196,220,228),OL2)
def esteh(a,x,y,t,mood='nangis'):
    P=[(x-20,y-58),(x+20,y-58),(x+15,y),(x-15,y)]; blob(a,pmask(a,P),R('6c2c10','a04c18','d07828','f0a850','fcd090'),13); shape(a,[(x-20,y-58),(x+20,y-58),(x+19,y-48),(x-19,y-48)],(226,240,244),OL2); 
    for u,v in ((-8,-46),(6,-44)): shape(a,rr(x+u-6,y+v-5,x+u+6,y+v+6,2),(240,220,190),(196,140,90))
    line(a,[(x+8,y-54),(x+17,y-82)],2,(232,72,88),OL2); wajah(a,x,y-24,.95,mood,t)
def donat(a,x,y,t,mood='nangis'):
    blob(a,ell(x,y-24,29,25),R('a05c28','cc8440','ecb070','fcd8a0'),18); blob(a,ell(x,y-27,25,20)&~ell(x,y-46,7,4),R('b83a74','e060a0','f48cc0','fcc0dc'),12,ol=(140,40,90)); r=np.random.RandomState(2)
    for i in range(16): an=r.uniform(0,6.28); q=r.uniform(.62,.86); u,v=x+25*q*math.cos(an),y-27+20*q*math.sin(an); line(a,[(u,v),(u+3,v+1)],0,((255,240,120),(120,220,240),(255,255,255))[i%3])
    wajah(a,x,y-26,1.,mood,t)
def permen(a,x,y,t,mood='nangis'):
    for q in (-1,1): shape(a,[(x+q*17,y-20),(x+q*33,y-31),(x+q*30,y-20),(x+q*33,y-9)],(120,210,150),OL2)
    blob(a,ell(x,y-20,19,18),R('1e7a54','3cac78','74d4a0','b8f0cc'),13); wajah(a,x,y-20,.85,mood,t)
def tirai(a,k):
    """pintu gulung warung menutup sampai k 0..1"""
    y=int(k*H); m=YY<y; r=(YY-y)%16; c=np.where((r<2)[...,None],(74,84,112),np.where((r<9)[...,None],(142,156,186),(112,124,156))); a[m]=c[m]; a[max(y-6,0):y]=(60,66,92); y>14 and shape(a,rr(160,y-13,200,y-5,3),(220,180,80),OL2); return a
