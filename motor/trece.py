import sys, math
from dosd import *
BG, INK, RED, WALL, FLOOR = "#0a0d18", "#e8ecf5", "#ff2a3a", "#161c31", "#0e1220"
G = 1180
LUCES = [(-150, 560), (110, 610), (-60, 700), (170, 760), (-190, 820), (40, 860), (-110, 940), (200, 960), (-230, 1040), (90, 1060)]
COL = [(255, 80, 80), (255, 210, 90), (110, 190, 255), (140, 255, 150)]
REG = [(-330, 60, 90, "#7a2232"), (-220, 50, 70, "#244a7a"), (-120, 70, 110, "#2f6a46"), (-10, 55, 80, "#7a5a22"), (100, 60, 95, "#5a2f7a"),
       (210, 50, 70, "#7a2232"), (310, 62, 100, "#244a7a"), (-280, 45, 60, "#2f6a46"), (-60, 40, 55, "#5a2f7a"), (50, 44, 62, "#7a5a22"),
       (160, 42, 58, "#2f6a46"), (260, 40, 52, "#7a2232")]

def arbol(c, t, x=540, flick=1.0):
    c.rect(x - 22, G - 110, x + 22, G, fill="#3a2a1e")
    for k, (w, y0, y1) in enumerate(((300, 980, 1090), (240, 800, 960), (170, 620, 800), (100, 480, 640))):
        c.poly([(x, y0 - 40 - (y1 - y0) * .5 if k == 3 else y0 - 60), (x - w, y1), (x + w, y1)], fill="#123222", out="#1f4a33", wd=5)
    for q, (dx, y) in enumerate(LUCES):
        on = flick * (.55 + .45 * math.sin(t * 5 + q * 1.7))
        col = COL[q % 4]
        if on > .25: c.glow(x + dx, y, 34, col, int(90 * on)); c.circ(x + dx, y, 9, fill=col + (int(255 * min(1, on + .2)),))
    c.poly([(x, 400), (x + 14, 440), (x + 50, 444), (x + 22, 466), (x + 32, 504), (x, 482), (x - 32, 504), (x - 22, 466), (x - 50, 444), (x - 14, 440)], fill="#c9a227")

def regalo(c, x, w, h, col, y=G, mono="#d9c7a0", negro=False):
    c.rect(x - w, y - h, x + w, y, fill=col, out="#0a0a12", wd=3)
    lc = "#05060a" if negro else mono
    c.rect(x - 7, y - h, x + 7, y, fill=lc); c.rect(x - w, y - h * .55 - 7, x + w, y - h * .55 + 7, fill=lc)
    c.ell(x - 20, y - h - 10, 20, 12, fill=lc, out="#2a2a36" if negro else None, wd=2); c.ell(x + 20, y - h - 10, 20, 12, fill=lc, out="#2a2a36" if negro else None, wd=2)

def sala(c, t, flick=1.0, ventana=True):
    c.rect(-600, 0, 1700, G, fill=WALL); c.rect(-600, G, 1700, 2400, fill=FLOOR); c.line([(-600, G), (1700, G)], "#2a3352", 6)
    if ventana:
        c.rect(-60, 300, 200, 560, fill="#0a1830", out="#3b4670", wd=10); c.line([(70, 300), (70, 560)], "#3b4670", 8); c.line([(-60, 430), (200, 430)], "#3b4670", 8)
        c.glow(140, 360, 50, (190, 205, 255), 50); c.circ(140, 360, 20, fill="#dfe6ff")
    arbol(c, t, 540, flick)

