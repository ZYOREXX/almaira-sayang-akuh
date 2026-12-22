"""Episode 2: kram saat olahraga. Reuses the pixel engine, hero and brand HUD of episode 1."""
import os, sys, math
SRC=os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(SRC,'..','..','pegal-leg-day','src'))
from scenes import *

WHT=(255,255,255); GOLD=(255,214,60); CORAL=(255,127,116); MINT=(123,232,216); LIME=(200,255,134); DIM=(150,166,196)
GLASS=ramp('1f5f9a','3f9ad8','7fd0ff','e0f6ff')
PLASTIC=ramp('5a7ab0','8fb4e0','c8e6ff','ffffff')
TENDON=ramp('8a8fa8','b8c2d8','e9eef8','ffffff')
CRAMP=ramp('5a1226','8e2233','bb3a40','e06055')
GROUND=392
def blink(t): return int(t*5)%2==0          # 2.5 flashes/s, below the 3/s photosensitivity limit
def say(im,y,s,c=WHT,x=135): text(im,x,y,s,c,'ps2p',8,1,'c')

# ================================================================ props
@lru_cache(None)
def court(banner=True):
    im=vgrad(['161a38','232a55','30407a'],60,300)
    for x in (34,135,236):
        dith(im,np.where((np.abs(XX-x)<(YY-66)*.3+14)&(YY>66)&(YY<250),.09,0),(150,170,235)); rect(im,x-16,56,x+16,64,(230,236,255))
    rg=np.random.RandomState(11)
    for row,y in enumerate((216,234,252)):
        rect(im,0,y+5,W,y+20,(38,42,76)); rect(im,0,y+5,W,y+7,(70,76,120))
        for x in range(-4+(row%2)*8,W+10,16):
            R=[SKIN,TEAL,YEL,PINK,LAV][rg.randint(5)]; ball(im,x+rg.randint(-2,3),y+rg.randint(-2,3),5.5,R,lum=-.45)
    if banner: rrect(im,30,192,240,206,NAVY); text(im,135,196,'FUTSAL ANTAR KAMPUS',LIME,'ps2p',8,1,'c',None)
    rect(im,0,268,W,292,(214,220,238))
    for x in range(0,W,54): rect(im,x,270,x+27,292,(188,196,222))
    rect(im,0,292,W,295,OUT)
    f=vgrad(['2f9a7c','27856c','1d6a57'],295,H); im[295:]=f[295:]
    rect(im,0,318,W,320,(214,240,232))
    q=np.hypot(XX-60,(YY-398)*3.0); im[(np.abs(q-78)<2.2)&(YY>322)]=(214,240,232)
    for _ in range(520): x,y=rg.randint(0,W),rg.randint(322,H); im[y,x]=(54,170,140) if rg.rand()<.5 else (24,96,80)
    return im
def goal(im,x=224,y=298):
    for i in range(0,60,7): line(im,(x+i,y),(x+i,y+86),(150,170,200))
    for j in range(0,88,8): line(im,(x,y+j),(x+60,y+j),(150,170,200))
    caps(im,[((x,y),(x,y+90),3,3),((x,y),(x+70,y),3,3)],ramp('8a2a10','d04a1c','ff7a34','ffc890'))
def arena(banner=True):
    im=court(banner).copy(); goal(im); return im
def soccer(im,x,y,r=9,rot=0.):
    D=ramp('1a0e1a','1a0e1a','2a1e30','3a2e44'); ball(im,x,y,r,WHITE,lum=.3); ball(im,x+math.cos(rot)*1.5,y+math.sin(rot)*1.5,r*.3,D,ol=None)
    for k in range(3): a=rot+k*2.09; ball(im,x+math.cos(a)*r*.72,y+math.sin(a)*r*.72,r*.2,D,ol=None)
