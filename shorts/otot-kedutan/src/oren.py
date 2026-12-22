"""Tokoh dan tempat episode 11: Oren si kucing, kaki di sofa, saraf dan serat otot, layar USG, ruang ganti, barisan tersangka, dan klinik."""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
for p in ('sit-up-sixpack','jantung-berdebar'): sys.path.insert(0,os.path.join(HERE,'..','..',p,'src'))
from tokoh import *
import perut as PR
P2=rgb
OR=R('8c3c10','bc5a18','e07c28','f49c44','fcbe70','ffe0ac'); PT=R('c4b0a0','e4d6c8','fbf4ea','ffffff'); PINK=(240,140,140)
KL=R('6e3c2c','945238','ba724a','d8946a','eeb78a','fcd6ac'); KK=R('b4bcd0','d4dae8','eef1f8','ffffff'); NVY=R('141a34','202a52','324078','4e62a4')
SOF=R('4c1c34','6c2a48','8e3e5e','b05a78','cc7c94'); MUS=R('8a5a14','b87e20','dca438','f0c464','fae0a0'); TMB=R('4a6e8c','6088a4','78a2ba','94bccc'); KY=R('3a2218','553422','6e4630','8a5c40')
def kepala_oren(a,x,y,s,mood='buru',look=(0,-1),miring=0.,topi=None):
    G=rot((x,y),miring,s); g=lambda u,v:G([(u,v)])[0]
    for q in (-1,1):
        shape(a,G([(q*8,-18),(q*31,-40),(q*31,-6)]),P2(OR[2]),OL2); shape(a,G([(q*14,-19),(q*27,-32),(q*27,-13)]),PINK)
    blob(a,pmask(a,closed(G([(0,-25),(18,-24),(31,-10),(34,4),(27,18),(12,25),(0,26),(-12,25),(-27,18),(-34,4),(-31,-10),(-18,-24)]))),OR,28*s,amb=.12)
    for u in (-8,0,8): line(a,G([(u,-24),(u*.8,-13+abs(u)*.2)]),1 if s>.7 else 0,P2(OR[0]))
    for q in (-1,1): [line(a,G([(q*32,v),(q*24,v+1)]),1 if s>.7 else 0,P2(OR[0])) for v in (0,8)]
    blob(a,ell(*g(-6,12),9*s,7*s)|ell(*g(6,12),9*s,7*s)|ell(*g(0,17),8*s,6*s),PT,8*s,ol=None)
    for q in (-1,1):
        e=g(q*14,-1)
        if mood=='tidur': line(a,G([(q*14-7,0),(q*14,4),(q*14+7,0)]),1 if s>.7 else 0,DK); continue
        disk(a,*e,9*s,9.6*s,(206,232,112),ol=DK); r=(7.2,8.) if mood=='buru' else (3.,5.) if mood=='kaget' else (5.,6.6); k=1.6 if mood=='buru' else 2.6
        disk(a,e[0]+look[0]*k*s,e[1]+look[1]*k*s,r[0]*s,r[1]*s,DK); disk(a,e[0]+(look[0]*k-2.4)*s,e[1]+(look[1]*k-3)*s,1.7*s,1.9*s,(255,255,255))
        if mood=='serius': m=ell(*e,9.6*s,10.2*s)&(YY<e[1]-3*s); a[m]=P2(OR[3]); line(a,[(e[0]-9*s,e[1]-3*s),(e[0]+9*s,e[1]-3*s)],0,DK)
    shape(a,G([(-3.6,6),(3.6,6),(0,10)]),(226,100,112),DK)
    if mood=='kaget': disk(a,*g(0,17),3.4*s,4.2*s,(130,24,50),ol=DK)
    else: line(a,G([(-6,13),(-3,15),(0,11.5),(3,15),(6,13)]),0,DK)
    for q in (-1,1): [line(a,G([(q*13,12+v),(q*33,9+v*2.4)]),0,(255,250,240)) for v in (0,3)]
    if topi=='detektif':
        C=R('4e3420','74502e','9a7044','c09664'); blob(a,pmask(a,closed(G([(-24,-18),(-20,-34),(0,-42),(20,-34),(24,-18),(0,-22)]))),C,14*s); [shape(a,closed(G([(q*14,-20),(q*38,-15),(q*30,-22),(q*18,-26)])),P2(C[1]),OL2) for q in (-1,1)]; line(a,G([(-22,-22),(0,-26),(22,-22)]),1.4*s,P2(C[0])); disk(a,*g(0,-42),3.4*s,3*s,P2(C[3]),ol=OL2)
    if topi=='dokter': line(a,G([(-30,-14),(0,-21),(30,-14)]),2.2*s,(70,78,100),OL2); disk(a,*g(0,-23),8*s,8*s,(216,226,240),ol=OL2); disk(a,*g(0,-23),2.4*s,2.4*s,(120,134,160)); disk(a,*g(-3,-26),1.6*s,1.6*s,(255,255,255))
