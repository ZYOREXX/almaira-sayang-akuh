"""Episode 6: mitos olahraga malam bikin susah tidur.
Kasur lari melompati pagar -> gedung badan yang masih menyala -> 23 bintang jadi domba -> pagar 4 jam, 2 jam, mepet -> kasur lagi (berulang)."""
from tokoh import *
import kram as KR
from kram import label, keys, zoomed, back, merek
from merek import CREAM, DARK, font, shadowed
NW,NH,S=360,640,3; W3,H3=NW*S,NH*S
TOTAL=48.0
# ---------------------------------------------------------------- jadwal (detik)
LOMPAT=(.46,1.10); REM=(1.45,1.95); SEL_=(3.45,4.25)
MASUK=4.25; SOROT=(5.7,7.5,9.3); JEDA=11.2; PADAM=(12.0,12.8,13.6)          # sorot dan padam: jantung, suhu, otak
NAIK=(15.6,16.8); BINT=(17.0,19.3); GARIS=(19.3,20.4); JADI=20.5; TURUN=(25.4,26.4)
STOP=((27.6,30.4),(31.5,34.0),(35.0,40.6)); TABRAK=35.75; JAM=(37.0,37.6); GESER=(38.0,39.2); SAMPAI=41.6; NAIKSEL=(41.7,42.2)
MELEK=45.9; PAKAI=46.2; GAS=(46.4,47.0)
V=430.; CAD=2.4                                                              # laju lari kasur (px/detik), putaran kaki per detik
FX=(-1560,-1220,-880,560)                                                      # letak pagar di dunia; yang terakhir dilompati di hook
PAPAN=('4 JAM','2 JAM','MEPET')
def tempuh(t,a,b):                                                            # jarak dengan percepatan halus dari diam
    u=prog(t,a,b); return V*(b-a)*(u**3-u**4/2)+V*max(0,t-b)
DIAM=-tempuh(TOTAL,*GAS)
def off(t):
    if t<REM[0]: return V*t
    if t<TURUN[0]-1: u=prog(t,*REM); return V*REM[0]+V*(REM[1]-REM[0])*(u-u**3+u**4/2)
    if t<GAS[0]: return keys(t,[(TURUN[0],FX[0]-460),(STOP[0][0],FX[0]-250),(STOP[0][1],FX[0]-250),(STOP[1][0],FX[1]-250),(STOP[1][1],FX[1]-250),(STOP[2][0],FX[2]-250),(STOP[2][1],FX[2]-250),(SAMPAI,DIAM)])
    return DIAM+tempuh(t,*GAS)
BLN=(290,196,30)
# ---------------------------------------------------------------- 1 dan 6. kasur lari
def hook(t):
    """t 0..3.45 ; juga dipakai untuk akhir dengan t negatif"""
    o=off(t if t>=0 else TOTAL+t); a=bukit(t,o); run=t<REM[0]; br=prog(t,*REM)
    bulan(a,*BLN,'kaget' if t<REM[1] else 'biasa'); bukit_depan(a,o); j=prog(t,*LOMPAT); up=64*4*j*(1-j); pit=.05*math.sin(t*CAD*2*math.pi) if run else 0
    if 0<j<1: pit=-.26*math.cos(j*math.pi)
    if t>REM[0]: pit=.16*math.sin(br*math.pi)
    if run:
        for i in range(6): q=(t*3.1+i*.37)%1; y=150+i*42; xx=360-q*460; line(a,[(xx,y),(xx+40,y)],0,(150,190,214))
    pagar(a,FX[3]-o)
    x=165+(12*math.sin(br*math.pi) if t>REM[0] else 0); beat=abs(math.sin(t*math.pi*2.4))**6
    if run and up<4: debu(a,x-88,t)
    if t>REM[0] and t<REM[1]+.4: debu(a,x+104,t,1.5*(1-prog(t,REM[1],REM[1]+.4)))
    f=t>2.0; kasur(a,x,t*CAD,pit,up,1.,1.,'melek','o' if 0<j<1 else 'datar' if f else 'gigi',(1,0) if not f else (0,.1),1. if run else 1-br,t,1. if run else 1-ease(br),beat if t>REM[1] else 0)
    return a
