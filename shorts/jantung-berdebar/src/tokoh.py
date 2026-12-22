"""Tokoh dan tempat episode 7: Dinda di balok start, stadion sore, tubuh tembus pandang, jantung anatomis, lintasan dari atas, papan skor LED."""
import os, sys, math
from functools import lru_cache
HERE=os.path.dirname(os.path.abspath(__file__))
for p in ('kram-olahraga','nyeri-perut-samping'): sys.path.insert(0,os.path.join(HERE,'..','..',p,'src'))
sys.path.insert(0,os.path.join(HERE,'..','..','merek'))
from bentuk import *
from PIL import Image, ImageDraw
import merek
YY,XX=np.mgrid[0:H,0:W]; DK=(34,22,48); OL2=(48,24,52); CR=(250,246,232)
SKIN=R('8a4c3a','b06c4c','d49464','eeb684','fad0a0','ffe6c4'); HR=R('1a1226','2a2036','40324e','5e4c6c')
JR=R('1c2c78','2844a4','3e66cc','6c94e6','a8c4f6'); CEL=R('16142c','262344','3a365e','56507c'); SPT=R('b04a1c','e07428','fca048','ffd088'); LOG=R('4a4862','6c6a88','9694b0','c4c2d6','eeecf6')
YL=(255,210,84)
rgb=lambda c: tuple(int(v) for v in c)
def ell(x,y,rx,ry): return ((XX-x)/rx)**2+((YY-y)/ry)**2<=1
def tub(a,pts,r,ramp,ol=OL2):
    t=np.zeros((*a.shape[:2],3),np.uint8); stroke(t,spline(pts) if len(pts)>2 else np.linspace(pts[0],pts[1],max(int(np.hypot(*np.subtract(pts[1],pts[0]))*1.7),2)),r,(255,)*3); blob(a,t.any(2),ramp,r+1,ol=ol)
def ik2(p,q,l1,l2,s=1):
    d=np.subtract(q,p); D=max(min(float(np.hypot(*d)),l1+l2-.5),1.); u=d/max(np.hypot(*d),1e-6); c=(l1*l1-l2*l2+D*D)/(2*D); h=math.sqrt(max(l1*l1-c*c,0)); return tuple(np.array(p)+u*c+np.array([u[1],-u[0]])*h*s)
def rot(o,an,k=1.):
    c,s=math.cos(an)*k,math.sin(an)*k; return lambda p:[(o[0]+x*c-y*s,o[1]+x*s+y*c) for x,y in p]
