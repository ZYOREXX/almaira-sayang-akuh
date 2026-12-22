"""Original calm score and a few soft sound cues, synthesised from scratch."""
import sys, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
from kram import CUTS, TOTAL
SR=48000; N=int(TOTAL*SR); rg=np.random.RandomState(1)
mus=np.zeros((N+SR*3,2)); fx=np.zeros((N+SR*3,2))
f=lambda m:440*2**((m-69)/12)
def put(bus,t,x,g=1.,pan=0.):
    i=int(t*SR); x=x[:len(bus)-i]; bus[i:i+len(x),0]+=x*g*min(1,1-pan); bus[i:i+len(x),1]+=x*g*min(1,1+pan)
def tt(d): return np.arange(int(d*SR))/SR
def fade(x,a=.005,r=.05):
    k,m=int(a*SR),int(r*SR); x[:k]*=np.linspace(0,1,k); x[-m:]*=np.linspace(1,0,m); return x
def mallet(t,m,g=.12,pan=0.,dec=.42,bus=None):
    T=tt(1.6); w=2*np.pi*f(m)*T
    x=np.sin(w)*np.exp(-T/dec)+.22*np.sin(2*w)*np.exp(-T/(dec*.5))+.06*np.sin(4.01*w)*np.exp(-T/(dec*.18))
    put(mus if bus is None else bus,t,fade(x,.004,.1),g,pan)
def pad(t,d,notes,g=.028):
    T=tt(d+.8)
    for i,m in enumerate(notes):
        x=np.sin(2*np.pi*f(m)*T)+.5*np.sin(2*np.pi*f(m)*1.003*T)+.12*np.sin(4*np.pi*f(m)*T)
        put(mus,t,fade(x,.7,.8),g,(-1)**i*.35)
def bass(t,m,g=.16):
    T=tt(1.1); put(mus,t,fade((np.sin(2*np.pi*f(m)*T)+.15*np.sin(4*np.pi*f(m)*T))*np.exp(-T/.55),.012,.1),g)
def noise(d,lo,hi): return sosfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),rg.randn(int(d*SR)))
def brush(t,g=.018): T=tt(.09); put(mus,t,noise(.09,3500,9000)*np.exp(-T/.028),g,.25)
# ---- music: 92 BPM, one chord per bar
BEAT=60/92; BAR=4*BEAT
CH=[(48,[60,64,67,74]),(45,[57,60,64,67]),(41,[57,60,64,69]),(43,[59,62,64,67])]
PAT=[(0,0),(1,2),(2.5,1),(3,3)]
bar=0; t=0.
while t<TOTAL-.5:
    root,ch=CH[bar%4]; pad(t,BAR,ch[:3]); bass(t,root); bass(t+2*BEAT,root+7,.09)
    for beat,n in PAT: mallet(t+beat*BEAT,ch[n]+12,.075 if beat else .095,(-1)**n*.25)
    for b in range(4): brush(t+b*BEAT+BEAT/2)
    t+=BAR; bar+=1
# ---- cues (scene start times come from the cut list)
start=dict(zip([c[0].__name__ for c in CUTS],np.cumsum([0]+[d for _,d in CUTS])))
def step(t): T=tt(.08); put(fx,t,noise(.08,120,900)*np.exp(-T/.02),.11)
def thud(t,g=.55): T=tt(.35); put(fx,t,fade(np.sin(2*np.pi*(52*T+2.2*(1-np.exp(-T*28))))*np.exp(-T/.1),.002,.05),g)
def swipe(t,d=.34,g=.09): put(fx,t,noise(d,700,5000)*np.sin(np.linspace(0,np.pi,int(d*SR)))**2,g)
def tick(t,m=84,g=.07): mallet(t,m,g,0,.09,fx)
def chime(t,ms=(76,83),g=.1):
    for i,m in enumerate(ms): mallet(t+i*.12,m,g,(-1)**i*.2,.55,fx)
def drop(t,g=.12): T=tt(.14); put(fx,t,fade(np.sin(2*np.pi*(420*T+1600*T*T))*np.exp(-T/.05),.004,.02),g)
s=start['S_hook']
for k in range(4): step(s+.1+k*.35)
thud(s+1.62); mallet(s+1.66,51,.14,0,.5,fx); mallet(s+1.7,58,.1,0,.5,fx)
s=start['S_bottle']; drop(s+.15); swipe(s+1.45); thud(s+1.75,.22)
s=start['S_ironman']; tick(s+.5); tick(s+.85); chime(s+2.2)
s=start['S_diff']; tick(s+.6,81,.1); tick(s+1.7,86,.1)
s=start['S_nerve']
T=tt(2.3); put(fx,s+2.85,fade(np.sin(2*np.pi*(180*T+38*T*T))*(.7+.3*np.sin(2*np.pi*(4*T+1.6*T*T))),.4,.25),.055)
thud(s+5.75); mallet(s+5.8,51,.13,0,.6,fx)
s=start['S_stretch']; swipe(s+.35,1.0,.05); chime(s+3.7,(72,76,79),.085)
s=start['S_water']; drop(s+.35); drop(s+.8,.09); drop(s+1.25,.07)
s=start['S_doctor']; chime(s+1.6,(81,76),.12)
s=start['S_end']; chime(s+.4,(72,79,84),.09)
x=(mus*.9+fx)[:N]; x=sosfilt(butter(2,35,'hp',fs=SR,output='sos'),x,axis=0)
x[:960]*=np.linspace(0,1,960)[:,None]; n=int(1.2*SR); x[-n:]*=np.linspace(1,0,n)[:,None]
wavfile.write(sys.argv[1] if len(sys.argv)>1 else 'a.wav',SR,(x/np.abs(x).max()*.8*32767).astype(np.int16)); print('audio ok',N/SR)
