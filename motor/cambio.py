import sys, math, random
from dosd import *
INK, WALL, WALL2, FLOOR, YEL = "#2b2118", "#ffe5d9", "#ffcad4", "#b5835a", "#ffd600"
MEMO, ABU, PRI, MON, MON2 = "#2a9d8f", "#9d4edd", "#f4a261", "#ffc300", "#e09f00"
G = 1300
POST = None

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def comedor(c, t):
    c.rect(-1400, -800, 2800, G, fill=WALL); c.rect(-1400, -800, 2800, 400, fill=WALL2)
    for k in range(-10, 20):  # papel picado
        x = k * 120; col = ("#ef476f", "#06d6a0", "#118ab2", "#ffd166")[k % 4]
        c.poly([(x, 120), (x + 110, 120), (x + 95, 230 + 8 * math.sin(t * 3 + k)), (x + 15, 230 + 8 * math.sin(t * 3 + k))], fill=col, out=INK, wd=3)
    c.line([(-1400, 120), (2800, 120)], INK, 4)
    c.rect(-1400, G, 2800, 3000, fill=FLOOR); c.line([(-1400, G), (2800, G)], INK, 7)

def mesa(c, x=540, w=520):
    c.rect(x - w, 1080, x + w, 1120, fill="#8d5524", out=INK, wd=6, r=8)
    c.rect(x - w + 30, 1120, x - w + 60, G, fill="#6f4518", out=INK, wd=5); c.rect(x + w - 60, 1120, x + w - 30, G, fill="#6f4518", out=INK, wd=5)
    c.ell(x - 200, 1062, 90, 22, fill="#fff", out=INK, wd=4); c.ell(x - 200, 1052, 60, 14, fill="#c1121f")  # pozole
    c.ell(x + 200, 1062, 90, 22, fill="#fff", out=INK, wd=4); c.circ(x + 200, 1040, 26, fill="#7b2cbf", out=INK, wd=3)

def moneda(c, x, y, r=26, gir=0.0):
    w = max(.15, abs(math.cos(gir)))
    c.ell(x, y, r * w, r, fill=MON, out=INK, wd=4)
    if w > .5: c.ell(x, y, r * w * .62, r * .62, out=MON2, wd=4)

def silla(c, x):
    c.rect(x - 90, 760, x + 90, 1120, fill="#9c6644", out=INK, wd=6, r=10)
    c.rect(x - 100, 1100, x + 100, 1140, fill="#7f5539", out=INK, wd=6)
    c.rect(x - 90, 1140, x - 60, G, fill="#7f5539", out=INK, wd=5); c.rect(x + 60, 1140, x + 90, G, fill="#7f5539", out=INK, wd=5)

def memo(c, x, y, s=1.0, p=None, cara="neutral", mira=1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("bigote",))
    nx, ny = q["neck"]; c.rect(nx - 40 * s, ny + 12 * s, nx + 40 * s, ny + 118 * s, fill=MEMO, out=INK, wd=5, r=12 * s)
    return q

def abuela(c, x, y, s=1.05, p=None, cara="feliz", mira=-1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]; c.poly([(nx - 40 * s, ny + 12 * s), (nx + 40 * s, ny + 12 * s), (nx + 74 * s, ny + 165 * s), (nx - 74 * s, ny + 165 * s)], fill=ABU, out=INK, wd=5)
    c.rect(nx - 30 * s + mira * 8 * s, ny + 70 * s, nx + 30 * s + mira * 8 * s, ny + 158 * s, fill="#fff3e0", out=INK, wd=3)
    hx, hy = q["head"]; c.circ(hx + mira * 14 * s - 16 * s, hy - 6 * s, 14 * s, out=INK, wd=3); c.circ(hx + mira * 14 * s + 16 * s, hy - 6 * s, 14 * s, out=INK, wd=3)
    return q

def primo(c, x, y, s=.95, p=None, cara="feliz", mira=1, col=PRI):
    q = palito(c, x, y, s, INK, wd=10, p=p, cara=cara, mira=mira, acc=("pelo",))
    nx, ny = q["neck"]; c.rect(nx - 36 * s, ny + 12 * s, nx + 36 * s, ny + 112 * s, fill=col, out=INK, wd=5, r=10 * s)
    return q

