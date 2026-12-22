"""Original chiptune score + SFX, synthesised from scratch. 120 BPM, cuts land on the grid."""
import numpy as np, sys
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000; D=40.5; N=int(D*SR); mus=np.zeros((N+SR*2,2)); fx=np.zeros((N+SR*2,2)); rg=np.random.RandomState(1)
f=lambda m:440*2**((m-69)/12)
def env(n,a,d,s=0.,r=.02): 
    t=np.arange(n)/SR; e=np.minimum(1,t/max(a,1e-4))*(s+(1-s)*np.exp(-t/d)); k=int(r*SR); k=min(k,n); e[-k:]*=np.linspace(1,0,k); return e
def osc(fr,n,kind='sq',duty=.5):
    fr=np.broadcast_to(np.asarray(fr,float),(n,)); ph=np.cumsum(fr)/SR
    if kind=='sq': 
        out=np.zeros(n)
        for h in range(1,16): 
            ok=(fr*h<9000); out+=ok*np.sin(2*np.pi*h*ph)*np.sin(np.pi*h*duty)/h*(1.27)
        return out
    if kind=='tri': return 2*np.abs(2*(ph%1)-1)-1
    if kind=='saw': return sum(np.sin(2*np.pi*h*ph)/h*(fr*h<9000) for h in range(1,14))*.6
    return np.sin(2*np.pi*ph)
def noise(n,lo=None,hi=None):
    x=rg.randn(n)*.4
    if lo: x=sosfilt(butter(2,lo,'hp',fs=SR,output='sos'),x)
    if hi: x=sosfilt(butter(2,hi,'lp',fs=SR,output='sos'),x)
    return x
def put(bus,t,x,g=1.,pan=0.):
    i=int(t*SR); 
    if i<0 or i>=len(bus): return
    x=x[:len(bus)-i]; bus[i:i+len(x),0]+=x*g*min(1,1-pan); bus[i:i+len(x),1]+=x*g*min(1,1+pan)
def note(t,m,d,k='sq',g=.12,duty=.25,a=.004,dc=.25,s=.35,pan=0.,vib=0.):
    n=int(d*SR); T=np.arange(n)/SR; put(mus,t,osc(f(m)*(1+vib*np.sin(2*np.pi*6*T)),n,k,duty)*env(n,a,dc,s),g,pan)
def kick(t,g=.5): n=int(.16*SR); T=np.arange(n)/SR; put(mus,t,np.sin(2*np.pi*(45*T+ 9*(1-np.exp(-T*28))/1.3))*env(n,.001,.07),g)
def snare(t,g=.22): n=int(.14*SR); put(mus,t,noise(n,900,9000)*env(n,.001,.05)+.4*osc(190,n,'tri')*env(n,.001,.03),g)
def hat(t,g=.07): n=int(.04*SR); put(mus,t,noise(n,6000)*env(n,.001,.014),g,.2)
def bass(t,m,d=.22,g=.26): note(t,m,d,'tri',g,a=.003,dc=.3,s=.6)
def loop(t0,t1,fn,step=.25):
    i=0
    while t0+i*step<t1-1e-6: fn(t0+i*step,i); i+=1
# ---- score
def sneaky(t0,t1,root=45,g=1.):
    B=[0,None,7,None,3,None,7,6]; M=[12,None,15,None,18,17,15,None,12,None,15,None,19,18,15,None]
    def st(t,i):
        b=B[i%8]; m=M[i%16]
        if b is not None: bass(t,root+b,.16,.26*g)
        if m is not None: note(t,root+12+m,.12,'sq',.085*g,.125,dc=.08,s=.1,pan=-.2)
        if i%4==2: hat(t)
        if i%8==4: snare(t,.1)
    loop(t0,t1,st)
