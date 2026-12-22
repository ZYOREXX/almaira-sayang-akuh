"""Episode 2: kram saat olahraga, versi bersih.
Pixel art datar (216x384, diperbesar 5x) di latar polos, teks Inter tajam di 1080x1920, satu gagasan per layar."""
import os, sys, math
import numpy as np
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import binary_dilation
SRC=os.path.dirname(os.path.abspath(__file__))
EP1=os.path.join(SRC,'..','..','pegal-leg-day','src')
sys.path.append(EP1)
import actors
from px import caps, ball, line, rect, ik, clamp, prog, ease, eout, lerp, L2, ramp
from actors import fit

# ---------------------------------------------------------------- palette: paper, ink, one accent (red), one calm (blue)
PAPER=(244,240,231); INK=(38,40,46); GREY=(128,123,114); LINE=(216,210,198)
RED=(196,72,54); RED_D=(152,50,38); ROSE=(205,140,122)
BLUE=(88,116,138); WATER=(148,182,200); GLASS=(236,238,236); WHITE=(253,251,247)
def flat(dark,mid): return np.array([dark,dark,mid,mid],np.uint8)
# recolour the episode 1 character rig to the calm palette
actors.SKIN=flat((192,130,96),(226,166,124))
actors.NAVY=flat((48,50,58),(64,67,77))
actors.WHITE=flat((208,203,193),(250,248,242))
actors.SHOE=actors.WHITE
actors.RED=flat((64,86,104),(88,116,138))          # headband and shoe stripe
SHIRT=flat((70,93,112),(88,116,138))
RED_R=flat(RED_D,RED); WHITE_R=actors.WHITE

AW,AH,K=216,384,5
W,H=AW*K,AH*K
YY,XX=np.mgrid[0:AH,0:AW]
G=268                                              # ground line (art px)

# ================================================================ art helpers
def canvas(): a=np.empty((AH,AW,3),np.uint8); a[:]=PAPER; return a
def mask(draw):
    I=Image.new('1',(AW,AH)); draw(ImageDraw.Draw(I)); return np.array(I)
def shape(a,m,fill,ol=INK,ow=1):
    if ol is not None: a[binary_dilation(m,iterations=ow)&~m]=ol
    a[m]=fill
def tint(a,m,c,al):
    if al>0: a[m]=(a[m]*(1-al)+np.array(c)*al).astype(np.uint8)
def floor(a,x,w=62):
    rect(a,28,G+11,AW-28,G+12,LINE)
    tint(a,((XX-x)/w)**2+((YY-G-11)/4)**2<1,(190,182,168),.55)
def glow(a,p,t,al=1.):
    """soft, slow red pulse on the cramping calf"""
    if al<=0: return
    s=.5+.5*math.sin(t*5)
    d=np.hypot(XX-p[0],YY-p[1])
    tint(a,d<13+2*s,RED,al*(.16+.10*s)); tint(a,d<7,RED,al*(.55+.2*s))
def bottle(a,cx,cy,h,fill=.6,t=0.):
    w=h*.42; top=cy-h/2; bot=cy+h/2; sh=top+h*.30
    body=mask(lambda d:(d.rounded_rectangle([cx-w/2,sh,cx+w/2,bot],radius=w*.22,fill=1),
                        d.polygon([(cx-w*.2,top+h*.13),(cx+w*.2,top+h*.13),(cx+w/2,sh+w*.2),(cx-w/2,sh+w*.2)],fill=1)))
    shape(a,body,GLASS)
    lvl=bot-(bot-sh)*fill+np.sin(XX*.28+t*3)*.9
    a[body&(YY>=lvl)]=WATER
    rect(a,cx-w/2+3,sh+4,cx-w/2+5,bot-6,WHITE)
    shape(a,mask(lambda d:d.rounded_rectangle([cx-w*.24,top,cx+w*.24,top+h*.13],radius=2,fill=1)),BLUE)