def rr(x0,y0,x1,y1,r): return [(cx+r*math.cos(q),cy+r*math.sin(q)) for cx,cy,q0 in ((x1-r,y1-r,0),(x0+r,y1-r,1),(x0+r,y0+r,2),(x1-r,y0+r,3)) for q in np.linspace(q0*math.pi/2,(q0+1)*math.pi/2,5)]
def huruf(a,x,y,s,size,col,sh=None):
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); d.fontmode='1'; f=merek.font(size); d.text((int(x-f.getlength(s)/2),int(y-size/2)),s,fill=255,font=f); m=np.asarray(im)>0
    if sh is not None: a[np.roll(m,(max(size//8,1),max(size//8,1)),(0,1))&~m]=sh
    a[m]=col
def kam(img,s,c,to=(180,300)):
    """kamera: titik c tampil di titik `to` dengan pembesaran s"""
    ix=np.clip(np.floor(c[0]+(np.arange(W)+.5-to[0])/s),0,W-1).astype(int); iy=np.clip(np.floor(c[1]+(np.arange(H)+.5-to[1])/s),0,H-1).astype(int); return img[iy[:,None],ix[None,:]]
def degup(ph):
    """bentuk satu detak 'dug-dug': 0..1 dari fase"""
    p=ph%1; return math.exp(-((p-.06)/.07)**2)+.62*math.exp(-((p-.34)/.08)**2)
# ---------------------------------------------------------------- stadion sore
GY=430; SKY=R('54609c','7e70a8','b080aa','de8e98','f8a884','ffc886','ffe4a4')
@lru_cache(None)
def stadion():
    a=np.zeros((H,W,3),np.uint8); lv=np.clip(np.round(YY/300*6+bayer(XX,YY)*.9),0,6).astype(int); a[:]=SKY[lv]
    disk(a,292,214,46,46,(255,224,160),al=.35); disk(a,292,214,33,33,(255,238,184))
    for x,y,w in ((60,168,46),(96,178,34),(214,150,40),(150,226,52),(20,232,36)): m=ell(x,y,w,4)|ell(x+w*.3,y-4,w*.5,4); a[m]=(255,206,170)
    # tribun jauh, atap, dan tiang lampu
    for x in (30,330):
        a[190:300,x-2:x+3]=(96,62,102); m=(np.abs(XX-x)<20)&(YY>168)&(YY<192); a[m]=(86,54,96); g=m&(np.mod(XX-x+20,8)>2)&(np.mod(YY-168,8)>2); a[g]=(255,240,196)
    m=(YY>282-10*np.cos((XX-180)/115.))&(YY<340); a[m]=(120,72,108); r=np.random.RandomState(4)
    for j,y in enumerate(range(286,338,7)):
        a[y:y+1]=(98,58,96)
        for x in range((j%2)*3,W,6):
            if a[y+3,x,0]==120 and r.rand()<.72: c=((226,160,150),(200,124,140),(250,206,160),(160,110,150))[r.randint(4)]; a[y+2:y+5,x:x+3]=c
    at=(YY>262-10*np.cos((XX-180)/115.))&(YY<=274-10*np.cos((XX-180)/115.)); a[at]=(74,46,86)
    for x in range(12,W,56): a[272:286,x:x+2]=(74,46,86)
    # pagar iklan, rumput, lintasan
    a[338:352]=(64,58,120); a[338:340]=(104,98,170); g=R('3a7a4c','4e9656','74b464'); m=(YY>=352)&(YY<380); a[m]=g[np.clip(np.round((YY-352)/28*1.6+.3+bayer(XX,YY)*.8),0,2).astype(int)][m]
    T=R('8e3636','ac4640','c65a4a','d8705a'); m=YY>=380; a[m]=T[np.clip(np.round(2.6-(YY-380)/70.+bayer(XX,YY)*.9),0,3).astype(int)][m]
    for y,h in ((380,2),(396,2)): a[y:y+h]=(250,232,214)
    s=pmask(a,[(246,398),(253,398),(262,456),(252,456)]); a[s]=(255,246,232); a[(YY>=456)&(YY<459)]=(250,232,214)
    D=R('742c38','5a2234','44192e','321228'); m=YY>=459; a[m]=D[np.clip(np.round((YY-459)/60.+bayer(XX,YY)*.8),0,3).astype(int)][m]
    for i in range(120): x,y=r.randint(0,W),r.randint(400,454); a[y,x:x+2]=(222,128,104) if i%2 else (140,58,58)
    return a
# ---------------------------------------------------------------- jantung (tampak depan, bentuk anatomis)
MRH=R('6a1026','96182e','c22c38','e2504a','f88268','ffbca0'); BRU=R('28346e','3c539c','5a7cc4','8eaee4'); MER=R('8a1430','bc2438','e24644','ff7e68'); LEM=(250,200,120)
def jantung(a,x,y,s=1.,an=0.,b=0.,ol=OL2):
    k=s*(1+.085*b); Q=rot((x,y),an,k); V=rot((x,y),an,s*(1+.03*b)); P=lambda u,v: Q([(u,v)])[0]
    T=lambda pts,r,rp: tub(a,V(pts),max(r*s*(1+.05*b),1.2),rp,ol)
    T([(-25,20),(-25,64)],7,BRU); T([(38,-52),(41,-20),(40,18)],7,MER)                     # vena bawah, aorta turun (di belakang)
    for p,q in (((5,-66),(1,-90)),((17,-71),(17,-94)),((28,-68),(33,-90))): T([p,q],4,MER)
    T([(-2,-20),(-6,-46),(6,-66),(24,-68),(37,-54),(39,-36)],10,MER)                       # lengkung aorta
    T([(-27,-14),(-28,-50),(-27,-86)],8,BRU)                                               # vena atas
    T([(30,-44),(50,-48)],7,BRU); T([(10,-14),(18,-34),(30,-44)],10,BRU)                   # arteri paru
    blob(a,ell(*P(-30,-6),17*k,23*k),MRH,16*k,ol=ol)
    blob(a,pmask(a,closed(Q([(-32,-16),(-41,8),(-32,32),(-6,50),(20,65),(35,55),(46,28),(45,-4),(28,-22),(0,-27)]),max(.6*s,.4))),MRH,26*k,ol=ol,amb=.04)
    blob(a,ell(*P(36,-17),13*k,10*k),MRH,9*k,ol=ol)
    if s>.5:
        for w,c in ((2.2*s,LEM),(.9*s,(190,30,48))):
            line(a,Q([(10,-22),(16,0),(20,24),(24,50)]),w,c)
            for p in ([(15,-4),(28,8),(36,22)],[(19,18),(8,28),(2,38)],[(21,32),(30,40)]): line(a,Q(p),w*.7,c)
        line(a,Q([(-22,-20),(-20,4),(-10,28)]),1.6*s,LEM); line(a,Q([(-22,-20),(-20,4),(-10,28)]),.6*s,(64,84,160))
def rusuk(a,x,y,s,an,m,col,al=.8):
    """tulang dada dan rusuk di belakang jantung, hanya di dalam mask m"""
    t=np.zeros_like(a); Q=rot((x,y),an,s)
    for i in range(-3,5):
        for q in (-1,1): line(t,Q([(q*8,i*27-14),(q*46,i*27-26),(q*84,i*27-8),(q*100,i*27+22)]),4.2*s,(255,)*3)
    line(t,Q([(0,-110),(0,60)]),7*s,(255,)*3); tint(a,t.any(2)&m,col,al)
def lensa(a,x,y,r,an,ph):
    """lingkaran rontgen: di dalamnya rusuk dan jantung yang berdetak"""
    b=degup(ph); s=r/84.; m=ell(x,y,r,r)
    for i in range(2):
        q=(ph+i*.5)%1; R0=r*(1.02+.55*q); d=np.hypot(XX-x,YY-y); g=np.abs(d-R0)<(1+r*.022)*(1-q)+.5; tint(a,g,(255,236,214),.75*(1-q))
    disk(a,x,y,r+max(r*.05,2),r+max(r*.05,2),CR,ol=OL2); lv=np.clip(np.round(3-np.hypot(XX-x,YY-y)/r*3.2+bayer(XX,YY)*.8),0,3).astype(int); a[m]=R('0c2436','12364a','1c4c5e','2c6872')[lv][m]
    rusuk(a,x,y,s,an,m,(120,190,196),.42); jantung(a,x-3*s,y+8*s,s,an,b)
    tint(a,m&(np.abs((XX-x)*.6+(YY-y)*.8+r*.62)<r*.07),(220,250,250),.28)
# ---------------------------------------------------------------- Dinda, tampak samping di balok start
def kepala(a,Q,mata='tegang',mulut='rapat',ek=0.,look=(0,0)):
    P=lambda x,y: Q([(x,y)])[0]
    tub(a,Q([(-22,-12),(-40,-14+ek*.4),(-54,0+ek),(-60,18+ek*1.6)]),7,HR); disk(a,*P(-25,-12),5,5,YL,ol=OL2)          # kucir
    blob(a,pmask(a,closed(Q([(0,-31),(20,-26),(28,-10),(-6,6),(-22,22),(-31,6),(-29,-14),(-18,-27)]))),HR,18)
    blob(a,pmask(a,closed(Q([(4,-24),(22,-20),(29,-4),(29,10),(22,24),(8,31),(-8,25),(-17,10),(-16,-8),(-8,-21)]))),SKIN,24,amb=.12)
    disk(a,*P(-17,7),6,8,rgb(SKIN[2]),ol=OL2); disk(a,*P(-17,8),2.6,4,rgb(SKIN[1]))
    blob(a,pmask(a,closed(Q([(-20,-8),(-14,-26),(4,-31),(22,-24),(27,-12),(14,-18),(2,-17),(-8,-6),(-14,2)]))),HR,9)
    shape(a,Q([(-27,-14),(0,-23),(26,-18),(28,-11),(0,-16),(-26,-6)]),YL,OL2); line(a,Q([(-24,-12),(0,-20),(25,-15)]),0,(255,240,180))
    for i,(ex,w) in enumerate(((3,9),(20,8))):
        e=P(ex,1); disk(a,*e,w,10,(255,253,248),ol=DK); disk(a,e[0]+1.5+look[0]*3,e[1]+1+look[1]*3,w*.42,4.6,DK); a[int(e[1]+look[1]*3)-1,int(e[0]+look[0]*3)+2]=(255,255,255)
        line(a,Q([(ex-7,-10+(i==0)*0),(ex,-12+(3 if i else 0)-1),(ex+7,-8 if i==0 else -10)]) if mata=='tegang' else Q([(ex-6,-11),(ex,-13),(ex+6,-11)]),1,rgb(HR[0]))
    disk(a,*P(4,14),4.5,2.6,(240,140,118)); disk(a,*P(24,13),3.4,2.4,(240,140,118)); line(a,Q([(14,8),(17,13),(13,14)]),0,rgb(SKIN[1]))
    if mulut=='rapat': line(a,Q([(8,21),(13,19),(19,21)]),1,DK)
    else: line(a,Q([(7,18),(13,22),(20,18)]),1,DK)
def sepatu(a,x,y,an,far=False):
    """titik (x,y) = pergelangan; ujung kaki ke arah an"""
    Q=rot((x,y),an); c=lambda r: (r*.74).astype(np.uint8) if far else r
    shape(a,Q([(-13,10),(30,10),(31,15),(-13,15)]),(220,214,228) if far else (255,250,240),OL2); blob(a,pmask(a,closed(Q([(-10,-5),(4,-6),(13,0),(27,4),(31,10),(-12,11)]))),c(SPT),9); line(a,Q([(6,-1),(9,4)]),0,CR); line(a,Q([(11,1),(14,6)]),0,CR)
def balok(a):
    shape(a,[(54,426),(176,426),(176,432),(54,432)],rgb(LOG[1]),OL2); line(a,[(56,427),(174,427)],0,rgb(LOG[4]))
    for x in (62,132): blob(a,pmask(a,[(x-12,428),(x-2,398),(x+6,398),(x+20,428)]),LOG,9); shape(a,[(x-1,397),(x+6,396),(x+21,427),(x+14,428)],(60,56,84),OL2)
DADA=lambda k: (lerp(198,205,k),lerp(355,338,k))
def dinda(a,k=1.,ph=0.,mata='tegang',mulut='rapat',napas=0.,look=(0,0)):
    """k 0 = 'bersedia' (lutut di tanah), 1 = 'siap' (pinggul naik)"""
    b=degup(ph); S_=(lerp(230,240,k),lerp(352,346,k)-napas-b*.8); P_=(lerp(142,150,k),lerp(364,330,k)-napas*.6); FC=(CEL*.8).astype(np.uint8)
    for x0,x1 in ((60,280),): tint(a,ell(168,433,116,7),(70,24,44),.45)
    balok(a)
    # jauh: tangan dan kaki depan
    hd=(256,424); tub(a,[(S_[0]+4,S_[1]),ik2((S_[0]+4,S_[1]),hd,40,40,-1),hd],7,(JR*.72).astype(np.uint8)); disk(a,hd[0]+2,hd[1]+2,7,4,rgb(SKIN[2]),ol=OL2)
    an=(147,402); tub(a,[P_,ik2(P_,an,50,46,1),an],10,FC); sepatu(a,an[0],an[1],1.05,True)
    # badan
    d=np.subtract(S_,P_); L=np.hypot(*d); u=d/L; n=np.array([u[1],-u[0]]); B=lambda f,w: tuple(np.array(P_)+u*L*f+n*w)
    bt=pmask(a,closed([B(-.14,4),B(-.02,22),B(.3,25),B(.62,27+b),B(.92,24),B(1.12,10),B(1.1,-10),B(.9,-22),B(.62,-24-b),B(.3,-18),B(0,-18),B(-.12,-10)])); blob(a,bt,JR,22)
    hp=((XX-P_[0])*u[0]+(YY-P_[1])*u[1]<L*.10)&bt; a[hp]=CEL[np.clip((lum_(a,hp)*3).astype(int),0,3)]; line(a,[B(.12,-14),B(.5,-19),B(.9,-17)],1.4,YL)
    # dekat: kaki belakang
    an=(78,401); kn=(lerp(112,112,k),lerp(419,386,k)); tub(a,[P_,kn,an],11,CEL); sepatu(a,an[0],an[1],1.05)
    hc=(lerp(268,276,k),lerp(340,334,k)-napas-b*.8); tub(a,[(S_[0]-2,S_[1]-6),(hc[0]-10,hc[1]+10)],12,SKIN); line(a,[(S_[0]+3,S_[1]-19),(S_[0]+9,S_[1]-6),(S_[0]+7,S_[1]+8)],2,YL,OL2); kepala(a,rot(hc,.22),mata,mulut,b*4-2,look)
    hd=(238,427); tub(a,[S_,ik2(S_,hd,40,40,-1),hd],8,JR); disk(a,hd[0]+3,hd[1]+1,8,4.4,rgb(SKIN[3]),ol=OL2)
    for i in range(3): line(a,[(hd[0]+3+i*3,hd[1]-1),(hd[0]+4+i*3,hd[1]+4)],0,rgb(SKIN[1]))
def lum_(a,m): return a[m].astype(float).mean(1)/215.
# ---------------------------------------------------------------- tubuh tembus pandang (tampak depan)
CX=184; JX,JY=196,352                                                   # letak jantung
XR=R('0a1c2e','0e2a3e','143a4e','1e5062','2e6c78')
OTK=R('a04a78','cc6c90','ee98a8','ffc6c0','ffe4d8')
def _badan():
    p=[(0,-1)]; k=[(20,268),(24,284),(52,296),(82,306),(98,326),(106,372),(110,430),(114,500),(92,500),(86,430),(80,380),(74,352),(66,400),(60,440),(66,500)]
    return [(CX+x,y) for x,y in k]+[(CX-x,y) for x,y in reversed(k)]
SPN=[(CX,250),(CX,300),(CX,360),(CX,420),(CX,470)]
@lru_cache(None)
def dasar_tubuh():
    a=np.zeros((H,W,3),np.uint8); a[:]=XR[np.clip(np.round(1.1-np.hypot((XX-CX)/260.,(YY-330)/330.)*1.4+bayer(XX,YY)*.7),0,1).astype(int)]
    for x in range(0,W,30): a[:,x]=(16,46,64)
    for y in range(20,H,30): a[y,:]=(16,46,64)
    m=pmask(a,_badan())|ell(CX,212,46,56)|(((np.abs(XX-CX)<20)&(YY>250)&(YY<290))); fade=np.clip((520-YY)/70.,0,1)
    e=edt(m); lv=np.clip(np.round(3.3-e/16.+bayer(XX,YY)*.8),2,4).astype(int); mm=m&(fade+bayer(XX,YY)*.9>.5); a[mm]=XR[lv][mm]; g=(grow(grow(m))&~m)&(fade+bayer(XX,YY)*.9>.5); a[g]=(126,214,214)
    t=np.zeros_like(a)                                                    # rusuk, tulang belakang, bahu, panggul
    for i in range(7):
        w=44+i*3.4-max(0,i-4)*6; y=306+i*17
        for q in (-1,1): line(t,[(CX+q*5,y-4),(CX+q*w*.6,y-7),(CX+q*w,y+7),(CX+q*w*.8,y+20)],2.2,(255,)*3)
    for y in range(262,476,11): shape(t,[(CX-6,y),(CX+6,y),(CX+6,y+7),(CX-6,y+7)],(255,)*3)
    for q in (-1,1): line(t,[(CX+q*8,296),(CX+q*46,292),(CX+q*80,302)],3,(255,)*3); line(t,[(CX+q*92,322),(CX+q*98,400),(CX+q*100,470)],4,(255,)*3); line(t,[(CX+q*8,478),(CX+q*40,452),(CX+q*58,470)],5,(255,)*3)
    tint(a,t.any(2)&mm,(150,214,214),.34)
    s=(ell(CX,204,42,46)&~ell(CX,204,37,41)); tint(a,s,(190,236,232),.5)    # tengkorak
    for q in (-1,1): disk(a,CX+q*15,232,8,6,(12,34,50),al=.8)
    tint(a,ell(CX,252,20,9),(190,236,232),.28); disk(a,CX-46,220,6,11,rgb(XR[4]),ol=(126,214,214)); disk(a,CX+46,220,6,11,rgb(XR[4]),ol=(126,214,214))
    for q in (-1,1):                                                      # ginjal
        gx,gy=CX+q*34,424; blob(a,pmask(a,closed([(gx+q*10,gy-20),(gx+q*16,gy),(gx+q*9,gy+21),(gx-q*6,gy+18),(gx-q*3,gy),(gx-q*8,gy-17)])),R('5a2434','863a42','b05a50','d48068'),10,ol=(14,30,46))
    return a
GJL=lambda q: (CX+q*31,399)
VENA=[(CX-20,399),(CX-9,396),(CX-8,386),(CX-10,372),(CX-4,366)]             # anak ginjal -> vena besar -> serambi kanan
def otak(a,x,y,s,nyala):
    m=np.zeros((H,W),bool)
    for u,v,r in ((-19,-6,14),(-9,-17,14),(9,-17,14),(19,-6,14),(-14,8,13),(14,8,13),(0,-4,18)): m|=ell(x+u*s,y+v*s,r*s,r*s)
    if nyala>0: tint(a,ell(x,y-3,44*s+3*nyala,40*s+3*nyala),(255,190,170),.30*nyala)
    blob(a,m,OTK,15*s,ol=(60,20,60),amb=.10*nyala); blob(a,ell(x,y+21*s,9*s,5*s),OTK,5,ol=(60,20,60))
    for q in ([(0,-31),(1,-18),(-1,-2),(0,12)],[(-26,-12),(-17,-17),(-11,-10)],[(26,-12),(17,-17),(11,-10)],[(-30,3),(-20,1),(-14,7)],[(30,3),(20,1),(14,7)],[(-10,-26),(-6,-18)],[(10,-26),(6,-18)]): line(a,[(x+u*s,y+v*s) for u,v in q],0,rgb(OTK[0]))
def pulsa(a,pts,us,col,r=2.6):
    xy=spline(pts)
    for u in us:
        if 0<=u<=1: p=xy[int(u*(len(xy)-1))]; disk(a,p[0],p[1],r+2.4,r+2.4,col,al=.35); disk(a,p[0],p[1],r,r,col)
def adrenal(a,q,k):
    x,y=GJL(q)
    if k>0: disk(a,x,y,13+3*k,10+3*k,YL,al=.28*k)
    blob(a,pmask(a,closed([(x-13,y+6),(x-7,y-3),(x,y-9-2*k),(x+7,y-3),(x+13,y+6),(x,y+3)])),R('b8782c','e8a838','ffd468','fff0ac'),6,ol=(60,34,40),amb=.1*k)
# ---------------------------------------------------------------- layar dada besar + garis EKG
@lru_cache(None)
def dasar_dada():
    a=np.zeros((H,W,3),np.uint8); a[:]=XR[np.clip(np.round(2.6-np.hypot((XX-180)/150.,(YY-290)/200.)*2+bayer(XX,YY)*.8),0,3).astype(int)]; al=np.ones((H,W),bool)
    for q in (-1,1): m=pmask(a,closed([(180+q*48,120),(180+q*110,150),(180+q*165,260),(180+q*172,390),(180+q*120,408),(180+q*78,380),(180+q*70,250)])); tint(a,m,(96,150,160),.22)
    rusuk(a,180,262,1.75,0.,al,(130,196,200),.26); k=np.clip((YY-440)/40.,0,1)+bayer(XX,YY)*.5>.5; a[k]=XR[0]; return a
def ekg(ph):
    """tinggi garis EKG pada fase detak: P, QRS, T"""
    p=ph%1; g=lambda c,w,h: h*math.exp(-((p-c)/w)**2); return g(.10,.035,4)+g(.235,.013,-5)+g(.265,.014,38)+g(.30,.014,-9)+g(.52,.05,7)
# ---------------------------------------------------------------- close-up kaki di balok start
@lru_cache(None)
def _kaki():
    a=kam(stadion(),2.4,(150,392),(180,330)).copy(); g=YY>=392; T=R('7a2c34','9a3c3c','bc5046','d26a56','e48a70'); r=np.random.RandomState(6); n=gauss(r.rand(H,W),1.1); n=(n-n.mean())/n.std(); a[g]=T[np.clip(np.round(3-(YY-392)/52.+n*.45+bayer(XX,YY)*.8),0,4).astype(int)][g]
    a[(YY>=392)&(YY<394)]=(244,160,130); d=YY>=466; D=R('6a2836','4c1c30','321228'); a[d]=D[np.clip(np.round((YY-466)/60.+bayer(XX,YY)*.8),0,2).astype(int)][d]
    return a
def kaki(t,ph):
    a=_kaki().copy(); b=degup(ph)
    tint(a,ell(190,438,170,11),(70,20,40),.45); blob(a,pmask(a,rr(14,424,346,440,5)),LOG,8)
    for x in range(30,340,18): a[430:434,x:x+8]=(60,56,84)
    blob(a,pmask(a,[(52,426),(86,290),(112,284),(172,426)]),LOG,22); shape(a,[(100,286),(114,282),(176,424),(160,427)],(56,52,82),OL2)
    for i in range(9): line(a,[(107+i*7,292+i*15),(113+i*7,290+i*15)],1,(110,106,140))
    # kaki dan sepatu besar, ujungnya menekan balok
    Q=rot((168,330),1.02,2.9); tub(a,[(222,254),(176,314)],27,R('c8c4d8','e8e4f0','ffffff'),OL2); tub(a,[(420,-20),(330,96),(246,226),(214,268)],33,CEL,OL2)
    shape(a,Q([(-15,10),(30,10),(32,16),(28,17),(-15,17)]),(255,250,240),OL2)
    for i in range(6): line(a,Q([(-10+i*7,17),(-9+i*7,20)]),1.4,(90,86,110))
    blob(a,pmask(a,closed(Q([(-12,-6),(4,-7),(13,0),(27,4),(32,11),(-14,11)]))),SPT,22); shape(a,Q([(-6,2),(6,1),(2,8),(-8,8)]),CR)
    for i in range(3): line(a,Q([(4+i*4,-3+i*2),(9+i*4,3+i*1.6)]),1.6,CR,OL2)
    # semut lewat: satu-satunya yang bergerak
    x=lerp(322,214,t); y=452
    for u,r_ in ((0,5.4),(11,4),(20,6.4)): disk(a,x+u,y,r_,r_*.8,(40,18,30),ol=(90,40,50))
    for i in range(3): s=math.sin(t*46+i*2)*2.4; line(a,[(x+5+i*5,y+3),(x+4+i*5+s,y+10)],0,(40,18,30))
    line(a,[(x-4,y-3),(x-10,y-8)],0,(40,18,30)); disk(a,x+9,y-11,8,5,(255,232,170),ol=(130,80,60))
    for i in range(9): px=30+i*37; h_=(5+(i*7)%4)*b*(1 if i%2 else .6); disk(a,px,460-h_,2,1.6,(240,160,130),ol=(100,36,44))
    return a
# ---------------------------------------------------------------- lintasan dari atas
@lru_cache(None)
def _atas():
    T=R('8a3438','a84440','c25648','d46a56'); r=np.random.RandomState(9); n=gauss(r.rand(H,W),1.); n=(n-n.mean())/n.std(); a=np.zeros((H,W,3),np.uint8)
    a[:]=T[np.clip(np.round(2.2-np.abs(YY-300)/330.+n*.3+bayer(XX,YY)*.7),0,3).astype(int)]
    for x in (6,180,350): a[:,x-1:x+3]=(250,232,214)
    a[262:270]=(255,248,236); d=YY>470; m=d&(np.clip((YY-470)/40.,0,1)+bayer(XX,YY)*.6>.4); tint(a,m,(50,16,40),.62); return a
def cincin(a,x,y,ph,col,r1=74):
    d=np.hypot(XX-x,YY-y)
    for i in range(3):
        q=(ph+i)%3/3; R0=20+r1*q; tint(a,np.abs(d-R0)<2.4*(1-q)+.5,col,.85*(1-q))
def atas(t,p1,p2):
    a=_atas().copy(); b1,b2=degup(p1),degup(p2)
    # sprinter jongkok, dilihat dari atas (lari ke atas layar)
    x,y=93,330; cincin(a,x,y,p1,(255,226,190))
    tint(a,ell(x+5,y+30,34,64),(70,20,40),.35)
    for q,fy in ((-1,408),(1,380)): shape(a,rr(x+q*13-9,fy+10,x+q*13+9,fy+22,3),rgb(LOG[2]),OL2); tub(a,[(x+q*10,y+34),(x+q*17,(y+fy)/2+18),(x+q*13,fy)],9,CEL); blob(a,ell(x+q*13,fy+6,7,11),SPT,6)
    for q in (-1,1): tub(a,[(x+q*20,y+4),(x+q*31,y-22),(x+q*29,276)],7.5,JR); disk(a,x+q*29,273,7,6,rgb(SKIN[3]),ol=OL2)
    blob(a,pmask(a,closed([(x-25,y+2),(x-14,y-10),(x+14,y-10),(x+25,y+2),(x+19+b1,y+30),(x+15,y+52),(x-15,y+52),(x-19-b1,y+30)])),JR,18); shape(a,rr(x-12,y+12,x+12,y+34,2),CR,OL2); huruf(a,x+1,y+23,'07',8,DK)
    tub(a,[(x,y-20),(x+5,y-2),(x-2,y+14+b1*2)],5,HR); blob(a,ell(x,y-24,19,21),HR,15); line(a,[(x-18,y-32),(x,y-39),(x+18,y-32)],2,YL,OL2); disk(a,x,y-12,4,3,YL,ol=OL2)
    # pelari jarak jauh, berdiri
    x,y=266,322; OR=R('1c6454','2a8a6c','4cb48a','8cd8b0'); cincin(a,x,y,p2,(200,240,226),62); tint(a,ell(x+6,y+12,36,34),(70,20,40),.35)
    for q,fy in ((-1,286),(1,366)): tub(a,[(x+q*10,y),(x+q*11,(y+fy)/2),(x+q*11,fy)],8,CEL); blob(a,ell(x+q*11,fy-4,7,11),R('3c4a90','5a72c4','90a8ec','ccd8fc'),6)
    for q,(ex,ey),(hx,hy) in ((-1,(-36,14),(-24,30)),(1,(37,-2),(24,-20))): tub(a,[(x+q*22,y+2),(x+ex,y+ey),(x+hx,y+hy)],6.5,OR); disk(a,x+hx,y+hy,6,6,rgb(SKIN[2]),ol=OL2)
    blob(a,ell(x,y+2,30,16+b2*.6),OR,14); blob(a,ell(x,y-3,18,20),HR,14); disk(a,x+2,y+4,8,6,rgb(HR[1]))
    return a
# ---------------------------------------------------------------- papan skor LED
LA,LH,LD=(255,184,72),(116,240,150),(40,30,50)
BX,BY,CELL=36,166,4                                                      # pojok papan dan ukuran satu titik LED
def led(a,grid,x0,y0,col):
    """grid boolean kecil -> titik LED"""
    ys,xs=np.nonzero(grid)
    for y,x in zip(ys,xs): a[y0+y*CELL:y0+y*CELL+3,x0+x*CELL:x0+x*CELL+3]=col
def pesepeda(ph,lemas=0.):
    """piktogram 24x18 titik: mengayuh; lemas = kepala dan badan jatuh ke setang"""
    g=np.zeros((20,26,3),np.uint8); w=(255,)*3
    for cx in (5,20): q=np.linspace(0,2*math.pi,26); g[np.round(14.5+4*np.sin(q)).astype(int),np.round(cx+4*np.cos(q)).astype(int)]=w
    ln=lambda p: stroke(g,np.concatenate([np.linspace(p[i],p[i+1],24) for i in range(len(p)-1)]),0,w)
    an=ph*2*math.pi; bb=(12,14); pd=(bb[0]+2.4*math.cos(an),bb[1]+2.4*math.sin(an)); hp=(9,8); kn=(13.6+1.2*math.cos(an),10+1.4*math.sin(an)); ln([(5,14),(9,9)]); ln([(18,8),(20,14)]); ln([hp,kn,pd]); ln([hp,(14.5,lerp(4.6,7.4,lemas)),(18,8)]); hy=lerp(2.4,7,lemas); hx=lerp(16.5,18.6,lemas)
    for v in (-1,0,1):
        for u in (-1,0,1): g[int(hy+.5)+v,int(hx+.5)+u]=w
    return g.any(2)
@lru_cache(None)
def _papan():
    a=np.zeros((H,W,3),np.uint8); a[:]=R('2c2a5c','4a3c78','7c5490','b06e98','e0928e')[np.clip(np.round(YY/470*4+bayer(XX,YY)*.8),0,4).astype(int)]
    r=np.random.RandomState(2)
    for x in (92,268): blob(a,(np.abs(XX-x)<7)&(YY>436)&(YY<560),LOG,6)
    m=YY>478+4*np.sin(XX/30.); a[m]=R('5a2c58','3e2048','2a1638')[np.clip(np.round((YY-478)/60.+bayer(XX,YY)*.8),0,2).astype(int)][m]
    for i in range(170): x,y=r.randint(0,W),480+int(abs(r.randn())*8); disk(a,x,y,4,5,((112,64,104),(92,50,92),(134,80,112))[i%3])
    m=m&(YY>494); tint(a,m,(34,16,44),.55)
    blob(a,pmask(a,rr(16,146,344,446,7)),R('34304c','4e4a6c','706c90','9c98ba'),6); a[pmask(a,rr(26,156,334,436,3))]=(20,16,30)
    gx=((XX-BX)%CELL<3)&((YY-BY)%CELL<3)&(XX>=BX-8)&(XX<328)&(YY>=BY-6)&(YY<432); a[gx]=LD
    for y in (290,): a[y:y+3,30:330]=(70,60,92)
    return a
def papan(t,d1,d2,ph):
    """d1, d2: detik yang sudah terlewati untuk 'dadakan' dan 'pakai aba-aba'"""
    a=_papan().copy()
    for y,d,mx,col in ((170,d1,119,LA),(304,d2,135,LH)):
        ab=d>=mx; led(a,pesepeda(ph if not ab else .1,1. if ab else 0.),BX,y,col); n=int(round(66*min(d,mx)/135.))
        for i in range(n): x=BX+i*CELL; a[y+92:y+103,x:x+3]=col
        for v in (95,99): a[y+v:y+v+1,BX:BX+n*CELL]=(20,16,30)
    return a
# ---------------------------------------------------------------- Dinda dari depan, tangan di dada
def depan(a,ph,mata='cemas',napas=0.,kedip=False):
    b=degup(ph); x,y=180,300-napas
    tub(a,[(x+30,y-26),(x+62,y-16),(x+72,y+16),(x+62,y+46+b*2)],13,HR)
    blob(a,pmask(a,closed([(x-126,H+20),(x-116,y+146),(x-84,y+102),(x-30,y+84),(x+30,y+84),(x+84,y+102),(x+116,y+146),(x+126,H+20)])),JR,40)
    blob(a,pmask(a,[(x-19,y+40),(x+19,y+40),(x+24,y+88),(x,y+100),(x-24,y+88)]),SKIN,18,amb=-.06); line(a,[(x-29,y+84),(x,y+102),(x+29,y+84)],3,YL,OL2)
    for q in (-1,1): line(a,[(x+q*80,y+106),(x+q*98,y+150),(x+q*100,H)],2,YL)
    disk(a,x-49,y+4,9,13,rgb(SKIN[2]),ol=OL2); disk(a,x+49,y+4,9,13,rgb(SKIN[2]),ol=OL2)
    blob(a,pmask(a,closed([(x,y-60),(x+34,y-52),(x+52,y-22),(x+50,y+4),(x-50,y+4),(x-52,y-22),(x-34,y-52)])),HR,26)
    blob(a,pmask(a,closed([(x,y-44),(x+34,y-38),(x+47,y-8),(x+44,y+24),(x+26,y+50),(x,y+57),(x-26,y+50),(x-44,y+24),(x-47,y-8),(x-34,y-38)])),SKIN,40,amb=.12)
    blob(a,pmask(a,closed([(x-46,y-16),(x-38,y-46),(x,y-58),(x+38,y-46),(x+46,y-16),(x+26,y-32),(x+4,y-40),(x-22,y-30)])),HR,14)
    shape(a,[(x-51,y-26),(x-26,y-42),(x,y-47),(x+26,y-42),(x+51,y-26),(x+49,y-15),(x+26,y-31),(x,y-36),(x-26,y-31),(x-49,y-15)],YL,OL2); line(a,[(x-46,y-24),(x,y-43),(x+46,y-24)],0,(255,240,180))
    for q in (-1,1):
        ex,ey=x+q*20,y+2
        if kedip: line(a,[(ex-13,ey+2),(ex,ey+7),(ex+13,ey+2)],2,DK)
        else:
            disk(a,ex,ey,15,17 if mata=='cemas' else 15,(255,253,248),ol=DK); disk(a,ex+(0 if mata=='mantap' else 1.5*math.sin(ph*2)),ey+1,6 if mata=='cemas' else 8,7 if mata=='cemas' else 9,(66,36,40)); disk(a,ex,ey+1,3.4,4.4,DK); disk(a,ex+3,ey-3,2.2,2.2,(255,255,255))
        br=[(ex-q*12,ey-26),(ex,ey-24),(ex+q*13,ey-17)] if mata=='cemas' else [(ex-q*12,ey-19),(ex+q*2,ey-24),(ex+q*14,ey-22)]; line(a,br,2,rgb(HR[0]))
        disk(a,x+q*34,y+24,8,5,(242,146,122))
    line(a,[(x-4,y+18),(x,y+22),(x+4,y+18)],1,rgb(SKIN[1]))
    if mata=='cemas': line(a,[(x-11,y+37),(x-4,y+34),(x+4,y+37),(x+11,y+34)],2,DK); disk(a,x-42,y-6+(ph*6)%14,3.4,5,(170,222,246),ol=(44,104,140))
    else: shape(a,closed([(x-16,y+30),(x,y+33),(x+16,y+30),(x+8,y+42),(x-8,y+42)]),(140,30,54),DK); shape(a,[(x-12,y+31),(x+12,y+31),(x+9,y+35),(x-9,y+35)],(255,252,246))
    hx,hy=x+22,y+146-b*2.5                                                # tangan kanan di dada kiri (kanan layar)
    for i in range(2): q=(ph+i*.5)%1; d=np.hypot(XX-hx-4,YY-hy); tint(a,(np.abs(d-(26+34*q))<1.8*(1-q)+.4)&(YY>y+96),(255,226,200),.6*(1-q))
    tub(a,[(x-104,y+170),(x-70,y+214),(x-24,y+178),(hx-10,hy+4)],20,JR); blob(a,pmask(a,closed([(hx-16,hy+13),(hx-14,hy-11),(hx+4,hy-17),(hx+26,hy-12),(hx+28,hy+4),(hx+10,hy+15)])),SKIN,12,amb=.06)
    for i in range(3): line(a,[(hx+4,hy-9+i*7),(hx+25,hy-7+i*6)],0,rgb(SKIN[1]))
def pembatas(a):
    m=YY>=474; a[m]=R('4a2c5e','361f4a','271438')[np.clip(np.round((YY-474)/70.+bayer(XX,YY)*.8),0,2).astype(int)][m]
    a[470:477]=(126,92,148); a[470:472]=(176,140,190); a[477:479]=(30,16,42)
    for x in (4,250): a[479:,x:x+5]=(30,16,42); a[479:,x+5:x+6]=(92,64,112)
    for y in (556,): a[y:y+3]=(30,16,42)
def awan(a,x,y,w,h,k=1.):
    m=np.zeros((H,W),bool)
    for i in range(9): q=i*2*math.pi/9; m|=ell(x+math.cos(q)*w*.74*k,y+math.sin(q)*h*.5*k,w*.32*k+1,h*.56*k+1)
    m|=ell(x,y,w*.86*k+1,h*.74*k+1); a[grow(grow(m))&~m]=OL2; a[m]=(255,250,240)
