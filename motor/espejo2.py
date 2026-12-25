import sys, math, random
from dosd import *
from espejo import BG, INK, RED, WALL, FLOOR, REF, G, MX0, MX1, MY0, MY1, espejo, pasillo, marco_video
CAL = "#ff7a2a"

def e0(t, u, d, w, f):
    c = C(BG); c.cam(lerp(420, 900, ease(seg(u, .35, 1))), 880, lerp(1.6, 1.3, ease(u)), shake=2, f=f)
    pasillo(c, t, rendija=.5 + .5 * math.sin(t * 13)); espejo(c, t)
    palito(c, 400, MY1 - 22, 1.0, REF, p=pose(aR=(90, 0), aL=(10, 0)), cara="neutral", mira=1)
    c.text(lerp(420, 900, ease(seg(u, .35, 1))), 380, "PARTE 2", 110, "#ffffff", stroke=8)
    return c.fin()

def cuarto(c, t, chispa=1.0, humo=0.0, frio=False):
    c.rect(-600, 0, 1700, G, fill="#1a1f3a"); c.rect(-600, G, 1700, 2400, fill="#10142a"); c.line([(-600, G), (1700, G)], "#2a3352", 6)
    c.rect(560, 380, 900, 760, fill="#0a1830", out="#3b4670", wd=10)
    sw = math.sin(t * 2) * 8
    c.poly([(520, 340), (640, 340), (620 + sw, 1100), (500 + sw, 1100)], fill="#7a4a8a")
    c.rect(-60, 960, 420, 1080, fill="#5a4a7a", r=16); c.rect(-60, 1080, -20, G, fill="#3a2c22"); c.rect(380, 1080, 420, G, fill="#3a2c22")
    c.rect(-40, 930, 380, 1000, fill="#d8c8f0", r=24); c.circ(40, 930, 40, fill="#11141f", out="#e8ecf5", wd=8); c.circ(30, 884, 16, fill="#e8ecf5")
    c.text(170, 860, "z z", 44, "#9fb4ff")
    c.rect(640, 1000, 780, G, fill="#2a2f3a", out="#5a6070", wd=6, r=12)
    for k in range(3):
        on = 0.3 if frio else (.7 + .3 * math.sin(t * 20 + k))
        c.rect(660, 1025 + k * 45, 760, 1045 + k * 45, fill=(255, 120 + 40 * k, 40, int(255 * on)))
    if not frio: c.glow(710, 1080, 120, (255, 110, 40), 90)
    if chispa > 0 and not frio:
        r = random.Random(int(t * 15))
        for q in range(7):
            x, y = 640 + r.uniform(-30, 30), 1010 + r.uniform(-40, 40); a = r.uniform(0, 6.28); l = r.uniform(20, 50)
            c.line([(x, y), (x + l * math.cos(a), y + l * math.sin(a))], "#ffe27a", 5)
    if humo > 0:
        for q in range(9):
            ph = (t * .35 + q / 9) % 1
            c.circ(560 + 30 * math.sin(q * 2 + t), 1060 - ph * 600, (30 + 60 * ph) * humo, fill=(150, 150, 165, int(150 * (1 - ph) * humo)))
    c.line([(780, 1150), (900, 1170), (1000, 1100)], "#22262e", 8)
    c.rect(990, 1040, 1040, 1110, fill="#d8d8e0", r=6)

def e1(t, u, d, w, f):
    c = C(BG); tc = wt(w, "cuarto", d * .3)
    if t < tc + .2:
        c.cam(lerp(1100, 1300, u), 880, 1.2, f=f); pasillo(c, t, rendija=1)
        palito(c, lerp(700, 1300, seg(t, 0, tc + .2)), G, 1.15, INK, p=caminar(t, 2.6, 34), cara="miedo", mira=1)
    else:
        c.cam(lerp(560, 640, ease(u)), lerp(960, 1040, u), lerp(1.05, 1.5, ease(seg(t, wt(w, "chispas", d * .6), d))), shake=4, f=f)
        cuarto(c, t)
        palito(c, 1000 - 120 * ease(seg(t, tc, tc + .6)), G, 1.15, INK, p=pose(aL=(-150, -20), aR=(150, 20)), cara="miedo", mira=-1)
    return c.fin()

