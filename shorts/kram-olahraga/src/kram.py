"""Episode 2: kram saat olahraga. Satu alur: lapangan -> ke dalam betis -> saraf -> kembali.
Format mengikuti genre sains pixel art: hampir tanpa teks, penanda waktu, label tipis."""
import os, math
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from art import clamp, prog, ease, lerp, stroke, disk
import inside as I, outside as O

SRC=os.path.dirname(os.path.abspath(__file__))
EP1=os.path.join(SRC,'..','..','pegal-leg-day','src')
NW,NH,K=360,640,3
W,H=NW*K,NH*K
TOTAL=40.0
CREAM=(250,246,232); DARK=(12,16,20)

# ================================================================ state over time
def keys(t,table):
    if t<=table[0][0]: return table[0][1]
    for (a,va),(b,vb) in zip(table,table[1:]):
        if t<b: return lerp(va,vb,ease(prog(t,a,b)))
    return table[-1][1]
CAM=[(0,62),(11.4,62),(12.9,528),(19.9,528),(21.3,62),(35,62)]
ZOOM=[(11.6,1.),(13.1,1.6),(19.6,1.6),(20.9,1.),(25.4,1.),(26.5,1.9),(28.8,1.9),(29.8,1.)]
def view(t):
    """crop of the art layer: (x0, y0, scale)"""
    z=keys(t,ZOOM)
    if z<=1.001: return 0.,0.,1.
    cx,cy=(196,I.CY-528+8) if t<23 else (180,359-62-I.MT+I.muscle_edges(contraction(t),t)[0,180])
    w,h=NW/z,NH/z
    return clamp(cx-w/2,0,NW-w),clamp(cy-h*.47,0,NH-h),z
def to_screen(t,p):
    x0,y0,z=view(t); return ((p[0]-x0)*z,(p[1]-y0)*z)
def back(x): return 1+2.2*(x-1)**3+1.2*(x-1)**2
def contraction(t):
    k=np.zeros(I.NF)
    for i in range(I.NF):
        d=abs(i-3)
        if t<6.1: k[i]=1
        elif t<7.6: k[i]=1-ease(prog(t,6.15+.07*d,7.15+.07*d))
        elif t<30.4: k[i]=clamp(back(prog(t,21.3+.42*d,22.3+.42*d)),0,1.12) if t>21.3+.42*d else 0.
        else: k[i]=1-ease(prog(t,30.8+.6*(3-d),32.2+.6*(3-d)))
    return k

def gas_rate(t): return keys(t,[(7.6,.9),(15.8,.9),(19.6,4.8),(30.4,4.8),(33.0,.8)])
def rem_rate(t): return keys(t,[(7.6,.9),(15.8,.9),(19.6,.18),(29.8,.18),(30.8,4.0),(34.0,1.4)])
def fire_rate(t): return keys(t,[(7.6,.8),(16.0,.8),(20.4,5.5),(30.6,5.5),(33.6,.7)])
def emissions(rate,t0=7.6,t1=36.):
    out=[]; ph=.75; t=t0
    while t<t1:
        ph+=rate(t)/60
        if ph>=1: ph-=1; out.append(t)
        t+=1/60
    return np.array(out)
TRAVEL={'gas':1.15,'rem':1.25,'motor':.95,'inh':.3}
E_GAS=emissions(gas_rate); E_REM=emissions(rem_rate); E_FIRE=emissions(fire_rate,8.6)
def alive(em,t,travel): return [(t-e)/travel for e in em[(em<=t)&(em>t-travel)]]
def since(em,t):
    i=np.searchsorted(em,t)-1
    return t-em[i] if i>=0 else 9.

