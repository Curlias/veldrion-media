import sys, math, random
from dosd import *
BG, INK, RED, RED2, GRN, YEL, CREAM, BLUE = "#F1E3C6", "#2b2118", "#D2232E", "#9E1420", "#2E7A3D", "#F2C230", "#FFF7E6", "#2f5bb7"
G = 1320

def hoja(c, x, y, a, l, w, col, out=INK, vena=True):
    ca, sa = math.cos(a), math.sin(a); pts = []
    for k in range(13):
        t = k / 12; pts.append((t * l, -math.sin(math.pi * t) ** .8 * w))
    for k in range(12, -1, -1):
        t = k / 12; pts.append((t * l, math.sin(math.pi * t) ** .8 * w))
    P = [(x + px * ca - py * sa, y + px * sa + py * ca) for px, py in pts]
    c.poly(P, fill=col, out=out, wd=4)
    if vena: c.line([(x, y), (x + l * .85 * ca, y + l * .85 * sa)], RED2 if col in (RED, "#E8434C") else "#1f5a2b", 3)

def flor(c, x, y, s=1.0, rot=0.0, u=1.0, cara=False, centro=1.0):
    if u <= 0: return
    k = pop(u) * s
    for q in range(6): hoja(c, x, y, math.radians(rot + q * 60 + 30), 200 * k, 46 * k, GRN)
    for q in range(7): hoja(c, x, y, math.radians(rot + q * 360 / 7), 175 * k, 52 * k, RED)
    for q in range(6): hoja(c, x, y, math.radians(rot + 25 + q * 60), 110 * k, 34 * k, "#E8434C")
    r = random.Random(4)
    for q in range(9):
        a = q * 2.4; d = 18 * k * math.sqrt(q)
        c.circ(x + d * math.cos(a), y + d * math.sin(a), 11 * k * centro, fill=YEL, out="#7a5a10", wd=2)
    if cara:
        for dx in (-24, 24): c.circ(x + dx * k, y - 70 * k, 10 * k, fill="#fff", out=INK, wd=3); c.circ(x + dx * k, y - 70 * k, 4 * k, fill=INK)
        c.arc(x, y - 52 * k, 16 * k, 20, 160, INK, 4)

def maceta(c, x, y, s=1.0, col="#B5562E"):
    c.poly([(x - 90 * s, y - 120 * s), (x + 90 * s, y - 120 * s), (x + 65 * s, y), (x - 65 * s, y)], fill=col, out=INK, wd=5)
    c.rect(x - 100 * s, y - 150 * s, x + 100 * s, y - 115 * s, fill=col, out=INK, wd=5)

def suelo(c, col="#E2CFA6"):
    c.rect(-600, G, 1700, 2600, fill=col); c.line([(-600, G), (1700, G)], INK, 7)

def sello(c, x, y, txt, u, col=RED, sz=70, rot=-8):
    if u <= 0: return
    k = pop(u); c.text(x, y, txt, sz * k, col, font=FG, stroke=4, sc=CREAM, rot=rot)

def etiqueta(c, x, y, txt, sz=46, ang=0, col=CREAM, tachado=0.0):
    c.line([(x - 120, y - 140), (x, y - 40)], INK, 4)
    c.rect(x - 190, y - 40, x + 190, y + 40, fill=col, out=INK, wd=5, r=14); c.circ(x - 160, y, 9, fill=INK)
    c.text(x + 10, y, txt, sz, INK, font=FG)
    if tachado > 0: c.line([(x - 150, y), (x - 150 + 320 * tachado, y)], RED, 10)

def mexica(c, x, y, s=1.0, p=None, mira=1):
    c.poly([(x - 60 * s, y - 70 * s), (x + 60 * s, y - 70 * s), (x + 45 * s, y - 175 * s), (x - 45 * s, y - 175 * s)], fill="#F4EAD2", out=INK, wd=4)
    r = palito(c, x, y, s, INK, p=p, cara="feliz", mira=mira)
    hx, hy = r["head"]
    for q, col in enumerate(("#2E8B57", "#2E8B8B", RED, YEL, "#2E8B57", "#2E8B8B", RED)):
        a = math.radians(-150 + q * 20); c.line([(hx, hy - 30 * s), (hx + 110 * s * math.cos(a), hy - 30 * s + 110 * s * math.sin(a))], col, 16 * s)
    c.rect(hx - 50 * s, hy - 46 * s, hx + 50 * s, hy - 30 * s, fill=YEL, out=INK, wd=3)
    return r

def fraile(c, x, y, s=1.0, p=None, mira=1):
    c.poly([(x - 70 * s, y), (x + 70 * s, y), (x + 25 * s, y - 230 * s), (x - 25 * s, y - 230 * s)], fill="#7a5230", out=INK, wd=5 * s)
    c.line([(x - 45 * s, y - 120 * s), (x + 45 * s, y - 120 * s)], "#d9c08f", 6 * s)
    r = palito(c, x, y, s, INK, p=p, cara="feliz", mira=mira, pierna=False)
    hx, hy = r["head"]; c.arc(hx, hy, r["hr"] * 1.08, 160, 380, "#7a5230", 14 * s); return r

