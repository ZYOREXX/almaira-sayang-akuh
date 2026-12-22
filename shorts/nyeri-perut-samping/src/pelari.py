"""Dunia luar: pelari seluruh badan dari samping, digambar sebagai satu badan utuh.
Tiap anggota badan adalah sapuan bola di sepanjang kurva, jadi bahu, siku, pinggul, dan lutut menyambung tanpa potongan.
Gerak kaki memakai siklus sudut sendi yang mulus, dan telapak yang menapak bergerak secepat lintasannya."""
from bentuk import *
from scipy.interpolate import CubicSpline
import outside as O
SK,SH,ST=O.SKIN,O.SHIRT,O.SHORT; SO=O.SOCK
HAIR=R('1a1014','2a1a1e','3e2628','573634','71493f'); BAND=R('7c2430','a8323a','d84a44','f0705a','ff9c7c')
COR=R('8c3a34','b4483c','d85e48','f07454','ff9470','ffb294'); CRM=R('a8a094','c8c0b0','e0dac8','f0ecdc','faf6e8','fffcf2')
GY=474; HX=186                                                          # tanah dan letak pinggul
TH,SN,AK=84,80,13; TL=106; UA,FA=60,52                                  # paha, betis, tinggi mata kaki; badan; lengan
X0,X1,Y0,Y1=20,356,60,492; YY,XX=np.mgrid[Y0:Y1,X0:X1]
LG=np.array((.45,-.62,.64)); LG=LG/np.linalg.norm(LG)
# ---------------------------------------------------------------- siklus gerak
def _per(k,v): return CubicSpline(k+[1.],v+[v[0]],bc_type='periodic')
FOOT=((-10,13),(17,13),(27,11))                                         # tumit, bola kaki, ujung jari terhadap mata kaki (menghadap kanan)
def rot2(v,a): c,s=math.cos(a),math.sin(a); return np.array([v[0]*c-v[1]*s,v[0]*s+v[1]*c])
def _cycle(kh,vh,kk,vk,kf,vf,duty,lift,n=480,hs=.055,turun=2.5):
    """sudut pinggul dan lutut + kemiringan telapak -> lintasan mata kaki (relatif pinggul dan tanah), tinggi pinggul, laju tanah"""
    p=np.arange(n)/n; r=np.pi/180; h,k,f=_per(kh,vh)(p)*r,_per(kk,vk)(p)*r,-_per(kf,vf)(p)*r
    ax=TH*np.sin(h)+SN*np.sin(h-k); ay=TH*np.cos(h)+SN*np.cos(h-k)
    low=np.max([ay+u*np.sin(f)+v*np.cos(f) for u,v in FOOT],0)          # titik telapak terendah
    half=n//2; both=np.maximum(low,np.roll(low,half)); H_=both.copy()
    if duty<.5:                                                         # fase melayang: pinggul melengkung naik
        a,b=int(duty*n),half
        for o in (0,half):
            i=(np.arange(a,b)+o)%n; u=np.linspace(0,1,b-a); H_[i]=low[a]*(1-u)+low[0]*u+lift*4*u*(1-u)
    from scipy.ndimage import gaussian_filter1d as g1
    H_=g1(H_,n*hs,mode='wrap')-turun                                      # pinggul naik turun tanpa sudut tajam, lutut selalu sedikit menekuk
    bx,by=ax+17*np.cos(f)-13*np.sin(f),ay+17*np.sin(f)+13*np.cos(f)-H_  # bola kaki; 0 = tanah
    m=int(duty*n); line_=np.linspace(bx[0],bx[m-1],m); bx2=bx.copy(); bx2[:m]=line_
    by2=by.copy(); flat=[max((u*np.sin(f[i])+v*np.cos(f[i])) for u,v in FOOT) for i in range(m)]
    by2[:m]=[(17*math.sin(f[i])+13*math.cos(f[i]))-flat[i] for i in range(m)]
    s=n*.018; bx2,by2,f=g1(bx2,s,mode='wrap'),g1(by2,s,mode='wrap'),g1(f,s,mode='wrap')
    X,Y=bx2-17*np.cos(f)+13*np.sin(f),by2-17*np.sin(f)-13*np.cos(f)
    D=np.hypot(X,Y+H_); L=(TH+SN)*.992; w=5.; D2=L-w*np.log1p(np.exp((L-D)/w)); k=D2/D; k=g1(k,n*.02,mode='wrap')   # jarak pinggul ke mata kaki dibatasi halus
    air=np.ones(n); air[:m]=0; air=g1(air,n*.02,mode='wrap'); X=X*(1-air*(1-k)); Y=(Y+H_)*(1-air*(1-k))-H_
    return X,Y,f,H_,(line_[0]-line_[-1])/duty
