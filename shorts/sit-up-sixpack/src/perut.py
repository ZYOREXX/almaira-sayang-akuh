"""Tokoh dan tempat episode 8: Mas Bimo di depan cermin, geng otot perut di bawah kasur lemak, balai olahraga 1984, buku lab, dan kolam lemak."""
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,'..','..','jantung-berdebar','src'))
from tokoh import *
SK=R('6e3c2c','945238','ba724a','d8946a','eeb78a','fcd6ac'); HB=R('1c1218','30202a','48323c','64484e')
SG=R('7a2430','a83a3c','d45a4c','f08468','ffb898'); NV=R('141a34','202a52','324078','4e62a4')
DG=R('5e1428','8e2434','bc3c42','dc5e56','f48c78','ffc0a4')                   # otot
LK=R('b8741c','dc9c2c','f4c044','ffdc74','fff2b4'); OLK=(120,66,20)            # lemak
WD=R('3c2018','5c3422','845032','ac7448','cc9864'); GEL=R('16241f','1f322c','2a423a')
P2=rgb
# ---------------------------------------------------------------- kepala Mas Bimo (tampak depan)
def wajah(a,x,y,m='pede',kd=False,look=0.):
    for q in (-1,1): disk(a,x+q*39,y+4,8,11,P2(SK[2]),ol=OL2); disk(a,x+q*39,y+5,4,6,P2(SK[1]))
    blob(a,pmask(a,closed([(x,y-40),(x+28,y-36),(x+39,y-10),(x+37,y+18),(x+24,y+38),(x,y+45),(x-24,y+38),(x-37,y+18),(x-39,y-10),(x-28,y-36)])),SK,34,amb=.12)
    m_=np.zeros((H,W),bool)
    for u,v,r in ((-34,-18,10),(-30,-31,12),(-17,-41,13),(0,-45,14),(17,-41,13),(30,-31,12),(34,-18,10),(-9,-33,11),(9,-33,11)): m_|=ell(x+u,y+v,r,r)
    blob(a,m_,HB,9)
    for u,v in ((-28,-34),(-14,-46),(2,-50),(17,-45),(29,-33),(-3,-36)): line(a,[(x+u-4,y+v+2),(x+u,y+v-2),(x+u+4,y+v+1)],0,P2(HB[3]))
    for q in (-1,1):
        ex,ey=x+q*16,y-1
        if kd: line(a,[(ex-9,ey+1),(ex,ey+5),(ex+9,ey+1)],1,DK)
        elif m=='pede':
            disk(a,ex,ey,10,9,(255,253,248),ol=DK); disk(a,ex+3,ey+1,4.4,5.4,DK); a[int(ey-11):int(ey-2),int(ex-11):int(ex+12)][ell(ex,ey,11,10)[int(ey-11):int(ey-2),int(ex-11):int(ex+12)]]=P2(SK[2]); line(a,[(ex-10,ey-2),(ex+10,ey-2)],0,DK)
        elif m=='senyum': line(a,[(ex-9,ey+3),(ex,ey-4),(ex+9,ey+3)],1,DK)
        else: disk(a,ex,ey,12,13,(255,253,248),ol=DK); disk(a,ex+look*3,ey+4,4.4,5,DK); a[int(ey+1),int(ex+look*3)+1]=(255,255,255)
        br=[(ex-q*10,ey-13),(ex,ey-15),(ex+q*11,ey-19)] if m=='pede' else [(ex-q*10,ey-19),(ex,ey-21),(ex+q*11,ey-15)] if m=='kaget' else [(ex-q*10,ey-14),(ex,ey-17),(ex+q*10,ey-14)]
        line(a,br,2,P2(HB[0])); disk(a,x+q*25,y+15,6,3.6,(232,128,104))
    line(a,[(x-4,y+11),(x,y+15),(x+5,y+11)],1,P2(SK[1]))
    shape(a,closed([(x-15,y+24),(x-7,y+18),(x,y+20),(x+7,y+18),(x+15,y+24),(x+6,y+23),(x-6,y+23)]),P2(HB[1]))
    if m=='kaget': disk(a,x,y+32,6,5,(120,26,44),ol=DK)
    elif m=='senyum': shape(a,closed([(x-11,y+26),(x,y+28),(x+11,y+26),(x+6,y+36),(x-6,y+36)]),(255,250,240),DK)
    else: line(a,[(x-8,y+30),(x+2,y+32),(x+11,y+27)],1,DK)
