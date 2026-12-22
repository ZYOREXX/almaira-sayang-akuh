"""Musik dan efek episode 11. Motif Pedagogy Fit versi kucing iseng: klavinet pendek, bas jalan mengendap, percikan listrik, dan meong."""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','..','alat')); sys.path.insert(0,HERE)
from suara import *
import kedut as K
T=K.TOTAL; Q=116; B=60/Q
def klav(t,m,g,pan=0.):                                                 # senar dipetik pendek, agak serak
    x=tt(.3); w=2*np.pi*f(m)*x; put(mus,t,fade((sum(np.sin(w*k)/k**1.1 for k in (1,2,3,5)))*np.exp(-x/.075)*.7,.001,.05),g*.95,pan)
def petik(t,m,g,pan=0.): pluck(t,m,g*1.1,pan,.18)
def meong(t,d=.42,g=.08,m=0):                                           # nada naik lalu turun dengan vokal yang membuka
    x=tt(d); u=x/d; fr=(430+m)*(1+.55*np.sin(np.pi*u**.7)); ph=2*np.pi*np.cumsum(fr)/SR; b=np.sin(np.pi*u); put(fx,t,fade(np.sin(ph)+.5*b*np.sin(2*ph)+.32*b*np.sin(3*ph),.03,.1),g)
def dengkur(a,b,g):
    x=tt(b-a); put(fx,a,fade(noise(b-a,60,320)[:len(x)]*(.55+.45*np.sign(np.sin(2*np.pi*23*x)))*(.6+.4*np.sin(2*np.pi*.45*x)),.4,.4),g)
def listrik(t,d,g): x=tt(d); put(fx,t,fade((np.sign(np.sin(2*np.pi*(120+rg.rand()*60)*x))*.35+noise(d,2600,9000)[:len(x)])*(rg.rand(len(x))>.35)*np.exp(-x/(d*.45)),.001,.02),g)
def kedut(t,g): boing(t,g*.8); thud(t,g*1.8,70); drop(t+.02,g*.35,-160)
def layar(t,m,g,pan=0.): bip(t,m,g*.8,.12,pan)
def nyelinap(a,b,g):                                                    # bas mengendap: jinjit dua langkah
    t=a; i=0; P=(45,48,50,51,52,51,50,48)
    while t<b-1e-6: pluck(t,P[i%8]-0,g,(-1)**i*.1,.2); i%2 and ketuk(t+B/2,.035); t+=B; i+=1
