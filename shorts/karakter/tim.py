"""Lima tokoh pendukung, tampak depan: Pak Tono, Oma Wati, Maya, Gilang, Kiki.
Pakai di episode: sys.path ke folder ini, lalu tim.tono(a, mood='senang', look=(0,0), kedip=False, napas=0.).
mood: 'biasa', 'senang', 'kaget', 'khas' (ekspresi andalan tiap tokoh). x, y = tengah kepala di kanvas 360x640."""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','jantung-berdebar','src'))
from tokoh import *
P2=rgb; PUT=(255,253,248)
# ---------------------------------------------------------------- wajah: satu gaya buat semua
def wajah(a,x,y,S,AL,mood='biasa',look=(0,0),kedip=False,jarak=20,rx=14,ry=15,tebal=2,pipi=(242,146,122),lentik=False,kelopak=0.,mulut='senyum',my=0,pal=1.,sebelah=False):
    for q in (-1,1):
        ex,ey=x+q*jarak,y+2; k=1.14 if mood=='kaget' else 1.; tutup=kedip or (sebelah and mood=='khas' and q<0)
        if tutup: line(a,[(ex-rx+2,ey+2),(ex,ey+7),(ex+rx-2,ey+2)],1,DK)
        else:
            m=ell(ex,ey,rx*k,ry*k); disk(a,ex,ey,rx*k,ry*k,PUT,ol=DK); u,v=ex+look[0]*4,ey+1+look[1]*4; r=.36 if mood=='kaget' else .56
            disk(a,u,v,rx*r,ry*r,(66,36,40)); disk(a,u,v+.5,rx*r*.55,ry*r*.62,DK); disk(a,u+2.6,v-3.4,2,2,(255,255,255))
            if kelopak and mood!='kaget': c=ey-ry+2*ry*kelopak; a[m&(YY<c)]=P2(S[2]); line(a,[(ex-rx+1,c),(ex+rx-1,c)],1,DK)
        if lentik and tutup: line(a,[(ex+q*(rx-3),ey+3),(ex+q*(rx+2),ey+6)],1,DK)
        elif lentik: line(a,[(ex+q*(rx-2),ey-7),(ex+q*(rx+4),ey-11)],1,DK); line(a,[(ex+q*(rx),ey-2),(ex+q*(rx+5),ey-4)],0,DK)
        t=ey-ry; B={'biasa':((-11,-6),(1,-9),(12,-5)),'senang':((-11,-7),(1,-12),(12,-8)),'kaget':((-11,-13),(1,-16),(12,-10)),'khas':((-11,-3),(1,-7),(13,-9))}[mood]
        if pal: line(a,[(ex+q*u_,t+v_) for u_,v_ in B],tebal,AL)
        if pipi is not None: disk(a,x+q*(jarak+14),y+23,7,4.4,pipi)
    line(a,[(x-4,y+18),(x,y+22),(x+4,y+18)],1,P2(S[1]))
    Y=y+my
    if mood=='kaget': disk(a,x,Y+39,8,9,(120,26,44),ol=DK); disk(a,x,Y+43,5,3.6,(232,110,116))
    elif mood=='senang' or mulut=='ompong' and mood=='khas':
        shape(a,closed([(x-17,Y+30),(x,Y+33),(x+17,Y+30),(x+9,Y+44),(x-9,Y+44)]),(140,30,54),DK); shape(a,[(x-13,Y+31.5),(x+13,Y+31.5),(x+10,Y+36),(x-10,Y+36)],(255,252,246))
        if mulut=='ompong': shape(a,[(x-3,Y+32),(x+4,Y+32),(x+4,Y+37),(x-3,Y+37)],(140,30,54))
        disk(a,x,Y+42,6,2.4,(232,110,116))
    elif mood=='khas' and mulut=='miring': line(a,[(x-11,Y+37),(x+3,Y+38),(x+15,Y+31)],1,DK); line(a,[(x+15,Y+28),(x+18,Y+32)],0,P2(S[1]))
    elif mood=='khas' and mulut=='datar': line(a,[(x-10,Y+36),(x+10,Y+36)],1,DK)
    else: line(a,[(x-12,Y+34),(x,Y+39),(x+12,Y+34)],1,DK)