def e0(t, u, d, w, f):
    c = C(BG); c.cam(540, lerp(900, 1220, ease(u)), lerp(.95, 1.3, ease(u)), f=f)
    sala(c, t)
    t1 = wt(w, "debajo", d * .4); t0 = wt(w, "trece", d * .7); k = int(seg(t, t1, t0 - .3) * 12)
    for q, (dx, ww, h, col) in enumerate(REG):
        x = 200 + (q % 6) * 136 + (q // 6) * 50; y = G + (q // 6) * 120
        regalo(c, x, 52, 50 + (q * 37) % 40, col, y)
        if q < k: c.text(x, y - 60 - (q * 37) % 40 - 40, str(q + 1), 50, INK, stroke=5)
    if t > t0 - .05:
        uu = seg(t, t0 - .05, t0 + .35); regalo(c, 540, 70, 110, "#1a1a22", G + 360, negro=True)
        c.text(540, G + 175, "13", 120 * pop(uu), RED, stroke=7)
    return c.fin()

def e1(t, u, d, w, f):
    c = C(BG); c.cam(lerp(560, 540, u), lerp(1040, 1000, u), lerp(2.2, 2.7, ease(u)), shake=2 if t > wt(w, "negro", d) else 0, f=f)
    sala(c, t, ventana=False)
    regalo(c, 540, 110, 190, "#1a1a22", 1180, negro=True)
    sw = math.sin(t * 3) * 10
    c.line([(600, 990), (680 + sw, 1050)], "#8a8f9f", 3); c.poly([(660 + sw, 1040), (740 + sw, 1060), (730 + sw, 1120), (650 + sw, 1100)], fill="#d8d0b8", out="#8a8f9f", wd=3)
    if t > wt(w, "nombre", d * .4): c.text(695 + sw, 1080, "?", 40, "#5a5a6a")
    return c.fin()

def e2(t, u, d, w, f):
    c = C(BG); c.cam(540, 960, 1.0, f=f)
    c.rect(-200, 0, 1300, 2200, fill="#0b0f1d")
    for k in range(9): c.rect(560 + k * 70, 520 + k * 85, 1300, 520 + (k + 1) * 85, fill="#141a2e", out="#232c4a", wd=4)
    c.rect(80, 300, 380, 420, fill="#06080f", out="#3b4670", wd=6, r=14); c.text(230, 360, "03:00", 70, RED, font=FM)
    px = lerp(1150, 520, ease(seg(t, wt(w, "bajé", d * .4) - .3, d))); py = 520 + (px - 560) / 70 * 85 if px > 560 else 1285
    p = palito(c, px, py, 1.1, INK, p=caminar(t, 1.6, 20), cara="miedo", mira=-1)
    hx, hy = p["hand_l"]; c.poly([(hx, hy), (hx - 420, hy - 120), (hx - 420, hy + 160)], fill=(255, 240, 190, 40)); c.circ(hx, hy, 10, fill="#f5e7b0")
    return c.fin()

def familia(c, x0, y0, s=1.0, extra=0.0, sal=0.0):
    c.rect(x0 - 360 * s, y0 - 500 * s, x0 + 360 * s, y0 + 70 * s, fill="#2a2418")
    c.rect(x0 - 340 * s, y0 - 480 * s, x0 + 340 * s, y0 + 50 * s, fill="#4a3a22")
    c.glow(x0, y0 - 300 * s, 260 * s, (255, 200, 120), 70)
    c.rect(x0 - 300 * s, y0 - 140 * s, x0 + 300 * s, y0 - 110 * s, fill="#d8c8a0")
    for k in range(6):
        palito(c, x0 - 250 * s + k * 100 * s, y0 - 140 * s, .55 * s, "#2b2118", wd=9, p=pose(aR=(-120, -10)), cara="feliz")
    for k in range(6):
        palito(c, x0 - 220 * s + k * 90 * s, y0 + 10 * s, .45 * s, "#2b2118", wd=9, cara="feliz")
    if extra > 0:
        a = int(255 * extra); xx = x0 + 300 * s
        c.rect(xx - 30 * s, y0 - 220 * s, xx + 30 * s, y0 - 110 * s, fill=(30, 20, 14, a))
        c.glow(xx + 20 * s, y0 - 250 * s, 60 * s, (200, 230, 255), int(80 * extra))
        palito(c, xx + 20 * s, y0 - 110 * s, .55 * s, "#dfe6ff", wd=9, p=pose(aR=(-160 + 25 * math.sin(sal * 9), -20)), cara="feliz", ojo="#000")

def e3(t, u, d, w, f):
    c = C("#000"); tz = seg(t, wt(w, "adentro", d * .5), d)
    c.cam(540, 960, lerp(.9, 1.25, ease(u)), shake=4 if t > wt(w, "adentro", d * .8) + 1.5 else 0, f=f)
    c.rect(-200, 0, 1300, 2200, fill="#06080f"); c.glow(540, 960, 500, (255, 240, 190), 40)
    c.poly([(140, 520), (940, 480), (980, 1460), (120, 1500)], fill="#f2ecdc")
    familia(c, 545, 1180, 1.0)
    if t > wt(w, "noche", d * .6): c.text(545, 1420, "24 · DIC · 23:47", 46, "#7a6a50", font=FM)
    return c.fin()

def e4(t, u, d, w, f):
    c = C("#000"); ts = wt(w, "silla", d * .4)
    c.cam(lerp(560, 820, ease(seg(t, ts - .3, ts + 1.2))), lerp(1000, 960, u), lerp(1.2, 2.6, ease(seg(t, ts - .3, d))), shake=3 if t > wt(w, "saludaba", d) else 0, f=f)
    c.rect(-200, 0, 1300, 2200, fill="#06080f")
    c.poly([(140, 520), (940, 480), (980, 1460), (120, 1500)], fill="#f2ecdc")
    familia(c, 545, 1180, 1.0, extra=seg(t, ts - .2, ts + .6), sal=t if t > wt(w, "saludaba", d) else 0)
    return c.fin()

def e5(t, u, d, w, f):
    c = C(BG); fl = .3 + .7 * (random.Random(f // 3).random() > .35)
    c.cam(540, lerp(980, 940, u), lerp(1.1, 1.3, ease(u)), shake=2, f=f)
    sala(c, t, flick=fl, ventana=False)
    c.rect(-200, 0, 1300, 2200, fill=(0, 0, 0, 150))
    c.poly([(150, 560), (930, 600), (900, 1420), (170, 1380)], fill="#efe7d2")
    txt = ["gracias por", "dejarme cenar", "con ustedes.", "", "el año que", "viene, vuelvo."]
    k = cl(seg(t, wt(w, "gracias", .3) - .1, wt(w, "vuelvo", d * .8) + .3)) * sum(len(x) for x in txt)
    for q, line in enumerate(txt):
        n0 = sum(len(x) for x in txt[:q]); vis = line[:max(0, int(k - n0))]
        if vis: c.text(540, 760 + q * 105, vis, 66, "#3a1a1a", font=FG, rot=-3)
    if t > wt(w, "vuelvo", d * .8): c.text(760, 1330, "— 13", 54, RED, font=FG, rot=-3)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("trece", ESC, post_terror, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("trece", ESC, post_terror)
