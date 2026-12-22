"""Alat gambar episode 3: semua dari alat episode 2 (kanvas 360x640), ditambah bentuk bervolume."""
import os, sys, math
from functools import lru_cache
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','kram-olahraga','src'))
from art import *
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as gauss
OL=(62,26,40)
def R(*h): return np.array([tuple(int(x[i:i+2],16) for i in (0,2,4)) for x in h],np.uint8)
def closed(pts,step=.6):
    """kurva tertutup yang halus lewat titik-titik"""
    P=list(pts); return spline([P[-1]]+P+[P[0],P[1]],step)[int(np.hypot(*np.subtract(P[0],P[-1]))/step):-max(int(np.hypot(*np.subtract(P[1],P[0]))/step),1)]
def pmask(a,pts): return poly_mask(a.shape[0],a.shape[1],pts)
def blob(a,m,ramp,r=16,light=(.45,-.62,.64),tex=None,ol=OL,amb=.0,dith=.8):
    """isi mask dengan arsiran bervolume: tinggi dari jarak ke tepi, cahaya dari kanan atas"""
    ys,xs=np.nonzero(m)
    if not len(ys): return
    h,w=m.shape; y0,y1,x0,x1=max(ys.min()-3,0),min(ys.max()+4,h),max(xs.min()-3,0),min(xs.max()+4,w)
    s=m[y0:y1,x0:x1]
    e=np.pad(s,1,constant_values=False)
    if y0==0: e[0]=e[1]
    if y1==h: e[-1]=e[-2]
    if x0==0: e[:,0]=e[:,1]
    if x1==w: e[:,-1]=e[:,-2]
    d=edt(np.pad(e,int(r),mode='edge'))[int(r):-int(r),int(r):-int(r)]
    k=np.clip(d/r,0,1); z=gauss(np.sqrt(1-(1-k)**2)*r,1.6); gy,gx=np.gradient(z)
    gy,gx=gy[1:-1,1:-1],gx[1:-1,1:-1]; n=np.sqrt(gx*gx+gy*gy+1)
    L=np.array(light)/np.linalg.norm(light)
    lum=np.clip((-gx*L[0]-gy*L[1]+L[2])/n,0,1)*.86+.08+amb
    yy,xx=np.nonzero(s); v=lum[yy,xx]
    if tex is not None: v=v+tex(xx+x0,yy+y0)
    N=len(ramp)-1
    lv=np.clip(np.round(v*N+bayer(xx+x0,yy+y0)*dith),0,N).astype(int)
    if ol is not None: a[grow(m)&~m]=ol
    a[yy+y0,xx+x0]=ramp[lv]
def tint(a,m,col,al):
    a[m]=(a[m]*(1-al)+np.array(col)*al).astype(np.uint8)
def line(a,pts,r,col,ol=None): stroke(a,spline(pts) if len(pts)>2 else np.linspace(pts[0],pts[1],max(int(np.hypot(*np.subtract(pts[1],pts[0]))*1.7),2)),r,col,ol)
