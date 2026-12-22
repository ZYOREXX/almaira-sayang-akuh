from px import *
# ---------------------------------------------------------------- human hero "Bang Pegal"
def head(im,x,y,f,face,t,s=1.):
    r=17*s
    ball(im,x-f*2,y-2,r+1.5,ramp('1b1016','2e1c22','4a2d2e','6e4640'))           # hair
    ball(im,x+f*2.5,y+2,r-1.5,SKIN,ol=None)
    ball(im,x-f*7,y+4,4,SKIN); 
    for k in range(5): ball(im,x-f*(11-k*5),y-16+abs(k-2)*1.2,4.6,ramp('1b1016','2e1c22','4a2d2e','6e4640'),ol=None)
    # headband
    for i in range(-17,19):
        yy=y-8+int(1.5*math.sin(i*.09)); c=RED[2] if i*f<10 else RED[3]
        if abs(i)<=17: rect(im,x+i,yy,x+i+1,yy+5,c); rect(im,x+i,yy+4,x+i+1,yy+5,RED[1])
    fl=math.sin(t*9)*2
    pline(im,[(x-f*17,y-6),(x-f*24,y-8+fl),(x-f*29,y-4-fl)],RED[1],3); pline(im,[(x-f*17,y-5),(x-f*22,y-1+fl),(x-f*26,y+4)],RED[2],2)
    ex,ey=x+f*4,y+2; D=(30,16,24); Wt=(255,255,255)
    def eye(cx,w,h,px_=1,pw=3):
        ball(im,cx,ey,w,np.array([Wt]*4,np.uint8),ry=h); rect(im,cx+f*px_-pw//2,ey-pw//2,cx+f*px_-pw//2+pw,ey-pw//2+pw,D)
    if face=='pain':
        for cx in (ex-f*2,ex+f*9):
            pline(im,[(cx-3,ey-3),(cx+2,ey),(cx-3,ey+3)] if cx==(ex-f*2) else [(cx+3,ey-3),(cx-2,ey),(cx+3,ey+3)],D,2)
        rect(im,ex-f*1-2,ey+7,ex-f*1+9,ey+13,D); rect(im,ex-f*1-1,ey+8,ex-f*1+8,ey+12,Wt)
        for k in (2,5): rect(im,ex-f-1+k,ey+8,ex-f+k,ey+12,(170,170,190))
        rect(im,ex-f-1,ey+10,ex-f+8,ey+11,(170,170,190))
    elif face=='scream':
        eye(ex-f*2,5,6,0,2); eye(ex+f*9,4.5,6,0,2); ball(im,ex+f*4,ey+12,6.5,ramp('3a0a18','5a1022','5a1022','5a1022'),ry=6+math.sin(t*50)); ball(im,ex+f*4,ey+15,3.6,ramp('d04a5a','d04a5a','ee7f86','ee7f86'),ol=None,ry=2.4)
    elif face=='cool':
        rect(im,min(ex-f*8,ex+f*14),ey-4,max(ex-f*8,ex+f*14)+1,ey-2,D); rrect(im,ex-6,ey-3,ex+3,ey+4,NAVY); rrect(im,ex+f*9-4,ey-3,ex+f*9+4,ey+4,NAVY)
        line(im,(ex-4,ey+1),(ex-1,ey-2),Wt); line(im,(ex+f*9-2,ey+1),(ex+f*9+1,ey-2),Wt); pline(im,[(ex-1,ey+9),(ex+f*5,ey+10),(ex+f*9,ey+7)],D,2)
    elif face=='strain':
        for cx in (ex-f*2,ex+f*9): line(im,(cx-3,ey),(cx+3,ey),D,2); 
        line(im,(ex-f*5,ey-6),(ex+f*1,ey-4),D,2); line(im,(ex+f*12,ey-6),(ex+f*7,ey-4),D,2)
        rect(im,ex,ey+7,ex+9,ey+11,D); rect(im,ex+1,ey+8,ex+8,ey+10,Wt); ball(im,ex-f*4,ey+7,3,RED,ol=None,lum=-.3)
    elif face=='smug':
        eye(ex-f*2,4.5,4,1); eye(ex+f*9,4,4,1); rect(im,ex-8,ey-5,ex+f*2+4,ey-1,SKIN[2]); rect(im,ex+f*9-4,ey-5,ex+f*9+5,ey-1,SKIN[2]); line(im,(ex-7,ey-1),(ex+3,ey-1),D); line(im,(ex+f*9-4,ey-1),(ex+f*9+4,ey-1),D); pline(im,[(ex,ey+8),(ex+f*5,ey+10),(ex+f*10,ey+6)],D,2)
    elif face=='shock':
        eye(ex-f*2,6,7,0,2); eye(ex+f*9,5,7,0,2); ball(im,ex+f*4,ey+12,3,ramp('3a0a18','3a0a18','5a1022','5a1022'))
    else:
        eye(ex-f*2,4.5,5,1); eye(ex+f*9,4,5,1); pline(im,[(ex+1,ey+9),(ex+f*6,ey+9)],D,2)
def sweat(im,x,y,t,n=3,seed=0):
    rg=np.random.RandomState(seed)
    for i in range(n):
        ph=(t*1.6+rg.rand())%1; a=rg.choice([rg.uniform(-3.3,-2.4),rg.uniform(-.9,0)]); d=20+ph*16; X,Y=x+math.cos(a)*d,y+math.sin(a)*d*.8+ph*ph*18
        if ph<.85: ball(im,X,Y,2.2,ramp('2f7fc0','52b4ee','8fdcff','ffffff'),ry=3)
SHOE=ramp('5a6480','aab4cc','f0f4fc','ffffff')
def shoe(im,a,f,rot=0):
    c,s=math.cos(rot),math.sin(rot); p=lambda u,v:(a[0]+f*(u*c-v*s),a[1]+u*s+v*c)
    caps(im,[(p(-3,3),p(9,5),5,4)],SHOE); q0,q1=p(-6,8),p(12,8); line(im,q0,q1,RED[2],2); 
def fit(hip,feet,L=65):
    """lower the hip until both feet are reachable"""
    return (hip[0],max([hip[1]]+[f[1]-math.sqrt(max(0,L*L-(f[0]-hip[0])**2)) for f in feet]))
def hero(im,hip,lean,feet,hands,face,t,f=1,s=1.,htilt=(0,0),jit=0.,shirt=TEAL,front=None,frot=(0,0)):
    """side-view rig; feet/hands are IK targets: [far, near]"""
    sh=(hip[0]+f*math.sin(lean)*40*s,hip[1]-math.cos(lean)*40*s); hd=(sh[0]+f*(math.sin(lean)*14+3)*s+htilt[0],sh[1]-21*s+htilt[1])
    def leg(a,i,dk):
        h=(hip[0]+(3 if i else -3)*f,hip[1]); k,an=ik(h,a,34*s,33*s,-f); k=(k[0]+jit*(1 if i else -1),k[1]); lm=-.35 if dk else 0
        caps(im,[(k,an,7.2*s,5*s)],SKIN,lum=lm); caps(im,[(an,(an[0],an[1]-7),5.4*s,5.6*s)],WHITE,lum=lm); shoe(im,an,f,frot[i]); caps(im,[(h,(lerp(h[0],k[0],.72),lerp(h[1],k[1],.72)),11.5*s,10*s)],NAVY,lum=lm); caps(im,[((lerp(h[0],k[0],.86),lerp(h[1],k[1],.86)),k,8*s,7.4*s)],SKIN,ol=OUT,lum=lm)
        return k
    def arm(b,i,dk):
        S=(sh[0]+(2 if i else -2)*f,sh[1]+3); e,w=ik(S,b,24*s,23*s,f); lm=-.35 if dk else 0
        caps(im,[(S,e,7*s,5.6*s),(e,w,5.6*s,4.6*s)],SKIN,lum=lm); ball(im,w[0],w[1],5.6*s,SKIN,lum=lm)
    arm(hands[0],0,1); k0=leg(feet[0],0,1)
    caps(im,[((lerp(hip[0],sh[0],.12),lerp(hip[1],sh[1],.12)),sh,13*s,14.5*s)],shirt)
    k1=leg(feet[1],1,0)
    caps(im,[(sh,(sh[0]+f*2,sh[1]-10*s),6*s,6*s)],SKIN); 
    head(im,hd[0],hd[1],f,face,t,s)
    if front: front(sh)
    arm(hands[1],1,0)
    return dict(sh=sh,hd=hd,k=(k0,k1))
# ---------------------------------------------------------------- cat
def cat(im,x,y,t,f=1,smug=False,col=ORNG):
    a=math.sin(t*14)
    for dx,ph in ((-11,0),(-6,2),(7,1),(12,3)):
        o=math.sin(t*14+ph*1.57)*4; caps(im,[((x+f*dx,y-9),(x+f*(dx+o),y),3,2.4)],col,lum=-.2 if ph%2 else 0)
    pts=[(x-f*14,y-14),(x-f*22,y-20),(x-f*22,y-30+a*2),(x-f*17,y-35+a*3)]; caps(im,[(p,q,2.6,2.4) for p,q in zip(pts,pts[1:])],col)
    caps(im,[((x-f*11,y-13),(x+f*10,y-14),8,7.5)],col)
    for k in (-6,0,6): rect(im,x+f*k,y-21,x+f*k+2,y-15,col[1])
    hx_,hy=x+f*18,y-23
    for e in (-6,6): poly(im,[(hx_+e-5,hy-5),(hx_+e,hy-16),(hx_+e+5,hy-5)],OUT); poly(im,[(hx_+e-3,hy-5),(hx_+e,hy-13),(hx_+e+3,hy-5)],col[2])
    ball(im,hx_,hy,9.5,col,ry=8.5)
    for e in (-2,5):
        X=hx_+f*e
        if smug: line(im,(X-2,hy-1),(X+2,hy-1),OUT,2)
        else: rect(im,X-1,hy-3,X+2,hy+2,OUT); rect(im,X,hy-3,X+1,hy-2,(255,255,255))
    rect(im,hx_+f*2-1,hy+3,hx_+f*2+2,hy+5,PINK[2]); 
# ---------------------------------------------------------------- cell faces
def face(im,x,y,s=1.,mood='ok',t=0,look=(0,0),gap=5):
    D=OUT; Wt=(255,255,255); g=gap*s; blink=(t*0.37+x*.013)%1<.035
    for sd in (-1,1):
        ex=x+sd*g
        if mood in('pain',): pline(im,[(ex-sd*-2*s,y-2*s),(ex-sd*2*s,y),(ex+sd*2*s,y+2*s)],D,max(1,int(s))) 
        elif mood=='happy': pline(im,[(ex-2*s,y+1),(ex,y-2*s),(ex+2*s,y+1)],D,max(1,int(s+.3)))
        elif blink: line(im,(ex-2*s,y),(ex+2*s,y),D)
        else:
            r=(3.2 if mood in('shock','scared') else 2.6)*s; ball(im,ex,y,r,np.array([Wt]*4,np.uint8),ry=r*1.15); q=max(1,r*.42 if mood=='shock' else r*.55); rect(im,ex+look[0]*s-q,y+look[1]*s-q,ex+look[0]*s+q,y+look[1]*s+q,D)
        if mood=='angry': line(im,(ex-sd*3*s,y-3*s),(ex+sd*3*s,y-5.5*s),D,max(1,int(s+.4)))
        if mood in('scared',): line(im,(ex-sd*2*s,y-6*s),(ex+sd*2.5*s,y-4.6*s),D,max(1,int(s)))
    m=y+5.5*s
    if mood in('ok','happy'): pline(im,[(x-2.5*s,m-1),(x,m+1),(x+2.5*s,m-1)],D,max(1,int(s+.3)))
    elif mood in('shock','pain'): ball(im,x,m+1.5*s,2.8*s,ramp('5a1022','5a1022','7a1a30','7a1a30'),ry=3.2*s)
    elif mood=='scared': pline(im,[(x-3*s,m+1),(x-1.5*s,m-1),(x,m+1),(x+1.5*s,m-1),(x+3*s,m+1)],D,max(1,int(s)))
    elif mood=='angry': line(im,(x-3*s,m),(x+3*s,m),D,max(1,int(s+.4)))
def rbc(im,x,y,r=5,t=0): 
    ball(im,x,y,r,RED,ry=r*.86); ball(im,x,y,r*.42,ramp('6b1226','8f1a2c','a81f33','a81f33'),ol=None,ry=r*.34)
def neutro(im,x,y,r,t,seed=0,mood='angry',siren=True):
    blob(im,x,y,r,LAV,t,seed,.07); 
    for k in range(3): ball(im,x-r*.45+k*r*.42,y+r*.5+(k%2)*2,r*.24,ramp('4a2f86','6a48b0','8a66d0','a98ae6'),ol=None)
    face(im,x,y-r*.12,r/13,mood,t+seed)
    if siren:
        on=int(t*9+seed)%2; c=(255,60,70) if on else (70,130,255); hy=y-r*1.02
        rect(im,x-5,hy-7,x+6,hy+1,OUT); rect(im,x-4,hy-6,x+5,hy-1,c); rect(im,x-4,hy-6,x-2,hy-4,(255,255,255)); rect(im,x-6,hy-1,x+7,hy+2,GREY[2])
        for a in (-2.6,-1.57,-.55): line(im,(x+math.cos(a)*9,hy-3+math.sin(a)*8),(x+math.cos(a)*(14),hy-3+math.sin(a)*13),c)
def macro(im,x,y,r,t,seed=0,d=0.,chomp=True):
    o=.12+.55*abs(math.sin(t*9+seed)) if chomp else .1
    blob(im,x,y,r,ORNG,t,seed,.09,(4,6,9),cut=(d,o)); 
    ball(im,x-math.cos(d)*r*.42,y+r*.25,r*.34,ramp('6a2408','8a3a12','a84e18','c8641c'),ol=None,ry=r*.27)
    ex,ey=x+math.cos(d)*r*.1,y-r*.5; 
    for k in (-1,1): ball(im,ex+k*r*.24,ey,r*.2,np.array([(255,255,255)]*4,np.uint8)); rect(im,ex+k*r*.24+math.cos(d)*1.5-1,ey-1,ex+k*r*.24+math.cos(d)*1.5+1.5,ey+1.5,OUT)
def satel(im,x,y,r,t,seed=0,ham=None,f=1,mood='happy'):
    blob(im,x,y,r,TEAL,t,seed,.05,ry=r*.92); ball(im,x-f*r*.3,y+r*.45,r*.28,ramp('0b3440','0f4a58','17798a','17798a'),ol=None,ry=r*.2)
    face(im,x+f*r*.12,y-r*.02,r/13,mood,t+seed); hy=y-r*.55
    a,b=x-r*.86,x+r*.86; poly(im,[(a-2,hy+2),(x-r*.7,hy-r*.62),(x,hy-r*.86),(x+r*.7,hy-r*.62),(b+2,hy+2)],OUT); poly(im,[(a,hy),(x-r*.6,hy-r*.52),(x,hy-r*.72),(x+r*.6,hy-r*.52),(b,hy)],YEL[2]); poly(im,[(x-2,hy),(x-2,hy-r*.72),(x+2,hy-r*.72),(x+2,hy)],YEL[3]); rect(im,a-3,hy-1,b+4,hy+2,YEL[1])
    if ham is not None:
        ang=lerp(-2.0,.35,ham); hxh=(x+f*r*.95,y+r*.25); tip=(hxh[0]+f*math.cos(ang)*17,hxh[1]+math.sin(ang)*17); caps(im,[(hxh,tip,1.6,1.6)],ramp('6a3a18','8f5426','b87434','d89a50')); n=(-math.sin(ang)*f,math.cos(ang)); caps(im,[((tip[0]-n[0]*5,tip[1]-n[1]*5),(tip[0]+n[0]*5,tip[1]+n[1]*5),3.6,3.6)],GREY); ball(im,hxh[0],hxh[1],3.6,TEAL)
def laktat(im,x,y,r,t,mood='scared',cool=False,look=(0,0)):
    blob(im,x,y,r,GREEN,t,5,.045,(2,3,5),ry=r*1.05)
    for a,b in ((-.55,.45),(.5,.6),(-.1,.75)): ball(im,x+a*r,y+b*r,r*.09,ramp('339a3a','c8ff86','c8ff86','ffffff'),ol=None)
    k=r/13
    if cool:
        for e in (-1,1): rrect(im,x+e*5.2*k-4.4*k,y-r*.3-2.6*k,x+e*5.2*k+4.4*k,y-r*.3+3*k,NAVY); line(im,(x+e*5.2*k-2*k,y-r*.3+k),(x+e*5.2*k+k,y-r*.3-2*k),(255,255,255),2)
        rect(im,x-9*k,y-r*.3-3.4*k,x+9*k,y-r*.3-1.8*k,OUT); pline(im,[(x-3*k,y+r*.25),(x,y+r*.36),(x+5*k,y+r*.18)],OUT,2)
    else: face(im,x,y-r*.22,k,mood,t,look)
