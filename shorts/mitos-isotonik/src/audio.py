"""Musik dan efek episode 10. Motif Pedagogy Fit versi dapur: botol kaca ditiup, gelas diketuk, dan tepukan ringan."""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','..','alat')); sys.path.insert(0,HERE)
from suara import *
import isotonik as K
T=K.TOTAL; Q=122; B=60/Q
def tiup(t,m,g,pan=0.):                                                 # bibir botol ditiup: nada bulat dengan sedikit angin
    x=tt(.42); w=2*np.pi*f(m)*x; n=noise(.42,max(f(m)*.8,60),f(m)*3)[:len(x)]; put(mus,t,fade((np.sin(w)+.16*np.sin(2*w)+.5*n)*np.exp(-x/.2)*(1-np.exp(-x/.02)),.004,.08),g*1.15,pan)
def gelas(t,m,g,pan=0.): bel(t,m,g*.9,pan,.35); pluck(t,m-12,g*.5,pan,.16)
def gula(t,d,g): put(fx,t,fade(noise(d,3800,9500)*(.7+.3*np.abs(np.sin(tt(d)*31))),.05,.1),g)
def lari(a,b,sp,g):
    t=a; i=0
    while t<b: step(t,g*(1 if i%2 else .75)); t+=1/sp; i+=1
# ---- 1. gula dari botol
lagu(0,K.GESER[0],Q,.095,0,0,True,.03,.34,None,tiup); suasana(0,K.GESER[0]+.2,T,.01,300,2000)
gula(0,K.PINDAH[0],.1); whoosh(K.PINDAH[0],.35,.08,400,2600); gula(K.PINDAH[1],K.PENUH-K.PINDAH[1],.1); typing(1.55,41)
for z in (K.PINDAH[0]-.1,K.PENUH): kling(z,.1); bel(z+.04,88,.07,0,.4)
beep(3.05,76,.06,.08); beep(3.17,71,.07,.16); whoosh(K.GESER[0],.5,.16,400,3600)
# ---- 2. jatah gula sehari
lagu(K.GESER[1],K.TUTUP[0],Q,.085,2,0,True,.03,.3,None,tiup); typing(K.GESER[1]+.05,37); typing(6.5,41)
for i,z in enumerate(K.TUANG): whoosh(z-.6,.4,.06,500,2600); gula(z+.02,.55,.12); kling(z+.55,.08); bel(z+.62,79+i*5,.08,0,.5)
for i,z in enumerate(K.ANTRE): glide(z,.4,300,620,.05); boing(z+.48,.08); thud(z+.52,.26,62); squeak(z+.75,.3,900-i*120,520-i*60,.035)
pop(8.52,.18); typing(8.75,12); [drop(z,.05,-60) for z in (8.9,9.25,9.55)]
whoosh(K.TUTUP[0],.4,.17,200,2600); [tick(K.TUTUP[0]+.06*i,.12) for i in range(7)]; whoosh(K.TUTUP[0]+.4,.4,.14,300,3600,False); pop(K.TUTUP[1]-.06,.24)
# ---- 3. balapan di atas jam
M=K.MENIT; lagu(K.TUTUP[1],K.SEJAM,Q,.085,0,0,True,.035,.4,None,gelas); typing(K.TUTUP[1]+.05,34); typing(13.7,41)
suasana(K.TUTUP[1]-.2,K.SEJAM+.5,T,.012,1800,5200)
t=K.TUTUP[1]
while t<K.GULUNG[0]: tick(t,.13); ketuk(t+B/2,.03); t+=B/2
for a,b,s,g in ((M[0][0],M[1][0],6.8,.07),(M[2][0],M[3][0],6.8,.07),(M[4][0],K.GULUNG[0],10,.085)): lari(a,b,s,g)
beep(M[0][0]-.02,88,.06,.14); [bel(M[1][0]+i*.08,m,.07,0,.5) for i,m in enumerate((76,83))]
[bel(K.SEJAM+i*.14,m,.12,(-1)**i*.3,.7) for i,m in enumerate((88,83,88,83,88))]; glide(K.SEJAM+.3,1.4,520,300,.04)
typing(17.0,38); typing(20.0,56); pad(K.SEJAM+.9,K.GULUNG[0]-K.SEJAM-.9,[45,52,57,60],.03,.7); lagu(M[4][0],K.GULUNG[0],Q,.09,4,0,True,0,.5,None,tiup)
whoosh(M[4][0],.45,.13,400,4200); [breathe(z,.26,.06,i%2==0) for i,z in enumerate(np.arange(19.2,23.1,.42))]
# ---- 4. mesin minuman
x=K.GULUNG
for a,b in ((x[0],x[0]+.34),(x[0]+.36,x[1])): [knock(z,.05) for z in np.arange(a,b,.05)]
thud(x[0]+.34,.4,58); creak(x[0]+.36,.3,.08); d=tt(K.OMBAK[0]-x[1]); put(fx,x[1],fade(np.sin(2*np.pi*100*d)*.6+np.sin(2*np.pi*150*d)*.3,.3,.3),.022)
lagu(x[1],K.OMBAK[0],Q,.07,0,0,True,0,.32,None,gelas); typing(x[1],20); typing(26.0,31); typing(28.5,32); typing(30.9,47)
for i,z in enumerate(K.TEKAN): tick(z,.3); beep(z+.03,79+i*3,.08,.07); beep(z+.11,84+i*3,.08,.12); creak(z+.22,.2,.06); thud(z+.66,.42,64); kling(z+.68,.09) if i==0 else knock(z+.7,.1); bel(z+.85,88,.05,.2,.5)
# ---- 5. balon air
whoosh(K.OMBAK[0],.62,.18,250,3200); air(K.OMBAK[0],.8,.12); lagu(K.OMBAK[1],K.TURUN[0],Q,.085,2,0,True,.03,.28,None,tiup); typing(K.OMBAK[1],51); typing(36.7,30)
air(K.ISI[0],K.ISI[1]-K.ISI[0],.07,400,2800); glide(K.ISI[0],K.ISI[1]-K.ISI[0],150,430,.045,.02); [squeak(z,.14,500+i*70,640+i*80,.035) for i,z in enumerate((35.2,35.75,36.2,36.5))]
air(K.KEMPES[0],1.1,.1,500,3600); glide(K.KEMPES[0],1.,430,210,.045,.02); [drop(z,.07,rg.uniform(-120,120)) for z in np.arange(37.2,38.3,.12)]; [bel(38.1+i*.08,m,.06,(-1)**i*.3,.5) for i,m in enumerate((76,79,83))]
# ---- 6. dapur, tos, balik lagi
whoosh(K.TURUN[0],.5,.15,300,3200,False); thud(K.TURUN[1],.3,60); lagu(K.TURUN[1],K.AMBIL[0],Q,.095,0,0,True,.04,.38,None,gelas); typing(K.TURUN[1],50); typing(K.TURUN[1]+1.,64)
for z in K.TOS: kling(z+.17,.16); bel(z+.19,91,.09,0,.7)
whoosh(K.AMBIL[0]-.45,.4,.08,400,2600); tepuk(K.AMBIL[0],.1); pop(K.AMBIL[0]+.32,.3,120); glide(K.AMBIL[0]+.34,.4,500,900,.05); [kling(K.AMBIL[0]+.95+i*.12,.07) for i in range(2)]
gula(K.AMBIL[1],T-K.AMBIL[1],.1); lagu(K.AMBIL[0]+B,T,Q,.08,2,0,True,.03,.3,None,tiup); typing(K.AMBIL[1]-.1,38)
selesai(T,sys.argv[1])