def e0(t, u, d, w, f):
    c = C(BG); c.cam(540, lerp(980, 940, u), lerp(1.25, 1.0, ease(seg(t, 0, 1.2))), f=f)
    for q in range(8):
        a = q * .785 + t * .4; c.line([(540, 900), (540 + 1400 * math.cos(a), 900 + 1400 * math.sin(a))], "#EAD5AE", 90)
    flor(c, 540, 900, 2.2, t * 25, seg(t, 0, .5), cara=True)
    sello(c, 540, 330, "HECHA EN MÉXICO", seg(t, wt(w, "mexicana", .6), wt(w, "mexicana", .6) + .3), RED, 74)
    ta = wt(w, "apellido", d * .7)
    if t > ta - .1:
        sw = math.sin((t - ta) * 6) * 14 * math.exp(-(t - ta)); c.cam(540, 940 + sw * 0, 1.0, f=f)
        etiqueta(c, 700, 1500, "¿ ? ? ?", 60)
    return c.fin()

def e1(t, u, d, w, f):
    c = C(BG); c.cam(lerp(560, 520, u), 960, lerp(1.05, 1.15, ease(u)), f=f)
    suelo(c, "#D9C29A")
    for k in range(5): c.poly([(-200 + k * 300, G), (-60 + k * 300, G - 240), (80 + k * 300, G)], fill="#C9B184", out=INK, wd=4)
    c.poly([(600, G - 40), (980, G - 40), (900, G - 380), (680, G - 380)], fill="#B8A07A", out=INK, wd=5)
    for k in range(4): c.rect(640 + k * 15, G - 40 - (k + 1) * 85, 940 - k * 15, G - 40 - k * 85, out=INK, wd=4)
    mexica(c, 330, G, 1.3, p=pose(aR=(-120, -20), aL=(30, 10)), mira=1)
    flor(c, 560, 860, .7, t * 10, seg(t, .1, .5))
    tc = wt(w, "pintaban", d * .55); k = seg(t, tc, tc + 1.6)
    c.rect(130, 470, 470, 760, fill=CREAM, out=INK, wd=5)
    if k > 0: c.rect(130, 470, 130 + 340 * k, 760, fill=RED + "E0")
    tn = wt(w, "cuetlaxóchitl", d * .35)
    if t > tn - .1: c.text(540, 300, "CUETLAXÓCHITL", 82 * pop(seg(t, tn - .1, tn + .25)), RED, font=FG, stroke=5, sc=CREAM)
    return c.fin()

def e2(t, u, d, w, f):
    c = C("#24304F"); c.cam(540, lerp(1000, 960, u), lerp(1.0, 1.12, ease(u)), f=f)
    for q in range(40):
        r = random.Random(q); c.circ(r.uniform(-100, 1180), r.uniform(0, 700), r.uniform(2, 5), fill="#FFF6D0")
    c.glow(540, 300, 80, (255, 230, 140), 140); c.circ(540, 300, 26, fill="#FFE27A")
    suelo(c, "#8A6A4A")
    c.poly([(240, 1000), (540, 760), (840, 1000)], fill="#7a5230", out=INK, wd=6); c.rect(280, 1000, 800, G, fill="#5a3a22", out=INK, wd=6)
    c.ell(540, 1250, 70, 30, fill="#E8D7A8", out=INK, wd=4); c.circ(540, 1225, 18, fill="#F2C9A0", out=INK, wd=3)
    palito(c, 430, G - 10, .7, INK, p=pose(sit=True), cara="feliz", mira=1); palito(c, 660, G, .85, INK, cara="feliz", mira=-1)
    tp = wt(w, "pusieron", d * .4)
    for q, x in enumerate((150, 930, 330, 750)):
        flor(c, x, 1180 - (q % 2) * 80, .45, 0, seg(t, tp + q * .35, tp + q * .35 + .3))
    fraile(c, 120 + 140 * ease(seg(t, 0, 1.0)), G + 40, 1.0, p=pose(aR=(-100, -10)), mira=1)
    tx = wt(w, "taxco", d * .3); sello(c, 540, 560, "TAXCO · SIGLO XVII", seg(t, tx, tx + .3), YEL, 64, 0)
    td = wt(w, "diciembre", d * .85)
    if t > td - .1:
        k = pop(seg(t, td - .1, td + .25)); c.rect(700, 1440, 1000, 1700, fill=CREAM, out=INK, wd=5); c.rect(700, 1440, 1000, 1510, fill=RED, out=INK, wd=5)
        c.text(850, 1475, "DICIEMBRE", 40 * k, CREAM, font=FG); c.text(850, 1610, "25", 120 * k, INK, font=FG)
    return c.fin()

