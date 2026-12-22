"""Karakter Pak Diafragma: pegawai lembur yang tugasnya menarik napas. Botak di tengah = tendon tengah diafragma yang memang pucat."""
from bentuk import *
from dalam import LUNG, LIVER, MUS, TEND, PERI, BONE, XX, YY, cells, tex, wall
FLOOR=470
SHIRT=R('9a9cb4','bcc0d2','dcdfe8','f2f3f4','ffffff'); TROU=R('1c2036','2a3050','3a4268','4c567e'); TIE=R('1e3a6a','2c5a94','3e7cb8','62a2d4')
DK=(44,18,30)
def tube(a,pts,r,ramp,tx=None):
    tmp=np.zeros_like(a); stroke(tmp,spline(pts),r,(255,255,255)); blob(a,tmp.any(2),ramp,r+1,tex=tx)
def fist(a,x,y,r=10):
    blob(a,(((XX-x)/r)**2+((YY-y)/(r*.92))**2<=1),MUS,r*.9)
    for i in (-1,0,1): line(a,[(x+i*4.4,y-r*.62),(x+i*4.4,y-1)],0,tuple(int(v) for v in MUS[1]))
def pak(a,x,y=FLOOR,sq=0.,face='kerja',L=None,Rr=None,tilt=0.,look=(0,0),jit=(0,0),tired=0.,legs=True,patch=False):
    """x tengah, y lantai, sq pipih 0..1 (diafragma turun saat menarik napas); L dan Rr posisi kepalan"""
    x+=jit[0]; h=118*(1-.17*sq); w=62*(1+.10*sq); by=y-15+jit[1]; top=by-h
    co,si=math.cos(tilt),math.sin(tilt)
    def P(px,py): dx,dy=px,py; return (x+dx*co-dy*si, by+dx*si+dy*co)
    disk(a,x,y+1,w*.95,6,(30,10,18),al=.45)
    if legs:
        for s in (-1,1):
            tube(a,[P(s*22,-12),(x+s*23,by+4),(x+s*24,y-6)],8,TROU)
            blob(a,pmask(a,closed([(x+s*15,y-8),(x+s*30,y-9),(x+s*41,y-3),(x+s*39,y+2),(x+s*13,y+2)])),R('1a1016','2e1e26','4a323a','7a5a5e'),6)
    out=[P(-w*.86,0),P(-w*1.0,-h*.20),P(-w*.94,-h*.52),P(-w*.66,-h*.84),P(-w*.22,-h*.995),P(w*.22,-h*.995),P(w*.66,-h*.84),P(w*.94,-h*.52),P(w*1.0,-h*.20),P(w*.86,0),P(0,h*.03)]
    m=pmask(a,closed(out)); ax,ay=P(0,-h*1.45)
    blob(a,m,MUS,30,tex=lambda X,Y:.13*np.sin(np.arctan2(X-ax,Y-ay)*58)-.03)
    ca=pmask(a,closed([P(-34,-h*.80),P(-20,-h*.93),P(0,-h*.985),P(20,-h*.93),P(34,-h*.80),P(17,-h*.765),P(0,-h*.80),P(-17,-h*.765)]))&m   # tendon tengah = botak
    blob(a,ca,TEND,14,ol=None)
    for i,(q,e) in enumerate((((-32,-.80),(-6,-1.045)),((-25,-.86),(6,-1.07)),((-17,-.91),(17,-1.055)))): line(a,[P(q[0],h*q[1]),P((q[0]+e[0])/2-4,h*(e[1]-.02)),P(e[0],h*e[1]+5+2*i)],0,(66,34,30))
    # kemeja: kerah + dasi + kartu pegawai
    shp=pmask(a,closed([P(-w*.86,0),P(-w*1.0,-h*.17),P(-w*.5,-h*.27),P(0,-h*.21),P(w*.5,-h*.27),P(w*1.0,-h*.17),P(w*.86,0),P(0,h*.03)]))&m
    blob(a,shp,SHIRT,16,ol=None); line(a,[P(-w*.99,-h*.17),P(-w*.5,-h*.27),P(0,-h*.21),P(w*.5,-h*.27),P(w*.99,-h*.17)],0,OL)
    for s in (-1,1): blob(a,pmask(a,[P(0,-h*.20),P(s*25,-h*.29),P(s*17,-h*.10)]),SHIRT,6)
    sway=3*math.sin(sq*3+jit[0]); blob(a,pmask(a,[P(-5,-h*.21),P(5,-h*.21),P(8+sway,-h*.05),P(sway,h*.05),P(-8+sway,-h*.05)]),TIE,6); blob(a,pmask(a,[P(-5,-h*.24),P(5,-h*.24),P(4,-h*.18),P(-4,-h*.18)]),TIE,4)
    bx,byy=P(33,-h*.09); shape(a,[(bx-8,byy-7),(bx+8,byy-7),(bx+8,byy+8),(bx-8,byy+8)],(250,248,238),OL); disk(a,bx-3,byy-1,3,3,(208,70,66)); line(a,[(bx+2,byy-2),(bx+6,byy-2)],0,(90,100,130)); line(a,[(bx-5,byy+5),(bx+6,byy+5)],0,(90,100,130))
    # wajah
    ey=-h*.555
    for s in (-1,1):
        cx,cy=P(s*19,ey)
        for k in range(1+int(tired*2.2)): line(a,[(cx-10,cy+15+k*4),(cx,cy+18+k*4),(cx+10,cy+15+k*4)],0,(88,14,44))
        disk(a,cx,cy,14.5,14,(255,253,244),ol=DK)
        if face in ('kram','lega'):
            disk(a,cx,cy,14.5,14,tuple(int(v) for v in MUS[3]),ol=DK)
            if face=='kram': line(a,[(cx-7*s,cy-6),(cx+6*s,cy)],1,DK); line(a,[(cx+6*s,cy),(cx-7*s,cy+6)],1,DK)
            else: line(a,[(cx-7,cy+2),(cx,cy-4),(cx+7,cy+2)],1,DK)
        else:
            r=5.2 if face!='kaget' else 3.2
            disk(a,cx+look[0]*5,cy+look[1]*5+(2 if face=='capek' else 0),r,r+1,(34,22,40)); disk(a,cx+look[0]*5+2,cy+look[1]*5-2+(2 if face=='capek' else 0),1.6,1.6,(255,255,255))
            lid={'kerja':-.55,'capek':.05,'kaget':-2,'marah':-.35}[face]
            lm=(((XX-cx)/14.5)**2+((YY-cy)/14)**2<=1)&(YY<cy+lid*14+(s*(XX-cx)*-.45 if face=='marah' else 0)); a[lm]=tuple(int(v) for v in MUS[2])
            if lm.any() and lid>-1.5:
                if face!='marah': line(a,[(cx-13,cy+lid*14),(cx+13,cy+lid*14)],0,DK)
        for q in (0,): pass
        th=np.linspace(0,2*np.pi,130); stroke(a,np.stack([cx+16*np.cos(th),cy+15.4*np.sin(th)],1),1,(36,36,52))   # kacamata
        b0,b1={'kerja':(-20,-20),'capek':(-18,-21),'kaget':(-26,-25),'marah':(-14,-22),'kram':(-15,-22),'lega':(-21,-20)}[face]
        line(a,[(cx-s*10,cy+b0),(cx+s*10,cy+b1)],1,(66,24,30))
    line(a,[P(-3,ey-1),P(0,ey-3),P(3,ey-1)],1,(36,36,52))
    mx,my=P(0,-h*.345)
    if face=='kerja': line(a,[(mx-8,my),(mx,my+1),(mx+8,my)],1,DK)
    elif face=='capek': line(a,[(mx-10,my+1),(mx-5,my-2),(mx,my+1),(mx+5,my-2),(mx+10,my+1)],1,DK)
    elif face=='lega': line(a,[(mx-10,my-3),(mx,my+3),(mx+10,my-3)],1,DK)
    elif face=='kaget': disk(a,mx,my,5,6,(96,16,34),ol=DK)
    else:
        hw=15 if face=='kram' else 14; hh=6 if face=='kram' else 8
        shape(a,closed([(mx-hw,my-hh+2),(mx,my-hh),(mx+hw,my-hh+2),(mx+hw-2,my+hh),(mx,my+hh+1),(mx-hw+2,my+hh)]),(96,16,34) if face!='kram' else (250,246,236),DK)
        if face=='kram':
            line(a,[(mx-hw+1,my),(mx+hw-1,my)],0,(150,90,110))
            for k in (-9,-3,3,9): line(a,[(mx+k,my-hh+2),(mx+k,my+hh-1)],0,(150,90,110))
        else: shape(a,[(mx-10,my-hh+2),(mx+10,my-hh+2),(mx+9,my-hh+5),(mx-9,my-hh+5)],(255,252,244)); disk(a,mx,my+hh-3,7,3,(226,96,100))
    if patch:
        for s in (-1,1): c=P(s*41,-h*.735); disk(a,*c,6,6,(236,238,244),ol=DK); disk(a,*c,2.4,2.4,(70,80,110))
    for s,g in ((-1,L),(1,Rr)):                                         # lengan kemeja + kepalan
        if g is None: g=(x+s*(w+12),by-24)
        s0=P(s*w*.90,-h*.36); v=np.subtract(g,s0); D=np.hypot(*v) or 1; n=np.array([v[1],-v[0]])/D; bend=max(0,46-D*.42)*s*(-1 if v[1]>0 else 1)
        mid=np.add(s0,g)/2+n*bend*.6
        tube(a,[tuple(s0),tuple(mid),tuple(np.array(g)-v/D*7)],7,SHIRT); fist(a,*g)
    return P