def oren(a,x,y,s=1.,mood='buru',look=(0,-1),cakar=None,ekor=0.,topi=None,jas=False,miring=0.,pegang=None):
    """duduk menghadap kamera; (x,y) = lantai di bawah badan"""
    O=lambda u,v:(x+u*s,y+v*s); w=9*math.sin(ekor); T=[O(24,-7),O(44,-9),O(52+w*.4,-28),O(46+w,-48)]; tub(a,T,6*s,OR); X=spline(T)
    for q in (.45,.62,.8): i=int(q*(len(X)-1)); disk(a,X[i][0],X[i][1],4.6*s,2.*s,P2(OR[0]))
    disk(a,X[-1][0],X[-1][1],5*s,5*s,P2(PT[2]))
    BD=pmask(a,closed([O(-15,-64),O(15,-64),O(25,-40),O(32,-14),O(27,-1),O(-27,-1),O(-32,-14),O(-25,-40)])); blob(a,BD,OR,26*s,amb=.08)
    for q in (-1,1): [line(a,[O(q*28,v),O(q*19,v+2)],1 if s>.7 else 0,P2(OR[0])) for v in (-34,-25)]
    if jas:
        blob(a,BD&(YY<y-9*s),KK,24*s); shape(a,[O(-7,-62),O(7,-62),O(0,-34)],P2(OR[4]),OL2); line(a,[O(0,-34),O(0,-9)],0,(150,160,184)); [disk(a,*O(4,v),1.3*s,1.3*s,(110,120,150)) for v in (-28,-18)]; line(a,spline([O(-11,-60),O(-14,-44),O(-6,-32),O(1,-40)]),1.1*s,(50,60,84)); disk(a,*O(1,-40),3.2*s,3.2*s,(190,200,216),ol=OL2)
    else: blob(a,ell(*O(0,-34),12*s,17*s),PT,12*s,ol=None)
    F=KK if jas else OR
    for q in (-1,1):
        disk(a,*O(q*21,-4),11*s,5.6*s,P2(OR[3]),ol=OL2)
        if q==1 and cakar is not None: continue
        if q==-1 and pegang is not None: continue
        tub(a,[O(q*9,-38),O(q*9,-6)],5.6*s,F); disk(a,*O(q*9,-4),7*s,4.6*s,P2(PT[2]),ol=OL2)
    kepala_oren(a,*O(0,-82),s,mood,look,miring,topi)
    if cakar is not None:
        p0=O(17,-46); m=((p0[0]+cakar[0])/2+9*s,(p0[1]+cakar[1])/2+5*s); tub(a,[p0,m,cakar],5.8*s,F); disk(a,*cakar,7*s,6.4*s,P2(PT[2]),ol=OL2); [disk(a,cakar[0]+u*s,cakar[1]-3.4*s,1.5*s,1.7*s,PINK) for u in (-3.6,0,3.6)]
    if pegang is not None:
        p0=O(-17,-46); h=pegang[0]; tub(a,[p0,((p0[0]+h[0])/2-7*s,(p0[1]+h[1])/2+6*s),h],5.8*s,F); pegang[1](a,*h); disk(a,*h,6.4*s,6*s,P2(PT[2]),ol=OL2)
def oren_tidur(a,x,y,s,n,mata='tidur'):
    """melingkar tidur; n = fase napas"""
    b=1.4*math.sin(n); O=lambda u,v:(x+u*s,y+v*s); blob(a,pmask(a,closed([O(-34,-2),O(-42,-16),O(-28,-34-b),O(0,-42-b),O(30,-34-b),O(44,-16),O(36,-2)])),OR,26*s,amb=.08); [line(a,spline([O(u,-39-b+abs(u-8)*.25),O(u+3,-29),O(u+1,-20)]),1.3*s,P2(OR[0])) for u in (0,12,24)]
    T=[O(40,-12),O(30,-3),O(6,-4),O(-12,-5)]; tub(a,T,6*s,OR); disk(a,*O(-13,-5),5*s,4.6*s,P2(PT[2])); kepala_oren(a,*O(-24,-24+b*.5),.82*s,mata,(0,-1),-.12)