def muscle(im,cx,cy,L,th,knot=0.,red=False,t=0.,ang=0.):
    """spindle-shaped belly of 4 bundles + tendons; knot 0..1 = cramped"""
    R=RED if red else CRAMP; ca,sa=math.cos(ang),math.sin(ang); P=lambda u,v:(cx+ca*u-sa*v,cy+sa*u+ca*v); half=L/2*(1-.2*knot)
    caps(im,[(P(-L*.66,0),P(-half+4,0),th*.09,th*.15)],TENDON); caps(im,[(P(half-4,0),P(L*.66,0),th*.15,th*.09)],TENDON)
    for s in (-1.5,-.5,.5,1.5):
        pts=[]
        for i in range(11):
            u=-1+.2*i; b=math.cos(u*math.pi/2); v=s*th*.21*b*(1+.55*knot)+knot*th*.07*math.sin(u*8+s*2.3+t*38)*b
            pts.append((P(u*half,v),th*(.065+.085*b*(1+.45*knot))))
        caps(im,[(a[0],c[0],a[1],c[1]) for a,c in zip(pts,pts[1:])],R)
    for i in range(1,8):
        u=-1+.25*i; b=math.cos(u*math.pi/2); line(im,P(u*half,-th*.3*b*(1+.5*knot)),P(u*half+knot*4,th*.3*b*(1+.5*knot)),R[1])
    if knot>.6: pline(im,[P(-8,-4),P(-2,-8),P(7,-3),P(4,5),P(-4,4),P(-1,0)],(60,8,20),2)
def zaps(im,cx,cy,r,t,c=GOLD,n=5):
    for k in range(n):
        a=k*6.283/n+.5+(int(t*5)%2)*.22; p=lambda d,o:(cx+math.cos(a)*d-math.sin(a)*o,cy+math.sin(a)*d+math.cos(a)*o)
        pts=[p(r,0),p(r+4,3),p(r+7,-3),p(r+12,0)]; pline(im,pts,OUT,3); pline(im,pts,c,2)
def inset(im,cx,cy,r,knot,red,t,src=None,p=1.):
    """magnifier circle showing the calf muscle"""
    if p<=0: return
    r=r*back(p)
    if src:
        a=math.atan2(src[1]-cy,src[0]-cx); e=(cx+math.cos(a)*r,cy+math.sin(a)*r); line(im,e,src,OUT,3); line(im,e,src,GOLD,1)
    ball(im,cx,cy,r+3,YEL); ball(im,cx,cy,r,ramp('241022','241022','241022','241022'),ol=None)
    if p>.7:
        muscle(im,cx,cy,r*1.2,r*.82,knot,red,t)
        if red: zaps(im,cx,cy,r*.66,t,CORAL,6)
def bottle(im,x,y,s=1.,fill=.7,mood=None,t=0.,ang=0.):
    ux,uy=math.sin(ang),-math.cos(ang); P=lambda d:(x+ux*d*s,y+uy*d*s)
    caps(im,[(P(-20),P(10),13*s,13*s),(P(10),P(23),13*s,6*s),(P(23),P(29),6*s,6*s)],PLASTIC)
    if fill>.03: caps(im,[(P(-20),P(-20+28*fill),10*s,10*s)],GLASS)
    caps(im,[(P(31),P(35),7*s,7*s)],TEAL)
    if mood: face(im,x+ux*4*s,y+uy*4*s,s*1.15,mood,t)
def cross(im,x,y,r,p,w=8):
    if p<=0: return
    k=back(p); caps(im,[((x-r*k,y-r*k),(x+r*k,y+r*k),w,w),((x+r*k,y-r*k),(x-r*k,y+r*k),w,w)],RED)
def check(im,x,y,p=1.):
    if p<=0: return
    k=back(p); pts=[(x-6*k,y),(x-2*k,y+5*k),(x+7*k,y-6*k)]; pline(im,pts,OUT,5); pline(im,[(a+1,b+1) for a,b in pts],(108,214,72),3)
def octa(im,x,y,r,c):
    P=lambda R:[(x+R*math.cos(math.pi/8+i*math.pi/4),y+R*math.sin(math.pi/8+i*math.pi/4)) for i in range(8)]
    poly(im,P(r+2),OUT); poly(im,P(r),c)
def stamp_red(im,lines,cx,cy,k,ang=-.14):
    w=max(tw(s,'ps2p',16) for s in lines)+22; h=len(lines)*20+14; A=np.ones((h,w),np.uint8); A[:3]=2; A[-3:]=2; A[:,:3]=2; A[:,-3:]=2
    for i,s in enumerate(lines):
        m=tmask(s,'ps2p',16); x=(w-m.shape[1])//2; y=9+i*20; A[y:y+m.shape[0],x:x+m.shape[1]][m]=2
    u=((XX-cx)*math.cos(ang)+(YY-cy)*math.sin(ang))/k+w/2; v=(-(XX-cx)*math.sin(ang)+(YY-cy)*math.cos(ang))/k+h/2
    ok=(u>=0)&(u<w)&(v>=0)&(v<h); C=np.zeros((H,W),np.uint8); C[ok]=A[v[ok].astype(int),u[ok].astype(int)]
    p=C==1; im[p]=(im[p]*.15+np.array((250,240,226))*.85).astype(np.uint8); im[C==2]=(214,40,56)

