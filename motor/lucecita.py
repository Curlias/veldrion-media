import sys, math, random
from dosd import *
INK, NOCHE, CASA, PISO, GOLD = "#2b2118", "#1a1d40", "#f1d7a6", "#5d4a3a", "#FFD36B"
ALE, ELV, AM1, AM2 = "#1e88e5", "#c2185b", "#43a047", "#fb8c00"
G = 1320
POST = None
LUZ = (255, 225, 130)

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def calle(c, t, osc=0.0, casa=True, x0=0):
    c.rect(-2000, -800, 4000, G, fill=NOCHE)
    for k in range(40):
        r = random.Random(k); c.circ(r.uniform(-2000, 4000), r.uniform(-800, 500), 3, fill="#fff8e1")
    c.circ(1500, 150, 60, fill="#fff6d0")
    if casa:
        c.rect(-700 + x0, 520, 500 + x0, G, fill=CASA, out=INK, wd=7); c.poly([(-760 + x0, 520), (560 + x0, 520), (-100 + x0, 330)], fill="#a1503b", out=INK, wd=7)
        c.rect(120 + x0, 820, 380 + x0, G, fill="#ffe9b0", out=INK, wd=7)  # puerta abierta con luz
        c.rect(-450 + x0, 700, -200 + x0, 900, fill="#ffe082", out=INK, wd=6)
    for k in range(-3, 8):
        c.rect(700 + k * 600 - 200, 640, 700 + k * 600 + 200, G, fill="#3a3f6b", out=INK, wd=5)
        c.rect(700 + k * 600 - 60, 760, 700 + k * 600 + 60, 880, fill="#22264a", out=INK, wd=4)
    c.rect(-2000, G, 4000, 2800, fill=PISO); c.line([(-2000, G), (4000, G)], INK, 7)
    if osc > 0: c.rect(-2000, -800, 4000, 2800, fill=(5, 5, 20, int(170 * osc)))

def luz(c, x, y, k=1.0, r=22):
    if k <= 0: return
    c.glow(x, y, r * 4.5, LUZ, int(170 * k)); c.circ(x, y, r * pop(min(1, k * 1.5)), fill=(255, 245, 200, int(255 * k)))

def ale(c, x, y, s=1.1, p=None, cara="neutral", mira=1, cel=False):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("pelo", "telefono") if cel else ("pelo",))
    nx, ny = q["neck"]; hx, hy = q["hip"]
    c.poly([(nx - 38 * s, ny + 10 * s), (nx + 38 * s, ny + 10 * s), (hx + 40 * s, hy), (hx - 40 * s, hy)], fill=ALE, out=INK, wd=5)
    return q

def hombro(q, s=1.1, mira=1): return (q["neck"][0] - mira * 75 * s, q["neck"][1] + 20 * s)

def elvira(c, x, y, s=1.15, p=None, cara="neutral", mira=1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]; c.poly([(nx - 42 * s, ny + 10 * s), (nx + 42 * s, ny + 10 * s), (nx + 76 * s, ny + 165 * s), (nx - 76 * s, ny + 165 * s)], fill=ELV, out=INK, wd=5)
    c.poly([(nx - 50 * s, ny + 6 * s), (nx + 50 * s, ny + 6 * s), (nx + 30 * s, ny + 60 * s), (nx - 30 * s, ny + 60 * s)], fill="#7e57c2", out=INK, wd=3)  # rebozo
    return q

def persigna(t, vel=1.4):
    ph = (t * vel) % 1
    a = (-150, -40) if ph < .25 else (-130, -70) if ph < .5 else (-160, -20) if ph < .75 else (-140, -60)
    return pose(aR=a, aL=(30, 10))

def amigo(c, x, y, col, s=1.05, p=None, mira=1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara="feliz", mira=mira, acc=("pelo",))
    nx, ny = q["neck"]; hx, hy = q["hip"]
    c.poly([(nx - 36 * s, ny + 10 * s), (nx + 36 * s, ny + 10 * s), (hx + 38 * s, hy), (hx - 38 * s, hy)], fill=col, out=INK, wd=5)

def e0(t, u, d, w, f):
    tb = wt(w, "bendición", d * .3); tl = wt(w, "lucecita", d * .6); ta = wt(w, "apagó", d * .9)
    c = C(NOCHE); k = ease(u); c.cam(lerp(500, 820, k), 1040, lerp(1.45, 1.3, k), f=f); calle(c, t)
    elvira(c, 250, G, p=pose(aR=(-150, -20), aL=(30, 10)), cara="triste", mira=1)
    x = lerp(560, 1050, k)
    q = ale(c, x, G, p=caminar(t, 1.8, 24), cara="neutral", mira=1)
    hx, hy = hombro(q)
    apaga = seg(t, ta - .4, ta + .1); fl = 1 if apaga <= 0 else (1 - apaga) * (.5 + .5 * (int(t * 20) % 2))
    luz(c, hx, hy - 30 + math.sin(t * 4) * 8, fl)
    if t > ta: c.text(hx, hy - 40, "·", 40, "#888888")
    hud(c, 540, 330, "SIN LA BENDICIÓN", 84, u=seg(t, tb - .4, tb), st=8)
    if t > ta - .2: hud(c, 540, 1600, "SE APAGÓ", 110, GOLD, u=seg(t, ta - .2, ta + .1), rot=-4, st=8)
    return c.fin()