def kepalan(a,x,y,S,r=13,arah=0):
    blob(a,ell(x,y,r,r*.94),S,r,amb=.06); [line(a,[(x-r*.5+i*r*.5,y-r*.62),(x-r*.5+i*r*.5,y+r*.05)],0,P2(S[1])) for i in range(3)]
def lengan(a,T,pts,r,ramp,R_=36,z=1.7):
    """lengan berlapis garis tepi, tapi bahunya dilebur ke badan (T = mask badan) supaya tidak kelihatan seperti potongan"""
    t=np.zeros((*a.shape[:2],3),np.uint8); stroke(t,spline(pts),r,(255,)*3); m=t.any(2); blob(a,m,ramp,r+1,ol=OL2); lebur(a,T,m,pts[0],r*z,ramp,R_); return m
def lebur(a,T,m,c,r,ramp,R_):
    U=T|m; b=a.copy(); blob(b,U,ramp,R_,ol=None); Z=U&~(grow(~U))&(np.hypot(XX-c[0],YY-c[1])/r+bayer(XX,YY)*.35<1); a[Z]=b[Z]
def telinga(a,x,y,w,S):
    for q in (-1,1): disk(a,x+q*w,y+5,8,12,P2(S[2]),ol=OL2); line(a,[(x+q*(w+1),y),(x+q*(w+3),y+5),(x+q*w,y+10)],0,P2(S[1]))
def leher(a,x,y,S,w=18,h=88): blob(a,pmask(a,[(x-w,y+38),(x+w,y+38),(x+w+5,y+h),(x,y+h+12),(x-w-5,y+h)]),S,18,amb=-.06); tint(a,ell(x,y+50,w+2,14)&(YY>y+40),P2(S[0]),.3)
def raut(a,x,y,L,S,r=40): blob(a,pmask(a,closed([(x+u,y+v) for u,v in L]+[(x-u,y+v) for u,v in reversed(L) if u])),S,r,amb=.12)
# ---------------------------------------------------------------- PAK TONO: guru olahraga
TS=R('5c2e22','804630','a86440','c6825a','dea27a','f2c8a0'); TH=R('6a6c7c','9496a4','bcbec8','e2e4ea'); TK=R('0e3a2c','16543c','22744e','3a9866','72c090'); TP=R('c8c4bc','e2ded4','f4f0e6','fffdf6'); TC=R('1c2438','2a3650','3e4e6e','5a6c90')
def tono(a,x=180,y=236,mood='biasa',look=(0,0),kedip=False,napas=0.):
    n=napas; tub(a,[(x-30,y+270),(x-34,y+420)],34,TC); tub(a,[(x+30,y+270),(x+34,y+420)],34,TC); [line(a,[(x+q*56,y+262),(x+q*62,y+420)],2,P2(TP[2])) for q in (-1,1)]
    tub(a,[(x-80,y+118-n),(x-124,y+176),(x-78,y+226)],19,TS)                 # tangan kiri di pinggang
    tub(a,[(x+80,y+122-n),(x+122,y+170),(x+100,y+96)],19,TS)
    T=pmask(a,closed([(x-26,y+84-n),(x+26,y+84-n),(x+74,y+96-n),(x+92,y+124-n),(x+82,y+180),(x+84,y+236),(x+70,y+268),(x,y+276),(x-70,y+268),(x-84,y+236),(x-82,y+180),(x-92,y+124-n),(x-74,y+96-n)])); blob(a,T,TK,38)
    [lengan(a,T,[(x+q*72,y+116-n),(x+q*88,y+130-n),(x+q*104,y+148-n)],24,TK,38) for q in (-1,1)]; line(a,[(x-126,y+140-n),(x-112,y+162-n),(x-94,y+172-n)],2,P2(TP[2])); kepalan(a,x-76,y+228,TS,12)
    leher(a,x,y,TS,24,86-n); [shape(a,[(x+q*2,y+104-n),(x+q*30,y+78-n),(x+q*44,y+92-n),(x+q*22,y+118-n)],P2(TP[2]),OL2) for q in (-1,1)]; line(a,[(x,y+106-n),(x,y+140-n)],1,P2(TK[0]))
    telinga(a,x,y,48,TS)
    for q in (-1,1): blob(a,ell(x+q*45,y-8,8,17),TH,7)
    raut(a,x,y,[(0,-48),(34,-42),(47,-8),(46,24),(36,47),(15,58)],TS)
    wajah(a,x,y,TS,P2(TH[2]),mood,look,kedip,tebal=3,my=7,jarak=19)
    for q in (-1,1): c=P2(TS[1] if q>0 else TS[0]); line(a,[(x+q*37,y+8),(x+q*42,y+5)],0,c); line(a,[(x+q*37,y+11),(x+q*42,y+12)],0,c)
    blob(a,pmask(a,closed([(x,y+25),(x+12,y+22),(x+26,y+29),(x+30,y+38),(x+16,y+36),(x,y+33),(x-16,y+36),(x-30,y+38),(x-26,y+29),(x-12,y+22)])),TH,7)
    blob(a,pmask(a,closed([(x-51,y-22),(x-46,y-50),(x-22,y-68),(x+22,y-68),(x+46,y-50),(x+51,y-22),(x,y-34)])),TP,24); [line(a,[(x+q*13,y-68),(x+q*20,y-50),(x+q*21,y-32)],0,P2(TP[0])) for q in (-1,1)]; disk(a,x,y-70,5,3,P2(TK[3]),ol=OL2)
    blob(a,pmask(a,closed([(x-56,y-20),(x-32,y-34),(x,y-38),(x+32,y-34),(x+56,y-20),(x+36,y-19),(x,y-25),(x-36,y-19)])),TK,8)
    if mood=='khas': px,py=x,y+46; blob(a,pmask(a,rr(px-6,py-5,px+17,py+8,5)),YK,6); disk(a,px+11,py+2,3,3,DK)
    else: px,py=x+2,y+164-n; blob(a,pmask(a,rr(px-12,py-6,px+13,py+9,6)),YK,7); disk(a,px+6,py+2,3.4,3.4,DK)
    line(a,[(x-27,y+92-n),(x-15,y+132-n),(px-5,py-6)] if mood!='khas' else [(x-27,y+92),(x-22,y+70),(px-4,py+6)],0,P2(CR)); mood!='khas' and line(a,[(x+27,y+92-n),(x+17,y+132-n),(px+4,py-6)],0,P2(CR))
    line(a,[(x+126,y+140-n),(x+112,y+162-n),(x+94,y+172-n)],2,P2(TP[2]))
    sx,sy=x+98,y+58; disk(a,sx,sy-21,4,5,(150,156,172),ol=OL2); disk(a,sx,sy,18,18,(196,202,216),ol=OL2); disk(a,sx,sy,13,13,(250,250,246)); line(a,[(sx,sy),(sx+6,sy-7)],1,(216,64,60)); disk(a,sx,sy,1.6,1.6,DK); kepalan(a,x+99,y+86,TS,13)