def zzz(a,x,y,t):
    for i in range(3): q=(t*.45+i/3.)%1; q>.06 and huruf(a,x+10*q+5*math.sin(q*7),y-54*q,'Z',8 if q<.5 else 16,(255,250,236),(40,60,90))
# ---------------------------------------------------------------- ruang tengah
KX,KYY=224,318                                                          # pusat kedutan di betis
@lru_cache(None)
def dasar_ruang():
    a=np.zeros((H,W,3),np.uint8); a[:]=TMB[np.clip(np.round(2.7-np.hypot((XX-70)/250.,(YY-210)/330.)*2.1+bayer(XX,YY)*.8),0,3).astype(int)]
    for x in range(-10,W,40): a[150:404,max(x,0):max(x,0)+1]=(84,122,146)
    a[404:412]=(210,226,232); a[412:414]=(60,90,112)
    m=YY>=414; a[m]=P2(KY[2]); [a.__setitem__((slice(y,y+1),slice(None)),P2(KY[1])) for y in (424,440,458)]
    disk(a,190,446,150,17,(206,150,92)); disk(a,190,446,132,13,(226,176,116)); disk(a,190,446,112,9.6,(206,150,92))
    blob(a,pmask(a,rr(228,160,292,206,3)),R('5c3422','845032','ac7448','cc9864'),4); a[166:201,234:287]=(238,226,204); shape(a,[(236,200),(252,178),(262,190),(272,174),(286,200)],(120,164,150)); disk(a,276,172,3.4,3.4,(240,150,90))   # lukisan
    tub(a,[(26,404),(26,236)],2,R('2a2030','3c3044','54465c')); shape(a,[(8,238),(44,238),(36,202),(16,202)],(252,224,150),OL2); tint(a,(np.abs(XX-26)<(YY-238)*.42+18)&(YY>=239)&(YY<414),(255,232,160),.16)
    d=YY>=462; k=np.clip((YY-462)/20.,0,1)+bayer(XX,YY)*.5; a[d&(k>.3)]=(34,20,26); a[YY>=486]=(28,17,23); return a
def sofa_kaki(a,b=0.,sentak=0.,gel=0.):
    """kaki kanan selonjoran dari sofa ke puf; b = tinggi kedutan, sentak = kaki terangkat"""
    blob(a,pmask(a,rr(24,286,140,444,12)),MUS,22); [disk(a,x,322,3.4,3.4,P2(MUS[0])) for x in (54,82,110)]; [line(a,spline([(x,326),(x+(82-x)*.1,372),(x,436)]),0,P2(MUS[1])) for x in (54,82,110)]
    blob(a,pmask(a,rr(292,306,420,446,14)),SOF,24); blob(a,pmask(a,rr(300,286,420,330,12)),SOF,16); a[438:446,304:312]=P2(KY[0])
    e=-sentak; F=[(118,244+e),(104,232+e),(95,212+e),(86,196+e),(71,189+e),(57,195+e),(54,212+e),(57,240+e),(62,268+e),(73,284+e),(96,288+e),(120,283+e)]
    P=[(372,196),(312,202),(284,206),(240,221),(180,235),(118,244+e),(114,264+e),(120,282+e),(150,287+e*.6),(180,297+e*.3),(204,312),(KX,319),(250,315),(274,301),(300,294),(372,304)]
    m=pmask(a,closed(P,min(.7,.7)))
    if b>.3: m|=ell(KX+gel,KYY-5,30,6+b*.85)
    blob(a,m,KL,40,amb=.1); line(a,spline([(296,216),(286,226),(288,240)]),1,P2(KL[1])); line(a,spline([(304,214),(312,226),(306,242)]),0,P2(KL[1])); b>2 and [line(a,spline([(KX-w,KYY-6-v),(KX-w*.4,KYY-11-v),(KX+w*.4,KYY-11-v),(KX+w,KYY-6-v)]),0,P2(KL[c])) for w,v,c in ((24,0,2),(18,-6,4))]
    r=np.random.RandomState(6)
    for i in range(16): x=r.randint(140,262); y=r.randint(248,290); line(a,[(x,y),(x-3,y+3)],0,P2(KL[1]))
    S=pmask(a,closed(F)); blob(a,S,KK,24); 
    for u in (0,9): line(a,[(104+u,235+e+u*.6),(103+u,284+e)],2,(240,122,60))
    line(a,spline([(66,262+e),(80,268+e),(92,262+e)]),0,(170,180,204)); line(a,spline([(60,214+e),(72,218+e),(86,214+e)]),0,(170,180,204))
    blob(a,pmask(a,closed([(372,188),(322,192),(306,198),(302,250),(306,300),(330,306),(372,312)],.6)),NVY,26); line(a,spline([(311,199),(307,250),(311,300)]),1.4,(240,122,60))