def muscle(a,cx,cy,L,th,knot=0.,t=0.):
    half=L/2*(1-.2*knot); u=np.linspace(-1,1,61)
    b=np.cos(u*math.pi/2)**.75
    bulge=1+.55*knot*np.exp(-(u*2.1)**2)
    wob=knot*1.6*np.sin(u*13+t*14)*b
    top=[(cx+u_*half,cy-th*b_*g+w) for u_,b_,g,w in zip(u,b,bulge,wob)]
    bot=[(cx+u_*half,cy+th*b_*g+w) for u_,b_,g,w in zip(u,b,bulge,wob)]
    for s in (-1,1): caps(a,[((cx+s*L*.66,cy),(cx+s*(half-3),cy),2.6,3.6)],WHITE_R,ol=INK)
    col=tuple(int(lerp(p,q,knot)) for p,q in zip(ROSE,RED))
    m=mask(lambda d:d.polygon(top+bot[::-1],fill=1))
    shape(a,m,col)
    dark=tuple(int(c*.78) for c in col)
    for k in (-.52,0,.52):
        pts=[(cx+u_*half,cy+k*th*b_*g+w) for u_,b_,g,w in zip(u,b,bulge,wob) if abs(u_)<.86]
        for p,q in zip(pts,pts[1:]): line(a,p,q,dark)
def football(a,x,y,rot=0.):
    ball(a,x,y,8,WHITE_R,ol=INK)
    ball(a,x+math.cos(rot)*1.5,y+math.sin(rot)*1.5,2.6,flat(INK,INK),ol=None)
    for i in range(3):
        g=rot+i*2.094; ball(a,x+math.cos(g)*6,y+math.sin(g)*6,1.6,flat(INK,INK),ol=None)
def stroke(a,x0,y0,x1,y1,p,w=3.2):
    if p>0: caps(a,[((x0,y0),(lerp(x0,x1,p),lerp(y0,y1,p)),w,w)],RED_R,ol=PAPER)

# ---------------------------------------------------------------- poses
def runner(a,x,t,fc='smug'):
    ph=t*9; g=G
    feet=[(x+math.cos(ph+k)*26,g-max(0,-math.sin(ph+k))*22) for k in (math.pi,0)]
    hip=fit((x,g-62+abs(math.sin(ph))*3),feet); sw=math.cos(ph)*18
    return actors.hero(a,hip,.24,feet,[(hip[0]+10+sw,hip[1]-16),(hip[0]+10-sw,hip[1]-16)],fc,t,1,1.,shirt=SHIRT)
def sitting(a,x,t,d=1.,fc='pain'):
    """drops to the floor (d 0..1) and holds the calf"""
    g=G
    hip=(x,lerp(g-60,g-6,d))
    far=(lerp(x+10,x+50,d),g+1); near=(lerp(x-6,x+52,d),lerp(g-4,g-22,d))
    kn,an=ik((hip[0]+3,hip[1]),near,34,33,-1); calf=L2(kn,an,.42)
    hands=[L2((hip[0]+12,hip[1]-20),(calf[0]-3,calf[1]),d),L2((hip[0]+34,hip[1]-20),(calf[0]+2,calf[1]+3),d)]
    actors.hero(a,hip,.2*d,[far,near],hands,fc,t,1,1.,shirt=SHIRT)
    return calf
def stretching(a,x,t,pull,fc):
    g=G; hip=(x,g-9); lean=.34+.14*pull
    sh=(hip[0]+math.sin(lean)*40,hip[1]-math.cos(lean)*40); hand=(sh[0]+31,sh[1]+27)
    r=actors.hero(a,hip,lean,[(x+62,g+1),(x+66,g-2)],[(hand[0]-3,hand[1]),hand],fc,t,1,1.,shirt=SHIRT,frot=(-.5*pull,-.5*pull))
    return L2(r['k'][1],(x+66,g-2),.45)
def standing(a,x,t,fc='smug'):
    g=G; feet=[(x-7,g),(x+9,g)]; hip=fit((x,g-67),feet,66.8)
    actors.hero(a,hip,.02,feet,[(hip[0]-3,hip[1]+7),(hip[0]+7,hip[1]+8)],fc,t,1,1.,shirt=SHIRT)

