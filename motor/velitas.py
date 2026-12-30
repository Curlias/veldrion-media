import sys, math, random
from dosd import *
INK, NOCHE, CASA, PISO, GOLD = "#2b2118", "#141a3a", "#f1d7a6", "#4a3b2e", "#FFD36B"
MAG, LUP, H1, H2 = "#b5179e", "#f77f00", "#2a9d8f", "#3a86ff"
G = 1320
POST = None
LUZ = (255, 214, 120)
# ventana: rejilla 4x4 (12 de Mago + 4 del rincón)
WX0, WY0, WD = 300, 520, 120
SLOTS = [(WX0 + 60 + (k % 4) * WD, WY0 + 60 + (k // 4) * WD) for k in range(16)]
RINCON = [11, 14, 15, 10]  # el rincón de abajo a la derecha
MAGO = [k for k in range(16) if k not in RINCON]

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def vela(c, x, y, k=1.0, t=0, s=1.0):
    c.rect(x - 12 * s, y - 10 * s, x + 12 * s, y + 40 * s, fill="#fff8e7", out=INK, wd=3 * s)
    if k <= 0: return
    fl = 1 + .12 * math.sin(t * 13 + x)
    for j in range(4): c.circ(x, y - 26 * s, (70 - j * 15) * s * k, fill=LUZ + (int(28 * k),))
    c.ell(x, y - 26 * s, 10 * s * k, 20 * s * k * fl, fill=(255, 200, 80, int(255 * k)))
    c.ell(x, y - 22 * s, 4 * s * k, 9 * s * k, fill=(255, 255, 230, int(255 * k)))

def casa(c, t, prendidas, extra=0.0):
    """prendidas: lista de (slot, k)"""
    c.rect(-1600, -900, 3600, 3000, fill=NOCHE)
    for k in range(40):
        r = random.Random(k); c.circ(r.uniform(-1600, 2400), r.uniform(-700, 400), 3, fill="#fff8e1")
    c.rect(100, 380, 980, G, fill=CASA, out=INK, wd=7)
    c.poly([(40, 380), (1040, 380), (540, 140)], fill="#9c4a33", out=INK, wd=7)
    c.rect(WX0 - 10, WY0 - 10, WX0 + 4 * WD + 10, WY0 + 4 * WD + 10, fill="#1d2448", out=INK, wd=8)
    for j in range(1, 4):
        c.line([(WX0 + j * WD, WY0), (WX0 + j * WD, WY0 + 4 * WD)], INK, 4); c.line([(WX0, WY0 + j * WD), (WX0 + 4 * WD, WY0 + j * WD)], INK, 4)
    for sl, k in prendidas: vela(c, SLOTS[sl][0], SLOTS[sl][1] + 20, k, t, .9)
    if extra > 0:  # velitas por toda la casa
        for j in range(int(60 * extra)):
            r = random.Random(500 + j); x = r.uniform(60, 1020); y = r.uniform(300, G - 30)
            if WX0 - 20 < x < WX0 + 4 * WD + 20 and WY0 - 20 < y < WY0 + 4 * WD + 20: continue
            vela(c, x, y, min(1, (extra * 60 - j)), t, .7)
    c.rect(-1600, G, 3600, 3000, fill=PISO); c.line([(-1600, G), (3600, G)], INK, 7)

def interior(c, t, luz=0.0):
    c.rect(-1600, -900, 3600, 3000, fill="#3d2c4f")
    c.rect(-1600, G, 3600, 3000, fill="#6b4a35"); c.line([(-1600, G), (3600, G)], INK, 7)
    c.rect(-100, 1080, 1200, 1115, fill="#7f4f24", out=INK, wd=6)
    for x in (-60, 1160): c.rect(x - 14, 1115, x + 14, G, fill="#5c3a1a", out=INK, wd=4)
    c.glow(540, 700, 500, LUZ, int(50 + 110 * luz))

def mago(c, x, y, s=1.1, p=None, cara="feliz", mira=1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]; c.poly([(nx - 42 * s, ny + 12 * s), (nx + 42 * s, ny + 12 * s), (nx + 78 * s, ny + 168 * s), (nx - 78 * s, ny + 168 * s)], fill=MAG, out=INK, wd=5)
    c.poly([(nx - 60 * s, ny + 10 * s), (nx + 60 * s, ny + 10 * s), (nx, ny + 90 * s)], fill="#7209b7", out=INK, wd=3)  # rebozo
    return q

def persona(c, x, y, s, col, p=None, cara="feliz", mira=1, acc=("pelo",)):
    q = palito(c, x, y, s, INK, wd=10, p=p, cara=cara, mira=mira, acc=acc)
    nx, ny = q["neck"]; c.rect(nx - 36 * s, ny + 12 * s, nx + 36 * s, ny + 112 * s, fill=col, out=INK, wd=5, r=10 * s)
    return q

def bebe(c, x, y, s=.55, luz=0.0, t=0):
    c.ell(x, y - 70 * s, 70 * s, 80 * s, fill="#ffe5ec", out=INK, wd=6 * s)
    c.circ(x, y - 190 * s, 55 * s, fill="#f1e4c8", out=INK, wd=8 * s)
    for d in (-18, 18): c.circ(x + d * s, y - 195 * s, 7 * s, fill=INK)
    c.arc(x, y - 180 * s, 18 * s, 20, 160, INK, 5 * s)
    hx, hy = x + 90 * s, y - 110 * s; c.line([(x + 40 * s, y - 100 * s), (hx, hy)], INK, 10 * s)
    c.circ(hx, hy - 10 * s, 14 * s, fill="#6a994e", out=INK, wd=3)
    if luz > 0: vela(c, hx, hy - 40 * s, luz, t, .8)

def uvas(c, x, y, n):
    for k in range(n): c.circ(x + (k % 4) * 26 - 40, y - (k // 4) * 22, 13, fill="#6a994e", out=INK, wd=3)

def e0(t, u, d, w, f):
    tdz = wt(w, "doce", d * .2); tn = wt(w, "ninguno", d * .65); te = wt(w, "ella", d * .9)
    c = C(NOCHE); k = ease(seg(t, 0, d))
    c.cam(lerp(560, 540, k), lerp(820, 900, k), lerp(1.7, 1.05, k), f=f)
    n = 1 + int(seg(t, 0, tn) * 11.99)
    casa(c, t, [(MAGO[j], seg(t, j * tn / 12, j * tn / 12 + .3)) for j in range(n)])
    if t > tn:
        for sl in RINCON:
            x, y = SLOTS[sl]; c.circ(x, y + 10, 46 * pop(seg(t, tn, tn + .4)), out="#ff4d6d", wd=6)
    hud(c, 540, 300, "12 DESEOS", 110, GOLD, u=seg(t, tdz - .3, tdz), st=8)
    if t > tn: hud(c, 540, 1620, "NINGUNO PARA ELLA", 80, u=seg(t, tn, tn + .3), rot=-3, st=8)
    return c.fin()

def e1(t, u, d, w, f):
    te = wt(w, "pueblo", .4); to = wt(w, "otro", d * .3); tv = wt(w, "velita", d * .5); tm = wt(w, "Mago", d * .7); tn = wt(w, "nada", d * .9)
    c = C(NOCHE)
    if t < tm - .2:
        c.cam(540, lerp(900, 860, u), 1.0, f=f)
        casa(c, t, [(MAGO[0], seg(t, tv - .2, tv + .3))] if t > tv - .2 else [])
        hud(c, 540, 220, "EN ESTE PUEBLO", 90, u=seg(t, te, te + .3))
        hud(c, 540, 1520, "SI PIDES POR OTRO", 72, GOLD, u=seg(t, to - .3, to))
        hud(c, 540, 1630, "SE PRENDE UNA VELITA", 66, GOLD, u=seg(t, tv - .2, tv + .1))
    else:
        k = ease(seg(t, tm - .2, d))
        c.cam(lerp(450, 520, k), lerp(980, 1000, k), lerp(1.4, 1.6, k), f=f); interior(c, t)
        q = mago(c, 520, G, p=pose(aR=(-120, -60), aL=(30, 10)), cara="feliz", mira=1)
        uvas(c, 720, 1060, 12)
        burbuja(c, 520, 640, "pa' mí no, pa' mis hijos", 36, tail=(0, 100), u=seg(t, tm, tm + .3))
    return c.fin()

def e2(t, u, d, w, f):
    tu = wt(w, "Uva", .2); th = wt(w, "hijos", d * .35); tl = wt(w, "luz", d * .6); tr = wt(w, "rinconcito", d * .85)
    c = C(NOCHE); k = ease(seg(t, tl, tr + .3))
    c.cam(lerp(540, 600, k), lerp(900, 900, k), lerp(1.05, 1.7, k), f=f)
    n = 1 + int(seg(t, 0, tl) * 11.99)
    casa(c, t, [(MAGO[j], 1 if j < n - 1 else seg(t, (j) * tl / 12, j * tl / 12 + .3)) for j in range(n)])
    for j in range(min(n, 12)):
        x, y = SLOTS[MAGO[j]]
        if j == n - 1 and t < tl: c.text(x, y - 70, ("Lupita", "Beto", "Juan", "salud", "trabajo", "paz")[j % 6], 40, "#fff", stroke=4, sc=INK)
    if t > tr - .3:
        for sl in RINCON:
            x, y = SLOTS[sl]; c.rect(x - 56, y - 56, x + 56, y + 56, fill=(0, 0, 0, 120))
        hud(c, 540, 1600, "UN RINCÓN OSCURO", 80, u=seg(t, tr - .3, tr), rot=-3, st=8)
    return c.fin()

def e3(t, u, d, w, f):
    tb = wt(w, "bonito", .5); tl = wt(w, "Lupita", d * .3); ta = wt(w, "apagado", d * .5); tr = wt(w, "repartió", d * .7); th = wt(w, "hermanos", d * .9)
    c = C(NOCHE)
    if t < tl - .1:
        c.cam(540, 900, 1.0, f=f); casa(c, t, [(s_, 1) for s_ in MAGO]); c.rect(-1600, -900, 3600, 3000, fill=(0, 0, 0, 150))
        hud(c, 540, 300, "¿LO MÁS BONITO?", 92, u=seg(t, 0, .3), st=8)
    else:
        k = ease(seg(t, tr - .3, th + .4))
        c.cam(lerp(420, 560, k), 1000, lerp(1.5, 1.2, k), f=f); interior(c, t, .4)
        persona(c, 380, G, 1.0, LUP, p=pose(aR=(-lerp(30, 90, k), -20), aL=(-150, -10) if t < ta else (30, 10)), cara="triste" if t < tr else "feliz", mira=1, acc=("moño",))
        for j, (x, col) in enumerate(((700, H1), (860, H2))):
            persona(c, x, G, 1.0, col, p=pose(aR=(-lerp(20, 90, seg(t, tr + j * .3, tr + j * .3 + .4)), -20)), cara="feliz", mira=-1)
        for j in range(2):
            a = ease(seg(t, tr + j * .3, tr + j * .3 + .5)); uvas(c, lerp(470, 640 + j * 160, a), 1000 - 80 * math.sin(a * math.pi), 4)
        if t < tr: burbuja(c, 380, 640, "¿y pa' mi mamá?", 40, tail=(0, 100), u=seg(t, ta - .4, ta - .1))
    return c.fin()

def e4(t, u, d, w, f):
    tc = wt(w, "cerró", d * .15); tp = wt(w, "pidió", d * .35); tv = wt(w, "velitas", d * .6); tu = wt(w, "otra", d * .9)
    c = C(NOCHE)
    if t < tv - .3:
        c.cam(560, 1000, lerp(1.2, 1.35, u), f=f); interior(c, t, .4)
        for j, (x, col, acc) in enumerate(((380, LUP, ("moño",)), (600, H1, ("pelo",)), (820, H2, ("pelo",)))):
            q = persona(c, x, G, 1.0, col, p=pose(aR=(-150, 20), aL=(150, -20)), cara="neutral", mira=0, acc=acc)
            hx, hy = q["head"]
            for d_ in (-16, 16): c.line([(hx + d_ - 8, hy - 6), (hx + d_ + 8, hy - 6)], INK, 5)  # ojos cerrados
            if t > tp: c.text(hx, hy - 100 - 10 * math.sin(t * 3 + j), "✦", 40, GOLD, stroke=3, sc=INK)
        hud(c, 540, 400, "«POR MI MAMÁ»", 86, GOLD, u=seg(t, tp - .2, tp + .1), st=8)
    else:
        k = ease(seg(t, tv - .3, d))
        c.cam(lerp(600, 660, k), lerp(880, 860, k), lerp(1.6, 1.8, k), f=f)
        pr = [(s_, 1) for s_ in MAGO] + [(RINCON[j], seg(t, tv + j * .35, tv + j * .35 + .3)) for j in range(3) if t > tv + j * .35]
        casa(c, t, pr)
    return c.fin()

def e5(t, u, d, w, f):
    tb = wt(w, "boca", d * .2); tc = wt(w, "casa", d * .4); tbr = wt(w, "brillaba", d * .55); te = wt(w, "ella", d * .9)
    c = C(NOCHE)
    if t < tc - .2:
        c.cam(500, 980, 1.6, f=f); interior(c, t, .8)
        mago(c, 500, G, p=pose(aR=(-160, -40), aL=(-150, -50)), cara="llora", mira=1)
    else:
        k = ease(seg(t, tc - .2, tbr + 1))
        c.cam(540, lerp(900, 860, k), lerp(1.4, .95, k), f=f)
        casa(c, t, [(s_, 1) for s_ in MAGO] + [(RINCON[j], 1) for j in range(3)], extra=seg(t, tc - .2, tbr + 1.5))
        if t > te - .4: hud(c, 540, 1640, "TODAS PARA ELLA", 78, GOLD, u=seg(t, te - .4, te - .1), rot=-3, st=8)
    return c.fin()

def e6(t, u, d, w, f):
    tl = wt(w, "última", d * .15); tm = wt(w, "manita", d * .35); tn = wt(w, "nieto", d * .5); th = wt(w, "hablar", d * .7); ta = wt(w, "amén", d * .9)
    c = C(NOCHE)
    if t < th + .4:
        k = ease(seg(t, 0, th))
        c.cam(lerp(520, 560, k), lerp(1100, 1180, k), lerp(1.4, 2.2, k), f=f); interior(c, t, 1)
        mago(c, 380, G, p=pose(aR=(-60, -60), aL=(30, 10)), cara="llora", mira=1)
        bebe(c, 560, G, .7, luz=seg(t, tm, tm + .5), t=t)
    else:
        k = ease(seg(t, th + .4, d))
        c.cam(540, lerp(900, 880, k), lerp(1.3, 1.0, k), f=f)
        casa(c, t, [(s_, 1) for s_ in range(16)], extra=1)
        hud(c, 540, 260, "COMENTA", 100, u=seg(t, ta - .5, ta - .2), st=8)
        hud(c, 540, 380, "AMÉN 🙏" if False else "AMÉN", 110, GOLD, u=seg(t, ta - .2, ta + .1), st=8)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("velitas", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("velitas", ESC, POST)