def garis_kedut(a,b,x=KX,y=KYY+10):
    if b>6:
        for q in (-1,1): line(a,[(x+q*30,y-4),(x+q*38,y+2)],1,(255,240,170)); line(a,[(x+q*34,y-16),(x+q*44,y-15)],1,(255,240,170))
# ---------------------------------------------------------------- saraf dan serat otot
SR=R('0c2630','123844','1a4e5a','24646e'); MS=R('7a2440','a23a50','c85a62','e48478','f8b49c'); KN=R('9c6a10','d09a20','f4c84c','ffe890','fffad0')
UJ=((96,1),(180,2),(262,3))                                             # x ujung saraf, nomor serat
def serat_y(i): return 326+i*28
PSN=[[(180,212),(172,236),(190,256),(180,280)]]+[[(180,280),((180+x)/2,290+i*5),(x,serat_y(i)-12)] for x,i in UJ]
@lru_cache(None)
def dasar_saraf():
    a=np.zeros((H,W,3),np.uint8); a[:]=SR[np.clip(np.round(3-np.hypot((XX-180)/230.,(YY-250)/260.)*2.4+bayer(XX,YY)*.8),0,3).astype(int)]
    r=np.random.RandomState(9)
    for i in range(26): x,y,q=r.randint(0,W),r.randint(130,310),r.randint(2,6); disk(a,x,y,q,q,P2(SR[2])); disk(a,x-1,y-1,max(q-2,1),max(q-2,1),P2(SR[3]))
    return a
def saraf(a,t,tarik,nyala,otk,tidur=0.,us=(),letup=0.):
    """tarik: kontraksi serat 0..1; nyala: cahaya saraf; otk: otak menyala; us: posisi pulsa (jalur, u); letup: percikan di percabangan"""
    for i in range(5):
        y=serat_y(i); k=tarik if 1<=i<=3 else 0.; h=11+3.4*k; m=(np.abs(YY-y)<h)&(XX>=0); v=np.clip(np.round((1-np.abs(YY-y+3)/h)*3.2+bayer(XX,YY)*.7),0,4).astype(int); a[m]=MS[v][m]; per=18-6*k; ph=np.mod(XX-180+9,per); a[m&(ph<2.4)]=P2(MS[0]); a[m&(np.abs(ph-per/2)<1.2)&(np.abs(YY-y)<h-3)]=P2(MS[4]) if k>.2 else P2(MS[3]); a[(np.abs(YY-y)>=h)&(np.abs(YY-y)<h+1.5)]=OL2
        if k>.1: tint(a,m,(255,230,140),.24*k)
    tint(a,YY>=468,(10,22,30),.86); a[YY>=478]=(12,26,34)
    for j,P in enumerate(PSN): tub(a,P,3.6 if j==0 else 2.6,KN)
    for q in (.16,.42,.68,.92): X=spline(PSN[0]); p=X[int(q*(len(X)-1))]; blob(a,ell(p[0],p[1],7.6,6.4),R('7898a4','a8c4cc','d4e6ea','ffffff'),6)
    for x,i in UJ: blob(a,ell(x,serat_y(i)-10,12,5),KN,5); nyala>.1 and tint(a,ell(x,serat_y(i)-10,17,9),(255,250,190),.6*nyala)
    for j,u in us: pulsa(a,PSN[j],[u],(255,255,214),3.2)
    if letup>.05:
        for q in range(8): an=q*math.pi/4+.3; r0,r1=6,9+13*letup; line(a,[(180+r0*math.cos(an),278+r0*math.sin(an)),(180+r1*math.cos(an),278+r1*math.sin(an))],1,(255,236,120)); 
        disk(a,180,278,5+4*letup,5+4*letup,(255,255,220))
    otak(a,180,176,1.05,otk)
    for q in (-1,1):
        if tidur>.5: line(a,[(180+q*13-6,176),(180+q*13,180),(180+q*13+6,176)],1,DK)
        else: disk(a,180+q*13,175,5.4,6.4,(255,255,255),ol=DK); disk(a,180+q*13,177,2.8,3.4,DK)
    if tidur>.5: disk(a,180,188,2.6,2.2+.8*math.sin(t*3),(120,26,54),ol=DK)
    else: line(a,[(175,187),(180,190),(185,187)],1,DK)
    if tidur>0: d=(1-tidur)*-210; C=R('24387c','3654a8','5478cc','84a4e8'); blob(a,pmask(a,closed([(146+d,160),(180+d,138),(214+d,160),(180+d,152)])),C,10); tub(a,[(196+d,146),(222+d,146),(234+d,166)],7,C); disk(a,235+d,172,6,6,(255,250,236),ol=OL2); tub(a,[(147+d,161),(180+d,150),(213+d,161)],3.6,KK)
