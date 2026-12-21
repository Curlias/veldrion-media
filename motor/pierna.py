import sys, math
from dosd import *
BG, INK, BLUE, RED, GREEN, GOLD, WOOD, CREAM = "#f1e4c8", "#2b2118", "#2f5bb7", "#c8323a", "#2e8b57", "#c9a227", "#8a5a2b", "#fff7e6"
G = 1120
SA = ("bicornio", "bigote", "#1d2a55")
SOL = ("kepi", "fusil", "#2e5c3a")
FR_ = ("bicornio", "bigote", "#2f5bb7")

def suelo(c):
    c.rect(-600, G, 1700, 2400, fill="#e6d3ad"); c.line([(-600, G), (1700, G)], INK, 7)

def bandera_mx(c, x, y, s=1, t=0):
    c.line([(x, y), (x, y + 260 * s)], INK, 7)
    for k, col in enumerate((GREEN, "#ffffff", RED)):
        o = math.sin(t * 4 + k) * 6 * s
        c.poly([(x + k * 40 * s, y + o), (x + (k + 1) * 40 * s, y + o + 3), (x + (k + 1) * 40 * s, y + 80 * s + o + 3), (x + k * 40 * s, y + 80 * s + o)], fill=col)
    c.rect(x, y - 4, x + 120 * s, y + 84 * s, out=INK, wd=4)
    c.circ(x + 60 * s, y + 40 * s, 9 * s, fill=WOOD)

def bandera_fr(c, x, y, s=1):
    for k, col in enumerate((BLUE, "#ffffff", RED)): c.rect(x + k * 30 * s, y, x + (k + 1) * 30 * s, y + 56 * s, fill=col)
    c.rect(x, y, x + 90 * s, y + 56 * s, out=INK, wd=3)

def bota(c, x, y, ang, s=1):
    a = math.radians(ang); dx, dy = math.sin(a), math.cos(a)
    e = (x + dx * 124 * s, y + dy * 124 * s)
    c.line([(x, y), e], INK, 10 * s)
    c.line([(e[0] - dx * 34 * s, e[1] - dy * 34 * s), e], "#1a1410", 22 * s)
    c.line([e, (e[0] + dy * 26 * s, e[1] - dx * 26 * s)], "#1a1410", 18 * s)

def ataud(c, x, y, abierto=True):
    c.poly([(x - 200, y - 50), (x + 200, y - 50), (x + 230, y), (x + 200, y + 50), (x - 200, y + 50), (x - 230, y)], fill=WOOD, out=INK, wd=6)
    if abierto: c.poly([(x - 170, y - 30), (x + 170, y - 30), (x + 190, y), (x + 170, y + 25), (x - 170, y + 25), (x - 190, y)], fill="#f3e2c0", out=INK, wd=3)

def pastel(c, x, y, s=1.0):
    c.rect(x - 150 * s, y - 70 * s, x + 150 * s, y + 70 * s, fill="#f4a7b9", out=INK, wd=6, r=14 * s)
    c.rect(x - 110 * s, y - 160 * s, x + 110 * s, y - 70 * s, fill="#fff1d6", out=INK, wd=6, r=14 * s)
    for k in range(-3, 4): c.circ(x + k * 40 * s, y - 70 * s, 14 * s, fill="#fff", out=INK, wd=3)
    c.circ(x, y - 182 * s, 22 * s, fill=RED, out=INK, wd=4)
    c.line([(x, y - 204 * s), (x + 14 * s, y - 230 * s)], GREEN, 5 * s)

def e0(t, u, d, w, f):
    c = C(BG); c.cam(560, 960, lerp(1.2, 1.32, ease(u))); suelo(c)
    c.rect(400, 1000, 420, G, fill=WOOD); c.rect(700, 1000, 720, G, fill=WOOD)
    ataud(c, 560, 970)
    bota(c, 440, 965, 90, 1.0)
    for k, col in enumerate((RED, "#fff", GOLD, RED)): c.circ(660 + k * 28, 930 + (k % 2) * 16, 18, fill=col, out=INK, wd=3)
    c.text(560, 840, "Q.E.P.D.", 46, INK, font=FG); c.text(560, 890, "LA PIERNA DEL GENERAL", 30, INK, font=FG)
    palito(c, 250, G, 1.25, INK, wd=10, p=pose(aR=(100, 130), aL=(-30, -10)), cara="llora", mira=1, acc=SA + ("muleta",), pierna=False)
    for k, x in enumerate((830, 940)):
        palito(c, x, G, 1.1, INK, p=pose(aR=(-10, 0), aL=(-100, -130)), cara="triste", mira=-1, acc=SOL)
    bandera_mx(c, 690, 600, .9, t)
    return c.fin()

def e1(t, u, d, w, f):
    c = C(BG); c.cam(540, 900, 1.25, shake=3 if t < .4 else 0, f=f)
    s = pop(seg(t, 0, .35)) * (1 + .04 * math.sin(t * 8))
    pastel(c, 540, 930, 1.3 * s)
    for k, (x, y) in enumerate(((290, 640), (800, 600), (840, 860))):
        if t > .3 + k * .25: c.text(x, y, "?", 120, INK, font=FG, rot=(-15 + k * 15))
    return c.fin()