def cochinito(c, x, y, s=1.0, boca=0.0):
    c.ell(x, y, 120 * s, 90 * s, fill="#ff8fab", out=INK, wd=6)
    c.ell(x + 120 * s, y + 5 * s, 34 * s, 30 * s, fill="#ffb3c6", out=INK, wd=5)
    for d in (-12, 12): c.circ(x + 120 * s, y + 5 * s + d * s * .6, 6 * s, fill=INK)
    c.poly([(x + 50 * s, y - 70 * s), (x + 80 * s, y - 120 * s), (x + 95 * s, y - 60 * s)], fill="#ff8fab", out=INK, wd=5)
    c.circ(x + 75 * s, y - 25 * s, 7 * s, fill=INK)
    for d in (-60, 50): c.rect(x + d * s - 14 * s, y + 70 * s, x + d * s + 14 * s, y + 110 * s, fill="#ff8fab", out=INK, wd=4)
    c.rect(x - 40 * s, y - 92 * s - 6 * boca, x + 20 * s, y - 80 * s + 6 * boca, fill=INK, r=5)

def lluvia(c, t, x0, y0, n, t0, spread=120, seed=1, top=0):
    """monedas que brotan de (x0,y0) desde t0 y caen al piso"""
    for k in range(n):
        r = random.Random(seed * 100 + k); tk = t0 + k * .045
        if t < tk: continue
        dt = t - tk; vx = r.uniform(-spread, spread) * 2.2; vy = r.uniform(-900, -400)
        x = x0 + vx * dt; y = y0 + vy * dt + 1800 * dt * dt
        if y > G - 22: y = G - 22 - r.uniform(0, 30); x = x0 + vx * ((-vy + math.sqrt(vy * vy + 4 * 1800 * (G - y0))) / 3600)
        moneda(c, x, y, r.uniform(20, 28), gir=t * 9 + k)

def tin(c, t, x, y, u=1.0):
    if u <= 0: return
    for k in range(3):
        ph = (t * 1.3 + k / 3) % 1
        c.text(x + (k - 1) * 120 + math.sin(t * 4 + k) * 20, y - ph * 200, "tin", 46, (255, 195, 0, int(255 * (1 - ph))), stroke=4, sc=INK)

def e0(t, u, d, w, f):
    tc = wt(w, "cambio", d * .35); tl = wt(w, "llovieron", d * .6); tm = wt(w, "monedas", d * .8)
    k = ease(seg(t, tl - .2, tm + .4))
    c = C(WALL); c.cam(lerp(600, 560, k), lerp(1040, 960, k), lerp(1.45, 1.1, k), shake=10 if tl < t < tl + .8 else 2, f=f)
    comedor(c, t); mesa(c)
    abuela(c, 860, G, p=pose(aR=(-140, -30), aL=(40, 10)), cara="enojo", mira=-1)
    memo(c, 380, G, 1.05, p=pose(aR=(-60, -40), aL=(60, 40)) if t < tl else pose(aR=(-150, -20), aL=(150, 20)), cara="neutral" if t < tl else "miedo", mira=1)
    if t < tl + .4: burbuja(c, 500, 600, "no traigo cambio", 44, tail=(-10, 100), u=seg(t, 0, .25))
    burbuja(c, 820, 640, "¿y la cena?", 40, tail=(10, 100), u=seg(t, 0, .2))
    if t > tl:
        lluvia(c, t, 300, 1000, 40, tl, seed=1); lluvia(c, t, 460, 1000, 40, tl + .1, seed=2); tin(c, t, 380, 620)
    if t > tm: hud(c, 540, 1600, "¡LE LLOVIERON MONEDAS!", 68, YEL, u=seg(t, tm, tm + .3), rot=-4, st=8)
    return c.fin()

