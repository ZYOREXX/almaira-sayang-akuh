"""Musik dan efek suara orisinal, disintesis dari nol dan diikat ke jadwal gambar di lemak.py.
Bunyi dasar, akor, dan motif larinya sama dengan episode sebelumnya. Variasinya: tema jenaka Si Lemak, dan gelembung serta embusan napas sebagai ketukan."""
import sys, math, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
import lemak as K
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
def groove(ts,i0=0,st=True):
    for i,t in enumerate(ts,i0):
        if st: step(t,.13)
        pluck(t,MEL[i%8],.07,(-1)**i*.25,.22)
        if i%2==0: pluck(t,BAS[(i//2)%4],.11,0,.35)
# tema Si Lemak: petikan melompat, setengah ketukan .21 detik
TEMA=[60,None,64,67,None,64,69,67, 65,None,69,72,None,69,67,64]; TB=[48,None,55,None,48,None,55,None,53,None,60,None,55,None,59,None]
def tema(a,b,e=.21,g=.07,up=0,k0=0):
    for i in range(int((b-a)/e+1e-6)):
        t=a+i*e; m=TEMA[(i+k0)%16]; l=TB[(i+k0)%16]
        if m: pluck(t,m+12+up,g,(-1)**i*.25,.16)
        if l: pluck(t,l-12+up,g*1.35,0,.22)
        if i%2: tick(t,.03)
# ---- 1. hook: melar, plop, jadi awan
thud(0,.5,58); squeak(0,K.POP-.02,300,980,.10); creak(.05,.85,.10)
for i,t in enumerate(np.arange(.08,K.POP-.05,.145)): pluck(t,52+i*2,.07+.008*i,0,.10); tick(t,.05)
pop(K.POP,.75); thud(K.POP,.6,50); breathe(K.POP,.5,.16,False); glide(K.POP+.05,.42,380,860,.07)
whoosh(K.JADI-.05,.4,.13,900,8000); [blip(K.JADI+i*.055,m,.10,(-1)**i*.3) for i,m in enumerate((76,79,84,88))]; pad(K.JADI,1.5,[48,55,60,64],.03,.15)
[pluck(1.85+i*.21,m,.08,(-1)**i*.25,.3) for i,m in enumerate((72,71,67,64,67))]
whoosh(K.REW[0]-.05,.65,.20,300,6500,False); glide(K.REW[0],.58,1500,170,.09,4.)
# ---- 2. kos: santai, alarm, kemas
tema(3.7,K.ALARM-.02,.21,.06); [glide(4.0+i*.75,.5,150,105,.05,1.) for i in range(2)]
for t in np.arange(K.ALARM,K.KEMAS+.6,.4): beep(t,81,.07,.13); beep(t+.15,76,.06,.13)
boing(K.ALARM+.15,.13); thud(K.ALARM+.6,.3,60)
tema(K.KEMAS,K.LOR[0]+.3,.16,.065,2); [step(t,.09) for t in np.arange(K.KEMAS+.05,K.LOR[0]+.2,.24)]
whoosh(K.LOR[0]-.05,.75,.17,200,5500)
# ---- 3. tiga pintu: berhenti, buka, ditolak, cap X
ends=[K.LOR[1]]+[x+1.65 for x in K.TIBA]
for i,x in enumerate(K.TIBA):
    tema(ends[i],x-.05,.105,.055,i,i*3); [step(t,.08) for t in np.arange(ends[i],x-.05,.19)]
    thud(x,.2,70); creak(x+.22,.36,.10); [pluck(x+.28+j*.08,m,.075,.2,.3) for j,m in enumerate((67,71,74))]
    boing(x+.62,.11)
    if i==0: [drop(x+.55+j*.05,.10,40*j) for j in range(12)]; whoosh(x+.5,.7,.10,700,5000)
    elif i==1: whoosh(x+.5,.75,.13,200,2600,False); glide(x+.6,.6,420,110,.05,3.)
    else: whoosh(x+.52,.25,.16,300,3000); thud(x+.78,.5,66)
    c=K.CAP[i]; thud(c,.6,56); knock(c,.3); buzz(c+.03); [pluck(c,m,.08,0,.3) for m in (44-i,50-i)]
tema(ends[3],K.DAP[0]+.2,.105,.055,3)
whoosh(K.DAP[0]-.05,.75,.17,200,5500)
# ---- 4. dapur sel
pad(17.3,1.6,[45,52,57,60],.026); [step(t,.09) for t in np.arange(17.0,K.CEBUR-.8,.25)]
T=tt(K.HIT[0]-17.1); put(fx,17.1,fade(noise(K.HIT[0]-17.1,120,900)*(.6+.4*np.sin(T*23)*np.sin(T*7)),.3,.5),.05)      # api
glide(K.CEBUR-.75,.7,300,900,.06); thud(K.CEBUR,.4,60); whoosh(K.CEBUR,.45,.2,500,6000,False); [drop(K.CEBUR+.03+i*.05,.09) for i in range(6)]
for i,o in enumerate(K.O2): glide(o-.5,.45,900,420,.04); pop(o,.28,i*110); blip(o+.02,[72,76,79,84][i],.09,(-1)**i*.35)
t=K.O2[0]; i=0
while t<K.BOOM-.05:
    q=K.prog(t,K.O2[0],K.BOOM); pluck(t,57+int(q*12)+[0,3,7,3][i%4],.06+.04*q,(-1)**i*.25,.13); drop(t+.04,.05+.05*q,60*(i%5)); t+=.21-.10*q; i+=1
glide(K.O2[2],K.BOOM-K.O2[2],140,620,.05,1.5); [beep(K.O2[1]+i*.36+.02,88,.035,.06) for i in range(5)]
thud(K.BOOM,.9,46); pop(K.BOOM,.5); whoosh(K.BOOM,.7,.25,300,7000,False)
[blip(K.BOOM+.08+i*.07,m,.10,(-1)**i*.35) for i,m in enumerate((72,76,79,83,84,88))]; pad(K.BOOM+.05,2.5,[48,55,60,64,67],.034,.2); [pluck(22.5+i*.25,m,.08,(-1)**i*.25,.4) for i,m in enumerate((72,74,76,79,76,74,72))]
whoosh(K.HIT[0]-.05,.75,.15,200,5000)
# ---- 5. sepuluh stoples: satu nada naik per stoples
pad(24.9,1.5,[45,52,57],.024); [thud(24.85+i*.42,.16,48) for i in range(3)]
for i,u in enumerate(K.UBAH):
    pop(u,.32,i*45); pluck(u,[60,62,64,67,69,72,74,76,77,79][i],.12,(-1)**i*.3,.35)
    if i%2==0: pluck(u,[48,45,41,43,36][i//2],.12,0,.4)
    if i>=8: drop(u+.05,.14)
g=K.UBAH[9]+.5; thud(g,.55,52); [pluck(g,m,.10,(-1)**j*.25,.9) for j,m in enumerate((48,60,64,67,72))]; whoosh(g-.1,.5,.12,900,8000); pad(g,2.2,[48,55,60,64],.032,.2)
[pluck(g+.5+j*.25,m,.065,(-1)**j*.25,.4) for j,m in enumerate((67,72,76,79,76,72))]; [drop(g+.45+j*.09,.07,30*j) for j in range(3)]
whoosh(K.PAR[0]-.05,.75,.15,200,5000)
# ---- 6. paru: tarik dan embus, lonceng di tiap embusan
for i,h in enumerate(K.HEMB):
    breathe(h-.75,.72,.09,True); d=min(.75,K.NAP[0]+.4-h); breathe(h,d,.13,False); c=CH[[2,0,1][i]]; pad(h-.75,1.35,[c[0],*c[1]],.03,.25)
    [blip(h+.04+j*.13,c[1][j]+24,.075,(-1)**j*.3) for j in range(3)]; [pluck(h-.75+j*.375,c[1][j%3]+12,.055,(-1)**j*.3,.35) for j in range(4)]
for t in np.arange(31.4,K.NAP[0],.4167*1.5): thud(t,.13,46); thud(t+.13,.07,42)
whoosh(K.NAP[0]-.05,.7,.15,300,5000,False)
# ---- 7. napas dicepetin, lalu pusing
for i,c in enumerate(K.CEPAT): breathe(c,.20,.15+.008*i,i%2==1); pluck(c,64+i,.07+.005*i,(-1)**i*.25,.12); pluck(c,40+i,.10,0,.14)
thud(38.0,.35,54); T=tt(1.8); put(fx,38.0,fade(np.sin(2*np.pi*np.cumsum(520-170*T/1.8+60*np.sin(2*np.pi*2.5*T))/SR),.05,.4),.06)
[blip(38.1+i*.16,[84,88,86,91][i%4],.05,math.sin(i)) for i in range(10)]; [pluck(38.05+j*.3,m,.08,0,.5) for j,m in enumerate((63,62,61,60))]
whoosh(K.LARI[0]-.05,.7,.15,250,5000)
# ---- 8. lari: motif yang sama dengan episode sebelumnya
g=K.langkah(K.LARI[0]+.3,K.AKHIR[0]+.2); groove(g)
for h in K.HEL:
    if h<K.AKHIR[0]: breathe(h,.45,.07,False); blip(h+.12,88,.045,.3); breathe(h+2/K.CAD-.5,.4,.05,True)
for i,t in enumerate(g[::4]): c=CH[i%4]; pad(t,1.3,c[1],.018,.2)
pop(K.MUF,.25,200); boing(K.MUF+.02,.12); [pluck(K.MUF+.1+i*.11,m,.09,-.35,.2) for i,m in enumerate((76,79,83,88))]
[tick(t+.17,.05) for t in g if t>K.MUF]
whoosh(K.AKHIR[0]-.05,.55,.17,250,5500); squeak(K.TOTAL-.5,.48,190,300,.07); creak(K.TOTAL-.5,.48,.07)
for s,n in ((1.5,26),(3.75,24),(6.3,34),*[(x-.15,12) for x in K.TIBA],*[(x,12) for x in K.CAP],(17.5,20),(19.3,28),(22.3,26),(24.75,21),(29.0,25),(31.8,22),(36.4,24),(38.1,19),(40.7,29),(43.3,30),(45.5,27)): typing(s,n)
x=(mus*.95+fx)[:N]; x=sosfilt(butter(2,32,'hp',fs=SR,output='sos'),x,axis=0)
x[:240]*=np.linspace(0,1,240)[:,None]; n=int(.02*SR); x[-n:]*=np.linspace(1,0,n)[:,None]
x=np.tanh(x/np.abs(x).max()*1.3); wavfile.write(sys.argv[1] if len(sys.argv)>1 else 'a.wav',SR,(x/np.abs(x).max()*.8*32767).astype(np.int16)); print('audio ok',N/SR)
