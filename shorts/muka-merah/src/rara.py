"""Tokoh dan tempat episode 9: Rara di layar kamera selfie, tomat, pabrik otot, jalan tol darah, peta aliran darah, dan ponsel."""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','..','jantung-berdebar','src'))
from tokoh import *
P2=rgb
S1=R('8e4a3c','c07a5c','e6a67c','f6c49c','ffdcba','fff0da'); S2=R('5c2e22','804630','a86440','c6825a','dea27a','f2c8a0'); S3=R('2e1816','4a2820','66402e','825640','a07452','c09a74')
H1=R('2c1420','4a2430','6c3844','8e5458'); H2=R('14101c','221c2e','342c44','4c4460')
KA=R('0e4a54','16707a','26989a','58c0b4','a0e4d0'); KB=R('5a2050','84306c','b04a88','d47aa8','f0b0cc'); KC=R('5a3a10','8c5c18','c08a28','e8b84c','ffe08c')
MRH=(228,44,40)
def lunak(x,y,rx,ry,k=.5):                                               # bercak lembut berbintik
    d=((XX-x)/rx)**2+((YY-y)/ry)**2; return (1-d+bayer(XX,YY)*k)>.22
def muka(a,x,y,z=1.,S=S1,RB=H1,gaya='kuncir',merah=0.,mood='ngos',look=0.,kedip=False,ay=0.,ikat=KA):
    """kepala tampak depan. merah 0..1. Kembali: mask buat peta aliran darah"""
    O=lambda u,v:(x+z*u,y+z*v); P=lambda L:[O(*p) for p in L]; E=lambda u,v,rx,ry: ell(*O(u,v),rx*z,ry*z); M={}
    if gaya=='kuncir':
        tub(a,P([(18,-40),(48,-50+ay),(66,-26+ay*1.6),(62,8+ay*2.4),(70,26+ay*3)]),11*z,RB); blob(a,E(0,-12,44,42),RB,30*z)
    if gaya=='hijab':
        blob(a,pmask(a,closed(P([(0,-60),(34,-53),(52,-22),(52,18),(47,50),(60,78),(40,96),(0,102),(-40,96),(-60,78),(-47,50),(-52,18),(-52,-22),(-34,-53)]))),ikat,34*z)
    else:
        for q in (-1,1):
            e=E(q*41,2,8,12); blob(a,e,S,8*z); line(a,P([(q*42,-3),(q*44,2),(q*41,7)]),0,P2(S[1])); merah>.05 and tint(a,e,MRH,.5*merah)
    T=pmask(a,closed(P([(0,-44),(25,-40),(38,-18),(38,8),(30,28),(13,43),(0,46),(-13,43),(-30,28),(-38,8),(-38,-18),(-25,-40)]))); blob(a,T,S,34*z,amb=.12); M['muka']=T
    if merah>.03:
        tint(a,T,(240,76,56),.36*merah)
        for u,v,rx,ry,k in ((-22,15,18,14,.62),(22,15,18,14,.62),(0,7,10,9,.5),(0,-22,30,12,.42),(0,36,14,8,.3)): tint(a,lunak(*O(u,v),rx*z,ry*z)&T,MRH,k*merah)
        if z>1.5: [line(a,P([(q*(17+i*5),19),(q*(19+i*5),13)]),0,(170,24,30)) for q in (-1,1) for i in range(3)]
    if gaya=='kuncir':
        h=pmask(a,closed(P([(0,-52),(28,-46),(43,-22),(42,2),(36,-8),(31,-25),(12,-32),(-6,-33),(-24,-27),(-34,-12),(-41,4),(-43,-22),(-28,-46)]))); blob(a,h,RB,12*z)
        for u in (-20,-8,6,18): line(a,P([(u*.6,-50),(u,-40),(u*1.25,-33)]),0,P2(RB[3]))
        b=pmask(a,closed(P([(-41,-26),(-22,-38),(0,-41),(22,-38),(41,-26),(42,-17),(22,-29),(0,-32),(-22,-29),(-42,-17)]))); blob(a,b,ikat,6*z)
        tub(a,P([(-34,-10),(-39,4),(-36,18)]),2.2*z,RB); tub(a,P([(34,-10),(40,6),(36,20)]),2.2*z,RB)
    elif gaya=='cepak':
        h=pmask(a,closed(P([(0,-54),(26,-49),(41,-28),(41,-8),(35,-14),(31,-28),(16,-33),(0,-31),(-16,-33),(-31,-28),(-35,-14),(-41,-8),(-41,-28),(-26,-49)]))); blob(a,h,RB,12*z)
        for u,v in ((-24,-42),(-10,-47),(6,-48),(20,-44),(30,-34),(-33,-32),(-2,-39),(14,-38)): line(a,P([(u-3,v+1),(u,v-2),(u+3,v+1)]),0,P2(RB[3]))
    elif gaya=='hijab':
        m=E(0,0,60,70)&~pmask(a,closed(P([(0,-36),(24,-32),(35,-12),(35,10),(27,28),(12,42),(0,45),(-12,42),(-27,28),(-35,10),(-35,-12),(-24,-32)])))&T; a[m]=P2(ikat[3])
        line(a,closed(P([(0,-36),(24,-32),(35,-12),(35,10),(27,28),(12,42),(0,45),(-12,42),(-27,28),(-35,10),(-35,-12),(-24,-32)])),0,P2(ikat[0])); line(a,P([(-30,58),(-6,72),(26,80)]),1,P2(ikat[1])); line(a,P([(34,56),(16,74),(-14,88)]),1,P2(ikat[1]))
    M['rambut']=~T
    for q in (-1,1):
        ex,ey=O(q*16,1); r=z
        if kedip or mood=='lega': line(a,P([(q*16-8,2 if mood!='lega' else 3),(q*16,5 if mood!='lega' else -3),(q*16+8,2 if mood!='lega' else 3)]),1 if z>1.2 else 0,DK)
        else:
            disk(a,ex,ey,8.6*r,10*r,(255,253,250),ol=DK); disk(a,ex+look*2.4*r,ey+1*r,5*r,6.6*r,(74,40,36)); disk(a,ex+look*2.4*r,ey+1.6*r,3*r,4.2*r,DK); disk(a,ex+look*2.4*r+1.8*r,ey-2*r,1.6*r,1.8*r,(255,255,255))
            line(a,P([(q*16-9,-5),(q*16,-10),(q*16+9,-5)]),1 if z>1.2 else 0,DK); gaya!='cepak' and line(a,P([(q*24,-6),(q*28,-9)]),1 if z>1.2 else 0,DK)
        bv={'ngos':((-9,-17),(0,-20),(9,-17)),'kaget':((-9,-21),(0,-25),(9,-21)),'lega':((-9,-14),(0,-17),(9,-14)),'bingung':((-9*q,-20),(0,-20),(9*q,-14))}[mood]; line(a,P([(q*16+u,v) for u,v in bv]),1.4*z*.7,P2(RB[1]))
    line(a,P([(-3,10),(0,13),(4,10)]),1 if z>1.2 else 0,P2(S[1]) if merah<.5 else (176,40,40))
    B=E(0,27,10,8) if mood in('ngos','kaget') else E(0,27,11,5); M['bibir']=E(0,27,12,9.6)
    if mood in('ngos','kaget'):
        o=1+.18*ay; disk(a,*O(0,27),10*z,8*z*o,(190,70,84),ol=DK); disk(a,*O(0,27),7.6*z,5.6*z*o,(96,20,40)); disk(a,*O(0,30),5*z,3*z,(240,120,124)); shape(a,P([(-5,21.6),(5,21.6),(4,23.6),(-4,23.6)]),(255,252,244))
    elif mood=='lega': shape(a,closed(P([(-11,23),(0,26),(11,23),(6,33),(-6,33)])),(255,250,244),DK)
    else: line(a,P([(-9,28),(-4,25),(1,29),(6,25),(10,28)]),1 if z>1.2 else 0,DK)
    return M