# ---------------------------------------------------------------- layar USG
US=np.array([(6,10,20),(16,24,40),(34,48,68),(62,82,104),(104,128,148),(158,182,196),(224,238,244)],np.uint8)
UX0,UX1,UY0,UY1=48,312,156,326
@lru_cache(None)
def tekstur_usg():
    r=np.random.RandomState(12); h,w=UY1-UY0,UX1-UX0; y,x=np.mgrid[0:h,0:w]; n=r.rand(h,w); from scipy.ndimage import gaussian_filter as G
    g=G(n,(.8,2.2)); g=(g-g.min())/np.ptp(g); s=np.zeros((h,w))
    for i in range(130): x0,y0=r.randint(-20,w),r.randint(34,128); L=r.randint(16,52); xs=np.arange(L)+x0; ys=(y0+np.arange(L)*.16*(1 if y0>78 else -.7)).astype(int); k=(xs>=0)&(xs<w)&(ys>=0)&(ys<h); s[ys[k],xs[k]]=r.uniform(.5,1)
    v=.17+.2*g+.5*G(s,.6); v[y<9]=.72+.2*g[y<9]; q=(y>=9)&(y<24); v[q]=.12+.18*g[q]
    for yy,b in ((25,.9),(77,.8)): L=yy+3*np.sin(x/37.+yy); v=np.where(np.abs(y-L)<1.6,b,v)
    bn=136+((x-140)/60.)**2*3; v=np.where(np.abs(y-bn)<2.6,.98,np.where(y>bn+2.6,.05+.07*g,v)); return v
def layar_usg(a,t,dn,scan):
    """dn: daftar (x,y,kuat) kedutan yang menggeser tekstur"""
    v=tekstur_usg(); h,w=v.shape; y,x=np.mgrid[0:h,0:w]; dy=np.zeros((h,w)); gl=np.zeros((h,w))
    for cx,cy,k in dn: g=np.exp(-((x-cx)/30.)**2-((y-cy)/15.)**2); dy+=9*k*g; gl+=k*g
    q=v[np.clip((y+dy).astype(int),0,h-1),x]+.3*gl+.05*np.sin(y*.9+t*30)*.3; i=np.clip(np.round(q*6+bayer(x,y)*.5),0,6).astype(int); a[UY0:UY1,UX0:UX1]=US[i]
    m=np.zeros((H,W),bool); m[UY0:UY1,UX0:UX1]=gl>.35; tint(a,m,(255,220,110),.3)
@lru_cache(None)
def dasar_usg():
    a=np.zeros((H,W,3),np.uint8); B=R('1c2c40','26394f','314a62','3e5c76'); a[:]=B[np.clip(np.round(2.6-np.hypot((XX-180)/260.,(YY-240)/300.)*2.2+bayer(XX,YY)*.8),0,3).astype(int)]
    shape(a,[(166,352),(194,352),(204,400),(156,400)],(70,84,108),OL2); blob(a,pmask(a,rr(34,142,326,356,12)),R('8c98b0','b4bed2','d6deea','f4f7fb'),12); shape(a,rr(44,152,316,330,5),(6,10,20),OL2)
    for i,c in enumerate(((90,210,150),(240,190,80),(236,110,100))): disk(a,62+i*15,343,4,4,c,ol=OL2)
    for i in range(4): shape(a,rr(214+i*24,338,232+i*24,349,2),(120,132,156),OL2)
    blob(a,pmask(a,rr(-20,424,380,474,6)),R('2c6a70','3c8a8c','58acaa','84ccc4'),14); d=YY>=462; k=np.clip((YY-462)/18.,0,1)+bayer(XX,YY)*.5; a[d&(k>.3)]=(18,26,40); a[YY>=484]=(15,22,34); return a
