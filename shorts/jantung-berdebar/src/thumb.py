"""Thumbnail 1080x1920: jantung di lensa rontgen dan muka tegang Dinda, judul di atas, logo di tengah bawah. Jalankan dari dalam src/."""
import sys
from debar import *
a=stadion().copy(); ph=.06; dinda(a,1.,ph,'tegang','rapat'); s,p,c=2.25,(128,288),DADA(1.)
a=kam(a,s,c,p).copy(); lensa(a,p[0],p[1],90,0.,ph)
m=YY>=503; a[m]=R('6a2636','4e1c30','341228')[np.clip(np.round((YY-503)/50.+bayer(XX,YY)*.8),0,2).astype(int)][m]; a[501:504]=(250,232,214)
big=Image.fromarray(a).resize((W3,H3),Image.NEAREST).convert('RGBA'); ov=Image.new('RGBA',(W3,H3),(0,0,0,0)); d=ImageDraw.Draw(ov)
for i,(s,col) in enumerate((('BELUM LARI,',CREAM),('KOK DEG-DEGAN?!',(255,214,96)))):
    w=font(64).getlength(s)/2+26; y=190+i*116; d.rectangle([W3//2-w,y-50,W3//2+w,y+50],fill=DARK+(235,)); shadowed(d,(W3//2,y),s,font(64),1.,anchor='mm',col=col)
merek.thumb_mark(ov)
Image.alpha_composite(big,ov).convert('RGB').save(sys.argv[1] if len(sys.argv)>1 else '../thumbnail.png',optimize=True)