def bahu(a,x,y,z=1.,S=S1,K=KA,hijab=False):
    O=lambda u,v:(x+z*u,y+z*v); P=lambda L:[O(*p) for p in L]
    blob(a,pmask(a,closed(P([(-18,56),(18,56),(50,66),(68,92),(76,170),(-76,170),(-68,92),(-50,66)]))),K,26*z)
    if not hijab: tub(a,P([(0,34),(0,60)]),13*z,S); disk(a,*O(0,59),18*z,8*z,P2(S[3]),ol=OL2); tub(a,P([(0,42),(0,56)]),11*z,S); tint(a,ell(*O(0,47),15*z,8*z),P2(S[0]),.35); line(a,P([(-19,57),(-11,65),(0,68),(11,65),(19,57)]),2*z*.8,P2(K[4]))
def tetes(a,x,y,r):
    shape(a,closed([(x,y-r*1.9),(x+r*.8,y-r*.2),(x+r*.75,y+r*.7),(x,y+r*1.1),(x-r*.75,y+r*.7),(x-r*.8,y-r*.2)]),(150,214,244),(52,104,150)); r>2.4 and disk(a,x-r*.25,y+r*.2,r*.25,r*.4,(236,250,255))
def uap(a,x,y,t,n=3,h=60,s=1.):
    """uap panas keluar dari kepala"""
    for i in range(n):
        q=(t*.8+i/n)%1; u=x+(i-(n-1)/2)*34*s+5*math.sin(q*7+i*2); r=(5+9*q)*s; v=y-h*q
        for du,dv,k in ((0,0,1),(-.7,.3,.7),(.7,.35,.72)): m=ell(u+du*r,v+dv*r,r*k,r*k*.9)&((bayer(XX,YY)+.5)<1.1*(1-q)); tint(a,m,(255,250,244),.75)