def inside_frame(t,cy=None):
    cy=keys(t,CAM) if cy is None else cy
    k=contraction(t); B=I.muscle_edges(k,t); warp=I.Warp(B)
    img=I.render(k,t,cy,B)
    I.capillaries(img,B,cy,t); I.nuclei(img,B,cy,k)
    I.blood(img,warp,cy,t)
    I.nerves(img,warp,cy)
    rewinding=6.0<=t<7.6
    if rewinding or t<6.0:
        d=-1 if rewinding else 1
        for name,col,n,sp in (('motor',I.MOTOR_C[0],6,1.5),('gas',I.GAS_C[0],5,1.1),('b1',I.MOTOR_C[0],1,2),('b2',I.MOTOR_C[0],1,2),('b4',I.MOTOR_C[0],1,2)):
            I.pulses(img,warp,cy,name,[(d*t*sp+i/n)%1 for i in range(n)],col)
    else:
        I.pulses(img,warp,cy,'gas',alive(E_GAS,t,TRAVEL['gas']),I.GAS_C[0])
        I.pulses(img,warp,cy,'rem',alive(E_REM,t,TRAVEL['rem']),I.REM_C[0])
        I.pulses(img,warp,cy,'inh',alive(E_REM+TRAVEL['rem'],t,TRAVEL['inh']),I.REM_C[0])
        I.pulses(img,warp,cy,'motor',alive(E_FIRE,t,TRAVEL['motor']),I.MOTOR_C[0])
        for b in ('b1','b2','b3','b4'):
            I.pulses(img,warp,cy,b,alive(E_FIRE+TRAVEL['motor'],t,.28),I.MOTOR_C[0])
    fire=max(0,1-since(E_FIRE,t)/.14) if t>8.6 else 0
    g_in=max(0,1-since(E_GAS+TRAVEL['gas'],t)/.2)
    r_in=max(0,1-since(E_REM+TRAVEL['rem']+TRAVEL['inh'],t)/.2)
    I.neuron(img,warp,cy,fire,g_in,r_in)
    gas_glow=.9 if t<6 else max(0,1-since(E_GAS,t)/.3)*clamp(gas_rate(t)/2.5+.25)
    rem_glow=max(0,1-since(E_REM,t)/.3) if t<30.3 else clamp(prog(t,30.3,30.8)*(1-prog(t,33.8,34.8))*(.75+.25*math.sin(t*9)))
    I.spindle(img,warp,cy,gas_glow if t>=7.6 or t<6 else 0)
    I.tendon_organ(img,warp,cy,rem_glow)
    stretch=prog(t,30.0,30.5)*(1-prog(t,33.6,34.1))
    if stretch>0:                                                     # pull arrows at both tendons
        y=warp.p(180,I.MID,cy)[1]-52; off=4*math.sin(t*6)
        for sx,x in ((-1,30-off),(1,330+off)):
            pts=np.array([(x-sx*u,y) for u in np.arange(0,18,.5)]+[(x-sx*u,y-u) for u in np.arange(0,8,.5)]+[(x-sx*u,y+u) for u in np.arange(0,8,.5)])
            stroke(img,pts,1,CREAM,DARK)
    return img

# ---------------------------------------------------------------- outside timeline
def jog_phase(t): return (1.45*t)%1
SPEED=150
def outside_frame(t):
    if t<6:                                                            # jog, then the calf seizes
        if t<1.6: return O.scene(SPEED*t,O.jog_args(jog_phase(t)),dust=(t*1.45*2)%1)
        q=prog(t,1.6,1.95)
        pose=O.blend(O.jog_args(jog_phase(1.6)),O.CRAMP_POSE,ease(q))
        pose['knot']=clamp(back(prog(t,1.62,2.05)),0,1.15)
        sh=(math.sin(t*47)*1.3*q,math.sin(t*61)*1.0*q)
        return O.scene(SPEED*(1.6+.12*(1-(1-q)**2)),pose,shake=sh,sweat=q,t=t)
    off=-SPEED*(TOTAL-max(t,38.4))                                     # back outside: stretch, then run again
    if t<38.4: return O.scene(off,O.STRETCH_POSE,t=t)                  # offset reaches 0 at the end, so it loops
    q=prog(t,38.4,39.1)
    o=off
    pose=O.blend(O.STRETCH_POSE,O.jog_args((1.45*(t-TOTAL))%1),ease(q))
    return O.scene(o,pose,dust=(t*1.45*2)%1 if q>.6 else None)

def zoomed(img,s,c):
    w,h=NW/s,NH/s
    x=clamp(c[0]-w/2,0,NW-w); y=clamp(c[1]-h/2,0,NH-h)
    return np.array(Image.fromarray(img).resize((NW,NH),Image.NEAREST,box=(x,y,x+w,y+h)))
_RAD=np.hypot(*np.mgrid[-NH/2:NH/2,-NW/2:NW/2])
def mixim(a,b,k):
    """round iris that opens from the centre, with a thin ring"""
    if k<=0: return a
    if k>=1: return b
    r=ease(k)*(math.hypot(NH/2,NW/2)+4)
    out=np.where((_RAD<r)[...,None],b,a)
    out[(_RAD>=r)&(_RAD<r+4)]=CREAM; out[(_RAD>=r+4)&(_RAD<r+6)]=DARK
    return out

