import sys, math, random
from dosd import *
INK, MURO, MURO2, PISO, GOLD = "#2b2118", "#f5e6cc", "#e8d2ad", "#b08560", "#FFD36B"
CAR, IVA, HE1, HE2 = "#00897b", "#3949ab", "#e65100", "#8e24aa"
G = 1320
POST = None

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def iglesia(c, t, luz=.6):
    c.rect(-1400, -800, 2600, G, fill=MURO); c.rect(-1400, -800, 2600, 300, fill=MURO2)
    for x in (-700, 1700):
        c.rect(x - 110, 380, x + 110, 820, fill="#ffe7a3", out=INK, wd=7); c.circ(x, 380, 110, fill="#ffe7a3", out=INK, wd=7)
        c.line([(x, 290), (x, 820)], INK, 5); c.line([(x - 110, 600), (x + 110, 600)], INK, 5)
    # altar y cruz al fondo
    c.line([(540, 560), (540, 900)], "#8b5a2b", 16); c.line([(470, 640), (610, 640)], "#8b5a2b", 16)
    c.glow(540, 700, 300, (255, 230, 160), int(90 * luz))
    c.rect(-1400, G, 2600, 2800, fill=PISO); c.line([(-1400, G), (2600, G)], INK, 7)

def banca(c, x, y, w=420):
    c.rect(x - w / 2, y - 210, x + w / 2, y - 180, fill="#8b5a2b", out=INK, wd=5)
    c.rect(x - w / 2, y - 120, x + w / 2, y - 92, fill="#a0683a", out=INK, wd=5)
    for d in (-1, 1): c.line([(x + d * (w / 2 - 20), y - 210), (x + d * (w / 2 - 20), y)], INK, 10)

def casa(c, t):
    c.rect(-1400, -800, 2600, G, fill="#fdebd0"); c.rect(-1400, -800, 2600, 420, fill="#f8d9a8")
    c.rect(620, 470, 900, 760, fill="#cfe9f7", out=INK, wd=7); c.line([(760, 470), (760, 760)], INK, 5)
    c.rect(-1400, G, 2600, 2800, fill="#a7754d"); c.line([(-1400, G), (2600, G)], INK, 7)
    c.rect(80, 1060, 620, 1095, fill="#8b5a2b", out=INK, wd=6); c.line([(120, 1095), (120, G)], INK, 9); c.line([(580, 1095), (580, G)], INK, 9)

def carmen(c, x, y, s=1.15, p=None, cara="neutral", mira=1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]; sit = p and p.get("sit")
    bot = 125 if sit else 165
    c.poly([(nx - 42 * s, ny + 10 * s), (nx + 42 * s, ny + 10 * s), (nx + (60 if sit else 76) * s, ny + bot * s), (nx - (60 if sit else 76) * s, ny + bot * s)], fill=CAR, out=INK, wd=5)
    c.rect(nx - 18 * s + mira * 20 * s, ny + 30 * s, nx + 10 * s + mira * 20 * s, ny + 48 * s, fill="#ffffff", out=INK, wd=2)  # gafete
    return q

def hijo(c, x, y, col, s=1.1, p=None, cara="feliz", mira=1, nina=False):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",) if nina else ("pelo",))
    nx, ny = q["neck"]; hx, hy = q["hip"]
    if p and p.get("sit"): c.rect(nx - 36 * s, ny + 10 * s, nx + 36 * s, ny + 115 * s, fill=col, out=INK, wd=5, r=10 * s)
    else: c.poly([(nx - 38 * s, ny + 10 * s), (nx + 38 * s, ny + 10 * s), (hx + 40 * s, hy), (hx - 40 * s, hy)], fill=col, out=INK, wd=5)
    return q