# ---------------------------------------------------------------- 1. taman dan layar kamera
@lru_cache(None)
def taman(gelap=0):
    a=np.zeros((H,W,3),np.uint8); L=R('f2937a','f8b08a','fccba0','fee4bc'); a[:]=L[np.clip(np.round(YY/300.*3.2+bayer(XX,YY)*.9),0,3).astype(int)]
    disk(a,292,196,30,30,(255,244,214)); 
    r=np.random.RandomState(6)
    for c,y0,h in (((222,134,128),300,34),((176,96,112),330,30)):
        for x in range(-10,W+30,24): b=r.randint(h-10,h+8); m=ell(x,y0,20,b)|((YY>y0)&(np.abs(XX-x)<20)); a[m]=c
    for x,w in ((36,9),(330,11)):
        blob(a,pmask(a,[(x-w,520),(x-w*.6,270),(x+w*.6,270),(x+w,520)]),R('4a2434','6c3844','8e5050'),8)
        for u,v,k in ((-22,-34,26),(20,-42,28),(0,-70,28),(-30,-6,18),(30,-8,20)): blob(a,ell(x+u,270+v,k,k*.86),R('2c5a58','3e7a6c','5c9a7e','8abc92'),20,ol=(32,52,60))
    m=YY>=400; a[m]=R('b4584c','c86c58','d88468')[np.clip(np.round((YY-400)/40.+bayer(XX,YY)*.7),0,2).astype(int)][m]; a[398:401]=(250,220,196)
    for x0,x1 in ((60,-60),(180,180),(300,420)): line(a,[(x0,402),(x1,520)],1,(250,226,206))
    return a
def tomat(a,x,y,r,t,merah=1.,ngos=True):
    """tomat ikut-ikutan ngos-ngosan"""
    b=math.sin(t*9)*.03; blob(a,closed_mask(a,x,y,r,b),R('7a1420','ac2024','d8342c','f0583c','ff8c64','ffc0a0'),r*.8,ol=(74,10,24)); disk(a,x-r*.42,y-r*.42,r*.2,r*.13,(255,220,200))
    for i in range(6): an=-math.pi/2+(i-2.5)*.62; shape(a,[(x-3,y-r*.74),(x+math.cos(an)*r*.72,y-r*.78+math.sin(an)*r*.34+abs(i-2.5)*2.4),(x+4,y-r*.7)],(70,140,72),(24,64,48))
    tub(a,[(x,y-r*.76),(x+3,y-r*1.06)],3,R('2c6440','468a50','70b064'))
    for q in (-1,1): disk(a,x+q*r*.32,y-r*.02,r*.13,r*.17,(255,253,248),ol=(60,10,24)); disk(a,x+q*r*.32,y+r*.01,r*.07,r*.1,DK); line(a,[(x+q*r*.32-5,y-r*.3),(x+q*r*.32+5,y-r*.3)],0,(90,14,28))
    disk(a,x,y+r*.36,r*.17,r*.13*(1+2*b),(90,14,30),ol=(60,10,24)); disk(a,x,y+r*.42,r*.09,r*.05,(250,150,140))