def e1(t, u, d, w, f):
    te = wt(w, "pueblo", .3); tn = wt(w, "traes", d * .25); ts = wt(w, "salen", d * .45); tm = wt(w, "Memo", d * .6); tc = wt(w, "coopera", d * .75)
    c = C(WALL); c.cam(lerp(380, 600, ease(u)), 1000, 1.2, f=f); comedor(c, t)
    # el bote de la cena
    bx = 760; c.rect(bx - 90, 900, bx + 90, 1080, fill="#bde0fe", out=INK, wd=6, r=14); c.text(bx, 990, "CENA", 40, INK)
    c.rect(560, 1080, 1100, 1110, fill="#8d5524", out=INK, wd=5)
    c.rect(600, 1110, 630, G, fill="#6f4518", out=INK, wd=4); c.rect(1030, 1110, 1060, G, fill="#6f4518", out=INK, wd=4)
    for j, (x, col) in enumerate(((900, PRI), (1010, "#e63946"))):
        dj = seg(t, .6 + j * .8, 1.3 + j * .8)
        primo(c, x, G, .9, p=pose(aR=(-lerp(20, 120, math.sin(dj * math.pi)), -20)), cara="feliz", mira=-1, col=col)
        if 0 < dj < 1: moneda(c, lerp(x - 70, bx, dj), lerp(880, 860, dj) - 140 * math.sin(dj * math.pi), 22, gir=t * 8)
    x = lerp(120, 420, ease(seg(t, 0, tm + 1)))
    memo(c, x, G, 1.0, p=caminar(t, 1.6, 22) if t < tm + 1 else pose(aR=(-40, -60), aL=(40, 60)), cara="feliz", mira=1)
    if t > tc: lluvia(c, t, x, 1000, 12, tc, spread=60, seed=3)
    hud(c, 540, 300, "EN ESTE PUEBLO", 90, u=seg(t, te, te + .3))
    hud(c, 540, 415, "SI DICES QUE NO TRAES", 64, YEL, u=seg(t, tn - .3, tn))
    hud(c, 540, 505, "¡TE SALEN MONEDAS!", 70, YEL, u=seg(t, ts - .2, ts + .1))
    hud(c, 540, 1590, "MEMO NUNCA COOPERA", 80, u=seg(t, tm, tm + .3), rot=-4)
    return c.fin()

def e2(t, u, d, w, f):
    tn = wt(w, "negó", .3); tl = wt(w, "llegaron", d * .55); tc = wt(w, "cuello", d * .85)
    k = ease(seg(t, tn, tc + .2))
    c = C(WALL); c.cam(400, lerp(950, 900, k), lerp(1.25, 1.1, k), shake=14 if tc < t < tc + .5 else 3, f=f); comedor(c, t)
    silla(c, 400)
    memo(c, 400, 1100, 1.0, p=pose(sit=True, aR=(-150, -20), aL=(150, 20)), cara="grita" if t > tc else "neutral", mira=1)
    if t < tl: burbuja(c, 640, 560, "¡que no traigo!", 46, tail=(-60, 100), u=seg(t, 0, .25))
    h = lerp(G, 985, k)  # montaña de monedas
    pts = [(400 + dx, h + abs(dx) ** 1.8 * .004) for dx in range(-420, 421, 30)]
    c.poly([(-20, G)] + [(x, min(G, y)) for x, y in pts] + [(820, G)], fill=MON, out=INK, wd=5)
    for j in range(60):
        r = random.Random(j); dx = r.uniform(-380, 380); y = h + abs(dx) ** 1.8 * .004 + r.uniform(10, 300)
        if y < G - 10: moneda(c, 400 + dx, y, 22, gir=j)
    lluvia(c, t, 400, 820, 30, tn, spread=200, seed=4)
    if t > tc: hud(c, 540, 1600, "¡HASTA EL CUELLO!", 96, YEL, u=seg(t, tc, tc + .3), rot=-4, st=8)
    return c.fin()

def e3(t, u, d, w, f):
    tl = wt(w, "loco", .4); tp = wt(w, "pueblo", d * .3); tt = wt(w, "tintineo", d * .45); ta = wt(w, "abuela", d * .7); tc = wt(w, "cochinito", d * .9)
    if t < ta - .2:
        c = C("#1b263b"); c.cam(540, lerp(980, 900, u * 2), lerp(1.1, .9, ease(seg(t, 0, ta))), f=f)
        c.rect(-1400, -800, 2800, 3000, fill="#1b263b")
        for k in range(30):
            r = random.Random(k); c.circ(r.uniform(-500, 1600), r.uniform(-300, 600), 3, fill="#fff8e1")
        for k in range(-3, 6):  # casitas del pueblo
            x = k * 300; hh = 300 + (k * 37) % 120
            c.rect(x - 120, G - hh, x + 120, G, fill=("#e76f51", "#2a9d8f", "#e9c46a")[k % 3], out=INK, wd=6)
            c.rect(x - 40, G - hh + 70, x + 40, G - hh + 150, fill="#ffe082", out=INK, wd=4)
            if t > tp + k * .08: c.text(x, G - hh - 60 - 20 * math.sin(t * 6 + k), "tin tin", 40, MON, stroke=4, sc=INK)
        c.rect(-1400, G, 2800, 3000, fill="#3d405b")
        hud(c, 540, 330, "¿LO MÁS LOCO?", 100, u=seg(t, 0, .3), st=8)
    else:
        k = ease(seg(t, ta - .2, tc))
        c = C(WALL); c.cam(lerp(700, 560, k), 960, lerp(1.3, 1.05, k), f=f); comedor(c, t); silla(c, 400)
        memo(c, 400, 1100, 1.0, p=pose(sit=True, aR=(-150, -20), aL=(150, 20)), cara="miedo", mira=1)
        c.poly([(-20, G), (40, 1040), (400, 985), (760, 1040), (820, G)], fill=MON, out=INK, wd=5)
        for j in range(30):
            r = random.Random(j); moneda(c, 400 + r.uniform(-330, 330), r.uniform(1060, 1260), 22, gir=j)
        ax = lerp(1300, 920, ease(seg(t, ta - .2, ta + .8)))
        q = abuela(c, ax, G, p=caminar(t, 1.3, 18) if t < ta + .8 else pose(aR=(-100, -30), aL=(-90, -30)), cara="feliz", mira=-1)
        cochinito(c, ax - 40, 1010, .8, boca=seg(t, tc, tc + .3))
        if t > tc: hud(c, 540, 1600, "EL COCHINITO", 96, "#ff8fab", u=seg(t, tc, tc + .3), rot=-4, st=8)
    return c.fin()

