"""Alat suara bersama mulai episode 8: semua bunyi disintesis dari nol. Bunyi dasar dan motif lagunya sama dengan episode 5 sampai 7.
Pakai: from suara import *; susun bunyi; selesai(total_detik, 'a.wav')."""
import math, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR=48000; rg=np.random.RandomState(4)
mus=np.zeros((SR*80,2)); fx=np.zeros((SR*80,2))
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
def pop(t,g=.3,m=0): T=tt(.16); put(fx,t,fade(np.sin(2*np.pi*np.cumsum((520+m)*np.exp(-T*26)+150)/SR)*np.exp(-T/.045),.001,.03),g); put(fx,t,noise(.03,900,5000)*np.exp(-tt(.03)/.006),g*.5)
def boing(t,g=.09): T=tt(.45); put(fx,t,fade(np.sin(2*np.pi*np.cumsum(260+150*np.exp(-T*7)*np.sin(2*np.pi*13*T))/SR)*np.exp(-T/.15),.004,.08),g)
def squeak(t,d,f0,f1,g): T=tt(d); fr=f0*(f1/f0)**(T/d)*(1+.05*np.sin(2*np.pi*17*T)); ph=2*np.pi*np.cumsum(fr)/SR; put(fx,t,fade(np.sin(ph)+.3*np.sin(2*ph),.03,.04),g)
def buzz(t,g=.07): T=tt(.34); put(fx,t,fade(np.sign(np.sin(2*np.pi*98*T))*.5+np.sin(2*np.pi*147*T)*.4,.005,.08),g)
MEL=[64,67,71,72,71,67,69,64]; BAS=[40,40,45,43]
CH=[(45,[57,60,64]),(41,[57,60,65]),(48,[55,60,64]),(43,[55,59,62])]
def bel(t,m,g,pan=0.,dec=.5):                                       # lonceng es: nada tambahan yang tidak bulat
    T=tt(1.6); w=2*np.pi*f(m)*T; x=np.sin(w)*np.exp(-T/dec)+.35*np.sin(2.76*w)*np.exp(-T/(dec*.35))+.15*np.sin(5.4*w)*np.exp(-T/(dec*.15)); put(mus,t,fade(x,.002,.2),g,pan)
def kling(t,g=.1,m=0):                                              # es batu kena gelas
    T=tt(.3); put(fx,t,fade(sum(np.sin(2*np.pi*(q+m)*T)*np.exp(-T/d) for q,d in ((2350,.07),(3710,.045),(5230,.03)))/2,.001,.05),g,rg.uniform(-.4,.4))
def tepuk(t,g=.16,pan=0.):                                          # tepuk tangan
    for o in (0,.011,.023): T=tt(.12); put(fx,t+o,fade(noise(.12,900,4200)*np.exp(-T/(.012 if o<.02 else .035)),.001,.03),g,pan)
def ketuk(t,g=.14): T=tt(.06); put(fx,t,noise(.06,3200,9000)*np.exp(-T/.012),g,.2)
def bip(t,m,g,d=.1,pan=0.,bus=None):                                 # nada synth lembut (gelombang segitiga)
    T=tt(d+.12); w=2*np.pi*f(m)*T; x=np.sin(w)-np.sin(3*w)/9+np.sin(5*w)/25; put(mus if bus is None else bus,t,fade(x*np.exp(-T/(d*1.4)),.004,.05),g,pan)
def pukul(t,g=.4): T=tt(.3); put(fx,t,fade(np.sin(2*np.pi*(46*T+3.4*(1-np.exp(-T*34))))*np.exp(-T/.09),.001,.05),g)      # bas drum
def air(t,d,g,lo=300,hi=2600):                                       # aliran cairan: desis dengan gelembung
    n=int(d*SR); T=tt(d)[:n]; put(fx,t,fade(noise(d,lo,hi)[:n]*(.7+.3*np.sin(2*np.pi*7*T)*np.sin(2*np.pi*2.3*T)),min(.12,d/4),min(.2,d/3)),g)
    for _ in range(int(d*7)): drop(t+rg.uniform(0,d),g*.9,rg.randint(-160,200))
def lagu(a,b,bpm=132,g=.085,k0=0,up=0,bas=True,kilap=.045,drum=0.,mel=None,wave=pluck):
    """motif keluarga Pedagogy Fit: satu nada tiap ketukan, isian di ketukan ganjil, bas tiap dua ketukan"""
    M=mel or MEL; q=60/bpm; n=0
    while a+n*q/2<b-1e-6:
        t=a+n*q/2; i=n//2+k0
        if n%2==0: wave(t,M[i%len(M)]+up,g,(-1)**i*.25); kilap and bel(t,M[i%len(M)]+12+up,kilap,(-1)**i*.3,.2)
        elif n%4==3: pluck(t,M[(i+2)%len(M)]+up,g*.5,.2,.14)
        if bas and n%4==0: pluck(t,BAS[(n//4+k0)%4],.15,0,.3)
        if drum: n%4==0 and pukul(t,drum); n%4==2 and tepuk(t,drum*.42,.15); ketuk(t,drum*(.22 if n%2 else .12))
        n+=1
def suasana(a,b,total,g=.022,lo=260,hi=1500): n=b-a; T=tt(n); put(fx,a,fade(noise(n,lo,hi)*(.7+.3*np.sin(T*2.1)*np.sin(T*.9+1)),.25 if a>.1 else .01,.3 if b<total else .01),g)
def selesai(total,path):
    N=int(total*SR); x=(mus*.95+fx)[:N]; x=sosfilt(butter(2,32,'hp',fs=SR,output='sos'),x,axis=0)
    x[:240]*=np.linspace(0,1,240)[:,None]; n=int(.02*SR); x[-n:]*=np.linspace(1,0,n)[:,None]
    x=np.tanh(x/np.abs(x).max()*1.3); wavfile.write(path,SR,(x/np.abs(x).max()*.8*32767).astype(np.int16)); print('audio ok',total)