def tidur(t):
    """kasur parkir di bukit; domba naik; lalu sepatunya keluar lagi"""
    o=off(t); a=bukit(t,o); bulan(a,*BLN,'tidur' if t<MELEK else 'kaget'); bukit_depan(a,o)
    pagar(a,FX[2]-o,PAPAN[2],False); pagar(a,FX[3]-o)
    bx=165+DIAM-o if t<GAS[0] else 165; k=back(prog(t,PAKAI,PAKAI+.25)); d=ease(prog(t,MELEK+.12,MELEK+.42)); g=prog(t,*GAS); w=t>=MELEK
    if t>GAS[0]: debu(a,bx-88,t,g)
    ph=(t-TOTAL)*CAD; kasur(a,bx,ph,.05*math.sin(ph*2*math.pi)*g,(3*(1-k) if t>PAKAI else 0),min(max(k,0),1.),d,'melek' if w else 'tidur','gigi' if w else 'senyum',(1,0) if t>GAS[0] else (0,0),g,t,ease(g))
    if t<MELEK: zzz(a,bx-62,GY-150,t)
    # domba
    if t<SAMPAI: h=_loncat(o); domba(a,130,GY,1.,o/62.,'biasa',h)
    else:
        u=prog(t,*NAIKSEL); x=lerp(130,196,ease(u)); y=lerp(GY,GY-112,ease(u)); f=prog(t,GAS[0],GAS[0]+.75)
        if f>0: x-=300*f*f+40*f; y=GY-112+(-90*f+230*f*f if f<.8 else 60)
        if x>-60: domba(a,x,y,1.,0,'tidur' if NAIKSEL[1]+.4<t<MELEK else 'melek' if w else 'senang',30*4*u*(1-u)+(6 if 0<f else 0),-.9*f)
    return a
# ---------------------------------------------------------------- 2. gedung badan
def gdg(t):
    def nyala(i): return 1-ease(prog(t,PADAM[i],PADAM[i]+.35))
    jj,su,ot=nyala(0),nyala(1),nyala(2); cep=2.4 if t<JEDA else 2.4-1.2*prog(t,JEDA,PADAM[0]); hid=1-prog(t,JEDA,PADAM[0])
    ph=2.4*min(t,JEDA)+max(0,t-JEDA)*1.2                                      # fase detak menyambung waktu melambat
    a=gedung(t,(ot,jj,su),ph/t,(ot,jj,su),lerp(.72,1,hid) if su>.99 else su*.72,hid)
    f=[prog(t,s,s+.25)*(1-prog(t,s+1.55,s+1.8)) for s in SOROT]; k=max(f)
    if k>0:                                                                   # sorot satu ruangan, yang lain meredup
        i=(1,2,0)[int(np.argmax(f))]; m=~((YY>=FL[i][0]-3)&(YY<FL[i][1]+3)&(XX>=RX0-4)&(XX<RX1+4)); m&=YY<480; tint(a,m,(14,16,44),.52*k); e=grow(grow(~m&(YY<480)))&m&(np.abs(YY-FL[i][0])<200); a[e]=mix((160,120,120),(255,226,140),k)
    if t>JEDA:
        u=prog(t,JEDA,NAIK[0]+.3); x=-40+400*u*.86; y=158-102*math.sin(u*math.pi*.68); q=a.copy(); bulan(q,x,y,24,'biasa'); m=YY<np.interp(XX[0],[0,26,28,40,90,180,270,320,332,334,359],[300,300,158,131,121,118,121,131,158,300,300]); a[m]=q[m]
        for i,z in enumerate(PADAM):
            if t>z+.6: zzz(a,214,(FL[(1,2,0)[i]][1])-34,t+i*.3)
    return a
