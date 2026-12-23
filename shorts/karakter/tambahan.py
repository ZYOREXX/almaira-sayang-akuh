"""Tambahan untuk panduan gabungan (23 Des 2026): Coach Fit dan warga tubuh, digambar dengan gaya tim.py
(mata bulat besar, garis tepi tegas, arsiran bervolume). Kanvas 360x640, diperbesar x3.

Pakai: sys.path ke folder ini, lalu
    tambahan.coach(a, mood='khas')                 # x, y = tengah kepala; mood: biasa, senang, kaget, khas (kedip + jempol)
    tambahan.eri(a, 120, 300, mood='senang')       # warga tubuh: eri, serat, neu, lakta; k = besar (1 = tinggi wajah standar)
"""
import os, sys, math
_DIR = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _DIR)
from tim import *

# ---------------------------------------------------------------- COACH FIT: maskot channel, sama dengan banner YouTube
CS = R('5a2c1e', '7e4430', 'a4613e', 'c47e52', 'dc9c6c', 'f2bc8c')      # kulit sawo matang
CH = R('0c0a14', '16121e', '221c2c', '342c40')                          # rambut hitam
CW = R('8c96ae', 'b4bccc', 'd8dce6', 'eef0f6', 'ffffff')                # kaus putih
CM = R('6a1226', '8e1a2c', 'b82434', 'dc3a44', 'f26a5e')                # merah: ikat kepala, strip, celana training
CP = R('5a6070', '8a92a4', 'b8c0ce', 'e4e8f0')                          # peluit perak
def coach(a, x=180, y=240, mood='biasa', look=(0, 0), kedip=False, napas=0.):
    n = napas
    for q in (-1, 1):                                                     # celana training merah, strip putih
        tub(a, [(x + q * 30, y + 266), (x + q * 33, y + 420)], 33, CM); line(a, [(x + q * 58, y + 262), (x + q * 63, y + 420)], 2, P2(CW[3]))
    tub(a, [(x - 78, y + 116 - n), (x - 120, y + 176), (x - 76, y + 226)], 18, CS)          # tangan kiri di pinggang
    jempol = mood == 'khas'
    if jempol: tub(a, [(x + 78, y + 120 - n), (x + 120, y + 150), (x + 112, y + 82)], 18, CS)
    else: tub(a, [(x + 78, y + 118 - n), (x + 120, y + 176), (x + 76, y + 226)], 18, CS)
    T = pmask(a, closed([(x - 26, y + 82 - n), (x + 26, y + 82 - n), (x + 72, y + 94 - n), (x + 90, y + 122 - n), (x + 80, y + 180), (x + 80, y + 236), (x + 66, y + 266), (x, y + 272), (x - 66, y + 266), (x - 80, y + 236), (x - 80, y + 180), (x - 90, y + 122 - n), (x - 72, y + 94 - n)]))
    blob(a, T, CW, 38)
    for yy, h in ((y + 150, 8), (y + 164, 3)):                           # strip merah di dada
        m = T & (YY >= yy) & (YY < yy + h); a[m] = P2(CM[3]); a[T & (YY == yy + h)] = P2(CM[1])
    [lengan(a, T, [(x + q * 70, y + 114 - n), (x + q * 86, y + 128 - n), (x + q * 102, y + 146 - n)], 23, CW, 38) for q in (-1, 1)]
    for q in (-1, 1): line(a, [(x + q * 124, y + 136 - n), (x + q * 110, y + 160 - n), (x + q * 92, y + 170 - n)], 2, P2(CM[3]))   # manset merah
    kepalan(a, x - 74, y + 228, CS, 12)
    leher(a, x, y, CS, 22, 84 - n)
    line(a, [(x - 24, y + 90 - n), (x - 12, y + 126 - n), (x, y + 140 - n)], 1, P2(CM[3])); line(a, [(x + 24, y + 90 - n), (x + 12, y + 126 - n), (x, y + 140 - n)], 1, P2(CM[3]))   # tali peluit
    blob(a, pmask(a, rr(x - 14, y + 136 - n, x + 12, y + 152 - n, 6)), CP, 7); disk(a, x + 4, y + 144 - n, 3.4, 3.4, DK)
    if jempol:
        kepalan(a, x + 110, y + 86, CS, 13); tub(a, [(x + 104, y + 74), (x + 104, y + 56)], 6, CS)
    else: kepalan(a, x + 74, y + 228, CS, 12)
    telinga(a, x, y, 47, CS)
    raut(a, x, y, [(0, -46), (34, -40), (47, -8), (46, 22), (36, 46), (15, 57)], CS)
    wajah(a, x, y, CS, P2(CH[0]), mood, look, kedip, tebal=3, jarak=19, sebelah=True)
    # rambut hitam jabrik dan ikat kepala merah tanpa ekor
    duri = [(x - 54, y - 12)]
    for i, u in enumerate(range(-48, 54, 12)): duri += [(x + u, y - 52 - (i % 2) * 4 - (6 if abs(u) < 30 else 0)), (x + u + 6, y - 78 + abs(u) * .35 - (i % 2) * 6)]
    duri += [(x + 54, y - 12), (x + 40, y - 26), (x, y - 34), (x - 40, y - 26)]
    blob(a, pmask(a, closed(duri, .4)), CH, 16)
    for q in (-1, 1): blob(a, ell(x + q * 45, y - 18, 5, 9), CH, 5)
    band = pmask(a, closed([(x - 52, y - 40), (x, y - 50), (x + 52, y - 40), (x + 51, y - 26), (x, y - 35), (x - 51, y - 26)])); blob(a, band, CM, 7)
    line(a, [(x - 46, y - 40), (x, y - 47), (x + 46, y - 40)], 0, P2(CM[4]))