def closed_mask(a,x,y,r,b): return pmask(a,closed([(x,y-r*.8),(x+r*.55,y-r*.92),(x+r*(1+b),y-r*.3),(x+r*(.96+b),y+r*.38),(x+r*.55,y+r*.86),(x,y+r*.94),(x-r*.55,y+r*.86),(x-r*(.96+b),y+r*.38),(x-r*(1+b),y-r*.3),(x-r*.55,y-r*.92)]))
def bilah(a,t,rekam=False):
    """bilah kendali kamera: gelap, sekaligus alas logo"""
    m=YY>=468; a[m]=(14,14,20); a[468:470]=(40,40,52); m=(YY<34); tint(a,m,(14,14,20),.55)
    for q in range(3): disk(a,300+q*14,18,3,3,(250,250,250) if q==1 else (150,150,160))
    shape(a,[(24,8),(18,20),(23,20),(20,30),(32,16),(26,16),(30,8)],(255,214,96)); 
    disk(a,180,580,30,30,(250,250,250)); disk(a,180,580,26,26,(14,14,20)); k=22 if not rekam else 18; disk(a,180,580,k,k,(250,250,250)); shape(a,rr(56,562,92,598,6),(90,60,70),(200,200,210)); tomat_kecil(a,74,581)
    disk(a,288,580,18,18,(44,44,56)); line(a,[(279,576),(284,571),(292,571),(297,577)],1,(250,250,250)); line(a,[(297,584),(292,589),(284,589),(279,583)],1,(250,250,250)); line(a,[(297,577),(297,570)],1,(250,250,250)); line(a,[(279,583),(279,590)],1,(250,250,250))
def tomat_kecil(a,x,y): disk(a,x,y+2,12,11,(222,56,44),ol=(100,16,28)); shape(a,[(x-8,y-9),(x,y-5),(x+8,y-9),(x+2,y-12),(x-2,y-12)],(80,150,76)); disk(a,x-4,y-1,2,2,(255,190,170))
def kotak_deteksi(a,x0,y0,x1,y1,col=(255,220,90),n=22):
    for x,q in ((x0,1),(x1,-1)):
        for y,p in ((y0,1),(y1,-1)): line(a,[(x+q*n,y),(x,y),(x,y+p*n)],1,(20,14,18)); 
    for x,q in ((x0,1),(x1,-1)):
        for y,p in ((y0,1),(y1,-1)): line(a,[(x+q*n,y),(x,y),(x,y+p*n)],1,col)
def selfie(t,merah,mood='ngos',kedip=False,look=0.,tom=0.,dx=0.,panas=1.,ay=0.):
    a=taman().copy(); x,y=180+dx,270; z=1.86; bahu(a,x,y,z,S1,KA)
    tub(a,[(x+118,y+158),(x+168,y+214)],21,S1); tub(a,[(x+92,y+132),(x+128,y+168)],27,KA)   # lengan memegang ponsel
    panas>.05 and uap(a,x,y-88,t,3,54*panas,1.1); muka(a,x,y,z,S1,H1,'kuncir',merah,mood,look,kedip,ay)
    if merah>.5:
        for i,(u,v) in enumerate(((-58,-18),(60,-30),(-50,40),(64,30))): q=(t*.55+i*.27)%1; tetes(a,x+u,y+v+34*q,4.6*min(1,q*5)) if q<.92 else None
    if tom>0: tomat(a,lerp(420,300,tom),414,44,t)
    return a