# ---------------------------------------------------------------- badan depan, kaus digulung ke atas
PSR=(180,392)                                                            # pusar
def bimo(a,six,goy=0.,m='pede',kd=False,nap=0.,colek=0.,look=0.):
    """six True = bayangan sixpack; goy = goyangan perut (px)"""
    x=180
    for q in (-1,1): tub(a,[(x+q*30,430),(x+q*36,520)],27,NV)
    if six: bt=[(0,238),(40,242),(72,256),(66,300),(50,350),(46,396),(48,436),(0,446)]
    else: g=goy; bt=[(0,238),(38,242),(66,258),(62,300),(77+g,346),(83+g*1.2,386+abs(g)*.3),(62+g*.6,432),(0,446+g*.4)]
    pts=[(x+u,v-nap*(1 if v<330 else .4)) for u,v in bt]+[(x-u+ (0 if six else g*2 if 330<v<440 else 0),v-nap*(1 if v<330 else .4)) for u,v in reversed(bt[1:-1])]
    T=pmask(a,closed(pts)); blob(a,T,SK,20 if six else 34,amb=.05)
    if six:
        for q in (-1,1):
            blob(a,pmask(a,closed([(x+q*3,296),(x+q*30,290),(x+q*50,300),(x+q*46,322),(x+q*24,330),(x+q*4,326)])),SK,13,ol=P2(SK[1]),amb=.06)
            for j in range(4): w=20-(j==3)*3; blob(a,pmask(a,rr(min(x+q*3,x+q*(3+w)),334+j*23,max(x+q*3,x+q*(3+w)),354+j*23,6)),SK,8,ol=P2(SK[1]),amb=.08)
            for j in range(3): line(a,[(x+q*30,346+j*20),(x+q*42,338+j*20)],1,P2(SK[1]))
    else:
        for q in (-1,1): line(a,[(x+q*4,318),(x+q*26,325),(x+q*48,314)],1,P2(SK[2]))
        px,py=PSR[0]+goy*1.4,PSR[1]+abs(goy)*.4
        disk(a,px,py,7,5.5,P2(SK[1])); disk(a,px,py+1,4.6,3.4,P2(SK[0])); line(a,[(px-9,py-4),(px,py-8),(px+9,py-4)],0,P2(SK[4]))
        line(a,[(x-52,424+goy*.3),(x,440+goy*.4),(x+52,424+goy*.3)],1,P2(SK[1]))
        tint(a,ell(x-26+goy*1.2,362,13,8)&T,(255,240,214),.34)
    shape(a,closed([(x-60,432),(x,448),(x+60,432),(x+64,470),(x,476),(x-64,470)]),P2(NV[2]),OL2); line(a,[(x-60,437),(x,452),(x+60,437)],2,P2(NV[3]))
    for u in (-5,6): line(a,[(x+u,452),(x+u*1.6,466)],0,CR)
    # kaus digulung sampai dada
    y0=242-nap; k=pmask(a,closed([(x-40,y0-4),(x-26,y0+22),(x,y0+30),(x+26,y0+22),(x+40,y0-4),(x+54,y0+10),(x+58,y0+44),(x+48,y0+62),(x,y0+68),(x-48,y0+62),(x-58,y0+44),(x-54,y0+10)])); blob(a,k,SG,16)
    for j in range(2): line(a,[(x-48,y0+52+j*7),(x,y0+59+j*7),(x+48,y0+52+j*7)],1,P2(SG[1]))
    tub(a,[(x,218),(x,246)],15,SK); disk(a,x,246,20,6,P2(SK[2]),al=.8)
    for q in (-1,1):                                                     # lengan memegang ujung kaus
        h=(x+q*34,302-nap); e=(x+q*106,320-nap*.5); s=(x+q*66,264-nap)
        if q>0 and colek>0: h=(lerp(h[0],x+72+goy,colek),lerp(h[1],372,colek)); e=(x+q*lerp(106,116,colek),lerp(320,330,colek))
        tub(a,[s,e,h],13 if not six else 15,SK); disk(a,*h,11,10,P2(SK[3]),ol=OL2)
        if q>0 and colek>0: tub(a,[h,(h[0]-13,h[1]+6)],4,SK)
        else: [line(a,[(h[0]-6+i*5,h[1]-7),(h[0]-6+i*5,h[1]+1)],0,P2(SK[1])) for i in range(3)]
    wajah(a,x,194-nap,m,kd,look)
# ---------------------------------------------------------------- cermin
CX0,CX1,CY0,CY1=34,326,146,470
@lru_cache(None)
def cermin():
    D=R('24443f','30564e','3e6a5f','4f8072'); a=np.zeros((H,W,3),np.uint8); a[:]=D[np.clip(np.round(2.8-np.hypot((XX-180)/300.,(YY-240)/380.)*2.4+bayer(XX,YY)*.8),0,3).astype(int)]
    for y in range(24,140,38): a[y]=(40,74,66)
    blob(a,pmask(a,rr(CX0-12,CY0-12,CX1+12,CY1+30,12)),WD,7); c=R('6ea496','86baa8','a2d0bc','c2e4d0'); m=pmask(a,rr(CX0,CY0,CX1,CY1+22,6)); a[m]=c[np.clip(np.round(3-(YY-CY0)/150.+bayer(XX,YY)*.8),0,3).astype(int)][m]
    # pantulan jendela di belakangnya
    for x in (58,):
        shape(a,[(x,176),(x+56,176),(x+56,262),(x,262)],(236,250,240),(120,164,150)); a[176:262,x+27:x+30]=(150,192,176); a[218:221,x:x+56]=(150,192,176)
    for x in (284,): shape(a,[(x-18,250),(x+22,250),(x+18,300),(x-14,300)],P2(SG[2]),(110,150,140)); [blob(a,pmask(a,closed([(x,252),(x+u*.6-4,226),(x+u,204),(x+u*.7+5,228)])),R('3c7a50','52966a','72b484'),5,ol=(70,110,96)) for u in (-22,-6,10,26)]
    return a
def rak(a):
    """bangku kayu gelap dan barbel kecil di depan, sekaligus dasar tenang untuk logo"""
    m=YY>=474; a[m]=R('4a2a1e','361c16','241210')[np.clip(np.round((YY-474)/60.+bayer(XX,YY)*.8),0,2).astype(int)][m]; a[470:476]=P2(WD[2]); a[470:472]=P2(WD[4]); a[476:478]=(24,12,12)
    for y in (540,600): a[y:y+2]=(24,12,12)
    tub(a,[(238,461),(316,461)],3,LOG); [blob(a,pmask(a,rr(x,448,x+11,471,3)),R('1c1c30','30304c','4c4c70','7474a0'),5) for x in (228,240,304,316)]
def sinar(a,t):
    q=np.arctan2(YY-330,XX-180); m=(np.mod(q*7/math.pi+t*.8,1)<.5)&(XX>CX0)&(XX<CX1)&(YY>CY0)&(YY<CY1+20); tint(a,m,(255,236,150),.5)
    tint(a,(XX>CX0)&(XX<CX1)&(YY>CY0)&(YY<CY1+20)&(np.hypot(XX-180,YY-320)<120+8*math.sin(t*6)),(255,246,196),.45)
