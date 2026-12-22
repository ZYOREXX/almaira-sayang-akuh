"""Thumbnail 1080x1920: judul besar, otot kram merah, botol dicoret, logo + nama akun di bawah."""
from kram import *
HUD[0]=None
im=arena(False)
r,calf=fallen(im,78,.05,1.,'scream',g=352)
sweat(im,r['hd'][0],r['hd'][1]-10,.3,4,3)
cat(im,212,358,.1,-1)
bottle(im,64,208,1.5,.7,'shock',.3); cross(im,64,204,40,1.,7)
inset(im,190,204,48,1.,True,.05,(calf[0]+8,calf[1]-2))
krek(im,189,286,.2,0,'KRAM!!',CORAL)
rect(im,0,0,W,134,BASE); rect(im,0,134,W,137,GOLD)
text(im,135,64,'KRAM BUKAN CUMA',WHT,'ps2p',16,1,'c',OUT,2)
text(im,135,87,'KURANG MINUM!',GOLD,'ps2p',16,1,'c',OUT,2)
rect(im,56,110,214,126,RED[2]); say(im,114,'TERUS APA LAGI?')
# blok merek di bawah
a,b,c,d=117,372,152,403
rect(im,a-2,b-1,c+2,d+1,OUT); rect(im,a-1,b-2,c+1,d+2,OUT); rect(im,a,b,c,d,(255,255,255))
rect(im,80,409,190,423,BASE); text(im,135,412,HANDLE,WHT,'ps2p',8,1,'c',None)
I=Image.fromarray(im).resize((1080,1920),0)
L=Image.open(f'{HERE}/logo.png'); I.paste(L,((a+c)*2-L.width//2,(b+d)*2-L.height//2),L)
I.save(sys.argv[1] if len(sys.argv)>1 else os.path.join(SRC,'..','thumbnail.png'),optimize=True)