def cafe(c, x, y, t):
    c.rect(x - 22, y - 50, x + 22, y, fill="#ffffff", out=INK, wd=4, r=5); c.rect(x - 22, y - 34, x + 22, y - 18, fill="#8d6e63")
    for k in range(2):
        ph = (t * .8 + k / 2) % 1; c.line([(x - 6 + k * 12, y - 60 - ph * 50), (x - 6 + k * 12 + math.sin(ph * 6) * 8, y - 90 - ph * 50)], (120, 120, 120, int(200 * (1 - ph))), 4)

SIT = dict(sit=True, aL=(-150, 40), aR=(-150, -40))

def e0(t, u, d, w, f):
    tt = wt(w, "trabajar", d * .3); tm = wt(w, "mes", d * .55); tb = wt(w, "banca", d * .8)
    c = C(MURO); k = ease(seg(t, 0, tb)); c.cam(lerp(560, 430, k), lerp(900, 1100, k), lerp(1.0, 1.55, k), f=f); iglesia(c, t)
    banca(c, 430, G, 460)
    carmen(c, 370, G - 120, p=pose(**SIT), cara="triste", mira=1)
    c.rect(500, G - 160, 600, G - 120, fill="#455a64", out=INK, wd=4, r=6)  # bolsa
    hud(c, 540, 330, "SALÍA «A TRABAJAR»", 76, u=seg(t, tt - .3, tt), st=8)
    if t > tm: hud(c, 540, 1600, "LLEVABA UN MES", 90, GOLD, u=seg(t, tm - .2, tm + .1), rot=-3, st=8)
    if t > tb: hud(c, 540, 1710, "EN LA IGLESIA", 80, u=seg(t, tb - .2, tb + .1), rot=-3)
    return c.fin()

def e1(t, u, d, w, f):
    tc = wt(w, "corrido", d * .15); tn = wt(w, "nunca", d * .45); th = wt(w, "hijos", d * .8)
    c = C("#fdebd0"); c.cam(lerp(360, 420, u), 1020, lerp(1.4, 1.3, u), f=f); casa(c, t)
    escond = ease(seg(t, th - .8, th - .2))
    q = carmen(c, 300, G, p=pose(aR=(lerp(-150, 30, escond), lerp(-20, 30, escond)), aL=(30, 10)), cara="llora" if t < th - .8 else "feliz", mira=1)
    hx, hy = q["hand_r"]
    if escond < .5:
        c.rect(hx + 10, hy - 90, hx + 130, hy + 10, fill="#ffffff", out=INK, wd=4); c.text(hx + 70, hy - 60, "AVISO", 24, "#c62828"); c.text(hx + 70, hy - 30, "DE BAJA", 22, "#c62828")
    if t > th - .6:
        hijo(c, lerp(1000, 640, ease(seg(t, th - .6, th + .2))), G, IVA, 1.15, p=caminar(t, 2) if t < th + .2 else pose(), mira=-1)
        hijo(c, lerp(1150, 790, ease(seg(t, th - .5, th + .3))), G, HE1, .95, p=caminar(t, 2.2) if t < th + .3 else pose(), mira=-1)
        hijo(c, lerp(1300, 920, ease(seg(t, th - .4, th + .4))), G, HE2, .8, p=caminar(t, 2.4) if t < th + .4 else pose(), mira=-1, nina=True)
    hud(c, 540, 330, "LA CORRIERON", 90, u=seg(t, tc - .2, tc + .1), st=8)
    hud(c, 540, 440, "EN DICIEMBRE", 80, GOLD, u=seg(t, tc, tc + .3))
    hud(c, 540, 1600, "NUNCA PIDE AYUDA", 84, u=seg(t, tn - .2, tn + .1), rot=-3)
    return c.fin()

