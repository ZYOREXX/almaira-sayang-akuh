"""Original score and sound effects, synthesised from scratch and timed to the picture."""
import sys, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
import kram as K
SR=48000; N=int(K.TOTAL*SR); rg=np.random.RandomState(4)
mus=np.zeros((N+SR*3,2)); fx=np.zeros((N+SR*3,2))
f=lambda m:440*2**((m-69)/12)
def tt(d): return np.arange(int(d*SR))/SR
def fade(x,a=.005,r=.05):
    k,m=max(int(a*SR),1),max(int(r*SR),1); x[:k]*=np.linspace(0,1,k); x[-m:]*=np.linspace(1,0,m); return x
def put(bus,t,x,g=1.,pan=0.):
    i=int(t*SR)
    if i<0 or i>=len(bus): return
    x=x[:len(bus)-i]; bus[i:i+len(x),0]+=x*g*min(1,1-pan); bus[i:i+len(x),1]+=x*g*min(1,1+pan)
def noise(d,lo,hi): return sosfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),rg.randn(int(d*SR)))
def pluck(t,m,g,pan=0.,dec=.3,bus=None):
    T=tt(1.2); w=2*np.pi*f(m)*T
    x=np.sin(w)*np.exp(-T/dec)+.25*np.sin(2*w)*np.exp(-T/(dec*.45))+.08*np.sin(3*w)*np.exp(-T/(dec*.25))
    put(mus if bus is None else bus,t,fade(x,.004,.1),g,pan)
def pad(t,d,notes,g=.03,a=.8):
    T=tt(d+.6)
    for i,m in enumerate(notes):
        x=np.sin(2*np.pi*f(m)*T)+.6*np.sin(2*np.pi*f(m)*1.004*T)+.15*np.sin(4*np.pi*f(m)*T)
        put(mus,t,fade(x,a,.6),g,(-1)**i*.4)
def thud(t,g=.5,f0=50): T=tt(.4); put(fx,t,fade(np.sin(2*np.pi*(f0*T+2.4*(1-np.exp(-T*28))))*np.exp(-T/.11),.002,.05),g)
def step(t,g=.14): T=tt(.1); put(fx,t,noise(.1,90,700)*np.exp(-T/.022),g); thud(t,.07,70)
def whoosh(t,d,g,lo=300,hi=4000,up=True):
    env=np.sin(np.linspace(0,np.pi,int(d*SR)))**2
    ramp=np.linspace(0,1,int(d*SR)); ramp=ramp if up else ramp[::-1]
    put(fx,t,(noise(d,lo,hi*.35)*(1-ramp)+noise(d,hi*.35,hi)*ramp)*env,g)
def glide(t,d,f0,f1,g,vib=0.):
    T=tt(d); ph=2*np.pi*np.cumsum(f0*(f1/f0)**(T/d))/SR
    put(fx,t,fade(np.sin(ph+vib*np.sin(2*np.pi*11*T)),.02,.08),g)
def blip(t,m,g,pan=0.): T=tt(.16); put(fx,t,fade((np.sin(2*np.pi*f(m)*T)+.2*np.sin(4*np.pi*f(m)*T))*np.exp(-T/.045),.002,.02),g,pan)
def creak(t,d,g):
    T=tt(d); rate=26+10*np.sin(T*5)
    saw=np.mod(np.cumsum(rate)/SR,1.); x=noise(d,180,1100)*np.exp(-saw/.18)
    put(fx,t,fade(x,.05,.2),g)
def drop(t,g=.1,m=0): T=tt(.13); put(fx,t,fade(np.sin(2*np.pi*((430+m)*T+1900*T*T))*np.exp(-T/.04),.003,.02),g,rg.uniform(-.4,.4))
def typing(t,n):
    for i in range(min(n,14)): T=tt(.015); put(fx,t+i/34*1.6,noise(.015,2500,7000)*np.exp(-T/.003),.035)