# ================================================================ hero poses
def runner(im,x,t,f=1,fc='smug',lean=.3,g=GROUND-8):
    ph=t*10; feet=[(x+f*math.cos(ph+k)*28,g-max(0,-math.sin(ph+k))*26) for k in (math.pi,0)]
    hip=fit((x,g-62+abs(math.sin(ph))*3),feet); sw=math.cos(ph)*20
    return hero(im,hip,lean,feet,[(hip[0]+f*(10+sw),hip[1]-16-abs(sw)*.2),(hip[0]+f*(10-sw),hip[1]-16-abs(sw)*.2)],fc,t,f,1.)
def fallen(im,x,t,shake=1.,fc='scream',g=GROUND-6):
    """on the floor holding the calf; returns (rig, calf point)"""
    hip=(x,g-10); far=(x+50,g); near=(x+52,g-22+math.sin(t*34)*1.5*shake)
    kn,an=ik((hip[0]+3,hip[1]),near,34,33,-1); calf=L2(kn,an,.42)
    r=hero(im,(hip[0]+math.sin(t*50)*shake,hip[1]),.2,[far,near],[(calf[0]-3,calf[1]),(calf[0]+2,calf[1]+3)],fc,t,1,1.)
    if blink(t) and shake>0: ball(im,calf[0]+2,calf[1]+7,5.5,RED)
    return r,calf

# ================================================================ scenes (t = local time)
KICK=1.25
def K_hook(t):
    """3.5s: calf locks right before the shot"""
    im=arena()
    if t<KICK:
        x=lerp(30,90,ease(prog(t,0,.95))); bx=lerp(84,138,ease(prog(t,0,.95))); soccer(im,bx,GROUND-6,9,bx*.2)
        if t<.9: runner(im,x,t,1,'smug',.28)
        else:
            w=ease(prog(t,.9,1.2)); feet=[(x+16,GROUND-8),(lerp(x+10,x-38,w),lerp(GROUND-8,GROUND-40,w))]; hip=fit((x,GROUND-70),[feet[0]])
            hero(im,hip,lerp(.2,.05,w),feet,[(hip[0]+40,hip[1]-36),(hip[0]-28,hip[1]-24)],'strain',t,1,1.)
    else:
        q=t-KICK; d=eout(prog(q,0,.28)); soccer(im,138+58*eout(prog(q,.15,1.9)),GROUND-6,9,q*3*(1-prog(q,.15,1.9)))
        if d<1:
            hip=(lerp(90,86,d),lerp(GROUND-70,GROUND-18,d))
            hero(im,hip,lerp(.05,.2,d),[(108,GROUND-8),(lerp(52,138,d),lerp(GROUND-40,GROUND-28,d))],[(hip[0]+10,hip[1]-18),(hip[0]+38,hip[1]-10)],'scream',t,1,1.)
        else:
            r,calf=fallen(im,86,t,1.,'scream' if q<1.2 else 'pain'); sweat(im,r['hd'][0],r['hd'][1]-10,t,4,3)
            inset(im,188,216,44,1.,blink(t),t,(calf[0]+8,calf[1]-2),prog(t,1.8,2.05))
    krek(im,178,314,t,KICK,'KRAM!!',CORAL)
    if KICK<=t<KICK+.35: im=np.roll(im,int(6*math.sin(t*80)*(1-prog(t,KICK,KICK+.35))),1)
    timelab(im,'>','MENIT 59'); big(im,107,['MAU CETAK GOL,'],t,-.3,[WHT]); big(im,129,['BETIS KRAM!'],t,KICK,[CORAL])
    return im
