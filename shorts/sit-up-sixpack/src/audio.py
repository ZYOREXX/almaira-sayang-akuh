"""Musik dan efek episode 8. Motif Pedagogy Fit dibikin memantul kayak hitungan sit-up; bagian 1984 pakai rasa disko lawas."""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','..','alat')); sys.path.insert(0,HERE)
from suara import *
import suara as S, situp as K
T=K.TOTAL; B=.45                                                          # satu ketuk = 0,45 detik (133 BPM)
def bas_pantul(a,b,g=.13):                                                # bas oktaf naik turun
    n=0
    while a+n*B/2<b-1e-6: m=BAS[(n//8)%4]; pluck(a+n*B/2,m+(12 if n%2 else 0),g*(1 if n%2==0 else .7),0,.16); n+=1
# ---- 1. cermin: nada pede, lalu jatuh
for i,m in enumerate((76,79,83,88)): bel(.02+i*.09,m,.07,(-1)**i*.3,.5)
lagu(0,1.4,133,.085,0,0,True,.05,.3); whoosh(.5,.45,.12,500,5000); [bel(.95+i*.06,88+i*2,.04,.3,.3) for i in range(4)]
whoosh(1.2,.3,.16,300,4000,False); boing(K.JATUH,.17); thud(K.JATUH+.02,.4,58); squeak(K.JATUH+.05,.3,700,300,.03)
lagu(1.9,K.ZOOM[0],133,.07,3,-12,True,0,.0); pop(K.COLEK[1],.2,-160); boing(K.COLEK[1]+.02,.14); tick(2.0,.08); tick(3.2,.08)
whoosh(*[K.ZOOM[0],.85,.2,200,2600]); glide(K.ZOOM[0],.8,180,90,.07)
# ---- 2. di dalam perut: pelan, basah, lalu didorong bareng
suasana(4.0,K.RETRO[0],T,.02,90,500); pad(4.2,8.2,[45,52,57,60],.03,.6); lagu(4.4,K.RETRO[0],133,.07,0,-12,True,.02,.22)
typing(4.2,38); typing(5.05,18); typing(8.25,23); typing(9.25,42)
for i,z in enumerate(K.DORONG): creak(z,.4,.07); squeak(z+.1,.45,240+i*18,360+i*22,.035); thud(z+.34,.24,72); drop(z+.5,.07,120)
# ---- 3. tahun 1984: disko lawas, bunyi alat hitung
whoosh(K.RETRO[0]-.05,.55,.17,400,5000)
bas_pantul(K.RETRO[1],K.BUKU[0]); lagu(K.RETRO[1],K.BUKU[0],133,.075,0,0,False,0,.42,None,lambda t,m,g,pan=0.: bip(t,m,g*1.0,.12,pan))
suasana(K.RETRO[0],K.BUKU[1],T,.012,1800,6000); typing(K.RETRO[1]+.05,46); typing(16.35,31)
n=0; t=K.HITUNG[0]
while t<K.HITUNG[1]: tick(t,.11); ketuk(t,.05); t+=.075; n+=1
beep(K.HITUNG[1]+.02,88,.07,.12); beep(K.HITUNG[1]+.16,93,.07,.2)
# ---- 4. buku lab: hening, petikan ringan
whoosh(K.BUKU[0],.36,.13,700,3000,False); thud(K.BUKU[0]+.35,.5,60); knock(K.BUKU[0]+.36,.16)
lagu(20.7,K.TUMPAH[0],133,.075,2,0,True,.03,.0); pad(20.6,7.3,[48,55,60,64],.022,.8); typing(K.BUKU[1]+.05,46)
for i,z in enumerate(K.BARIS): pop(z+.08,.26,i*70); bel(z+.12,72+i*4,.05,.2,.4)
glide(K.SUSUT[0],1.15,620,300,.05); creak(K.SUSUT[0],.9,.03); [tick(K.SUSUT[0]+i*.12,.06) for i in range(10)]; typing(24.05,42); buzz(27.0,.055); typing(26.35,32)
# ---- 5. kolam lemak: suasana luar, menyerok
whoosh(K.TUMPAH[0],.8,.16,150,1400); air(K.TUMPAH[0],.85,.09,200,1400); suasana(28.3,K.KAMAR[1],T,.012,500,3000)
lagu(28.8,K.KERAN,133,.085,0,0,True,.045,.34); typing(K.TUMPAH[1]+.05,33); typing(31.75,40)
for i,z in enumerate(K.SEROK): air(z+.2,.35,.09,300,2200); whoosh(z+.72,.3,.07,600,3000); drop(z+1.02,.12,-80); drop(z+1.1,.1,60)
# ---- 6. keran dikecilin, lari, kolam surut: lagu penuh
whoosh(K.KERAN,.35,.1,300,1500,False); knock(K.KERAN+.34,.14); air(K.KERAN+.4,1.6,.12,250,2600); creak(K.KECIL[0],.5,.09); air(K.KECIL[1],K.KAMAR[0]-K.KECIL[1],.028,700,3600)
lagu(K.KERAN+.4,K.KECIL[1],133,.07,0,-12,True,0,.2); typing(K.KERAN+.15,52); typing(38.25,31); typing(40.75,28)
bas_pantul(K.KECIL[1],K.KAMAR[0],.11); lagu(K.KECIL[1],K.KAMAR[0],133,.095,0,0,False,.06,.5)
t=K.KECIL[1]
while t<K.KAMAR[0]: step(t,.09); t+=1/4.8
glide(K.SURUT[0],3.2,520,210,.028,.2); [bel(K.SURUT[1]-.3+i*.08,m,.065,(-1)**i*.35,.6) for i,m in enumerate((76,79,83,88,91))]
# ---- 7. kamar lagi, sit-up santai, balik ke cermin
whoosh(K.KAMAR[0],.45,.13,500,2600,False); lagu(K.KAMAR[1],T,133,.08,0,0,True,.04,.3); typing(K.KAMAR[1]+.05,54); typing(K.KAMAR[1]+1.05,46)
t=K.KAMAR[0]+.81
while t<K.BALIK[0]: breathe(t-.5,.45,.05,False); squeak(t-.4,.2,420,520,.012); t+=1.62
whoosh(K.BALIK[0],.45,.13,500,3000); typing(K.BALIK[0]-.2,37); [bel(T-.32+i*.08,m,.05,0,.3) for i,m in enumerate((71,74,76))]
selesai(T,sys.argv[1])