# ---------------------------------------------------------------- warga tubuh: wajah gaya tim.py, bisa diperkecil
def wajah_k(a, x, y, k=1., mood='biasa', look=(0, 0), kedip=False, AL=DK, pipi=(242, 146, 122)):
    """wajah gaya tim.py dengan skala k (1 = ukuran wajah tokoh manusia)"""
    rx, ry, jr = 14 * k, 15 * k, 20 * k; w = max(0, int(round(k)) - 1)
    for q in (-1, 1):
        ex, ey = x + q * jr, y + 2 * k; s = 1.14 if mood == 'kaget' else 1.
        if kedip: line(a, [(ex - rx + 2, ey + 2), (ex, ey + 7 * k), (ex + rx - 2, ey + 2)], w + 1, DK)
        else:
            disk(a, ex, ey, rx * s, ry * s, PUT, ol=DK); u, v = ex + look[0] * 4 * k, ey + k + look[1] * 4 * k; r = .36 if mood == 'kaget' else .56
            disk(a, u, v, rx * r, ry * r, (66, 36, 40)); disk(a, u, v + .5, rx * r * .55, ry * r * .62, DK); disk(a, u + 2.6 * k, v - 3.4 * k, max(1, 2 * k), max(1, 2 * k), (255, 255, 255))
        t = ey - ry; B = {'biasa': ((-11, -6), (1, -9), (12, -5)), 'senang': ((-11, -7), (1, -12), (12, -8)), 'kaget': ((-11, -13), (1, -16), (12, -10)), 'sakit': ((-11, -12), (1, -8), (12, -3))}.get(mood, ((-11, -6), (1, -9), (12, -5)))
        line(a, [(ex + q * u_ * k, t + v_ * k) for u_, v_ in B], w + 1, AL)
        if pipi is not None: disk(a, x + q * (jr + 14 * k), y + 23 * k, 7 * k, 4.4 * k, pipi)
    Y = y
    if mood == 'kaget': disk(a, x, Y + 39 * k, 8 * k, 9 * k, (120, 26, 44), ol=DK); disk(a, x, Y + 43 * k, 5 * k, 3.6 * k, (232, 110, 116))
    elif mood == 'senang':
        shape(a, closed([(x - 17 * k, Y + 30 * k), (x, Y + 33 * k), (x + 17 * k, Y + 30 * k), (x + 9 * k, Y + 44 * k), (x - 9 * k, Y + 44 * k)]), (140, 30, 54), DK)
        shape(a, [(x - 13 * k, Y + 31.5 * k), (x + 13 * k, Y + 31.5 * k), (x + 10 * k, Y + 36 * k), (x - 10 * k, Y + 36 * k)], (255, 252, 246))
    elif mood == 'sakit':
        shape(a, [(x - 15 * k, Y + 31 * k), (x + 15 * k, Y + 31 * k), (x + 15 * k, Y + 42 * k), (x - 15 * k, Y + 42 * k)], (255, 252, 246), DK)
        line(a, [(x - 14 * k, Y + 36.5 * k), (x + 14 * k, Y + 36.5 * k)], 0, (170, 150, 160))
        for u in (-7, 0, 7): line(a, [(x + u * k, Y + 31 * k), (x + u * k, Y + 42 * k)], 0, (170, 150, 160))
    else: line(a, [(x - 12 * k, Y + 34 * k), (x, Y + 39 * k), (x + 12 * k, Y + 34 * k)], w + 1, DK)