YK=R('9c6414','d89a24','f6c63c','ffe88c')
# ---------------------------------------------------------------- OMA WATI: lansia aktif
OS=R('8e5a48','b67c62','d8a284','eec2a2','fadcc0','fff0de'); OH=R('7c7890','a4a2b6','cccad8','eeeef4'); OK=R('3c2060','583088','7c4cb4','a47ad4','ceb0ec'); ON=R('1e5a66','2c8490','4cb4b8','94dcd6'); OP=R('2a2440','3e3658','5a5078','7c7298')
def oma(a,x=180,y=262,mood='biasa',look=(0,0),kedip=False,napas=0.):
    n=napas; [tub(a,[(x+q*26,y+236),(x+q*28,y+400)],31,OP) for q in (-1,1)]
    T=pmask(a,closed([(x-22,y+76-n),(x+22,y+76-n),(x+60,y+88-n),(x+80,y+124-n),(x+82,y+190),(x+76,y+238),(x+50,y+252),(x-50,y+252),(x-76,y+238),(x-82,y+190),(x-80,y+124-n),(x-60,y+88-n)])); blob(a,T,OK,40)
    line(a,[(x,y+100-n),(x,y+250)],1,P2(OK[0])); line(a,[(x-74,y+236),(x,y+247),(x+74,y+236)],2,P2(OK[1]))
    lengan(a,T,[(x-62,y+114-n),(x-94,y+168),(x-88,y+216)],20,OK,40); line(a,[(x-86,y+122-n),(x-114,y+168),(x-107,y+206)],1,P2(CR))
    lengan(a,T,[(x+62,y+116-n),(x+108,y+146),(x+98,y+78)],19,OK,40); line(a,[(x+86,y+120-n),(x+128,y+148),(x+116,y+84)],1,P2(CR)); halter(a,x+97,y+56,1.); kepalan(a,x+97,y+57,OS,11)
    H_=R('b8b4c8','d8d6e2','f0eef4','ffffff')
    for q in (-1,1): e=170 if q<0 else 152; blob(a,pmask(a,closed([(x+q*8,y+66-n),(x+q*26,y+72-n),(x+q*40,y+92-n),(x+q*42,y+e-n),(x+q*22,y+e-n),(x+q*21,y+104-n),(x+q*10,y+90-n)])),H_,9); [line(a,[(x+q*24,y+e-7-n-i*6),(x+q*40,y+e-7-n-i*6)],0,P2(OK[3])) for i in range(2)]
    leher(a,x,y,OS,17,80-n); telinga(a,x,y,47,OS); [disk(a,x+q*49,y+22,4,4,(255,250,238),ol=OL2) for q in (-1,1)]
    blob(a,ell(x,y-66,25,21),OH,16); [line(a,[(x-15+i*4,y-60-i*5),(x-2+i*4,y-72-i*3),(x+12+i*2,y-66-i*2)],0,P2(OH[1])) for i in range(2)]
    blob(a,pmask(a,closed([(x,y-54),(x+34,y-47),(x+51,y-20),(x+49,y+6),(x-49,y+6),(x-51,y-20),(x-34,y-47)])),OH,24)
    raut(a,x,y,[(0,-42),(32,-36),(46,-8),(48,22),(34,47),(14,56)],OS)
    blob(a,pmask(a,closed([(x-47,y-10),(x-40,y-40),(x,y-54),(x+40,y-40),(x+47,y-10),(x+30,y-28),(x+4,y-38),(x-26,y-28)])),OH,13); [line(a,[(x+u,y-48),(x+u*1.5+2,y-38),(x+u*1.9+3,y-30)],0,P2(OH[1])) for u in (-16,-6,8,17)]
    for q in (-1,1): tint(a,(np.hypot(XX-x-q*20,YY-y-2)<18)&(np.abs((XX-x-q*20)+(YY-y))<3.2),(255,255,255),.55)
    wajah(a,x,y,OS,P2(OH[0]),mood,look,kedip,rx=12,ry=13,jarak=20,tebal=1,pipi=(246,150,140),mulut='miring')
    for q in (-1,1):
        d=np.hypot(XX-x-q*20,YY-y-2); g=(d<20.4)&(d>=17.4); a[grow(g)&~g&(d>19)]=OL2; a[g]=(190,60,92); c=P2(OS[1] if q>0 else OS[0])
        line(a,[(x+q*40,y),(x+q*48,y-2)],1,(190,60,92)); line(a,[(x+q*21,y+30),(x+q*24,y+35),(x+q*22,y+41)],0,c); line(a,[(x+q*42,y+13),(x+q*46,y+15)],0,c)
    line(a,[(x-3,y),(x,y-2),(x+3,y)],1,(190,60,92))
    halter(a,x-88,y+222,1.); kepalan(a,x-88,y+222,OS,11)