def e2(t, u, d, w, f):
    td = wt(w, "desayuno", d * .3); tr = wt(w, "rezaba", d * .5); ts = wt(w, "Señor", d * .7)
    c = C(MURO)
    if t < tr - .3:
        c.cam(lerp(340, 380, u), 1020, 1.35, f=f); casa(c, t)
        for k in range(int(seg(t, td - .8, td) * 3 + (t > td) * 0)):
            c.ell(200 + k * 150, 1052, 55, 12, fill="#eceff1", out=INK, wd=4); c.circ(200 + k * 150, 1042, 18, fill="#ffca28", out=INK, wd=3)
        carmen(c, lerp(560, 640, u), G, p=pose(aR=(-100, -30), aL=(-90, -20)), cara="feliz", mira=-1)
        hud(c, 540, 330, "UNIFORME, DESAYUNO…", 70, u=seg(t, 0, .3), st=8)
    else:
        c.cam(430, lerp(1080, 1120, u), lerp(1.6, 1.8, ease(seg(t, tr, d))), f=f); iglesia(c, t)
        banca(c, 430, G, 460)
        carmen(c, 400, G - 120, p=pose(sit=True, aL=(-160, 40), aR=(-160, -40), tilt=10), cara="llora", mira=1)
        if t > ts - .3: burbuja(c, c.cx, 760, "Señor, no sé cómo decirles", 34, tail=(-20, 100), u=seg(t, ts - .3, ts))
        hud(c, 540, 1600, "CADA DÍA", 92, GOLD, u=seg(t, tr - .3, tr), rot=-3, st=8)
    return c.fin()

def e3(t, u, d, w, f):
    tb = wt(w, "bonito", .4); te = wt(w, "esperaba", d * .5); ti = wt(w, "Iván", d * .7); tc = wt(w, "cafés", d * .9)
    c = C(MURO)
    if t < tb + .8:
        c.cam(540, 960, lerp(1.0, 1.1, u), f=f); iglesia(c, t, 1)
        c.rect(-1400, -800, 2600, 2800, fill=(255, 250, 235, 150))
        c.text(540, 960, "¿LO MÁS BONITO?", 92 * pop(seg(t, 0, .3)) + 1, GOLD, stroke=7, sc=INK)
        return c.fin()
    k = ease(seg(t, tb + .8, te + .4))
    c.cam(lerp(800, 560, k), lerp(1060, 1100, k), lerp(1.3, 1.6, k), f=f); iglesia(c, t)
    banca(c, 430, G, 460)
    q = hijo(c, 470, G - 120, IVA, 1.15, p=pose(sit=True, aL=(-90, -40), aR=(-90, -30)), cara="feliz", mira=1)
    hx, hy = q["hand_r"]; cafe(c, hx + 10, hy, t); cafe(c, hx + 70, hy, t)
    carmen(c, lerp(1100, 760, k), G, p=caminar(t, 2) if k < 1 else pose(aL=(-160, 30), aR=(160, -30)), cara="miedo" if t > te else "triste", mira=-1)
    if t > ti: hud(c, 540, 1600, "SU HIJO IVÁN", 90, GOLD, u=seg(t, ti - .2, ti + .1), rot=-3, st=8)
    if t > tc: hud(c, 540, 1710, "CON DOS CAFÉS", 80, u=seg(t, tc - .2, tc + .1), rot=-3)
    return c.fin()

def e4(t, u, d, w, f):
    ty = wt(w, "sabemos", d * .55); tv = wt(w, "vergüenza", d * .9)
    c = C(MURO); c.cam(lerp(520, 560, u), lerp(1080, 1110, u), lerp(1.5, 1.7, ease(u)), f=f); iglesia(c, t)
    banca(c, 500, G, 560)
    q = hijo(c, 420, G - 120, IVA, 1.15, p=pose(sit=True, aL=(-110, -20), aR=(-90, -30)), cara="feliz", mira=1)
    hx, hy = q["hand_l"]; cafe(c, hx, hy, t)
    lean = 30 * ease(seg(t, tv - .6, tv))
    carmen(c, 640, G - 120, p=pose(sit=True, aL=(-150, 40), aR=(-150, -40), lean=-lean * .4, tilt=-lean), cara="llora" if t > tv - .6 else "triste", mira=-1)
    if t < ty - .5:
        c.rect(c.cx - 400 / c.z, c.cy + (380 - 960) / c.z, c.cx + 400 / c.z, c.cy + (520 - 960) / c.z, fill="#e53935", out=INK, wd=6 / c.z, r=30 / c.z)
        hud(c, 540, 450, "SUSCRÍBETE", 84, u=seg(t, 0, .3), st=6)
        hud(c, 540, 600, "Y BENDICE A TU MAMÁ", 64, GOLD, u=seg(t, .3, .6))
    else:
        burbuja(c, c.cx - 40, 780, "Ma, ya sabemos", 40, tail=(-40, 100), u=seg(t, ty - .5, ty - .2))
    return c.fin()

