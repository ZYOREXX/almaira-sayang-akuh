"""Satu tanda merek untuk semua konten Pedagogy Fit (kanvas 1080x1920).
Logo, nama akun, dan penanda waktu selalu digambar dari sini, jadi letak dan ukurannya tidak bisa beda antar episode.

Batas aman = gabungan paling ketat dari panduan resmi (lihat README.md):
YouTube Shorts 288/672/48/192, Instagram Reels 14%/35%/6%, TikTok 240/660/120."""
import os
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont

HERE=os.path.dirname(os.path.abspath(__file__))
HANDLE='@pedagogy.fit'
CREAM=(250,246,232); DARK=(12,16,20)
SAFE=(120,288,888,1248)              # x0,y0,x1,y1: tidak tertutup tombol di aplikasi mana pun
SIZE=24                              # ukuran huruf
BOX=(120,288,253,403)                # kotak logo di video (133x115)
TEXT_X=BOX[2]+12                     # nama akun dan penanda waktu rata kiri di sini
TIME_ROW=(BOX[1]+6,BOX[1]+47)        # baris atas: penanda waktu (hanya kalau adegan perlu)
HANDLE_ROW=(BOX[3]-48,BOX[3]-7)      # baris bawah: nama akun (selalu ada)
FREE_Y=BOX[3]+13                     # teks lain mulai di bawah garis ini
THUMB=(296,1500,784,1662)            # kotak merek di thumbnail, tengah bawah

@lru_cache(None)
def font(s): return ImageFont.truetype(os.path.join(HERE,'ps2p.ttf'),s)
@lru_cache(None)
def logo():
    a=Image.open(os.path.join(HERE,'logo.png')).convert('RGBA').split()[3]
    L=Image.new('RGBA',a.size,CREAM+(0,)); L.putalpha(a); return L     # selalu 1:1, tidak pernah diperbesar
def shadowed(d,xy,s,f,al=1.,anchor='lm',col=CREAM):
    x,y=xy
    for dx,dy in ((3,3),(-3,0),(3,0),(0,-3),(0,3)): d.text((x+dx,y+dy),s,font=f,fill=DARK+(int(al*(230 if dx==3 and dy==3 else 170)),),anchor=anchor)
    d.text((x,y),s,font=f,fill=col+(int(al*255),),anchor=anchor)
def plate(d,b,al=232):
    """kotak gelap dengan sudut pixel"""
    x0,y0,x1,y1=b; c=6
    d.rectangle([x0+c,y0,x1-c-1,y1-1],fill=DARK+(al,)); d.rectangle([x0,y0+c,x0+c-1,y1-c-1],fill=DARK+(al,)); d.rectangle([x1-c,y0+c,x1-1,y1-c-1],fill=DARK+(al,))
def row(d,r,w): d.rectangle([BOX[2],r[0],int(TEXT_X+w+14),r[1]],fill=DARK+(225,)); return (r[0]+r[1]+1)//2
def mark(ov):
    """logo + nama akun. Panggil di setiap frame, paling akhir."""
    d=ImageDraw.Draw(ov); f=font(SIZE); plate(d,BOX,225); L=logo()
    ov.alpha_composite(L,((BOX[0]+BOX[2]-L.width)//2,(BOX[1]+BOX[3]-L.height)//2))
    y=row(d,HANDLE_ROW,f.getlength(HANDLE)); d.text((TEXT_X,y),HANDLE,font=f,fill=CREAM+(255,),anchor='lm')
def time_marker(ov,kind,s,col=CREAM):
    """penanda waktu di atas nama akun; kind: '>', '>>', '<<'"""
    d=ImageDraw.Draw(ov); f=font(SIZE); n=len(kind)*20+14; y=row(d,TIME_ROW,n+f.getlength(s))
    assert TEXT_X+n+f.getlength(s)<=SAFE[2],f'penanda waktu terlalu panjang: {s}'
    for i in range(len(kind)):
        a=TEXT_X+i*20; P=[(a,y-12),(a+20,y),(a,y+12)] if kind[0]=='>' else [(a+20,y-12),(a,y),(a+20,y+12)]
        d.polygon(P,fill=col+(255,))
    d.text((TEXT_X+n,y+1),s,font=f,fill=col+(255,),anchor='lm')
def thumb_mark(ov):
    """versi thumbnail: kotak yang sama, tengah bawah"""
    d=ImageDraw.Draw(ov); plate(d,THUMB); L=logo(); gap=22
    w=L.width+gap+font(SIZE).getlength(HANDLE); x=int((THUMB[0]+THUMB[2]-w)/2); cy=(THUMB[1]+THUMB[3])//2
    ov.alpha_composite(L,(x,cy-L.height//2)); shadowed(d,(x+L.width+gap,cy),HANDLE,font(SIZE))