def paha_probe(a,t,b,dx=0.):
    m=pmask(a,closed([(-20,396),(40,392),(120,390),(190,392),(250,400),(300,408),(380,410),(380,456),(300,452),(200,452),(100,452),(-20,450)],.6)); b>.2 and m.__ior__(ell(250,398,26,6+b)); blob(a,m,KL,36,amb=.1); blob(a,pmask(a,closed([(-30,388),(40,386),(78,388),(82,420),(78,456),(-30,458)],.6)),NVY,24); line(a,spline([(76,389),(80,420),(76,455)]),1.4,(240,122,60))
    x=168+dx; tint(a,ell(x,391,34,4),(170,226,240),.7); shape(a,rr(x-20,374,x+20,392,4),(236,240,246),OL2); shape(a,[(x-14,376),(x+14,376),(x+10,346),(x-10,346)],(206,214,228),OL2); tub(a,[(x+6,346),(x+30,330),(x+70,346),(W+20,338)],2.4,R('20283a','323c54','4c587a'))
    G=R('2c62a0','3c80c4','60a4e0','98ccf4'); tub(a,[(W+30,392),(x+84,372),(x+34,368)],17,G); [tub(a,[(x+26,356+i*8),(x-8,358+i*8)],4.6,G) for i in range(4)]
# ---------------------------------------------------------------- ruang ganti
@lru_cache(None)
def ruang_ganti():
    a=np.zeros((H,W,3),np.uint8); a[:]=(222,206,188); L=R('8a4a30','b4683c','d88c50','f0b078')
    for i in range(7): x=-6+i*54; blob(a,pmask(a,rr(x,250,x+51,420,3)),L,7); [a.__setitem__((slice(y,y+2),slice(max(x+14,0),x+37)),P2(L[0])) for y in (262,268,274)]; shape(a,rr(x+40,322,x+45,338,1),(240,232,214),OL2)
    a[244:250]=P2(L[1]); a[420:]=(120,128,140); [a.__setitem__((slice(y,y+1),slice(None)),(100,108,122)) for y in (432,450)]
    blob(a,pmask(a,rr(14,404,334,416,3)),R('5c3422','845032','b07c4c','d4a46c'),6); [blob(a,pmask(a,rr(x,416,x+9,446,1)),R('4a5064','6c748c','98a0b8'),4) for x in (30,172,310)]
    d=YY>=462; k=np.clip((YY-462)/18.,0,1)+bayer(XX,YY)*.5; tint(a,d,(26,24,34),.5); a[d&(k>.3)]=(32,28,40); a[YY>=484]=(26,23,34); return a
def orang(a,x,y,p,z,sg,nv,hb,sk=None):
    o=(PR.SG,PR.NV,PR.HB,PR.SK); PR.SG,PR.NV,PR.HB=sg,nv,hb
    if sk is not None: PR.SK=sk
    try: PR.mini(a,x,y,p,z)
    finally: PR.SG,PR.NV,PR.HB,PR.SK=o
def kilat(a,x,y,s,col=(255,226,90)): shape(a,[(x+3*s,y-13*s),(x-8*s,y+2*s),(x-1*s,y+2*s),(x-4*s,y+13*s),(x+8*s,y-3*s),(x+1*s,y-3*s)],col,(120,70,20))
def bola_tangan(a,x,y,r): blob(a,ell(x,y,r,r),R('1c4a9c','2c6cd0','5c98ec','a4c8fa'),r); line(a,spline([(x-r*.8,y-r*.4),(x,y-r*.1),(x+r*.8,y-r*.5)]),0,(250,246,236)); line(a,spline([(x-r*.2,y-r*.9),(x-r*.05,y),(x-r*.3,y+r*.9)]),0,(250,246,236))
# ---------------------------------------------------------------- barisan tersangka
@lru_cache(None)
def dasar_baris():
    a=np.zeros((H,W,3),np.uint8); a[:]=(196,186,168)
    for i,y in enumerate(range(150,420,30)): a[y:y+1]=(120,108,104); huruf(a,14,y-6,str(180-i*10),8,(120,108,104))
    a[414:420]=(90,80,84); a[420:]=(74,66,76); shape(a,[(-10,470),(-10,434),(370,434),(370,470)],(96,86,96)); a[434:436]=(130,118,126)
    d=YY>=462; k=np.clip((YY-462)/18.,0,1)+bayer(XX,YY)*.5; a[d&(k>.3)]=(24,20,30); a[YY>=484]=(20,17,26); return a
