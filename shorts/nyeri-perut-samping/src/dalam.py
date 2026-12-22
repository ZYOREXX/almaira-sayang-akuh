"""Isi badan dilihat dari depan: dinding perut, paru, diafragma, hati, lambung, usus. Skema, bukan skala asli."""
from bentuk import *
LUNG=R('7a2f4c','a34a66','c96a80','e08c98','f2b0b0','fcd2ca'); LIVER=R('3a1420','571e28','752c2e','943e36','b05544','c87058')
STOM=R('7c2c44','a84458','cc6470','e68a86','f6b09e','fdd2bc'); GUT=R('4a1a30','6a2a40','863c4e','a0505c','b8686c','cc8480')
MUS=R('5c1020','841a2c','ac2a36','d04642','ea6c56','fa9a78'); TEND=R('b08a86','cfaaa0','e6c8ba','f4e0d0','fcf0e4'); BONE=R('a08a78','c4ae98','e2d0b8','f6ecd8')
PERI=(250,226,150); BACK=(64,16,36)
YY,XX=np.mgrid[0:H,0:W]
_r=np.random.RandomState(11)
@lru_cache(None)
def cells(step,seed):
    """tekstur gelembung untuk paru"""
    rng=np.random.RandomState(seed); S=np.array([(x+rng.uniform(-2.4,2.4)+(r%2)*step/2,y+rng.uniform(-2.4,2.4)) for r,y in enumerate(range(-step,H+step,step)) for x in range(-step,W+step,step)])
    from scipy.spatial import cKDTree
    d,i=cKDTree(S).query(np.stack([XX.ravel(),YY.ravel()],1),k=2); d=d.reshape(H,W,2); i=i[:,0].reshape(H,W)
    t=np.where(d[...,1]-d[...,0]<1.3,-.17,0.)+np.where((XX-S[i,0]<-1)&(YY-S[i,1]<-1)&(d[...,0]<3.4),.12,0)
    return t
def tex(T,dx=0,dy=0): return lambda x,y: T[(y-int(dy))%H,(x-int(dx))%W]
@lru_cache(None)
def rim():
    """latar rongga badan + dinding kiri dan kanan"""
    a=np.zeros((H,W,3),np.uint8); a[:]=BACK
    n=_r.rand(H,W); a[n<.04]=(52,12,30); a[n>.97]=(80,24,46)
    for i in range(8):                                                  # rusuk di belakang
        y=-10+i*58
        for s in (-1,1): line(a,[(180+s*8,y+8),(180+s*70,y-4),(180+s*120,y+20),(180+s*150,y+58)],5,(92,40,58),(48,10,28))
    wall(a); return a
def wall(a):
    for flip in (0,1):
        b=a[:,::-1] if flip else a
        wv=lambda y: 2.2*np.sin(y/37.)+1.2*np.sin(y/13.)
        e=(40+wv(np.arange(H)))[:,None]
        for w,c in ((0,PERI),(-3,(150,84,70))): b[(XX<e+w)]=c
        m=XX<e-5; lum=.52+.16*np.sin(YY*.33+np.sin(XX*.4)*.6)+.10*np.sin(YY*1.3+XX*.2)
        lv=np.clip(np.round(lum*5+bayer(XX,YY)*.8),0,5).astype(int); b[m]=MUS[lv[m]]
        b[XX<e-23]=(110,20,34); f=XX<e-25; b[f]=(236,196,92); b[f&((XX*3+YY*5)%23<3)]=(214,164,72); b[f&((YY+3*XX)%19<2)]=(176,104,80)
        b[XX<e-36]=(170,66,100); b[XX<e-38]=(224,150,150)
        for i in range(6):                                              # potongan rusuk
            y=30+i*58
            if y<372: m2=((XX-(e[:,0][YY]-14))/8.5)**2+((YY-y)/13.)**2<=1; blob(b,m2,BONE,8)
def dome(b,j=0):
    """garis atas diafragma; b=0 buang napas (tinggi), 1 tarik napas (datar)"""
    k=30*b
    return spline([(38,392+j*.3),(58,346+k*.5+j),(112,300+k+j),(158,312+k*.8+j),(182,322+k*.6+j),(210,314+k*.8+j),(256,306+k+j),(304,350+k*.5+j),(322,392+j*.3)])