def kerlip(a,x,y,r,col=(255,255,240)):
    for u,v in ((1,0),(0,1)): line(a,[(x-u*r,y-v*r),(x+u*r,y+v*r)],1 if r>6 else 0,col)
    disk(a,x,y,max(r*.35,1),max(r*.35,1),col)
def di_cermin(t,six,**k):
    a=cermin().copy()
    if six: sinar(a,t)
    bimo(a,six,**k)
    if six:
        for i,(x,y) in enumerate(((92,300),(268,338),(108,404),(262,250),(84,238))): r=5+5*abs(math.sin(t*5+i*1.9)); kerlip(a,x,y,r)
    s=(XX*.8+YY)%340; tint(a,(XX>CX0)&(XX<CX1)&(YY>CY0)&(YY<CY1+20)&((s<10)|((s>18)&(s<22))),(255,255,255),.20)
    rak(a); return a
# ---------------------------------------------------------------- di dalam perut: kulit, kasur lemak, geng otot
def sel(a,x,y,r,ol=OLK,m=None,ramp=LK): blob(a,ell(x,y,r,r*.94),ramp,r*.9,ol=ol)
@lru_cache(None)
def _sel(r,face):
    """satu sel lemak bulat, disimpan supaya cepat"""
    n=int(r*2+8); t=np.zeros((n,n,3),np.uint8); yy,xx=np.mgrid[0:n,0:n]; c=n/2; m=((xx-c)/r)**2+((yy-c)/(r*.94))**2<=1; blob(t,m,LK,r*.9,ol=OLK)
    disk(t,c+r*.34,c-r*.42,max(r*.16,1),max(r*.12,1),(255,252,226))
    if face:
        for q in (-1,1): line(t,[(c+q*r*.32-2,c),(c+q*r*.32,c+1.4),(c+q*r*.32+2,c)],0,(96,48,20))
        line(t,[(c-2,c+r*.34),(c+2,c+r*.34)],0,(96,48,20))
    return t,m|grow(m)
def cap(a,s,x,y):
    t,m=s; n=len(t); x,y=int(round(x-n/2)),int(round(y-n/2)); x0,y0,x1,y1=max(x,0),max(y,0),min(x+n,a.shape[1]),min(y+n,a.shape[0])
    if x0>=x1 or y0>=y1: return
    q=m[y0-y:y1-y,x0-x:x1-x]; a[y0:y1,x0:x1][q]=t[y0-y:y1-y,x0-x:x1-x][q]
_r=np.random.RandomState(11); SELL=[(j,i,_r.uniform(-4,4),_r.uniform(-3,3),int(_r.choice([15,16,17,18]))) for j in range(4) for i in range(-1,12)]
def otot(a,x,y,w,h,mata='semangat',ph=0.,ang=0.):
    """satu ruas otot perut: kotak kenyal bergaris serat, punya muka"""
    blob(a,pmask(a,rr(x-w,y-h,x+w,y+h,13)),DG,20,ol=(60,10,24))
    for i in range(-3,4):
        if i: line(a,[(x+i*w*.25,y-h+5),(x+i*w*.27,y-h+13)],0,P2(DG[1])); line(a,[(x+i*w*.25,y+h-13),(x+i*w*.27,y+h-5)],0,P2(DG[1]))
    for q in (-1,1):
        ex,ey=x+q*w*.34,y-2
        if mata=='ngeden': line(a,[(ex-6*q-3*q,ey-5),(ex+3*q-3*q,ey),(ex-6*q-3*q,ey+5)],1,(52,8,22))
        elif mata=='keren': pass
        else: disk(a,ex,ey,7,8,(255,252,246),ol=(52,8,22)); disk(a,ex+1.5*math.sin(ph),ey-1,3.4,4.4,(44,10,26)); a[int(ey)-3,int(ex)+1]=(255,255,255); line(a,[(ex-q*6,ey-10),(ex+q*7,ey-13)],1,(70,14,28))
        disk(a,x+q*w*.62,y+8,5,3,(255,150,130))
    if mata=='keren':
        shape(a,[(x-w*.62,y-9),(x+w*.62,y-9),(x+w*.55,y+5),(x+w*.16,y+5),(x+w*.06,y-3),(x-w*.06,y-3),(x-w*.16,y+5),(x-w*.55,y+5)],(24,20,40),(10,8,20)); [line(a,[(x+q*w*.36-4,y-6),(x+q*w*.36+2,y-6)],0,(150,180,230)) for q in (-1,1)]
    if mata=='ngeden': shape(a,rr(x-8,y+9,x+8,y+17,2),(255,250,240),(52,8,22)); [line(a,[(x+u,y+10),(x+u,y+16)],0,(120,60,70)) for u in (-4,0,4)]
    elif h<25: shape(a,closed([(x-7,y+7),(x,y+8),(x+7,y+7),(x+4,y+13),(x-4,y+13)]),(255,250,240),(52,8,22))
    else: shape(a,closed([(x-9,y+9),(x,y+11),(x+9,y+9),(x+5,y+18),(x-5,y+18)]),(130,16,44),(52,8,22)); disk(a,x,y+16,3.4,2,(255,130,130))
YK=192                                                                   # garis kulit
@lru_cache(None)
def _dalam():
    a=np.zeros((H,W,3),np.uint8); D=R('24443f','30564e','3e6a5f'); a[:]=D[np.clip(np.round(YY/90.+bayer(XX,YY)*.8),0,2).astype(int)]
    m=YY>YK; a[m]=R('5c1c2c','471424','330e1c','220914')[np.clip(np.round((YY-330)/70.+bayer(XX,YY)*.8),0,3).astype(int)][m]
    r=np.random.RandomState(5)
    for i in range(46): x,y=r.randint(0,W),r.randint(430,474); line(a,[(x,y),(x+r.randint(6,22),y+r.randint(-2,3))],0,(98,30,46))
    return a
