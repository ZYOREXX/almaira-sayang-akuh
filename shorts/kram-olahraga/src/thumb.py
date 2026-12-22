"""Thumbnail 1080x1920: satu judul, satu adegan, logo di bawah."""
from kram import *
a=canvas(); floor(a,108,74)
calf=sitting(a,58,.3,1.,'pain'); glow(a,(calf[0]+2,calf[1]+4),.3)
bottle(a,160,226,74,.55,.3); stroke(a,138,200,182,252,1.,2.6)
img=Image.fromarray(a).resize((W,H),Image.NEAREST)
tx=[]
T(tx,'Kram bukan cuma',500,9,0,size=104,f='strong'); T(tx,'soal kurang minum.',632,9,0,size=104,f='strong',col=RED)
img=write(img,tx)
L=logo(1.6); img.paste(L,((W-L.width)//2,1430),L)
ImageDraw.Draw(img).text((W//2,1440+L.height+20),'@pedagogy.fit',font=F('body',40),fill=(92,88,82),anchor='mm')
img.save(sys.argv[1] if len(sys.argv)>1 else os.path.join(SRC,'..','thumbnail.png'),optimize=True)