def sorot(a,xs,al=.5):
    m=np.zeros((H,W),bool)
    for x,w in xs: m|=(np.abs(XX-x)<w*.35+(YY-60)*w*.0021)&(YY<438)|ell(x,436,w*1.16,10)
    q=np.kron(m[::2,::2],np.ones((2,2),bool)); tint(a,~q,(12,10,28),al); tint(a,q&(YY<440),(255,244,200),.12)
def muka2(a,x,y,s,m,look=0.):
    for q in (-1,1):
        disk(a,x+q*8*s,y,4.6*s,5.2*s,(255,255,255),ol=DK); disk(a,x+q*8*s+look*2*s,y+.8*s,2.2*s,2.8*s,DK)
        if m=='takut': line(a,[(x+q*4*s,y-9*s),(x+q*12*s,y-6*s)],0,DK)
    if m=='takut': line(a,[(x-5*s,y+10*s),(x-2*s,y+8*s),(x+1*s,y+10*s),(x+4*s,y+8*s)],0,DK)
    elif m=='nyengir': shape(a,closed([(x-6*s,y+8*s),(x+6*s,y+8*s),(x+3*s,y+13*s),(x-3*s,y+13*s)]),(255,255,255),DK)
    else: line(a,[(x-4*s,y+9*s),(x+4*s,y+9*s)],0,DK)
def tersangka(a,jn,x,y,m='datar',t=0.,look=0.):
    if jn=='latihan':                                                     # kettlebell
        K=R('16182a','282c46','424868','6a7296','a0a8c8'); tub(a,[(x-17,y-46),(x-15,y-78),(x+15,y-78),(x+17,y-46)],6.4,K); blob(a,ell(x,y-29,33,30)&(YY<y),K,28); shape(a,rr(x-14,y-14,x+14,y-3,2),(232,72,72),OL2); huruf(a,x+1,y-8,'24',8,(255,255,255)); muka2(a,x,y-37,1.05,m,look); shape(a,rr(x-22,y-3,x+22,y+1,1),P2(K[1]),OL2)
    elif jn=='garam':                                                     # tempat garam
        blob(a,pmask(a,closed([(x-24,y),(x-20,y-52),(x+20,y-52),(x+24,y)],.5)),R('9cb4c4','c4d8e2','e4f0f4','ffffff'),18); shape(a,[(x-21,y-3),(x-19,y-16),(x+19,y-16),(x+21,y-3)],(255,255,255),(170,186,200)); blob(a,pmask(a,closed([(x-20,y-52),(x-18,y-66),(x,y-76),(x+18,y-66),(x+20,y-52)],.6)),LOG,12); [disk(a,x+u,y-67+abs(u)*.3,1.3,1.3,DK) for u in (-7,0,7)]; muka2(a,x,y-38,1.,m,look)
    else:                                                                 # kopi
        blob(a,pmask(a,[(x-22,y-58),(x+22,y-58),(x+17,y),(x-17,y)]),R('d8c8b4','efe4d4','fdf8ee','ffffff'),16); shape(a,[(x-20.6,y-42),(x+20.6,y-42),(x+18.2,y-14),(x-18.2,y-14)],(150,90,56),OL2); shape(a,rr(x-25,y-66,x+25,y-57,3),(92,54,38),OL2); muka2(a,x,y-34,.95,m,look)
        for i in (-1,0,1): line(a,spline([(x+i*9+3*math.sin(t*3+i+j*.9),y-70-j*6) for j in range(4)]),0,(255,255,255))
