import sys, math, random
from dosd import *
INK, NOCHE, CASA, PISO, YEL, AGUA = "#2b2118", "#1b1f4b", "#f4d6a0", "#7a5c3e", "#ffd166", "#4fc3f7"
BET, ESP, HIJ, ROD = "#2e7d32", "#8e24aa", "#ef6c00", "#1565c0"
G = 1320
POST = post_papel

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def cohetes(c, t):
    for k in range(5):
        r = random.Random(k); x = r.uniform(-300, 1400); y = r.uniform(-100, 400); ph = (t * .5 + k / 5) % 1
        col = ("#ff5252", "#ffd740", "#69f0ae", "#40c4ff", "#ff80ab")[k]
        for a in range(0, 360, 30):
            rr = 30 + ph * 150; c.line([(x + math.cos(math.radians(a)) * rr * .6, y + math.sin(math.radians(a)) * rr * .6), (x + math.cos(math.radians(a)) * rr, y + math.sin(math.radians(a)) * rr)], col + "%02x" % int(255 * (1 - ph)), 6)

def calle(c, t, fuegos=True):
    c.rect(-1400, -800, 2600, G, fill=NOCHE)
    for k in range(30):
        r = random.Random(k + 50); c.circ(r.uniform(-1400, 2600), r.uniform(-800, 500), 3, fill="#fff8e1")
    if fuegos: cohetes(c, t)
    c.rect(-1400, 560, 520, G, fill=CASA, out=INK, wd=7)  # casa
    c.poly([(-1450, 560), (570, 560), (-440, 380)], fill="#b5523b", out=INK, wd=7)
    c.rect(170, 820, 430, G, fill="#6d4c41", out=INK, wd=7); c.circ(400, 1080, 10, fill=YEL)  # puerta
    c.rect(-300, 700, -60, 900, fill="#ffe082", out=INK, wd=6); c.line([(-180, 700), (-180, 900)], INK, 5)
    c.rect(-1400, G, 2600, 2800, fill=PISO); c.line([(-1400, G), (2600, G)], INK, 7)
    c.rect(520, G - 6, 2600, G + 30, fill="#9e9e9e", out=INK, wd=4)

def gotas(c, x, y, s, t, n=5):
    for k in range(n):
        ph = (t * 1.5 + k / n) % 1; c.ell(x + (k - n / 2) * 22 * s, y + ph * 160 * s, 6 * s, 10 * s, fill=AGUA + "%02x" % int(255 * (1 - ph)))

def chorro(c, x0, y0, x1, y1, k):
    if k <= 0 or k >= 1.2: return
    for j in range(26):
        v = j / 25 * min(1, k * 1.4); r = random.Random(j)
        x = lerp(x0, x1, v) + r.uniform(-14, 14); y = lerp(y0, y1, v) - math.sin(v * math.pi) * 220 + r.uniform(-14, 14)
        c.ell(x, y, 16 + r.uniform(0, 10), 12 + r.uniform(0, 8), fill=AGUA, out="#0277bd", wd=3)

def cubeta(c, x, y, s=1.0, rot=0):
    c.poly([(x - 45 * s, y - 70 * s), (x + 45 * s, y - 70 * s), (x + 34 * s, y), (x - 34 * s, y)], fill="#90a4ae", out=INK, wd=5)
    c.arc(x, y - 70 * s, 42 * s, 180, 360, INK, 5)

def beto(c, x, y, s=1.2, p=None, cara="neutral", mira=1, mojado=0, t=0):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("bigote",))
    nx, ny = q["neck"]; c.rect(nx - 44 * s, ny + 12 * s, nx + 44 * s, ny + 125 * s, fill=BET, out=INK, wd=5, r=12 * s)
    if mojado: gotas(c, q["head"][0], q["head"][1] + 30 * s, s, t)
    return q

def esposa(c, x, y, s=1.15, p=None, cara="neutral", mira=1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]; c.poly([(nx - 42 * s, ny + 12 * s), (nx + 42 * s, ny + 12 * s), (nx + 76 * s, ny + 165 * s), (nx - 76 * s, ny + 165 * s)], fill=ESP, out=INK, wd=5)
    return q

