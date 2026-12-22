"""Thumbnail 1080x1920: Pak Diafragma menggedor dinding perut, judul di atas, inset pelari yang kesakitan, logo di tengah bawah."""
import sys
from stitch import *
K.ropes=K.clock=lambda *a: None                                         # latar judul dibuat tenang
Z=1.44; img=crop(office(HITS[3]),(15,146,Z))
big=Image.fromarray(img).resize((W,H),Image.NEAREST).convert('RGBA')
run,c=outside(2.55); r=80
x0,y0=int(clamp(c[0]-r+20,0,NW-2*r)),int(clamp(c[1]-r-52,0,NH-2*r))         # wajah dan tangan masuk utuh
inset=Image.fromarray(run[y0:y0+2*r,x0:x0+2*r]).resize((2*r*S,2*r*S),Image.NEAREST).convert('RGBA')
m=Image.new('L',inset.size,0); ImageDraw.Draw(m).ellipse([0,0,inset.width-1,inset.height-1],fill=255)
cx,cy=W-r*S-46,738; ring=ImageDraw.Draw(big)
for g,col in ((18,DARK),(12,CREAM)): ring.ellipse([cx-r*S-g,cy-r*S-g,cx+r*S+g,cy+r*S+g],fill=col+(255,))
big.paste(inset,(cx-r*S,cy-r*S),m)
ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
for i,(s,col) in enumerate((('PERUT KETUSUK',CREAM),('PAS LARI?',(255,214,96)))):
    shadowed(d,(W//2,318+i*104),s,font(64),1.,anchor='mm',col=col)
merek.thumb_mark(ov)
Image.alpha_composite(big,ov).convert('RGB').save(sys.argv[1] if len(sys.argv)>1 else '../thumbnail.png',optimize=True)