def dalam(t,push=0.,kuat=0.,buka=1.,goy=0.):
    """push 0..1 = otot mendorong; kuat 0..1 = otot makin besar; tebal lemak selalu sama"""
    a=_dalam().copy(); up=push*9; y0=YK-up; w=lerp(46,53,kuat); h=lerp(36,43,kuat); yb=430-h
    lk=(YY>y0+13)&(YY<y0+128); a[lk]=P2(LK[1]);
    for j,i,dx,dy,r in SELL: cap(a,_sel(r,(i*3+j*5)%7==0),i*33+(j%2)*16+dx+goy*math.sin(i*1.3+j),y0+30+j*27+dy+goy*.6*math.cos(i+j*2))
    yy=y0+3*np.sin(XX/70.+.6)*0
    b=(YY>=y0)&(YY<y0+14); a[b]=SK[np.clip(np.round(4.4-(YY-y0)/4.+bayer(XX,YY)*.8),1,5).astype(int)][b]; a[int(y0)-2:int(y0)]=P2(SK[0]); a[int(y0)+14:int(y0)+16]=P2(SK[0])
    for i in range(9): x=18+i*41; line(a,[(x,y0-1),(x+2,y0-8),(x+6,y0-13)],0,(48,30,34))                # bulu halus di kulit
    a[int(y0)+128:int(y0)+133]=(250,226,206); a[int(y0)+133:int(y0)+134]=(150,60,60)
    for i,x in enumerate((62,180,298)):                                  # tangan mungil menahan lemak
        for q in (-1,1): tub(a,[(x+q*w*.7,yb-h+8),(x+q*w*(1.0-.26*push),lerp(yb-h-6,(yb-h+y0+138)/2,push)),(x+q*w*.6,y0+141)],lerp(5,7,kuat),DG,(60,10,24)); disk(a,x+q*w*.6,y0+138,8,5,P2(DG[4]),ol=(60,10,24))
        otot(a,x,yb-up*.35,w,h,'ngeden' if push>.35 else 'semangat',t*2+i)
        if push>.35: [disk(a,x+q*(w*.8),yb-h-4-push*6+i%2*3,2.4,3.6,(190,232,250),ol=(60,110,140)) for q in (-1,1)]
    a[YY>=446]=(a[YY>=446]*.8).astype(np.uint8)
    # penggaris tebal lemak
    for x in (344,): 
        shape(a,[(x-17,y0+15),(x+8,y0+15),(x+8,y0+128),(x-17,y0+128)],(250,244,224),(60,40,30)); [line(a,[(x-17,y0+15+i*9.4),(x-(6 if i%4==0 else 11),y0+15+i*9.4)],0,(60,40,30)) for i in range(1,12)]
    return a

# ---------------------------------------------------------------- balai olahraga 1984
KRT=R('c8a070','dcb888','ecd0a4','f8e4c0')
@lru_cache(None)
def _balai():
    a=np.zeros((H,W,3),np.uint8); a[:]=KRT[np.clip(np.round(3.2-YY/170.+bayer(XX,YY)*.8),1,3).astype(int)]
    for i,c in enumerate(((196,84,48),(226,132,56),(122,52,48))):          # garis retro di dinding
        y=214+i*13+26/(1+np.exp((XX-212)/9.)); m=(YY>=y)&(YY<y+11); a[m]=c
    m=YY>=296; F=R('6e3c24','8a5030','a4683e','ba8050'); a[m]=F[np.clip(np.round(3.1-(YY-296)/75.+bayer(XX,YY)*.8),0,3).astype(int)][m]; a[292:297]=(90,48,34); a[290:292]=(236,206,164)
    for i in range(-14,15): x0,x1=180+i*17,180+i*46; line(a,[(x0,297),(x1,474)],0,(116,66,42))
    r=np.random.RandomState(8)
    for y in (312,331,354,382,416,456): 
        for x in range(r.randint(0,40),W,57): a[y:y+1,x:x+26]=(116,66,42)
    d=YY>=462; tint(a,d&(np.clip((YY-462)/30.,0,1)+bayer(XX,YY)*.5>.35),(40,16,20),.74); return a
WR=((226,120,56),(72,120,150),(178,64,60),(88,132,92))
@lru_cache(None)
def _orang(k8,ci):
    """satu orang sit-up dari samping, kepala di kiri. k8 0 = rebah, 8 = duduk. Kembali: gambar dan mask"""
    n=(72,76); t=np.zeros((*n,3),np.uint8); t[:]=(1,2,3); k=k8/8.; an=math.radians(8+66*k); hp=(42,58); c=WR[ci]
    CL=np.array([mix(c,(20,10,30),.45),mix(c,(20,10,30),.2),c,mix(c,(255,250,230),.4)],np.uint8); PT=R('d8d0c0','ece6d8','fbf7ec','ffffff')
    tub(t,[hp,(56,38),(64,60)],4,SK,OL2); tub(t,[hp,(50,46)],5,CL,OL2); shape(t,rr(59,58,71,63,2),(250,246,236),OL2)
    u=(-math.cos(an),-math.sin(an)); sh=(hp[0]+u[0]*24,hp[1]+u[1]*24); nb=(-u[1],u[0]); hd=(hp[0]+u[0]*37+(-nb[0])*1,hp[1]+u[1]*37)
    tub(t,[hp,sh],6.5,PT,OL2); disk(t,*hd,8,8.6,P2(SK[3]),ol=OL2); blob(t,ell_(t,hd[0]+u[0]*3-1,hd[1]+u[1]*3-1,8,7.4),HB,6); line(t,[(hd[0]-6,hd[1]-3),(hd[0]+7,hd[1]-3)],1,c); t[int(hd[1]+1),int(hd[0]+4)]=DK; t[int(hd[1]+1),int(hd[0]+5)]=DK
    el=(sh[0]+9*math.cos(an*.6),sh[1]-6*math.sin(an+.5)+3); tub(t,[sh,el,(hd[0]+3,hd[1]+5)],2.8,SK,OL2)
    return t,(t!=np.array((1,2,3))).any(2)
