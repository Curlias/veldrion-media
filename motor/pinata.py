import sys, math
from dosd import *
BG, INK, RED, BLUE, GREEN, GOLD, WOOD, CREAM, PINK = "#f1e4c8", "#2b2118", "#c8323a", "#2f5bb7", "#2e8b57", "#c9a227", "#8a5a2b", "#fff7e6", "#e85d9a"
G = 1120
COLS = [RED, GOLD, BLUE, GREEN, PINK, "#ef7d1f", "#8e44ad"]
PEC = ["SOBERBIA", "AVARICIA", "LUJURIA", "IRA", "GULA", "ENVIDIA", "PEREZA"]

def suelo(c): c.rect(-600, G, 1700, 2400, fill="#e6d3ad"); c.line([(-600, G), (1700, G)], INK, 7)

def pinata(c, x, y, s=1.0, rot=0, rota=0.0, labels=0, lab_sz=30):
    for k in range(7):
        a = math.radians(rot - 90 + k * 360 / 7)
        bx, by = x + math.cos(a) * 95 * s, y + math.sin(a) * 95 * s
        tx, ty = x + math.cos(a) * 250 * s, y + math.sin(a) * 250 * s
        pa = a + math.pi / 2
        c.poly([(bx + math.cos(pa) * 42 * s, by + math.sin(pa) * 42 * s), (tx, ty), (bx - math.cos(pa) * 42 * s, by - math.sin(pa) * 42 * s)], fill=COLS[k], out=INK, wd=5 * s)
        for j in (-1, 0, 1): c.line([(tx, ty), (tx + math.cos(a + j * .3) * 50 * s, ty + math.sin(a + j * .3) * 50 * s)], COLS[(k + 2) % 7], 6 * s)
        if k < labels:
            lx, ly = x + math.cos(a) * 330 * s, y + math.sin(a) * 330 * s
            c.text(lx, ly, PEC[k], lab_sz * s, INK, font=FG, stroke=3, sc=CREAM)
    c.circ(x, y, 110 * s, fill="#d98a4a", out=INK, wd=6 * s)
    for k in range(5): c.arc(x, y, 110 * s * (.35 + k * .13), 200, 340, COLS[k], 5 * s)
    if rota > 0:
        for a in range(0, 360, 50): c.line([(x, y), (x + 120 * s * rota * math.cos(math.radians(a + 15)), y + 120 * s * rota * math.sin(math.radians(a + 15)))], INK, 4)

def fraile(c, x, y, s=1.0, p=None, cara="feliz", mira=1):
    c.poly([(x - 70 * s, y), (x + 70 * s, y), (x + 25 * s, y - 230 * s), (x - 25 * s, y - 230 * s)], fill="#7a5230", out=INK, wd=5 * s)
    c.line([(x - 45 * s, y - 120 * s), (x + 45 * s, y - 120 * s)], "#d9c08f", 6 * s)
    r = palito(c, x, y, s, INK, p=p, cara=cara, mira=mira, pierna=False)
    hx, hy = r["head"]; c.arc(hx, hy, r["hr"] * 1.08, 160, 380, "#7a5230", 14 * s)
    return r

def cuerda(c, x, y, top=380): c.line([(x, top), (x, y - 110)], INK, 4)

def pastelito(c, x, y, s=1.0):
    c.rect(x - 90 * s, y - 60 * s, x + 90 * s, y + 40 * s, fill="#f4a7b9", out=INK, wd=5, r=10)
    c.rect(x - 70 * s, y - 120 * s, x + 70 * s, y - 60 * s, fill=CREAM, out=INK, wd=5, r=10)
    c.line([(x, y - 120 * s), (x, y - 170 * s)], BLUE, 8 * s); c.ell(x, y - 185 * s, 8 * s, 14 * s, fill="#ff9a1f")