def e3(t, u, d, w, f):
    c = C(BG); c.cam(540, 960, lerp(1.08, 1.0, ease(u)), f=f)
    c.rect(-200, 380, 1300, 1260, fill="#CFE3EA", out=INK, wd=5)
    c.poly([(60, 1200), (120, 900), (260, 780), (420, 820), (470, 1000), (380, 1200)], fill="#C9B184", out=INK, wd=5); c.text(270, 1020, "MÉXICO", 46, INK, font=FG)
    c.poly([(640, 780), (1000, 700), (1060, 900), (980, 1080), (700, 1060)], fill="#B9C79A", out=INK, wd=5); c.text(860, 890, "EE. UU.", 46, INK, font=FG)
    ty = wt(w, "1828", .3); sello(c, 540, 300, "1828", seg(t, ty, ty + .3), INK, 150, 0)
    tl = wt(w, "llevó", d * .6); k = ease(seg(t, tl - .4, d - .3))
    for q in range(12):
        x = lerp(330, 860, q / 11)
        if q / 11 <= k: c.circ(x, 900 - math.sin(math.pi * q / 11) * 200, 9, fill=RED)
    px = lerp(330, 860, k); py = 900 - math.sin(math.pi * k) * 200
    flor(c, px, py - 40, .32, t * 40, 1.0)
    palito(c, lerp(200, 760, ease(seg(t, wt(w, "poinsett", d * .3), d))), G + 230, 1.2, INK, p=caminar(t, 1.4, 22), cara="feliz", mira=1, acc=("sombrero",))
    tp = wt(w, "poinsett", d * .3)
    if t > tp: c.text(540, 1700, "JOEL POINSETT", 64 * pop(seg(t, tp, tp + .3)), INK, font=FG, stroke=4, sc=CREAM)
    return c.fin()

def e4(t, u, d, w, f):
    c = C(BG); c.cam(560, 1080, lerp(1.2, 1.28, u), f=f)
    suelo(c); maceta(c, 400, G + 100, 1.4); flor(c, 400, 930, 1.0, math.sin(t * 2) * 6)
    ta = wt(w, "apellido", d * .35); tm = wt(w, "mundo", d * .85)
    etiqueta(c, 760, 1180, "CUETLAXÓCHITL" if t < ta + .5 else "POINSETTIA", 34 if t < ta + .5 else 42, tachado=0 if t > ta + .5 else seg(t, ta - .3, ta + .3))
    if t > ta + .5: sello(c, 720, 1300, "NUEVO NOMBRE", seg(t, ta + .5, ta + .8), RED, 44)
    if t > tm - .6:
        k = seg(t, tm - .6, tm + .6)
        c.circ(540, 520, 230 * pop(k), fill="#8EC5E0", out=INK, wd=6)
        for q in range(10):
            a = q * .63; r_ = 150 * (q % 3 + 1) / 3; flor(c, 540 + r_ * math.cos(a), 520 + r_ * math.sin(a), .16, 0, seg(t, tm - .5 + q * .08, tm - .2 + q * .08))
    return c.fin()

def e5(t, u, d, w, f):
    c = C(BG); tp = wt(w, "puntito", d * .65)
    z = lerp(1.0, 2.6, ease(seg(t, tp - .5, tp + .8))); c.cam(540, 960, z, f=f)
    flor(c, 540, 960, 2.0, 0, 1.0, centro=1 + .4 * math.sin(t * 8) * (t > tp))
    tr = wt(w, "pétalos", d * .25); th = wt(w, "hojas", d * .4)
    if tr < t < tp - .4: sello(c, 540, 420, "¿PÉTALOS?", seg(t, tr - .2, tr + .1), INK, 80, 0)
    if th < t < tp - .4:
        for a in (30, 150, 270): c.line([(540 + 420 * math.cos(math.radians(a)), 960 + 420 * math.sin(math.radians(a))), (540 + 260 * math.cos(math.radians(a)), 960 + 260 * math.sin(math.radians(a)))], INK, 10)
        sello(c, 540, 1520, "SON HOJAS", seg(t, th, th + .3), RED, 96, 0)
    if t > tp:
        c.glow(540, 960, 70, (255, 230, 120), 160)
        c.text(540, 1080, "LA FLOR", 34 * pop(seg(t, tp, tp + .3)), INK, font=FG, stroke=3, sc=CREAM)
    return c.fin()

def e6(t, u, d, w, f):
    c = C(BG); c.cam(540, 960, lerp(1.1, 1.0, ease(u)), f=f)
    suelo(c)
    for q, x in enumerate((180, 900)): maceta(c, x, G + 60, .9); flor(c, x, 1060, .6, 0, seg(t, .1 + q * .2, .4 + q * .2))
    maceta(c, 540, G + 120, 1.3); flor(c, 540, 900, 1.05, math.sin(t * 3) * 5, 1.0, cara=True)
    tn = wt(w, "cuetlaxóchitl", d * .6)
    if t > tn - .15:
        k = pop(seg(t, tn - .15, tn + .3)); c.text(540, 380, "CUETLAXÓCHITL", 68 * k, RED, font=FG, stroke=6, sc=CREAM)
        c.text(540, 500, "kwet-la-SHO-chitl", 46 * k, INK, font=FG)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("nochebuena", ESC, post_papel, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("nochebuena", ESC, post_papel)
