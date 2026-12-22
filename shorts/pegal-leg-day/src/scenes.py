from actors import *
BASE=(12,16,24)
import sys; sys.path.insert(0,os.path.join(HERE,'..','..','merek')); import merek
# ================================================================ static art
@lru_cache(None)
def house(night=False):
    im=vgrad(['e8b98a','e2ab7e','d99a72']if not night else ['4a3a5e','413356','382c4c']); 
    for x in range(0,W,18): im[:300,x:x+8]=(im[:300,x:x+8]*.95).astype(np.uint8)
    # window
    rect(im,150,84,244,178,OUT); rect(im,153,87,241,175,(250,244,230)); g=vgrad(['6fc4ee','9fdcf2','d2f2ee'],0,80,80,80); im[92:170,158:236]=g[:78,:78]
    ball(im,216,112,9,YEL,ol=None)
    for x,y,r in ((170,132,7),(178,128,9),(188,132,7),(214,146,6),(222,143,8)): ball(im,x,y,r,WHITE,ol=None,lum=.4)
    for x,r in ((164,16),(188,20),(214,17),(232,14)): ball(im,x,176,r,GREEN,ol=None)
    w0=vgrad(['e8b98a','e2ab7e','d99a72']); 
    for x in range(0,W,18): w0[:300,x:x+8]=(w0[:300,x:x+8]*.95).astype(np.uint8)
    im[178:215]=w0[178:215]; im[:,:150][84:215]=w0[:,:150][84:215]; im[84:215,245:]=w0[84:215,245:]
    im[170:178,150:244]=(250,244,230); rect(im,146,175,248,181,(214,196,170)); rect(im,195,87,199,175,(250,244,230)); rect(im,153,128,241,131,(250,244,230))
    for sx,d in ((150,1),(244,-1)):
        for i in range(17): h=172+int(3*math.sin(i*.9)); rect(im,sx+d*i-(1 if d<0 else 0),80,sx+d*i+(1 if d>0 else 0),h,RED[2] if i%5<3 else RED[1])
    rect(im,140,77,254,81,(120,74,46))
    # photo frame : dumbbell
    rrect(im,28,98,70,136,ramp('5a3418','7a4a22','a8692f','d29650')); rect(im,33,103,65,131,(245,236,214)); rect(im,41,115,57,119,GREY[1])
    for x in (38,56): rrect(im,x,110,x+5,124,GREY)
    return im