def e0(t, u, d, w, f):
    c = C(BG); c.cam(540, 930, 1.15); suelo(c)
    sw = math.sin(t * 2.2) * 10; px = 540 + sw * 3
    cuerda(c, px, 720); pinata(c, px, 720, 1.0, sw)
    pastelito(c, 300, 1100, .9)
    x = seg(t, wt(w, "no") - .1, wt(w, "no") + .3)
    if x > 0:
        c.line([(170, 900), (170 + 260 * x, 900 + 260 * x)], RED, 16); c.line([(430, 900), (430 - 260 * x, 900 + 260 * x)], RED, 16)
    for k in range(3): palito(c, 720 + k * 120, G, .75, INK, p=pose(aR=(150, 10), aL=(-40, 0)), cara="feliz", mira=-1, acc=("pelo",) if k % 2 else ())
    return c.fin()

def e1(t, u, d, w, f):
    c = C(BG); c.cam(540, 930, 1.15); suelo(c)
    for k in range(10):
        x = -60 + k * 130; c.line([(x, 430), (x + 65, 470), (x + 130, 430)], INK, 4); c.poly([(x + 12, 435), (x + 118, 435), (x + 65, 468)], fill=COLS[k % 7])
    c.text(540, 540, "LAS POSADAS", 80 * pop(seg(t, .2, .5)), RED, font=FG, stroke=3, sc=INK)
    cuerda(c, 700, 760, 470); pinata(c, 700, 760, .6, math.sin(t * 2) * 8)
    fraile(c, 300, G, 1.2, p=pose(aR=(120, 10)), cara="feliz", mira=1)
    for k in range(3):
        x = 580 + k * 130; palito(c, x, G, .78, INK, p=pose(aR=(150, 20)), cara="feliz", mira=-1)
    return c.fin()

def e2(t, u, d, w, f):
    c = C(BG); c.cam(540, 860, lerp(1.1, 1.2, u))
    n = 1 + int(cl((t - wt(w, "siete") + .2) / (d - wt(w, "siete") - .3)) * 7) if t > wt(w, "siete") - .2 else 0
    pinata(c, 540, 820, 1.0, 0, labels=min(7, n), lab_sz=34)
    return c.fin()

def venda(c, r, s=1.0):
    hx, hy = r["head"]; c.rect(hx - 50 * s, hy - 22 * s, hx + 50 * s, hy + 4 * s, fill="#1a1410", r=6)

def e3(t, u, d, w, f):
    c = C(BG); c.cam(540, 930, 1.2); suelo(c)
    sw = math.sin(t * 3) * 14
    r = palito(c, 480, G, 1.25, INK, p=pose(aR=(150 + sw, 30), aL=(-40, -20), lean=sw * .6), cara="feliz", mira=1)
    venda(c, r, 1.25); hx, hy = r["hand_r"]; c.line([(hx, hy), (hx + 60, hy - 200)], WOOD, 14)
    cuerda(c, 800, 640, 380); pinata(c, 800, 640, .55, math.sin(t * 2) * 10)
    if t > wt(w, "fe") - .2: c.text(540, 470, "LA FE ES CIEGA", 70 * pop(seg(t, wt(w, "fe") - .2, wt(w, "fe") + .1)), INK, font=FG, stroke=3, sc=CREAM)
    return c.fin()

def e4(t, u, d, w, f):
    ti = wt(w, "rompe") - .1
    c = C(BG); c.cam(560, 860, 1.25, shake=12 if ti < t < ti + .3 else 0, f=f); suelo(c)
    cuerda(c, 700, 640, 300); pinata(c, 700, 640, .75, math.sin(t * 2) * 6, rota=seg(t, ti, ti + .2))
    sw = ease(seg(t, ti - .5, ti)); a = lerp(-60, 50, sw)
    kid = palito(c, 300, G, 1.15, INK, p=pose(aR=(150, -20), aL=(-40, -20)), cara="feliz", mira=1); venda(c, kid, 1.15)
    ox, oy = kid["hand_r"]
    ex, ey = ox + 420 * math.cos(math.radians(a - 90)) * 1, oy + 420 * math.sin(math.radians(a - 90))
    c.line([(ox, oy), (ex, ey)], WOOD, 22)
    c.text((ox + ex) / 2 - 20, (oy + ey) / 2, "VIRTUD", 34, CREAM, font=FG, stroke=3, sc=INK, rot=-(a - 0))
    if t > ti: c.text(700, 420, "¡PUM!", 120 * pop(seg(t, ti, ti + .25)), RED, font=FR, stroke=10, sc=INK, rot=8)
    return c.fin()