JOG=_cycle([0,.14,.38,.46,.64,.82,.94],[31,23,-11,-8,24,43,35],[0,.15,.38,.5,.63,.78,.92],[14,36,16,54,88,62,18],
           [0,.07,.2,.3,.38,.5,.63,.78,.92],[9,0,0,-14,-44,-76,-72,-30,9],.38,7)
WALK=_cycle([0,.15,.3,.5,.62,.76,.88],[25,17,3,-12,-3,21,28],[0,.12,.3,.45,.6,.72,.87],[5,15,6,8,38,58,20],
            [0,.09,.3,.45,.6,.72,.87],[12,0,0,-16,-42,-34,8],.60,0,turun=6.)
def _at(c,p): i=(p%1)*len(c); a=int(i); k=i-a; return float(c[a%len(c)]*(1-k)+c[(a+1)%len(c)]*k)
def _legs(C,p):
    return dict(hy=GY-_at(C[3],p),near=(_at(C[0],p),GY+_at(C[1],p),_at(C[2],p)),far=(_at(C[0],p+.5),GY+_at(C[1],p+.5),_at(C[2],p+.5)))
JOG_V,WALK_V=JOG[4],WALK[4]                                             # piksel per siklus
def jog(p):
    w=math.cos(2*math.pi*(p-.84)); v=math.cos(4*math.pi*(p-.2))
    return dict(_legs(JOG,p),lean=.15+.015*v,ht=.02-.03*v,na=(-.16-.62*w,1.62+.16*w),fa=(-.16+.62*w,1.62-.16*w),tw=-5*w,grip=0.,sw=p)
def stand(p,grip=1.):
    """jalan pelan sambil menekan sisi yang nyeri"""
    w=math.cos(2*math.pi*(p-.92)); v=math.cos(4*math.pi*(p-.1))
    return dict(_legs(WALK,p),lean=.13+.012*v,ht=.08-.02*v,na=(-.5,1.9),fa=(.04+.30*w,.42+.14*w),tw=-2*w,grip=grip,sw=p)
def pain(b):
    """membungkuk menekan perut; b = napas 0..1"""
    return dict(hy=GY-158+3*b,near=(-34.,GY-AK*1.,0.),far=(40.,GY-AK*1.,0.),lean=.42-.05*b,ht=.30-.08*b,na=(-.5,1.9),fa=(.34-.05*b,.75),tw=0.,grip=1.,sw=.2)
def blend(a,b,k):
    f=lambda x,y: tuple(lerp(p,q,k) for p,q in zip(x,y)) if isinstance(x,tuple) else lerp(x,y,k)
    return {q:f(a[q],b[q]) for q in a}
# ---------------------------------------------------------------- badan
def tube(P,r,n=44,flat=1.,cut=None):
    """sapuan bola di sepanjang kurva P dengan jari-jari r -> (tinggi, u di sepanjang kurva, geser ke samping)"""
    P=np.array(P,float); s=np.linspace(0,1,len(P)); u=np.linspace(0,1,n)
    C=CubicSpline(s,P)(u) if len(P)>2 else P[0]+(P[1]-P[0])*u[:,None]
    ru=np.linspace(0,1,len(r)) if not isinstance(r,dict) else np.array(list(r)); rv=np.array(r if not isinstance(r,dict) else list(r.values()),float)
    from scipy.interpolate import PchipInterpolator as Pc
    rr=Pc(ru,rv)(u); T=np.gradient(C,axis=0); T/=np.maximum(np.hypot(T[:,0],T[:,1]),1e-6)[:,None]
    Z=np.full(XX.shape,-1.); U=np.zeros(XX.shape); Q=np.zeros(XX.shape)
    for i in range(n):
        x,y=C[i]; k=rr[i]; a,b=int(max(x-k-1-X0,0)),int(max(y-k-1-Y0,0)); c,d=int(min(x+k+2-X0,X1-X0)),int(min(y+k+2-Y0,Y1-Y0))
        if c<=a or d<=b: continue
        dx,dy=XX[b:d,a:c]-x,YY[b:d,a:c]-y; q=k*k-dx*dx-dy*dy; z=np.where(q>0,np.sqrt(np.maximum(q,0))*flat+.01,-1); w=z>Z[b:d,a:c]
        Z[b:d,a:c][w]=z[w]; U[b:d,a:c][w]=u[i]; Q[b:d,a:c][w]=(dx*T[i,1]-dy*T[i,0])[w]
    if cut is not None:                                                 # ujung kain dipotong rata, sedikit melengkung
        t=(XX-C[-1][0])*T[-1][0]+(YY-C[-1][1])*T[-1][1]; o=(XX-C[-1][0])*T[-1][1]-(YY-C[-1][1])*T[-1][0]; Z[t>cut*(1-(o/rr[-1])**2)]=-1
    return Z,U,Q
