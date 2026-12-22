"""Musik dan efek suara orisinal, disintesis dari nol dan diikat ke jadwal gambar di debar.py.
Bunyi dasar dan motif lagunya sama dengan episode sebelumnya. Variasinya: drumnya detak jantung, dan tempo lagu ikut naik turun bersama detaknya."""
import sys, math, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
import debar as K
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
saat=lambda n: float(np.interp(n,K._F,K._T))                         # waktu ketika fase detak = n
def dug(t,s,g=1.,pan=0.):                                            # 'dug-dug': dua katup menutup, jaraknya sama dengan gambar
    for o,f0,k in ((.05,54,1.),(.33,74,.62)): T=tt(.36); put(fx,t+o*s,fade(np.sin(2*np.pi*(f0*T+2.2*(1-np.exp(-T*30))))*np.exp(-T/.085),.002,.05),g*k,pan); put(fx,t+o*s,noise(.05,90,420)*np.exp(-tt(.05)/.014),g*k*.35,pan)
def jantung(a,b,g): [dug(t,60/K.bpm(t),g) for t in K.detak(a,b)]
def lagu(a,b,g=.085,up=0,bas=True,k0=0,kilap=.045):                 # motif keluarga, satu nada tiap setengah detak
    n=math.ceil(K.fase(a)*2-1e-6)
    while n/2<K.fase(b)-1e-6:
        t=saat(n/2)
        if n%2==0: pluck(t,MEL[(n//2+k0)%8]+up,g,(-1)**(n//2)*.25,.24); bel(t,MEL[(n//2+k0)%8]+12+up,kilap,(-1)**(n//2)*.3,.2)
        elif n%4==3: pluck(t,MEL[(n//2+k0+2)%8]+up,g*.5,.2,.14)
        if bas and n%4==0: pluck(t,BAS[(n//4+k0)%4],.15,0,.3)
        n+=1
def penonton(a,b,g=.022): n=b-a; T=tt(n); put(fx,a,fade(noise(n,260,1500)*(.7+.3*np.sin(T*2.1)*np.sin(T*.9+1)),.25 if a>.1 else .01,.3 if b<K.TOTAL else .01),g)
def peluit(t,d,g=.05): T=tt(d); put(fx,t,fade(np.sin(2*np.pi*2650*T+3.2*np.sin(2*np.pi*34*T))+.4*noise(d,2200,3600),.01,.04),g,-.5)
penonton(0,K.PINDAI[1]); penonton(K.PADAM[0],K.TOTAL,.02)
# ---- 1. hook: detak besar, kamera mundur
jantung(0,K.PINDAI[0]+.1,.95); lagu(0,K.PINDAI[0]+.1,.095); bel(0,88,.10); pad(0,3.2,[45,52,57,60],.022,.05)
whoosh(K.MUNDUR[0]-.05,.6,.15,300,4500,False); thud(K.MUNDUR[1],.35,56); pop(1.6,.28,100); [bel(1.62+i*.07,m,.07,(-1)**i*.3) for i,m in enumerate((76,83))]; squeak(2.2,.14,900,1200,.03); squeak(3.0,.12,1200,900,.03)
glide(K.PINDAI[0],.8,260,1500,.07); whoosh(K.PINDAI[0],.8,.13,900,7000); beep(K.PINDAI[1],88,.05)
# ---- 2. tubuh: suara masuk, saraf, adrenalin
jantung(K.PINDAI[1],K.DORONG[0],.6); lagu(K.PINDAI[1],K.DORONG[1],.075,0,True,1,.03); pad(K.PINDAI[1],K.DORONG[1]-K.PINDAI[1],[45,52,57,60],.026)
peluit(K.DENGAR,.22); peluit(K.DENGAR+.32,.5); t=K.DENGAR+.9; pop(t,.3,140); [bel(t+.03+i*.07,m,.08,(-1)**i*.35) for i,m in enumerate((76,79,84))]
for i in range(int((K.ADRE[0]-K.SARAF[0])/.24)): t=K.SARAF[0]+i*.24; [blip(t+j*.05,88-j*3,.035,.3-.1*j) for j in range(4)]; tick(t+.2,.06)
t=K.ADRE[0]+.75; pop(t,.32,-60); gulp(t+.05); [bel(t+.05+i*.08,m,.07,(-1)**i*.3) for i,m in enumerate((69,72,76))]
for i in range(10): drop(K.ADRE[0]+1.0+i*.21,.085,rg.randint(-60,180))
whoosh(K.DORONG[0],.75,.2,250,4500); thud(K.DORONG[1],.55,50)
# ---- 3. jantung besar: bip monitor, tempo lagu ikut ngebut
jantung(K.DORONG[1],K.KAKI-.1,.95); lagu(K.DORONG[1],K.KAKI-.1,.085)
for t in K.detak(K.DORONG[1],K.KAKI-.1): beep(t+.265*60/K.bpm(t),84,.045,.07)
glide(K.NAIK[0],K.NAIK[1]-K.NAIK[0],180,760,.035); bel(K.NAIK[1],84,.10,0,.8); bel(K.NAIK[1]+.03,91,.07,0,.8)
# ---- 4. kaki diam: musik berhenti, tinggal detak jauh dan semut lewat
thud(K.KAKI,.8,46); jantung(K.KAKI+.1,K.ATAS[0],.42)
for i,t in enumerate(np.arange(K.KAKI+.15,K.ATAS[0],.085)): tick(t,.05 if i%2 else .075)
[pluck(K.KAKI+.75+i*.24,m,.075,.2,.16) for i,m in enumerate((76,75,76,None,71,64)) if m]
# ---- 5. dua pelari: detak kiri 148, detak kanan 108
whoosh(K.ATAS[0]-.05,.5,.18,300,5000)
for i in range(int((K.PAN[1]-K.ATAS[0])*148/60)): t=K.ATAS[0]+i*60/148; dug(t,60/148,.62,-.55); pluck(t,MEL[i%8],.08,(-1)**i*.25,.22); i%2 or pluck(t,BAS[(i//2)%4],.14,0,.3)
for i in range(int((K.PAN[1]-K.ATAS[0])*108/60)): dug(K.ATAS[0]+i*60/108,60/108,.34,.55)
for t,m in ((K.ATAS[1],(76,83)),(K.ATAS[1]+.3,(69,76))): pop(t,.26,80); [bel(t+.03+i*.08,x,.07,(-1)**i*.3) for i,x in enumerate(m)]
whoosh(K.PAN[0],.9,.2,250,4500,False)
# ---- 6. papan skor
[pluck(K.PAN[1]+.15+i*.22,m,.10,0,.3) for i,m in enumerate((64,67,71))]; thud(K.PAN[1],.4,54)
lagu(27.9,K.PADAM[0],.07,0,True,2,.03); jantung(K.PAN[1]+.4,K.PADAM[0],.34); A=K.HITUNG[0]+(K.HITUNG[1]-K.HITUNG[0])*119/135.
for t in np.arange(K.HITUNG[0],K.HITUNG[1],.085): beep(t,67+int(14*(t-K.HITUNG[0])/(K.HITUNG[1]-K.HITUNG[0])),.022,.04)
buzz(A,.075); glide(A+.02,.4,300,120,.06); pop(K.HITUNG[1],.3,120); [bel(K.HITUNG[1]+.03+i*.075,m,.09,(-1)**i*.35) for i,m in enumerate((72,76,79,84,88))]; pad(K.HITUNG[1],2.2,[48,55,60,64],.03,.2)
[tick(K.PADAM[0]+rg.uniform(0,.7),.09) for _ in range(34)]; whoosh(K.PADAM[0],.7,.10,500,6000)
# ---- 7. Dinda: cemas, lalu balik pikiran
jantung(K.PADAM[1],K.START[0],.5); pop(K.PADAM[1]+.12,.22); [pluck(K.PADAM[1]+.25+i*.22,m,.085,0,.35) for i,m in enumerate((63,62,59))]; breathe(36.9,.9,.06,True)
whoosh(K.BALIK,.4,.14,600,6000); pop(K.BALIK+.36,.34,140); [bel(K.BALIK+.4+i*.07,m,.09,(-1)**i*.35) for i,m in enumerate((72,76,79,84))]; breathe(K.BALIK+.5,.9,.06,False); lagu(K.BALIK+.6,K.START[1],.095,0,True,0,.05); pad(K.BALIK+.4,2.8,[48,55,60,64],.03,.2)
# ---- 8. pesan aman, posisi siap, sambung ke awal
whoosh(K.START[0],.5,.16,300,5000); jantung(K.START[1],K.TOTAL-.02,.6); pad(K.START[1],3.6,[45,52,57,60],.034,.3); [pluck(K.START[1]+.2+i*.81,m,.08,0,.5) for i,m in enumerate((57,60,57,55))]
creak(K.SIAP[0],.4,.09); glide(K.SIAP[0],.45,300,620,.05); peluit(K.SIAP[0]-.1,.18,.03); whoosh(K.MASUK[0],.6,.17,300,5000); lagu(K.SIAP[1],K.TOTAL-.02,.095)
for s,n in ((4.5,49),(6.65,35),(9.35,36),(10.1,23),(13.4,26),(15.05,14),(18.65,51),(21.3,8),(21.6,10),(22.2,53),(26.9,20),(28.4,50),(33.0,44),(35.9,26),(39.2,29),(41.7,70),(45.95,30)): typing(s,n)
x=(mus*.95+fx)[:N]; x=sosfilt(butter(2,32,'hp',fs=SR,output='sos'),x,axis=0)
x[:240]*=np.linspace(0,1,240)[:,None]; n=int(.02*SR); x[-n:]*=np.linspace(1,0,n)[:,None]
x=np.tanh(x/np.abs(x).max()*1.3); wavfile.write(sys.argv[1] if len(sys.argv)>1 else 'a.wav',SR,(x/np.abs(x).max()*.8*32767).astype(np.int16)); print('audio ok',N/SR)
