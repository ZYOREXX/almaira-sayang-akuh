"""Thumbnail 1080x1920: potongan betis yang kram, judul di atas, inset kaki, logo di bawah."""
import sys
from kram import *
img=inside_frame(4.6,cy=8)
big=Image.fromarray(img).resize((W,H),Image.NEAREST).convert('RGBA')
leg_,calf=outside_frame(3.0)                                     # round inset: the leg itself
r=84
x0,y0=int(clamp(calf[0]-r,0,NW-2*r)),int(clamp(calf[1]-r,0,NH-2*r))
crop=Image.fromarray(leg_[y0:y0+2*r,x0:x0+2*r]).resize((2*r*K,2*r*K),Image.NEAREST).convert('RGBA')
m=Image.new('L',crop.size,0); ImageDraw.Draw(m).ellipse([0,0,crop.width-1,crop.height-1],fill=255)
cx,cy=W-crop.width//2-62,1150
ring=ImageDraw.Draw(big)
ring.ellipse([cx-r*K-18,cy-r*K-18,cx+r*K+18,cy+r*K+18],fill=DARK+(255,))
ring.ellipse([cx-r*K-12,cy-r*K-12,cx+r*K+12,cy+r*K+12],fill=CREAM+(255,))
big.paste(crop,(cx-r*K,cy-r*K),m)
ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
for i,(s,col) in enumerate((('KRAM BUKAN CUMA',CREAM),('KURANG MINUM',(255,142,72)))):
    shadowed(d,(W//2,346+i*104),s,font(64),1.,anchor='mm',col=col)
d.rectangle([296,1500,784,1662],fill=DARK+(232,))
mk=mark(); ov.alpha_composite(mk,(320,1528))
shadowed(d,(320+mk.width+22,1581),'@pedagogy.fit',font(24),1.,anchor='lm')
Image.alpha_composite(big,ov).convert('RGB').save(sys.argv[1] if len(sys.argv)>1 else os.path.join(SRC,'..','thumbnail.png'),optimize=True)