def halter(a,x,y,s=1.,C=None):
    C=ON if C is None else C; tub(a,[(x-18*s,y),(x+18*s,y)],3*s,LOG); [blob(a,pmask(a,rr(x+q*22*s-7*s,y-13*s,x+q*22*s+7*s,y+13*s,4)),C,6) for q in (-1,1)]
# ---------------------------------------------------------------- MAYA: atlet angkat besi
MS=R('341a18','54301f'.replace('1f','24'),'764834','966246','b4805e','d6a884'); MH=R('140e18','241a28','382a3a','54424e'); MK=R('14161e','20242e','343a48','525a6c'); ML=(196,226,64); MB=R('4a2618','6c3a22','92542e','b87844')
def maya(a,x=180,y=250,mood='biasa',look=(0,0),kedip=False,napas=0.):
    n=napas; [tub(a,[(x+q*30,y+236),(x+q*36,y+400)],34,MK) for q in (-1,1)]; [line(a,[(x+q*62,y+250),(x+q*68,y+400)],1,ML) for q in (-1,1)]
    T=pmask(a,closed([(x-24,y+76-n),(x+24,y+76-n),(x+66,y+88-n),(x+80,y+112-n),(x+68,y+150-n),(x+52,y+200),(x+56,y+246),(x-56,y+246),(x-52,y+200),(x-68,y+150-n),(x-80,y+112-n),(x-66,y+88-n)])); blob(a,T,MS,30)
    for q in (-1,1):                                                       # dua lengan pamer otot
        tub(a,[(x+q*110,y+112-n*.5),(x+q*114,y+80),(x+q*104,y+44)],14,MS)
        u=pmask(a,closed([(x+q*56,y+92-n),(x+q*78,y+82-n),(x+q*96,y+84),(x+q*118,y+98),(x+q*122,y+116),(x+q*104,y+126),(x+q*82,y+126-n),(x+q*60,y+124-n)])); blob(a,u,MS,19); lebur(a,T,u,(x+q*62,y+106-n),30,MS,24)
        line(a,[(x+q*84,y+90),(x+q*98,y+89),(x+q*108,y+96)],1,P2(MS[1])); line(a,[(x+q*97,y+62),(x+q*124,y+65)],3,ML,OL2); kepalan(a,x+q*103,y+40,MS,14)
    m=pmask(a,closed([(x-34,y+94-n),(x-22,y+116-n),(x,y+124-n),(x+22,y+116-n),(x+34,y+94-n),(x+48,y+98-n),(x+58,y+140-n),(x+54,y+200),(x+56,y+240),(x-56,y+240),(x-54,y+200),(x-58,y+140-n),(x-48,y+98-n)])); blob(a,m,MK,28)
    line(a,[(x-35,y+94-n),(x-22,y+116-n),(x,y+124-n),(x+22,y+116-n),(x+35,y+94-n)],1,ML); [line(a,[(x+q*49,y+99-n),(x+q*58,y+140-n)],1,ML) for q in (-1,1)]
    blob(a,pmask(a,rr(x-57,y+206,x+57,y+238,7)),MB,9); blob(a,pmask(a,rr(x-14,y+208,x+14,y+236,4)),LOG,7); disk(a,x,y+222,6,8,P2(MB[1]),ol=OL2)
    leher(a,x,y,MS,21,82-n)
    telinga(a,x,y,47,MS); [disk(a,x+q*49,y+19,3,3,ML,ol=OL2) for q in (-1,1)]
    m=np.zeros((H,W),bool)
    for u,v,r in ((0,-84,26),(-22,-78,18),(22,-78,18),(-14,-98,16),(14,-98,16),(0,-62,20)): m|=ell(x+u,y+v,r,r)
    blob(a,m,MH,14); [line(a,[(x+u-4,y+v+2),(x+u,y+v-2),(x+u+4,y+v+1)],0,P2(MH[3])) for u,v in ((-24,-80),(-12,-98),(2,-104),(16,-94),(26,-78),(-4,-84),(10,-78),(-14,-72))]
    blob(a,pmask(a,closed([(x,y-56),(x+34,y-49),(x+50,y-20),(x+48,y+2),(x-48,y+2),(x-50,y-20),(x-34,y-49)])),MH,24)
    raut(a,x,y,[(0,-44),(33,-38),(46,-8),(44,22),(29,48),(10,57)],MS)
    blob(a,pmask(a,closed([(x-47,y-10),(x-40,y-42),(x,y-57),(x+40,y-42),(x+47,y-10),(x+32,y-30),(x,y-38),(x-32,y-30)])),MH,13)
    shape(a,[(x-50,y-24),(x-27,y-43),(x,y-49),(x+27,y-43),(x+50,y-24),(x+48,y-13),(x+26,y-32),(x,y-38),(x-26,y-32),(x-48,y-13)],ML,OL2)
    wajah(a,x,y,MS,P2(MH[0]),mood,look,kedip,tebal=2,pipi=(176,84,66),lentik=True,mulut='miring')