def light(Z,m,soft=1.5):
    k=gauss(m.astype(float),soft); z=gauss(np.where(m,Z,0),soft)/np.maximum(k,1e-3); gy,gx=np.gradient(np.where(k>.02,z,0))
    v=np.clip((-gx*LG[0]-gy*LG[1]+LG[2])/np.sqrt(gx*gx+gy*gy+1),0,1); return v*.84+.10
def paint(a,m,lum,mats,ol=OL,nool=None):
    """mats: daftar (mask, ramp); garis tepi hanya di luar gabungan bentuk"""
    A=a[Y0:Y1,X0:X1]
    if ol is not None:
        e=grow(m)&~m
        if nool is not None: e&=~nool
        A[e]=ol
    B=bayer(XX,YY)
    for q,rp in mats:
        q=q&m; N=len(rp)-1; A[q]=rp[np.clip(np.round(lum[q]*N+B[q]*.8),0,N).astype(int)]
def edge(q,m):                                                          # garis batas bahan, tetap di dalam badan
    return grow(q)&~q&m
def ik(p,q,l1,l2,s):
    d=np.subtract(q,p).astype(float); D=np.hypot(*d) or 1.; u=d/D; D=min(D,(l1+l2)*.9985)
    x=(l1*l1-l2*l2+D*D)/(2*D); h=math.sqrt(max(l1*l1-x*x,0)); return np.array(p)+u*x+np.array([u[1],-u[0]])*h*s,np.array(p)+u*D
def shoe(a,ank,f,k=1.):
    P_=lambda pts:[tuple(np.array(ank)+rot2(v,f)) for v in pts]; dm=lambda r:(r*np.array([.70,.66,.74])).astype(np.uint8) if k<1 else r
    blob(a,pmask(a,closed(P_([(-12,9),(-11,14),(4,14),(20,14),(28,12),(27,8),(10,8)]))),dm(R('26283a','34384e','4a5068','5e6680')),4,dith=.5)
    blob(a,pmask(a,closed(P_([(-12,10),(-12,1),(-8,-5),(2,-6),(7,-2),(16,3),(26,6),(29,10),(20,12),(0,12)]))),dm(R('98969c','bcbac0','dcdad8','eeece6','fcfaf4')),7)
    A=lambda pts,r,c: line(a,P_(pts),r,tuple(int(v*(.7 if k<1 else 1)) for v in c))
    A([(-10,11),(6,12),(27,10)],0,(150,150,160)); A([(-3,9),(4,3),(8,9)],1,(232,100,76)); 
    for x in (4,8,12): A([(x,-3+x*.42),(x+3,-1+x*.42)],0,(110,110,126))
