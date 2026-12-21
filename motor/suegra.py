import sys, math
from dosd import *
BG, INK, RED, GREEN, GOLD, PUR = "#fdf6e9", "#2a2230", "#d33b3b", "#2e8b57", "#e2b23a", "#8e4fb8"
G = 1120
TUP = ["#4aa3df", "#e2b23a", "#d33b3b", "#2e8b57", "#e85d9a", "#ef7d1f"]

def comedor(c, t=0, puerta=True):
    c.rect(-600, 0, 1700, G, fill="#ffe1bd"); c.rect(-600, G, 1700, 2400, fill="#d9a46b"); c.line([(-600, G), (1700, G)], INK, 6)
    for k in range(14):
        x = -200 + k * 100; c.arc(x + 50, 430, 50, 20, 160, GREEN, 9)
        c.circ(x + 50, 482, 9, fill=(RED, GOLD)[k % 2])
    c.rect(560, 520, 780, 740, fill="#bfe1f5", out=INK, wd=6); c.line([(670, 520), (670, 740)], INK, 5); c.line([(560, 630), (780, 630)], INK, 5)
    if puerta: c.rect(880, 640, 1060, G, fill="#a8683a", out=INK, wd=6); c.circ(905, 890, 9, fill=GOLD)
    for k, (r, y) in enumerate(((90, 1060), (70, 980), (50, 905))): c.poly([(80 - r, y + 40), (80, y - 50), (80 + r, y + 40)], fill=GREEN, out=INK, wd=4)
    c.circ(80, 850, 14, fill=GOLD)

def mesa(c, x0=260, x1=760, y=960):
    c.rect(x0, y, x1, y + 26, fill="#8a5a2b", out=INK, wd=5); c.rect(x0 + 20, y + 26, x0 + 40, G, fill="#8a5a2b"); c.rect(x1 - 40, y + 26, x1 - 20, G, fill="#8a5a2b")
    c.rect(x0 + 10, y - 6, x1 - 10, y + 4, fill="#ffffff")

def suegra(c, x, y, s=1.0, p=None, cara="neutral", mira=1, bolsa=True, carga=False):
    c.poly([(x - 62 * s, y - 70 * s), (x + 62 * s, y - 70 * s), (x + 24 * s, y - 250 * s), (x - 24 * s, y - 250 * s)], fill=PUR, out=INK, wd=5 * s)
    r = palito(c, x, y, s, INK, p=p, cara=cara, mira=mira, acc=("moño",))
    hx, hy = r["head"]; ex = mira * 14 * s
    for d in (-17, 17): c.circ(hx + d * s + ex, hy - 6 * s, 15 * s, out=INK, wd=4 * s)
    c.line([(hx - 2 * s + ex, hy - 6 * s), (hx + 2 * s + ex, hy - 6 * s)], INK, 4 * s)
    if bolsa:
        bx, by = r["hand_l"]; c.rect(bx - 28 * s, by, bx + 28 * s, by + 50 * s, fill=RED, out=INK, wd=4 * s, r=8 * s); c.arc(bx, by, 20 * s, 180, 360, INK, 4 * s)
    return r

def yo(c, x, y, s=1.0, p=None, cara="feliz", mira=-1, sudor=False, t=0):
    r = palito(c, x, y, s, INK, p=p, cara=cara, mira=mira, acc=("pelo",))
    if sudor:
        hx, hy = r["head"]; q = (t * 1.6) % 1
        c.ell(hx + 50 * s, hy - 10 * s + q * 40, 7 * s, 11 * s, fill="#4aa3df")
    return r

def torre(c, x, y, n, s=1.0):
    for k in range(n):
        yy = y - k * 46 * s
        c.rect(x - 60 * s, yy - 40 * s, x + 60 * s, yy, fill="#f2f2f2", out=INK, wd=4, r=6)
        c.rect(x - 64 * s, yy - 46 * s, x + 64 * s, yy - 34 * s, fill=TUP[k % 6], out=INK, wd=3, r=4)

def e0(t, u, d, w, f):
    c = C(BG); c.cam(560, 975, 1.25); comedor(c, t)
    x = lerp(560, 860, ease(u))
    suegra(c, x, G, 1.15, p={**caminar(t, 1.4, 18), "aR": (75, 35), "aL": (65, 40)}, cara="feliz", mira=1, bolsa=False)
    torre(c, x + 100, G - 150, 9, .85)
    yo(c, 250, G, 1.1, p=pose(aL=(160, 20), aR=(-160, -20)), cara="miedo", mira=1)
    return c.fin()

