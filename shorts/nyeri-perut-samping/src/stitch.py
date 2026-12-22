"""Episode 3: nyeri perut samping saat lari (side stitch).
Lintasan -> isi perut -> kantor Pak Diafragma (teori lama) -> dites -> selaput perut (dugaan terkuat) -> cara mencegah dan meredakan -> lintasan."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw
from bentuk import clamp, prog, ease, lerp, stroke, disk, shape, line, spline, mix, OL
import pelari as P, dalam as D, kantor as K
from kram import label, keys, mixim, zoomed, back, merek
from merek import CREAM, DARK, font, shadowed
NW,NH,S=360,640,3
W,H=NW*S,NH*S
TOTAL=48.0; CAD=1.45; JALAN=.70                                        # langkah: 1,45 putaran = 2,9 langkah per detik
# ---------------------------------------------------------------- jadwal (detik)
STAB,POOF=1.6,3.1; JABS=(1.6,2.02)
DIVE=(4.6,5.6); OFFICE=(8.3,9.2); BUSY=13.2; CRAMP=17.7
HITS=(19.3,19.75,20.2,20.65,21.1,21.55,22.0); TEST=22.6; WALL=(27.5,28.4); FULL=(33.7,34.5); GULP=(35.0,35.6,36.2)
OUT2=(39.0,39.8); CALM=(42.2,42.9); OUT3=(45.0,45.6); GO=46.9
SCENE_CUTS=(DIVE,OFFICE,WALL,FULL,OUT2,CALM,OUT3)
# ---------------------------------------------------------------- napas
RATE=[(4.6,1.15),(8.3,1.15),(8.9,.5),(13.2,.5),(17.6,1.9),(17.7,0),(22.6,0),(22.7,.62),(27.5,.62),(33.7,.7),(39,.7),(42.3,.36),(48,.36)]
_T=np.arange(0,TOTAL+.01,1/240); _PH=np.cumsum([keys(t,RATE) for t in _T])/240; _PH-=np.interp(9.2,_T,_PH)
def phase(t): return float(np.interp(t,_T,_PH))
def breath(t):
    if CRAMP<=t<TEST: return .30*math.exp(-(t-CRAMP)*5)+.12
    return .5-.5*math.cos(2*math.pi*phase(t))
def jolt(t): return 7*max(0,math.sin(2*math.pi*2*CAD*t))**1.5
def steps(a,b): return [k/(2*CAD) for k in range(int(a*2*CAD)-1,int(b*2*CAD)+2) if a<=k/(2*CAD)<b]
# ---------------------------------------------------------------- 1. lintasan
def needle(a,tip,al,t):
    d=np.array([math.cos(.30),math.sin(.30)]); n=np.array([-d[1],d[0]]); t0=np.array(tip)
    th=spline([tuple(t0-d*(128+k*17)+n*(9*math.sin(k*1.4+t*7))*min(1,k/2)+np.array([0,k*k*.7])) for k in range(8)]); stroke(a,th,1,(224,72,66),OL)
    shape(a,[tuple(t0),tuple(t0-d*26+n*3),tuple(t0-d*132+n*4.4),tuple(t0-d*138),tuple(t0-d*132-n*4.4),tuple(t0-d*26-n*3)],(178,190,206),OL)
    stroke(a,np.linspace(t0-d*12-n*.5,t0-d*112-n*1.6,170),0,(244,250,255)); stroke(a,np.linspace(t0-d*122,t0-d*131,16),1,(56,40,64))
def pain(a,c,t,k):
    for i in range(10):
        an=i*math.pi/5+.2; r=23+3*math.sin(t*9+i*2); l=(6 if i%2 else 10)*k
        if l>1.5: v=np.array([math.cos(an),math.sin(an)]); stroke(a,np.linspace(np.array(c)+v*r,np.array(c)+v*(r+l),int(l*2)+2),1,(255,236,120),OL)
def puff(a,x,y,u):
    for i,(dx,dy) in enumerate(((0,0),(9,-4),(17,2))):
        r=(2+5*u)*(1-.15*i); disk(a,x+dx+u*26,y+dy-u*7,r,r*.8,(244,252,248),al=.75*(1-u))
# hitungan langkah: satu fase mulus untuk lari, berhenti, jalan pelan, lalu lari lagi. Lintasan bergeser mengikuti langkahnya
def _laju(t):
    """(putaran per detik, porsi lari 0..1)"""
    if t<30: k=1-ease(prog(t,STAB,STAB+.6)); return CAD*k,1.
    k=ease(prog(t,GO-.15,GO+.75)); return lerp(JALAN,CAD,k),k
_R=np.array([_laju(t) for t in _T]); _V=_R[:,0]*(P.WALK_V+(P.JOG_V-P.WALK_V)*_R[:,1]); _h=len(_T)*30//int(TOTAL)
def _jumlah(v):                                                         # awal dihitung dari 0, akhir dihitung mundur dari ujung video
    c=np.concatenate([[0],np.cumsum((v[1:]+v[:-1])/2)])/240; return np.where(_T<30,c,c-np.interp(TOTAL,_T,c))
_F,_G=_jumlah(_R[:,0]),_jumlah(_V)
def fase(t): return float(np.interp(t,_T,_F))
def geser(t): return float(np.interp(t,_T,_G))
def langkah(a,b):                                                       # saat telapak mendarat
    k=np.floor(_F*2+1e-6); i=np.nonzero(np.diff(k)>0)[0]+1; return [float(_T[n]) for n in i if a<=_T[n]<b]
def outside(t):
    if t<DIVE[1]+.1:
        if t<STAB:
            a,J=P.scene(geser(t),P.jog(fase(t)),'lari'); c=J['spot']
            if t>STAB-.3: needle(a,c-np.array([math.cos(.3),math.sin(.3)])*lerp(210,8,ease(prog(t,STAB-.3,STAB))),1,t)
            return a,c
        q=ease(prog(t,STAB,STAB+.55)); po=P.pain(.5-.5*math.cos(2*math.pi*.95*(t-STAB-.3)))
        hit=sum(math.exp(-(t-j)*5)*math.sin(min(1,(t-j)*9)*math.pi/2) for j in JABS if t>=j)     # tersentak lalu mereda, bukan bergetar
        po=dict(po,lean=po['lean']+.10*hit,ht=po['ht']-.12*hit); a,J=P.scene(geser(t),P.blend(P.jog(fase(t)),po,q),'sakit'); c=J['spot']
        if t<POOF:
            far=min(abs(t-j) for j in JABS); r=8+30*ease(clamp(far/.18)) if t<JABS[-1]+.18 else 38+6*math.sin((t-JABS[-1]-.18)*6)
            needle(a,c-np.array([math.cos(.3),math.sin(.3)])*r,1,t)
        elif t<POOF+.45:
            u=prog(t,POOF,POOF+.45)
            for lay,col in ((3,(204,226,224)),(0,(250,250,242))):
                for i in range(8):
                    rr=(10+7*((i*5)%8)/8)*(1-u)**.7; x=c[0]-92+(i-3.5)*13+u*(i-3.5)*7; y=c[1]-26+(i-3.5)*4+9*math.sin(i*2.6)-u*(10+(i*3)%7)+lay
                    if rr>1: disk(a,x,y,rr,rr*.82,col)
        k=max([math.exp(-(t-j)*5) if t>=j else 0 for j in JABS]+[.55+.25*math.sin(t*6)]); pain(a,c,t,k)
        hx,hy=J['head']
        for i in range(5):
            u=(t*.9+i*.41)%1; an=-2.5+i*.45; x=hx+math.cos(an)*(36+u*22); y=hy-6+math.sin(an)*(34+u*16)+u*u*24
            if u<.8*q: disk(a,x,y,2,3,(196,236,250),ol=(44,104,140))
        return a,c
    k=_laju(t)[1]; f=fase(t); b=breath(t); po=P.stand(f)
    if k>0: po=P.blend(po,P.jog(f),k)
    a,J=P.scene(geser(t),po,'tiup' if b<.5 and k==0 else 'lari',b*(1-k)); c=J['spot']; u=(phase(t)%1-.5)/.5
    if 0<u<1 and k==0: puff(a,J['mouth'][0]+3,J['mouth'][1],u)
    if t<OUT3[0]: pain(a,c,t,.7*(1-prog(t,41.2,42.4)))
    return a,c
# ---------------------------------------------------------------- 2. isi perut
def glass(a,x,y):
    shape(a,[(x-13,y-18),(x+13,y-18),(x+9,y+18),(x-9,y+18)],(226,240,244),OL); shape(a,[(x-11,y-9),(x+11,y-9),(x+8,y+15),(x-8,y+15)],(250,164,50)); shape(a,[(x-11,y-9),(x+11,y-9),(x+11,y-6),(x-11,y-6)],(255,206,104))
    line(a,[(x+2,y+6),(x+9,y-30),(x+18,y-34)],1,(230,84,76),OL); disk(a,x-12,y-18,8,8,(252,188,60),ol=OL); disk(a,x-12,y-18,5.5,5.5,(255,226,130)); line(a,[(x-4,y-3),(x-5,y+10)],0,(255,226,150))
def bowl(a,x,y):
    disk(a,x,y-4,19,12,(250,248,238),ol=OL); 
    for i in range(12): disk(a,x-14+i*2.6,y-8-5*math.sin(i/11*math.pi)+(i%3),1.4,1,(222,214,200))
    disk(a,x+6,y-13,7,4,(214,120,60),ol=OL); disk(a,x-7,y-12,5,3,(110,176,84),ol=OL)
    shape(a,[(x-22,y-2),(x+22,y-2),(x+14,y+15),(x-14,y+15)],(74,140,190),OL); shape(a,[(x-21,y),(x+21,y),(x+20,y+4),(x-20,y+4)],(146,200,226))
def inside(t):
    if t<20:
        return D.panel(breath(t),jolt(t),.1,.5+.5*math.sin(t*9),t)
    f=sum(ease(prog(t,g,g+.35)) for g in GULP)/3; a=D.panel(breath(t),jolt(t)*(1-.6*prog(t,36.6,37)),f,f*(.7+.3*math.sin(t*9)),t)
    for i,g in enumerate(GULP):
        if g-.75<t<g+.12:
            u=prog(t,g-.75,g+.1); x=lerp((180,262,214)[i],262,ease(u)); y=lerp(176,350,u*u) 
            (bowl if i==1 else glass)(a,x,y+(1-u)*4*math.sin(t*8))
    return a
# ---------------------------------------------------------------- 3. kantor
def last_hit(t):
    h=[x for x in HITS if x<=t]; return t-h[-1] if h else 9.
def screen_y(t): return lerp(-170,107,back(prog(t,TEST,TEST+.45)))-300*ease(prog(t,WALL[0]-.35,WALL[0]))
def monitor(a,t):
    """layar tes besar turun dari atas: tarikan napas dan sinyal listrik otot"""
    y=screen_y(t); x0,x1=52,336
    for x in (90,298): line(a,[(x,-4),(x,y)],2,(150,156,176),OL)
    shape(a,[(x0,y),(x1,y),(x1,y+142),(x0,y+142)],(74,80,106),OL); shape(a,[(x0+3,y+3),(x1-3,y+3),(x1-3,y+7),(x0+3,y+7)],(118,126,156)); shape(a,[(x0+7,y+9),(x1-7,y+9),(x1-7,y+134),(x0+7,y+134)],(12,30,38),(30,34,50))
    for k in range(1,9): 
        xx=int(x0+7+k*30); 
        if y>-120: a[max(0,int(y+10)):max(0,int(y+134)),xx]=(20,48,56)
    ym=int(y+73)
    if ym>0: a[ym:ym+1,x0+8:x1-7]=(44,84,92)
    X=np.arange(x0+12,x1-12); lim=x0+12+(t-TEST-.4)*150
    def trace(f,yy,c,t0):
        u=X[X<x0+12+max(0,t-t0)*190]
        if len(u): stroke(a,np.stack([u,yy-f(u)],1).astype(float),1,c); disk(a,u[-1],yy-f(u[-1:])[0],3,3,(255,255,240)) if len(u)<len(X) else None
    trace(lambda u:15*np.sin((u-x0)*.085),y+50,(112,232,180),TEST+.55)
    trace(lambda u:1.2*np.sin(u*1.9)*np.sin(u*.37),y+111,(255,206,96),TEST+1.75)
def office(t):
    a=K.room().copy(); b=breath(t); K.lungs(a,b); calm=t>41
    jit=(0,0); face='kerja'; paper=.12; cups=1; tired=0; tilt=0; x=150; L=Rr=None; look=(.25*math.sin(t*.9),-.3); sq=b; mode='napas'; ropes=True; hour=8.2+.25*(t-9.2)
    if t>=BUSY and not calm:
        k=prog(t,BUSY,CRAMP); paper=lerp(.12,1.,k); cups=1+int(k*4.6); tired=k; hour=9.2+ease(k)*13.6; face='capek' if k>.42 else 'kerja'; look=(0,0)
    if CRAMP<=t<TEST:
        ropes=t<CRAMP+.2; sq=.1; mode='kacau'
        if t<HITS[0]-.25:
            u=prog(t,CRAMP,CRAMP+.25); face='kram'; jit=(math.sin(t*70)*2.4,abs(math.sin(t*50))*-1.6); tilt=.10*math.sin(t*23)*u; x=lerp(150,140,u); L=(x-46,404+3*math.sin(t*40)); Rr=(x+34,430+3*math.cos(t*44))
        else:
            q=ease(prog(t,HITS[0]-.25,HITS[0]-.05)); x=lerp(140,119,q); s=last_hit(t); nx=min([h-t for h in HITS if h>t]+[9.])
            up=clamp(s/.16) if nx>.14 else clamp(nx/.10); e=ease(up)                 # tangan mundur, lalu menghantam tepat di waktunya
            if t<HITS[0]-.12: e=1
            L=(lerp(49,74,e),lerp(372,300,e)); Rr=(x+30,432); face='marah'; tilt=lerp(-.13,.03,e); jit=(math.sin(t*60)*.8,0)
    if TEST<=t<41:
        x=150; paper=1; cups=5; tired=.8; hour=22.8; face='kaget'; ropes=False; sq=b*.7; look=(0,-.9) if t<25.6 else (0,0)
        L,Rr=(x-74,428),(x+74,428)
        if t>=25.7: e=back(prog(t,25.7,25.95)); L=(x-70-6*e,lerp(428,366,e)); Rr=(x+70+6*e,lerp(428,366,e))
        mode='x'
    if calm: face='lega'; hour=17; cups=1; paper=0
    if not TEST<=t<41: K.clock(a,78,248,hour)
    if ropes:
        yy=300+34*b; K.ropes(a,x,yy,b); L,Rr=(x-22,yy),(x+22,yy)
    elif CRAMP<=t<TEST:                                    # gagang terlepas, menggantung
        yy=250+30*math.exp(-(t-CRAMP)*2.2)*math.cos((t-CRAMP)*9); K.ropes(a,182,yy,b)
    K.desk(a,paper,cups,t=t,mode='napas' if mode=='napas' else 'x')
    if TEST<=t<41:
        yy=screen_y(t)+140                                                 # kabel ikut naik turun bersama layar
        for s,c in ((-1,(112,232,180)),(1,(255,206,96))): line(a,[(x+s*41,372),(x+s*58,lerp(372,yy,.33)),(x+s*50,lerp(372,yy,.72)),(x+s*66,yy)],1,c,OL)
    K.pak(a,x,sq=sq,face=face,L=L,Rr=Rr,tilt=tilt,look=look,jit=jit,tired=tired,patch=TEST<=t<41)
    if BUSY+1.6<t<HITS[0]: K.sweat(a,x,372,t,3+int(4*prog(t,BUSY+1.6,CRAMP)))
    if HITS[0]<=t<TEST: s=last_hit(t); K.bang(a,47,372,1-s/.26) 
    if TEST<=t<41: monitor(a,t)
    return a
OZ=[(9.2,1.0),(13.0,1.0),(17.4,1.24),(17.8,1.42),(19.0,1.42),(19.4,1.2),(22.3,1.2),(22.6,1.0),(48,1.0)]
def office_view(t):
    z=keys(t,OZ); cx=keys(t,[(13,180),(17.6,160),(19,150),(19.4,120),(22.5,120),(22.6,180)]); cy=keys(t,[(13,320),(17.6,352),(22.5,352),(22.6,320)])
    if CRAMP<=t<TEST:
        s=last_hit(t); k=5*math.exp(-s*14) if t>=HITS[0] else 2.4*math.exp(-(t-CRAMP)*3); cx+=k*math.sin(t*90); cy+=k*math.cos(t*77)
        z=max(z,1.04)
    w,h=NW/z,NH/z; return clamp(cx-w/2,0,NW-w),clamp(cy-h/2,0,NH-h),z
def crop(img,v):
    x,y,z=v
    return img if z<=1.001 else np.array(Image.fromarray(img).resize((NW,NH),Image.NEAREST,box=(x,y,x+NW/z,y+NH/z)))
# ---------------------------------------------------------------- 4. selaput perut
RUB0=28.0
def heat(t): return ease(prog(t,29.4,32.2))
def rub(t):
    j=math.sin(2*math.pi*CAD*2*t*.5); sl=20*math.sin(2*math.pi*CAD*t)
    pr=lerp(.35,1.,prog(t,28.6,30.4)); st=[s for s in steps(28.9,WALL[1]+6)]
    pul=[(t-s)/.55 for s in st if 0<=t-s<=.55 and s>29.3]
    return D.rub(sl,pr,heat(t),t,pul)
# ---------------------------------------------------------------- gabungan
def native(t):
    def dive(a,b,ca,cb,k0,k1,za,zb):                                      # masuk lewat lingkaran, seperti episode 2
        e=ease(prog(t,k0,k1)); A=zoomed(a,math.exp(math.log(za)*e),(lerp(180,ca[0],min(1,e*1.6)),lerp(320,ca[1],min(1,e*1.6)))); B=zoomed(b,math.exp(math.log(zb)*(1-e)),cb)
        return mixim(A,B,prog(e,.35,.85))
    if t<DIVE[0]:
        a,c=outside(t)
        if t>3.9: P.O.brackets(a,(int(c[0]),int(c[1])),lerp(54,33,ease(prog(t,3.9,4.25))))
        return a
    if t<DIVE[1]: a,c=outside(t); P.O.brackets(a,(int(c[0]),int(c[1])),33); return dive(a,inside(t),c,(90,350),*DIVE,6,2.0)
    if t<OFFICE[0]: return inside(t)
    if t<OFFICE[1]: return dive(inside(t),crop(office(t),office_view(t)),(112,322),(150,400),*OFFICE,7,2.2)
    if t<WALL[0]: return crop(office(t),office_view(t))
    if t<WALL[1]: return dive(office(t),rub(t),(43,372),(150,330),*WALL,8,2.0)
    if t<FULL[0]: return rub(t)
    if t<FULL[1]: e=ease(prog(t,*FULL)); return mixim(zoomed(rub(t),1.,(180,320)),zoomed(inside(t),math.exp(math.log(4)*(1-e)),(lerp(180,60,1-e),lerp(320,420,1-e))),prog(e,.05,.6))
    if t<OUT2[0]: return inside(t)
    if t<OUT2[1]: e=ease(prog(t,*OUT2)); b,c=outside(t); return mixim(zoomed(inside(t),lerp(1,2,e),(120,360)),zoomed(b,math.exp(math.log(5)*(1-e)),(lerp(180,c[0],min(1,(1-e)*1.6)),lerp(320,c[1],min(1,(1-e)*1.6)))),prog(e,.1,.6))
    if t<CALM[0]: return outside(t)[0]
    if t<CALM[1]: a,c=outside(t); return dive(a,office(t),c,(150,400),*CALM,6,2.0)
    if t<OUT3[0]: return office(t)
    if t<OUT3[1]: return mixim(office(t),outside(t)[0],prog(t,*OUT3))
    return outside(t)[0]
# ================================================================ teks
YEL,GRN,RED=(255,214,96),(150,236,190),(255,150,124)
def overlay(t,ov,d):
    def mk(a,b,k,s):
        if a<=t<b: merek.time_marker(ov,k,s)
    L=lambda t0,t1,lines,x,y,target=None,**k: label(d,t,t0,t1,lines,x,y,target,**k)
    L(1.8,3.1,['KAYAK','DITUSUK JARUM?'],92,112,size=32,plate=True)
    L(3.2,4.7,['TENANG, BUKAN','GUNA-GUNA.'],92,112,size=32,plate=True)
    # isi perut
    b=breath(t); L(5.7,8.25,['PARU'],96,150,None,plate=True)
    L(6.2,8.25,['DIAFRAGMA','= OTOT NAPAS'],196,236,(180,319+18*b+jolt(t)),col=RED,plate=True)
    # kantor
    mk(9.2,BUSY,'>','BARU MULAI LARI'); mk(BUSY,CRAMP,'>>','NGOS-NGOSAN')
    L(9.7,12.9,['TUGASNYA: NARIK NAPAS'],196,132,None,plate=True)
    L(14.3,17.3,['LEMBUR TANPA JEDA'],196,132,None,plate=True)
    L(17.8,19.1,['KRAM!'],190,140,None,size=48,col=YEL)
    L(19.3,22.45,['TEORI LAMA:','DIAFRAGMA KRAM'],196,132,None,size=32,plate=True)
    # tes
    if t<WALL[0]-.35:
        mk(TEST,WALL[0]-.3,'>','DITES SAAT NYERI')
        L(TEST+.9,WALL[0]-.35,['TARIKAN NAPAS: TETAP KUAT'],194,127,None,size=24,col=GRN)
        L(TEST+2.1,WALL[0]-.35,['SINYAL OTOT: TIDAK KRAM'],194,191,None,size=24,col=YEL)
        L(25.7,WALL[0]-.35,['SEPERTINYA','BUKAN DIA'],182,284,None,size=32,plate=True)
    # selaput perut
    L(28.6,30.7,['SELAPUT','DINDING PERUT'],90,150,(178,222),col=YEL,plate=True)
    L(29.3,30.7,['ORGAN IKUT','TERGUNCANG'],290,196,(236,262),plate=True)
    L(30.8,33.8,['DUGAAN TERKUAT:','SELAPUTNYA IRITASI'],180,150,None,size=32,plate=True)
    L(31.9,33.8,['(MASIH DITELITI)'],180,189,None,size=24,plate=True)
    # mencegah
    L(34.5,36.5,['PERUT PENUH','= LEBIH GAMPANG NYERI'],180,112,None,plate=True)
    L(36.6,39.05,['2 JAM SEBELUM LARI,','JANGAN MAKAN BANYAK'],180,108,None,size=32,plate=True)
    # meredakan
    L(39.6,42.3,['PELANKAN LARI'],78,130,None,plate=True)
    L(40.4,42.3,['TEKAN SISI','YANG NYERI'],78,160,None,plate=True)
    L(42.8,45.1,['NAPAS DALAM,','PELAN-PELAN'],196,128,None,size=32,plate=True)
    L(45.3,47.3,['SERING KAMBUH?','CEK KE DOKTER.'],180,82,None,size=32,plate=True)
    L(45.4,47.5,['SUMBER: MORTON &','CALLISTER 2006,','2008, 2015'],86,140,None,size=24,plate=True)
def frame(t):
    big=Image.fromarray(native(t)).resize((W,H),Image.NEAREST).convert('RGBA'); ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    overlay(t,ov,d); merek.mark(ov); return Image.alpha_composite(big,ov).convert('RGB')
