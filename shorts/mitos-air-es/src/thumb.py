"""Thumbnail 1080x1920: Neng membeku dalam balok es, judul di atas, logo di tengah bawah."""
import sys
from es import *
a=warung(0.); neng(a,'kaget','gigil',look=(.3,.1)); esin(a,None,.42)
big=Image.fromarray(a).resize((W3,H3),Image.NEAREST).convert('RGBA')
ov=Image.new('RGBA',(W3,H3),(0,0,0,0)); d=ImageDraw.Draw(ov)
for i,(s,col) in enumerate((('MINUM AIR ES',CREAM),('LEMAK BEKU?!',(255,214,96)))):
    w=font(72).getlength(s)/2+26; y=196+i*122; d.rectangle([W3//2-w,y-54,W3//2+w,y+54],fill=DARK+(235,)); shadowed(d,(W3//2,y),s,font(72),1.,anchor='mm',col=col)
merek.thumb_mark(ov)
Image.alpha_composite(big,ov).convert('RGB').save(sys.argv[1] if len(sys.argv)>1 else '../thumbnail.png',optimize=True)