# ---------------------------------------------------------------- GILANG: anak kos mager
GS=R('8a5a50','b48270','d8aa90','f0cab0','fce2cc','fff2e4'); GH=R('1c1a2c','2c2a42','444260','62607e'); GK=R('3e465a','5a647c','7c88a0','a2aec2','ccd4e0'); GA=(92,190,240)
def gilang(a,x=180,y=228,mood='biasa',look=(0,0),kedip=False,napas=0.):
    n=napas; [tub(a,[(x+q*22,y+256),(x+q*24,y+420)],25,TC) for q in (-1,1)]
    blob(a,pmask(a,closed([(x-34,y+66),(x+34,y+66),(x+50,y+92),(x+30,y+112),(x-30,y+112),(x-50,y+92)])),GK,18)
    T=pmask(a,closed([(x-24,y+92-n),(x+24,y+92-n),(x+52,y+106-n),(x+64,y+138-n),(x+60,y+200),(x+62,y+262),(x+40,y+272),(x-40,y+272),(x-62,y+262),(x-60,y+200),(x-64,y+138-n),(x-52,y+106-n)])); blob(a,T,GK,32)
    line(a,[(x-60,y+256),(x,y+265),(x+60,y+256)],2,P2(GK[1])); shape(a,[(x-30,y+218),(x+30,y+218),(x+42,y+252),(x-42,y+252)],P2(GK[2]),P2(GK[0]))
    for q in (-1,1): lengan(a,T,[(x+q*46,y+122-n),(x+q*72,y+186),(x+q*24,y+190)],17,GK,32,1.5)
    leher(a,x,y,GS,14,92-n); line(a,[(x-26,y+88-n),(x-14,y+106-n),(x,y+111-n),(x+14,y+106-n),(x+26,y+88-n)],3,P2(GK[3]),OL2)
    [line(a,[(x+q*12,y+110-n),(x+q*14,y+(150 if q<0 else 142)-n)],1,P2(CR)) for q in (-1,1)]
    for q in (-1,1): blob(a,pmask(a,rr(x+q*37-9,y+80-n,x+q*37+9,y+112-n,7)),GP,8); line(a,[(x+q*37,y+86-n),(x+q*37,y+106-n)],1,GA)
    telinga(a,x,y,41,GS)
    blob(a,pmask(a,closed([(x,y-62),(x+30,y-56),(x+47,y-28),(x+44,y+8),(x-44,y+8),(x-47,y-28),(x-30,y-56)])),GH,24)
    raut(a,x,y,[(0,-46),(28,-40),(40,-10),(39,22),(26,50),(9,61)],GS,34)
    for q in (-1,1): tint(a,(np.maximum(abs(XX-x-q*18),abs(YY-y-2))<14)&(np.abs((XX-x-q*18)+(YY-y))<3),(255,255,255),.55)
    wajah(a,x,y,GS,P2(GH[0]),mood,look,kedip,rx=12,ry=13,jarak=18,tebal=2,pipi=None,kelopak=.5 if mood=='khas' else .24 if mood=='biasa' else 0.,mulut='datar',my=3)
    for q in (-1,1): line(a,[(x+q*18-9,y+21),(x+q*18,y+24),(x+q*18+9,y+21)],0,P2(GS[1]))
    h=pmask(a,closed([(x-44,y-4),(x-48,y-34),(x-30,y-62),(x+4,y-70),(x+36,y-56),(x+48,y-28),(x+44,y-2),(x+37,y-22),(x+26,y-30),(x+18,y-16),(x+6,y-32),(x-6,y-14),(x-17,y-32),(x-28,y-15),(x-37,y-26)])); blob(a,h,GH,14)
    tub(a,[(x+8,y-66),(x+16,y-80),(x+26,y-80)],3,GH); [line(a,[(x+u,y-58),(x+u*1.4,y-46),(x+u*1.6+2,y-34)],0,P2(GH[3])) for u in (-18,-5,10,22)]
    for q in (-1,1):
        o=pmask(a,rr(x+q*18-17,y-14,x+q*18+17,y+18,6)); i=pmask(a,rr(x+q*18-14.5,y-11.5,x+q*18+14.5,y+15.5,5)); a[o&~i]=(36,40,62); line(a,[(x+q*35,y-3),(x+q*42,y-5)],1,(36,40,62))
    px,py=x,y+176                                                          # dua tangan pegang ponsel
    tint(a,(np.hypot(XX-px,(YY-py+18)*1.1)<52)&(YY<py+6),GA,.16)
    blob(a,pmask(a,rr(px-17,py-27,px+17,py+26,5)),GP,7); disk(a,px+9,py-19,3.6,3.6,(120,130,160),ol=DK); [blob(a,pmask(a,closed([(px+q*30,py+22),(px+q*30,py+2),(px+q*18,py-4),(px+q*10,py+4),(px+q*12,py+20)])),GS,9,amb=.06) for q in (-1,1)]
    [line(a,[(px+q*11,py+4+i*6),(px+q*22,py+3+i*6)],0,P2(GS[1])) for q in (-1,1) for i in range(3)]
