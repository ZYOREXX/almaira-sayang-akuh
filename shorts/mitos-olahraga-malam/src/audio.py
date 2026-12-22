"""Musik dan efek suara orisinal, disintesis dari nol dan diikat ke jadwal gambar di malam.py.
Bunyi dasar, akor, dan motif larinya sama dengan episode sebelumnya. Variasinya: kotak musik nina bobo, jangkrik, derap kaki kasur, dan drum jantung yang melambat."""
import sys, math, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
import malam as K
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
def retak(t,g):
    thud(t,g*.5,70)
    for i in range(9): T=tt(.03); put(fx,t+rg.uniform(0,.14),noise(.03,1800,9000)*np.exp(-T/.004),g*rg.uniform(.4,1),rg.uniform(-.6,.6))
def kotak(t,m,g,pan=0.):                                             # kotak musik: denting pendek, dua lapis
    bel(t,m,g,pan,.55); pluck(t,m-12,g*.35,pan,.35)
def lagu(a,b,g=.07,e=.21,k0=0,up=12,bas=True):                      # motif keluarga, dimainkan kotak musik
    for i in range(int((b-a)/e+1e-6)):
        t=a+i*e
        if i%2==0: kotak(t,MEL[(i//2+k0)%8]+up,g,(-1)**(i//2)*.3)
        elif i%4==3: bel(t,MEL[(i//2+k0+2)%8]+up,g*.4,.2,.2)
        if bas and i%4==0: pluck(t,BAS[(i//4+k0)%4],.12,0,.32)
def jangkrik(a,b,g=.02):
    t=a
    while t<b-.4:
        for j in range(3): T=tt(.045); put(fx,t+j*.065,np.sin(2*np.pi*4300*T)*np.sin(np.pi*T/.045)**2,g,.5 if int(t*2)%2 else -.5)
        t+=rg.uniform(.55,.95)
def derap(a,b,g=.13):                                                # empat kaki kasur, serempak dengan putaran di gambar (CAD)
    h=1/K.CAD/4; i=int(math.ceil(a/h))
    while i*h<b: t=i*h; step(t,g*(1. if i%2==0 else .65)); i+=1
def domba(t,g=.05):                                                  # embik kecil
    T=tt(.42); fr=560*(1-.12*T/.42); ph=2*np.pi*np.cumsum(fr)/SR; x=(np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3*ph))*(.6+.4*np.sin(2*np.pi*17*T)); put(fx,t,fade(x,.05,.12),g)
def saklar(t): tick(t,.22); knock(t+.02,.10)
jangkrik(1.9,3.4); jangkrik(26.2,41.5,.014); jangkrik(41.6,45.8)
# ---- 1. hook: kasur ngebut, lompat, ngerem
bel(0,88,.10); derap(0,K.LOMPAT[0]); derap(K.LOMPAT[1],K.REM[0]+.2); e=1/K.CAD/2
for i in range(int(K.REM[0]/e)+1):
    t=i*e; pluck(t,MEL[i%8],.10,(-1)**i*.25,.2); bel(t,MEL[i%8]+12,.05,(-1)**i*.3,.2)
    if i%2==0: pluck(t,BAS[(i//2)%4],.14,0,.3)
boing(K.LOMPAT[0],.12); glide(K.LOMPAT[0],.32,330,760,.07); glide(K.LOMPAT[0]+.32,.3,760,300,.05); thud(K.LOMPAT[1],.6,52); whoosh(K.LOMPAT[0],.6,.10,400,5000)
squeak(K.REM[0],.42,1500,620,.07); whoosh(K.REM[0],.5,.12,700,6000,False); thud(K.REM[0]+.1,.75,50)
[bel(K.REM[0]+.12+i*.07,m,.09,(-1)**i*.35) for i,m in enumerate((76,79,83,88))]; pad(K.REM[0]+.12,1.6,[48,55,60,64],.03,.2)
[kotak(2.35+i*.21,m,.07,(-1)**i*.25) for i,m in enumerate((79,None,76,72)) if m]; [thud(2.1+i*.21,.16,58) for i in range(6)]
whoosh(K.SEL_[0],.8,.24,250,4500)
# ---- 2. gedung badan: drum jantung = ketukan musik, tiap pukulan pas dengan gambar
def pukul(ph): return ph/2.4 if ph<=2.4*K.JEDA else (ph-1.2*K.JEDA)/1.2          # kebalikan rumus fase di gdg()
for n in range(int(2.4*K.SEL_[1])*2,2*60):
    t=pukul(n/2+.25)                                                              # pukulan kiri dan kanan bergantian
    if t<K.SEL_[1]-.3: continue
    if t>K.PADAM[0]+.05: break
    thud(t,.34 if n%2==0 else .24,66 if n%2==0 else 84); knock(t,.05)
    if n%2==0: pluck(t,MEL[(n//2)%8],.075,(-1)**(n//2)*.25,.2)
    if n%4==0: pluck(t,BAS[(n//4)%4],.13,0,.3)
for s,x in zip(K.SOROT,((64,71),(65,72),(67,74))): pop(s,.2,120); [bel(s+.03+i*.08,m+12,.075,(-1)**i*.3) for i,m in enumerate(x)]
n=1.8; T=tt(n); put(fx,K.SOROT[1],fade(noise(n,300,2200)*(.6+.4*np.sin(T*31)),.1,.3),.07)      # tungku
[blip(K.SOROT[2]+.1+i*.11,84+(i*5)%7,.05,(-1)**i*.4) for i in range(13)]                        # otak masih cerewet
pad(K.JEDA,K.NAIK[0]-K.JEDA,[45,52,57,60],.028)
for i,z in enumerate(K.PADAM): saklar(z); glide(z+.05,.45,480-i*60,220-i*30,.05); [kotak(z+.2+j*.16,m-i*2,.07,(-1)**j*.3) for j,m in enumerate((84,79,76))]
[breathe(14.1+i*.75,.7,.05,i%2==0) for i in range(2)]; bel(14.05,84,.07); whoosh(K.NAIK[0],1.2,.13,250,4000)
# ---- 3. bintang: satu nada per bintang, naik pelan
SK=[60,62,64,67,69]; d=(K.BINT[1]-K.BINT[0])/23
for i in range(23): m=SK[i%5]+12*(i//5)-(12 if i>=15 else 0)+(12 if i<5 else 0); bel(K.BINT[0]+i*d,m,.062,math.sin(i)*.4,.4)
pad(K.BINT[0],3.3,[48,55,60,64],.026); glide(K.GARIS[0],K.GARIS[1]-K.GARIS[0],500,1300,.04,2.)
pop(K.JADI,.3,80); [bel(K.JADI+.03+i*.07,m,.08,(-1)**i*.35) for i,m in enumerate((72,76,79,84,88))]; domba(K.JADI+.35); lagu(K.JADI+.9,K.TURUN[0]-.1,.062)
pad(K.JADI+.9,4.,[45,52,57,60],.022); glide(K.TURUN[0],.95,1000,300,.07,2.); whoosh(K.TURUN[0],.9,.13,300,5000,False); thud(K.TURUN[1],.4,60); boing(K.TURUN[1],.08)
# ---- 4. pagar jam
lagu(K.TURUN[1]+.1,K.STOP[2][0]-.6,.05,.21)
def jalan(a,b): [step(t,.07) for t in np.arange(a,b,.13)]
def lompat(o):                                                       # cari waktu domba melewati pagar
    ts=[t for t in np.arange(K.STOP[0][1],K.SAMPAI,1/60) if K._loncat(K.off(t))>0]; g=[]
    for t in ts:
        if not g or t-g[-1][-1]>.1: g.append([t])
        else: g[-1].append(t)
    return g[o]
jalan(K.TURUN[1]+.05,K.STOP[0][0])
for i in range(3): g=lompat(i); jalan(K.STOP[i][1],g[0]); boing(g[0],.09); glide(g[0],.25,420,820,.05); thud(g[-1],.3,62); [bel(g[-1]+j*.08,m,.075,(-1)**j*.3) for j,m in enumerate((79,84))]
for i in range(2): t=K.STOP[0][0]+i*1.4; creak(t+.2,.4,.05); breathe(t+.15,.5,.06,False); kling(t+.68,.07,-900); thud(t+1.35,.25,56)
[step(K.STOP[1][0]+i/2.38,.10) for i in range(6)]; domba(K.STOP[1][0]+.5,.035)
for i,t in enumerate(np.arange(K.STOP[2][0]+.15,K.TABRAK,.075)): step(t,.09); pluck(t,64+i,.05,0,.12)
thud(K.TABRAK,.85,48); kling(K.TABRAK+.01,.16,-1100); kling(K.TABRAK+.2,.12,-1300); buzz(K.TABRAK+.05,.08); boing(K.TABRAK+.1,.12); thud(K.TABRAK+.45,.35,64); domba(K.TABRAK+.5,.045)
[pluck(K.TABRAK+.55+i*.18,m,.09,0,.4) for i,m in enumerate((63,62,61))]
whoosh(K.JAM[0],.6,.12,300,5000); [tick(t,.13) for t in np.linspace(*K.GESER,15)]; [pluck(t,60+i,.06,(-1)**i*.2,.15) for i,t in enumerate(np.linspace(*K.GESER,13))]
bel(K.GESER[1],72,.10,0,.9); bel(K.GESER[1]+.02,79,.07,0,.9); thud(K.GESER[1],.35,54); pad(K.GESER[1],1.4,[45,52,57,60],.028)
# ---- 5. tidur, lalu melek dan ngebut lagi sampai menyambung ke awal
boing(K.NAIKSEL[0],.08); pop(K.NAIKSEL[1],.18); pad(K.NAIKSEL[1],3.7,[48,55,60,64],.03,.3); lagu(K.NAIKSEL[1]+.05,K.MELEK-.35,.065,.25)
[breathe(42.6+i*.8,.75,.05,i%2==0) for i in range(4)]
thud(K.MELEK,.6,52); glide(K.MELEK,.28,300,1100,.09); bel(K.MELEK,88,.09); squeak(K.MELEK+.12,.25,700,1300,.04); pop(K.PAKAI,.35,60); pop(K.PAKAI+.09,.3,140); domba(K.GAS[0]+.05,.05)
creak(K.GAS[0]-.1,.3,.08); derap(K.GAS[0]+.1,K.TOTAL-.02); whoosh(K.GAS[0],.8,.13,300,5500); i=0
for i in range(8):
    t=K.TOTAL-(i+1)*e
    if t>K.GAS[0]+.05: pluck(t,MEL[-1-i],.10,(-1)**i*.25,.2); bel(t,MEL[-1-i]+12,.05,(-1)**i*.3,.2)
for s,n in ((2.05,14),(4.3,20),(5.7,19),(7.5,23),(9.3,16),(11.2,24),(14.0,15),(17.0,14),(20.6,41),(23.0,37),(26.1,24),(27.7,38),(31.6,36),(35.75,33),(37.2,26),(37.7,44),(42.1,26),(42.7,27),(46.45,30)): typing(s,n)
x=(mus*.95+fx)[:N]; x=sosfilt(butter(2,32,'hp',fs=SR,output='sos'),x,axis=0)
x[:240]*=np.linspace(0,1,240)[:,None]; n=int(.02*SR); x[-n:]*=np.linspace(1,0,n)[:,None]
x=np.tanh(x/np.abs(x).max()*1.3); wavfile.write(sys.argv[1] if len(sys.argv)>1 else 'a.wav',SR,(x/np.abs(x).max()*.8*32767).astype(np.int16)); print('audio ok',N/SR)