def yat(p,x): return np.interp(x,p[:,0],p[:,1])
def panel(b=0.,j=0.,full=0.,glow=0.,t=0.):
    """b tarikan napas, j guncangan langkah (px), full isi lambung, glow selaput perut menyala"""
    a=rim().copy(); D=dome(b,j); X=np.arange(W); dy=yat(D,X)
    # usus
    for s in range(4):
        y=506+s*36+j*1.3
        pts=[(30+i*31+(s%2)*15,y+(-1)**i*(9+3*math.sin(i*2.3+s))) for i in range(11)]
        g=np.zeros((H,W),bool); q=spline(pts); tmp=np.zeros((H,W,3),np.uint8); stroke(tmp,q,13,(255,255,255)); g=tmp.any(2)
        g&=(XX>43+2*np.sin(YY/37.))&(XX<317+2*np.sin(YY/37.)); blob(a,g,GUT,13,tex=lambda x,y:.05*np.sin(x*.3+y*.4))
    # lambung
    f=1+.34*full; cx,cy=246,404+30*b*.7+j*1.2+10*full
    S=[(-22,-58),(8,-68),(42,-52),(56,-14),(50,28),(26,58),(-14,72),(-52,66),(-66,50),(-44,44),(-14,36),(2,12),(-6,-18),(-18,-38)]
    m=pmask(a,closed([(cx+x*f,cy+y*f) for x,y in S])); m&=YY>dy[None,:]+6; m&=XX<318+2*np.sin(YY/37.)
    blob(a,m,STOM,26,tex=lambda x,y:.07*np.sin((x-cx)*.35+np.sin((y-cy)*.05)*3))
    # hati
    ly=30*b*.75+j*1.1
    m=pmask(a,closed([(44,380+ly),(52,340+ly),(90,306+ly),(130,304+ly),(176,322+ly),(222,334+ly),(238,344+ly),(214,366+ly),(172,392+ly),(140,430+ly),(98,466+ly),(58,470+ly),(44,440+ly)])); m&=YY>dy[None,:]+6; m&=XX>42+2*np.sin(YY/37.)
    blob(a,m,LIVER,34,tex=lambda x,y:.05*np.sin(x*.21+y*.13)+.05*np.sin(x*.07-y*.17))
    line(a,[(172,330+ly),(166,360+ly),(168,388+ly)],1,(58,18,30))
    disk(a,146,424+ly,12,17,(96,132,70),ol=OL); disk(a,149,417+ly,5,7,(150,182,96))
    # paru
    T=cells(9,3)
    for s in (0,1):
        w=5*b; P=[(150,64),(124,50),(94,72),(72,120),(58-w,190),(52-w,260),(54-w,330),(80,322),(110,300),(150,308),(164,316),(163,250),(166,190),(162,120)]
        if s: P=[(360-x,y) for x,y in P]; P=[(x+(9 if 196<x<215 and 180<y<290 else 0),y) for x,y in P]
        m=pmask(a,closed(P)); m|=(XX>P[5][0] if not s else XX<P[5][0])&(YY>250)&(YY<400)&((XX<164) if not s else (XX>198)); m&=YY<dy[None,:]-3
        blob(a,m,LUNG,30,tex=tex(T,0,12*b),amb=.05*b)
    # batang tenggorok dan cabang
    for q,r in (([(180,126),(150,150),(122,190),(106,240)],5),([(180,126),(212,150),(240,190),(256,240)],5),([(132,176),(104,180),(84,200)],3),([(230,176),(258,180),(278,200)],3),([(114,216),(134,250),(136,280)],2),([(248,216),(226,250),(224,280)],2)): line(a,q,r,(238,206,196),(140,64,82))
    line(a,[(180,-6),(180,60),(180,128)],11,(232,196,188),OL)
    for y in range(2,124,11): line(a,[(171,y),(180,y+2),(189,y)],2,(250,232,220)); 
    # jantung
    h=.5+.5*math.sin(t*2*math.pi*2.4); k=1+.05*h
    blob(a,pmask(a,closed([(196+x*k,250+y*k) for x,y in ((-14,-34),(8,-40),(34,-26),(42,2),(28,32),(8,46),(-14,26),(-28,-2))])),R('5a0e22','86182c','b42c34','d84c42','f07a5a'),22)
    line(a,[(190,212),(188,196),(204,184),(216,196)],5,(206,70,66),OL); line(a,[(212,232),(206,256),(212,280)],1,(248,196,96))
    # diafragma: otot merah dengan tendon pucat di tengah
    q=D; x=q[:,0]
    stroke(a,q,7,(150,34,46),OL)
    for o in range(-6,7): 
        lum=.30+.5*(6-o)/12+.16*np.sin(x*.8)
        lv=np.clip(np.round(lum*5+bayer(np.round(x).astype(int),np.full(len(x),o+8))*.8),0,5).astype(int)
        cen=(x>138)&(x<226); c=np.where(cen[:,None],TEND[np.clip(lv,0,4)],MUS[lv])
        a[np.clip(np.round(q[:,1]+o).astype(int),0,H-1),np.clip(np.round(x).astype(int),0,W-1)]=c
    stroke(a,q+[0,9],1,PERI)
    if glow>0:
        ys=np.arange(330,520); xs=42+2.2*np.sin(ys/37.)+1.2*np.sin(ys/13.)
        for r,al in ((9,.25),(5,.35)): 
            m=np.zeros((H,W),bool); 
            for y,x_ in zip(ys,xs): m[y,max(0,int(x_-r)):int(x_+r)]=1
            tint(a,m,(255,226,120),al*glow); tint(a,m[:,::-1],(255,226,120),al*glow)
    return a