# ---------------------------------------------------------------- 2. pabrik otot
BSI=R('3c3a5c','5c5a80','8a88a8','b8b8cc','e4e4ee'); KNG=R('b07010','e09c20','fcc83c','ffe88c','fffad0'); BT=R('4a1430','681c3a','862844','a43a50')
@lru_cache(None)
def _pabrik():
    a=np.zeros((H,W,3),np.uint8); a[:]=BT[np.clip(np.round(2.2-YY/260.+bayer(XX,YY)*.7),0,3).astype(int)]
    for x in range(-8,W,22): c=(BT[1]*.8).astype(np.uint8); a[150:470,max(x,0):max(x,0)+2]=(a[150:470,max(x,0):max(x,0)+2]*.75).astype(np.uint8)       # dinding dari serat otot
    for y in range(176,470,46): a[y:y+3]=(a[y:y+3]*.72).astype(np.uint8)
    shape(a,[(0,160),(360,160),(360,168),(0,168)],(60,18,44)); 
    # corong masuk
    blob(a,pmask(a,[(12,150),(92,150),(70,196),(34,196)]),BSI,14); blob(a,pmask(a,rr(38,194,66,212,2)),BSI,8)
    m=YY>=462; a[m]=(34,12,30); a[462:466]=(110,44,70)
    return a
def bola(a,x,y,r=10,panas=0.):
    """satu bola energi; kalau panas, ada apinya"""
    if panas>0: api(a,x,y-r*.4,r*1.25*panas,x*.3+y*.1)
    blob(a,ell(x,y,r,r),KNG if panas<.5 else R('8c2010','c83c18','f46c24','ffa040','ffd880'),r*.9,ol=(96,44,10)); shape(a,[(x+1,y-r*.62),(x-r*.42,y+r*.1),(x-1,y+r*.1),(x-2,y+r*.62),(x+r*.42,y-r*.12),(x+1,y-r*.12)],(140,70,10) if panas<.5 else (255,240,190))
def api(a,x,y,r,t):
    g=math.sin(t*6)*.16
    for k,c in ((1,(240,84,32)),(.68,(255,160,48)),(.38,(255,232,130))): shape(a,closed([(x-r*.8*k,y+r*.3*k),(x-r*.62*k,y-r*.5*k),(x-r*(.2+g)*k,y-r*.7*k),(x+r*g*k,y-r*1.65*k),(x+r*.34*k,y-r*.75*k),(x+r*.72*k,y-r*.55*k),(x+r*.8*k,y+r*.3*k),(x,y+r*.8*k)]),c)
def roda(a,x,y,r,an):
    blob(a,ell(x,y,r,r)&~ell(x,y,r*.76,r*.76),BSI,6)
    for i in range(3): c,s=math.cos(an+i*math.pi/3),math.sin(an+i*math.pi/3); line(a,[(x-c*r*.8,y-s*r*.8),(x+c*r*.8,y+s*r*.8)],2,P2(BSI[3]),OL2)
    disk(a,x,y,r*.2,r*.2,P2(BSI[4]),ol=OL2)