def e1(t, u, d, w, f):
    te = wt(w, "pueblo", .4); tb = wt(w, "bendice", d * .25); tl = wt(w, "lucecita", d * .45); td = wt(w, "dieciséis", d * .75); ta = wt(w, "apenaba", d * .92)
    c = C(NOCHE); c.cam(330, 1040, 1.5, f=f); calle(c, t)
    grande = ease(seg(t, td - .5, td))
    s = lerp(.7, 1.1, grande)
    elvira(c, 180, G, p=persigna(t) if tb < t < td else pose(aR=(-60, -40), aL=(30, 10)), cara="feliz", mira=1)
    q = ale(c, 430, G, s, p=pose(aL=(20, 10), aR=(-20, -10), tilt=-20 * seg(t, td, ta)), cara="feliz" if t < td else "triste", mira=-1 if t < td else 1)
    hx, hy = hombro(q, s, -1 if t < td else 1)
    if t > tl - .3: luz(c, hx, hy - 30 + math.sin(t * 4) * 8, seg(t, tl - .3, tl + .2), 18)
    hud(c, 540, 330, "EN ESTE PUEBLO", 92, u=seg(t, te, te + .3))
    hud(c, 540, 450, "BENDICIÓN = LUCECITA", 70, GOLD, u=seg(t, tl - .2, tl + .1))
    if t > td - .2: hud(c, 540, 1600, "16 AÑOS…", 96, u=seg(t, td - .2, td + .1), rot=-4, st=8)
    if t > ta - .2: hud(c, 540, 1710, "YA SE APENABA", 80, GOLD, u=seg(t, ta - .2, ta + .1), rot=-4)
    return c.fin()

def e2(t, u, d, w, f):
    tn = wt(w, "niño", d * .3); tf = wt(w, "fue", d * .6); tv = wt(w, "voltear", d * .9)
    c = C(NOCHE); k = ease(seg(t, tf - .4, d)); c.cam(lerp(360, 760, k), 1040, lerp(1.45, 1.3, k), f=f); calle(c, t)
    q = elvira(c, 180, G, p=pose(aR=(-150, -20), aL=(30, 10)) if t < tf else pose(aR=(-110, -30)), cara="feliz" if t < tn else "triste", mira=1)
    x = lerp(430, 980, k)
    ale(c, x, G, p=pose(aL=(-30, -60), aR=(30, 60)) if t < tf - .4 else caminar(t, 1.8, 26), cara="enojo", mira=1)
    amigo(c, x + 160, G, AM1, p=caminar(t + .3, 1.8, 24) if t > tf - .4 else pose(), mira=1)
    amigo(c, x + 300, G, AM2, .95, p=caminar(t + .6, 1.8, 24) if t > tf - .4 else pose(), mira=1)
    if t < tf: burbuja(c, 440, 700, "Ya no soy niño, ma", 40, tail=(-40, 110), u=seg(t, .05, .3))
    if t > tv - .3: hud(c, 540, 1600, "SIN VOLTEAR", 100, GOLD, u=seg(t, tv - .3, tv), rot=-4, st=8)
    return c.fin()

def e3(t, u, d, w, f):
    ta = wt(w, "amigos", d * .1); tc = wt(w, "celular", d * .35); to = wt(w, "oscura", d * .9)
    c = C(NOCHE); c.cam(1400, 1060, lerp(1.4, 1.7, ease(u)), f=f); calle(c, t, osc=lerp(0, .75, seg(t, tc, to)), casa=False)
    ka = ease(seg(t, ta - .2, tc))
    amigo(c, lerp(1560, 2300, ka), G, AM1, p=caminar(t, 2.2, 26), mira=1)
    amigo(c, lerp(1700, 2450, ka), G, AM2, .95, p=caminar(t + .4, 2.2, 26), mira=1)
    q = ale(c, 1400, G, p=pose(aR=(-120, -40)), cara="miedo" if t > tc + .3 else "neutral", mira=1 if t < to - .6 else -1, cel=True)
    hx, hy = q["hand_r"]
    pila = 1 - seg(t, tc - .3, tc + .4)
    bx, by = hx + 20, hy - 110
    c.rect(bx, by, bx + 100, by + 50, fill="#ffffff", out=INK, wd=4, r=6); c.rect(bx + 100, by + 15, bx + 110, by + 35, fill=INK)
    if pila > 0: c.rect(bx + 6, by + 6, bx + 6 + 88 * pila, by + 44, fill="#e53935" if pila < .4 else "#43a047")
    if pila <= 0: c.text(bx + 50, by - 30, "0%", 34, "#e53935", stroke=3, sc=INK)
    if t > to - .4: hud(c, 540, 1600, "SOLO", 120, GOLD, u=seg(t, to - .4, to - .1), rot=-4, st=9)
    return c.fin()