def ell_(a,x,y,rx,ry): yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]]; return ((xx-x)/rx)**2+((yy-y)/ry)**2<=1
TMP=[(x,340) for x in (62,122,182,242,302)]+[(x,392) for x in (44,116,188,260,330)][:4]+[(x,446) for x in (90,166,242,316)]
def tempel(a,s,x,y):
    t,m=s; h,w=m.shape; x,y=int(x-w/2),int(y-h+8); x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W),min(y+h,H)
    q=m[y0-y:y1-y,x0-x:x1-x]; a[y0:y1,x0:x1][q]=t[y0-y:y1-y,x0-x:x1-x][q]
def penghitung(a,x,y,n,tekan=0.):
    """alat hitung klik dari logam, empat angka"""
    CRM=R('4a4a5c','7a7c90','a8acc0','d4d8e6','fbfcff'); g=ell(x,y,78,44); blob(a,pmask(a,rr(x+50,y-54+tekan*7,x+72,y-20,4)),CRM,6); tub(a,[(x-84,y-10),(x-104,y-4),(x-84,y+12)],3,CRM)
    blob(a,pmask(a,rr(x-86,y-34,x+86,y+34,24)),CRM,22); shape(a,rr(x-66,y-20,x+66,y+20,4),(30,24,34),(70,70,90)); s='%04d'%int(n)
    for i in range(4):
        cx=x-48+i*32; shape(a,rr(cx-14,y-17,cx+14,y+17,2),(246,240,222),(14,10,18)); f=(n/10**(3-i))%1 if i==3 else 0; huruf(a,cx+1,y+1,s[i],24,(40,28,36)); a[y-17:y-13,cx-14:cx+14]=(196,188,172)
def balai(t,n,tekan):
    a=_balai().copy(); penghitung(a,180,232,n,tekan)
    for i,(x,y) in enumerate(TMP):
        p=(t*1.55-(i%5)*.07-(y-340)/52*.05)%1; k=.5-.5*math.cos(2*math.pi*p); tint(a,ell(x+2,y+1,33,5),(60,28,24),.4); tempel(a,_orang(int(round(k*8)),(i*3)%4),x,y)
    return a
def usang(a,t):
    """rasa rekaman lama: garis halus dan sedikit luntur"""
    tint(a,(YY%4==0),(60,30,30),.10); y=int((t*90)%700)-30; tint(a,(YY>y)&(YY<y+12),(255,244,214),.10); return a
# ---------------------------------------------------------------- buku lab: tiga tempat yang diambil lemaknya
@lru_cache(None)
def _buku():
    a=np.zeros((H,W,3),np.uint8); T=R('5a3422','6e4430','84563c'); a[:]=T[np.clip(np.round(1.4-YY/500.+bayer(XX,YY)*.8+.3*np.sin(YY/7.+np.sin(XX/50.))),0,2).astype(int)]
    shape(a,rr(18,150,350,478,8),(44,24,24)); shape(a,rr(12,144,344,472,8),(250,244,226),(120,84,62)); g=pmask(a,rr(14,146,342,470,7)); a[g&((YY-146)%14==0)]=(214,224,220); a[g&((XX-6)%14==0)]=(226,230,222); a[g&(XX>=52)&(XX<54)]=(232,150,140)
    for y in range(168,470,36): disk(a,32,y,5,5,(70,42,34)); line(a,[(8,y-4),(20,y-8),(32,y)],1,(176,180,196),(80,80,100))
    d=YY>=474; tint(a,d&(np.clip((YY-474)/24.,0,1)+bayer(XX,YY)*.5>.3),(26,12,14),.68); return a
def orangan(a,x,y,tempat):
    """gambar badan kecil di buku, titik merah menandai tempatnya"""
    c,o=(150,176,196),(70,92,116); 
    for q in (-1,1): line(a,[(x+q*6,y+8),(x+q*7,y+38)],5,c,o); line(a,[(x+q*14,y-22),(x+q*19,y-4),(x+q*17,y+10)],3,c,o)
    shape(a,closed([(x-15,y-26),(x,y-29),(x+15,y-26),(x+12,y-6),(x+13,y+12),(x,y+15),(x-13,y+12),(x-12,y-6)]),c,o); disk(a,x,y-39,9,10,c,ol=o); 
    for q in (-1,1): line(a,[(x+q*6,y+8),(x+q*7,y+36)],5,c)
    if tempat=='perut': a[int(y+3),x]=o; line(a,[(x-4,y-41),(x-3,y-41)],0,o); line(a,[(x+3,y-41),(x+4,y-41)],0,o); p=[(x,y-1)]
    elif tempat=='punggung': line(a,[(x,y-24),(x,y+2)],0,o); p=[(x-7,y-16)]
    else: line(a,[(x,y+4),(x,y+14)],0,o); p=[(x+7,y+9)]
    for u,v in p: disk(a,u,v,5.4,5.4,(226,70,60),ol=(120,24,30)); disk(a,u-1.5,v-1.5,1.4,1.4,(255,190,170))