STEP=[(-10+0,250),(64,250)]
def stair_y(x):
    if x<62: return 262
    return 262+(int((x-62)//44)+1)*36
@lru_cache(None)
def stairs():
    im=np.zeros((H,W,3),np.uint8); m=np.zeros((H,W),bool); WD=ramp('5a3018','85491f','b86c30','e39a52')
    for x in range(W):
        y=stair_y(x)
        if y<H: m[y:,x]=1; im[y:,x]=(150,96,72); im[y:y+8,x]=WD[2]; im[y:y+2,x]=WD[3]; im[y+7:y+9,x]=OUT
    for x in range(W):
        y=stair_y(x)
        if y+9<H:
            for j in range(y+9,H):
                r=(j//12)%2; 
                if j%12==0 or (x+r*12)%24==0: im[j,x]=(116,68,56)
                elif j%12==1: im[j,x]=(178,120,90)
            im[y+9:y+16,x]=(im[y+9:y+16,x]*.6).astype(np.uint8)
    for k in range(6):
        x=62+44*k; y=262+36*k
        if x<W: rect(im,x-1,y,x+1,min(H,y+36),OUT); rect(im,x-4,y,x+3,y+8,WD[2]); rect(im,x-4,y,x+3,y+2,WD[3])
    return im,m
def put_stairs(im): s,m=stairs(); im[m]=s[m]
@lru_cache(None)
def gym():
    im=vgrad(['2a2f4c','323a5c','3d4870'],0,320)
    for y in range(0,320,20):
        rect(im,0,y,W,y+1,(35,40,66))
        for x in range((y//20%2)*22,W,44): rect(im,x,y,x+1,y+20,(35,40,66))
    # neon sign
    rrect(im,30,106,240,144,NAVY)
    # rack
    for y in (232,268): rrect(im,150,y,268,y+6,GREY)
    for x in (156,262): rrect(im,x,216,x+5,330,GREY)
    for y in (232,268):
        for i,x in enumerate(range(170,262,30)):
            c=[RED,TEAL,YEL][(i+y)%3]; rect(im,x-3,y-8,x+12,y-5,GREY[2]); rrect(im,x-8,y-14,x-2,y,c); rrect(im,x+10,y-14,x+16,y,c)
    # poster
    rrect(im,14,180,64,250,ramp('8a5a1a','c98a2a','f4c04a','ffe08a')); 
    for i,s in enumerate(('JANGAN','SKIP','KAKI')): text(im,39,190+i*13,s,OUT,'ps2p',8,1,'c',ol=None)
    f=vgrad(['4c3a4e','43324a','38293f'],330,H); im[330:]=f[330:]; rect(im,0,328,W,331,OUT); rect(im,0,331,W,334,(110,86,108))
    rg=np.random.RandomState(3)
    for _ in range(420): x,y=rg.randint(0,W),rg.randint(336,H); im[y,x]=[(120,96,120),(38,170,180),(90,66,92)][rg.randint(3)]
    return im
def vor(w,h,n,seed,sy=1.,relax=2):
    rg=np.random.RandomState(seed); P=np.c_[rg.uniform(-10,w+10,n),rg.uniform(-10,h+10,n)]; Y,X=np.mgrid[0:h,0:w]; Q=np.c_[X.ravel(),Y.ravel()*sy]; P[:,1]*=sy
    for _ in range(relax):
        i=cKDTree(P).query(Q)[1]; 
        for k in range(2): 
            c=np.bincount(i,minlength=n); s=np.bincount(i,Q[:,k],n); ok=c>0; P[ok,k]=s[ok]/c[ok]
    d,i=cKDTree(P).query(Q,k=2); return (d[:,1]-d[:,0]).reshape(h,w),d[:,0].reshape(h,w),i[:,0].reshape(h,w),P,X,Y*sy
def cells(w,h,n,seed,R,mort,nuc=None,nr=3.,gap=2.2,sy=1.):
    e,d,i,P,X,Y=vor(w,h,n,seed,sy); dx=X-P[i,0]; dy=Y-P[i,1]; rad=math.sqrt(w*h*sy/n/3.14); l=(-dx*.5-dy*.75)/rad
    idx=np.where(l>.42,3,np.where(l>-.25,2,1)); im=R[idx]; im[e<gap+1.6]=R[1]; im[e<gap]=mort
    if nuc is not None: q=np.hypot(dx,dy); im[q<nr]=nuc[1]; im[(q<nr)&(l>.05)]=nuc[2]; im[(q>=nr)&(q<nr+1)]=nuc[0]
    return im
def fiber_tex(X,v,rowseed,R=MUS,str_=5.,phase=0.):
    """X material coord, v -1..1 across the fibre -> ramp index colour"""
    l=.98-(v+.35)**2*.82; st=((X+phase)%str_)<1.15; st2=((X+phase)%str_)<2.2
    q=l*3.1+.55-(st*.95)-(st2*.2); n=np.sin(X*.21+rowseed*3)*.18+np.sin(X*.53+rowseed)*.1; q=q+n
    return R[np.clip(np.floor(q+.25),0,4).astype(int)]
def fibers(im,y0,hs,stretch=1.,off=0.,wave=0.,t=0.,cx=W/2,seed=0,gapc=(58,14,34),tears=None,R=MUS,nuclei=True):
    """tears: {i:(cx,width,heal)}"""
    X=(XX[0]-cx)/stretch+off; y=y0
    for i,h in enumerate(hs):
        c=y+h/2; w=wave*np.sin(XX[0]*.045+t*7+i*.9)+1.3*np.sin(XX[0]*.021+i*2.1+seed); a,b=int(max(0,y-6)),int(min(H,y+h+7))
        if b<=a: y+=h+3; continue
        yy=YY[a:b]; v=(yy-c-w[None])/(h/2); ins=np.abs(v)<=1; col=fiber_tex(X[None]+0*v,v,i+seed,R); s=im[a:b]
        s[np.abs(v)<=1+3/h]=OUT
        if tears and i in tears:
            tx,tw_,heal=tears[i]; rag=np.sin(v*9+i*2)*4+np.sin(v*23+i)*3; g=np.abs(XX[a:b]-tx+rag*.5)<tw_/2+rag; s[ins&~g]=col[ins&~g]; e=ins&~g&(np.abs(XX[a:b]-tx+rag*.5)<tw_/2+rag+2.5); s[e]=MUS[4]; s[ins&g]=(70,20,44)
            if heal>0:
                hg=ins&g&(np.abs(XX[a:b]-tx)>tw_*.9*(1-heal)); s[hg]=fiber_tex(XX[a:b]*1.3,v,i+9,ramp('7a2450','b0406e','dd6f92','f29ab0','ffc8d0'))[hg]
        else: s[ins]=col[ins]
        if nuclei:
            for k in range(-3,4):
                nx=((k*61+i*37+seed*13)-off)*stretch+cx
                if -10<nx<W+10 and not(tears and i in tears and abs(nx-tears[i][0])<tears[i][1]/2+8): ball(im,nx,c-h*.34+np.interp(nx,XX[0],w),5.5,ramp('2a0a24','46123c','6a2458','8a3a74'),ol=None,ry=2)
        y+=h+3
    return y
def vessel(im,y,h,t,speed=40,seed=1,t0=0,col=None):
    w=2*np.sin(XX[0]*.03+t*1.5); yy=YY[int(y)-6:int(y+h)+7]; a=int(y)-6; v=(yy-y-h/2-w[None])/(h/2); s=im[a:a+yy.shape[0]]
    s[np.abs(v)<=1+3/h]=OUT; s[np.abs(v)<=1]=(214,86,98); s[(v>-1)&(v<-.8)]=(255,160,160); s[np.abs(v)<=.68]=(104,18,38); s[(v>-.68)&(v<-.5)]=(70,10,28)
    rg=np.random.RandomState(seed)
    for i in range(26):
        x=(rg.uniform(0,300)+t*speed*rg.uniform(.8,1.2))%300-15; rbc(im,x,y+h/2+rg.uniform(-.42,.42)*h+np.interp(x,XX[0],w),4.6)
def nerve(im,P,col=YEL,w=3,pulse=None):
    caps(im,[(a,b,w,w) for a,b in zip(P,P[1:])],col)
    if pulse is not None:
        n=len(P)-1; q=(pulse%1)*n; i=int(q); p=L2(P[i],P[i+1],q-i); spark(im,p[0],p[1],7,(255,250,190),n=5,rot=pulse*9)
@lru_cache(None)
def tissue():
    """tall cross-section skin -> muscle (own layout & palette)"""
    h=760; im=np.empty((h,W,3),np.uint8); im[:]=BASE; X=np.arange(W)
    rg=np.random.RandomState(2)
    for _ in range(60): im[rg.randint(0,230),rg.randint(0,W)]=(34,42,58)
    s=lambda b,a,k,p=0:b+a*np.sin(X*k+p)
    Y=np.mgrid[0:h,0:W][0]
    top=s(236,3,.024); ep=s(252,3,.024); bm=s(318,7,.16)+s(0,2,.05); fat=s(398,3,.03,1); fas=s(468,2,.025,2); 
    e1=cells(W,30,95,4,ramp('8a5a34','c08a50','e8bc7c','ffe0a8'),(98,58,40),gap=1.1,sy=2.4)
    e2=cells(W,100,150,5,ramp('8a3a78','b8559a','e088bc','ffc0dc'),(96,36,84),nuc=ramp('5a1a58','7a2a78','a848a0','a848a0'),nr=2.6,gap=1.6)
    e3=cells(W,90,44,7,ramp('a87a1c','d8a42c','f6cf56','fff0a0'),(176,84,84),gap=2.6)
    for x in range(W):
        a,b,c,d,e=int(top[x]),int(ep[x]),int(bm[x]),int(fat[x]),int(fas[x])
        im[a:b,x]=e1[:b-a,x]; im[a-1,x]=OUT; im[b:c,x]=e2[:c-b,x]; im[c:c+3,x]=(250,226,214); 
        im[c+3:d,x]=(196,92,116); im[d:e,x]=e3[:e-d,x]; im[e:e+7,x]=(226,216,222); im[e+5:e+7,x]=(160,148,170); im[e+7:,x]=(58,14,34)
    for _ in range(90):
        x,y=rg.randint(-10,W),rg.randint(326,396); L=rg.randint(12,40)
        pts=[(x+k,y+2*math.sin(k*.2)) for k in range(0,L,3)]
        for p in pts:
            X0,Y0=int(p[0]),int(p[1])
            if 0<=X0<W and bm[X0]+4<Y0<fat[X0]-1: im[Y0,X0:X0+3]=(228,136,150) if L%2 else (160,66,96)
    for k in range(7):
        x=18+k*39; pline(im,[(x-6,372),(x-5,340),(x,330),(x+5,340),(x+6,372)],OUT,5); pline(im,[(x-6,372),(x-5,340),(x,331),(x+5,340),(x+6,372)],RED[1],3)
    sub=im[:H*1]; 
    return im,(top,fas)
# ================================================================ scenes  (t = local time)
def bubble(im,x,y,s,t,t0,tail=(0,8),c=OUT,bg=(255,255,255)):
    p=back(prog(t,t0,t0+.2)); 
    if p<=0.05: return
    L=s if isinstance(s,(list,tuple)) else [s]; w=max(tw(a) for a in L)+12; h=len(L)*11+8; w2,h2=w*p/2,h*p/2
    rect(im,x-w2-2,y-h2,x+w2+2,y+h2,OUT); rect(im,x-w2,y-h2-2,x+w2,y+h2+2,OUT); bx=x+tail[0]*.6; poly(im,[(bx-8,y+h2),(bx+8,y+h2),(x+tail[0]+1,y+h2+tail[1]+5)],OUT); rect(im,x-w2,y-h2,x+w2,y+h2,bg); poly(im,[(bx-5,y+h2-1),(bx+5,y+h2-1),(x+tail[0],y+h2+tail[1])],bg)
    if p>.8:
        for i,a in enumerate(L): text(im,x,y-h/2+6+i*11,a,c,'ps2p',8,1,'c',ol=None)
def krek(im,x,y,t,t0,s='KREK!',c=(255,214,60)):
    if t0<=t<t0+.75:
        p=back(prog(t,t0,t0+.16)); spark(im,x,y,(12+3.4*len(s))*p*1.05,c,(255,246,180),9,t*2,.62); 
        if p>.7: text(im,x,y-4,s,RED[1],'ps2p',8,1,'c',(255,255,255))
def S_stairs(t):
    """hook: 3.5s"""
    im=house().copy(); put_stairs(im)
    scream=1.5<=t<2.35; sh=math.sin(t*70)*(1.6 if t<1.5 else .8)
    step=ease(prog(t,.45,1.45)); ft=(lerp(44,84,step),lerp(251,287,step)-math.sin(step*3.14)*15); hipx=lerp(36,60,step); hipy=fit((hipx,lerp(196,222,step)),[(30,251),ft])[1]+3*math.sin(prog(t,1.5,1.8)*3.14)
    fc='pain' if t<1.5 else('scream' if scream else 'shock' if t>2.7 else 'pain'); 
    # rail
    for x in range(8,W+60,30): yy=262+(max(0,x-40))*36/44; pline(im,[(x,yy-66),(x,yy)],(120,66,36),3)
    pline(im,[(-5,196),(38,196),(W+20,196+(W-20)*36/44)],OUT,8); pline(im,[(-5,197),(38,197),(W+20,197+(W-20)*36/44)],(196,122,64),5); pline(im,[(-5,197),(38,197),(W+20,197+(W-20)*36/44)],(236,170,96),2)
    if t>1.95:
        q=(t-1.95); cx=-24+q*175; 
        def fy(x): 
            k=(x-62)/44; return 262 if k<0 else 262+36*min(math.floor(k)+1,k+1)
        kx=cx+4; k=(kx-62)/44; yb=262 if k<-.3 else 262+36*(math.floor(k+.3)+ease(clamp(((k+.3)%1)*1.6)))-12*math.sin(((k+.3)%1)*3.14)
        CAT=(cx,yb)
    else: CAT=None
    hand=(hipx+32,lerp(200,216,step)+sh*.4) ; h2=(hipx+20,212) if not scream else (hipx-22,120+3*math.sin(t*40))
    r=hero(im,(hipx+sh*.5,hipy),.42 if not scream else .08,[(30,251),ft],[h2,hand],fc,t,1,1.,(sh*.5,(-3 if scream else 0)),jit=sh*1.5,frot=(0,0 if step>.95 or step<.05 else .35))
    if CAT: cat(im,CAT[0],CAT[1],t,1,smug=True)
    sweat(im,r['hd'][0],r['hd'][1]-12,t,4,3)
    for k in r['k']: 
        if int(t*12)%2: 
            for a in (-1,1): pline(im,[(k[0]+a*13,k[1]-5),(k[0]+a*15,k[1]),(k[0]+a*13,k[1]+5)],(255,255,255))
    krek(im,132,236,t,1.5)
    im=shift(im,36); timelab(im,'>','H+1 LEG DAY'); big(im,110,['TURUN TANGGA','JADI HOROR?!'],t,-.3,[(255,255,255),(255,214,60)]) if t<3.6 else 0
    return im
def vhs(im,t,k=1.):
    o=im.copy(); rg=np.random.RandomState(int(t*30))
    for _ in range(7): 
        y=rg.randint(0,H-20); h=rg.randint(3,16); o[y:y+h]=np.roll(o[y:y+h],int(rg.randint(-26,26)*k),1)
    o[:,:,0]=np.roll(o[:,:,0],int(3*k),1); o[:,:,2]=np.roll(o[:,:,2],-int(3*k),1); o[::3]=(o[::3]*.72).astype(np.uint8)
    y=int((1-(t*1.7)%1)*H); o[y:y+10]=np.minimum(255,o[y:y+10].astype(int)+70).astype(np.uint8); return o
def S_rew(t):
    """1.0s"""
    im=S_stairs(max(0,2.6-t*5.2)) if t<.5 else S_gym(max(0,2.2-(t-.5)*4),True)
    im=vhs(im,t); rect(im,0,66,W,106,BASE); timelab(im,'<<','MUNDUR 1 HARI'); return im
def depth(t):
    """squat depth 0..1; rep = 2 beats"""
    a=(t/1.5)%1; return ease(a/.58) if a<.58 else 1-ease((a-.58)/.36)
def S_gym(t,bare=False):
    """4.0s, 2 reps then iris to thigh"""
    im=gym().copy(); on=int(t*6)%7!=0; text(im,135,118,'LEG DAY!!!',(255,110,170) if on else (110,60,96),'ps2p',16,1,'c',(90,24,66) if on else OUT)
    d=depth(t); down=(t/1.5)%1<.58; hip=(118-d*28,308+d*28); lean=.12+d*.62
    sh=(hip[0]+math.sin(lean)*40,hip[1]-math.cos(lean)*40); bar=(sh[0]-15,sh[1]+1)
    ball(im,124,386,54,ramp('2a1e30','2a1e30','2a1e30','2a1e30'),ol=None,ry=7)
    def plate(S):
        ball(im,bar[0],bar[1],27,GREY); ball(im,bar[0],bar[1],21,ramp('6b1226','a81f33','dc3a44','ff7f74')); ball(im,bar[0],bar[1],8,GREY); ball(im,bar[0],bar[1],3.5,WHITE)
        text(im,bar[0]+1,bar[1]+10,'20',(255,255,255),'ps2p',8,1,'c',None)
    ft=[(112,373),(124,376)]; w=math.sin(t*60)*d*.8
    ball(im,bar[0]+7,bar[1]-3,25,GREY,lum=-.4)
    r=hero(im,(hip[0]+w,hip[1]),lean,ft,[(bar[0]+22,bar[1]+2),(bar[0]+23,bar[1]+4)],'strain' if d>.25 else 'smug',t,1,1.,(4,2),front=plate)
    if d>.4: sweat(im,r['hd'][0],r['hd'][1]-12,t,3,8)
    if not bare:
        timelab(im,'>','KEMARIN')
        if t<3.05:
            c=(255,214,60) if down else (150,160,190); y=157; text(im,135,y,'FASE TURUN' if down else 'NAIK LAGI...',c,'ps2p',8,1,'c')
            if down: 
                for k in range(3):
                    yy=260+((t*46+k*16)%48); pline(im,[(212,yy),(218,yy+6),(224,yy)],c,2)
        k=r['k'][1]; thigh=((hip[0]+k[0])/2+4,(hip[1]+k[1])/2)
        if t>3.0:
            p=ease(prog(t,3.05,4.0)); R=lerp(330,15,ease(prog(t,3.05,3.55))); m=np.hypot(XX-thigh[0],YY-thigh[1]); im[m>R]=BASE; im[(m>R-3)&(m<=R)]=(255,214,60)
            if t>3.5:
                z=1+7*ease(prog(t,3.5,4.0)); ys=np.clip((thigh[1]+(YY-240)/z*1.+0),0,H-1).astype(int); xs=np.clip(thigh[0]+(XX-135)/z,0,W-1).astype(int); im=im[ys,xs]
    return im
def S_tissue(t):
    """2.5s pan from skin into muscle, fibres pulse"""
    T,_=tissue(); cam=lerp(120,280+0,ease(prog(t,.1,1.35))); c=int(cam); im=T[c:c+H].copy()
    y=476-c; sv=1+.22*max(0,math.sin((t-1.2)*4.2))*(t>1.2) if t>1.2 else 1
    if y<H: fibers(im,y,[26]*10,sv,0,1.2 if t>1.2 else .5,t,seed=2)
    vy=378-c
    if -30<vy<H: vessel(im,vy,18,t,34)
    ny=352-c; nerve(im,[(x,ny+7*math.sin(x*.05)) for x in range(-6,280,12)],YEL,2,t*.7)
    timelab(im,'>','PELAN'); label(im,'KULIT',200,max(108,266-c),150,300-c,t,.15,.95)
    label(im,'SERAT OTOT',196,170,150,y+60,t,1.15,3,(255,214,60))
    z=prog(t,2.05,2.5)
    if z>0: 
        k=1+9*z*z; ys=np.clip(330+(YY-330*1.)/k,0,H-1).astype(int); xs=np.clip(135+(XX-135)/k,0,W-1).astype(int); im=im[ys,xs]
    return im
def sarco(im,cy,half,t,pop=0.,seed=0,mood='ok'):
    """one sarcomere drawn as a tug of war: Z-disc guests pull ropes, myosin crew holds"""
    cx=135; L=66
    for sd in (-1,1):
        zx=cx+sd*(half+pop*46); 
        for dy in (-19,19):
            x0=zx-sd*4; x1=zx-sd*L; yy=cy+dy; sag=pop*10*math.sin(t*22+dy)
            n=int(abs(x1-x0)); xs=np.linspace(x0,x1,n)
            for i,x in enumerate(xs):
                w=math.sin(i*.55+t*0)*1.6+sag*(i/n)**2; X=int(x)
                if 0<=X<W: 
                    Yy=int(yy+w); im[max(0,Yy-3):Yy+4,X]=OUT
            for i,x in enumerate(xs):
                w=sag*(i/n)**2; X=int(x)
                if 0<=X<W: Yy=int(yy+w); c=TEAL[3] if (i//4)%2 else TEAL[2]; im[Yy-2:Yy+2,X]=c; im[Yy+1:Yy+2,X]=TEAL[1]
            ball(im,x1,yy+sag,4,TEAL)
        P=[(zx+sd*(5 if k%2 else -3),cy-34+k*8.5) for k in range(9)]; caps(im,[(a,b,5.5,5.5) for a,b in zip(P,P[1:])],YEL); 
        if 0<zx<W: face(im,zx,cy-4,.95,'shock' if pop>.05 else mood,t+seed,(-sd,0),4)
    caps(im,[((cx-46,cy),(cx+46,cy),8.5,8.5)],ramp('5a1450','8a2478','c044a0','ee86c8'))
    lean=clamp((half-72)/34)
    for sd in (-1,1):
        for k in range(3):
            bx=cx+sd*(14+k*14)
            for dy in (-1,1):
                hold=pop<.05; hxp=bx+sd*(lean*11) if hold else bx-sd*4+3*math.sin(t*30+k); hy=cy+dy*(16 if hold else 13+2*math.sin(t*34+k*2)); caps(im,[((bx,cy+dy*7),(hxp,hy),2.8,2.4)],ramp('5a1450','8a2478','d85cb4','ff9ad8')); ball(im,hxp,hy,3.6,ramp('8a2478','c044a0','ff9ad8','ffd0ee'))
    face(im,cx,cy-1.5,1.15,'shock' if pop>.05 else mood,t+seed+.3,(0,0),6)
    if lean>.5 and pop<.05: sweat(im,cx,cy-8,t,3,seed+4)
def S_sarco(t):
    """4.0s"""
    im=vgrad(['2a0a1e','3a1028','4c1832','3a1028','2a0a1e']); 
    for y in range(8,H,22):
        o=int(t*10+y*3)%26; 
        for x in range(-o,W,26): rect(im,x,y,x+13,y+2,(84,28,56))
    d=[0,1][0]; a=depth(t+0.0) if t<1.5 else ease(prog(t,1.6,2.35)); lim=1.18 if t>=1.5 else .8
    half=72+a*40*lim; pop=eout(prog(t,2.4,2.62)); 
    md='ok' if a<.35 else 'scared'
    sarco(im,166,min(half,112),t,0,1,md); sarco(im,252,half if pop<=0 else 119,t,pop,2,md if a<.8 else 'pain'); sarco(im,338,min(half,112),t,0,3,md)
    timelab(im,'>','SUPER PELAN')
    if t<1.5: 
        label(im,'MIOSIN',135,207,135,243,t,.15,1.5,(255,154,216)); label(im,'AKTIN',222,297,200,273,t,.35,1.5,(123,232,216))
        text(im,135,106,'OTOT = TARIK TAMBANG',(255,255,255),'ps2p',8,1,'c') if t>.1 else 0
    elif t<2.4: text(im,135,106,'DITARIK SAMBIL',(255,255,255),'ps2p',8,1,'c'); text(im,135,117,'TETAP MENAHAN!',(255,214,60),'ps2p',8,1,'c')
    else:
        krek(im,135,212,t,2.4,'PLOP!'); text(im,135,106,'BEBERAPA SARKOMER',(255,255,255),'ps2p',8,1,'c'); text(im,135,117,'KETARIK BERLEBIHAN',(255,127,116),'ps2p',8,1,'c')
        rg=np.random.RandomState(4)
        for k in range(16):
            q=t-2.4; an=rg.uniform(0,6.28); v=rg.uniform(40,150); x,y=135+math.cos(an)*v*q,252+math.sin(an)*v*q+90*q*q; 
            if q<1.1: ball(im,x,y,2.4,[TEAL,YEL,PINK][k%3])
    return im
def S_lab(t):
    """4.5s lactate suspect line-up"""
    im=vgrad(['20303c','2a3e4a','334a56']); 
    for i,y in enumerate(range(166,390,28)): rect(im,0,y,W,y+1,(70,98,108)); text(im,8,y-9,str(160-i*10),(110,144,150),'ps2p',8,1,'l',None); text(im,W-8,y-9,str(160-i*10),(110,144,150),'ps2p',8,1,'r',None)
    rect(im,0,392,W,H,(24,32,42)); rect(im,0,390,W,393,(90,118,126))
    # lamp cone
    if t<2.1:
        m=np.abs(XX-135)<(YY-0)*.33+10; dith(im,np.where(m,.22,0),(236,236,170)); im[~m]=(im[~m]*.55).astype(np.uint8)
    out=ease(prog(t,3.65,4.8)); lx=135+out*190; bob=abs(math.sin(t*9))*7*(1 if out>0 else 0); cool=t>=2.9
    ball(im,lx,394,40,ramp('141c26','141c26','141c26','141c26'),ol=None,ry=6)
    ly=338-bob+(2*math.sin(t*40) if t<2 else 0); laktat(im,lx,ly,48,t,'scared' if t<2 else 'happy' if t<2.9 else 'ok',cool,(1.6*math.sin(t*5),0))
    if t<2.2: 
        rrect(im,lx-34,ly+18,lx+34,ly+42,ramp('5a6480','aab4cc','f4f4ea','ffffff')); text(im,lx,ly+26,'LAKTAT',OUT,'ps2p',8,1,'c',None); ball(im,lx-34,ly+30,6,GREEN); ball(im,lx+34,ly+30,6,GREEN); sweat(im,lx,ly-34,t,4,2)
    else:
        sx=lx+58; 
        if out>0 or t>2.9: rrect(im,sx-13,ly+22,sx+13,ly+44,ramp('5a3418','7a4a22','a8692f','d29650')); rect(im,sx-5,ly+17,sx+6,ly+20,OUT); rect(im,sx-2,ly+22,sx+3,ly+44,YEL[2])
        ax=lx-52; caps(im,[((lx-42,ly+6),(ax-6,ly-14+7*math.sin(t*16)),4,4)],GREEN) if t>2.9 else 0
    timelab(im,'>>','BEBERAPA MENIT')
    if t<2.05: big(im,110,['TERSANGKA:','ASAM LAKTAT?'],t,.05,[(255,255,255),(200,255,134)])
    if .5<t<.62 or 1.2<t<1.3: im=np.minimum(255,im.astype(int)+110).astype(np.uint8)
    if t>=2.05:
        text(im,135,106,'LARI TURUNAN: LAKTAT NORMAL,',(255,255,255),'ps2p',8,1,'c'); text(im,135,118,'BESOKNYA TETAP PEGAL!',(255,214,60),'ps2p',8,1,'c'); text(im,135,130,'(SCHWANE DKK., 1983)',(150,176,184),'ps2p',8,1,'c')
        p=prog(t,2.05,2.17); k=lerp(2.6,1,p)
        if out<=0: 
            I=np.zeros((60,230,3),np.uint8); I[:]=(1,2,3); rect(I,4,10,226,50,(220,48,60)); rect(I,8,14,222,46,(1,2,3)); m=tmask('BUKAN PELAKU!','ps2p',16); stamp(I,m,115-m.shape[1]/2,23,(220,48,60)); an=-.16; Y0=216; u=((XX-135)*math.cos(an)+(YY-Y0)*math.sin(an))/k+115; v=(-(XX-135)*math.sin(an)+(YY-Y0)*math.cos(an))/k+30; ok=(u>=0)&(u<230)&(v>=0)&(v<60); C=I[np.clip(v,0,59).astype(int),np.clip(u,0,229).astype(int)]; hit=ok&(C[:,:,0]==220); big_=ok&(v>8)&(v<52)&(u>2)&(u<228); im[big_]=(im[big_]*.25+np.array((250,240,226))*.75).astype(np.uint8); im[hit]=(220,48,60)
    return im
def tearbg(t,sw=0.,tears=None,seed=2,wave=.8):
    im=new((74,22,46)); hs=[40]*7; y=128; 
    # swelling fluid between fibres
    e=sw*9; X=(XX[0]-135); yy=y
    im[:]=(74,22,46); m=np.sin(XX*.09+t)+np.sin(YY*.11-t*1.3)>.9; im[m]=(92,30,58)
    if sw>0: a=np.exp(-((XX-135)/95)**2-((YY-262)/120)**2)*sw; dith(im,a*.9,(214,110,140))
    Rr=np.random.RandomState(3)
    for i in range(7):
        off=(i-3)*e*1.0; fibers(im,yy+off,[40],1.,i*17+t*2,wave,t+i,seed=seed+i,tears={0:tears[i]} if tears and i in tears else None); yy+=45
    return im
def crumbs(im,t,eaten=0.,seed=5,n=22):
    rg=np.random.RandomState(seed); out=[]
    for k in range(n):
        x=135+rg.uniform(-62,62); y=248+rg.uniform(-62,70); th=rg.rand(); 
        if th>eaten: x+=math.sin(t*2+k)*2; y+=math.cos(t*1.7+k)*2; caps(im,[((x-3,y-1),(x+3,y+1),2.6,2)],[MUS[1:],TEAL,PINK,YEL][k%4])
TE={2:(130,34,0),3:(142,58,0),4:(128,40,0)}
def S_clean(t):
    """5.0s hours: neutrophils + macrophages + swelling"""
    sw=ease(prog(t,.8,4.2)); im=tearbg(t,sw,TE); eat=prog(t,2.3,4.6); crumbs(im,t,eat)
    vy=116; vessel(im,vy,34,t,56)
    red=.12*(math.sin(t*9)>0)*(t<2.4); dith(im,np.where(YY>150,red,0),(255,60,70))
    for i in range(7):
        t0=.25+i*.2; q=t-t0
        if q<0: continue
        x0=40+i*32; tx,ty=60+((i*67)%160),200+((i*53)%130); p=eout(q/1.0)
        x,y=lerp(x0,tx,p),lerp(vy+20,ty,p)+3*math.sin(t*5+i); 
        if t>3.9: y-=0
        neutro(im,x,y,13,t,i,'angry' if t<3 else 'ok')
    if t>1.9:
        for i,(ax,ay,bx,by,cx_,cy) in enumerate(((-30,230,96,214,176,262),(300,310,196,286,100,322),(-30,350,70,300,150,220))):
            q=t-1.9-i*.25
            if q<=0: continue
            p=prog(q,0,.9); p2=ease(prog(q,1.,2.6)); x=lerp(lerp(ax,bx,eout(p)),cx_,p2); y=lerp(lerp(ay,by,eout(p)),cy,p2)+2*math.sin(t*6+i); dr=0 if (cx_>bx) else math.pi
            macro(im,x,y,25,t,i,dr)
            if int(t*6+i)%3==0: text(im,x+(28 if dr==0 else -28),y-26,'NYAM',(255,210,122),'ps2p',8,1,'c')
    im=shift(im,6); timelab(im,'>>','BEBERAPA JAM')
    if t<2: text(im,135,107,'NEUTROFIL: UNIT DARURAT',(214,205,240),'ps2p',8,1,'c')
    elif t<5: text(im,135,107,'MAKROFAG: TUKANG BERSIH-BERSIH',(255,210,122),'ps2p',8,1,'c')
    if t>3.3: big(im,366,['+ BENGKAK'],t,3.3,[(255,176,188)])
    return im
def S_nerve(t):
    """3.5s: chemicals sensitise nerve"""
    al=t>2.0; im=tearbg(t,1.,TE,wave=.8+al*1.2); im=(im*.62).astype(np.uint8)
    P=[(280,96),(236,130),(206,176),(170,212),(135,240)]; col=RED if al and int(t*5)%2 else YEL
    for br in ([(170,212),(120,190),(74,196),(40,176)],[(135,240),(92,262),(60,300),(24,310)],[(135,240),(160,290),(150,336),(176,372)],[(206,176),(232,236),(226,290),(252,326)]): nerve(im,br,col,3.4,t*1.6 if al else None); ball(im,*br[-1],7,col)
    nerve(im,P,col,6,t*2 if al else None); s=1+.08*math.sin(t*30)*al; blob(im,135,240,40*s,col,t*(4 if al else 1),7,.05); face(im,135,234,2.6,'pain' if al else('ok' if t<.9 else 'scared'),t)
    rg=np.random.RandomState(9)
    for k in range(18):
        a=rg.uniform(0,6.28); q=(t*.55+rg.rand())%1 if t>.3 else 0; d=lerp(150,42,q); x,y=135+math.cos(a)*d,240+math.sin(a)*d*1.05
        if t>.3+rg.rand()*.4: ball(im,x,y,4.4,ramp('4a2f86','7a48c0','a873f0','dcc0ff') if k%2 else ramp('8a2a10','d04a1c','ff7a34','ffc890'))
    timelab(im,'>>','HARI 1-3')
    if not al:
        for dx,dy,c in ((0,0,1),(9,5,0),(1,11,0)): ball(im,86+dx+math.sin(t*4),146+dy,4.4,ramp('4a2f86','7a48c0','a873f0','dcc0ff') if c else ramp('8a2a10','d04a1c','ff7a34','ffc890'))
        label(im,'BRADIKININ + NGF',120,106,88,140,t,.35,3,(220,192,255))
    if not al: label(im,'SARAF',76,362,122,276,t,.15,3,(255,240,154))
    if al:
        for i in range(3): r=(t*70+i*30)%90+44; m=np.abs(np.hypot(XX-135,YY-240)-r)<1.2; im[m]=(255,120,110)
        big(im,110,['SARAF JADI','SUPER PEKA!'],t,2.0,[(255,255,255),(255,127,116)])
        im=np.roll(im,int(2*math.sin(t*70)),1)
    return im
CH=ramp('6b1226','b01f30','e8404a','ff8a7a')
def chair(im,x,y):
    for dx,tx in ((-20,-25),(18,23)): caps(im,[((x+dx,y),(x+tx,y+58),3.6,3)],CH,lum=-.2)
    caps(im,[((x-24,y-2),(x-32,y-64),4,4)],CH); 
    for k in (16,30,44,58): caps(im,[((x-26-k*.12,y-k),(x-14-k*.12,y-k-1),3,3)],CH)
    caps(im,[((x-24,y),(x+24,y),4.6,4.6)],CH)
def S_chair(t):
    """3.0s: attempts to sit"""
    im=shift(house(),34); rect(im,0,378,W,H,(150,96,72)); 
    for y in range(378,H,17): rect(im,0,y,W,y+1,(116,68,56))
    for i,y in enumerate(range(378,H,17)): 
        for x in range((i%2)*30,W,60): rect(im,x,y,x+1,y+17,(116,68,56))
    rect(im,0,374,W,379,(214,196,170)); ball(im,112,400,62,ramp('6e4434','6e4434','6e4434','6e4434'),ol=None,ry=7)
    q=ease(prog(t,.1,1.55)); hit=t>=1.75; sh=math.sin(t*66)*(1.8*q if not hit else 1.2); drop=eout(prog(t,1.62,1.75)); jump=math.sin(prog(t,1.78,2.35)*3.14)*30; hy=lerp(lerp(302,322,q),332,drop)-jump
    chair(im,104,342); hx_=lerp(122,106,max(q*.7,drop)); lean=lerp(.2,.62,q) if not hit else -.05
    hands=[(hx_+44,hy-34+sh),(hx_+46,hy-28-sh)] if not hit else [(hx_-30,hy-84),(hx_+46,hy-44+3*math.sin(t*40))]
    r=hero(im,(hx_+sh*.4,hy),lean,[(136,387-jump*.4),(148,390-jump*.4)],hands,'pain' if not hit else 'scream',t,1,1.,(sh*.5,0),jit=sh*1.4); sweat(im,r['hd'][0],r['hd'][1]-12,t,5,6)
    krek(im,196,322,t,1.75,'ADUH!!',(255,127,116))
    timelab(im,'>>','HARI 1-3')
    # pain meter
    v=clamp(.35+.35*q+.3*drop); rrect(im,28,150+48,42,338,GREY); rect(im,30,200,40,336,(20,22,30)); top=336-136*v+math.sin(t*30)*1.5; n=np.arange(int(top),336)
    for y in n: im[max(200,y),30:40]=RED[2] if y<244 else ORNG[2] if y<290 else GREEN[2]
    text(im,37,186,'PEGAL',(255,255,255),'ps2p',8,1,'c'); 
    if hit: big(im,110,['PUNCAK PEGAL','HARI KE 1-3'],t,1.75,[(255,255,255),(255,127,116)])
    else: text(im,135,110,'MISI: DUDUK.',(255,255,255),'ps2p',16,1,'c',OUT,2)
    if hit and t<2.1: im=np.roll(im,int(5*math.sin(t*80)*(1-prog(t,1.75,2.1))),0)
    return im
def S_fix(t):
    """4.5s satellite cells rebuild"""
    he=ease(prog(t,.6,3.0)); tr={k:(a,b,he) for k,(a,b,_) in TE.items()}; done=t>3.1
    im=tearbg(t,1-ease(prog(t,.3,2.6)),tr if not done else None,wave=.5)
    if done:
        g=prog(t,3.1,3.5); 
        for i in (2,3,4): fibers(im,128+i*45-3*g,[40+6*g],1.,i*17+t*2,.5,t+i,seed=2+i,R=ramp('6a1026','a82234','dc3e44','ff6c5c','ffb48c'))
        a=(t-3.1)*300-60; m=np.abs(XX+(YY-240)*.5-a)<9; m&=(YY>214)&(YY<356); im[m]=np.minimum(255,im[m].astype(int)+90).astype(np.uint8)
        for k in range(7): 
            x,y=30+k*36,226+(k*47)%130; r=4+3*math.sin(t*9+k*2); 
            if r>2: spark(im,x,y,r,(255,240,160),n=4,inner=.25,ol=None)
    vessel(im,116,34,t,40)
    for i,(x,y,f,ax) in enumerate(((78,226,1,-40),(196,238,-1,310),(66,292,1,-40),(206,300,-1,310),(94,336,1,-40))):
        q=eout(prog(t,.05+i*.12,.7+i*.12)); X=lerp(ax,x,q); hm=(t*2+i*.31)%1; hm=eout(hm*2.4) if hm<.42 else 1-ease((hm-.42)/.58)
        if done: Y=y-abs(math.sin(t*8+i))*9; hm=0
        else: Y=y+2*math.sin(t*6+i)
        satel(im,X,Y,17,t,i,hm if q>.9 or 1 else None,f)
        if not done and q>=1 and (t*2+i*.31)%1<.16+.26 and (t*2+i*.31)%1>.34: spark(im,X+f*36,Y+10,8,(255,214,60),n=6,rot=t*9)
    im=shift(im,6); timelab(im,'>>','BEBERAPA HARI KEMUDIAN')
    if t<3.1: text(im,135,107,'SEL SATELIT: TIM RENOVASI',(123,232,216),'ps2p',8,1,'c')
    else: big(im,366,['+ LEBIH TAHAN'],t,3.1,[(255,214,60)])
    return im
def S_win(t):
    """5.0s: strut down; punchline"""
    im=house().copy(); put_stairs(im)
    for x in range(8,W+60,30): yy=262+(max(0,x-40))*36/44; pline(im,[(x,yy-66),(x,yy)],(120,66,36),3)
    pline(im,[(-5,196),(38,196),(W+20,196+(W-20)*36/44)],OUT,8); pline(im,[(-5,197),(38,197),(W+20,197+(W-20)*36/44)],(196,122,64),5); pline(im,[(-5,197),(38,197),(W+20,197+(W-20)*36/44)],(236,170,96),2)
    cat(im,226,stair_y(226),0,-1)
    # steps every .5s, 3 steps then freeze
    n=3; k=min(t/.5,n); i=int(min(k,n-1)); p=ease(k-i) if k<n else 1
    fx=lambda j:(44+44*(j)-4 if j>0 else 34, 251+36*j)
    A=fx(i); B=fx(i+1); C=fx(i-1) if i>0 else (22,251); lift=math.sin(p*3.14)*16
    # near foot moves on even steps, far foot on odd
    mv=(lerp(C[0],B[0],p),lerp(C[1],B[1],p)-lift); st=A
    feet=[st,mv] if i%2==0 else [mv,st]; mid=((A[0]+(mv[0]))/2,max(A[1],0)); hip=(lerp(A[0],B[0],p*.8)-2 if 1 else 0, lerp(A[1],B[1],p)-60-abs(math.sin(p*3.14))*3)
    if t>=1.5: hip=((feet[0][0]+feet[1][0])/2+2,min(feet[0][1],feet[1][1])-30)
    hip=fit((hip[0]+(5 if t>=1.5 else 0),hip[1]),feet)
    low=t>=3.0; a=math.sin(t*6.28)*16; hands=[(hip[0]+16-a,hip[1]+2),(hip[0]+16+a,hip[1]+4)]; fc='cool'
    if t>=1.5 and not low: hands=[(hip[0]-16,hip[1]-6),(hip[0]+32,hip[1]-64)]
    if low: fc='shock' if t<4.0 else 'pain'; s=math.sin(t*70)*ease(prog(t,3.9,4.4))*1.8; hands=[(hip[0]+18,hip[1]+6),(hip[0]+24,hip[1]+2)]
    else: s=0
    r=hero(im,(hip[0]+s*.4,hip[1]),.02 if not low else .16,feet,hands,fc,t,1,1.,(0,0),jit=s*1.4)
    if low: 
        q=eout(prog(t,3.0,3.4)); gx,gy=r['hd'][0]+10+q*30,r['hd'][1]-2+q*70+30*q*q
        if q<1: rrect(im,gx-9,gy-2,gx-1,gy+4,NAVY); rrect(im,gx+2,gy-2,gx+9,gy+4,NAVY)
        sweat(im,r['hd'][0],r['hd'][1]-12,t,4,3) if t>3.5 else 0
    if t>4.2: krek(im,r['k'][1][0]+30,r['k'][1][1]-4,t,4.25,'KREK')
    if .2<t<2.8:
        for j in range(5): x,y=r['hd'][0]-34+j*17,r['hd'][1]-24-((j*7)%12)*.6; q=3+2.5*math.sin(t*10+j*2); spark(im,x,y,q,(255,240,160),n=4,inner=.25,ol=None) if q>1.5 else 0
    im=shift(im,36); timelab(im,'>>','H+1 LEG DAY BERIKUTNYA')
    if t<2.7: big(im,110,['OTOT ADAPTASI','PEGAL BERKURANG'],t,.35,[(255,255,255),(200,255,134)],size=16)
    if t>=2.85: bubble(im,190,132,['BRO,','LEG DAY LAGI','YUK BESOK?'],t,2.85,(46,16))
    return im
CUTS=[(S_stairs,3.5),(S_rew,1.0),(S_gym,4.0),(S_tissue,2.5),(S_sarco,4.0),(S_lab,4.5),(S_clean,5.0),(S_nerve,3.5),(S_chair,3.0),(S_fix,4.5),(S_win,5.0)]
def frame(T):
    a=0
    for f,d in CUTS:
        if T<a+d or f is S_win:
            HUD[0]=None; return np.array(f(min(T-a,d)))
        a+=d
TOTAL=sum(d for _,d in CUTS)
def brand(im):
    """frame asli -> 1080x1920 plus tanda merek (letak dan ukuran dari ../../merek/merek.py)"""
    I=Image.fromarray(im).resize((W*4,H*4),0).convert('RGBA'); ov=Image.new('RGBA',I.size,(0,0,0,0)); merek.mark(ov)
    if HUD[0]: merek.time_marker(ov,*HUD[0],col=(255,214,60))
    return Image.alpha_composite(I,ov).convert('RGB')
