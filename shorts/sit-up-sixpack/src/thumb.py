"""Sampul episode 8. Jalankan dari src/: python3 thumb.py ../thumbnail.png"""
import sys
from situp import *
a=cermin_(0.,180)
big=Image.fromarray(a).resize((W3,H3),Image.NEAREST).convert('RGBA'); ov=Image.new('RGBA',(W3,H3),(0,0,0,0)); d=ImageDraw.Draw(ov)
g=Image.new('L',(1,H3)); [g.putpixel((0,y),int(120*clamp((y-1420)/140))) for y in range(H3)]; big.alpha_composite(Image.merge('RGBA',[Image.new('L',(W3,H3),v) for v in (14,6,8)]+[g.resize((W3,H3))]))
for s,y,col in (('SIT-UP 100X SEHARI',190,CREAM),('KOK MASIH BUNCIT?!',306,YEL)):
    f=font(48 if y<200 else 56); w=d.textlength(s,font=f); d.rectangle([540-w/2-22,y-50,540+w/2+22,y+50],fill=(12,16,20,236)); d.text((540,y+3),s,font=f,fill=col,anchor='mm')
for s,x,col in (('HARAPAN',(CX0+180)/2,YEL),('KENYATAAN',(CX1+180)/2,HOT)):
    f=font(40); w=d.textlength(s,font=f); y=1352; d.rectangle([x*S-w/2-14,y-32,x*S+w/2+14,y+32],fill=(12,16,20,236)); d.text((x*S,y+2),s,font=f,fill=col,anchor='mm')
merek.thumb_mark(ov); Image.alpha_composite(big,ov).convert('RGB').save(sys.argv[1])
