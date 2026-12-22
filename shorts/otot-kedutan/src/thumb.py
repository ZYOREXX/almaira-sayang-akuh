"""Sampul episode 11. Jalankan dari src/: python3 thumb.py ../thumbnail.png"""
import sys
from kedut import *
a=dasar_ruang().copy(); sofa_kaki(a,13); oren(a,188,450,.92,'kaget',(.7,-1),(217,342),.8); garis_kedut(a,12); a=kam(a,1.18,(192,330),(180,336)); m=YY>=474; a[m]=(28,17,23)
big=Image.fromarray(a).resize((W3,H3),Image.NEAREST).convert('RGBA'); ov=Image.new('RGBA',(W3,H3),(0,0,0,0)); d=ImageDraw.Draw(ov)
for s,y,z,col in (('OTOT KEDUTAN',186,72,CREAM),('SENDIRI?!',312,88,YEL)):
    f=font(z); w=d.textlength(s,font=f); d.rectangle([540-w/2-22,y-z*.72,540+w/2+22,y+z*.72],fill=(12,16,20,236)); d.text((540,y+4),s,font=f,fill=col,anchor='mm')
s='KEDUT!'; f=font(40); w=d.textlength(s,font=f); d.rectangle([724,1006,724+w+28,1066],fill=(12,16,20,236)); d.text((738,1038),s,font=f,fill=HOT,anchor='lm')
merek.thumb_mark(ov); Image.alpha_composite(big,ov).convert('RGB').save(sys.argv[1])