# ---------------------------------------------------------------- ruang kerja di rongga badan
@lru_cache(None)
def room():
    a=np.zeros((H,W,3),np.uint8); a[:]=(74,20,42); n=np.random.RandomState(2).rand(H,W); a[n<.05]=(62,14,36); a[n>.96]=(92,30,54)
    for i in range(5):                                                  # rusuk samar = rangka jendela kantor
        y=170+i*62; line(a,[(30,y+30),(110,y+6),(200,y),(290,y+10),(364,y+34)],6,(98,38,60),(56,12,32))
    s=FLOOR-6+(5*np.cos((np.arange(W)-170)/70.)*-1)                      # lantai = permukaan hati
    m=(YY>=s[None,:]+4); blob(a,m,LIVER,40,tex=lambda x,y:-.10+.05*np.sin(x*.19+y*.11)+.04*np.sin(x*.06-y*.16)-.0008*(y-FLOOR)); a[(YY>=s[None,:])&(YY<s[None,:]+4)]=PERI
    b=np.zeros_like(a); b[:]=(1,1,1); wall(b); mm=(XX<44)&~np.all(b==1,2); a[mm]=b[mm]
    return a
LG=(LUNG*np.array([.74,.68,.76])).astype(np.uint8)                  # lebih redup supaya penanda waktu terbaca
def lungs(a,b):
    """dua paru di langit-langit, membesar saat ditarik"""
    T=cells(9,3); q=34*b
    for s in (0,1):
        P=[(48-4*b,-60),(44-4*b,60),(48-4*b,140+q*.8),(70,184+q),(112,196+q),(150,178+q*.9),(166,130+q*.5),(170,40),(168,-60)]
        if s: P=[(368-x*.98,y) for x,y in P]
        blob(a,pmask(a,closed(P)),LG,34,tex=tex(T,0,q*.7),amb=.06*b)
    for q_,r in (([(180,-10),(180,26)],9),([(180,20),(146,52),(112,76),(98,112)],6),([(180,20),(214,52),(252,76),(266,112)],6),([(120,70),(140,96),(142,124)],3),([(244,70),(222,96),(220,124)],3)): line(a,q_,r,(200,160,158),(104,42,62))
    return 184+q