# ---------------------------------------------------------------- 3. bintang
@lru_cache(None)
def _atas():
    a=np.zeros((H,W,3),np.uint8); lv=np.clip(np.round(YY/640*2+bayer(XX,YY)*.8),0,2).astype(int); a[:]=R('0a0c28','0c1032','10143a')[lv]
    d=(YY-(520-XX*.9))/70.; n=gauss(np.random.RandomState(3).rand(H,W),9); n=(n-n.min())/(n.max()-n.min()); k=np.exp(-d*d)*(.35+n*.9)+bayer(XX,YY)*.16; a[k>.55]=(26,28,74); a[k>.78]=(40,38,96); return a
def rasi(t):
    a=_atas().copy(); bintang(a,t,11,90,630); n=len(DB)
    g=prog(t,*GARIS)*n; f=prog(t,JADI,JADI+.25)
    if f<1:
        for i in range(n):
            if g>i: p,q=DB[i],DB[(i+1)%n]; k=min(1,g-i); line(a,[p,(lerp(p[0],q[0],k)+.01,lerp(p[1],q[1],k))],0,(140,176,226))
        for i,(x,y) in enumerate(DB):
            z=BINT[0]+(BINT[1]-BINT[0])*i/n; u=prog(t,z,z+.16)
            if u<=0: continue
            r=2.4+4*(1-prog(t,z,z+.3)); disk(a,x,y,r+3,r+3,(120,170,230),al=.3); line(a,[(x-r-2,y),(x+r+2,y)],0,(255,248,214)); line(a,[(x,y-r-2),(x,y+r+2)],0,(255,248,214)); disk(a,x,y,2.4,2.4,(255,252,232))
    if t>=JADI:
        u=back(prog(t,JADI,JADI+.35)); b=3*math.sin((t-JADI)*2.6); domba(a,168,352+b,1.95*max(u,.2),0,'senang' if t<JADI+1.6 else 'tidur')
        if t<JADI+.5:
            w=(t-JADI)/.5
            for i in range(14): q=i*2*math.pi/14; line(a,[(180+math.cos(q)*(90+60*w),290+math.sin(q)*(80+60*w)),(180+math.cos(q)*(98+86*w),290+math.sin(q)*(88+86*w))],1,(255,240,180))
        if t>JADI+2: zzz(a,262,246,t)
    return a
# ---------------------------------------------------------------- 4. pagar jam
def _loncat(o):
    for x in FX[:3]:
        u=(o+130-(x-62))/124.
        if 0<u<1: return 66*4*u*(1-u)
    return 0.