BRS=(('perut',82.64,77.39),('pantat',90.31,85.79),('punggung',76.53,73.73)); YB=(214,310,406)
def buku(t,tampil,susut):
    """tampil: 0..3 baris muncul; susut 0..1: ukuran sel dari sebelum ke sesudah (skala sama, 0,42 px per mikron)"""
    a=_buku().copy()
    for i,(nm,p,q) in enumerate(BRS):
        k=clamp(tampil-i)
        if k<=0: continue
        y=YB[i]; orangan(a,88,y+2,nm); line(a,[(108,y+(0 if nm!='pantat' else 6)),(140,y)],0,(190,120,110)); s=back_(k); r=lerp(p,q,susut)*.42*max(s,.05); x=186+0
        for w in range(28): an=w*2*math.pi/28; R0=p*.42*s; None
        b=.6*math.sin(t*4+i*1.7); blob(a,ell(x,y,r+b,r*.94-b),LK,r*.85,ol=OLK); disk(a,x+r*.34,y-r*.44,5,3.6,(255,252,226))
        for u in (-1,1): disk(a,x+u*r*.34,y-1,2.6,3.6,(84,40,20)); disk(a,x+u*r*.62,y+7,4,2.4,(250,160,90))
        if susut>.3: [line(a,[(x+p*.42*math.cos(z),y+p*.395*math.sin(z)),(x+p*.42*math.cos(z+.1),y+p*.395*math.sin(z+.1))],0,(206,60,56)) for z in np.arange(0,6.2,.26)]
        line(a,[(x-4,y+8),(x,y+10),(x+4,y+8)] if susut<.5 else [(x-4,y+10),(x,y+7),(x+4,y+10)],0,(84,40,20))
        for u in (-1,1): X=x+u*(r+3); line(a,[(X,y-40),(X,y+34)],1,(110,118,140),(50,54,72)); 
        line(a,[(x-r-3,y+38),(x+r+3,y+38)],1,(110,118,140),(50,54,72))
    return a
def back_(x): c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2

# ---------------------------------------------------------------- kolam lemak, dilihat dari samping
KX0,KX1,KY0,KY1=104,346,292,462                                          # dinding kiri, kanan, bibir, dasar kolam
UB=R('2c8c8c','4caca4','7cccbc','b0e6d2')
@lru_cache(None)
def dasar_kolam():
    a=np.zeros((H,W,3),np.uint8); L=R('5c9cb8','84bccc','acd8dc','d2eee8'); a[:]=L[np.clip(np.round(YY/290.*3+bayer(XX,YY)*.9),0,3).astype(int)]
    for x,y,w in ((70,176,30),(256,188,44),(210,160,26)): m=ell(x,y,w,5)|ell(x+w*.25,y-5,w*.5,5); a[m]=(244,252,246)
    r=np.random.RandomState(3)
    for x in range(-10,W+20,26): b=r.randint(12,22); blob(a,ell(x,282,20,b),R('2f6a50','458660','62a274'),12,ol=None)
    m=YY>=KY0; a[m]=R('8a7466','a89080','c4ac98')[np.clip(np.round(2-(YY-KY0)/120.+bayer(XX,YY)*.7),0,2).astype(int)][m]
    m=(XX>=KX0)&(XX<=KX1)&(YY>=KY0)&(YY<=KY1); a[m]=P2(UB[1]); a[m&(((XX-KX0)%14==0)|((YY-KY0)%14==0))]=P2(UB[2]); 
    for x0,x1 in ((KX0-6,KX0),(KX1,KX1+6)): a[KY0-3:KY1+6,x0:x1]=(232,240,232)
    a[KY1:KY1+6,KX0-6:KX1+6]=(232,240,232); a[KY0-4:KY0+3,:KX0]=(238,232,216); a[KY0+3:KY0+5,:KX0]=(110,84,74); a[KY0-4:KY0+3,KX1:]=(238,232,216)
    d=YY>=468; a[d]=R('54382e','402a26','2c1c1c')[np.clip(np.round((YY-468)/60.+bayer(XX,YY)*.8),0,2).astype(int)][d]; a[468:470]=(120,88,74)
    for i in range(70): x,y=r.randint(0,W),r.randint(476,640); disk(a,x,y,r.randint(1,4),1.4,(74,50,42) if i%2 else (32,20,20))
    return a
def ban(a,x,y,nama,c,g=0.):
    """ban renang dengan nama bagian tubuh"""
    y+=g; blob(a,ell(x,y,31,13)&~ell(x,y-5,16,4.4),np.array([mix(c,(30,16,40),.5),mix(c,(30,16,40),.22),c,mix(c,(255,255,255),.45)],np.uint8),9,ol=OL2)
    for u in (-25,25): shape(a,[(x+u-4,y-8+abs(u)*.12),(x+u+4,y-8+abs(u)*.12),(x+u+4,y+7),(x+u-4,y+7)],(255,250,240))
    huruf(a,x+1,y+5,nama,8,(255,252,244),mix(c,(20,10,30),.6))
def cairan(a,y,t,geng=1.):
    """lemak cair setinggi y; geng otot kelihatan samar di dasarnya"""
    w=y+1.6*np.sin(XX/13.+t*3)+1.1*np.sin(XX/29.-t*2.1); m=(XX>=KX0)&(XX<KX1)&(YY>=w)&(YY<KY1)
    c=LK[np.clip(np.round(2.7-(YY-y)/62.+bayer(XX,YY)*.8),0,3).astype(int)]; a[m]=(a[m]*.16+c[m]*.84).astype(np.uint8); s=(XX>=KX0)&(XX<KX1)&(np.abs(YY-w)<1.6); a[s]=P2(LK[4])
    for i in range(7): bx=KX0+18+i*33; q=(t*.35+i*.37)%1; by=KY1-6-q*(KY1-y-14); by>y+8 and disk(a,bx+3*math.sin(t*3+i),by,2.4,2.4,P2(LK[3]),ol=P2(LK[1]))
