"""Lembar karakter: potret tiap tokoh tetap, diambil langsung dari gambar episodenya (tanpa teks dan logo). python3 lembar.py -> lembar.png"""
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
