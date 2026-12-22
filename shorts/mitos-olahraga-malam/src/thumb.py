"""Thumbnail 1080x1920: kasur bersepatu melompati pagar, judul di atas, logo di tengah bawah."""
import sys
from malam import *
a=hook(.78)
big=Image.fromarray(a).resize((W3,H3),Image.NEAREST).convert('RGBA'); big=big.transform(big.size,Image.AFFINE,(1,0,0,0,1,-60),Image.NEAREST); big.paste(big.crop((0,60,W3,61)).resize((W3,60)),(0,0))
ov=Image.new('RGBA',(W3,H3),(0,0,0,0)); d=ImageDraw.Draw(ov)
for i,(s,col) in enumerate((('OLAHRAGA MALAM',CREAM),('SUSAH TIDUR?!',(255,214,96)))):
    w=font(64).getlength(s)/2+26; y=190+i*116; d.rectangle([W3//2-w,y-50,W3//2+w,y+50],fill=DARK+(235,)); shadowed(d,(W3//2,y),s,font(64),1.,anchor='mm',col=col)
merek.thumb_mark(ov)
Image.alpha_composite(big,ov).convert('RGB').save(sys.argv[1] if len(sys.argv)>1 else '../thumbnail.png',optimize=True)
