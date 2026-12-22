"""Musik dan efek suara orisinal, disintesis dari nol dan diikat ke gambar.
Motif lari, akor, dan bunyi dasarnya sama dengan episode 2; variasinya musik kantor yang temponya ikut tarikan napas."""
import sys, math, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
import stitch as K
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
    put(fx,t,fade(x,min(.05,d/4),min(.2,d/2)),g)
def drop(t,g=.1,m=0): T=tt(.13); put(fx,t,fade(np.sin(2*np.pi*((430+m)*T+1900*T*T))*np.exp(-T/.04),.003,.02),g,rg.uniform(-.4,.4))
def typing(t,n):
    for i in range(min(n,14)): T=tt(.015); put(fx,t+i/34*1.6,noise(.015,2500,7000)*np.exp(-T/.003),.035)

def breathe(t,d,g,inh):                                             # tarik napas (terang), buang napas (gelap)
    n=int(d*SR); env=np.sin(np.linspace(0,np.pi,n))**1.4; put(fx,t,(noise(d,900,3800) if inh else noise(d,350,1700))[:n]*env,g)
def knock(t,g): T=tt(.09); put(fx,t,fade(noise(.09,220,1500)*np.exp(-T/.018),.001,.02),g,-.2); thud(t,g*1.5,58)
def beep(t,m,g,d=.09): T=tt(d); put(fx,t,fade(np.sign(np.sin(2*np.pi*f(m)*T))*.25+np.sin(2*np.pi*f(m)*T)*.6,.004,.02),g)
def gulp(t): glide(t,.13,210,95,.26); glide(t+.12,.12,120,330,.16); drop(t+.2,.08,-120)
def tick(t,g): T=tt(.02); put(fx,t,noise(.02,2800,8000)*np.exp(-T/.004),g,.25)
def groove(ts,i0=0):
    mel=[64,67,71,72,71,67,69,64]
    for i,t in enumerate(ts,i0):
        step(t,.13); pluck(t,mel[i%8],.07,(-1)**i*.25,.22)
        if i%2==0: pluck(t,[40,40,45,43][(i//2)%4],.11,0,.35)
PH=np.array([K.phase(x) for x in np.arange(0,K.TOTAL,1/200)])
def at_phase(a,b,q,o=0.):                                           # semua waktu saat fase napas = kelipatan q
    out=[]; k=math.ceil((K.phase(a)-o)/q)
    while k*q+o<K.phase(b)-1e-6: out.append(float(np.interp(k*q+o,PH,np.arange(len(PH))/200))); k+=1
    return out
def breaths(a,b,g):                                                 # b(t) naik saat fase 0..0,5 (tarik), turun 0,5..1 (buang)
    for t in at_phase(a,b,1.): d=min(1.5,.5/max(K.keys(t,K.RATE),.3)); breathe(t,d,g,True)
    for t in at_phase(a,b,1.,.5): d=min(1.5,.5/max(K.keys(t,K.RATE),.3)); breathe(t,d,g*.9,False)

# ---- 1. lari, lalu ditusuk
groove(K.steps(0,K.STAB-.02)); 
for k in (0,1): breathe(.12+k*.69,.3,.05,True); breathe(.46+k*.69,.3,.05,False)
whoosh(1.25,.4,.10,1500,9000)
for i,j in enumerate(K.JABS): thud(j,.75-.2*i); beep(j,96,.05,.25); glide(j,.22,2600,900,.07)
for m in (39,45,46): pluck(1.63,m,.10,0,.9)
pad(1.8,2.3,[39,45],.04,.3); creak(1.7,1.2,.10)
whoosh(K.POOF-.03,.5,.16,400,5000,False); [blip(K.POOF+.05+i*.06,m,.07,(-1)**i*.3) for i,m in enumerate((88,83,79,76))]
pluck(3.3,64,.09,-.2,.5); pluck(3.52,69,.09,.2,.6); blip(3.95,84,.10); blip(4.1,88,.10)
whoosh(4.55,1.1,.2,200,6000); glide(4.6,1.0,90,420,.07)
# ---- 2. isi perut
CH=[(45,[57,60,64]),(41,[57,60,65]),(48,[55,60,64]),(43,[55,59,62])]
for i,t in enumerate((5.3,6.8)): pad(t,1.6,[CH[i][0],*CH[i][1]],.024); [pluck(t+j*.38,CH[i][1][(0,1,2,1)[j]]+12,.05,(-1)**j*.3,.4) for j in range(4)]
for t in np.arange(5.4,8.3,.4167): thud(t,.17,46); thud(t+.13,.09,42)
breaths(5.4,8.2,.055); whoosh(8.25,1.0,.14,200,4500)
# ---- 3. kantor: melodi jatuh di setiap seperempat tarikan, jadi makin ngebut bersama napasnya
RIFF=[(57,69),(None,72),(64,76),(None,72),(53,69),(None,72),(60,77),(None,76),(48,67),(None,72),(55,76),(None,79),(55,71),(None,74),(59,79),(None,74)]
for i,t in enumerate(at_phase(9.2,K.CRAMP-.02,.25)):
    lo,hi=RIFF[i%16]; k=K.prog(t,K.BUSY,K.CRAMP); up=2 if k>.6 else 0
    pluck(t,hi+up,.062+.02*k,(-1)**i*.28,.30-.14*k)
    if lo: pluck(t,lo-12+up,.10,0,.34-.12*k)
    if i%2: tick(t,.035+.03*k)
breaths(9.2,K.CRAMP-.1,.075)
for t in at_phase(9.2,K.CRAMP-.1,1.,.42): creak(t-.1,.18,.05); thud(t,.10,90)            # gagang ditarik mentok
for t in at_phase(K.BUSY,K.CRAMP-.1,1.,.95): T=tt(.05); put(fx,t,noise(.05,1500,6000)*np.exp(-T/.012),.07,.4)   # kertas ditumpuk
glide(14.2,3.5,120,520,.045,1.6)
# kram
thud(K.CRAMP,.9,48); glide(K.CRAMP,.45,900,180,.12,3.); [pluck(K.CRAMP+.02,m,.12,0,1.1) for m in (38,44,45)]; creak(K.CRAMP+.1,1.3,.15)
# gedor dinding: satu dentuman per pukulan
for i,h in enumerate(K.HITS):
    knock(h,.42); thud(h,.62,44); [pluck(h,m,.10,0,.28) for m in ((38,50) if i%2==0 else (41,53))]
    for u in (.225,): tick(h+u,.05); pluck(h+u,[62,63,65,66,68,69,71][i],.05,.3,.14)
pad(19.2,3.2,[38,44,50],.024,.2)
# ---- dites
whoosh(K.TEST-.08,.45,.14,300,3500); thud(K.TEST+.36,.35,62); beep(K.TEST+.5,81,.05); beep(K.TEST+.62,81,.05)
for i,t in enumerate(np.arange(K.TEST+.6,K.WALL[0]-.4,.36)):
    m=[45,57,64,57,41,57,65,57,48,55,64,55,43,55,62][i%15]; pluck(t,m,.075,(-1)**i*.25,.2)
    if i%4==3: tick(t,.05)
for t in np.arange(K.TEST+.7,24.6,.33): beep(t,88,.022,.05)
beep(24.4,76,.04,.12); beep(25.3,76,.03,.12)
for i,m in enumerate((72,76,79)): pluck(25.72+i*.1,m,.11,(-1)**i*.2,.6)
breaths(K.TEST+.6,K.WALL[0]-.3,.04)
whoosh(K.WALL[0]-.35,.4,.10,500,5000); whoosh(K.WALL[0],1.0,.17,180,4500)
# ---- 4. selaput perut: gesekan di tiap langkah, lalu sinyal nyeri
for i,s in enumerate(K.steps(28.4,K.FULL[0])):
    h=K.heat(s); d=.26; n=int(d*SR); put(fx,s,noise(d,700,3200+2600*h)[:n]*np.sin(np.linspace(0,np.pi,n))**2,.08+.12*h,(-1)**i*.35); thud(s,.13+.08*h,54)
    if s>29.3: blip(s+.5,74+int(5*h),.03+.05*h,-.45)
pad(28.3,2.6,[45,52,57],.026); pad(30.75,3.2,[41,47,53,56],.028,.25); thud(30.8,.5,48); [pluck(30.82,m,.09,0,.9) for m in (41,53,56)]
whoosh(K.FULL[0]-.05,.95,.13,250,4500,False)
# ---- 5. perut penuh
for i,g in enumerate(K.GULP): gulp(g+.02); creak(g+.1,.3,.06+.02*i); pluck(g,[60,64,67][i]-12,.11,0,.3)
for i,t in enumerate(np.arange(34.6,39.0,.4)): pluck(t,[64,60,57,60,65,60,57,60,67,62,59][i%11],.05,(-1)**i*.3,.26)
thud(36.62,.4,52); pluck(36.62,72,.11,-.2,.6); pluck(36.8,79,.11,.2,.7); pad(36.5,2.6,[48,55,60],.026)
whoosh(K.OUT2[0]-.05,.95,.14,200,5000,False)
# ---- 6. meredakan
for a,b in ((39.7,42.2),(45.4,K.GO)):                               # langkah jalan
    k=0
    for k in range(-40,1):
        t=K.GO+(k/2+.25)/.62
        if a<=t<b: step(t,.10)
pad(39.6,2.8,[48,55,60,64],.03,.5); [pluck(39.75+j*.42,m,.07,(-1)**j*.25,.5) for j,m in enumerate((64,67,71,72,71,67))]
breaths(39.9,42.2,.06); whoosh(K.CALM[0],.8,.11,200,3500)
pad(42.6,2.6,[41,53,57,60],.032,.6); [pluck(43.0+j*.36,m,.065,(-1)**j*.3,.7) for j,m in enumerate((65,69,72,76,72,69))]
breaths(42.4,45.1,.10)
for t in at_phase(42.6,45.0,1.,.45): creak(t-.15,.2,.035)
pad(45.2,2.2,[48,55,60,64],.03,.4); [pluck(45.35+j*.27,m,.075,(-1)**j*.25,.5) for j,m in enumerate((72,76,79,76,74,72))]
g=[t for t in K.steps(K.GO+.02,K.TOTAL-.01)]; groove(g,8-len(g))
for s,n in ((1.8,19),(3.2,23),(5.7,4),(6.2,21),(9.7,21),(14.3,17),(17.8,5),(19.3,25),(K.TEST+.9,25),(K.TEST+2.1,23),(25.7,19),(28.6,20),(29.3,20),(30.8,33),(31.9,16),(34.5,32),(36.6,38),(39.6,13),(40.4,20),(42.8,23),(45.3,28),(45.4,41)): typing(s,n)
x=(mus*.9+fx)[:N]; x=sosfilt(butter(2,32,'hp',fs=SR,output='sos'),x,axis=0)
x[:480]*=np.linspace(0,1,480)[:,None]; n=int(.25*SR); x[-n:]*=np.linspace(1,0,n)[:,None]
x=np.tanh(x/np.abs(x).max()*1.3); wavfile.write(sys.argv[1] if len(sys.argv)>1 else 'a.wav',SR,(x/np.abs(x).max()*.8*32767).astype(np.int16)); print('audio ok',N/SR)