# ================================================================ text (full resolution)
FONTS={'head':'InterDisplay-SemiBold','strong':'InterDisplay-Bold','body':'Inter-Medium','small':'Inter-Regular'}
@lru_cache(None)
def F(n,s): return ImageFont.truetype(f'/usr/share/fonts/opentype/inter/{FONTS[n]}.otf',s)
def T(tx,s,y,t,t0,t1=99.,size=76,f='head',col=INK,x=W//2,anchor='mm'):
    if t<t0 or t>=t1: return
    al=min(prog(t,t0,t0+.3) if t0>0 else 1.,1-prog(t,t1-.2,t1))
    dy=(1-eout(prog(t,t0,t0+.4)))*16 if t0>0 else 0
    tx.append((s,x,y+dy,F(f,size),col,al,anchor))
def source(tx,s,t,t0=.6): T(tx,s,1500,t,t0,size=32,f='small',col=GREY)

# ================================================================ scenes: f(t, art, texts)
def S_hook(t,a,tx):
    C=1.6
    T(tx,'Lagi asyik main,',420,t,0); T(tx,'betis tiba-tiba kram.',516,t,C+.1,col=RED)
    if t<C:
        x=lerp(34,92,t/C); floor(a,x+6,40); runner(a,x,t); football(a,x+52,G+2,x*.22)
    else:
        q=t-C; d=eout(prog(q,0,.35)); x=lerp(92,76,d)
        floor(a,x+30); football(a,lerp(144,178,eout(prog(q,0,1.8))),G+2,3+eout(prog(q,0,1.8))*5)
        calf=sitting(a,x,t,d,'shock' if q<.9 else 'pain')
        glow(a,(calf[0]+2,calf[1]+4),t,prog(q,.1,.5))
def S_bottle(t,a,tx):
    C=1.6
    T(tx,'Kurang minum?',468,t,.1,C); T(tx,'Bukan cuma itu.',468,t,C)
    bottle(a,108,206,118,.55,t)
    stroke(a,66,164,150,248,eout(prog(t,C-.15,C+.25)))
def S_ironman(t,a,tx):
    T(tx,'210 atlet Ironman diteliti.',420,t,.1,size=68)
    T(tx,'Cairan dan elektrolitnya mirip.',516,t,2.2,size=52,f='body',col=RED)
    for i,(x,name) in enumerate(((68,'Kram'),(148,'Tidak kram'))):
        t0=.5+i*.35
        if t<t0: continue
        dy=(1-eout(prog(t,t0,t0+.4)))*6
        bottle(a,x,206+dy,86,.6,t+i*2)
        T(tx,name,1310,t,t0,size=44,f='body',x=x*K)
    if t>1.6:
        p=eout(prog(t,1.6,2.2)); y=214
        for x in range(40,int(lerp(40,178,p)),6): rect(a,x,y,x+3,y+1,INK)
    source(tx,'Schwellnus dkk., 2011',t)
def icon_watch(a,x,y,t):
    shape(a,mask(lambda d:d.ellipse([x-19,y-19,x+19,y+19],fill=1)),WHITE)
    rect(a,x-4,y-27,x+4,y-21,INK); rect(a,x-1,y-21,x+2,y-19,INK)
    g=-math.pi/2+t*4.5; line(a,(x,y),(x+math.cos(g)*13,y+math.sin(g)*13),RED,2); line(a,(x,y),(x+8,y),INK,2)
def icon_again(a,x,y):
    shape(a,mask(lambda d:d.ellipse([x-19,y-19,x+19,y+19],fill=1)),WHITE)
    a[mask(lambda d:d.arc([x-11,y-11,x+11,y+11],start=-60,end=220,fill=1,width=3))]=RED
    a[mask(lambda d:d.polygon([(x-14,y-4),(x-3,y-8),(x-7,y-16)],fill=1))]=RED
def S_diff(t,a,tx):
    T(tx,'Lalu apa bedanya?',420,t,.1)
    if t>.5:
        icon_watch(a,44,176,t); T(tx,'Lomba lebih ngebut',880,t,.6,size=54,f='body',x=350,anchor='lm')
    if t>1.6:
        icon_again(a,44,236); T(tx,'Pernah kram',1150,t,1.7,size=54,f='body',x=350,anchor='lm')
        T(tx,'sebelumnya',1218,t,1.7,size=54,f='body',x=350,anchor='lm')
    source(tx,'Schwellnus dkk., 2011',t)
def S_nerve(t,a,tx):
    A,B=2.6,5.8
    T(tx,'Otot dijaga dua sensor.',468,t,.1,A,size=68)
    T(tx,'Saat lelah, gas naik',420,t,A,B,size=68); T(tx,'dan rem melemah.',508,t,A+.25,B,size=68)
    T(tx,'Otot terus menegang.',468,t,B,col=RED)
    k=ease(prog(t,A+.2,B-.6)); pulse=.04*math.sin(t*5)*(1-k)
    for y,name,sub,val,col in ((160,'Gas','spindel otot',lerp(.45,.94,k)+pulse,RED),(188,'Rem','organ Golgi',lerp(.45,.09,k)-pulse,BLUE)):
        m=mask(lambda d:d.rounded_rectangle([78,y-4,186,y+4],radius=4,fill=1)); a[m]=LINE
        a[mask(lambda d:d.rounded_rectangle([78,y-4,78+max(8,108*val),y+4],radius=4,fill=1))]=col
        T(tx,name,y*K-14,t,.4,size=46,f='strong',col=col,x=110,anchor='lm')
        T(tx,sub,y*K+34,t,.4,size=32,f='small',col=GREY,x=110,anchor='lm')
    knot=ease(prog(t,B-.5,B+.2))
    muscle(a,108,246,124,21,knot,t)
    T(tx,'Teori yang banyak dipakai, belum final',1446,t,B+.6,size=32,f='small',col=GREY)
    source(tx,'Schwellnus dkk., 1997',t)
def S_stretch(t,a,tx):
    T(tx,'Berhenti. Regangkan pelan',420,t,.1,size=68); T(tx,'sampai kramnya reda.',508,t,1.6,size=68)
    pull=ease(prog(t,.3,1.5)); relax=ease(prog(t,1.8,4.0))
    floor(a,98,66)
    calf=stretching(a,62,t,pull,'pain' if t<1.5 else 'strain' if t<3.6 else 'smug')
    glow(a,calf,t,1-relax)
    source(tx,'Miller dkk., 2022',t)
def S_water(t,a,tx):
    T(tx,'Minum tetap penting.',420,t,.1,size=68)
    T(tx,'Secukupnya, jangan berlebihan.',516,t,1.1,size=52,f='body',col=BLUE)
    bottle(a,108,214,104,lerp(.15,.62,ease(prog(t,.2,1.8))),t)
    source(tx,'Lau dkk., 2021  |  Hew-Butler dkk., 2017',t)
def S_doctor(t,a,tx):
    T(tx,'Kram disertai pusing,',420,t,.1,size=68); T(tx,'bingung, atau urine gelap?',508,t,.3,size=68)
    r=34*eout(prog(t,.4,.9))
    if r>4:
        a[mask(lambda d:d.ellipse([108-r,206-r,108+r,206+r],fill=1))]=RED
        u=r*.11; rect(a,108-u,206-r*.56,108+u,206+r*.16,WHITE); rect(a,108-u,206+r*.34,108+u,206+r*.56,WHITE)
    T(tx,'Segera ke dokter.',1330,t,1.6,size=84,f='strong',col=RED)
    source(tx,'Miller dkk., 2022',t)
def S_end(t,a,tx):
    T(tx,'Simpan dulu,',420,t,.1); T(tx,'buat sebelum main.',516,t,.35)
    floor(a,110,34); standing(a,108,t); football(a,148,G+2,.6)

CUTS=[(S_hook,4.2),(S_bottle,3.8),(S_ironman,5.6),(S_diff,4.2),(S_nerve,9.0),(S_stretch,5.2),(S_water,3.6),(S_doctor,4.6),(S_end,3.3)]
TOTAL=sum(d for _,d in CUTS)

# ================================================================ compose
@lru_cache(None)
def logo(s): L=Image.open(os.path.join(EP1,'logo.png')).convert('RGBA'); return L.resize((round(L.width*s),round(L.height*s)),Image.LANCZOS)
def write(img,tx):
    if not tx: return img
    base=img.convert('RGBA'); ov=Image.new('RGBA',base.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
    for s,x,y,f,col,al,anchor in tx: d.text((x,y),s,font=f,fill=col+(int(255*al),),anchor=anchor)
    return Image.alpha_composite(base,ov).convert('RGB')
def header(img):
    L=logo(1.0); img.paste(L,(68,260),L)
    ImageDraw.Draw(img).text((204,260+L.height//2),'@pedagogy.fit',font=F('body',36),fill=(92,88,82),anchor='lm')
def frame(t_all):
    a0=0
    for i,(f,d) in enumerate(CUTS):
        if t_all<a0+d or i==len(CUTS)-1:
            t=min(t_all-a0,d); a=canvas(); tx=[]; f(t,a,tx)
            img=write(Image.fromarray(a).resize((W,H),Image.NEAREST),tx)
            al=min(prog(t,0,.25) if i else 1.,1-prog(t,d-.2,d) if i<len(CUTS)-1 else 1.)
            if al<1: img=Image.blend(Image.new('RGB',(W,H),PAPER),img,al)
            header(img); return img
        a0+=d