GENG=[(x,y) for y in (404,443) for x in (150,225,300)]
def geng(a,t,mata='semangat',naik=0.):
    for i,(x,y) in enumerate(GENG): otot(a,x,y-naik*abs(math.sin(t*6+i*.9))*3,34,17.5,mata if i<3 or mata=='keren' else mata,t*2+i)
def keran(a,k,t,yw,dx=0.):
    """keran 'makan' di kanan atas; k 0..1 = besar aliran"""
    x,y=306+dx,216; tub(a,[(W+8,y),(x+18,y),(x+2,y+2),(x,y+18)],8,R('4a4a5c','7a7c90','a8acc0','d4d8e6','fbfcff')); tub(a,[(x+24,y-8),(x+24,y-20)],3,LOG); an=k*2.6; blob(a,pmask(a,rr(x+24-15*abs(math.cos(an))-4,y-27,x+24+15*abs(math.cos(an))+4,y-19,3)),SG,5)
    if k>.02:
        w=1.5+7*k; m=(np.abs(XX-x-1.2*np.sin(YY/7.-t*16))<w)&(YY>y+25)&(YY<yw+3); a[m]=P2(LK[2]); a[m&(XX-x<-w*.2)&(XX-x>-w*.6)]=P2(LK[4]); 
        for i in range(4): q=(t*2.2+i*.25)%1; disk(a,x+(-1)**i*(w+12*q),yw-13*math.sin(math.pi*q),2,2,P2(LK[3]))
def pompa(a,k,t):
    """pipa buangan di kiri bawah: k 0..1 = besar aliran"""
    tub(a,[(KX0+4,452),(76,452),(54,452),(40,452)],7,R('4a4a5c','7a7c90','a8acc0','d4d8e6','fbfcff')); 
    if k>.02:
        for i in range(9): q=(t*1.6+i/9.)%1; disk(a,38-22*q-6*(i%3),452+4+26*q*q+(i%2)*2,2.2+3*k*(1-q),2.2+3*k*(1-q),P2(LK[2+i%2]),ol=None)
# ---------------------------------------------------------------- Mas Bimo kecil, tampak samping (menghadap kanan)
def mini(a,x,y,p,z=1.):
    """p: dict sudut badan 'cond', kaki [(lutut),(telapak)] x2, tangan [(siku),(tangan)] x2, perut 0..1; (x,y)=pinggul; z = skala"""
    c=p.get('cond',.0); O=lambda u,v:(x+z*u,y+z*v); u=np.array([math.sin(c),-math.cos(c)]); n=np.array([math.cos(c),math.sin(c)]); br=p.get('perut',1.)
    s=O(*(u*40)); hd=O(*(u*60+np.array((4,-1))+n*p.get('tunduk',0.))); hc=p.get('kepala',0.); HQ=rot(hd,hc,z)
    FN=(NV*.75).astype(np.uint8); FS=(SK*.8).astype(np.uint8)
    e,h=p['tangan'][1]; tub(a,[(s[0]+2*z,s[1]+4*z),O(*e),O(*h)],4.4*z,FS); p.get('bawa') and p['bawa'](a,*O(*h))
    for i,(R_,S2) in enumerate(((FS,FN),(SK,NV))):
        k,f=p['kaki'][1-i]; tub(a,[(x,y),O(*k),O(*f)],5.6*z,R_); tub(a,[O(0,-1),O(k[0]*.8,k[1]*.8)],8*z,S2); an=p.get('sepatu',(0,0))[1-i]; shape(a,rot(O(*f),an,z)([(-6,-2),(3,-2),(10,3),(11,6),(-6,6)]),(250,246,236) if i else (190,186,190),OL2)
    B=lambda f,w: O(*(u*40*f+n*w)); g=p.get('lipat',0.)
    m=pmask(a,closed([B(-.08,-9),B(.3,-10),B(.8,-11),B(1.08,-5),B(1.08,5),B(.8,10+3*g),B(.45,11+(9+4*g)*br),B(.15,10+10*br),B(-.08,9)],min(.6,.6))); blob(a,m,SG,13*z)
    k=((XX-x)*u[0]+(YY-y)*u[1]<z*40*.13)&m; a[k]=P2(SK[3]) if br>.4 else P2(SG[2]); shape(a,[B(-.1,-9),B(.02,-9.5),B(.02,9+7*br),B(-.1,8+4*br)],P2(NV[2]))
    G=lambda a_,b_: HQ([(a_,b_)])[0]
    tub(a,[s,G(-3,8)],5*z,SK); blob(a,pmask(a,closed(HQ([(-13,-6),(0,-15),(12,-8),(13,2),(9,12),(-3,13),(-12,6)]))),SK,13*z,amb=.1)
    q=np.zeros((H,W),bool)
    for u_,v,r in ((-12,-4,6),(-11,-11,6),(-4,-16,7),(5,-15,6),(11,-10,4),(-14,2,4)): q|=ell(*G(u_,v),r*z,r*z)
    blob(a,q,HB,6*z); disk(a,*G(-5,3),2.6*z,4*z,P2(SK[2]),ol=OL2)
    if p.get('kedip'): line(a,HQ([(4,1),(7,-1),(10,1)]),0,DK)
    else: disk(a,*G(7,0),3.4*z,4*z,(255,253,248),ol=DK); disk(a,*G(8+p.get('look',0),.6),1.6*z,2.2*z,DK)
    line(a,HQ([(3,-6),(10,-7)]),0 if z<1.2 else 1,P2(HB[0])); line(a,HQ([(5,6),(13,6)]),1*z,P2(HB[1]))
    if p.get('ngos'): disk(a,*G(9,10),2.2*z,2*z,(120,26,44),ol=DK)
    else: line(a,HQ([(6,9),(10,9)]),0,(120,26,44))
    e,h=p['tangan'][0]; e,h=(p['siku'](s,G) if p.get('siku') else (O(*e),O(*h))); tub(a,[(s[0]-1*z,s[1]+5*z),e,h],4.8*z,SK); disk(a,*h,5*z,5*z,P2(SK[3]),ol=OL2)