def pabrik(t,bola_,jp,jg,nyala):
    """bola_: daftar (x,y,panas); jp, jg = jumlah masuk; nyala 0..1 = besar api tungku"""
    a=_pabrik().copy()
    # ban berjalan
    blob(a,pmask(a,rr(20,232,262,250,9)),R('1c1830','302a4a','484066','625a84'),7); 
    for i in range(12): x=28+((i*21+t*46)%231); a[234:236,int(x):int(x)+9]=(130,122,160)
    for x in (32,90,148,206,250): disk(a,x,241,6,6,P2(BSI[2]),ol=OL2); an=t*7; line(a,[(x-4*math.cos(an),241-4*math.sin(an)),(x+4*math.cos(an),241+4*math.sin(an))],0,(60,54,90))
    for x in (44,): line(a,[(x,250),(x,300)],3,P2(BSI[1]),OL2)
    # cerobong ke tungku (kiri-tengah) dan ke roda gerak (kanan)
    shape(a,[(170,262),(238,262),(226,300),(182,300)],P2(BSI[2]),OL2); shape(a,[(176,266),(232,266),(222,296),(186,296)],(30,16,34))
    shape(a,[(276,262),(344,262),(332,300),(288,300)],P2(KA[3]),OL2); shape(a,[(282,266),(338,266),(328,296),(292,296)],(14,40,48))
    # tungku
    blob(a,pmask(a,rr(76,304,244,456,16)),R('3c2038','5c3048','80445c','a86074'),16); shape(a,closed([(104,436),(100,370),(124,338),(160,330),(196,338),(220,370),(216,436)]),(24,8,18),(255,170,90) if nyala>.4 else OL2)
    for i in range(5): api(a,116+i*22,428-6*(i%2),lerp(6,25,nyala)*(1+.12*math.sin(t*8+i*2)),t+i*.7)
    for i in range(6): line(a,[(108+i*21,372+abs(i-2.5)*2),(108+i*21,438)],1,(66,40,70),(20,8,20))
    tint(a,ell(160,390,96,80)&((bayer(XX,YY)+.5)<.24*nyala),(255,130,50),.5)
    for i in range(3): q=(t*.7+i/3)%1; nyala>.3 and (lambda m: tint(a,m,(255,214,170),.5))((np.abs(XX-(100+i*60)-5*np.sin(YY/7.+t*5))<2.2)&(np.abs(YY-(318-q*70))<11))
    # roda gerak dan sepatu
    an=jg*2.2+(t*3 if jg>0 else 0); roda(a,310,352,30,an); f=(310+20*math.cos(an),352+20*math.sin(an)); tub(a,[(310,436),(f[0]*.4+310*.6,400),f],4,BSI); 
    shape(a,closed([(284,430),(296,420),(312,424),(330,434),(342,440),(340,450),(284,450)]),(250,244,236),OL2); a[446:451,284:341]=np.where((a[446:451,284:341]==250).all(2,keepdims=True),P2(KA[2]),a[446:451,284:341]); line(a,[(304,428),(312,434)],0,P2(KA[1])); line(a,[(310,426),(318,432)],0,P2(KA[1]))
    for x,y,p in bola_: bola(a,x,y,10,p)
    return a
# ---------------------------------------------------------------- 3. jalan tol darah ke kulit
DGN=R('a8505c','c46a6c','dc8880','eea898')
_rj=np.random.RandomState(12); SELD=[(_rj.uniform(0,W),_rj.uniform(222,470),_rj.uniform(9,15)) for _ in range(95)]
@lru_cache(None)
def _daging():
    a=np.zeros((H,W,3),np.uint8); L=R('86c8d8','a6dce0','c8ece6'); a[:]=L[np.clip(np.round(YY/90.+bayer(XX,YY)*.8),0,2).astype(int)]
    m=YY>=206; a[m]=P2(DGN[1])
    for x,y,r in SELD: disk(a,x,y,r,r*.8,P2(DGN[2]),ol=P2(DGN[0])); disk(a,x+1,y,r*.28,r*.26,P2(DGN[0]))
    k=np.clip(np.round(4.4-(YY-190)/5.+bayer(XX,YY)*.8),1,4).astype(int); m=(YY>=190)&(YY<210); a[m]=S1[k][m]; a[188:190]=P2(S1[0]); a[210:212]=P2(S1[0])
    for x in range(14,W,54): line(a,[(x,189),(x+2,180),(x+7,174)],0,(74,40,44))
    d=YY>=462; a[d]=(40,14,30); a[462:466]=(110,44,60); r=np.random.RandomState(2)
    for i in range(26): x,y=r.randint(0,W),r.randint(470,636); a[y:y+2,x:x+r.randint(8,24)]=(54,20,38)
    return a
def seldarah(a,x,y,r=10,panas=1.,t=0.,muka_=True):
    """sel darah merah; bawa api kalau lagi panas"""
    if panas>.1: api(a,x,y-r*.55,r*.95*panas,t)
    c=R('7c1024','b01c30','dc3440','f8646a','ffb0ac') if panas>.3 else R('5c1838','842448','a83c5c','c86478','e8a0ac'); blob(a,ell(x,y,r,r*.86),c,r*.8,ol=(70,8,28)); 
    if muka_:
        for q in (-1,1): disk(a,x+q*r*.36,y-r*.08,1.5,2.1,(40,6,20))
        line(a,[(x-2,y+r*.34),(x,y+r*.44),(x+2,y+r*.34)],0,(40,6,20))
    else: disk(a,x,y,r*.42,r*.34,tuple(int(v) for v in c[1]))
