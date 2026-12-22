"""Pixel-art drawing primitives (270x480 canvas, upscaled x4)."""
import numpy as np, math, os
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont
from scipy.spatial import cKDTree
W,H=270,480
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=(26,14,26)
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
BAYER=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]],np.float32)/16+1/32
BAY=np.tile(BAYER,(H//4+1,W//4+1))[:H,:W]
def hx(s): s=s.lstrip('#'); return tuple(int(s[i:i+2],16) for i in (0,2,4))
def ramp(*c): return np.array([hx(x) for x in c],np.uint8)
SKIN=ramp('8a4a3c','c47a58','eda877','ffd0a0')
TEAL=ramp('0f4a58','17798a','25aeb2','7be8d8')
NAVY=ramp('171a33','252b52','38427a','5b6bb0')
WHITE=ramp('7f8aa8','b8c2d8','e9eef8','ffffff')
RED=ramp('6b1226','a81f33','dc3a44','ff7f74')
GREEN=ramp('1c5a2c','339a3a','6cd648','c8ff86')
ORNG=ramp('8a3a12','c8641c','f29a34','ffd27a')
LAV=ramp('6a5a9a','a093cc','d6cdf0','f8f4ff')
YEL=ramp('8f6410','cf9a1c','f8ca3c','fff09a')
MUS=ramp('4a0f22','7c1c2e','a92f3a','cf5049','ee8068')
GREY=ramp('23262f','3e4453','6b7488','a9b3c6')
PINK=ramp('7a2450','b0406e','dd6f92','ffb0bc')
def clamp(x,a=0.,b=1.): return max(a,min(b,x))
def prog(t,a,b): return clamp((t-a)/(b-a))
def ease(x): x=clamp(x); return x*x*(3-2*x)
def eout(x): x=clamp(x); return 1-(1-x)**3
def back(x): x=clamp(x); c=1.9; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def lerp(a,b,x): return a+(b-a)*x
def L2(a,b,x): return (lerp(a[0],b[0],x),lerp(a[1],b[1],x))
def new(c=(0,0,0)):
    im=np.empty((H,W,3),np.uint8); im[:]=c; return im
def vgrad(cols,y0=0,y1=H,w=W,h=H):
    c=np.array([hx(x) for x in cols],np.uint8)
    v=np.clip((np.arange(h)-y0)/(y1-y0),0,.9999)*(len(cols)-1)
    b=np.tile(BAYER,(h//4+1,w//4+1))[:h,:w]
    i=np.floor(v)[:,None]; f=v[:,None]-i
    idx=np.clip((i+(f>b)).astype(int),0,len(cols)-1)
    return c[idx]
def box(im,x0,y0,x1,y1): 
    return max(0,int(math.floor(x0))),max(0,int(math.floor(y0))),min(im.shape[1],int(math.ceil(x1))+1),min(im.shape[0],int(math.ceil(y1))+1)
def rect(im,x0,y0,x1,y1,c):
    x0,y0,x1,y1=[int(round(v)) for v in (x0,y0,x1,y1)]
    im[max(0,y0):max(0,y1),max(0,x0):max(0,x1)]=c
def rrect(im,x0,y0,x1,y1,r,ol=OUT):
    """shaded box with outline"""
    rect(im,x0-1,y0-1,x1+1,y1+1,ol); rect(im,x0,y0,x1,y1,r[2]); rect(im,x0,y0,x1,y0+2,r[3]); rect(im,x0,y1-2,x1,y1,r[1]); rect(im,x1-2,y0+2,x1,y1,r[1])
def _cap(im,p0,p1,r0,r1,mode,R=None,ol=OUT,ow=1.25,lum=0.):
    m=max(r0,r1)+3
    a,b,c,d=box(im,min(p0[0],p1[0])-m,min(p0[1],p1[1])-m,max(p0[0],p1[0])+m,max(p0[1],p1[1])+m)
    if c<=a or d<=b: return
    y,x=np.mgrid[b:d,a:c].astype(np.float32)
    dx,dy=p1[0]-p0[0],p1[1]-p0[1]; l2=dx*dx+dy*dy+1e-6
    t=np.clip(((x-p0[0])*dx+(y-p0[1])*dy)/l2,0,1)
    nx=x-p0[0]-t*dx; ny=y-p0[1]-t*dy; rr=r0+(r1-r0)*t
    q=np.hypot(nx,ny)-rr; s=im[b:d,a:c]
    if mode=='o': s[q<=ow]=ol; return
    ins=q<=0; l=(-nx*.45-ny*.75)/np.maximum(rr,1)+lum
    idx=np.where(l>.5,3,np.where(l>-.32,2,np.where(l>-.68,1,0)))
    s[ins]=R[idx[ins]]
def caps(im,L,R,ol=OUT,lum=0.):
    for p0,p1,r0,r1 in L: _cap(im,p0,p1,r0,r1,'o',ol=ol)
    for p0,p1,r0,r1 in L: _cap(im,p0,p1,r0,r1,'f',R,lum=lum)
def ball(im,x,y,r,R,ol=OUT,ry=None,lum=0.):
    ry=ry or r; a,b,c,d=box(im,x-r-2,y-ry-2,x+r+2,y+ry+2)
    if c<=a or d<=b: return
    yy,xx=np.mgrid[b:d,a:c].astype(np.float32); u=(xx-x)/r; v=(yy-y)/ry; q=np.hypot(u,v); s=im[b:d,a:c]
    if ol is not None: s[np.hypot((xx-x)/(r+1.2),(yy-y)/(ry+1.2))<=1]=ol
    l=-.5*u-.75*v+lum; idx=np.where(l>.52,3,np.where(l>-.3,2,np.where(l>-.68,1,0))); ins=q<=1
    s[ins]=R[idx[ins]]
def blob(im,x,y,r,R,t=0,seed=0,wob=.12,ks=(3,5,7),ol=OUT,ry=None,cut=None,spin=1.):
    """amoeba-like body. cut=(angle,halfwidth) opens a mouth"""
    ry=ry or r; m=1+wob*2.2; a,b,c,d=box(im,x-r*m-2,y-ry*m-2,x+r*m+2,y+ry*m+2)
    if c<=a or d<=b: return
    yy,xx=np.mgrid[b:d,a:c].astype(np.float32); u=(xx-x)/r; v=(yy-y)/ry; q=np.hypot(u,v); th=np.arctan2(v,u)
    rg=np.random.RandomState(seed); rad=np.ones_like(q)
    for k in ks: rad=rad+wob*rg.uniform(.4,1)*np.sin(k*th+rg.uniform(0,6.3)+t*rg.uniform(1.5,3.5)*spin)
    s=im[b:d,a:c]; ins=q<=rad; o=q<=rad+1.3/min(r,ry)
    if cut:
        da=np.abs((th-cut[0]+np.pi)%(2*np.pi)-np.pi); mo=(da<cut[1])&(q>.12); ins&=~mo; o&=~((da<cut[1]-.12)&(q>.3))
    if ol is not None: s[o]=ol
    l=(-.5*u-.75*v)/rad; idx=np.where(l>.5,3,np.where(l>-.3,2,np.where(l>-.66,1,0))); s[ins]=R[idx[ins]]
def line(im,p0,p1,c,w=1):
    n=int(max(abs(p1[0]-p0[0]),abs(p1[1]-p0[1])))+1
    xs=np.round(np.linspace(p0[0],p1[0],n)).astype(int); ys=np.round(np.linspace(p0[1],p1[1],n)).astype(int)
    for i in range(w):
        for j in range(w):
            X,Y=xs+i,ys+j; k=(X>=0)&(X<im.shape[1])&(Y>=0)&(Y<im.shape[0]); im[Y[k],X[k]]=c
def pline(im,P,c,w=1):
    for a,b in zip(P,P[1:]): line(im,a,b,c,w)
def poly(im,P,c):
    I=Image.new('1',(im.shape[1],im.shape[0])); ImageDraw.Draw(I).polygon([(float(a),float(b)) for a,b in P],fill=1); im[np.array(I)]=c
@lru_cache(None)
def font(n,s): return ImageFont.truetype(f'{HERE}/{n}.ttf',s)
@lru_cache(None)
def tmask(s,n,size):
    f=font(n,size); b=f.getbbox(s); I=Image.new('1',(b[2]+2,size+4)); d=ImageDraw.Draw(I); d.fontmode='1'; d.text((0,0),s,font=f,fill=1)
    a=np.array(I); ys,xs=np.where(a); return a[ys.min():ys.max()+1,xs.min():xs.max()+1] if len(ys) else a[:1,:1]
def stamp(im,m,x,y,c):
    x,y=int(round(x)),int(round(y)); h,w=m.shape; a,b=max(0,x),max(0,y); e,f=min(im.shape[1],x+w),min(im.shape[0],y+h)
    if e<=a or f<=b: return
    im[b:f,a:e][m[b-y:f-y,a-x:e-x]]=c
def tw(s,n='ps2p',size=8,k=1): return tmask(s,n,size).shape[1]*k
def text(im,x,y,s,c=(255,255,255),n='ps2p',size=8,k=1,anchor='l',ol=OUT,ow=1,shadow=None):
    m=tmask(s,n,size)
    if k>1: m=np.kron(m,np.ones((k,k),bool))
    if anchor=='c': x=x-m.shape[1]/2
    if anchor=='r': x=x-m.shape[1]
    x,y=int(round(x)),int(round(y))
    if shadow is not None: 
        for i in range(-ow,ow+1): stamp(im,m,x+i+1,y+ow+2,shadow)
    if ol is not None:
        for i in range(-ow,ow+1):
            for j in range(-ow,ow+1):
                if i or j: stamp(im,m,x+i,y+j,ol)
    stamp(im,m,x,y,c); return m.shape
def big(im,y,lines,t,t0,cols=None,k=1,size=16,gap=6,x=W/2):
    """punchy caption, words pop line by line"""
    for i,s in enumerate(lines):
        p=prog(t,t0+i*.12,t0+i*.12+.22)
        if p<=0: continue
        c=(cols[i] if cols else (255,255,255)); text(im,x,y+i*(size*k+gap)+(1-back(p))*14,s,c,'ps2p',size,k,'c',OUT,2,shadow=(8,4,10))
def mask_mix(im,mask,c,a):
    im[mask]=(im[mask]*(1-a)+np.array(c)*a).astype(np.uint8)
def dith(im,alpha,c):
    """ordered-dither colour overlay, alpha: array or scalar"""
    im[(BAY<alpha)]=c
def ik(a,b,l1,l2,bend):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=clamp(math.hypot(dx,dy),abs(l1-l2)+.1,l1+l2-.01); n=math.hypot(dx,dy) or 1
    ux,uy=dx/n,dy/n; q=(l1*l1-l2*l2+d*d)/(2*d); h=math.sqrt(max(0,l1*l1-q*q))
    return (a[0]+ux*q-uy*h*bend,a[1]+uy*q+ux*h*bend),(a[0]+ux*d,a[1]+uy*d)
def spark(im,x,y,r,c,c2=(255,255,255),n=8,rot=0.,inner=.45,ol=OUT):
    P=lambda R:[(x+math.cos(rot+i*math.pi/n)*(R if i%2==0 else R*inner),y+math.sin(rot+i*math.pi/n)*(R if i%2==0 else R*inner)) for i in range(2*n)]
    if ol is not None: poly(im,P(r+2.5),ol)
    poly(im,P(r),c); poly(im,P(r*.6),c2)
HANDLE='@pedagogy.fit'
CHIP=(16,66,51,97)           # logo chip, native px; logo.png is overlaid at 1:1 after upscaling
HUD=[None]
def timelab(im,sym,s): HUD[0]=(sym,s)   # drawn last by hud(), so zooms/shakes never touch it
def hud(im):
    """brand block + time label, inside the UI-safe zone (y>=264 px, x>=64 px of 1080x1920)"""
    a,b,c,d=CHIP; rect(im,a-1,b,c+1,d,OUT); rect(im,a,b-1,c,d+1,OUT); rect(im,a+1,b+1,c-1,d-1,(255,255,255)); rect(im,a,b+2,a+1,d-2,(255,255,255)); rect(im,c-1,b+2,c,d-2,(255,255,255))
    text(im,56,85,HANDLE,(255,255,255),'ps2p')
    if not HUD[0]: return
    sym,s=HUD[0]; x,y=56,69; n={'>':1,'>>':2,'<<':2}[sym]
    for o,col in ((1,OUT),(0,(255,214,60))):
        for i in range(n):
            for j in range(9):
                w=5-abs(j-4); xs=x+i*7+(0 if sym[0]=='>' else 6-w); rect(im,xs-o,y+j-o,xs+w+1+o,y+j+1+o,col)
    text(im,x+n*7+4,y+1,s,(255,214,60),'ps2p')
def shift(im,k):
    o=im.copy(); o[k:]=im[:-k]; o[:k]=im[:1]; return o
def label(im,s,tx,ty,px_,py,t,t0,t1=99,col=(255,255,255),lc=None):
    """typed label + leader line, like a lab diagram"""
    if t<t0 or t>t1: return
    p=prog(t,t0,t0+.2); e=(lerp(tx,px_,p),lerp(ty+(9 if py>ty else -2),py,p))
    line(im,(tx+1,ty+(9 if py>ty else -2)+1),(e[0]+1,e[1]+1),OUT); line(im,(tx,ty+(9 if py>ty else -2)),e,lc or col)
    n=int(prog(t,t0+.08,t0+.08+.025*len(s))*len(s))
    if n: 
        w=tw(s); xx=clamp(tx-w/2,6,W-6-w); text(im,xx,ty,s[:n],col,'ps2p')
    if p>=1: rect(im,px_-1,py-1,px_+2,py+2,col)
