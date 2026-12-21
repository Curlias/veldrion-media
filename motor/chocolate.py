import sys, math, random
from dosd import *
BG, INK, CAC, RED, GRN, YEL, TUR = "#F1E3C6", "#2b2118", "#6B3A1E", "#C8402A", "#4E8A3A", "#E0B040", "#2E8B8B"
G = 1320
def suelo(c):
    c.rect(-600, G, 1700, 2600, fill="#E2CFA6"); c.line([(-600, G), (1700, G)], INK, 7)
    for x in range(-560, 1700, 120): c.line([(x, G + 30), (x + 50, G + 30)], "#b89a6a", 5)
def grano(c, x, y, s=1.0, rot=0, cara=False, abierto=0.0, tierra=False):
    a = math.radians(rot); dx, dy = math.sin(a), -math.cos(a)
    c.ell(x, y, 34 * s, 52 * s, fill=CAC, out=INK, wd=5 * s)
    c.line([(x - dx * 40 * s, y - dy * 40 * s), (x + dx * 40 * s, y + dy * 40 * s)], "#8a5232", 4 * s)
    if abierto > 0:
        c.ell(x, y - 6 * s, 26 * s * abierto, 38 * s * abierto, fill="#3a2a1a" if tierra else "#9a6a3a")
        if tierra:
            r = random.Random(3)
            for _ in range(12): c.circ(x + r.uniform(-18, 18) * s * abierto, y + r.uniform(-28, 20) * s * abierto, 4 * s, fill="#5a4630")
    if cara:
        for d in (-12, 12): c.circ(x + d * s, y - 10 * s, 6 * s, fill="#fff"); c.circ(x + d * s, y - 10 * s, 3 * s, fill=INK)
        c.arc(x, y + 4 * s, 12 * s, 20, 160, "#fff", 4 * s)
def lluvia(c, t, k=26, seed=2, t0=0.0):
    r = random.Random(seed)
    for q in range(k):
        x = r.uniform(80, 1000); v = r.uniform(500, 900); ph = r.uniform(0, 2.5); rot = r.uniform(-60, 60)
        y = -100 + ((t - t0) * v + ph * 400) % 1700
        if t >= t0: grano(c, x, y, r.uniform(.6, 1.0), rot + t * 90)
def greca(c, y):
    for x in range(-40, 1140, 80):
        c.line([(x, y), (x + 40, y), (x + 40, y - 30), (x + 20, y - 30), (x + 20, y - 15)], RED, 6)
def jarro(c, x, y, s=1.0, espuma=0.0, tilt=0):
    c.poly([(x - 60 * s, y - 120 * s), (x + 60 * s, y - 120 * s), (x + 48 * s, y), (x - 48 * s, y)], fill="#B5603A", out=INK, wd=6)
    c.line([(x - 50 * s, y - 70 * s), (x + 50 * s, y - 70 * s)], "#F1E3C6", 6 * s)
    if espuma > 0:
        for d in (-40, -15, 10, 35): c.circ(x + d * s, y - 125 * s - 8 * math.sin(d), 20 * s * espuma, fill="#d9b48a", out=INK, wd=3)
def tomate(c, x, y, u): 
    if u > 0: k = pop(u); c.circ(x, y, 46 * k, fill=RED, out=INK, wd=5); c.line([(x - 14 * k, y - 46 * k), (x + 14 * k, y - 46 * k)], GRN, 8 * k)
def tamal(c, x, y, u):
    if u > 0: k = pop(u); c.ell(x, y, 34 * k, 60 * k, fill=YEL, out=INK, wd=5); c.line([(x, y - 60 * k), (x, y + 60 * k)], "#b89040", 4 * k)