def drive(t0,t1,prog_,g=1.,lead=None,arp=True):
    def st(t,i):
        r=prog_[(i//8)%len(prog_)]; maj=r[1]; 
        bass(t,r[0]+(12 if i%2 else 0),.2,.27*g)
        ch=[0,4 if maj else 3,7,12]
        if arp:
            for k in range(2): note(t+k*.125,r[0]+24+ch[(i*2+k)%4],.1,'sq',.06*g,.125,dc=.07,s=.15,pan=.3)
        if i%4==0: kick(t)
        if i%4==2: snare(t)
        hat(t+.125)
        if lead and lead[i%len(lead)] is not None: note(t,lead[i%len(lead)],.23,'sq',.1*g,.5,dc=.2,s=.45,pan=-.15,vib=.004)
    loop(t0,t1,st)
sneaky(0,3.5,45)
drive(4.5,8.5,[(40,0),(43,1)],1,[64,None,67,64,None,69,70,69,67,None,71,None,74,71,67,None])
def pad(t0,t1,ns,g=.05):
    n=int((t1-t0)*SR); 
    for i,m in enumerate(ns): put(mus,t0,osc(f(m),n,'sq',.5)*env(n,.25,9,1,.15)*(1+.25*np.sin(2*np.pi*(3+i)*np.arange(n)/SR)),g,(-1)**i*.3)
pad(8.5,11,[33,40,45],.05); loop(8.5,11,lambda t,i:(note(t,[57,60,64,69][i%4],.2,'sq',.05,.125,dc=.1,s=.1)),.25)
# tug of war : martial tension
def tug(t,i):
    b=[33,33,None,33,34,None,33,None][i%8]
    if b: bass(t,b+0,.2,.3)
    if i%2==0: kick(t,.35)
    if i%4==3: snare(t,.12)
    if t>12.6: note(t,57+(i%8),.2,'sq',.07,.25,dc=.15,s=.3); note(t,63+(i%8),.2,'sq',.05,.25,dc=.15,s=.3,pan=.3)
loop(11,13.4,tug)
pad(13.6,15,[33,34,39],.045)
sneaky(15,17.05,43); 
drive(17.5,19.5,[(48,1),(43,1)],.85,[76,None,79,None,84,83,79,None])     # laktat bebas
drive(19.5,24.5,[(45,0),(41,1),(43,1),(40,1)],1,[69,69,None,72,None,71,69,None,65,None,69,None,72,None,69,None])
pad(24.5,26.5,[45,51,57],.05); loop(24.5,26.5,lambda t,i:bass(t,33+(i%2),.12,.25))
def alarm(t,i): bass(t,[33,36,39,42][i%4],.1,.3); note(t,[81,78][i%2],.11,'sq',.06,.5,dc=.2,s=.6); kick(t,.3) if i%2==0 else 0
loop(26.5,28,alarm,.125)
sneaky(28,29.55,44)
drive(31,35.5,[(41,1),(43,1),(45,0),(48,1)],1,[65,69,72,None,74,72,69,None,67,71,74,None,76,74,71,None])
drive(35.5,38.3,[(48,1),(41,1),(43,1)],1.05,[72,None,76,79,None,84,None,79,77,None,81,84,None,81,79,77,79,None,83,86])
sneaky(39.0,40.5,45,.95)
# ---- sfx
def sweep(t,a,b,d,k='sq',g=.2,duty=.5,s=.8,pan=0,curve=1.): n=int(d*SR); x=np.linspace(0,1,n)**curve; put(fx,t,osc(a*(b/a)**x,n,k,duty)*env(n,.005,d,s),g,pan)
def thud(t,g=.7): n=int(.3*SR); T=np.arange(n)/SR; put(fx,t,np.sin(2*np.pi*(38*T+3.2*(1-np.exp(-T*30))))*env(n,.001,.12)+noise(n,None,1200)*env(n,.001,.04),g)
def crack(t,g=.5):
    for k in range(5): n=int(.03*SR); put(fx,t+k*.022+rg.rand()*.008,noise(n,1500,8000)*env(n,.0005,.007),g*(1-.12*k))
    sweep(t,320,90,.1,'saw',g*.3)
def scream(t,d=.7,g=.13): n=int(d*SR); T=np.arange(n)/SR; fr=620+420*np.minimum(1,T/.09)-260*T/d; put(fx,t,(osc(fr*(1+.035*np.sin(2*np.pi*9*T)),n,'sq',.3)+.4*osc(fr*1.5,n,'sq',.2))*env(n,.01,d,.9,.1),g)
def pop(t,a=300,b=900,g=.2,pan=0): sweep(t,a,b,.07,'sine',g,pan=pan)
def chomp(t,g=.2,pan=0): sweep(t,520,180,.06,'sq',g,.25,pan=pan); sweep(t+.08,220,560,.06,'sq',g*.8,.25,pan=pan)
def clank(t,g=.18,m=1.): 
    n=int(.35*SR); put(fx,t,sum(osc(q*m,n,'sine')*env(n,.001,.07+.02*i) for i,q in enumerate((1180,1790,2630,3410)))/2+noise(n,3000)*env(n,.001,.01),g)
def blip(t,s='x',g=.05):
    for i in range(len(s)): n=int(.018*SR); put(fx,t+i*.025,osc(1500+(i%3)*160,n,'sq',.5)*env(n,.001,.01),g)
def sparkle(t,g=.08):
    for i,m in enumerate((84,88,91,96,100)): n=int(.3*SR); put(fx,t+i*.05,osc(f(m),n,'tri')*env(n,.002,.1),g*1.6,(-1)**i*.3)
def step(t,g=.25): n=int(.07*SR); put(fx,t,noise(n,None,900)*env(n,.001,.02)*2+osc(110,n,'sine')*env(n,.001,.03),g)
def creak(t,d=.4,g=.06): n=int(d*SR); T=np.arange(n)/SR; put(fx,t,osc(170+60*np.sin(T*13)+90*T/d,n,'saw')*(rg.rand(n)*.3+.7)*(np.sin(2*np.pi*31*T)>0)*env(n,.02,d,.8),g)
def whoosh(t,d=.4,g=.3): n=int(d*SR); x=noise(n,400,5000); put(fx,t,x*np.sin(np.linspace(0,np.pi,n))**2,g)
creak(.1,.35); creak(.6,.75); crack(1.5); scream(1.56,.72)
for k in range(8): step(2.05+k*.17,.12)
for k in range(2): n=int(.16*SR); sweep(2.75+k*.2,760+k*90,1050,.13,'sq',.05,.2)
# rewind
n=SR; T=np.arange(n)/SR; put(fx,3.5,(osc(500+900*np.abs(np.sin(T*17))+1400*T,n,'sq',.3)*.16+noise(n,1500,7000)*.5)*env(n,.01,2,1,.05),.42); thud(4.46,.5)
for r in (0,1): b=4.5+r*1.5; sweep(b+.05,420,170,.8,'sq',.055,.25); clank(b+.02,.13); sweep(b+.9,170,430,.5,'sq',.05,.25); 
whoosh(7.45,.6,.4); sweep(7.55,200,1600,.9,'sine',.16,curve=2)
whoosh(8.5,1.3,.18); blip(8.65,'KULIT'); blip(9.7,'SERAT OTOT'); sweep(10.5,300,2400,.5,'sine',.15,curve=2)
blip(11.2,'MIOSIN'); blip(11.45,'AKTIN')
n=int(.8*SR); T=np.arange(n)/SR; put(fx,12.6,osc(120+260*(T/.8)**2,n,'saw')*(.6+.4*np.sin(2*np.pi*24*T))*env(n,.02,3,1,.02),.16)
pop(13.4,1400,120,.45); thud(13.4,.6); crack(13.42,.4); scream(13.5,.35,.06); sweep(13.7,900,240,1.,'sine',.08)
for t in (15.5,16.2): n=int(.18*SR); put(fx,t,noise(n,2500)*env(n,.001,.05),.55); blip(t,'xx',.06)
thud(17.05,1.0); n=int(.1*SR); put(fx,17.05,noise(n,800)*env(n,.001,.03),.5); sparkle(17.35); sweep(17.9,500,1100,.12,'sq',.07)
for k in range(5): sweep(18.75+k*.18,260,520,.1,'sine',.18)
for k in range(8): sweep(19.6+k*.28,[720,960][k%2],[960,720][k%2],.27,'sq',.05,.5)          # siren
for k in range(7): pop(19.75+k*.2,250,1000,.15,(-1)**k*.4)
for k in range(9): chomp(22.1+k*.27,.09,(-1)**k*.3)
sweep(22.8,110,320,1.,'sine',.12); blip(22.8,'BENGKAK')
blip(24.65,'SARAF'); blip(24.85,'BRADIKININ')
for k in range(9): pop(25.0+k*.16,700+60*k,900+90*k,.09,(-1)**k*.5)
thud(26.5,.6); scream(26.55,.5,.08)
creak(28.15,.6,.07); creak(28.85,.7,.09)
n=int(.4*SR); put(fx,29.55,sum(noise(int(.012*SR),500,3000).repeat(1).tolist() and np.pad(noise(int(.012*SR),500,3000)*env(int(.012*SR),.001,.005),(int(k*.045*SR),n-int(k*.045*SR)-int(.012*SR))) for k in range(5)),.5)
thud(29.66,.8); crack(29.75,.5); scream(29.78,.95,.15)
for k in range(12): t=31.75+k*.25; clank(t,.05 if k%2 else .075,1.3 if k%2 else 1.05)
sparkle(34.1,.12); sweep(34.1,300,1200,.35,'tri',.12)
for k in range(3): step(36.0+k*.5,.3)
sparkle(37.0,.08)
n=int(.55*SR); T=np.arange(n)/SR; put(fx,38.3,(osc(1400*np.exp(-T*5)+90,n,'saw')*.5+noise(n,900,5000)*1.2)*env(n,.002,.3,.3),.32)   # needle scratch
pop(38.35,500,900,.2); blip(38.5,'BRO LEG DAY LAGI',.05); clank(38.95,.1,1.8); crack(39.75,.5); creak(39.4,.3,.06)
# ---- mix (sidechain the music under loud fx)
e=np.abs(fx).max(1); k=int(.12*SR); e=np.convolve(e,np.ones(k)/k,'same'); duck=1/(1+2.2*np.clip(e,0,1)); x=mus*.95*duck[:,None]+fx*.9
x=x[:N]; x=sosfilt(butter(2,30,'hp',fs=SR,output='sos'),x,axis=0); x=np.tanh(x*1.5)/1.1; x[-600:]*=np.linspace(1,0,600)[:,None]
wavfile.write(sys.argv[1] if len(sys.argv)>1 else 'a.wav',SR,(x/np.abs(x).max()*.9*32767).astype(np.int16)); print('peak ok',N/SR)
