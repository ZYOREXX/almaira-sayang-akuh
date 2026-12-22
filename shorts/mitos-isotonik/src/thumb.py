"""Sampul episode 10. Jalankan dari src/: python3 thumb.py ../thumbnail.png"""
import sys
from isotonik import *
a=meja().copy(); a[120:232,:100]=a[120:232,120:220]                        # rak dibuang, dinding polos
sendok(a,70,408,1.); sendok(a,182,408,1.); r=np.random.RandomState(5); cx,cy=176,276; mx,my=mulut_botol(cx,cy,1.45,AG); my+=5
for i in range(420): q=r.rand(); X,Y=int(mx+(74-mx)*math.sqrt(q)+r.randn()*(2+3*q)),int(my+(386-my)*q); a[Y,X:X+2]=(250,252,255) if i%4 else (206,214,232)
m=(np.abs(XX-(mx+(74-mx)*np.sqrt(np.clip((YY-my)/(386-my),0,1))))<3.4)&(YY>=my)&(YY<388); a[m]=(252,253,255)
botol(a,cx,cy,1.45,AG,10,'',False); tangan_pegang(a,cx+12,cy+5,AG)
big=Image.fromarray(a).resize((W3,H3),Image.NEAREST).convert('RGBA'); ov=Image.new('RGBA',(W3,H3),(0,0,0,0)); d=ImageDraw.Draw(ov)
for s,y,z,col in (('ISOTONIK',196,96,CREAM),('ISINYA GULA?!',332,72,YEL)):
    f=font(z); w=d.textlength(s,font=f); d.rectangle([540-w/2-22,y-z*.72,540+w/2+22,y+z*.72],fill=(12,16,20,236)); d.text((540,y+4),s,font=f,fill=col,anchor='mm')
s='2 SENDOK MAKAN'; f=font(48); w=d.textlength(s,font=f); d.rectangle([60,1306,60+w+28,1374],fill=(12,16,20,236)); d.text((74,1342),s,font=f,fill=HOT,anchor='lm')
merek.thumb_mark(ov); Image.alpha_composite(big,ov).convert('RGB').save(sys.argv[1])