GP=R('16182a','242840','383e5c','565e80')
# ---------------------------------------------------------------- KIKI: bocah SD
KS=R('74402c','9c5c3c','c68054','e2a272','f4c294','ffdfb8'); KH=R('26121a','402028','603640','84525a'); KM=R('7c1426','ac2234','d83c44','f06c64','ffa896')
def kiki(a,x=180,y=290,mood='biasa',look=(0,0),kedip=False,napas=0.):
    n=napas
    for q in (-1,1):
        tub(a,[(x+q*17,y+176),(x+q*19,y+238)],10,KS); line(a,[(x+q*19,y+224),(x+q*19,y+240)],9,P2(TP[2]),OL2); line(a,[(x+q*19-8,y+226),(x+q*19+8,y+226)],0,P2(KM[2]))
        blob(a,pmask(a,closed([(x+q*8,y+256),(x+q*9,y+242),(x+q*26,y+240),(x+q*42,y+248),(x+q*44,y+257)])),KM,8); line(a,[(x+q*8,y+257),(x+q*44,y+257)],1,P2(TP[2]))
    blob(a,pmask(a,[(x-34,y+142),(x+34,y+142),(x+38,y+190),(x+5,y+192),(x,y+176),(x-5,y+192),(x-38,y+190)]),KM,14); [line(a,[(x+q*33,y+146),(x+q*36,y+188)],1,P2(TP[2])) for q in (-1,1)]
    disk(a,x+19,y+206,6,4,(250,214,170)); 
    tub(a,[(x-34,y+82-n),(x-58,y+116),(x-50,y+148)],9,KS)
    blob(a,pmask(a,closed([(x-18,y+66-n),(x+18,y+66-n),(x+38,y+76-n),(x+37,y+110),(x+39,y+152),(x,y+158),(x-39,y+152),(x-37,y+110),(x-38,y+76-n)])),TP,22)
    tub(a,[(x-34,y+80-n),(x-50,y+98-n)],13,KM); kepalan(a,x-50,y+150,KS,9)
    leher(a,x,y,KS,13,66-n); line(a,[(x-19,y+66-n),(x,y+77-n),(x+19,y+66-n)],2,P2(KM[2]),OL2)
    for q in (-1,1): tub(a,[(x+q*42,y-40),(x+q*66,y-56-n),(x+q*82,y-34),(x+q*78,y-6+n)],11,KH); line(a,[(x+q*68,y-52),(x+q*80,y-38)],0,P2(KH[3])); disk(a,x+q*49,y-45,8,8,P2(KM[2]),ol=OL2); disk(a,x+q*49+2,y-48,2.4,2.4,P2(KM[4]))
    telinga(a,x,y,48,KS)
    blob(a,pmask(a,closed([(x,y-58),(x+36,y-51),(x+52,y-22),(x+50,y+4),(x-50,y+4),(x-52,y-22),(x-36,y-51)])),KH,24)
    raut(a,x,y,[(0,-44),(34,-38),(48,-8),(49,20),(36,45),(14,54)],KS)
    blob(a,pmask(a,closed([(x-48,y-8),(x-46,y-38),(x-22,y-57),(x+22,y-57),(x+46,y-38),(x+48,y-8),(x+40,y-20),(x+24,y-22),(x+12,y-19),(x,y-23),(x-12,y-19),(x-24,y-22),(x-40,y-20)])),KH,14); line(a,[(x,y-57),(x+1,y-42)],0,P2(KH[0])); [line(a,[(x+u,y-50),(x+u*1.2,y-36),(x+u*1.3,y-26)],0,P2(KH[3])) for u in (-26,-13,12,25)]
    wajah(a,x,y,KS,P2(KH[0]),mood,look,kedip,rx=15,ry=16,jarak=21,tebal=1,pipi=(240,128,104),lentik=True,mulut='ompong',sebelah=True)
    blob(a,pmask(a,rot((x+37,y+34),-.5)([(-10,-4),(10,-4),(10,4),(-10,4)])),R('d8a070','f0c490','ffe0b4'),5); [disk(a,x+37+u,y+34+v,.6,.6,(180,120,84)) for u,v in ((-2,0),(1,-2),(2,1))]
    bx,by=x+62,y+128; m=ell(bx,by,26,26); blob(a,m,TP,22)                       # bola
    for u,v,r in ((0,0,8),(-19,-12,7),(17,-15,7),(-14,18,7),(17,14,7),(0,-25,6)): q=ell(bx+u,by+v,r,r)&m; a[q]=(44,40,62)
    tub(a,[(x+34,y+82-n),(x+66,y+92),(x+86,y+118),(x+76,y+144)],9,KS); tub(a,[(x+34,y+80-n),(x+54,y+88-n)],13,KM); kepalan(a,x+72,y+148,KS,9)