# ---------------------------------------------------------------- dari dekat: dua lapis selaput perut
def rub(sl,press,heat,t,pulses=()):
    """sl geser organ (px), press seberapa rapat, heat iritasi 0..1"""
    a=np.zeros((H,W,3),np.uint8)
    # otot dinding perut
    X0=168; wv=3*np.sin(YY/41.)+1.5*np.sin(YY/17.+1)
    lum=.50+.20*np.sin(XX*.42+np.sin(YY*.03)*1.3)+.10*np.sin(YY*.7+XX*.11)*(np.sin(XX*.42)>0)
    a[:]=MUS[np.clip(np.round(lum*5+bayer(XX,YY)*.8),0,5).astype(int)]
    for x in (18,47,78,110,140): line(a,[(x+3*math.sin(k),k*70-20) for k in range(11)],1,(92,14,30))
    # jaringan tipis dan saraf
    m=XX>X0-14+wv; a[m]=(206,120,120); a[m&((XX*7+YY*3)%31<2)]=(236,168,156)
    sh_=lambda q:[(x+64,y) for x,y in q]
    nv=[(-6,292),(26,300)]+sh_([(-6,300),(28,306),(58,296),(90,302)]); line(a,nv,3,(236,188,66),(120,74,22))
    nb=[sh_(q) for q in [[(58,296),(74,262),(92,232),(98,204)],[(64,297),(80,330),(94,356),(98,392)],[(84,300),(98,300)],[(80,252),(94,262),(100,268)],[(84,338),(96,332),(101,330)],[(92,232),(96,170),(98,130)],[(94,356),(97,430),(99,470)]]]
    for p in nb: line(a,p,1,(246,206,84),(130,84,24))
    for p in nb: disk(a,*p[-1],4,4,(255,226,120) if heat<.4 else (255,150,96),ol=(130,64,24))
    # organ di kanan
    gap=24-26*press; X1=X0+30+gap
    ox=X1+30+3*np.sin((YY-sl)/33.)
    lum=.56+.10*np.sin((XX)*.16+(YY-sl)*.09)+.08*np.sin(XX*.05-(YY-sl)*.13)-.0012*(XX-X1)
    m=XX>ox-6; lv=np.clip(np.round(lum*5+bayer(XX,YY-int(sl))*.9),0,5).astype(int); a[m]=LIVER[lv][m]
    yo=(YY-int(sl))
    hx=((yo//26)%2)*15; m2=m&((np.hypot((XX+hx)%30-15,yo%26-13)>12.2)); a[m2&(XX>ox+6)]=(128,50,46)
    # cairan di antara dua lapis
    f=(XX>X0+20+wv)&(XX<X1+10); a[f]=(134,66,96); 
    sh=(YY*2+XX+int(t*30))%46<3; a[f&sh]=(176,110,134)
    # dua lapis sel pipih
    def layer(cx,wob,off,cols):
        for i,y in enumerate(range(-40,H+60,30)):
            yy=y+(off%30); x=cx+float(np.interp(yy,np.arange(H),wob))
            disk(a,x,yy,9,14.4,cols[1],ol=cols[3]); disk(a,x+2,yy-3,5,9,cols[0]); disk(a,x,yy+1,3,5,cols[2])
    h=np.array([255,96,70])
    c1=[tuple((np.array(c)*(1-.72*heat)+h*.72*heat*(1.1 if i==0 else .9)).clip(0,255).astype(int)) for i,c in enumerate(((255,238,190),(240,208,146),(196,128,104)))]+[(116,52,56)]
    layer(X0+10,(3*np.sin(np.arange(H)/41.)+1.5*np.sin(np.arange(H)/17.+1)),0,c1)
    c2=[(250,214,200),(228,172,160),(170,96,104),(104,40,56)]
    layer(X1+16,3*np.sin((np.arange(H)-sl)/33.),sl,c2)
    if heat>0:                                                          # panas gesekan
        xm=(X0+20+X1+6)/2
        for i in range(9):
            u=(t*2.3+i*.41)%1; y=250+((i*67)%190)+u*14*(-1)**i; x=xm+(-1)**i*(3+u*9)
            if heat>.25: disk(a,x,y,2.6*(1-u)+.6,2.6*(1-u)+.6,(255,236,150),ol=(214,84,44) if u<.6 else None)
        g=np.exp(-((XX-xm)/30.)**2-((YY-330)/130.)**2)*heat*.42
        a[:]=(a*(1-g[...,None])+np.array([255,120,64])*g[...,None]).astype(np.uint8)
    pth=spline(sh_([(98,300),(84,300),(58,296),(28,306),(-6,300)])+[(26,300),(-6,292)])
    for u in pulses:
        x,y=pth[int(clamp(u)*(len(pth)-1))]; disk(a,x,y,9,9,(255,214,90),al=.35); disk(a,x,y,5,5,(255,214,90)); disk(a,x,y,2.5,2.5,(255,252,226))
    return a