def tol(t,lebar,arus,buka):
    """lebar 0..1 = pembuluh melebar; arus = daftar (jalur -1..1, y, panas); buka 0..1 = palang"""
    a=_daging().copy(); w=lerp(30,138,lebar); x0,x1=180-w,180+w; dd=R('8c2036','ac3044','c84a54')
    yy=np.clip((YY-212)/26.,0,1); wx=w+(1-yy)**2*14*lebar; m=(np.abs(XX-180)<wx)&(YY>=212)&(YY<462); a[grow(m)&~m&(YY>212)&(YY<462)]=(92,14,34)
    a[m]=(248,196,184); n=(np.abs(XX-180)<wx-5)&(YY>=216)&(YY<462); a[n]=(150,34,54); a[n&(np.abs(XX-180)>wx-11)]=(122,24,44)
    a[(np.abs(XX-180)<2)&(YY>=228)&(YY<462)]=(248,196,184)
    for k in (-1,1):
        for j in (1,2):
            X=180+k*w*j/3
            if lebar>.35: mm=(np.abs(XX-X)<1.2)&(((YY+(t*60 if k<0 else -t*60))%26)<13)&(YY>=236)&(YY<462); a[mm]=(226,130,128)
    d=(YY>=446)&(YY<462)&(np.abs(XX-180)<w-5); a[d&((bayer(XX,YY)+.5)<(YY-446)/18.)]=(40,14,30)
    for j,y,p in arus: seldarah(a,180+j*w,y,lerp(11.5,13.5,lebar),p,t*1.3+j*3)
    # gerbang tol
    y=404; blob(a,pmask(a,rr(x0-20,y-20,x0+2,y+26,4)),KA,8); blob(a,pmask(a,rr(x1-2,y-20,x1+20,y+26,4)),KA,8)
    for q,X in ((1,x0+2),(-1,x1-2)):
        an=buka*1.4; L=min(w-10,42); e=(X+q*L*math.cos(an),y-10-L*math.sin(an)*.55); n=8
        for i in range(n): p0=(lerp(X,e[0],i/n),lerp(y-10,e[1],i/n)); p1=(lerp(X,e[0],(i+1)/n),lerp(y-10,e[1],(i+1)/n)); line(a,[p0,p1],2,(250,244,236) if i%2 else (232,64,56))
        disk(a,X,y-10,4,4,(255,214,90),ol=OL2)
    return a
# ---------------------------------------------------------------- 4. peta aliran darah di muka
FL=R('100c34','2c166c','5c1e98','a02c8c','dc4664','f87e3c','fcc43c','fffac0')
def zona(x,y,z,telinga=True):
    D=lambda u,v,rx,ry: np.clip(1-((XX-x-z*u)/(rx*z))**2-((YY-y-z*v)/(ry*z))**2,0,1)
    f=D(0,-20,34,15)*.9+D(-23,15,17,16)*1.1+D(23,15,17,16)*1.1+D(0,8,10,12)*1.05+D(-16,-6,11,7)*.7+D(16,-6,11,7)*.7
    return f+(D(-42,2,10,14)+D(42,2,10,14))*1.0*telinga
def peta(b,M,g,x,y,z,telinga=True):
    """b = gambar biasa, M = mask dari muka(); g 0..1 = deras aliran darahnya. Bibir dibiarkan tetap"""
    l=b.mean(2)/255.; f=np.full((H,W),.10); kul=M['muka']|(ell(x-41*z,y+2*z,8*z,12*z)|ell(x+41*z,y+2*z,8*z,12*z) if telinga else False); f[kul]=.30+.16*g
    f=f+zona(x,y,z,telinga)*kul*(.10+.44*g); f=np.where(M['bibir'],.30,f); f=gauss(f,1.4*z*.7); f=f+(l-.55)*.10; k=np.clip(np.round(f*7.6+bayer(XX,YY)*.7),0,7).astype(int); o=FL[k]; o[l<.16]=(o[l<.16]*.55).astype(np.uint8); return o
def skala(a,x,y0,y1):
    n=y1-y0; k=np.clip(((y1-YY)/n*8),0,7.9).astype(int); m=(np.abs(XX-x)<6)&(YY>=y0)&(YY<y1); a[grow(grow(m))]=(16,14,24); a[m]=FL[k][m]