def guajolote(c, x, y, u):
    if u <= 0: return
    k = pop(u)
    for q in range(6): a = math.radians(-160 + q * 28); c.ell(x - 30 * k + 70 * k * math.cos(a), y - 40 * k + 70 * k * math.sin(a), 22 * k, 34 * k, fill=(CAC, TUR, YEL)[q % 3], out=INK, wd=4)
    c.ell(x, y, 55 * k, 48 * k, fill="#5a3a24", out=INK, wd=5); c.line([(x + 40 * k, y - 20 * k), (x + 60 * k, y - 80 * k)], INK, 8 * k)
    c.circ(x + 62 * k, y - 92 * k, 18 * k, fill="#5a3a24", out=INK, wd=4); c.line([(x + 66 * k, y - 80 * k), (x + 70 * k, y - 50 * k)], RED, 8 * k)
    for d in (-20, 15): c.line([(x + d * k, y + 40 * k), (x + d * k, y + 90 * k)], INK, 6 * k)
def puesto(c):
    c.rect(560, 1000, 1040, G, fill="#C9975A", out=INK, wd=6); c.rect(520, 960, 1080, 1010, fill=TUR, out=INK, wd=6)
def titulo(c, x, y, txt, u, sz=92, col=RED):
    if u > 0: c.text(x, y, txt, sz * pop(u), col, stroke=6, sc=INK)

def e0(t, u, d, w, f):
    c = C(BG); c.cam(540, lerp(980, 900, ease(u)), lerp(1.25, 1.0, ease(u)), shake=4 if t < .5 else 0, f=f)
    suelo(c); greca(c, 300); lluvia(c, t, 30, 2)
    up = .5 + .5 * math.sin(t * 9)
    palito(c, 540, G, 1.4, INK, p=pose(aL=(150 + 15 * up, 0), aR=(-150 - 15 * up, 0)), cara="feliz", acc=("pelo",))
    titulo(c, 540, 470, "+500 AÑOS", seg(t, 0.05, .5), 110)
    titulo(c, 540, 1560, "CACAO = DINERO", seg(t, wt(w, "dinero", d * .7) - .1, wt(w, "dinero", d * .7) + .4), 96, CAC)
    return c.fin()
def e1(t, u, d, w, f):
    c = C(BG); c.cam(lerp(600, 640, u), 960, lerp(1.05, 1.15, u), f=f); suelo(c); puesto(c)
    palito(c, 300, G, 1.25, INK, p=pose(aR=(-100, -10)), cara="feliz", mira=1, acc=("pelo",))
    palito(c, 820, 1000, 1.0, INK, p=pose(aL=(80, 10)), cara="feliz", mira=-1, acc=("moño",))
    for k in range(3):
        x = lerp(380, 560, ease(seg(t, .2 + k * .25, .9 + k * .25))); grano(c, x, 1010 - k * 30, .6, 90)
    tomate(c, 640, 900, seg(t, wt(w, "tomate", 1), wt(w, "tomate", 1) + .35))
    tamal(c, 790, 880, seg(t, wt(w, "tamal", 2), wt(w, "tamal", 2) + .35))
    guajolote(c, 930, 860, seg(t, wt(w, "guajolote", 3), wt(w, "guajolote", 3) + .4))
    titulo(c, 540, 430, "1 grano = 1 tomate", seg(t, wt(w, "tomate", 1), wt(w, "tomate", 1) + .4), 70, INK)
    return c.fin()
def e2(t, u, d, w, f):
    c = C(BG); c.cam(540, 960, lerp(1.0, 1.2, ease(u)), f=f); greca(c, 300)
    tb = wt(w, "barra", 1); tt = wt(w, "tomaban", d * .5)
    if t < tt + .2:
        c.rect(330, 760, 750, 980, fill="#5a3218", out=INK, wd=8, r=20)
        for x in (440, 540, 640): c.line([(x, 770), (x, 970)], "#3a2010", 6)
        k = seg(t, tb, tb + .3)
        if k > 0: c.line([(300, 700), (300 + 480 * k, 700 + 340 * k)], RED, 22); c.line([(780, 700), (780 - 480 * k, 700 + 340 * k)], RED, 22)
    else:
        jarro(c, 540, 1180, 2.0, espuma=seg(t, tt + .3, tt + 1.0))
        titulo(c, 540, 560, "ESPUMOSO", seg(t, wt(w, "espumoso", tt + .3), wt(w, "espumoso", tt + .3) + .3), 90, CAC)
        titulo(c, 540, 680, "y AMARGO", seg(t, wt(w, "amargo", tt + .8), wt(w, "amargo", tt + .8) + .3), 80, INK)
    return c.fin()