def e1(t, u, d, w, f):
    tp = wt(w, "polvo") - .2; td = wt(w, "dedo") - .1
    c = C(BG); q = ease(seg(t, td, td + .6)); c.cam(lerp(520, 560, q), lerp(975, 900, q), lerp(1.25, 1.75, q)); comedor(c, t); mesa(c)
    sw = seg(t, td, tp)
    r = suegra(c, 700, G, 1.15, p=pose(aR=(-140 + 0, 0), aL=(20, 10)) if t < td else pose(aL=(80 - 40 * sw, 20), aR=(-20, 0)), cara="enojo" if t > tp else "neutral", mira=-1)
    if t > tp:
        hx, hy = r["hand_l"]
        for k in range(8):
            rr = random.Random(k); c.circ(hx + rr.uniform(-30, 30), hy - 20 - (t - tp) * 60 * rr.uniform(.5, 1.2), 6, fill=(150, 150, 150, 200))
    yo(c, 230, G, 1.1, p=pose(), cara="miedo" if t > tp else "feliz", mira=1, sudor=t > tp, t=t)
    return c.fin()

def e2(t, u, d, w, f):
    ts = wt(w, "sal") - .15
    c = C(BG); c.cam(560, 930, 1.45); comedor(c, t); mesa(c)
    c.ell(600, 935, 70, 26, fill=RED, out=INK, wd=5); c.ell(600, 925, 58, 14, fill="#b5281f")
    if t < ts:
        r = suegra(c, 720, G, 1.15, p=pose(aL=(150, 40)), cara="neutral", mira=-1)
    else:
        sh = math.sin(t * 30) * 8
        r = suegra(c, 720, G, 1.15, p=pose(aL=(120 + sh, 30)), cara="enojo", mira=-1)
        hx, hy = r["hand_l"]; c.rect(hx - 14, hy - 40, hx + 14, hy + 10, fill="#ffffff", out=INK, wd=4, r=6)
        for k in range(10):
            rr = random.Random(k + int(t * 10)); c.circ(hx + rr.uniform(-10, 10), hy + 20 + rr.uniform(0, 100), 3, fill="#ffffff", out="#aaa", wd=1)
    yo(c, 300, G, 1.1, p=pose(), cara="triste" if t > ts else "feliz", mira=1)
    return c.fin()

def regalo2(c, x, y, s=1.0):
    c.rect(x - 50 * s, y - 80 * s, x + 50 * s, y, fill=RED, out=INK, wd=4); c.rect(x - 8 * s, y - 80 * s, x + 8 * s, y, fill=GOLD)
    c.ell(x - 16 * s, y - 88 * s, 18 * s, 10 * s, fill=GOLD, out=INK, wd=3); c.ell(x + 16 * s, y - 88 * s, 18 * s, 10 * s, fill=GOLD, out=INK, wd=3)

def e3(t, u, d, w, f):
    ta = wt(w, "ay") - .1; tg = wt(w, "guarda") - .1
    c = C(BG); c.cam(560, 960, 1.35); comedor(c, t)
    r = suegra(c, 700, G, 1.2, p=pose(aR=(40, 10), aL=(60, 30)), cara="feliz", mira=-1)
    burbuja(c, 560, 560, "Ay, no te hubieras molestado", 36, tail=(100, 120), u=seg(t, ta, ta + .3) if t < tg + .6 else 0)
    if t < tg:
        q = ease(seg(t, 0, .8)); y_ = yo(c, 360, G, 1.1, p=pose(aR=(90 * q, 0)), cara="feliz", mira=1)
        hx, hy = y_["hand_r"]; regalo2(c, lerp(hx, 600, q * .6), hy + 10, 1.0)
    else:
        yo(c, 360, G, 1.1, p=pose(), cara="triste", mira=1)
        bx, by = r["hand_l"]; q = ease(seg(t, tg, tg + .5))
        if q < 1: regalo2(c, lerp(600, bx, q), lerp(r["hand_l"][1] - 10, by + 30, q), 1 - q * .9)
    return c.fin()

def e4(t, u, d, w, f):
    c = C(BG); c.cam(600, 975, 1.25); comedor(c, t)
    n = 2 + int(ease(seg(t, .2, wt(w, "recalentado") + .3)) * 8)
    x = lerp(620, 960, ease(seg(t, wt(w, "va") - .1, d)))
    suegra(c, x, G, 1.15, p={**caminar(t, 1.4, 18), "aR": (75, 35), "aL": (65, 40)}, cara="feliz", mira=1, bolsa=False)
    torre(c, x + 100, G - 150, n, .85)
    yo(c, 300, G, 1.1, p=pose(aL=(160, 20), aR=(-160, -20)), cara="miedo", mira=1)
    return c.fin()

def e5(t, u, d, w, f):
    c = C(BG); c.cam(560, 975, 1.25); comedor(c, t)
    sw = math.sin(t * 8) * 20
    suegra(c, 820, G, 1.15, p=pose(aR=(-150 + sw, -20)), cara="feliz", mira=-1, bolsa=False)
    torre(c, 700, G, 7, .9)
    c.text(560, 470, "ETIQUETA A ALGUIEN", 52 * pop(seg(t, .05, .35)), RED, font=FR, stroke=6, sc="#ffffff")
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:] == ["still"]: still("suegra", ESC, None)
    else: render("suegra", ESC, None)