def leg(a,hip,near,far=False,torso=None):
    """satu kaki; kaki dekat digabung dengan pinggul supaya celananya menyatu"""
    dm=(lambda r:O.dim(r)) if far else (lambda r:r)
    ank0=np.array([HX+near[0],near[1]]); kn,ank=ik(hip,ank0,TH,SN,1); d=(kn-hip)/TH; n=np.array([d[1],-d[0]]); e=(ank-kn)/max(np.hypot(*(ank-kn)),1); ne=np.array([e[1],-e[0]])
    shoe(a,ank,near[2],.7 if far else 1.)
    t1=tube([hip,hip+d*TH*.45+n*3,kn],{0:22,.25:21.5,.6:17,.88:12.5,1:12.2}); s1=tube([hip+[0,1],hip+d*TH*.34+n*2.6,hip+d*TH*.70+n*1.2],{0:23.5,.5:21.5,1:19.5},cut=2.5)
    t2=tube([kn,kn+e*SN*.32-ne*3.5,kn+e*SN*.62-ne*1.5,ank+e*3],{0:12.2,.14:11.4,.34:13,.6:9.4,.86:6.6,1:6.6})
    Z=np.maximum(t1[0],t2[0]); skin=Z>0; short=s1[0]>0
    if not far:
        pv=tube([hip+[-6,3],hip+[0,-14]],{0:24,1:23}); s0=np.maximum(s1[0],pv[0]); short=s0>0; Zs=s0
    else: Zs=s1[0]
    m=skin|short; Zz=np.where(short,Zs+1.5,Z); lum=light(Zz,m)
    sh_=grow(grow(short))&~short&skin; lum[sh_]-=.16                    # bayangan tipis di bawah celana
    sock=(t2[0]>=t1[0])&(t2[1]>.80)&~short
    lum=np.where((s1[1]>.955)&short&(s1[0]>=(pv[0] if not far else -1)),lum-.14,lum)
    side=(np.abs(s1[2]+1)<1.6)&(s1[1]>.12)&(s1[1]<.96)&short&(s1[0]>=(pv[0]-.5 if not far else -1))
    return m,Zz,lum,[(skin,dm(SK)),(sock,dm(SO)),(short,dm(ST)),(side,dm(CRM))],kn,ank
def arm(a,sh,ha,far=False,grip=0.,body=None):
    dm=(lambda r:O.dim(r)) if far else (lambda r:r)
    el,ha=ik(sh,ha,UA,FA,-1); d=(ha-el)/max(np.hypot(*(ha-el)),1); n=np.array([d[1],-d[0]]); u=(el-sh)/UA; nu=np.array([u[1],-u[0]])
    t1=tube([sh,sh+u*UA*.45+nu*1.5,el],{0:12.5,.2:13,.5:11,.85:8.8,1:8.8}); t2=tube([el,el+d*FA*.35+n*.8,ha],{0:8.8,.25:9.6,.6:7.8,1:5.6})
    sl=tube([sh,sh+u*UA*.30+nu*1,sh+u*UA*.66+nu*1.2],{0:14,.4:14.6,1:13.6},cut=2)
    Z=np.maximum(t1[0],t2[0]); skin=Z>0; slv=sl[0]>0; m=skin|slv; Zz=np.where(slv,sl[0]+1,Z); lum=light(Zz,m,1.2)
    lum[grow(grow(slv))&~slv&skin]-=.14; trim=slv&(sl[1]>.89)
    nool=None
    if body is not None:                                                # bahu menyatu dengan kaus: arsiran dilebur, garis tepi hilang
        bm,bl=body; r=np.hypot(XX-sh[0],YY-sh[1]+2); w=np.clip((25-r)/13,0,1); w=w*w*(3-2*w); lum=np.where(bm,lum*(1-w)+bl*w,lum); nool=bm&(r<21)
    paint(a,m,lum,[(skin,dm(SK)),(slv,dm(SH)),(trim,dm(COR))],nool=nool)
    sk=dm(SK); c=np.array(ha)+d*4; T=lambda i: tuple(int(v) for v in sk[i])
    if grip>.55:                                                        # telapak menekan sisi perut
        blob(a,pmask(a,closed([tuple(c-d*7+n*5),tuple(c+n*8),tuple(c+d*7+n*7),tuple(c+d*8-n*6),tuple(c-n*8),tuple(c-d*7-n*5)])),sk,5)
        for i,o in enumerate((6,2,-2,-6)): q=c+d*6+n*o; stroke(a,np.linspace(q,q+d*(8.5-abs(i-1.3)*1.4),14),1,T(4),OL)
        for i,o in enumerate((6,2,-2,-6)): q=c+d*4+n*o; stroke(a,np.linspace(q,q+d*(9-abs(i-1.3)*1.4),14),1,T(4))
        stroke(a,np.linspace(c+n*6,c+n*12+d*4,10),1,T(4),OL); stroke(a,np.linspace(c+n*4,c+n*11+d*4,10),1,T(4))
    else:                                                               # kepalan santai
        blob(a,pmask(a,closed([tuple(c-d*6+n*5),tuple(c+n*8),tuple(c+d*8+n*7),tuple(c+d*9-n*4),tuple(c+d*1-n*8),tuple(c-d*6-n*5)])),sk,6)
        for o in (-2,2): stroke(a,np.linspace(c+d*4+n*o,c+d*8+n*o,7),0,T(1))
        stroke(a,spline([tuple(c+n*5-d*2),tuple(c+n*2+d*4),tuple(c-n*2+d*5)]),0,T(1))
    if not far:
        w=np.array(ha)-d*5; stroke(a,np.linspace(w-n*5.5,w+n*5.5,16),1,(40,44,60),OL); disk(a,w[0]+n[0]*1.5,w[1]+n[1]*1.5,2.6,2.6,(120,220,196),ol=(24,28,40))
    return el,ha