def e2(t, u, d, w, f):
    c = C(BG); td = wt(w, "justo", d * .35); th = wt(w, "humo", d * .7)
    c.cam(lerp(820, 640, ease(u)), lerp(1080, 980, u), lerp(1.7, 1.25, ease(u)), shake=3 if t < td + .4 else 0, f=f)
    off = t > td + .35
    cuarto(c, t, chispa=0 if off else 1, humo=seg(t, th - .4, d), frio=off)
    k = ease(seg(t, td, td + .35))
    p = palito(c, 1080, G, 1.15, INK, p=pose(aL=(-40 - 30 * k, -60 + 40 * k), lean=-8), cara="grita" if not off else "miedo", mira=-1)
    hx, hy = p["hand_l"]; c.line([(1000, 1100), (hx, hy)], "#22262e", 8); c.rect(hx - 18, hy - 12, hx + 18, hy + 12, fill="#3a3f48", r=4)
    if off: c.text(820, 640, "¡CLIC!", 70 * pop(seg(t, td + .35, td + .6)), "#ffffff", stroke=6)
    return c.fin()

def sala_dia(c):
    c.rect(-600, 0, 1700, G, fill="#f1e2c4"); c.rect(-600, G, 1700, 2400, fill="#c79a6a"); c.line([(-600, G), (1700, G)], "#a07a50", 6)
    c.rect(120, 300, 460, 620, fill="#bfe2ff", out="#8a6a48", wd=10); c.glow(300, 420, 140, (255, 240, 200), 90)

def e3(t, u, d, w, f):
    c = C("#f1e2c4"); tp = wt(w, "pálida", d * .8)
    c.cam(lerp(540, 820, ease(seg(t, tp - .6, tp + .3))), lerp(980, 900, u), lerp(1.05, 1.6, ease(seg(t, tp - .6, tp + .3))), f=f)
    sala_dia(c)
    for x, s_, acc, col in ((180, 1.05, ("bigote",), "#2b2118"), (330, 1.0, ("pelo",), "#2b2118"), (470, .75, ("moño",), "#2b2118")):
        palito(c, x, G, s_, col, wd=10, p=pose(aR=(-60, -20)), cara="feliz" if t < tp else "miedo", mira=1, acc=acc)
    dn = palito(c, 640, G, 1.1, "#2b2118", p=pose(aR=(-100, -10)), cara="feliz", mira=1)
    hx, hy = dn["hand_r"]; c.rect(hx - 50, hy - 150, hx + 50, hy + 10, fill="#20242e", out="#5a6070", wd=5, r=10); c.rect(hx - 35, hy - 125, hx + 35, hy - 15, fill="#18223e")
    c.line([(hx, hy - 25), (hx, hy - 75)], REF, 4); c.circ(hx, hy - 85, 9, out=REF, wd=3)
    pale = seg(t, tp - .1, tp + .4)
    ab = palito(c, 860, G, 1.05, "#2b2118", p=pose(aL=(30, 20), aR=(-30, -20) if pale < .5 else (-140, -20)), cara="feliz" if pale < .3 else "miedo", mira=-1, acc=("moño", "pelo"))
    if pale > 0:
        hx, hy = ab["head"]; c.circ(hx, hy, ab["hr"] - 4, fill=(250, 250, 255, int(180 * pale)))
        cara = "miedo"; c.circ(hx - 16 - 14, hy - 6, 11, fill="#fff", out="#2b2118", wd=3); c.circ(hx + 16 - 14, hy - 6, 11, fill="#fff", out="#2b2118", wd=3)
        c.circ(hx - 30, hy - 6, 3.5, fill="#000"); c.circ(hx + 2, hy - 6, 3.5, fill="#000"); c.ell(hx - 14, hy + 20, 8, 11, out="#2b2118", wd=4)
    return c.fin()