def tienda(c, roto):
    c.rect(160, 560, 920, G, fill=CREAM, out=INK, wd=7)
    for k in range(10): c.poly([(160 + k * 76, 600), (236 + k * 76, 600), (236 + k * 76 - 10, 690), (160 + k * 76 - 10, 690)], fill=RED if k % 2 == 0 else "#fff")
    c.line([(150, 600), (930, 600)], INK, 7)
    c.text(540, 545, "PÂTISSERIE", 62, INK, font=FG)
    c.rect(220, 760, 560, 1000, fill="#cfe4f2", out=INK, wd=7)
    if roto > 0:
        o = (390, 870)
        for a in range(0, 360, 45):
            r = 160 * roto; c.line([o, (o[0] + r * math.cos(math.radians(a + 10)), o[1] + r * .8 * math.sin(math.radians(a + 10)))], INK, 4)
    c.rect(660, 760, 840, G, fill=WOOD, out=INK, wd=7)

def e2(t, u, d, w, f):
    c = C(BG); c.cam(560, 940, 1.15); suelo(c)
    tienda(c, seg(t, wt(w, "destrozaron"), wt(w, "destrozaron") + .3))
    if t > .2: c.text(540, 380, "1838", 120 * pop(seg(t, .2, .5)), RED, font=FG, stroke=4, sc=INK, rot=-6)
    ll = t > wt(w, "quejó")
    palito(c, 330 if t < 2 else 300, G, 1.2, INK, p=pose(aL=(150, 30), aR=(-150, -30)) if ll else pose(), cara="llora" if ll else "feliz", mira=1, acc=("chef", "bigote"))
    if t > wt(w, "soldados") - .2:
        q = t - wt(w, "soldados") + .2
        for k in range(2):
            x = 640 + q * 260 + k * 150
            r = palito(c, x, G, 1.05, INK, p=caminar(q + k * .3, 2.8, 34), cara="feliz", mira=1, acc=SOL[:1] + SOL[2:])
            hx, hy = r["hand_r"]; c.poly([(hx - 30, hy), (hx + 30, hy - 10), (hx + 20, hy + 30)], fill="#f4a7b9", out=INK, wd=3)
    return c.fin()

def papel(c, x, y, txt, s=1.0, col=INK):
    c.rect(x - 150 * s, y - 85 * s, x + 150 * s, y + 85 * s, fill=CREAM, out=INK, wd=6, r=6)
    c.text(x, y, txt, 70 * s, col, font=FG)

def e3(t, u, d, w, f):
    tf = wt(w, "Francia") - .1; ts = wt(w, "seiscientos") - .1
    c = C(BG); c.cam(560, 920, 1.15, shake=9 if ts < t < ts + .3 else 0, f=f); suelo(c)
    palito(c, 260, G, 1.15, INK, p=pose(aR=(150, 20)), cara="miedo" if t > ts else "feliz", mira=1, acc=("chef", "bigote"))
    sp = pop(seg(t, wt(w, "sesenta") - .1, wt(w, "sesenta") + .2))
    if sp: papel(c, 300, 690, "$60,000", .8 * sp)
    if t > tf:
        x = lerp(1300, 820, ease(seg(t, tf, tf + .5)))
        palito(c, x, G, 1.45, INK, p=pose(aL=(150, 20), aR=(-20, 0)), cara="enojo", mira=-1, acc=FR_)
        bandera_fr(c, x + 70, 560, 1.2)
    sb = pop(seg(t, ts, ts + .3))
    if sb: papel(c, 600, 470, "$600,000", 1.2 * sb, RED)
    return c.fin()

def barco(c, x, y, s=1.0, t=0):
    b = math.sin(t * 3 + x * .01) * 6
    c.poly([(x - 150 * s, y + b), (x + 150 * s, y + b), (x + 110 * s, y + 70 * s + b), (x - 110 * s, y + 70 * s + b)], fill=WOOD, out=INK, wd=5)
    c.line([(x, y + b), (x, y - 230 * s + b)], INK, 7)
    c.poly([(x - 10, y - 210 * s + b), (x - 120 * s, y - 40 * s + b), (x - 10, y - 40 * s + b)], fill="#fff", out=INK, wd=4)
    c.poly([(x + 10, y - 200 * s + b), (x + 100 * s, y - 60 * s + b), (x + 10, y - 60 * s + b)], fill="#fff", out=INK, wd=4)
    bandera_fr(c, x, y - 290 * s + b, .7 * s)

def mar(c, t):
    c.rect(-600, 980, 1700, 2400, fill="#8fb3cf")
    for r in range(4):
        y = 1010 + r * 60
        c.line([(x, y + 10 * math.sin(x * .03 + t * 3 + r)) for x in range(-500, 1650, 40)], "#5d86a8", 5)

def fuerte(c, x0, x1, y):
    c.rect(x0, y, x1, G + 400, fill="#c7a77a", out=INK, wd=6)
    for x in range(int(x0), int(x1), 70): c.rect(x, y - 40, x + 40, y, fill="#c7a77a", out=INK, wd=5)