def ember(tuang=0.,isi=1.):
    def g(a,x,y):
        Q=rot((x,y+2),tuang); shape(a,Q([(-10,2),(10,2),(8,20),(-8,20)]),(82,120,196),OL2); line(a,Q([(-6,5),(-5,18)]),1,(140,176,232)); line(a,Q([(-10,2),(0,-6),(10,2)]),0,(60,60,80)); isi>.1 and shape(a,Q([(-9,2),(9,2),(8,6),(-8,6)]),P2(LK[3]))
    return g
def lari(t,x,y,br=1.):
    """jogging di tempat"""
    p=t*2.4*2*math.pi; K=[]
    for o in (0,math.pi):
        q=p+o; hipk=.75*math.sin(q)+.25; kn=(24*math.sin(hipk),24*math.cos(hipk)); sh=hipk-max(0,1.35*math.cos(q)*-1)-.12; K.append((kn,(kn[0]+24*math.sin(sh),kn[1]+24*math.cos(sh))))
    T=[]
    for o in (math.pi,0): q=p+o; an=.7*math.sin(q); e=(6+14*math.sin(an),-34+15*math.cos(an)); T.append((e,(e[0]+13*math.cos(an*.9-.3),e[1]+13*math.sin(an*.9-.7))))
    return dict(cond=.12,kaki=K,tangan=T,perut=br,sepatu=(K[0][1][0]*-.012,K[1][1][0]*-.012))
def titisan(t,x,y): return x,y-3*abs(math.sin(t*2.4*2*math.pi))

# ---------------------------------------------------------------- kamar latihan, Bimo sit-up dari samping
@lru_cache(None)
def _kamar():
    a=cermin().copy(); D=R('30564e','3e6a5f','4f8072'); a[:]=D[np.clip(np.round(2.2-YY/260.+bayer(XX,YY)*.8),0,2).astype(int)]
    for y in range(24,400,38): a[y]=(48,84,75)
    m=YY>=404; F=R('5c3422','74462c','8c5a38'); a[m]=F[np.clip(np.round(2-(YY-404)/60.+bayer(XX,YY)*.8),0,2).astype(int)][m]; a[398:404]=(228,214,184); a[404:406]=(60,30,24)
    for i in range(-8,9): line(a,[(180+i*36,406),(180+i*66,476)],0,(70,40,28))
    shape(a,[(34,430),(312,430),(336,462),(18,462)],(40,96,120),(20,40,56)); shape(a,[(40,433),(308,433),(311,438),(37,438)],(74,140,160)); a[pmask(a,[(18,462),(336,462),(336,466),(18,466)])]=(24,60,80)
    # kalender penuh silang
    shape(a,rr(258,222,336,316,3),(250,246,232),(40,30,40)); shape(a,[(258,222),(336,222),(336,238),(258,238)],P2(SG[2])); huruf(a,298,231,'HARI 30',8,(255,250,240))
    for j in range(5):
        for i in range(6): x,y=265+i*12,246+j*13; line(a,[(x,y),(x+6,y+6)],0,(196,60,60)); line(a,[(x+6,y),(x,y+6)],0,(196,60,60))
    # poster impian di dinding kiri
    blob(a,pmask(a,rr(36,214,122,322,3)),WD,5); shape(a,[(42,220),(116,220),(116,316),(42,316)],(250,236,204)); g=(XX>=42)&(XX<116)&(YY>=220)&(YY<316)&(np.mod(np.arctan2(YY-268,XX-79)*8/math.pi,1)<.5); a[g]=(246,208,140)
    shape(a,closed([(63,240),(79,236),(95,240),(110,250),(104,268),(96,266),(92,292),(94,312),(64,312),(66,292),(62,266),(54,268),(48,250)]),P2(SK[3]),OL2); disk(a,79,231,8,9,P2(SK[3]),ol=OL2)
    for q in (-1,1):
        shape(a,rr(min(79+q*2,79+q*14),248,max(79+q*2,79+q*14),260,4),P2(SK[4]),P2(SK[1])); [shape(a,rr(min(79+q*2,79+q*10),265+v*13,max(79+q*2,79+q*10),275+v*13,2),P2(SK[4]),P2(SK[1])) for v in range(3)]
    d=YY>=472; tint(a,d&(np.clip((YY-472)/26.,0,1)+bayer(XX,YY)*.5>.3),(22,12,16),.72); return a
def kamar(t,k):
    """k 0 = rebah, 1 = duduk"""
    a=_kamar().copy(); z=1.55; c=lerp(-1.42,.12,k); hp=(150,438)
    tint(a,ell(150,447,112,6),(10,34,46),.45)
    u=np.array([math.sin(c),-math.cos(c)]); n=np.array([math.cos(c),math.sin(c)]); V=lambda f,w: tuple(float(v) for v in u*f+n*w)
    mini(a,*hp,dict(cond=c,kaki=[((30,-32),(50,-2)),((26,-33),(44,-3))],tangan=[(V(17,20),V(33,10)),(V(20,24),V(36,14))],perut=1.,lipat=k,kepala=lerp(-1.05,.12,k),tunduk=lerp(5,2,k),ngos=True,kedip=k<.3),z)
    return a