def foto(c, x, y, ww, hh, sepia, texto, bigote=False, rot=0):
    c.rect(x - ww, y - hh, x + ww, y + hh, fill="#f6efe0" if not sepia else "#e6d2a8", out="#8a7a5a", wd=5)
    c.rect(x - ww + 24, y - hh + 24, x + ww - 24, y + hh - 90, fill="#c8b48a" if sepia else "#bcd6ee")
    col = "#5a4020" if sepia else "#2b2118"
    palito(c, x, y + hh - 110, .9, col, p=pose(aR=(-150, -10)), cara="feliz", mira=0, acc=("bigote",) if bigote else ())
    c.text(x, y + hh - 50, texto, 40, "#5a4020", font=FG)

def e4(t, u, d, w, f):
    c = C("#2a2018"); c.cam(540, lerp(980, 940, u), lerp(1.0, 1.08, u), f=f)
    c.rect(-200, 0, 1300, 2200, fill="#3a2a1e")
    for k in range(-3, 9): c.line([(-200, k * 260), (1300, k * 260 + 40)], "#33251a", 10)
    ta = wt(w, "igualito", d * .45); ts = wt(w, "suyo", d * .85)
    uu = ease(seg(t, .1, .7)); foto(c, lerp(-300, 330, uu), 900, 250, 330, True, "1962")
    if t > ta - .3:
        vv = ease(seg(t, ta - .3, ta + .2)); foto(c, lerp(1400, 760, vv), 980, 230, 310, False, "2026")
        if t > ta: c.text(540, 1420, "=", 220 * pop(seg(t, ta, ta + .3)), "#ffd24a", stroke=8)
    if t > ts - .3:
        c.rect(-200, 0, 1300, 2200, fill=(0, 0, 0, int(120 * seg(t, ts - .3, ts + .3))))
        c.text(540, 520, "ESE ESPEJO", 96 * pop(seg(t, ts - .3, ts)), "#ffffff", stroke=7); c.text(540, 640, "ERA SUYO", 96 * pop(seg(t, ts - .2, ts + .1)), "#ffffff", stroke=7)
    return c.fin()

def e5(t, u, d, w, f):
    c = C(BG); tg = wt(w, "guiñó", d * .3); tb = wt(w, "bigote", d * .5); tc = wt(w, "Comenta", d * .7)
    z = lerp(1.1, 3.2, ease(seg(t, tg - .6, tb)))
    c.cam(lerp(560, 410, ease(seg(t, 0, tb))), lerp(900, 840, ease(seg(t, tg - .6, tb))), z, shake=3 if tb < t < tb + .4 else 0, f=f)
    pasillo(c, t, puerta=False); espejo(c, t)
    palito(c, 790, G, 1.15, INK, p=pose(), cara="neutral", mira=-1)
    acc = ("bigote",) if t > tb else ()
    p = palito(c, 400, MY1 - 22, 1.0, REF, p=pose(aR=(-20, -10), aL=(20, 10)), cara="feliz", mira=1, acc=acc)
    if tg < t < tg + .6:
        hx, hy = p["head"]; c.circ(hx + 2, hy - 6, 9, fill="#18223e"); c.line([(hx - 6, hy - 6), (hx + 10, hy - 6)], REF, 5)
    if t > tc:
        c.cam(540, 960, 1.0); c.rect(-200, 220, 1300, 480, fill=(0, 0, 0, 170))
        c.text(540, 350, "¿TÚ LO QUITARÍAS?", 72 * pop(seg(t, tc, tc + .3)), "#ffffff", stroke=6)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("espejo2", ESC, post_terror, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("espejo2", ESC, post_terror)