def K_bottle(t):
    """4.0s: drink, still cramping, bottle gets crossed out"""
    im=arena(); r,calf=fallen(im,86,t+3.5,.7,'pain')
    inset(im,188,216,44,1.,blink(t),t,(calf[0]+8,calf[1]-2))
    if t<1.1:
        cx_=lerp(300,206,eout(prog(t,0,.8))); cat(im,cx_,GROUND,t if t<.8 else 0,-1); bottle(im,cx_-38,GROUND-18,.6,.8)
        bubble(im,180,316,'MINUM DULU!',t,.35,(8,14))
    else:
        cat(im,206,GROUND,0,-1); mouth=(r['hd'][0]+12,r['hd'][1]+12)
        bottle(im,mouth[0]+19,mouth[1]-8,.62,max(.04,.8-(t-1.1)*.8),None,t,-2.0)
    if 1.7<t<2.5: bubble(im,80,268,'MASIH KRAM..',t,1.7,(8,12))
    timelab(im,'>','MENIT 59')
    if t>=2.3:
        im=(im*.3).astype(np.uint8); d=eout(prog(t,2.3,2.48)); y=lerp(-60,262,d); bottle(im,135,y,2.4,.7,'shock' if t>2.65 else 'ok',t)
        cross(im,135,y-4,62,prog(t,2.65,2.83),9)
        if 2.65<=t<3.0: im=np.roll(im,int(5*math.sin(t*90)*(1-prog(t,2.65,3.0))),1)
        big(im,107,['BUKAN CUMA'],t,2.7,[WHT]); big(im,129,['KURANG MINUM!'],t,2.85,[GOLD])
    return im
def K_rew(t):
    """1.0s"""
    im=K_bottle(max(0,2.0-t*4)) if t<.5 else K_match(max(0,3.6-(t-.5)*7),True)
    im=vhs(im,t); rect(im,0,60,W,102,BASE); timelab(im,'<<','MUNDUR 1 JAM'); return im
def K_match(t,bare=False):
    """4.0s: an hour of play, drinks regularly, fatigue climbs"""
    im=arena(); x=135+58*math.sin(t*1.7); f=1 if math.cos(t*1.7)>=0 else -1; tired=ease(prog(t,.2,3.6))
    soccer(im,x+f*44+math.sin(t*10)*6,GROUND-6,9,x*.25)
    r=runner(im,x,t,f,'smug' if tired<.45 else 'strain' if tired<.82 else 'pain',.28+.12*tired)
    if tired>.3: sweat(im,r['hd'][0],r['hd'][1]-10,t,int(2+4*tired),5)
    if bare: return im
    rrect(im,95,103,175,137,NAVY); text(im,135,108,'MENIT',DIM,'ps2p',8,1,'c',None); text(im,135,119,'%02d'%(1+int(58*ease(prog(t,0,3.4)))),GOLD,'ps2p',16,1,'c',None)
    if t<2.6:
        for x_,t0 in ((76,.7),(135,1.4),(194,2.1)):
            bottle(im,x_,160,.55,.85 if t<t0 else .15); check(im,x_+9,170,prog(t,t0,t0+.2))
        if t>.9: say(im,180,'MINUM? RAJIN!',LIME)
    else: big(im,148,['TAPI GAS TERUS','TANPA JEDA!'],t,2.6,[WHT,CORAL])
    rrect(im,16,236,28,334,GREY); rect(im,18,238,26,332,(20,22,30)); top=int(332-94*(.12+.88*tired))
    for y in range(top,332): im[y,18:27]=RED[2] if y<266 else ORNG[2] if y<300 else GREEN[2]
    text(im,12,222,'LELAH',WHT,'ps2p'); timelab(im,'>>','1 JAM MAIN')
    return im