def e4(t, u, d, w, f):
    ts = wt(w, "Suscríbete", .1); tg = wt(w, "gritó", d * .5); ti = wt(w, "invito", d * .8)
    c = C(WALL); k = ease(seg(t, tg, ti))
    c.cam(lerp(470, 420, k), lerp(900, 820, k), lerp(1.0, 1.5, k), shake=12 if ti < t < ti + .5 else 2, f=f); comedor(c, t); silla(c, 400)
    memo(c, 400, 1100, 1.0, p=pose(sit=True, aR=(-170, -10), aL=(170, 10)), cara="grita" if t > tg else "miedo", mira=1)
    c.poly([(-20, G), (40, 1040), (400, 985), (760, 1040), (820, G)], fill=MON, out=INK, wd=5)
    for j in range(30):
        r = random.Random(j); moneda(c, 400 + r.uniform(-330, 330), r.uniform(1060, 1260) + 4 * math.sin(t * 8 + j), 22, gir=j + t)
    abuela(c, 920, G, p=pose(aR=(-100, -30), aL=(-90, -30)), cara="feliz", mira=-1); cochinito(c, 880, 1010, .8)
    if t < tg:
        hud(c, 540, 330, "SUSCRÍBETE", 100, u=seg(t, 0, .3), st=8); hud(c, 540, 445, "SI TÚ SÍ COOPERAS", 64, YEL, u=seg(t, .15, .45))
    if t > tg - .2: burbuja(c, 420, 560, "¡ya, yo invito!", 54, tail=(0, 100), u=seg(t, tg - .2, tg + .1))
    return c.fin()

def e5(t, u, d, w, f):
    tm = wt(w, "saltaron", d * .2); tc = wt(w, "cochinito", d * .4); ts = wt(w, "sonrió", d * .6); ti = wt(w, "intereses", d * .85)
    c = C(WALL); k = ease(seg(t, ts - .3, ts + .6))
    c.cam(lerp(620, 760, k), lerp(940, 1000, k), lerp(1.0, 1.35, k), f=f); comedor(c, t); silla(c, 400)
    lvl = lerp(985, G, ease(seg(t, 0, tc + .6)))
    c.poly([(-20, G), (40, lvl + 55 * (1 - seg(lvl, 985, G))), (400, lvl), (760, lvl + 55 * (1 - seg(lvl, 985, G))), (820, G)], fill=MON, out=INK, wd=5)
    memo(c, 400, 1100, 1.0, p=pose(sit=True, aR=(-40, -60), aL=(40, 60)), cara="triste", mira=1)
    abuela(c, 960, G, p=pose(aR=(-100, -30), aL=(-90, -30)), cara="feliz", mira=-1)
    cx, cy = 860, 1010; cochinito(c, cx, cy, .7 + .15 * ease(seg(t, 0, tc + 1)), boca=1)
    for j in range(26):
        r = random.Random(j); a = t * 1.4 - j * .06
        if 0 < a < 1:
            x0, y0 = 400 + r.uniform(-300, 300), r.uniform(1000, 1100)
            moneda(c, lerp(x0, cx - 10, a), lerp(y0, cy - 80, a) - 380 * math.sin(a * math.pi), 22, gir=t * 10 + j)
    if t > ts - .2: burbuja(c, 860, 640, "con intereses, mijo", 40, tail=(-20, 100), u=seg(t, ts - .2, ts + .1))
    if t > ti: hud(c, 540, 1620, "¡CON INTERESES!", 100, YEL, u=seg(t, ti, ti + .3), rot=-4, st=8)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("cambio", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("cambio", ESC, POST)