def ropes(a,x,y,b):
    ly=192+34*b
    for lx,s in ((106,-1),(258,1)): line(a,[(lx,ly),(x+s*8,y-6)],1,(236,206,150),(90,46,40)); disk(a,lx,ly,5,5,(204,160,98),ol=OL)
    line(a,[(x,y-10),(x,y)],3,(150,156,176),OL); line(a,[(x-34,y),(x+34,y)],4,(196,202,216),OL); line(a,[(x-32,y-2),(x+32,y-2)],1,(240,244,250))
def desk(a,paper=.2,cups=1,screen=0.,t=0.,mode='napas'):
    dx=238; ty=404
    for x in (dx+8,348): shape(a,[(x,ty),(x+9,ty),(x+9,FLOOR+4),(x,FLOOR+4)],(110,64,44),OL)
    shape(a,[(dx+17,ty+8),(348,ty+8),(348,FLOOR-14),(dx+17,FLOOR-14)],(132,80,52),OL); shape(a,[(dx+17,ty+8),(348,ty+8),(348,ty+14),(dx+17,ty+14)],(96,54,40))
    shape(a,[(dx-6,ty-4),(364,ty-4),(364,ty+7),(dx-6,ty+7)],(186,122,74),OL); line(a,[(dx-5,ty-3),(364,ty-3)],1,(226,168,108))
    shape(a,[(306,ty-14),(320,ty-14),(324,ty-5),(302,ty-5)],(92,98,122),OL)
    shape(a,[(280,346),(346,346),(346,392),(280,392)],(70,76,100),OL); shape(a,[(284,350),(342,350),(342,387),(284,387)],(14,34,44))
    u=np.arange(0,56,.5); yy=369-9*np.sin(u*.28+t*7)*(1 if mode=='napas' else 0); stroke(a,np.stack([285.5+u,yy],1),0,(110,236,176))
    n=int(2+paper*24)
    for i in range(n):
        o=3*math.sin(i*2.1); y=ty-6-i*3
        shape(a,[(dx+o,y-2),(dx+30+o,y-2),(dx+30+o,y),(dx+o,y)],(250,246,232) if i%3 else (222,216,206),(150,120,120) if i%2 else None)
    for i in range(cups):
        x=(274,262,268)[i%3] if i<3 else 268; x=dx+34+i*9; y=ty-5; 
        shape(a,[(x,y-11),(x+9,y-11),(x+8,y),(x+1,y)],(244,244,240),OL); shape(a,[(x,y-8),(x+9,y-8),(x+8,y-4),(x+1,y-4)],(206,86,64)); 
