"""Lembar karakter. python3 lembar.py ->
lembar.png (tim inti, diambil langsung dari gambar episodenya), lembar-tim2.png dan ekspresi-tim2.png (tim pendukung, dari tim.py)"""
import os, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw
HERE=os.path.dirname(os.path.abspath(__file__)); S=os.path.join(HERE,'..'); sys.path.insert(0,os.path.join(S,'merek')); import merek
# folder, modul, detik, pojok kiri atas (petak asli 360x640), perbesaran, nama, peran, warna nama
T=[('nyeri-perut-samping','stitch',.3,(64,112),2,'JAKA','COWOK UTAMA','#f0705a'),('jantung-berdebar','debar',36.,(45,150),2,'DINDA','CEWEK UTAMA','#ffd254'),('mitos-air-es','es',3.3,(70,150),2,'NENG','CEWEK, SI KALEM','#ee7884'),
   ('sit-up-sixpack','situp',3.4,(45,122),2,'BIMO','COWOK, SI KOCAK','#f08468'),('otot-kedutan','kedut',1.2,(112,226),3,'OREN','KUCINGNYA JAKA','#f49c44')]
W,H,G=540,680,36
def ambil(f,m,t):                                                          # proses terpisah, karena nama modul antar episode ada yang sama
    k=f'import sys,numpy as np,{m} as M; a=np.asarray(M.native({t}))[...,:3].astype(np.uint8); assert a.shape==(640,360,3),a.shape; sys.stdout.buffer.write(a.tobytes())'
    return subprocess.Popen([sys.executable,'-c',k],cwd=os.path.join(S,f,'src'),env={**os.environ,'PYTHONPATH':'.','PYTHONDONTWRITEBYTECODE':'1'},stdout=subprocess.PIPE)
P=[ambil(*x[:3]) for x in T]; A=[np.frombuffer(p.communicate()[0],np.uint8).reshape(640,360,3) for p in P]
L=Image.new('RGB',(3*W+4*G,2*(H+110)+3*G),'#161a26'); d=ImageDraw.Draw(L)
for i,(x,a) in enumerate(zip(T,A)):
    (u,v),z=x[3],x[4]; c=Image.fromarray(a[v:v+H//z,u:u+W//z]); c=c.resize((c.width*z,c.height*z),Image.NEAREST)
    X=G+(i%3)*(W+G)+(0 if i<3 else (W+G)//2); Y=G+(i//3)*(H+110+G); L.paste(c,(X,Y))
    d.text((X+W/2,Y+H+38),x[5],font=merek.font(36),fill=x[7],anchor='mm'); d.text((X+W/2,Y+H+82),x[6],font=merek.font(18),fill='#faf6e8',anchor='mm')
L.save(os.path.join(HERE,'lembar.png'),optimize=True); print(L.size)
# ---------------------------------------------------------------- tim pendukung (tim.py): potret dan ekspresi
import tim
T2=[('tono',(45,150),'PAK TONO','GURU OLAHRAGA','#72c090',236),('oma',(45,165),'OMA WATI','LANSIA AKTIF','#ceb0ec',262),('maya',(45,130),'MAYA','ATLET ANGKAT BESI','#c4e240',250),('gilang',(45,135),'GILANG','ANAK KOS MAGER','#5cbef0',228),('kiki',(55,205),'KIKI','BOCAH SD','#f06c64',290)]
L=Image.new('RGB',L.size,'#161a26'); d=ImageDraw.Draw(L)
for i,(k,(u,v),nama,peran,w,_) in enumerate(T2):
    a=tim.latar(k); tim.TIM[k](a); X=G+(i%3)*(W+G)+(0 if i<3 else (W+G)//2); Y=G+(i//3)*(H+110+G); L.paste(Image.fromarray(a[v:v+H//2,u:u+W//2]).resize((W,H),Image.NEAREST),(X,Y))
    d.text((X+W/2,Y+H+38),nama,font=merek.font(36),fill=w,anchor='mm'); d.text((X+W/2,Y+H+82),peran,font=merek.font(18),fill='#faf6e8',anchor='mm')
L.save(os.path.join(HERE,'lembar-tim2.png'),optimize=True)
M=[('BIASA','biasa',(0,0)),('SENANG','senang',(0,0)),('KAGET','kaget',(0,0)),('ANDALAN','khas',(.6,0))]; q=340; L=Image.new('RGB',(4*q+5*G,60+5*(q+G)+G),'#161a26'); d=ImageDraw.Draw(L)
for j,(n,m,lk) in enumerate(M):
    d.text((G+j*(q+G)+q/2,G+18),n,font=merek.font(24),fill='#faf6e8',anchor='mm')
    for i,(k,*_,y) in enumerate(T2): a=tim.latar(k); tim.TIM[k](a,mood=m,look=lk); L.paste(Image.fromarray(a[y-92:y+78,95:265]).resize((q,q),Image.NEAREST),(G+j*(q+G),G+60+i*(q+G)-12))
L.save(os.path.join(HERE,'ekspresi-tim2.png'),optimize=True); print(L.size)