HS=.60
def head(a,c,tilt,face,sw=0.,wind=1.):
    co,si=math.cos(tilt)*HS,math.sin(tilt)*HS
    P=lambda pts: [(c[0]+x*co-y*si,c[1]+x*si+y*co) for x,y in pts]
    dk=(48,24,34)
    for i,(ln,dy) in enumerate(((44,0),(34,9))):                         # ekor ikat kepala berkibar mengikuti langkah
        q=[(-43-ln*k*(.35+.65*wind),-12+dy*k+(1-wind)*ln*k*k*.8+7*k*math.sin(4*math.pi*sw-k*3.2+i)*(.3+.7*wind)) for k in (0,.33,.66,1)]
        line(a,P(q),1,tuple(int(v) for v in BAND[2-i]),OL)
    skin=[(8,-46),(24,-40),(31,-28),(33,-17),(31,-9),(36,0),(42,8),(38,14),(33,16),(36,21),(34,27),(33,33),(33,41),(25,49),(12,48),(0,41),(-10,31),(-17,18),(-20,-4),(-18,-32),(-4,-47)]
    blob(a,pmask(a,closed(P(skin))),SK,14)
    blob(a,pmask(a,closed(P([(32,-30),(33,-43),(24,-54),(8,-61),(-14,-61),(-33,-51),(-45,-33),(-47,-10),(-42,8),(-33,20),(-24,19),(-19,8),(-17,-4),(-9,-8),(-4,-20),(12,-26)]))),HAIR,11)
    for q in ([(24,-50),(6,-52),(-12,-46)],[(-24,-46),(-34,-34),(-38,-22)],[(-36,-2),(-33,8),(-28,13)]): line(a,P(q),0,tuple(int(v) for v in HAIR[4]))
    blob(a,pmask(a,P([(34,-32),(33,-20),(-4,-12),(-45,-5),(-48,-17),(-6,-25)])),BAND,5)
    blob(a,pmask(a,closed(P([(-15,-7),(-7,-10),(0,-4),(-2,6),(-8,14),(-14,8)]))),SK,4); line(a,P([(-10,-2),(-6,2),(-8,6)]),0,tuple(SK[1]))
    if face=='lari':
        shape(a,P([(17,-7),(29,-8),(29,2),(18,2)]),(250,248,240)); shape(a,P([(24,-7),(29,-7),(29,2),(24,2)]),dk); line(a,P([(14,-8),(22,-11),(31,-9)]),0,dk); line(a,P([(13,-17),(22,-19),(32,-16)]),0,(84,48,44))
        shape(a,P([(20,24),(35,21),(33,33),(24,33)]),(96,22,36),dk); line(a,P([(23,25),(33,23)]),0,(250,246,238))
    elif face=='sakit':
        line(a,P([(14,-9),(25,-3),(15,3)]),0,dk); line(a,P([(15,-9),(26,-3),(16,3)]),0,dk); line(a,P([(10,-17),(20,-16),(31,-9)]),1,(60,34,34))
        shape(a,P([(14,21),(36,20),(35,34),(16,34)]),(250,248,240),dk); line(a,P([(15,28),(34,27)]),0,(150,110,120))
        for x in (21,28): line(a,P([(x,22),(x,33)]),0,(170,140,150))
    else:                                                               # tiup napas pelan
        line(a,P([(14,-4),(22,0),(30,-4)]),0,dk); line(a,P([(13,-15),(22,-19),(31,-16)]),0,(60,34,34)); disk(a,*P([(34,27)])[0],2.4,2.6,(96,22,36),ol=dk)
    return P