def e5(t, u, d, w, f):
    c = C(BG); c.cam(540, 900, 1.15); suelo(c)
    cuerda(c, 540, 640, 460); pinata(c, 540, 640, .6, 0, rota=1)
    rr = random.Random(9)
    for k in range(40):
        x0 = 540 + rr.uniform(-180, 180); v = rr.uniform(300, 600); t0 = rr.uniform(0, .8)
        y = 660 + (t - t0) * v + 400 * (t - t0) ** 2 if t > t0 else -999
        if y > 0: c.ell(x0 + (t - t0) * rr.uniform(-80, 80), min(y, G - 12), 16, 10, fill=COLS[k % 7], out=INK, wd=3)
    for k in range(4): palito(c, 150 + k * 260 + (0 if k < 2 else 40), G, .8, INK, p=pose(aR=(160, 10), aL=(-160, -10)), cara="feliz", mira=1 if k < 2 else -1, acc=("pelo",) if k % 2 else ())
    if t > wt(w, "bendiciones") - .2: c.text(540, 380, "BENDICIONES", 76 * pop(seg(t, wt(w, "bendiciones") - .2, wt(w, "bendiciones") + .1)), GREEN, font=FG, stroke=4, sc=INK)
    return c.fin()

def e6(t, u, d, w, f):
    c = C(BG); c.cam(540, 900, 1.1)
    c.rect(-200, 300, 1300, 1500, fill="#cfe0ea", out=INK, wd=6)
    for poly_, col in (([(60, 700), (260, 620), (330, 760), (240, 900), (120, 860)], "#d9c08f"), ([(430, 560), (560, 540), (600, 640), (500, 700), (420, 650)], "#d9c08f"), ([(760, 480), (1000, 460), (1040, 620), (880, 680), (760, 600)], "#d9c08f")):
        c.poly(poly_, fill=col, out=INK, wd=4)
    P = [("CHINA", 900, 560, "China"), ("ITALIA", 560, 590, "Italia"), ("ESPAÑA", 450, 640, "España"), ("MÉXICO", 190, 760, "México")]
    pts = []
    for k, (nm, x, y, wd_) in enumerate(P):
        tk = wt(w, wd_) - .15
        if t > tk:
            c.circ(x, y, 16, fill=RED, out=INK, wd=3); c.text(x, y - 50, nm, 40 * pop(seg(t, tk, tk + .25)), INK, font=FG, stroke=3, sc=CREAM)
            pts.append((x, y))
    for a, b in zip(pts, pts[1:]):
        for q in range(0, 20, 2): c.line([(lerp(a[0], b[0], q / 20), lerp(a[1], b[1], q / 20)), (lerp(a[0], b[0], (q + 1) / 20), lerp(a[1], b[1], (q + 1) / 20))], INK, 5)
    if pts: pinata(c, pts[-1][0], pts[-1][1] - 140, .28, t * 40)
    if t > wt(w, "fiesta") - .1:
        rr = random.Random(3)
        for k in range(30):
            x = rr.uniform(0, 1080); y = (rr.uniform(300, 900) + (t - 4.6) * 600) % 1300 + 300
            c.rect(x, y, x + 16, y + 10, fill=COLS[k % 7])
    return c.fin()

def e7(t, u, d, w, f):
    c = C(BG); c.cam(540, 930, 1.15); suelo(c)
    c.text(540, 470, "¿SABÍAS ESTO?", 92 * pop(seg(t, .05, .35)), RED, font=FG, stroke=3, sc=INK)
    cuerda(c, 560, 760, 560); pinata(c, 560, 760, .6, math.sin(t * 2) * 8)
    fraile(c, 230, G, 1.15, p=pose(aR=(150, 30)), cara="feliz", mira=1)
    for k in range(2): palito(c, 760 + k * 140, G, .8, INK, p=pose(aR=(160, 10), aL=(-160, -10)), cara="feliz", mira=-1, acc=("pelo",) if k else ())
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6, e7]
if __name__ == "__main__":
    if sys.argv[1:] == ["still"]: still("pinata", ESC, post_papel)
    else: render("pinata", ESC, post_papel)