def K_zoom(t):
    """2.5s: the calf is wired to the spinal cord"""
    im=vgrad(['0c1430','142048','1c2c5e'])
    for y in range(6,H,18): rect(im,0,y,W,y+1,(26,40,82))
    bone=ramp('2a3a66','3a5088','5a74b0','8aa4d8')
    caps(im,[((150,230),(112,312),20,14),((112,312),(140,390),13,8),((140,390),(174,398),8,6)],bone)
    for i in range(6): y=156+i*14; rrect(im,196+i//2,y,224+i//2,y+9,ramp('6a6a8a','a8a8c8','d8d8f0','ffffff'))
    nerve(im,[(202,212),(176,224),(150,246),(120,296),(106,326),(104,346)],YEL,2.4,t*1.2)
    muscle(im,108,352,50,30,0,False,t,1.22)
    z=prog(t,2.05,2.5)
    if z<=0: label(im,'SARAF PUSAT',184,258,208,238,t,.3,9,(255,240,154)); label(im,'OTOT BETIS',60,296,98,340,t,.55,9,CORAL)
    if z>0:
        k=1+9*z*z; ys=np.clip(204+(YY-204-36*z)/k,0,H-1).astype(int); xs=np.clip(212+(XX-212+77*z)/k,0,W-1).astype(int); im=im[ys,xs]
    timelab(im,'>','PELAN'); big(im,107,['OTOT CUMA','NURUT SARAF'],t,.1,[WHT,GOLD]) if t<2.2 else 0
    return im
def sleepy(im,x,y):
    for sd in (-1,1): pline(im,[(x+sd*8-4,y-2),(x+sd*8,y+1),(x+sd*8+4,y-2)],OUT,2)
    ball(im,x,y+10,3,ramp('5a1022','5a1022','7a1a30','7a1a30'),ry=4)
def K_control(t):
    """8.0s: spindle = gas, Golgi = brake; fatigue breaks the balance"""
    im=vgrad(['1a0c2c','2a1444','3a1c58','2a1444'])
    for y in range(8,H,24):
        for x in range((y//24%2)*16,W,32): rect(im,x,y,x+2,y+2,(84,52,124))
    tired=t>=3.0; cramp=t>=5.0; gas=(t%1.5)<.75 if not tired else True; rem=(not gas) and not tired
    jit=math.sin(t*55)*(2.2 if cramp else 1.2 if tired else 0)
    nerve(im,[(62,236),(84,220),(108,234),(135,240)],ORNG if gas else GREY,3,t*(3 if tired else 1.6) if gas else None)
    nerve(im,[(208,236),(188,258),(162,246),(135,240)],TEAL if rem else GREY,3,t*1.6 if rem else None)
    out=RED if cramp else YEL
    nerve(im,[(135,240),(152,284),(130,304),(135,332)],out,4,t*(3.2 if cramp else 1.4) if (gas or cramp) else None)
    k=1. if cramp else (.18*max(0,math.sin(t*22)) if tired else (.4*math.sin(math.pi*(t%1.5)/.75) if gas else 0.))
    muscle(im,135,348,130,46,k,cramp and blink(t),t)
    blob(im,135+jit,240,32,out,t*(4 if cramp else 1),7,.05); face(im,135+jit,235,2.1,'pain' if cramp else 'scared' if tired else 'ok',t)
    sx=54+(math.sin(t*40)*3 if tired else 0); up=8 if gas else 0
    blob(im,sx,236,24,ORNG,t,3,.07); face(im,sx,232,1.7,'angry' if tired else 'happy' if gas else 'ok',t)
    caps(im,[((sx,212),(sx,196-up),2.5,2.5)],GREY); rrect(im,sx-19,178-up,sx+19,198-up,GREEN if gas else GREY); text(im,sx,184-up,'GAS',WHT,'ps2p',8,1,'c')
    asleep=t>=3.4; dy=16*ease(prog(t,3.2,3.8))
    blob(im,210,236,24,TEAL,t*(.3 if asleep else 1),4,.07)
    if asleep: sleepy(im,210,232)
    else: face(im,210,232,1.7,'happy' if rem else 'ok',t)
    ry_=186+dy-(8 if rem else 0); caps(im,[((210,212+dy*.4),(210,ry_+12),2.5,2.5)],GREY); octa(im,210,ry_,17,(214,40,56) if not asleep else (110,70,90)); text(im,210,ry_-4,'REM',WHT,'ps2p',8,1,'c')
    if asleep and not cramp:
        for k_ in range(3): p=(t*.8+k_/3)%1; text(im,230-p*4,224-p*56,'z' if p<.5 else 'Z',MINT,'ps2p',8,1,'c')
    say(im,268,'SPINDEL',(255,190,120),54); say(im,279,'= GAS',(255,190,120),54); say(im,268,'GOLGI',MINT,210); say(im,279,'= REM',MINT,210)
    if cramp: zaps(im,135,348,34,t,GOLD,6)
    krek(im,196,312,t,5.05,'KRAM!',CORAL)
    if 5.0<=t<5.5: im=np.roll(im,int(6*math.sin(t*90)*(1-prog(t,5.0,5.5))),1)
    timelab(im,'>','SUPER PELAN')
    if t<3.0:
        big(im,107,['SARAF OTOT','DIJAGA 2 SENSOR'],t,.1,[WHT,GOLD])
        if t>.5: say(im,154,'GAS: AYO KONTRAKSI!' if gas else 'REM: CUKUP, KENDUR!',(255,190,120) if gas else MINT)
    elif t<5.0:
        big(im,107,['OTOT LELAH...'],t,3.0,[CORAL]); say(im,132,'GAS MAKIN NGEGAS,'); say(im,144,'REM MALAH NGANTUK',MINT)
    else:
        big(im,107,['SARAF NEMBAK','TERUS = KRAM!'],t,5.0,[WHT,CORAL])
        if t>5.8: say(im,154,'TEORI UTAMA, BELUM FINAL',DIM)
    return im
def labbg():
    im=vgrad(['20303c','2a3e4a','334a56'])
    for i,y in enumerate(range(166,390,28)): rect(im,0,y,W,y+1,(70,98,108))
    rect(im,0,392,W,H,(24,32,42)); rect(im,0,390,W,393,(90,118,126)); return im
def K_suspect(t):
    """6.0s: dehydration in the line-up"""
    im=labbg()
    for i,y in enumerate(range(166,390,28)): text(im,8,y-9,str(160-i*10),(110,144,150),'ps2p',8,1,'l',None)
    if t<2.3:
        m=np.abs(XX-135)<YY*.33+12; dith(im,np.where(m,.2,0),(236,236,170)); im[~m]=(im[~m]*.55).astype(np.uint8)
    ball(im,135,392,48,ramp('141c26','141c26','141c26','141c26'),ol=None,ry=6)
    y=308+(1.5*math.sin(t*40) if t<2.3 else 0); bottle(im,135,y,2.4,.35,'scared' if t<3.7 else 'happy',t)
    rrect(im,95,y+18,175,y+38,ramp('5a6480','aab4cc','f4f4ea','ffffff')); text(im,135,y+24,'DEHIDRASI',OUT,'ps2p',8,1,'c',None)
    for sd in (-1,1): ball(im,135+sd*40,y+28,6,TEAL)
    if t<2.3: sweat(im,135,y-60,t,4,2)
    if .6<t<.72 or 1.5<t<1.6: im=np.minimum(255,im.astype(int)+100).astype(np.uint8)
    timelab(im,'>','CEK FAKTA')
    if t<2.3: big(im,107,['TERSANGKA:','KURANG MINUM?'],t,.05,[WHT,GOLD])
    else:
        say(im,104,'210 TRIATLET IRONMAN, KRAM'); say(im,117,'ATAU TIDAK: CAIRAN DAN'); say(im,130,'ELEKTROLITNYA MIRIP!',GOLD) if t>3.0 else 0
        say(im,146,'(SCHWELLNUS DKK., 2011)',DIM)
    if t>=3.8: stamp_red(im,['BUKAN PELAKU','TUNGGAL!'],135,214,lerp(2.4,1,prog(t,3.8,3.95)))
    return im
def card(im,y0,y1):
    rrect(im,16,y0,232,y1,ramp('17242e','22333f','2c4150','3b5768'))
def K_drink(t):
    """3.5s: water still matters, both ways"""
    im=labbg(); timelab(im,'>','CEK FAKTA'); big(im,107,['AIR TETAP','PENTING!'],t,0,[WHT,MINT])
    card(im,158,250); bottle(im,52,206,1.0,.8,'happy',t)
    rrect(im,76,210,94,236,ramp('5a6480','aab4cc','e9eef8','ffffff')); rect(im,78,204,93,209,GREY[2]); text(im,85,219,'Na',OUT,'ps2p',8,1,'c',None)
    text(im,104,170,'AIR +',WHT,'ps2p'); text(im,104,182,'ELEKTROLIT',WHT,'ps2p'); text(im,104,198,'BISA BANTU',LIME,'ps2p'); check(im,212,201,prog(t,.5,.7))
    say(im,238,'(LAU 2021, 10 ORANG)',DIM,150)
    if t>1.1:
        dx=int(260*(1-eout(prog(t,1.1,1.4)))); o=im.copy(); card(o,262,354)
        for i,x_ in enumerate((34,52,70)): bottle(o,x_,310-(i%2)*6,.85,1.,None,t,(i-1)*.25)
        poly(o,[(52,292),(72,328),(32,328)],OUT); poly(o,[(52,297),(68,325),(36,325)],GOLD); text(o,53,308,'!',OUT,'ps2p',16,1,'c',None)
        text(o,104,274,'AIR PUTIH',WHT,'ps2p'); text(o,104,286,'BERLEBIHAN',WHT,'ps2p'); text(o,104,302,'ITU BAHAYA!',CORAL,'ps2p')
        say(o,340,'(HEW-BUTLER DKK., 2017)',DIM,124)
        if dx:
            im[262:356,dx:]=o[262:356,:W-dx]
        else: im=o
    return im
def jar(im,x,y,s=1.,ang=0.):
    ux,uy=math.sin(ang),-math.cos(ang); P=lambda d,o=0.:(x+ux*d*s-uy*o*s,y+uy*d*s+ux*o*s)
    caps(im,[(P(-10),P(10),13*s,13*s)],ramp('5a7a5a','8ab08a','c0e8c0','f0fff0')); caps(im,[(P(-10),P(3),10*s,10*s)],ramp('4a6a10','6a9a18','94c428','c8f060'))
    caps(im,[(P(-6,-4),P(2,-3),3*s,3*s),(P(-8,4),P(0,5),3*s,3*s)],GREEN); caps(im,[(P(19,-9),P(19,9),3.5*s,3.5*s)],GREY)
def K_pickle(t):
    """4.5s: pickle juice vs water on lab-induced cramps"""
    im=vgrad(['10261f','183a2c','20503a'])
    for y in range(10,H,26):
        for x in range((y//26%2)*20,W,40): rect(im,x,y,x+2,y+2,(52,108,76))
    rect(im,0,394,W,H,(20,34,30)); rect(im,0,391,W,395,(80,130,104))
    sec=134*prog(t,.7,2.5)
    for y0,name,val,R in ((164,'AIR PUTIH',134,GLASS),(206,'AIR ACAR',85,GREEN)):
        text(im,22,y0,name,WHT,'ps2p'); rect(im,21,y0+11,213,y0+29,OUT); rect(im,22,y0+12,212,y0+28,(14,28,24))
        v=min(sec,val); L=int(v*1.42)
        if L>0: rect(im,22,y0+12,22+L,y0+28,R[2]); rect(im,22,y0+12,22+L,y0+15,R[3])
        if v>=val: text(im,22+L-6,y0+16,'%d DTK'%val,WHT,'ps2p',8,1,'r')
    say(im,242,'LAMA KRAM BUATAN DI KAKI',DIM)
    sip=t>.55; hip=(74,372); mouth=(96,330)
    r=hero(im,hip,.12,[(122,386),(128,382)],[(mouth[0]+16,mouth[1]+10),(mouth[0]+20,mouth[1]+6)] if sip else [(108,366),(114,364)],'pain' if .9<t<2.6 else 'smug',t,1,1.)
    if sip: jar(im,r['hd'][0]+34,r['hd'][1]+10,.85,-1.9)
    else: jar(im,120,358,.85)
    bubble(im,178,312,'ASEM!!',t,1.0,(-20,10)) if t<2.6 else 0
    timelab(im,'>','DI LAB')
    if t<2.7:
        big(im,107,['FUN FACT','DARI LAB'],t,0,[GOLD,WHT])
    else:
        say(im,108,'TERLALU CEPAT UNTUK'); say(im,120,'GANTI CAIRAN TUBUH.'); say(im,136,'DIDUGA REFLEKS SARAF!',MINT)
        say(im,148,'(MILLER DKK., 2010)',DIM)
    say(im,266,'BARU UJI LAB, BUKAN OBAT',GOLD) if t>2.7 else 0
    return im
def K_stretch(t):
    """5.0s: gentle static stretch"""
    im=arena(); pull=ease(prog(t,.2,1.4)); lean=.34+.14*pull+.015*math.sin(t*3); hip=(84,376)
    sh=(hip[0]+math.sin(lean)*40,hip[1]-math.cos(lean)*40); hand=(sh[0]+31,sh[1]+27)
    toe=(160-5*pull,377); pline(im,[(hand[0],hand[1]),(toe[0]+2,toe[1]-5),(toe[0]+2,toe[1]+9),(146,390)],OUT,5)
    r=hero(im,hip,lean,[(146,386),(150,383)],[(hand[0]-3,hand[1]),hand],'pain' if t<1.8 else 'strain' if t<3.2 else 'smug',t,1,1.,frot=(-.5*pull,-.5*pull))
    pline(im,[(hand[0],hand[1]),(toe[0]+2,toe[1]-7)],WHT,3); pline(im,[(toe[0]+3,toe[1]-7),(toe[0]+4,toe[1]+8),(148,391)],WHT,3)
    ax=188; pline(im,[(ax,380),(ax-4,362),(ax-18,354)],OUT,5); pline(im,[(ax,380),(ax-4,362),(ax-18,354)],GOLD,3); poly(im,[(ax-27,352),(ax-15,346),(ax-15,362)],GOLD)
    knot=1-ease(prog(t,.9,3.4))
    inset(im,188,232,44,knot,knot>.3 and blink(t),t)
    if knot<.05: check(im,214,262,prog(t,3.4,3.6))
    awake=t>=1.6
    blob(im,58,246,19,TEAL,t,4,.07)
    if awake: face(im,58,243,1.35,'happy',t); octa(im,88,226,12,(214,40,56)); say(im,222,'REM',WHT,89)
    else: sleepy(im,58,243); text(im,80,224-(t*14)%10,'z',MINT,'ps2p')
    bubble(im,70,198,'REM AKTIF!',t,1.7,(-8,12)) if t<3.4 else 0
    say(im,268,'GOLGI',MINT,58)
    timelab(im,'>','SAAT KRAM'); say(im,105,'PERTOLONGAN PERTAMA:',GOLD); big(im,119,['REGANGKAN','PELAN'],t,.05,[WHT,WHT],gap=4)
    if t<3.0: say(im,162,'TARIK JARI KAKI KE ARAHMU')
    else: say(im,162,'SAMPAI KRAMNYA REDA',LIME)
    say(im,176,'(MILLER DKK., 2022)',DIM)
    return im
def K_prevent(t):
    """6.0s: prevention + red flags"""
    im=(court()*.32).astype(np.uint8); timelab(im,'>>','SEBELUM MAIN'); big(im,107,['BIAR NGGAK','KAMBUH'],t,0,[WHT,GOLD])
    for i,(s,t0) in enumerate((('KENALI PEMICUMU',.4),('ATUR TEMPO MAIN',1.0),('MINUM CUKUP, JGN LEBAY',1.6),('PERNAH KRAM? WASPADA',2.2))):
        if t<t0: continue
        y=156+i*34; dx=int(-240*(1-eout(prog(t,t0,t0+.25))))
        rrect(im,18+dx,y,232+dx,y+26,NAVY); rrect(im,24+dx,y+5,40+dx,y+21,WHITE); text(im,48+dx,y+10,s,WHT,'ps2p'); check(im,32+dx,y+13,prog(t,t0+.25,t0+.45))
    if t>=3.1:
        p=back(prog(t,3.1,3.35)); y=300+int((1-p)*30)
        rrect(im,18,y,232,y+52,RED); say(im,y+8,'KRAM + PUSING, BINGUNG,',WHT,125); say(im,y+21,'ATAU URINE GELAP?',WHT,125); say(im,y+37,'SEGERA KE DOKTER!',GOLD,125)
    cat(im,52,394,0,1,smug=True)
    return im
def K_end(t):
    """3.5s: punchline, loops back to the hook"""
    im=arena(); hip=fit((82,GROUND-72),[(70,GROUND-8),(100,GROUND-8)]); twitch=t>=1.3
    hero(im,(hip[0]+(math.sin(t*60)*1.2 if 1.3<=t<2.2 else 0),hip[1]),.04,[(70,GROUND-8),(100,GROUND-8)],[(hip[0]-14,hip[1]-6),(hip[0]+14,hip[1]-4)],'cool' if t<1.3 else 'shock' if t<2.2 else 'pain',t,1,1.)
    cat(im,200,GROUND,0,-1,smug=t>=2.2); soccer(im,160,GROUND-6,9,0)
    if t<2.2: bubble(im,166,300,['SATU GAME','LAGI, BRO?'],t,.2,(24,18))
    if twitch:
        if blink(t): ball(im,103,GROUND-26,6,RED)
        inset(im,184,212,40,.7,blink(t),t,(112,GROUND-28),prog(t,1.3,1.55))
    bubble(im,92,208,['...BESOK','AJA, DEH.'],t,2.2,(0,20))
    timelab(im,'>>','SEMINGGU LAGI'); big(im,107,['OTOT PUNYA','BATAS, BRO!'],t,2.4,[WHT,GOLD])
    return im
CUTS=[(K_hook,3.5),(K_bottle,4.0),(K_rew,1.0),(K_match,4.0),(K_zoom,2.5),(K_control,8.0),(K_suspect,6.0),(K_drink,3.5),(K_pickle,4.5),(K_stretch,5.0),(K_prevent,6.0),(K_end,3.5)]
TOTAL=sum(d for _,d in CUTS)
def frame(T):
    a=0
    for f,d in CUTS:
        if T<a+d or f is K_end:
            HUD[0]=None; im=np.array(f(min(T-a,d))); hud(im); return im
        a+=d