def person(a,pose,face,puff=0.):
    """gambar pelari; hasilnya titik penting: sisi perut, mulut, kepala"""
    hip=np.array([HX,pose['hy']],float); ln=pose['lean']; g=pose['grip']; tw=pose['tw']
    ax=[hip+[0,2]]                                                       # tulang punggung melengkung: condong bertambah ke atas
    for k in range(4): th=ln*(.55+.3*k); ax.append(ax[-1]+TL/4*np.array([math.sin(th),-math.cos(th)]))
    top=ax[-1]; sh=top+np.array([-2+tw,13]); shf=top+np.array([5-tw,13])
    fk=lambda s,th,fl: s+UA*np.array([math.sin(th),math.cos(th)])+FA*np.array([math.sin(th+fl),math.cos(th+fl)])
    for x,y,r in ((HX+pose['near'][0]+6,pose['near'][1],24),(HX+pose['far'][0]+6,pose['far'][1],22)):  # bayangan di lintasan
        k=clamp(1-(GY-AK-y)/90); disk(a,x,GY+1,(r+6)*(.55+.45*k),4.5,(104,42,44),al=.14+.46*k)
    arm(a,shf,fk(shf,*pose['fa']),True)
    m,Z,lum,mats,_,_=leg(a,hip+[5,0],pose['far'],True); paint(a,m,lum,mats)
    th=ln*1.35; hc=top+np.array([math.sin(th)*44+6,-math.cos(th)*44+4])
    nk=tube([top+[-2,8],(top+hc)/2+[-2,4],hc+[-6,8]],{0:15,.35:10.5,1:10.5}); lum=light(nk[0],nk[0]>0); lum-=.22*np.clip((nk[1]-.45)*3,0,1); paint(a,nk[0]>0,lum,[(nk[0]>0,SK)])
    m,Z,lum,mats,kn,_=leg(a,hip,pose['near'])
    b=1.5*puff; tr=tube([ax[0]+[0,-6],ax[1]+[1,0],ax[2]+[2,0],ax[3]+[1,0],ax[4]+[-1,3]],{0:25.5,.22:23.5,.45:23.5+b,.72:26+b,.9:22,1:16},56,.8)
    shirt=(tr[0]>0)&~((tr[1]<=0)&(((XX-ax[0][0])*math.sin(ln*.55)-(YY-ax[0][1]+6)*math.cos(ln*.55))<-6))
    M=m|shirt; Zz=np.where(shirt,tr[0]+2,Z); lum=np.where(shirt,light(np.where(shirt,tr[0],0),shirt),lum)
    fold=lambda u0,o0,w: .13*np.exp(-((tr[1]-u0-.004*(tr[2]-o0))/.012)**2)*(np.abs(tr[2]-o0)<w)
    if ln>.25: lum=lum-np.where(shirt,fold(.30,10,9)+fold(.40,13,8),0)
    else: lum=lum-np.where(shirt,fold(.20,12,8),0)
    lum[grow(grow(shirt))&~shirt&m]-=.16; hem=shirt&~np.roll(shirt,-2,0)&m; lum[hem]-=.15
    st=shirt&(tr[1]<.80); o=tr[2]+3; mats=mats+[(shirt,SH),(st&(np.abs(o)<4.2),CRM),(st&(np.abs(o)<2.6),COR)]
    paint(a,M,lum,mats)
    P=head(a,hc,pose['ht']+ln*.35,face,pose['sw'],1-g*.75)
    spot=ax[1]*.45+ax[2]*.55+np.array([-3.,0])
    ha=fk(sh,*pose['na']); ha=ha+(spot+np.array([-11,-1])-ha)*g
    arm(a,sh,ha,False,g,(shirt,lum))
    return dict(spot=spot,mouth=np.array(P([(40,27)])[0]),head=hc)
def latar(off):
    """latar episode 2; lintasan bergeser tepat secepat telapak yang menapak, yang jauh lebih pelan"""
    sky,ls=O.layers(); a=sky.copy()
    for (img,mask,_),sp in zip(ls,(.02,.05,.15,.6,1.)):
        s=int(round(off*sp))%W; k=np.roll(mask,-s,axis=1); a[k]=np.roll(img,-s,axis=1)[k]
    return a
def scene(off,pose,face,puff=0.):
    a=latar(off); return a,person(a,pose,face,puff)