def hija(c, x, y, s=1.05, p=None, cara="feliz", mira=1):
    q = palito(c, x, y, s, INK, wd=10, p=p, cara=cara, mira=mira, acc=("pelo",))
    nx, ny = q["neck"]; c.poly([(nx - 38 * s, ny + 12 * s), (nx + 38 * s, ny + 12 * s), (nx + 70 * s, ny + 160 * s), (nx - 70 * s, ny + 160 * s)], fill=HIJ, out=INK, wd=5)
    return q

def rodrigo(c, x, y, s=1.15, p=None, cara="feliz", mira=-1, mojado=0, flores=True, t=0):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("pelo",))
    nx, ny = q["neck"]; c.rect(nx - 40 * s, ny + 12 * s, nx + 40 * s, ny + 120 * s, fill=ROD, out=INK, wd=5, r=10 * s)
    c.poly([(nx, ny + 14 * s), (nx - 10 * s, ny + 50 * s), (nx, ny + 70 * s), (nx + 10 * s, ny + 50 * s)], fill="#c62828")
    if flores:
        hx, hy = q["hand_r"] if mira < 0 else q["hand_l"]
        c.line([(hx, hy), (hx + mira * 20, hy - 60)], "#2e7d32", 6)
        for k, col in enumerate(("#ff4081", "#ffd740", "#ff4081", "#e040fb")):
            c.circ(hx + mira * 20 + (k - 1.5) * 20, hy - 70 - (k % 2) * 18, 16, fill=col, out=INK, wd=3)
    if mojado: gotas(c, q["head"][0], q["head"][1] + 30 * s, s, t)
    return q

def e0(t, u, d, w, f):
    td = wt(w, "doce", .3); tc = wt(w, "cubeta", d * .3); te = wt(w, "empapó", d * .65); tn = wt(w, "novio", d * .8)
    c = C(NOCHE); c.cam(lerp(520, 560, u), 1040, lerp(1.45, 1.3, ease(u)), shake=12 if te < t < te + .5 else 2, f=f); calle(c, t)
    thr = ease(seg(t, tc - .3, tc + .2))
    beto(c, 300, G, p=pose(aR=(-lerp(20, 160, thr), -20), aL=(-lerp(20, 150, thr), 20)), cara="feliz" if t < te else "miedo", mira=1)
    cubeta(c, 330 + 40 * thr, lerp(1150, 900, thr), 1, 0)
    chorro(c, 380, 900, 780, 1000, seg(t, tc, te + .2))
    rodrigo(c, 800, G, p=pose(aL=(-120, -20)), cara="miedo" if t > te else "feliz", mira=-1, mojado=t > te, t=t)
    hud(c, 540, 330, "12:00", 120, YEL, u=seg(t, 0, .25), st=9)
    if t > te: hud(c, 540, 1580, "¡SPLASH!", 120, AGUA, u=seg(t, te, te + .3), rot=-5, st=9)
    if t > tn: hud(c, 540, 1710, "¡EL NOVIO!", 84, u=seg(t, tn, tn + .3), rot=-5)
    return c.fin()

def e1(t, u, d, w, f):
    tn = wt(w, "novio", d * .35); ta = wt(w, "agua", d * .7); ts = wt(w, "suerte", d * .9)
    c = C(NOCHE); c.cam(lerp(260, 300, u), lerp(1060, 1000, u), lerp(1.6, 1.45, ease(u)), f=f); calle(c, t)
    c.rect(150, 690, 450, 800, fill="#fffde7", out=INK, wd=5, r=8); c.text(300, 725, "NO SE ACEPTAN", 30, "#c62828"); c.text(300, 768, "NOVIOS", 34, "#c62828")
    beto(c, 300, G, p=pose(aL=(-60, -95), aR=(60, 95)), cara="enojo", mira=1)
    if t > ta - .4: cubeta(c, 470, G, 1.0)
    hud(c, 540, 330, "DON BETO", 100, u=seg(t, 0, .3), st=8)
    hud(c, 540, 450, "NUNCA HA DEJADO", 70, YEL, u=seg(t, tn - .6, tn - .3))
    hud(c, 540, 540, "ENTRAR A UN NOVIO", 70, YEL, u=seg(t, tn - .3, tn))
    hud(c, 540, 1580, "AGUA = ADIÓS", 84, AGUA, u=seg(t, ta, ta + .3), rot=-4)
    hud(c, 540, 1690, "MALA SUERTE", 84, u=seg(t, ts - .2, ts + .1), rot=-4)
    return c.fin()