def sepeda_kecil(a,x,y,t,laju):
    """orang mengayuh, siluet mungil penunjuk beban"""
    c=(250,238,220); p=t*laju*2*math.pi
    for u in (-16,16): 
        for w in range(30): an=w*2*math.pi/30; a[int(y+10*math.sin(an)),int(x+u+10*math.cos(an))]=c
        line(a,[(x+u-7*math.cos(p),y-7*math.sin(p)),(x+u+7*math.cos(p),y+7*math.sin(p))],0,(150,140,150))
    for L in ([(x-16,y),(x-6,y-13),(x+12,y-13),(x+16,y)],[(x-6,y-13),(x,y),(x+12,y-13)]): [line(a,[L[i],L[i+1]],0,c) for i in range(len(L)-1)]
    hp=(x-7,y-18); f=(x+5*math.cos(p),y+5*math.sin(p)); kn=ik2(hp,f,12,12,-1); tub(a,[hp,kn,f],2,R('16707a','26989a','58c0b4')); tub(a,[hp,(x+2,y-34)],3.4,R('16707a','26989a','58c0b4','a0e4d0')); tub(a,[(x+2,y-33),(x+12,y-16)],1.6,S1); disk(a,x+6,y-41,5,5.6,P2(S1[3]),ol=OL2); disk(a,x+4,y-44,5,3.6,P2(H1[2]))
# ---------------------------------------------------------------- 6. ngadem dan 7. ponsel darurat
def kipas(a,x,y,t,s=1.):
    """kipas angin genggam"""
    tub(a,[(x,y+18*s),(x-3*s,y+52*s)],6*s,R('b0b4c8','d4d8e4','f0f2f8','ffffff')); disk(a,x,y,23*s,23*s,(70,180,190),ol=OL2); disk(a,x,y,19.5*s,19.5*s,(226,246,244))
    for i in range(4): an=t*21+i*math.pi/2; shape(a,closed([(x,y),(x+15*s*math.cos(an-.35),y+15*s*math.sin(an-.35)),(x+17*s*math.cos(an+.15),y+17*s*math.sin(an+.15)),(x+9*s*math.cos(an+.5),y+9*s*math.sin(an+.5))]),(110,200,206))
    disk(a,x,y,4.4*s,4.4*s,(250,250,250),ol=(60,130,140))
def semprot(a,x,y,tekan=0.):
    """botol semprot air"""
    blob(a,pmask(a,rr(x-13,y+8,x+13,y+54,6)),R('4a9cc8','78c0e0','a8def0','dcf6fc'),12); a[int(y)+26:int(y)+44,int(x)-9:int(x)+10]=(250,250,250); shape(a,[(x-6,y-2),(x+6,y-2),(x+7,y+9),(x-7,y+9)],(240,240,246),OL2); shape(a,[(x-19,y-12),(x+9,y-12),(x+9,y-2),(x-14,y-2)],(232,72,64),OL2); line(a,[(x-12,y+1),(x-16+4*tekan,y+11)],1,(232,72,64),OL2)
@lru_cache(None)
def teduh():
    a=np.zeros((H,W,3),np.uint8); L=R('3e7a78','54948a','74b09c','9accae'); a[:]=L[np.clip(np.round(YY/210.+bayer(XX,YY)*.8),0,3).astype(int)]
    r=np.random.RandomState(9)
    for i in range(34): x,y=r.randint(-10,W+10),r.randint(-14,58); blob(a,ell(x,y,r.randint(20,34),r.randint(14,22)),R('1c4a4a','2a6258','3e7e68','5c9c78'),12,ol=None)
    for i in range(16): x,y=r.randint(0,W),r.randint(210,430); tint(a,ell(x,y,r.randint(7,16),r.randint(3,6)),(214,240,196),.35)
    a[YY>=400]=np.array([(92,70,72)],np.uint8); a[398:401]=(150,120,110); m=YY>=466; a[m]=(34,30,38); a[464:466]=(130,100,96); return a
def ponsel(a,dy=0):
    """ponsel besar tampak depan, layarnya dikembalikan sebagai kotak"""
    blob(a,pmask(a,rr(34,150+dy,326,468+dy,24)),R('16141e','2a2836','424052','5c5a70'),8); return 46,160+dy,314,468+dy
