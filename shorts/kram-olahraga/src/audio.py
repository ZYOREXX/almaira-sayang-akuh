"""Original chiptune score + SFX for episode 2 (cramps). Synth helpers are the same as episode 1. 120 BPM."""
import numpy as np, sys
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000; D=51.5; N=int(D*SR); mus=np.zeros((N+SR*2,2)); fx=np.zeros((N+SR*2,2)); rg=np.random.RandomState(1)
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
def pad(t0,t1,ns,g=.05):
    n=int((t1-t0)*SR); 
    for i,m in enumerate(ns): put(mus,t0,osc(f(m),n,'sq',.5)*env(n,.25,9,1,.15)*(1+.25*np.sin(2*np.pi*(3+i)*np.arange(n)/SR)),g,(-1)**i*.3)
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
# ---- score (cuts: 0 3.5 7.5 8.5 12.5 15 23 29 32.5 37 42 48 51.5)
HOOK=[76,None,79,None,81,79,76,None]
drive(0,1.25,[(45,0)],1,HOOK)
pad(1.35,3.5,[33,39,45],.045); sneaky(2.0,3.5,44,.8)
sneaky(3.5,5.8,45)
pad(6.2,7.5,[40,47,52],.05); loop(6.5,7.5,lambda t,i:(kick(t,.35) if i%2==0 else snare(t,.12)))
drive(8.5,11,[(48,1),(43,1),(45,0),(41,1)],.9,[72,None,76,None,79,None,76,None,74,None,71,None,72,None,None,None])
drive(11,12.5,[(45,0),(46,1)],1,[69,70,69,70,72,73,72,73])
pad(12.5,15,[45,52,57],.045); loop(12.5,14.5,lambda t,i:note(t,[69,72,76,81][i%4],.18,'sq',.05,.125,dc=.1,s=.1,pan=(-1)**i*.3))
sneaky(15,18,43,.95)
def tug(t,i):
    b=[33,33,None,33,34,None,33,None][i%8]
    if b: bass(t,b,.2,.3)
    if i%2==0: kick(t,.35)
    if i%4==3: snare(t,.12)
    note(t,57+i,.2,'sq',.045,.25,dc=.15,s=.3); note(t,63+i,.2,'sq',.03,.25,dc=.15,s=.3,pan=.3)