def e4(t, u, d, w, f):
    c = C(BG); c.cam(540, 900, 1.15); mar(c, t)
    c.poly([(-600, 1000), (230, 1000), (300, 1100), (-600, 1100)], fill="#d9c08f", out=INK, wd=5)
    fuerte(c, -200, 300, 820); bandera_mx(c, 150, 560, .9, t)
    c.text(250, 500, "VERACRUZ", 56, INK, font=FG)
    tb = .5
    for k, (xx, s) in enumerate(((560, .9), (800, 1.1), (1020, .85))):
        x = lerp(1500 + k * 150, xx, ease(seg(t, tb + k * .15, tb + k * .15 + 1.0)))
        barco(c, x, 990, s, t)
        tp = t - (wt(w, "Veracruz") + k * .2)
        if tp > 0: c.circ(x - 150 * s, 960, 30 + tp * 80, fill=(200, 200, 200, int(255 * max(0, 1 - tp * 1.2))))
    if t < wt(w, "Francia"):
        burbuja(c, 520, 620, "¡No pago!", 60, tail=(-150, 140), u=seg(t, .1, .4))
    return c.fin()

def e5(t, u, d, w, f):
    ti = wt(w, "destrozó") - .05; tm = wt(w, "Se")
    c = C(BG); c.cam(500, 920, 1.2, shake=14 if ti < t < ti + .4 else 0, f=f); suelo(c)
    fuerte(c, -300, 1400, 1000)
    if t < ti:
        palito(c, 460, 1000, 1.3, INK, p=pose(aR=(170, 10), aL=(-20, -10)), cara="grita", mira=1, acc=SA + ("espada",))
        q = seg(t, wt(w, "bala") - .3, ti)
        if q > 0:
            bx, by = lerp(1300, 470, q), lerp(300, 930, q) - 260 * math.sin(q * math.pi) * .5
            c.circ(bx, by, 26, fill="#1a1410")
            for k in range(1, 5): c.circ(bx + k * 30, by - k * 16, 10 - k * 2, fill=(40, 30, 20, 120))
    else:
        q = t - ti
        palito(c, 440, 1000, 1.3, INK, p=pose(aR=(150, 40), aL=(-60, -20)), cara="miedo" if t < tm else "llora", mira=1,
               acc=SA + (("muleta",) if t > tm else ()), pierna=False)
        lx = 470 + min(q, 1.1) * 220; ly = 880 - 420 * math.sin(min(q, 1.1) / 1.1 * math.pi) + min(q, 1.1) / 1.1 * 100
        bota(c, lx, ly, (q * 720) if q < 1.1 else 92, 1.3)
        if q < .6:
            s = pop(seg(q, 0, .2)); c.text(560, 640, "¡PUM!", 130 * s, RED, font=FR, stroke=10, sc=INK, rot=8)
    return c.fin()

def e6(t, u, d, w, f):
    c = C(BG); c.cam(540, 930, 1.15); suelo(c)
    for k in range(12):
        x = -100 + k * 110; c.line([(x, 470), (x + 55, 520), (x + 110, 470)], INK, 4)
        c.poly([(x + 10, 475), (x + 100, 475), (x + 55, 515)], fill=(GREEN, "#fff", RED)[k % 3])
    c.text(540, 600, "1842", 96 * pop(seg(t, .05, .35)), RED, font=FG, stroke=4, sc=INK)
    off = t * 120
    for k in range(3):
        palito(c, -120 + k * 150 + off, G, 1.0, INK, p=caminar(t + k * .2, 1.8, 22), cara="neutral", mira=1, acc=SOL)
    cx = 420 + off * .5
    c.circ(cx - 140, 1080, 40, fill=WOOD, out=INK, wd=5); c.circ(cx + 140, 1080, 40, fill=WOOD, out=INK, wd=5)
    ataud(c, cx, 1000, abierto=False); c.text(cx, 1000, "PIERNA", 40, CREAM, font=FG)
    palito(c, 960, G, 1.25, INK, p=pose(aR=(100, 130), aL=(-30, -10)), cara="llora", mira=-1, acc=SA + ("muleta",), pierna=False)
    return c.fin()

def e7(t, u, d, w, f):
    c = C(BG); c.cam(540, 930, 1.15); suelo(c)
    s = pop(seg(t, .15, .5))
    if s:
        c.text(540, 470, "LA GUERRA", 104 * s, INK, font=FG)
        c.text(540, 600, "DE LOS PASTELES", 84 * s, RED, font=FG, stroke=3, sc=INK)
    pastel(c, 540, 960, .8)
    palito(c, 220, G, 1.15, INK, p=pose(aR=(150, 40), aL=(-150, -40)), cara="triste", mira=1, acc=SA + ("muleta",), pierna=False)
    palito(c, 870, G, 1.15, INK, p=pose(aL=(140, -60), aR=(-20, 0)), cara="feliz", mira=-1, acc=FR_)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6, e7]
if __name__ == "__main__":
    if sys.argv[1:] == ["still"]: still("pierna", ESC, post_papel)
    else: render("pierna", ESC, post_papel)