def native(t):
    """art layer only; returns (pixels, scene kind)"""
    if t<3.3 or t>=35.6:
        img,calf=outside_frame(t)
        if 2.55<=t<3.3:
            O.brackets(img,calf,lerp(60,34,ease(prog(t,2.55,2.9))))
        return img,'out'
    if t<4.3:                                                          # dive into the calf
        e=ease(prog(t,3.3,4.3))
        a,calf=outside_frame(t); O.brackets(a,calf,34)
        s=math.exp(math.log(7)*e)
        a=zoomed(a,s,(lerp(180,calf[0],min(1,e*1.6)),lerp(320,calf[1],min(1,e*1.6))))
        b=zoomed(inside_frame(t),lerp(2.2,1.0,e),(180,I.MID-62))
        return mixim(a,b,prog(e,.5,.92)),'dive'
    if t<34.6:
        img=inside_frame(t); x0,y0,z=view(t)
        if z>1.001: img=zoomed(img,z,(x0+NW/z/2,y0+NH/z/2))
        return img,'in'
    e=ease(prog(t,34.6,35.6))                                          # surface again
    a=zoomed(inside_frame(t),lerp(1.0,2.6,e),(180,I.MID-62))
    b,calf=outside_frame(t)
    b=zoomed(b,math.exp(math.log(6)*(1-e)),(lerp(180,calf[0],min(1,(1-e)*1.6)),lerp(320,calf[1],min(1,(1-e)*1.6))))
    return mixim(a,b,prog(e,.15,.6)),'dive'

# ================================================================ text: tiny labels, time marker, watermark
@lru_cache(None)
def font(s): return ImageFont.truetype(os.path.join(EP1,'ps2p.ttf'),s)
def shadowed(d,xy,s,f,al,anchor='la',col=CREAM):
    x,y=xy
    for dx,dy in ((3,3),(-3,0),(3,0),(0,-3),(0,3)): d.text((x+dx,y+dy),s,font=f,fill=DARK+(int(al*(230 if dx==3 and dy==3 else 170)),),anchor=anchor)
    d.text((x,y),s,font=f,fill=col+(int(al*255),),anchor=anchor)
def label(d,t,t0,t1,lines,x,y,target=None,size=24,col=CREAM,plate=False):
    """(x,y) centre of the first line, in art pixels; target is where the leader line ends"""
    if not t0<=t<t1: return
    al=1-prog(t,t1-.2,t1); n=int((t-t0)*34)+1
    f=font(size); lh=int(size*1.55)
    X,Y=x*K,y*K
    wmax=max(f.getlength(s) for s in lines)
    X=clamp(X,48+wmax/2,(1032 if Y+lh*len(lines)<960 else 924)-wmax/2)
    if target is not None:
        tx,ty=target[0]*K,target[1]*K
        sy=Y+lh*len(lines)-size*.3 if ty>Y else Y-size*.9
        sx=clamp(tx,X-wmax/2+12,X+wmax/2-12)
        g=prog(t,t0,t0+.25)
        ex,ey=lerp(sx,tx,g),lerp(sy,ty,g)
        d.line([(sx+3,sy+3),(ex+3,ey+3)],fill=DARK+(int(al*200),),width=3)
        d.line([(sx,sy),(ex,ey)],fill=col+(int(al*255),),width=3)
        if g>=1: d.rectangle([tx-7,ty-7,tx+7,ty+7],fill=col+(int(al*255),),outline=DARK+(int(al*255),),width=3)
    if plate:
        d.rectangle([X-wmax/2-15,Y-size*.5-12,X+wmax/2+15,Y+lh*(len(lines)-1)+size*.5+12],fill=DARK+(int(al*225),))
    for i,s in enumerate(lines):
        m=max(0,min(len(s),n)); n-=len(s)
        if m: shadowed(d,(X-f.getlength(s)/2,Y+i*lh),s[:m],f,al,anchor='lm',col=col)
def marker(d,t,t0,t1,kind,s):
    if not t0<=t<t1: return
    x,y=60,286
    tri=lambda x,dirn: d.polygon([(x,y-13),(x+20*dirn,y),(x,y+13)],fill=CREAM+(255,),outline=DARK+(255,))
    if kind=='play': tri(x,1); tx=x+38
    elif kind=='fast': tri(x,1); tri(x+20,1); tx=x+58
    else: tri(x+20,-1); tri(x+40,-1); tx=x+58
    shadowed(d,(tx,y+1),s,font(24),1.,anchor='lm')

