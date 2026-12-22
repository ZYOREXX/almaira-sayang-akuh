"""Musik dan efek episode 9. Motif Pedagogy Fit versi siang bolong: marimba, tepukan ringan, dan synth hangat."""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','..','alat')); sys.path.insert(0,HERE)
from suara import *
import merah as K
T=K.TOTAL; Q=126
def marimba(t,m,g,pan=0.):                                               # kayu: nada dasar dan nada keempat yang cepat hilang
    x=tt(.45); w=2*np.pi*f(m)*x; put(mus,t,fade((np.sin(w)*np.exp(-x/.13)+.35*np.sin(4*w)*np.exp(-x/.03)+.1*np.sin(9.2*w)*np.exp(-x/.012)),.002,.05),g*1.25,pan)
def synth(t,m,g,pan=0.): bip(t,m,g*.8,.16,pan)
def desis(t,d,g): put(fx,t,fade(noise(d,2500,9000),.02,d*.6),g)
def kobar(a,b,g): n=b-a; x=tt(n); put(fx,a,fade(noise(n,80,900)*(.6+.4*np.abs(np.sin(x*9)*np.sin(x*3.7+1))),.4,.4),g); [tick(rg.uniform(a,b),g*.9) for _ in range(int(n*9))]
# ---- 1. kamera salah kira
lagu(0,K.GESER[0],Q,.09,0,0,True,.035,.32,None,marimba); suasana(0,K.GESER[0]+.2,T,.012,500,3500)
glide(K.MERAH[0],.85,260,620,.06); beep(K.DING,88,.08,.09); beep(K.DING+.11,95,.09,.16); pop(K.TOMAT[0],.3,60); boing(K.TOMAT[0]+.12,.12)
[breathe(z,.24,.06,i%2==0) for i,z in enumerate(np.arange(1.7,3.3,.36))]
tick(K.JEPRET,.3); desis(K.JEPRET+.01,.09,.16); tick(K.JEPRET+.08,.22); whoosh(K.GESER[0],.45,.16,500,4000)
# ---- 2. pabrik otot
lagu(K.GESER[1],K.IRIS[0],Q,.075,2,-12,True,0,.4,None,marimba); suasana(K.GESER[0],K.IRIS[0]+.3,T,.02,70,420); typing(K.GESER[1]+.05,35); typing(6.75,38); typing(9.45,19)
n=0; t=K.GESER[1]
while t<K.IRIS[0]: knock(t,.05); ketuk(t+60/Q/2,.05); t+=60/Q
for z,p in zip(K.KIRIM,K.JENIS):
    pop(z+.02,.14,140); u=z+K.TIBA
    if p: whoosh(u-.05,.35,.1,200,1600); desis(u,.3,.05); thud(u,.18,60)
    else: glide(u-.35,.35,420,760,.05); kling(u,.09); creak(u,.5,.05); step(u+.25,.12)
kobar(5.6,K.IRIS[1],.045); whoosh(K.IRIS[0],.36,.14,300,2000,False); whoosh(K.IRIS[0]+.36,.34,.14,300,3000)
# ---- 3. jalan tol darah
suasana(K.IRIS[1],K.BELAH[1],T,.014,90,600); lagu(K.IRIS[1],K.LEBAR[0]-.2,Q,.07,0,-12,True,0,.18,None,marimba); typing(K.IRIS[1]+.05,37)
t=K.IRIS[1]; 
while t<K.BELAH[0]: thud(t,.26,58); thud(t+.16,.16,52); t+=.95 if t<K.LEBAR[0] else .56
bel(K.LEBAR[0]-.25,84,.06,0,.3); creak(K.LEBAR[0]-.2,.6,.09); whoosh(K.LEBAR[0],.9,.17,150,2600); glide(K.LEBAR[0],.8,180,420,.06); typing(K.LEBAR[0],36)
lagu(K.LEBAR[1],K.BELAH[0],Q,.09,0,0,True,.045,.5,None,marimba); typing(16.95,54); [desis(z,.45,.03) for z in np.arange(15.6,20.4,.62)]
# ---- 4. peta aliran darah: synth, naik tiap tingkat
whoosh(K.BELAH[0],.55,.17,300,3200); pad(K.BELAH[1],8.6,[45,52,57,64],.032,.6); lagu(K.BELAH[1],K.LARUT[1],Q,.07,0,0,True,0,.26,None,synth); typing(K.BELAH[1]+.05,50); typing(24.25,43); typing(26.95,21)
for i,z in enumerate(K.TINGKAT): glide(z,.5,300+i*90,520+i*150,.06); bel(z+.08,76+i*4,.07,0,.6); beep(z,76+i*4,.05)
t=K.BELAH[1]
while t<K.LARUT[0]: tick(t,.05); t+=.3-.07*sum(t>=z for z in K.TINGKAT)
bel(27.6,83,.05,.2,.8); drop(27.7,.06,40)
# ---- 5. tiga warna kulit
lagu(K.LARUT[1],K.LEMPAR[0],Q,.09,4,0,True,.03,.4,None,marimba); typing(K.LARUT[1],31); typing(K.MODE[0]+.1,44); typing(K.MODE[1]+.1,30)
for z in K.MODE: tick(z,.28); desis(z,.08,.13); beep(z+.05,84,.05)
# ---- 6. ngadem
whoosh(K.LEMPAR[0],.42,.2,400,5000); suasana(K.LEMPAR[1],K.PONSEL[1],T,.016,400,2400); lagu(K.LEMPAR[1],K.PONSEL[0],Q,.085,0,0,True,.05,.3,None,marimba); typing(K.LEMPAR[1]+.05,46); typing(38.55,41)
for z in K.SEMPROT: tick(z,.16); desis(z+.02,.3,.14); [drop(z+.2+i*.05,.05,80*i) for i in range(3)]
pop(K.KIPAS[0],.16); tick(K.KIPAS[1],.16); x=tt(K.PONSEL[0]+.2-K.KIPAS[1]); put(fx,K.KIPAS[1],fade(noise(len(x)/SR,300,1800)[:len(x)]*(.7+.3*np.sin(2*np.pi*21*x)),.35,.3),.035); glide(K.KIPAS[1]+.2,1.6,540,300,.03); [bel(39.9+i*.08,m,.05,(-1)**i*.3,.5) for i,m in enumerate((76,79,83,88))]
# ---- 7. tanda bahaya: musik menipis, notifikasi
whoosh(K.PONSEL[0],.42,.13,300,1800); pad(K.PONSEL[1],4.2,[40,47,52,55],.036,.5); typing(K.PONSEL[1],35); q=60/Q
for i in range(8): pluck(K.PONSEL[1]+i*q,BAS[(i//2)%4],.13,0,.25)
for z in K.NOTIF: buzz(z,.05); beep(z+.02,81,.07,.08); beep(z+.12,76,.07,.1)
for i in range(3): beep(K.TELP+i*.36,83,.05,.12); beep(K.TELP+.13+i*.36,86,.05,.12)
whoosh(K.BUKA[0],.55,.16,300,4000); tick(K.BUKA[1]-.02,.16); lagu(K.BUKA[1],T,Q,.085,4,0,True,.03,.3,None,marimba); typing(K.BUKA[1]-.1,33)
selesai(T,sys.argv[1])