# ---- 1. betis dan kucing
nyelinap(0,K.MASUK[0],.2); lagu(0,K.MASUK[0],Q,.07,0,0,False,.025,.3,None,klav); suasana(0,K.MASUK[0]+.2,T,.01,200,1400)
[kedut(z,.12) for z in K.BETIS if z>=0]; meong(.4,.34,.05,120)
for z in K.TEPUK: whoosh(z-.16,.16,.08,900,4200); pop(z,.16,-120)
meong(K.TEPUK[1]+.08,.3,.075,260); creak(K.TEPUK[1]+.02,.2,.05); whoosh(K.MASUK[0],.55,.2,180,3400)
# ---- 2. saraf dan serat otot
suasana(K.MASUK[0]+.3,K.SAPU[1],T,.013,90,500); pad(K.MASUK[1],K.KUPLUK[0]-K.MASUK[1],[45,52,57],.03,.5); lagu(K.MASUK[1],K.KUPLUK[0],Q,.07,2,0,True,0,.28,None,petik); typing(K.MASUK[1]+.05,50)
for i,z in enumerate(K.PERINTAH): bel(z,79+i*2,.09,0,.4); glide(z+.04,.52,900,260,.045); [tick(z+.05+j*.08,.08) for j in range(7)]; creak(z+.6,.28,.09); thud(z+.62,.32,56)
glide(K.KUPLUK[0],.4,520,250,.05); pop(K.KUPLUK[1],.12,-200); [breathe(z,.7,.05,i%2==0) for i,z in enumerate(np.arange(K.KUPLUK[1]+.1,K.SAPU[0]-.6,.9))]
nyelinap(K.KUPLUK[1]+.05,K.SAPU[0],.17); typing(7.4,47); typing(10.2,49)
for z in K.LETUP: listrik(z,.16,.13); beep(z+.02,93,.04,.05); boing(z+.18,.08); thud(z+.18,.3,62)
# ---- 3. USG
whoosh(K.SAPU[0],.6,.13,600,6000); glide(K.SAPU[0],.6,400,1500,.03); d=tt(K.MOSAIK[0]-K.SAPU[1]); put(fx,K.SAPU[1],fade(np.sin(2*np.pi*110*d)*.5+np.sin(2*np.pi*220.6*d)*.25,.3,.3),.022)
lagu(K.SAPU[1],K.MOSAIK[0],Q,.065,0,0,True,0,.3,None,layar); typing(K.SAPU[1]+.05,46); typing(16.6,53)
t=K.JAM[0]
while t<K.JAM[1]: tick(t,.07); t+=.25
for i,z in enumerate(K.HITUNG): beep(z,76+(i%4)*2,.075,.06); thud(z,.22,64); listrik(z,.07,.05)
[bel(K.JAM[1]+i*.09,m,.08,(-1)**i*.3,.6) for i,m in enumerate((81,84,88))]
# ---- 4. ruang ganti
for i in range(10): beep(K.MOSAIK[0]+i*.06,60+(i*7)%19,.05,.05)
suasana(K.MOSAIK[0]+.2,K.PADAM[0]+.2,T,.012,300,1600); lagu(K.MOSAIK[1],K.PADAM[0],Q,.08,2,0,True,.03,.4,None,klav); typing(K.MOSAIK[1]+.02,48); typing(24.8,53); knock(21.7,.07); creak(21.8,.25,.05)
for i,(z,o) in enumerate(K.KILAT): listrik(z,.14,.11); boing(z,.07); glide(z+.05,.33,380,900,.045); bel(z+.4,(76,79,83,88,72)[i],.09,(-.3,.3)[o],.5)
[(boing(z,.05),thud(z,.2,66)) for z in (25.1,25.35,25.6,25.95,26.2,26.9)]
# ---- 5. barisan tersangka: jazz detektif
tick(K.PADAM[0]+.1,.35); glide(K.PADAM[0]+.12,.35,240,70,.08); tick(K.PADAM[1]-.12,.35); thud(K.PADAM[1]-.12,.3,60)
nyelinap(K.PADAM[1],K.JEJAK[0],.22); pad(K.PADAM[1],K.JEJAK[0]-K.PADAM[1],[45,51,55,60],.026,.8); [klav(K.PADAM[1]+B*(4*i+j),m,.06,.2) for i in range(4) for j,m in ((1.5,72),(2,75),(2.66,74),(3.5,69))]; typing(28.1,35); typing(30.9,51); typing(33.9,29)
for a_,b_ in ((30.95,31.4),(33.95,34.4)): tick(a_-.04,.2); [step(z,.05) for z in np.arange(a_,b_,.11)]
for i,z in enumerate(K.CAP): thud(z+.08,.55,70); knock(z+.08,.12); (bel(z+.16,84,.1,0,.6),bel(z+.26,88,.1,.2,.7)) if i==0 else buzz(z+.14,.045)
meong(29.95,.3,.055,60); tick(K.CAP[2]+.6,.28)
# ---- 6. klinik
for i in range(12): z=K.JEJAK[0]+i*.028; pop(z,.09,rg.randint(-160,200))
[pop(K.JEJAK[0]+.4+i*.035,.06,200) for i in range(7)]; lagu(K.JEJAK[1],K.CAKAR[0],Q,.075,0,0,True,.03,.26,None,petik); suasana(K.JEJAK[1]-.2,K.CAKAR[0]+.2,T,.01,300,1200); typing(K.JEJAK[1]+.05,38)
for i,z in enumerate(K.BARIS): whoosh(z-.22,.2,.05,800,3600); tick(z,.26); knock(z,.09); beep(z+.05,(79,77,74)[i],.08,.14); typing(z+.1,8)
# ---- 7. sofa lagi
[whoosh(K.CAKAR[0]+i*.05,.3,.11,1500,8500) for i in range(3)]; squeak(K.CAKAR[0]+.02,.28,1300,520,.03); suasana(K.CAKAR[1]-.2,T,T,.01,200,1400); dengkur(K.CAKAR[1]+.1,K.BANGUN-.05,.055)
lagu(K.CAKAR[1],K.BANGUN-.1,Q,.065,4,0,True,.02,0,None,petik); pad(K.CAKAR[1],4.2,[45,52,57,60],.03,.8); typing(K.CAKAR[1],46); typing(K.CAKAR[1]+1.,70)
kedut(K.BANGUN,.15); meong(K.BANGUN+.1,.28,.08,300); whoosh(K.DUDUK,.28,.08,500,3000); step(K.DUDUK+.3,.14); thud(K.DUDUK+.3,.2,64); typing(K.BANGUN+.12,38)
[kedut(T+z,.12) for z in K.BETIS if z<0 and T+z>K.DUDUK]
selesai(T,sys.argv[1])
