"""Small pixel-art toolkit: native canvas 360x640, scaled x3 to 1080x1920."""
import numpy as np
from PIL import Image, ImageDraw

W,H=360,640
_B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]],np.float32)/16-.5+1/32
def bayer(x,y): return _B[y&3,x&3]
def clamp(x,a=0.,b=1.): return max(a,min(b,x))
def prog(t,a,b): return clamp((t-a)/(b-a))
def ease(x): return x*x*(3-2*x)
def lerp(a,b,k): return a+(b-a)*k
def mix(a,b,k): return tuple(int(round(p+(q-p)*k)) for p,q in zip(a,b))

def poly_mask(h,w,pts):
    I=Image.new('1',(w,h)); ImageDraw.Draw(I).polygon([(float(x),float(y)) for x,y in pts],fill=1); return np.array(I)
def grow(m):
    o=m.copy(); o[1:]|=m[:-1]; o[:-1]|=m[1:]; o[:,1:]|=m[:,:-1]; o[:,:-1]|=m[:,1:]; return o
def shape(a,pts,col,ol=None):
    m=poly_mask(a.shape[0],a.shape[1],pts)
    if ol is not None: a[grow(m)&~m]=ol
    a[m]=col
    return m
def disk(a,cx,cy,rx,ry,col,ol=None,al=1.):
    h,w=a.shape[:2]
    x0=max(int(cx-rx-2),0); x1=min(int(cx+rx+3),w); y0=max(int(cy-ry-2),0); y1=min(int(cy+ry+3),h)
    if x0>=x1 or y0>=y1: return
    yy=np.arange(y0,y1)[:,None]; xx=np.arange(x0,x1)[None,:]
    d=((xx-cx)/rx)**2+((yy-cy)/ry)**2
    s=a[y0:y1,x0:x1]
    if ol is not None: s[(((xx-cx)/(rx+1))**2+((yy-cy)/(ry+1))**2<=1)&(d>1)]=ol
    m=d<=1
    if al>=1: s[m]=col
    else: s[m]=(s[m]*(1-al)+np.array(col)*al).astype(np.uint8)

def spline(pts,step=.6):
    """Catmull-Rom through the points, sampled about every `step` pixels."""
    P=np.array([pts[0]]+list(pts)+[pts[-1]],float); out=[]
    for i in range(1,len(P)-2):
        p0,p1,p2,p3=P[i-1],P[i],P[i+1],P[i+2]
        n=max(int(np.hypot(*(p2-p1))/step),2)
        u=(np.arange(n)/n)[:,None]
        out.append(.5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u**2+(-p0+3*p1-3*p2+p3)*u**3))
    out.append(P[-2][None,:])
    return np.concatenate(out)
def stroke(a,xy,r,col,ol=None):
    h,w=a.shape[:2]
    def put(rad,c):
        R=int(rad+1)
        for oy in range(-R,R+1):
            for ox in range(-R,R+1):
                if ox*ox+oy*oy<=rad*rad+.3:
                    x=np.round(xy[:,0]+ox).astype(int); y=np.round(xy[:,1]+oy).astype(int)
                    m=(x>=0)&(x<w)&(y>=0)&(y<h); a[y[m],x[m]]=c
    if ol is not None: put(r+1,ol)
    put(r,col)