def e4(t, u, d, w, f):
    tb = wt(w, "bonito", .4); tl = wt(w, "lucecita", d * .35); to = wt(w, "otra", d * .55); tc = wt(w, "camino", d * .9)
    c = C(NOCHE)
    k = ease(seg(t, tl - .3, d))
    c.cam(lerp(1300, 900, k), lerp(1060, 1000, k), lerp(1.5, .95, k), f=f); calle(c, t, osc=.75)
    ale(c, 1400, G, p=pose(aR=(-60, -40), aL=(30, 10)), cara="miedo" if t < tl else "feliz", mira=-1)
    n = 0 if t < tl - .2 else 1 + int(seg(t, to - .2, tc) * 6)
    for j in range(n):
        x = lerp(1250, 300, j / 6); y = G - 80 - 40 * math.sin(j * 1.3 + t * 2)
        luz(c, x, y, seg(t, (tl - .2) if j == 0 else (to - .2 + (j - 1) * (tc - to) / 6), ((tl - .2) if j == 0 else (to - .2 + (j - 1) * (tc - to) / 6)) + .4), 16)
    if t < tb + .8: hud(c, 540, 330, "¿LO MÁS BONITO?", 92, GOLD, u=seg(t, 0, .3), st=8)
    if t > tc - .4: hud(c, 540, 1600, "LE MARCABAN EL CAMINO", 66, GOLD, u=seg(t, tc - .4, tc - .1), rot=-4)
    return c.fin()

def e5(t, u, d, w, f):
    te = wt(w, "Elvira", d * .4); tp = wt(w, "persignándolo", d * .65); tf = wt(w, "fue", d * .9)
    c = C(NOCHE); c.cam(lerp(500, 330, ease(u)), lerp(1000, 1020, u), lerp(1.2, 1.6, ease(u)), f=f); calle(c, t, osc=.35)
    q = elvira(c, 250, G, p=persigna(t, 1.2), cara="llora", mira=1)
    hx, hy = q["hand_r"]
    for j in range(5):
        ph = (t * .6 + j / 5) % 1; luz(c, lerp(hx, 900, ph), hy - math.sin(ph * math.pi) * 160, 1 - ph, 14)
    ale(c, lerp(900, 560, ease(seg(t, 0, d * .8))), G, p=caminar(t, 2.2, 26) if u < .8 else pose(), cara="triste", mira=-1)
    hud(c, 540, 330, "DOÑA ELVIRA", 92, u=seg(t, te - .3, te), st=8)
    if t > tf - .5: hud(c, 540, 1600, "DESDE QUE SE FUE", 84, GOLD, u=seg(t, tf - .5, tf - .2), rot=-4, st=8)
    return c.fin()

def e6(t, u, d, w, f):
    th = wt(w, "hincó", d * .1); tb = wt(w, "bendición", d * .4); tv = wt(w, "volvió", d * .6); tc = wt(w, "Comenta", d * .85)
    c = C(NOCHE); c.cam(lerp(360, 380, u), lerp(1060, 1000, u), lerp(1.6, 1.4, ease(u)), f=f); calle(c, t, osc=0)
    c.glow(380, 900, 500, (255, 220, 150), int(60 + 60 * seg(t, tv, d)))
    elvira(c, 250, G, p=persigna(t, 1.0) if t > tb else pose(aR=(-60, -40)), cara="feliz", mira=1)
    k = ease(seg(t, th - .3, th + .3))
    q = ale(c, 460, G, p=pose(lL=(lerp(12, 90, k), lerp(0, -80, k)), lR=(-12, lerp(0, 90, k)), aL=(-60, -40), aR=(-60, -40), tilt=-10 * k), cara="llora" if t < tv else "feliz", mira=-1)
    if t > tb - .6 and t < tv: burbuja(c, c.cx, 700, "Ma, échame la bendición", 34, tail=(-20, 110), u=seg(t, tb - .6, tb - .3))
    if t > tv - .4:
        sx, sy = hombro(q, 1.1, -1); kk = ease(seg(t, tv - .4, tv + .2))
        luz(c, lerp(280, sx, kk), lerp(780, sy - 30, kk) + math.sin(t * 4) * 6, 1, 20)
    if t > tc - .3:
        hud(c, 540, 1560, "COMENTA", 90, GOLD, u=seg(t, tc - .3, tc))
        hud(c, 540, 1670, "AMÉN", 100, "#ffffff", u=seg(t, tc - .1, tc + .2))
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("lucecita", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("lucecita", ESC, POST)