def e5(t, u, d, w, f):
    tv = wt(w, "voltear", d * .3); tu = wt(w, "última", d * .55); th = wt(w, "hermanos", d * .85)
    c = C(MURO); k = ease(seg(t, tv - .2, th))
    c.cam(lerp(540, 1400, k), lerp(1110, 1060, k), lerp(1.7, 1.35, k), f=f); iglesia(c, t)
    banca(c, 500, G, 560)
    hijo(c, 420, G - 120, IVA, 1.15, p=pose(sit=True, aL=(-60, -40), aR=(-150, -40)), cara="feliz", mira=1)
    carmen(c, 640, G - 120, p=pose(sit=True, aL=(-150, 40), aR=(-150, -40)), cara="miedo" if t > tv else "llora", mira=1 if t > tv else -1)
    banca(c, 1450, G, 520)
    hijo(c, 1360, G - 120, HE1, .95, p=pose(sit=True, aL=(-160, 40), aR=(-160, -40)), cara="feliz", mira=-1)
    hijo(c, 1540, G - 120, HE2, .82, p=pose(sit=True, aL=(-160, 40), aR=(-160, -40)), cara="feliz", mira=-1, nina=True)
    if t > th - .3: hud(c, 540, 1600, "SUS HERMANOS", 90, GOLD, u=seg(t, th - .3, th), rot=-3, st=8)
    hud(c, 540, 330, "EN LA ÚLTIMA BANCA", 74, u=seg(t, tu - .3, tu), st=8)
    return c.fin()

def e6(t, u, d, w, f):
    tm = wt(w, "mes", d * .25); tc = wt(w, "mañana", d * .55); ts = wt(w, "supiera", d * .85)
    c = C(MURO); c.cam(lerp(1000, 900, u), lerp(1060, 1000, u), lerp(1.3, 1.2, u), f=f); iglesia(c, t, 1)
    c.glow(900, 700, 500, (255, 225, 150), int(70 + 60 * u))
    k = ease(seg(t, 0, tm + .5))
    carmen(c, 900, G, p=pose(aL=(-100, -40), aR=(100, 40)), cara="llora" if t < ts else "feliz", mira=1)
    hijo(c, lerp(700, 760, k), G, IVA, 1.15, p=pose(aR=(-100, -40), aL=(30, 10)), cara="feliz", mira=1)
    hijo(c, lerp(1250, 1040, k), G, HE1, .95, p=pose(aL=(100, 40), aR=(-100, -40)), cara="feliz", mira=-1)
    hijo(c, lerp(1350, 1140, k), G, HE2, .82, p=pose(aL=(100, 40), aR=(-150, -20)), cara="feliz", mira=-1, nina=True)
    for j in range(5):
        ph = (t * .5 + j / 5) % 1; c.text(900 + math.sin(j * 2 + t) * 160, 760 - ph * 220, "♥", 42, (229, 57, 53, int(255 * (1 - ph))))
    hud(c, 540, 330, "UN MES REZANDO", 74, u=seg(t, tm - .3, tm), st=8)
    hud(c, 540, 440, "CON ELLA", 80, GOLD, u=seg(t, tm, tm + .3), st=8)
    if t > ts - .2: hud(c, 540, 1600, "NUNCA ESTUVO SOLA", 80, u=seg(t, ts - .2, ts + .1), rot=-3, st=8)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("banca", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("banca", ESC, POST)