def lup(r=15,q=-1):
    def g(a,x,y): c=(x+q*r*.95,y-r*1.3); tub(a,[(x,y+2),(c[0]-q*r*.6,c[1]+r*.8)],2.6,R('4e3420','74502e','a87848')); m=ell(*c,r,r); tint(a,m,(206,236,250),.42); a[ell(*c,r+2,r+2)&~ell(*c,r-1,r-1)]=(70,60,80); line(a,spline([(c[0]-r*.6,c[1]),(c[0]-r*.4,c[1]-r*.5),(c[0],c[1]-r*.65)]),1,(255,255,255))
    return g
def cap(a,x,y,s1,s2,col,k):
    """stempel miring; k 0..1 = baru jatuh sampai menempel"""
    if k<=0: return
    b=np.zeros((H,W,3),np.uint8); w=max(len(s1),len(s2 or ''))*8+12; h=26 if s2 else 17; shape(b,rr(180-w/2,300-h/2,180+w/2,300+h/2,3),(255,250,240)); q=rr(180-w/2,300-h/2,180+w/2,300+h/2,3); line(b,q+[q[0]],1,col); huruf(b,181,300-(5 if s2 else 0)+1,s1,8,col); s2 and huruf(b,181,306,s2,8,col)
    im=Image.fromarray(b).rotate(8,Image.NEAREST,center=(180,300)); z=lerp(2.,1.,min(k*1.2,1)); b=kam(np.asarray(im),z,(180,300),(x,y)); m=b.any(2); a[m]=b[m]
# ---------------------------------------------------------------- klinik
@lru_cache(None)
def dasar_klinik():
    a=np.zeros((H,W,3),np.uint8); B=R('9ccabc','b4dccc','cceadc','e0f4ea'); a[:]=B[np.clip(np.round(3-YY/190.+bayer(XX,YY)*.8),0,3).astype(int)]
    m=(YY>=396)&(YY<430); a[m]=(110,176,160); a[394:396]=(80,140,128); a[430:]=(214,222,220)
    for x in range(-20,W,46): line(a,[(x,470),(x+16,430)],0,(180,194,194))
    disk(a,62,442,46,7,(180,196,194)); d=YY>=462; k=np.clip((YY-462)/18.,0,1)+bayer(XX,YY)*.5; a[d&(k>.3)]=(24,40,40); a[YY>=484]=(19,34,34)
    shape(a,rr(120,146,334,416,3),(255,252,244),OL2); a[146:152,120:335]=(70,120,140); a[410:417,120:335]=(70,120,140); line(a,[(227,146),(227,136)],0,DK); return a
def ikon(a,j,x,y,t):
    if j==0:                                                              # barbel melorot
        d=4+3*math.sin(t*5); line(a,[(x-22,y-6+d),(x+22,y+2+d)],1.4,(90,96,116),OL2); [shape(a,rr(x+u-4,y-16+d+(u+22)*.18,x+u+4,y+6+d+(u+22)*.18,2),(224,88,80),OL2) for u in (-19,19)]; shape(a,[(x-7,y+16),(x+7,y+16),(x,y+24)],(200,60,60))
    elif j==1:                                                            # dua kaki, satu mengecil
        for u,w in ((-13,11),(13,6)): blob(a,pmask(a,closed([(x+u-w*.7,y-24),(x+u+w*.7,y-24),(x+u+w,y-8),(x+u+w*.45,y+14),(x+u-w*.45,y+14),(x+u-w,y-8)])),KL,8); shape(a,rr(x+u-w*.5,y+13,x+u+w*.5+6,y+21,2),(250,250,250),OL2)
    else:                                                                 # kalender penuh silang
        shape(a,rr(x-22,y-22,x+22,y+22,3),(255,255,255),OL2); a[int(y-22):int(y-13),int(x-21):int(x+22)]=(224,88,80); n=int((t*4)%10)+3
        for i in range(12):
            u,v=x-15+(i%4)*10,y-6+(i//4)*9
            if i<n: line(a,[(u-3,v-3),(u+3,v+3)],0,(200,60,60)); line(a,[(u+3,v-3),(u-3,v+3)],0,(200,60,60))
            else: disk(a,u,v,1.2,1.2,(170,176,190))
def tongkat(tx,ty):
    def g(a,x,y): line(a,[(x-2,y+6),(tx,ty)],1.4,(120,80,50),OL2); disk(a,tx,ty,2.6,2.6,(224,88,80),ol=OL2)
    return g
