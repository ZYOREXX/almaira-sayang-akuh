"""Thumbnail 1080x1920: Si Lemak terjepit di mulut pelari, judul di atas, logo di tengah bawah."""
import sys
from lemak import *
img=zoomed(hook(.72),1.06,(180,300))
big=Image.fromarray(img).resize((W3,H3),Image.NEAREST).convert('RGBA')
ov=Image.new('RGBA',(W3,H3),(0,0,0,0)); d=ImageDraw.Draw(ov)
for i,(s,col) in enumerate((('LEMAKMU KELUAR',CREAM),('LEWAT SINI?!',(255,214,96)))):
    w=font(64).getlength(s)/2+26; d.rectangle([W3//2-w,250+i*112-50,W3//2+w,250+i*112+50],fill=DARK+(225,))
    shadowed(d,(W3//2,250+i*112),s,font(64),1.,anchor='mm',col=col)
merek.thumb_mark(ov)
Image.alpha_composite(big,ov).convert('RGB').save(sys.argv[1] if len(sys.argv)>1 else '../thumbnail.png',optimize=True)