def pgr(t):
    o=off(t); a=bukit(t,o); j=ease(prog(t,*JAM))*(1-ease(prog(t,40.05,40.55))); mx,my,mr=lerp(BLN[0],180,j),lerp(BLN[1],226,j),lerp(BLN[2],44,j)
    bulan(a,mx,my,mr,'biasa',36*ease(prog(t,*GESER)) if j>.55 else None); bukit_depan(a,o); st=[s[0]<=t<s[1] for s in STOP]
    for i in range(3): pagar(a,FX[i]-o,PAPAN[i],i<2)
    if t<TURUN[1]:                                                            # domba jatuh dari langit
        u=prog(t,TURUN[1]-.55,TURUN[1]); domba(a,130,GY,1.,0,'senang',lerp(330,0,u*u)); return a
    if st[0]:
        u=t-STOP[0][0]; q=.5-.5*math.cos(u*2*math.pi/1.4); y=lerp(GY-74,GY-122,ease(q)); domba_tegak(a,118,GY,1.,'melek' if q>.4 else 'biasa',(96,y),(140,y)); barbel(a,118,y,56,.04*math.sin(u*11)*q); [disk(a,118+s*(30+8*((u*2+i*.3)%1)),GY-96-10*((u*2+i*.3)%1),2,3,(180,226,246),ol=(44,104,140)) for i in range(2) for s in (-1,1)]
    elif st[1]:
        u=(t-STOP[1][0])*2.38; w=10*math.sin(u*math.pi); domba_tegak(a,122,GY,1.,'senang',(92,GY-40+w*.8),(152,GY-40-w*.8),u)
    elif st[2]:
        if t<TABRAK:                                                          # ngebut sambil bawa barbel
            u=prog(t,STOP[2][0]+.15,TABRAK); x=lerp(130,198,u*u); domba(a,x,GY,1.,t*3.4,'melek'); barbel(a,x-2,GY-64,46,.12*math.sin(t*26)); debu(a,x-30,t,.7*u)
        elif t<40.0:
            u=prog(t,TABRAK,TABRAK+.45); x=lerp(198,116,1-(1-u)**2); domba(a,x,GY,1.,0,'pusing',34*4*u*(1-u),.0); barbel(a,lerp(196,70,u),GY-8-90*4*u*(1-u)*.6 if u<1 else GY-8,46,-5*u if u<1 else .0)
            if u<1: w=u; [line(a,[(222+math.cos(q)*(10+30*w),GY-44+math.sin(q)*(10+30*w)),(222+math.cos(q)*(18+40*w),GY-44+math.sin(q)*(18+40*w))],1,(255,226,120)) for q in np.arange(8)*math.pi/4+.3]
            else:
                for i in range(3): q=t*4+i*2.09; disk(a,x+27+math.cos(q)*20,GY-72+math.sin(q)*5,2.6,2.6,(255,226,120),ol=OL)
        else: barbel(a,70,GY-8,46); domba(a,lerp(116,130,prog(t,40.0,40.6)),GY,1.,0,'biasa')
    else:
        domba(a,130,GY,1.,o/62.,'biasa',_loncat(o)); x=70+(FX[2]-250)-o
        if t>STOP[2][1] and x>-60: barbel(a,x,GY-8,46)
    return a
# ================================================================ gabungan
def selimut(a,b,t):
    """selimut ditarik dari bawah ke atas menutup layar, lalu membuka adegan baru"""
    u=prog(t,*SEL_); w=9*np.sin(XX/17.+t*9)+5*np.sin(XX/41.-t*7); top=lerp(H+30,-420,ease(prog(u,0,.62)))+w; bot=lerp(H+460,-40,ease(prog(u,.36,1.)))+w[:,::-1]
    out=np.where((YY<top)[...,None],a,b); m=(YY>=top)&(YY<bot); f=np.clip(np.round(2.2+1.2*np.sin(XX/26.+YY/90.+t*8)+bayer(XX,YY)*.8),0,4).astype(int); v=YY-top
    out[m]=SEL[f][m]; ck=m&((np.mod(XX+6*np.sin(YY*.03),52)<8)|(np.mod(v,44)<7)); out[ck]=(out[ck]*.5+np.array([255,236,190])*.5).astype(np.uint8); e=m&((v<5)|(bot-YY<5)); out[e]=(255,244,214); out[m&((v<1)|(bot-YY<1))]=OL; k=1-.5*np.clip((YY-430)/60.,0,1); out[m]=(out[m]*k[m][:,None]).astype(np.uint8); return out
def geser(atas,bawah,k):
    """kamera naik: k 0 = bawah, 1 = atas"""
    s=int(round(k*H)); return np.concatenate([atas[H-s:],bawah[:H-s]])[:H] if s else bawah
def native(t):
    if t<SEL_[0]: return hook(t)
    if t<SEL_[1]: return selimut(hook(t),gdg(t),t)
    if t<NAIK[0]: return gdg(t)
    if t<NAIK[1]: return geser(rasi(t),gdg(t),ease(prog(t,*NAIK)))
    if t<TURUN[0]: return rasi(t)
    if t<TURUN[1]: return geser(rasi(t),pgr(t),1-ease(prog(t,TURUN[0],TURUN[1]-.1)))
    if t<STOP[2][1]: return pgr(t)
    return tidur(t)