def clock(a,x,y,h):
    line(a,[(x,y-60),(x,y-20)],1,(150,120,110),OL)
    disk(a,x,y,22,22,(60,64,86),ol=OL); disk(a,x,y,18.5,18.5,(250,246,230))
    for k in range(12): r=2*math.pi*k/12; disk(a,x+15*math.sin(r),y-15*math.cos(r),1.2 if k%3 else 1.8,1.2 if k%3 else 1.8,(90,80,90))
    for l,s,c in ((9,1/12.,(44,40,56)),(14,1.,(44,40,56))): r=2*math.pi*h*s; line(a,[(x,y),(x+l*math.sin(r),y-l*math.cos(r))],1,c)
    disk(a,x,y,2,2,(216,72,62))
def sweat(a,x,y,t,n=6,sp=46):
    for i in range(n):
        u=(t*1.7+i*.39)%1; an=-2.7+i*2.2/max(n-1,1); xx=x+math.cos(an)*(30+u*sp); yy=y+math.sin(an)*(22+u*sp*.8)+u*u*34
        if u<.85: disk(a,xx,yy,2.6,3.8,(190,232,250),ol=(44,104,140))
def bang(a,x,y,k,r=34):
    """bintang benturan"""
    if k<=0: return
    pts=[(x+math.cos(i*math.pi/9+.2)*(r*(1 if i%2 else .52))*(.6+.4*k),y+math.sin(i*math.pi/9+.2)*(r*(1 if i%2 else .52))*(.6+.4*k)) for i in range(18)]
    shape(a,pts,(255,214,90),OL); shape(a,[(x+(px-x)*.58,y+(py-y)*.58) for px,py in pts],(255,246,206))