def overlay(t,d):
    cy=keys(t,CAM); warp=I.Warp(I.muscle_edges(contraction(t),t))
    def at(x,y): return to_screen(t,warp.p(x,y,cy))
    GAS_T,REM_T=(255,184,122),(134,234,222)
    label(d,t,1.85,3.25,['KRAM!'],72,226,(150,296),size=32)
    label(d,t,4.5,5.95,['OTOT BETIS'],180,126,at(180,414))
    marker(d,t,6.0,7.6,'rew','MUNDUR')
    marker(d,t,7.6,15.8,'play','SAAT SEGAR')
    marker(d,t,15.8,21.2,'fast','MAKIN LELAH')
    marker(d,t,30.0,34.6,'play','PELAN')
    # the two sensors
    label(d,t,8.2,11.5,['SPINDEL OTOT','= GAS'],98,122,at(100,494),col=GAS_T)
    label(d,t,9.6,11.5,['ORGAN GOLGI','= REM'],258,138,at(322,484),col=REM_T)
    # spinal cord
    label(d,t,13.2,15.7,['SUMSUM TULANG','BELAKANG'],180,112,at(100,I.CY-70),plate=True)
    label(d,t,14.1,15.7,['SARAF PENGGERAK'],238,456,at(I.SOMA[0],I.SOMA[1]+14),plate=True)
    label(d,t,13.6,19.8,['(TEORI NEUROMUSKULAR)'],180,486,None,size=16,plate=True)
    label(d,t,16.6,19.8,['GAS NAIK'],82,132,at(150,I.CY-48),col=GAS_T,plate=True)
    label(d,t,17.8,19.8,['REM MELEMAH'],106,458,at(I.INTER[0],I.INTER[1]+8),col=REM_T,plate=True)
    label(d,t,23.2,25.3,['KRAM'],180,118,at(180,414),size=32)
    # blood vessel: fluids and salt are still flowing
    if 26.6<=t<28.9:
        for name,cells,aim,x,col in (('AIR',I.WATER,140,92,(166,224,252)),('GARAM',I.SALT,232,268,CREAM)):
            x0,y0,v=min(cells,key=lambda c: abs(I.flow(c[0],c[2],27.7)-aim))
            label(d,t,26.6,28.9,[name],x,150,at(I.flow(x0,v,t),y0),col=col,plate=True)
    label(d,t,26.3,28.9,['CAIRAN CUKUP PUN','TETAP BISA KRAM'],180,450,None,size=32,plate=True)
    label(d,t,30.3,32.4,['REGANGKAN'],180,126,None,size=32)
    label(d,t,32.6,34.5,['REM AKTIF LAGI'],232,132,at(322,484),col=REM_T)
    label(d,t,35.7,38.6,['KRAM DISERTAI PUSING','ATAU URINE GELAP?','KE DOKTER.'],180,112,None,size=32,plate=True)
    if 35.9<=t<38.6:
        al=prog(t,35.9,36.3)*(1-prog(t,38.4,38.6))
        d.rectangle([W//2-262,500,W//2+262,566],fill=DARK+(int(al*200),))
        for i,l in enumerate(('SUMBER: SCHWELLNUS 1997 & 2011,','MILLER DKK. 2022')):
            shadowed(d,(W//2,520+i*28),l,font(16),al,anchor='mm')

@lru_cache(None)
def mark():
    L=Image.open(os.path.join(EP1,'logo.png')).convert('RGBA')
    a=L.split()[3]
    ink=Image.new('RGBA',L.size,CREAM+(0,)); ink.putalpha(a)
    sh=Image.new('RGBA',(L.width+6,L.height+6),(0,0,0,0))
    dk=Image.new('RGBA',L.size,DARK+(0,)); dk.putalpha(a.point(lambda v:int(v*.75)))
    for off in ((6,6),(0,3),(3,0),(6,3),(3,6)): sh.alpha_composite(dk,off)
    sh.alpha_composite(ink,(3,3)); return sh
def watermark(ov,d):
    m=mark(); ov.alpha_composite(m,(52,1470))
    shadowed(d,(52+m.width+14,1470+m.height*.62),'@pedagogy.fit',font(24),.95,anchor='lm')

def frame(t):
    img,kind=native(t)
    if 6.0<=t<7.6:                                                     # tape rewind tear
        rng=np.random.RandomState(int(t*30))
        for _ in range(7):
            y=rng.randint(0,NH-10); h=rng.randint(1,6); img[y:y+h]=np.roll(img[y:y+h],rng.randint(-9,10),axis=1)
    big=Image.fromarray(img).resize((W,H),Image.NEAREST).convert('RGBA')
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    overlay(t,d); watermark(ov,d)
    return Image.alpha_composite(big,ov).convert('RGB')