YEL,COL,HOT,GRN=(255,214,96),(170,222,252),(255,160,130),(160,240,180)
def overlay(t,ov,d):
    L=lambda t0,t1,lines,x,y,**k: label(d,t,t0,t1,lines,x,y,None,**k)
    def big(s,x,y,size,col,plate=True):
        if plate: w=font(size).getlength(s)/2+12; h=size/2+10; d.rectangle((x*S-w,y*S-h,x*S+w,y*S+h),fill=DARK+(235,))
        shadowed(d,(x*S,y*S),s,font(size),1.,anchor='mm',col=col)
    if t<REM[0]+.1 or t>GAS[0]+.05: label(d,9 if t<9 else t,0 if t<9 else GAS[0]+.05,99,['OLAHRAGA MALAM =','SUSAH TIDUR?!'],180,101,None,size=48,plate=True,col=COL)
    if REM[0]+.1<=t<3.4: z=int(96*(1+.5*(1-prog(t,REM[0]+.1,REM[0]+.25)))); shadowed(d,(540,318),'MITOS!',font(z//8*8),1.,anchor='mm',col=YEL)
    L(2.05,3.42,['ASAL JAMNYA PAS'],180,134,size=32,plate=True)
    L(4.3,5.6,['BADAN HABIS OLAHRAGA'],180,99,size=32,plate=True)
    for s,x in zip(SOROT,(['JANTUNG MASIH NGEBUT'],['SUHU BADAN MASIH TINGGI'],['OTAK MASIH MELEK'])): L(s,s+1.75,x,180,99,size=32,plate=True,col=HOT)
    L(JEDA,13.9,['KASIH JEDA,','BIAR SEMUA ADEM'],180,96,size=32,plate=True,col=COL); L(14.0,NAIK[0]+.1,['BARU SIAP TIDUR'],180,99,size=32,plate=True,col=GRN)
    if BINT[0]<=t<JADI: n=min(23,1+int(prog(t,*BINT)*23)); big(str(n),180,108,96,YEL); L(BINT[0],JADI,['STUDI DIGABUNG'],180,140,size=32,plate=True)
    L(JADI+.1,22.9,['UMUMNYA OLAHRAGA MALAM','NGGAK NGERUSAK TIDUR'],180,110,size=32,plate=True,col=GRN); L(23.0,TURUN[0]+.1,['TIDUR DALAM MALAH','NAIK DIKIT, +1,3 POIN'],180,110,size=32,plate=True,col=YEL)
    L(26.1,27.7,['JADI, BERHENTI','JAM BERAPA?'],180,104,size=32,plate=True)
    L(STOP[0][0]+.1,30.5,['LATIHAN SUPER BERAT:','4 JAM SEBELUM TIDUR'],180,104,size=32,plate=True)
    L(STOP[1][0]+.1,34.1,['RINGAN SAMPAI SEDANG:','2 JAM JUGA AMAN'],180,104,size=32,plate=True)
    L(TABRAK,37.0,['NGE-GAS MEPET TIDUR?','BISA KEGANGGU'],180,104,size=32,plate=True,col=HOT)
    if JAM[1]<=t<40.1:
        L(JAM[0]+.2,40.1,['SUPER BERAT, 2 JAM SEBELUM:'],180,99,size=32,plate=True); big('+%d MENIT'%round(36*ease(prog(t,*GESER))),180,126,64,YEL)
        L(37.7,40.1,['TIDURNYA LEBIH TELAT','DARI YANG LATIHAN RINGAN'],180,157,size=24,plate=True)
    L(42.1,45.8,['BERAT: 4 JAM SEBELUM TIDUR'],180,102,size=32,plate=True,col=COL); L(42.7,45.8,['RINGAN-SEDANG: 2 JAM CUKUP'],180,124,size=32,plate=True,col=GRN)
    L(42.3,45.8,['SUMBER: STUTZ 2019, FRIMPONG 2021, LEOTA 2025'],180,144,size=16,plate=True)
def frame(t):
    big=Image.fromarray(native(t)).resize((W3,H3),Image.NEAREST).convert('RGBA'); ov=Image.new('RGBA',(W3,H3),(0,0,0,0)); d=ImageDraw.Draw(ov)
    overlay(t,ov,d); merek.mark(ov); return Image.alpha_composite(big,ov).convert('RGB')
