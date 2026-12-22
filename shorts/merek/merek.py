"""Satu tanda merek untuk semua konten Pedagogy Fit (kanvas 1080x1920).
Tampilan bersih pilihan pemilik akun: logo krem tanpa kotak, kiri bawah di video, tengah bawah di thumbnail.
Selalu digambar dari sini, jadi letak dan ukurannya tidak bisa beda antar episode. Aturan lengkap: README.md."""
import os
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont

HERE=os.path.dirname(os.path.abspath(__file__))
HANDLE='@pedagogy.fit'
CREAM=(250,246,232); DARK=(12,16,20)
SIZE=24                              # ukuran huruf nama akun dan penanda waktu
LOGO_XY=(52,1470)                    # video: pojok kiri atas logo
TIME_XY=(60,286)                     # penanda waktu, kiri atas (hanya kalau adegan perlu)
THUMB_CY=1581                        # thumbnail: garis tengah logo + nama akun, rata tengah
KEEP=(48,1452,520,1590)              # area ini dikosongkan dari teks dan kaki tokoh

@lru_cache(None)
def font(s): return ImageFont.truetype(os.path.join(HERE,'ps2p.ttf'),s)
@lru_cache(None)
def logo():
    """logo krem dengan bayangan tipis, selalu ukuran asli 1:1"""
    L=Image.open(os.path.join(HERE,'logo.png')).convert('RGBA'); a=L.split()[3]
    ink=Image.new('RGBA',L.size,CREAM+(0,)); ink.putalpha(a)
    dk=Image.new('RGBA',L.size,DARK+(0,)); dk.putalpha(a.point(lambda v:int(v*.75)))
    sh=Image.new('RGBA',(L.width+6,L.height+6),(0,0,0,0))
    for off in ((6,6),(0,3),(3,0),(6,3),(3,6)): sh.alpha_composite(dk,off)
    sh.alpha_composite(ink,(3,3)); return sh
def shadowed(d,xy,s,f,al=1.,anchor='la',col=CREAM):
    x,y=xy
    for dx,dy in ((3,3),(-3,0),(3,0),(0,-3),(0,3)): d.text((x+dx,y+dy),s,font=f,fill=DARK+(int(al*(230 if dx==3 and dy==3 else 170)),),anchor=anchor)
    d.text((x,y),s,font=f,fill=col+(int(al*255),),anchor=anchor)
def mark(ov):
    """logo + nama akun, kiri bawah. Panggil di setiap frame, paling akhir."""
    L=logo(); x,y=LOGO_XY; ov.alpha_composite(L,(x,y))
    shadowed(ImageDraw.Draw(ov),(x+L.width+14,y+L.height*.62),HANDLE,font(SIZE),.95,anchor='lm')
def time_marker(ov,kind,s,col=CREAM):
    """penanda waktu, kiri atas; kind: '>', '>>', '<<'"""
    d=ImageDraw.Draw(ov); x,y=TIME_XY
    tri=lambda x,dirn: d.polygon([(x,y-13),(x+20*dirn,y),(x,y+13)],fill=col+(255,),outline=DARK+(255,))
    if kind=='>': tri(x,1); tx=x+38
    elif kind=='>>': tri(x,1); tri(x+20,1); tx=x+58
    else: tri(x+20,-1); tri(x+40,-1); tx=x+58
    shadowed(d,(tx,y+1),s,font(SIZE),1.,anchor='lm',col=col)
def thumb_mark(ov):
    """thumbnail: tampilan yang sama, tengah bawah"""
    L=logo(); gap=16; w=L.width+gap+font(SIZE).getlength(HANDLE); x=int((1080-w)/2)
    ov.alpha_composite(L,(x,THUMB_CY-L.height//2)); shadowed(ImageDraw.Draw(ov),(x+L.width+gap,THUMB_CY),HANDLE,font(SIZE),1.,anchor='lm')