def e2(t, u, d, w, f):
    tr = wt(w, "Rodrigo", d * .7)
    c = C(NOCHE); k = ease(u); c.cam(lerp(800, 700, k), 1020, lerp(1.6, 1.3, k), f=f); calle(c, t)
    rodrigo(c, lerp(1150, 820, k), G, p=caminar(t, 1.6, 22) if u < .8 else pose(aL=(-120, -20)), cara="feliz", mira=-1)
    beto(c, 300, G, p=pose(aL=(-60, -95), aR=(60, 95)), cara="enojo", mira=1)
    if t > tr:
        x = 820 if u >= .8 else lerp(1150, 820, k)
        c.rect(x - 150, 780, x + 150, 850, fill="#fffde7", out=INK, wd=5, r=10); c.text(x, 815, "MALA SUERTE", 40, "#c62828")
        hud(c, 540, 1600, "SE LLAMABA RODRIGO", 80, YEL, u=seg(t, tr, tr + .3), rot=-4)
    hud(c, 540, 330, "SEGÚN ÉL…", 92, u=seg(t, 0, .3))
    return c.fin()

def e3(t, u, d, w, f):
    tl = wt(w, "loco", .4); th = wt(w, "hincó", d * .55); ta = wt(w, "anillo", d * .85)
    c = C(NOCHE); c.cam(lerp(560, 620, u), lerp(1040, 1100, u), lerp(1.3, 1.7, ease(seg(t, th, ta))), f=f); calle(c, t)
    k = ease(seg(t, th - .3, th + .2))
    q = rodrigo(c, 760, G, p=pose(aL=(-lerp(20, 100, k), -20), aR=(-90, -10), lL=(lerp(12, 90, k), lerp(0, -80, k)), lR=(-12, lerp(0, 90, k)), lean=-10 * k), cara="feliz", mira=-1, mojado=1, flores=False, t=t)
    if t > ta - .3:
        hx, hy = q["hand_r"]; kk = seg(t, ta - .3, ta)
        c.glow(hx - 20, hy - 30, 120, (255, 230, 150), int(200 * kk))
        c.rect(hx - 50, hy - 40, hx + 10, hy, fill="#c2185b", out=INK, wd=4, r=6); c.circ(hx - 20, hy - 56, 18, out="#ffd54f", wd=7); c.circ(hx - 20, hy - 76, 10, fill="#e0f7fa", out=INK, wd=3)
    hija(c, 420, G, cara="miedo" if t < ta else "feliz", p=pose(aL=(-150, 30), aR=(150, -30)), mira=1)
    beto(c, 180, G, p=pose(aL=(-60, -95), aR=(60, 95)), cara="miedo" if t > ta else "enojo", mira=1)
    if t < tl + .8: hud(c, 540, 330, "¿LO MÁS LOCO?", 100, u=seg(t, 0, .3), st=8)
    if t > ta: hud(c, 540, 1600, "¡UN ANILLO!", 100, YEL, u=seg(t, ta, ta + .3), rot=-4, st=8)
    return c.fin()

def e4(t, u, d, w, f):
    tb = wt(w, "Beto", d * .55); tc = wt(w, "cubeta", d * .85)
    c = C(NOCHE); k = seg(t, tb - .2, d)
    c.cam(lerp(420, 120, ease(k)), 1060, 1.35, f=f); calle(c, t)
    x = lerp(300, -200, ease(k))
    beto(c, x, G, p=caminar(t, 3.4, 36) if t > tb else pose(aL=(-60, -95), aR=(60, 95)), cara="enojo", mira=-1 if t > tb else 1)
    if t > tc - .3: cubeta(c, x - 70, G - 60, 1.0)
    if t < tb + .3:
        c.rect(c.cx - 380, 420, c.cx + 380, 560, fill="#e53935", out=INK, wd=6, r=30); c.text(c.cx, 490, "SUSCRÍBETE", 72 * pop(seg(t, 0, .3)) + 1, "#ffffff", stroke=5, sc=INK)
        hud(c, 540, 1600, "SI TU PAPÁ ES ASÍ", 80, YEL, u=seg(t, .2, .5), rot=-4)
    else:
        hud(c, 540, 1600, "¡OTRA CUBETA!", 96, AGUA, u=seg(t, tc - .3, tc), rot=-4, st=8)
    return c.fin()