# ---- on the track: light groove, footsteps on the footfalls
def groove(a,b):
    t=a; i=0
    mel=[64,67,71,72,71,67,69,64]
    while t<b-.05:
        step(t,.13)
        pluck(t,mel[i%8],.07,(-1)**i*.25,.22); 
        if i%2==0: pluck(t,[40,40,45,43][(i//2)%4]+0,.11,0,.35)
        t+=1/2.9; i+=1
groove(0,1.6)
thud(1.62,.8); creak(1.65,1.6,.16); glide(1.62,.5,f(58),f(51),.12)
for m in (39,45,46): pluck(1.66,m,.09,0,.9)
pad(1.8,2.0,[39,45],.04,.3)
blip(2.58,84,.11); blip(2.74,88,.11)
whoosh(3.25,1.15,.2,200,6000); glide(3.3,1.0,90,420,.07)

# ---- inside the leg: warm drone, heartbeat, sparse arpeggio
CH=[(45,[57,60,64]),(41,[57,60,65]),(48,[55,60,64]),(43,[55,59,62])]
t=4.2; i=0
while t<34.4:
    root,ch=CH[i%4]
    tense=15.6<t<25.
    pad(t,3.2,[root,*ch] if not tense else [root,root+6,ch[1]],.022)
    if not (15.6<t<23.):
        for j,n in enumerate((0,1,2,1)): pluck(t+j*.8,ch[n]+12,.045,(-1)**j*.3,.45)
    t+=3.2; i+=1
t=4.4
while t<34.4:                                                   # heartbeat, quicker when tired
    period=K.keys(t,[(15.8,.95),(21.0,.5),(25.0,.62),(31.0,.95)])
    thud(t,.2,44); thud(t+.17,.12,40); t+=period
creak(4.35,1.6,.13)
for k in range(9):                                              # tape rewind
    glide(6.02+k*.17,.13,1500-k*90,520,.05)
whoosh(6.0,1.6,.09,800,7000,False)
whoosh(11.4,1.5,.08,150,1800,False)                             # travel down the nerve
for e in K.E_GAS:                                               # impulses arriving at the motor neuron
    a=e+K.TRAVEL['gas']
    if 11.8<a<20.5: blip(a,81,.055,-.3)
for e in K.E_REM:
    a=e+K.TRAVEL['rem']+K.TRAVEL['inh']
    if 11.8<a<20.5 or 30.4<a<34.2: blip(a,62 if a<29 else 69,.07,.3)
for e in K.E_FIRE:
    if 9.0<e<23.5: blip(e,52+int(8*K.clamp((e-15.8)/5)),.045+.05*K.clamp((e-15.8)/5))
glide(16.0,5.2,110,440,.04,2.0)                                 # riser while fatigue builds
whoosh(19.9,1.4,.09,200,3000)
for d in range(4):                                              # fibres seize one group after another
    s=21.3+.42*d; thud(s+.2,.28+.07*d,55-4*d); creak(s,.6,.09)
thud(23.2,.85,46)
for m in (38,44,45): pluck(23.22,m,.1,0,1.0)
creak(23.4,1.8,.11)
whoosh(25.3,1.1,.07)
for k in range(20): drop(26.2+k*.14+rg.uniform(-.03,.03),.05,int(rg.uniform(-60,160)))
# ---- stretch and release
whoosh(30.0,2.6,.1,150,2500)
for d in range(4):
    s=30.8+.6*(3-d)+.6
    pluck(s,[72,76,79,84][3-d],.12,(-1)**d*.3,.7,fx)
pad(32.6,2.4,[48,55,64,67],.035)
whoosh(34.5,1.2,.18,200,5000,False)
# ---- back on the track
pad(35.6,4.0,[48,55,60,64],.03,.6)
for j,m in enumerate((72,76,79,76,74,72)): pluck(35.9+j*.45,m,.075,(-1)**j*.25,.5)
groove(38.45,K.TOTAL)
for s,n in ((1.85,5),(4.5,10),(8.2,17),(9.6,17),(13.2,20),(14.1,15),(16.6,8),(17.8,11),(23.2,4),(26.3,31),(30.3,9),(32.6,14),(35.7,47)):
    typing(s,n)

x=(mus*.9+fx)[:N]; x=sosfilt(butter(2,32,'hp',fs=SR,output='sos'),x,axis=0)
x[:480]*=np.linspace(0,1,480)[:,None]; n=int(.25*SR); x[-n:]*=np.linspace(1,0,n)[:,None]
x=np.tanh(x/np.abs(x).max()*1.3); wavfile.write(sys.argv[1] if len(sys.argv)>1 else 'a.wav',SR,(x/np.abs(x).max()*.8*32767).astype(np.int16)); print('audio ok',N/SR)
