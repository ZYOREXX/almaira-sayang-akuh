"""Musik dan efek suara orisinal, disintesis dari nol dan diikat ke jadwal gambar di es.py.
Bunyi dasar, akor, dan motif larinya sama dengan episode sebelumnya. Variasinya: lonceng es, dentingan gelas, dan kayuhan sepeda sebagai ketukan."""
import sys, math, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
import es as K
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
def lagu(a,b,g=.07,e=.21,k0=0,up=12,bas=True):                      # motif keluarga, dimainkan lonceng
    for i in range(int((b-a)/e+1e-6)):
        t=a+i*e
        if i%2==0: bel(t,MEL[(i//2+k0)%8]+up,g,(-1)**(i//2)*.3,.32)
        elif i%4==3: bel(t,MEL[(i//2+k0+2)%8]+up,g*.5,.2,.2)
        if bas and i%4==0: pluck(t,BAS[(i//4+k0)%4],.12,0,.32)
        if i%4==2: tick(t,.05)
# ---- 1. hook: gemetar beku, retak, pecah
bel(0,88,.10); bel(.02,83,.08,.3); [knock(t,.05) for t in np.arange(.06,K.PECAH-.1,.078)]       # gigi gemeretak
glide(.05,K.PECAH-.1,170,420,.05,1.); [retak(t,.16+.07*i) for i,t in enumerate(K.RETAK)]; [pluck(t,m,.10,0,.3) for t,m in zip(K.RETAK,(52,55,58))]
thud(K.PECAH,.85,48); whoosh(K.PECAH-.02,.7,.24,900,10000,False); [kling(K.PECAH+.03+i*.05+rg.uniform(0,.03),.12*(1-i/16),rg.randint(-500,700)) for i in range(14)]
[bel(K.PECAH+.06+i*.07,m,.09,(-1)**i*.35) for i,m in enumerate((76,79,83,88))]; pad(K.PECAH+.05,1.5,[48,55,60,64],.03,.2)
[pluck(2.15+i*.21,m,.08,(-1)**i*.25,.25) for i,m in enumerate((67,None,66,64)) if m]; [kling(3.05+i*.13,.06) for i in range(3)]
[gulp(3.5+i*.36) for i in range(2)]; whoosh(K.PUSH[0]-.1,.75,.17,250,5500)
# ---- 2. perosotan: nada turun, air mengalir
n=K.CEBUR-K.TERJUN[0]; T=tt(n); put(fx,K.TERJUN[0],fade(noise(n,400,3200)*(.5+.5*T/n)*(.8+.2*np.sin(T*19)),.2,.05),.075)
lagu(K.TERJUN[0],K.CEBUR-.5,.075,.14); glide(5.0,.8,520,900,.06,3.); glide(6.3,1.0,900,480,.05,3.); glide(K.CEBUR-.6,.58,1300,240,.09,1.)
# ---- 3. cebur, kolam mendingin, kru pemanas
thud(K.CEBUR,.7,52); whoosh(K.CEBUR,.6,.26,400,7000,False); [drop(K.CEBUR+.04+i*.055,.11,rg.randint(-80,260)) for i in range(11)]
[bel(K.DINGIN[0]+.15+i*.21,m,.075,(-1)**i*.3) for i,m in enumerate((88,86,83,81,79,76,74,72,71,69))]; pad(K.DINGIN[0],2.4,[45,52,57,60],.026)
thud(K.DINGIN[1]+.05,.35,54); [bel(K.DINGIN[1]+.05,m,.08,0,.9) for m in (69,76)]; [kling(11.5+i*.5,.05) for i in range(3)]
[(pop(K.KRU+.02+i*.09,.22,i*90),blip(K.KRU+.05+i*.09,72+[0,4,7,12][i],.08,(-1)**i*.35)) for i in range(4)]
a=K.KRU+.4; n=K.HANGAT[1]-a+.3; T=tt(n); put(fx,a,fade(noise(n,300,1500)*.9+.14*np.sin(2*np.pi*182*T)+.08*np.sin(2*np.pi*365*T),.25,.4),.045)       # pengering rambut
for i,t in enumerate(np.arange(K.HANGAT[0],K.HANGAT[1]-.05,.21)):
    q=(t-K.HANGAT[0])/(K.HANGAT[1]-K.HANGAT[0]); pluck(t,60+int(q*4)*2+[0,4,7,4][i%4],.075,(-1)**i*.25,.2); tick(t,.05+.02*(i%2))
    if i%4==0: pluck(t,BAS[(i//4)%4]+int(q*4)*2,.12,0,.35)
drop(17.3,.14); boing(17.45,.07); [bel(K.HANGAT[1]+i*.09,m,.085,(-1)**i*.3) for i,m in enumerate((72,76,79,84))]; pad(K.HANGAT[1],1.6,[48,55,60,64],.03,.15)
whoosh(K.UK[0]-.05,.8,.15,300,6000)
# ---- 4. termometer: angin salju, suhu jatuh, tertahan di 21
n=K.BEL[0]-K.UK[0]-.2; T=tt(n); put(fx,K.UK[1]-.4,fade(noise(n,350,1100)*(.55+.45*np.sin(T*1.7)),.5,.6),.035)
whoosh(K.GAR[0],.5,.09,900,7000); bel(K.GAR[1],91,.08); lagu(K.GAR[1],K.TURUN[0]-.05,.065)
[boing(K.GAR[1]+(i+.02)*.84,.035) for i in range(3)]; glide(K.TURUN[0],K.TURUN[1]-K.TURUN[0],1150,210,.10,1.); [tick(K.TURUN[0]+1.1*math.sqrt(i/14),.09) for i in range(14)]
thud(K.TURUN[1],.75,54); boing(K.TURUN[1]+.02,.14); kling(K.TURUN[1]+.03,.1)
buzz(K.SEDIH,.06); [pluck(K.SEDIH+.05+i*.3,m,.10,0,.5) for i,m in enumerate((63,62,61,60))]
pop(K.LEPAS,.35,150); whoosh(K.LEPAS,.5,.12,400,5000); [bel(K.LEPAS+.05+i*.105,m,.085,(-1)**i*.3) for i,m in enumerate((72,76,79,84,79,84,88))]; [pluck(K.LEPAS+.05+i*.42,BAS[i],.12,0,.35) for i in range(4)]; pad(K.LEPAS,1.7,[48,55,60,64],.03,.15)
whoosh(K.BEL[0]-.05,.7,.15,250,5500)
# ---- 5. adu sepeda: ketukan musik jatuh di setiap setengah kayuhan
for x,p in ((K.PANEL[0],-.3),(K.PANEL[0]+.22,.3)): whoosh(x,.35,.14,300,6000); thud(x+.42,.45,58)
e=.5/1.19
for i in range(int((K.BALAP[1]-K.PANEL[1])/e)):
    t=K.PANEL[1]+.24+i*e; race=t>K.BALAP[0]; q=K.prog(t,*K.BALAP)
    thud(t,.16,62); T=tt(.12); put(fx,t+e/2,noise(.12,3000,9000)*np.exp(-T/.03),.05)
    pluck(t,MEL[i%8],.08,(-1)**i*.25,.22)
    if i%2==0: pluck(t,BAS[(i//2)%4],.13,0,.35)
    if race: bel(t+e/2,MEL[(i+2)%8]+12,.045+.03*q,.25,.2); breathe(t,.2,.03+.06*q,i%2==0)
buzz(K.KO,.09); thud(K.KO,.4,60); glide(K.KO+.05,.6,420,150,.07,2.); breathe(K.KO+.5,.8,.08,False)
t=K.BALAP[1]; bel(t,84,.10); thud(t,.4,54); [bel(t+.1+i*.105,m,.095,(-1)**i*.3) for i,m in enumerate((72,76,79,84,88,91))]; pad(t,2.6,[48,55,60,64,67],.034,.15)
[pluck(39.4+i*.21,m,.075,(-1)**i*.25,.3) for i,m in enumerate((72,None,71,67,None,69,64,67)) if m]; whoosh(K.AKHIR[0]-.05,.75,.15,300,5500,False)
# ---- 6. warung lagi, lalu beku pelan sampai menyambung ke awal
lagu(K.AKHIR[1],K.FROST[0]-.1,.07); [kling(42.0+i*.7,.06) for i in range(3)]; gulp(K.SIP[1]-.1)
n=K.FROST[1]-K.FROST[0]; creak(K.FROST[0],n,.10); glide(K.FROST[0],n,240,1050,.05,1.); [bel(K.FROST[0]+i*.13,m,.05+.004*i,(-1)**i*.35,.3) for i,m in enumerate((64,67,71,72,76,79,83,84,88,91,95))]
kling(K.FROST[1],.12); [knock(t,.05) for t in np.arange(K.FROST[0]+.75,K.TOTAL-.05,.078)]
for s,n in ((4.9,31),(8.6,12),(10.95,20),(12.95,23),(16.2,24),(20.4,35),(23.5,16),(25.3,12),(27.45,29),(30.3,37),(32.8,18),(38.7,20),(42.0,16),(42.7,24),(44.85,24)): typing(s,n)
x=(mus*.95+fx)[:N]; x=sosfilt(butter(2,32,'hp',fs=SR,output='sos'),x,axis=0)
x[:240]*=np.linspace(0,1,240)[:,None]; n=int(.02*SR); x[-n:]*=np.linspace(1,0,n)[:,None]
x=np.tanh(x/np.abs(x).max()*1.3); wavfile.write(sys.argv[1] if len(sys.argv)>1 else 'a.wav',SR,(x/np.abs(x).max()*.8*32767).astype(np.int16)); print('audio ok',N/SR)