EM = R('5a0e22', '86162c', 'b42234', 'd8383e', 'f06a5c', 'ffa48c')    # Eri, sel darah merah
OT = R('4a0f22', '6e1a2c', '9a2a38', 'c24448', 'e0705e', 'f4a08a')    # Serat, serabut otot
SR = R('7a5208', 'a8780e', 'd6a41c', 'f4c83a', 'ffe27a', 'fff4c0')    # Neu, sel saraf
LK = R('1c5a2c', '2c7e38', '46a444', '6cd648', 'a8f07a', 'd8ffb0')    # Lakta, laktat
def eri(a, x, y, k=1., mood='senang', look=(0, 0), kedip=False):
    """Eri, sel darah merah: cakram cekung pembawa oksigen"""
    m = ell(x, y + 8 * k, 64 * k, 54 * k); blob(a, m, EM, 30 * k); tint(a, ell(x, y + 30 * k, 34 * k, 14 * k), P2(EM[1]), .45)
    wajah_k(a, x, y - 14 * k, k * .85, mood, look, kedip, pipi=(255, 150, 130))
def serat(a, x, y, k=1., mood='biasa', look=(0, 0), kedip=False, tegang=0.):
    """Serat, serabut otot berlurik: memendek dan menebal saat tegang (tegang 0..1)"""
    rx, ry = (96 - 26 * tegang) * k, (40 + 10 * tegang) * k; m = ell(x, y, rx, ry); blob(a, m, OT, 26 * k)
    for u in range(-6, 7):
        if abs(u) <= 1: continue
        xx = x + u * 13 * k * (1 - .25 * tegang); a[m & (np.abs(XX - xx) < max(1, k)) & (np.abs(YY - y) < ry - 6 * k)] = P2(OT[1])
    wajah_k(a, x, y - 14 * k, k * .7, mood, look, kedip, pipi=None)
def neu(a, x, y, k=1., mood='kaget', look=(0, 0), kedip=False):
    """Neu, sel saraf: badan kuning bercabang, pembawa sinyal dan rasa nyeri"""
    t = np.zeros((*a.shape[:2], 3), np.uint8)
    for i in range(6):
        an = i * math.pi / 3 + .3; L_ = (78 if i == 0 else 62) * k
        stroke(t, np.linspace((x, y), (x + math.cos(an) * L_, y + math.sin(an) * L_), 40), int(8 * k), (255,) * 3)
    m = t.any(2) | ell(x, y, 46 * k, 42 * k); blob(a, m, SR, 22 * k)
    wajah_k(a, x, y - 14 * k, k * .72, mood, look, kedip, pipi=(250, 150, 110))
def lakta(a, x, y, k=1., mood='biasa', look=(0, 0), kedip=False):
    """Lakta, laktat: tetes hijau yang sering dituduh biang pegal"""
    m = ell(x, y + 10 * k, 50 * k, 46 * k) | pmask(a, [(x - 30 * k, y - 18 * k), (x, y - 74 * k), (x + 30 * k, y - 18 * k)]); blob(a, m, LK, 26 * k)
    wajah_k(a, x, y - 4 * k, k * .7, mood, look, kedip, pipi=(250, 160, 120))
