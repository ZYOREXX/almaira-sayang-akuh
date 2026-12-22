"""Sampul episode 9. Jalankan dari src/: python3 thumb.py ../thumbnail.png"""
import sys
from merah import *
a=selfie(2.3,1.,'ngos',False,0.,1.,0.,0.,.4); bilah(a,0); kotak_deteksi(a,80,150,280,374,(255,110,84))
a[540:]=(14,14,20)                                                        # tombol kamera dibuang supaya logo lega
big=Image.fromarray(a).resize((W3,H3),Image.NEAREST).convert('RGBA'); ov=Image.new('RGBA',(W3,H3),(0,0,0,0)); d=ImageDraw.Draw(ov)
for s,y,z,col in (('MUKA MERAH',190,72,CREAM),('PAS OLAHRAGA?!',310,64,YEL)):
    f=font(z); w=d.textlength(s,font=f); d.rectangle([540-w/2-22,y-54,540+w/2+22,y+54],fill=(12,16,20,236)); d.text((540,y+3),s,font=f,fill=col,anchor='mm')
s='TOMAT 99%'; f=font(48); w=d.textlength(s,font=f); d.rectangle([240,1148,240+w+28,1216],fill=(12,16,20,236)); d.text((254,1184),s,font=f,fill=HOT,anchor='lm')
merek.thumb_mark(ov); Image.alpha_composite(big,ov).convert('RGB').save(sys.argv[1])