loop(18,20,tug)
def alarm(t,i): bass(t,[33,36,39,42][i%4],.1,.28); note(t,[81,78][i%2],.11,'sq',.055,.5,dc=.2,s=.6); kick(t,.3) if i%2==0 else 0
loop(20,21.75,alarm,.125)
pad(21.75,23,[45,51,57],.04)
sneaky(23,26.7,44)
drive(27,29,[(41,1),(43,1)],1,[77,None,81,None,79,None,83,None])
drive(29,32.5,[(48,1),(45,0),(41,1),(43,1)],.8,[76,None,None,79,None,None,84,None,81,None,None,77,None,79,None,None])
sneaky(32.5,37,43,.9)
pad(37,42,[48,55,64],.04); loop(37,42,lambda t,i:(note(t,[72,76,79,84,79,76][i%6],.5,'tri',.09,a=.03,dc=.4,s=.3,pan=(-1)**i*.25),bass(t,36 if i%8<4 else 41,.45,.16) if i%2==0 else 0),.5)
drive(42,48,[(48,1),(41,1),(43,1),(45,0),(41,1),(43,1)],1,[72,None,76,79,None,84,None,79,77,None,81,84,None,81,79,77])
drive(48,49.3,[(48,1)],.9,HOOK)
sneaky(50.2,51.5,45,.95)
# ---- sfx
def gulp(t,g=.2): sweep(t,420,150,.11,'sine',g); sweep(t+.11,160,300,.05,'sine',g*.6)
def slam(t,g=.6): thud(t,g); n=int(.1*SR); put(fx,t,noise(n,800)*env(n,.001,.03),g*.6)
def tick(t,g=.5): n=int(.18*SR); put(fx,t,noise(n,2500)*env(n,.001,.05),g)
def scratch(t,g=.3): n=int(.55*SR); T=np.arange(n)/SR; put(fx,t,(osc(1400*np.exp(-T*5)+90,n,'saw')*.5+noise(n,900,5000)*1.2)*env(n,.002,.3,.3),g)
# hook
for k in range(3): step(.08+k*.31,.2)
whoosh(.95,.35,.3); crack(1.25,.55); slam(1.27,.6); scream(1.32,.75,.13); thud(1.52,.45); pop(3.05,300,900,.16)
for k in range(4): blip(2.05+k*.4,'x',.07)
# bottle
for k in range(3): step(3.55+k*.22,.1)
blip(3.85,'MINUM DULU',.05)
for k in range(5): gulp(4.62+k*.24,.2)
blip(5.2,'MASIH',.05); whoosh(5.75,.3,.3); slam(5.98,.7); pop(6.0,200,520,.14); crack(6.15,.55); slam(6.18,.75); clank(6.35,.14)
# rewind
n=SR; T=np.arange(n)/SR; put(fx,7.5,(osc(500+900*np.abs(np.sin(T*17))+1400*T,n,'sq',.3)*.16+noise(n,1500,7000)*.5)*env(n,.01,2,1,.05),.42); thud(8.46,.5)
# one hour of play
for k in range(12): step(8.6+k*.314,.11)
for t in (9.2,9.9,10.6): gulp(t,.18); sparkle(t+.12,.045)
slam(11.1,.6); creak(11.5,.6,.05)
# zoom
whoosh(12.45,.6,.22); blip(12.8,'SARAF PUSAT'); blip(13.05,'OTOT BETIS'); sweep(14.55,300,2400,.45,'sine',.14,curve=2)
# gas and brake
for t in (15.0,16.5): sweep(t,330,660,.16,'sq',.09,.25,pan=-.4); pop(t+.3,500,900,.07,-.4)
for t in (15.75,17.25): sweep(t,620,300,.16,'sq',.09,.25,pan=.4); clank(t,.07,1.1)
sweep(18.0,500,120,.45,'tri',.2)
for t in (18.5,19.3): sweep(t,150,95,.4,'saw',.06,pan=.45); sweep(t+.42,120,210,.3,'sine',.07,pan=.45)
creak(19.5,.45,.07); crack(20.03,.6); slam(20.05,.75); scream(20.1,.8,.11); blip(20.8,'TEORI UTAMA')
# fact check
thud(23.0,.5); tick(23.6); tick(24.5); blip(25.3,'210 TRIATLET'); blip(26.0,'MIRIP',.07); whoosh(26.6,.2,.25); slam(26.82,1.0); sparkle(27.15)
# water still matters
sparkle(29.5,.07); whoosh(30.1,.35,.3)
for k in range(2): sweep(30.45+k*.3,880,660,.22,'sq',.06,.5)
# pickle lab
gulp(33.05,.3); sweep(33.2,200,900,1.8,'tri',.07); scream(33.5,.3,.07); sparkle(34.34,.07); clank(35.0,.12); sparkle(35.2,.08)
# stretch
creak(37.2,.55,.07); creak(37.85,.55,.06); sweep(38.6,300,1200,.3,'tri',.14); blip(38.72,'REM AKTIF',.06); sparkle(40.4,.11)
# prevention
for t in (42.4,43.0,43.6,44.2): whoosh(t,.22,.2); pop(t+.27,500,1100,.17)
for k in range(4): sweep(45.1+k*.22,[720,960][k%2],[960,720][k%2],.21,'sq',.055,.5)
# punchline
blip(48.2,'SATU GAME LAGI',.05); scratch(49.3); pop(49.35,500,900,.18); crack(49.4,.25); scream(49.5,.35,.06); blip(50.2,'BESOK AJA',.06); slam(50.4,.5); sparkle(50.7,.09)
# ---- mix (sidechain the music under loud fx)
e=np.abs(fx).max(1); k=int(.12*SR); e=np.convolve(e,np.ones(k)/k,'same'); duck=1/(1+2.2*np.clip(e,0,1)); x=mus*.95*duck[:,None]+fx*.9
x=x[:N]; x=sosfilt(butter(2,30,'hp',fs=SR,output='sos'),x,axis=0); x=np.tanh(x*1.5)/1.1; x[-600:]*=np.linspace(1,0,600)[:,None]; x[:960]*=np.linspace(0,1,960)[:,None]
wavfile.write(sys.argv[1] if len(sys.argv)>1 else 'a.wav',SR,(x/np.abs(x).max()*.9*32767).astype(np.int16)); print('peak ok',N/SR)