WARGA = {'eri': eri, 'serat': serat, 'neu': neu, 'lakta': lakta}

# ---------------------------------------------------------------- lembar acuan: python3 tambahan.py
if __name__ == '__main__':
    from PIL import Image, ImageDraw
    sys.path.insert(0, os.path.join(_DIR, '..', 'merek')); import merek
    W_, H_, G = 540, 680, 36; BG = '#161a26'
    def dalam(): return grad(('3a1a2e', '4a2238', '5a2a42', '6a3248'))
    L = Image.new('RGB', (3 * W_ + 4 * G, (H_ + 110) + 2 * G), BG); d = ImageDraw.Draw(L)
    a = latar('tono'); coach(a); b = latar('tono'); coach(b, mood='khas')
    c = dalam(); eri(c, 92, 250, .9, 'senang'); serat(c, 262, 262, .7, 'biasa'); neu(c, 92, 420, .8, 'kaget'); lakta(c, 262, 436, .85, 'biasa')
    for i, (im, (u, v), nm, pr, w) in enumerate(((a, (45, 150), 'COACH FIT', 'MASKOT, MUNCUL DI PAYOFF', '#f26a5e'), (b, (45, 150), 'COACH FIT', 'ANDALAN: KEDIP + JEMPOL', '#f26a5e'), (c, (0, 150), 'WARGA TUBUH', 'ERI, SERAT, NEU, LAKTA', '#ffd254'))):
        X = G + i * (W_ + G); Y = G
        crop = Image.fromarray(im[v:v + H_ // 2, u:u + W_ // 2] if i < 2 else im[v:v + H_ * 360 // W_ // 1, 0:360]).resize((W_, H_), Image.NEAREST) if i < 2 else Image.fromarray(im[170:170 + 453, 0:360]).resize((W_, 680), Image.NEAREST)
        L.paste(crop, (X, Y)); d.text((X + W_ / 2, Y + H_ + 38), nm, font=merek.font(36), fill=w, anchor='mm'); d.text((X + W_ / 2, Y + H_ + 82), pr, font=merek.font(18), fill='#faf6e8', anchor='mm')
    L.save(os.path.join(_DIR, 'lembar-tambahan.png'), optimize=True)
    M = [('BIASA', 'biasa'), ('SENANG', 'senang'), ('KAGET', 'kaget'), ('ANDALAN', 'khas')]; q = 300
    rows = [('COACH FIT', None)] + [(n.upper(), f) for n, f in WARGA.items()]
    L = Image.new('RGB', (4 * q + 5 * G + 200, 60 + 5 * (q + G) + G), BG); d = ImageDraw.Draw(L)
    for j, (n, m) in enumerate(M):
        d.text((200 + G + j * (q + G) + q / 2, G + 18), n if (n != 'ANDALAN') else 'ANDALAN / SAKIT', font=merek.font(18), fill='#faf6e8', anchor='mm')
        for i, (nm, f) in enumerate(rows):
            if f is None: a = latar('tono'); coach(a, mood=m); crop = a[150:320, 95:265]
            else:
                a = dalam(); mm = m if m != 'khas' else 'sakit'
                if nm == 'SERAT': f(a, 180, 330, .62, mm, tegang=1. if mm == 'sakit' else 0.)
                else: f(a, 180, 330, .9 if nm != 'NEU' else .75, mm)
                crop = a[245:415, 95:265]
            L.paste(Image.fromarray(crop).resize((q, q), Image.NEAREST), (200 + G + j * (q + G), G + 60 + i * (q + G)))
            if j == 0: d.text((G + 90, G + 60 + i * (q + G) + q / 2), nm, font=merek.font(20), fill='#faf6e8', anchor='mm')
    L.save(os.path.join(_DIR, 'ekspresi-tambahan.png'), optimize=True); print('ok')