def e5(t, u, d, w, f):
    te = wt(w, "esposa", d * .2); tv = wt(w, "vació", d * .35); tm = wt(w, "malo", d * .6)
    c = C(NOCHE); c.cam(lerp(200, 230, u), 1020, lerp(1.4, 1.55, ease(u)), shake=10 if tv < t < tv + .5 else 0, f=f); calle(c, t)
    k = ease(seg(t, tv - .4, tv))
    cubeta(c, 120, G, 1.0, 0)
    beto(c, 150, G, p=pose(aL=(-150, 20), aR=(150, -20)), cara="miedo" if t > tv else "enojo", mira=1, mojado=t > tv + .3, t=t)
    esposa(c, 330, G, p=pose(aR=(-lerp(60, 170, k), -20), aL=(-lerp(60, 160, k), 20)), cara="enojo" if t < tm else "feliz", mira=-1)
    cubeta(c, lerp(310, 230, k), lerp(1080, 740, k), 1.0)
    if t > tv - .1:
        kk = seg(t, tv - .1, tv + .4)
        for j in range(14):
            r = random.Random(j); c.ell(150 + r.uniform(-60, 60), lerp(760, 1200, (kk + j / 14) % 1), 14, 18, fill=AGUA, out="#0277bd", wd=3)
    if t > tv: hud(c, 540, 1560, "¡SPLASH!", 110, AGUA, u=seg(t, tv, tv + .3), rot=5, st=9)
    if t > tm - .3: burbuja(c, c.cx + 80, 620, "¡lo malo eras tú, viejo!", 40, tail=(40, 110), u=seg(t, tm - .3, tm))
    return c.fin()

def e6(t, u, d, w, f):
    ts = wt(w, "sí", d * .25); tt = wt(w, "toalla", d * .75)
    c = C(NOCHE); c.cam(lerp(560, 520, u), lerp(1000, 1040, u), lerp(1.25, 1.4, ease(u)), f=f); calle(c, t)
    hija(c, 600, G, p=pose(aL=(100, 30), aR=(110, 20)), cara="feliz", mira=1)
    rodrigo(c, 760, G, p=pose(aL=(-100, -40), aR=(-110, -30)), cara="feliz", mira=-1, mojado=1, flores=False, t=t)
    k = ease(seg(t, tt - .6, tt))
    q = beto(c, lerp(260, 420, k), G, p=pose(aR=(-lerp(30, 110, k), -10), aL=(30, 10)), cara="feliz" if t > tt else "triste", mira=1, mojado=1, t=t)
    hx, hy = q["hand_r"]; c.rect(hx - 10, hy - 20, hx + 70, hy + 90, fill="#ffffff", out=INK, wd=4, r=6); c.line([(hx - 10, hy + 70), (hx + 70, hy + 70)], "#e53935", 6)
    if t > ts: burbuja(c, 600, 680, "¡SÍ!", 60, tail=(0, 100), u=seg(t, ts, ts + .2))
    for j in range(5):
        ph = (t * .6 + j / 5) % 1; c.text(680 + math.sin(j * 2 + t) * 120, 780 - ph * 200, "♥", 44, (229, 57, 53, int(255 * (1 - ph))))
    if t > tt: hud(c, 540, 1600, "¡BIENVENIDO, YERNO!", 84, YEL, u=seg(t, tt, tt + .3), rot=-4, st=8)
    hud(c, 540, 330, "FELIZ AÑO", 96, u=seg(t, 0, .3), st=8)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("cubeta", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("cubeta", ESC, POST)
