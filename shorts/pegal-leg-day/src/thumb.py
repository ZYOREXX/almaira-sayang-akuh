"""Thumbnail 1080x1920: judul besar, adegan tangga, logo + nama akun di bawah."""
from scenes import *
HUD[0]=None
base=house().copy(); put_stairs(base)
for x in range(8,W+60,30):
    yy=262+(max(0,x-40))*36/44; pline(base,[(x,yy-66),(x,yy)],(120,66,36),3)
pline(base,[(-5,196),(38,196),(W+20,196+(W-20)*36/44)],OUT,8); pline(base,[(-5,197),(38,197),(W+20,197+(W-20)*36/44)],(196,122,64),5); pline(base,[(-5,197),(38,197),(W+20,197+(W-20)*36/44)],(236,170,96),2)
hero(base,(58,214),.12,[(34,251),(86,287)],[(20,128),(100,212)],'scream',.3,1,1.)
krek(base,140,238,.2,0)
cat(base,222,stair_y(222),.1,-1,smug=True)
sweat(base,88,150,.3,4,3)
im=shift(base,48)
rect(im,0,0,W,128,BASE); rect(im,0,128,W,131,(255,214,60))
text(im,135,60,'TURUN TANGGA',(255,255,255),'ps2p',16,1,'c',OUT,2)
text(im,135,83,'JADI HOROR?!',(255,214,60),'ps2p',16,1,'c',OUT,2)
rect(im,62,105,208,121,RED[2]); text(im,135,109,'HABIS LEG DAY',(255,255,255),'ps2p',8,1,'c',None)
I=Image.fromarray(im).resize((1080,1920),0).convert('RGBA'); ov=Image.new('RGBA',I.size,(0,0,0,0)); merek.thumb_mark(ov)
Image.alpha_composite(I,ov).convert('RGB').save(f'{HERE}/../thumbnail.png',optimize=True)