def e3(t, u, d, w, f):
    c = C(BG); c.cam(540, lerp(900, 980, u), lerp(1.15, 1.0, ease(u)), f=f); suelo(c); greca(c, 300)
    palito(c, 470, G, 1.3, INK, p=pose(aR=(150, 20), aL=(40, 30)), cara="feliz", mira=1, acc=("pelo",))
    jarro(c, 585, 935, .8); jarro(c, 640, G, 1.1, espuma=seg(t, wt(w, "espuma", d * .8) - .2, d))
    if t > wt(w, "vaciaban", d * .4):
        for k in range(5): y = 945 + ((t * 700 + k * 50) % 230); c.line([(615, y), (625, y + 30)], CAC, 14)
    ch = seg(t, wt(w, "chile", .8), wt(w, "chile", .8) + .35)
    if ch > 0:
        k = pop(ch); c.line([(820, 520), (900, 600), (960, 720)], RED, 40 * k); c.line([(820, 520), (800, 490)], GRN, 10 * k)
        c.text(890, 430, "¡chile!", 60 * k, RED, stroke=4, sc=INK)
    return c.fin()
def e4(t, u, d, w, f):
    c = C(BG); c.cam(540, 960, lerp(1.0, 1.5, ease(u)), f=f); greca(c, 380); greca(c, 1600)
    grano(c, 540, 980, 4.0 + .2 * math.sin(t * 6), math.sin(t * 3) * 8, cara=True)
    c.text(830, 700, "?", 160 + 20 * math.sin(t * 5), RED, stroke=6, sc=INK)
    return c.fin()
def e5(t, u, d, w, f):
    c = C(BG); c.cam(lerp(560, 600, u), lerp(980, 1060, u), lerp(1.1, 1.45, ease(u)), f=f); suelo(c)
    palito(c, 360, G, 1.3, INK, p=pose(aR=(-110, -20), aL=(-60, 20), lean=10), cara="enojo", mira=1, acc=("pelo",))
    ab = seg(t, wt(w, "vaciaban", .6), wt(w, "vaciaban", .6) + .5); tr = t > wt(w, "tierra", d * .8)
    grano(c, 660, 1060, 2.4, 0, abierto=ab, tierra=tr)
    c.rect(780, G - 80, 980, G, fill="#7a5a3a", out=INK, wd=6, r=10)
    if tr:
        for k in range(6): y = 1200 - ((t * 500 + k * 40) % 140); c.circ(820 - k * 25, y, 8, fill="#5a4630")
    return c.fin()
def e6(t, u, d, w, f):
    c = C(BG); c.cam(540, 960, lerp(1.0, 1.25, ease(u)), shake=6 if seg(t, wt(w, "falso", d * .5) - .05, wt(w, "falso", d * .5) + .35) not in (0, 1) else 0, f=f)
    suelo(c); greca(c, 300)
    tf = wt(w, "falso", d * .5)
    palito(c, 300, G, 1.3, INK, p=pose(aL=(40, 30), aR=(-40, -30)) if t > tf else pose(aR=(-90, 0)), cara="miedo" if t > tf else "feliz", mira=1, acc=("pelo",))
    grano(c, 680, 1080, 2.6, 0, abierto=1.0 if t > tf else 0, tierra=True)
    if t > tf:
        k = pop(seg(t, tf, tf + .35)); c.text(680, 700, "FALSO", 150 * k, RED, stroke=8, sc=INK, rot=12)
    titulo(c, 540, 470, "dinero de chocolate", seg(t, wt(w, "chocolate", d * .8) - .1, wt(w, "chocolate", d * .8) + .3), 58, CAC)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("chocolate", ESC, post_papel, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("chocolate", ESC, post_papel)