TIM={'tono':tono,'oma':oma,'maya':maya,'gilang':gilang,'kiki':kiki}
# ---------------------------------------------------------------- latar sederhana buat lembar karakter
def grad(cols,y0=100.,y1=520.):
    a=np.zeros((H,W,3),np.uint8); L=R(*cols); a[:]=L[np.clip(np.round((YY-y0)/(y1-y0)*(len(L)-1)+bayer(XX,YY)*.9),0,len(L)-1).astype(int)]; return a
def latar(k):
    if k=='tono':                                                            # lapangan sekolah
        a=grad(('8cccd8','a8dcdc','c8ece0','e4f6e6')); a[YY>430]=(206,120,84); a[(YY>430)&(YY<434)]=(246,236,214)
        blob(a,pmask(a,[(0,330),(360,330),(360,430),(0,430)]),R('c89a78','dcb490','eccaa8'),6); [a.__setitem__((slice(352,392),slice(x0,x0+34)),(120,164,176)) for x0 in range(14,350,56)]; a[322:332]=(168,84,68); return a
    if k=='oma':                                                             # taman pagi
        a=grad(('fbd0a4','fde0b8','fdeccc','f4f0d4')); disk(a,300,170,34,34,(255,250,226)); [a.__setitem__(ell(u,440,70,h),(158,198,150)) for u,h in ((20,110),(130,80),(240,100),(340,120))]; [a.__setitem__(ell(u,470,60,h),(116,170,126)) for u,h in ((70,70),(190,56),(310,74))]; a[YY>452]=(140,190,124); return a
    if k=='maya':                                                            # gym
        a=grad(('3a3450','443c5c','50466a','5a4e74')); [a.__setitem__((slice(0,470),slice(u,u+2)),(50,44,70)) for u in range(30,360,60)]
        for y0 in (250,330,410):
            a[y0+22:y0+28]=(94,84,120)
            for u in range(6,360,44): blob(a,pmask(a,rr(u,y0,u+12,y0+22,3)),R('2a2640','363050','443c60'),5,ol=None); blob(a,pmask(a,rr(u+20,y0,u+32,y0+22,3)),R('2a2640','363050','443c60'),5,ol=None); a[y0+9:y0+13,u+12:u+20]=(80,72,104)
        a[YY>470]=(44,38,58); return a
    if k=='gilang':                                                          # kamar malam
        a=grad(('1e2444','262e54','303a64','3a4672')); blob(a,pmask(a,rr(28,150,128,260,5)),R('12162c','1a2040','222a50'),6); a[158:252,36:120]=(44,56,104); disk(a,96,184,13,13,(250,240,206)); disk(a,102,180,11,11,(44,56,104)); a[158:252,76:79]=(18,22,44)
        blob(a,pmask(a,rr(250,210,350,290,5)),R('10142a','181c38'),5); a[217:283,257:350]=(64,140,190); [a.__setitem__((slice(y0,y0+4),slice(266,266+w)),(150,210,236)) for y0,w in ((228,60),(240,44),(252,70),(264,36))]; a[YY>440]=(60,42,56); a[438:442]=(104,74,84); return a
    a=grad(('78c4ea','98d6f0','bce8f4','def6f4'))                            # halaman bermain
    for u,v in ((70,190),(290,226)): [disk(a,u+d,v+e,r,r*.7,(255,255,252)) for d,e,r in ((0,0,20),(-18,6,14),(18,6,15))]
    [a.__setitem__(ell(u,440,60,h),(130,196,140)) for u,h in ((10,70),(110,50),(230,62),(340,80))]; a[YY>440]=(150,206,118); a[(YY>440)&(bayer(XX,YY)>.36)]=(132,190,104); return a
