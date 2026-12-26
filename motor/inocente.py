import sys, math, random
from dosd import *
BG, INK, RED, BLUE, GRN, YEL, SEP = "#F4E9D2", "#2b2118", "#D2232E", "#2f5bb7", "#2E7A3D", "#F2C230", "#E8D2A6"
G = 1300
LALO = ("kepi", "#2f5bb7")
MEMO = ("pelo",)

def piso(c, col=BG):
    c.rect(-900, -600, 2000, G, fill=col); c.line([(-900, G), (2000, G)], INK, 7)
    for k in range(-6, 12): c.line([(k * 160, G + 40), (k * 160 + 60, G + 40)], INK, 3)

def calendario(c, x, y, s, u):
    if u <= 0: return
    k = pop(u) * s
    c.rect(x - 170 * k, y - 200 * k, x + 170 * k, y + 200 * k, fill="#fff", out=INK, wd=7, r=14)
    c.rect(x - 170 * k, y - 200 * k, x + 170 * k, y - 110 * k, fill=RED, out=INK, wd=7, r=14)
    c.text(x, y - 155 * k, "DICIEMBRE", 40 * k, "#fff")
    c.text(x, y + 30 * k, "28", 190 * k, INK)
    for dx in (-90, 90): c.circ(x + dx * k, y - 200 * k, 14 * k, fill=INK)

def bici(c, x, y, s=1.0, rot=0.0, col=RED):
    r = 70 * s
    for dx in (-110, 110):
        c.circ(x + dx * s, y - r, r, out=INK, wd=7)
        a = rot + dx
        for q in range(3): c.line([(x + dx * s, y - r), (x + dx * s + r * math.cos(a + q * 2.09), y - r + r * math.sin(a + q * 2.09))], INK, 3)
    c.line([(x - 110 * s, y - r), (x - 20 * s, y - r - 90 * s), (x + 80 * s, y - r - 90 * s), (x + 110 * s, y - r)], col, 10 * s)
    c.line([(x - 110 * s, y - r), (x + 10 * s, y - r), (x - 20 * s, y - r - 90 * s)], col, 10 * s)
    c.line([(x + 80 * s, y - r - 90 * s), (x + 70 * s, y - r - 130 * s), (x + 110 * s, y - r - 140 * s)], INK, 7 * s)
    c.line([(x - 40 * s, y - r - 110 * s), (x, y - r - 110 * s)], INK, 10 * s)

def caja(c, x, y, s=1.0, rota=0.0, txt="CONSOLA"):
    w_, h_ = 150 * s, 100 * s
    if rota <= 0:
        c.rect(x - w_, y - h_, x + w_, y + h_, fill="#C98A4B", out=INK, wd=6)
        c.rect(x - 16 * s, y - h_, x + 16 * s, y + h_, fill=RED); c.rect(x - w_, y - 14 * s, x + w_, y + 14 * s, fill=RED)
        c.text(x, y + 55 * s, txt, 40 * s, "#fff", stroke=4, sc=INK)
    else:
        c.rect(x - w_, y - h_ * .4, x + w_, y + h_, fill="#C98A4B", out=INK, wd=6)
        for d_ in (-1, 1):
            c.poly([(x + d_ * w_, y - h_ * .4), (x + d_ * (w_ + 90 * s * rota), y - h_ * .4 - 120 * s * rota), (x + d_ * (w_ - 40 * s), y - h_ * .4 - 140 * s * rota)], fill="#B07438", out=INK, wd=5)

def nota(c, x, y, s, u, abierta=0.0, rot=0):
    if u <= 0: return
    k = pop(u) * s
    w_ = lerp(90, 380, ease(abierta)) * k; h_ = lerp(70, 260, ease(abierta)) * k
    c.rect(x - w_, y - h_, x + w_, y + h_, fill="#FFFDF4", out=INK, wd=6, r=8)
    for q in range(1, 6): c.line([(x - w_ + 20, y - h_ + q * h_ * 2 / 6), (x + w_ - 20, y - h_ + q * h_ * 2 / 6)], "#9fb7d8", 3)
    if abierta < .5: c.text(x, y, "?", 110 * k, RED)

def paloma(c, x, y, s, t):
    a = math.sin(t * 14) * 30
    c.ell(x, y, 46 * s, 26 * s, fill="#fff", out=INK, wd=5); c.circ(x + 44 * s, y - 20 * s, 18 * s, fill="#fff", out=INK, wd=5)
    c.poly([(x + 60 * s, y - 22 * s), (x + 80 * s, y - 16 * s), (x + 60 * s, y - 12 * s)], fill=YEL)
    c.poly([(x - 10 * s, y - 6 * s), (x - 60 * s, y - 70 * s - a * s), (x + 20 * s, y - 14 * s)], fill="#fff", out=INK, wd=5)
    c.circ(x + 48 * s, y - 24 * s, 3 * s, fill=INK)

def e0(t, u, d, w, f):
    te = wt(w, "Este", d * .55)
    c = C(BG)
    if t < te:
        c.cam(560, lerp(860, 900, u), lerp(1.25, 1.35, u), shake=7 if t < .35 else 0, f=f); piso(c)
        calendario(c, 800, 760, .85, seg(t, 0, .3))
        jj = math.sin(t * 16)
        palito(c, 360, G, 1.3, INK, wd=11, p=pose(aR=(-120, -20), aL=(40 + 20 * jj, 40), lean=-6 + 4 * jj), cara="grita", mira=1, acc=MEMO)
        c.text(520, 330, "¡INOCENTE!", 100 * pop(seg(t, .3, .6)), RED, stroke=8, sc="#fff", rot=6)
        if t > wt(w, "Memo", 1.5): c.text(360, 1400, "MEMO", 70, INK, stroke=5, sc="#fff")
    else:
        uu = seg(t, te, d); c.cam(540, lerp(880, 820, uu), lerp(1.35, 1.7, ease(uu)), shake=4 if t > wt(w, "peor", d * .8) else 0, f=f); piso(c, "#F2DDB3")
        palito(c, 540, G, 1.3, INK, wd=11, p=pose(aL=(60, 60), aR=(-60, -60)), cara="feliz", mira=1, acc=LALO)
        tp = wt(w, "peor", d * .8)
        if t > tp: c.text(540, 520, "LA PEOR", 110 * pop(seg(t, tp, tp + .3)), RED, stroke=8, sc="#fff", rot=-5); c.text(540, 640, "DE SU VIDA", 80 * pop(seg(t, tp + .1, tp + .4)), INK, stroke=6, sc="#fff", rot=-5)
    return c.fin()

def e1(t, u, d, w, f):
    c = C(SEP); tg = wt(w, "inocente", d * .45); tn = wt(w, "nunca", d * .75)
    c.cam(lerp(420, 640, ease(u)), 900, 1.15, f=f); piso(c, SEP)
    c.text(lerp(420, 640, ease(u)), 330, "HACE 1 AÑO", 70, INK, stroke=4, sc=SEP)
    x = 640 if t < tg else lerp(640, 1250, ease(seg(t, tg, d)))
    bici(c, x, G, 1.0, rot=-t * 8 if t > tg else 0)
    palito(c, x - 10, G - 160, 1.1, INK, wd=11, p=pose(aL=(150, -40), aR=(130, -30), sit=True, lean=10), cara="grita" if t > tg else "feliz", mira=1, acc=MEMO)
    burbuja(c, lerp(420, 640, ease(u)), 560, "¡INOCENTE PALOMITA!", 44, tail=(60, 110), u=seg(t, tg - .1, tg + .2) if t > tg - .1 else 0)
    palito(c, 260, G, 1.1, INK, wd=11, p=pose(aR=(-60, -30), aL=(150 if t < tg else 30, 20)), cara="llora" if t > tn else ("feliz" if t < tg else "miedo"), mira=1, acc=LALO)
    # marco de recuerdo
    c.rect(lerp(420, 640, ease(u)) - 470, 260, lerp(420, 640, ease(u)) + 470, 1560, out=INK, wd=10, r=30)
    return c.fin()

def e2(t, u, d, w, f):
    c = C(BG); tp = wt(w, "primo", d * .5)
    c.cam(lerp(600, 520, ease(u)), 900, lerp(1.1, 1.3, ease(u)), f=f); piso(c)
    c.rect(180, 560, 460, G, fill="#7a4a2a", out=INK, wd=8); c.circ(420, 960, 14, fill=YEL, out=INK, wd=3)
    c.rect(-300, 500, 180, G, fill="#EAD9B5", out=INK, wd=6); c.rect(460, 500, 1300, G, fill="#EAD9B5", out=INK, wd=6)
    c.rect(760, 380, 1000, 470, fill="#111", out=INK, wd=5, r=10); c.text(880, 425, "00:00", 56, RED, font=FM)
    if t < tp:
        k = int(t * 5) % 2; c.text(320, 470, "TOC TOC", 70, INK, stroke=5, sc="#fff", rot=-8 if k else 8)
        palito(c, 620, G, 1.25, INK, wd=11, p=pose(aR=(-130, -20) if k else (-100, -40)), cara="feliz", mira=-1, acc=MEMO)
    else:
        c.rect(180, 560, 460, G, fill="#FFE7A8", out=INK, wd=8)
        palito(c, 330, G, 1.2, INK, wd=11, p=pose(), cara="neutral", mira=1, acc=LALO)
        palito(c, 640, G, 1.25, INK, wd=11, p=pose(aL=(-20, 0), aR=(-60, -60), lean=-8), cara="feliz", mira=-1, acc=MEMO)
        burbuja(c, 520, 560, "¿ME PRESTAS TU CONSOLA?", 40, tail=(100, 120), u=seg(t, tp - .1, tp + .2))
    return c.fin()

def e3(t, u, d, w, f):
    c = C(BG); tp = wt(w, "presté", d * .6); ts = wt(w, "sonriendo", d * .85)
    if t < tp:
        c.cam(540, 880, 1.2, shake=3, f=f); piso(c)
        c.text(540, 520, "¿LO MÁS LOCO?", 100 * pop(seg(t, 0, .3)), RED, stroke=8, sc="#fff")
        palito(c, 360, G, 1.2, INK, wd=11, p=pose(), cara="neutral", mira=1, acc=LALO)
        palito(c, 720, G, 1.25, INK, wd=11, p=pose(aR=(-90, -20)), cara="feliz", mira=-1, acc=MEMO)
    else:
        zz = ease(seg(t, ts - .3, d)); c.cam(lerp(520, 390, zz), lerp(1000, 740, zz), lerp(1.2, 3.0, zz), f=f); piso(c)
        q = palito(c, 360, G, 1.2, INK, wd=11, p=pose(aR=(-100, -10), aL=(100, 10)), cara="feliz", mira=1, acc=LALO)
        palito(c, 720, G, 1.25, INK, wd=11, p=pose(aR=(-90, -10), aL=(-80, 0)), cara="feliz", mira=-1, acc=MEMO)
        caja(c, 540, q["hand_l"][1] - 10, .8)
        if t > ts:
            hx, hy = q["head"]; c.text(hx + 70, hy - 60, "✦", 40, YEL)
            for d_ in (-1, 1): c.line([(hx + d_ * 26 + 14, hy - 30), (hx + d_ * 8 + 14, hy - 22)], INK, 5)
    return c.fin()

def e4(t, u, d, w, f):
    c = C(BG); tr = wt(w, "rompió", d * .45); tn = wt(w, "nota", d * .85)
    c.cam(lerp(640, 600, u), lerp(940, 900, u), lerp(1.05, 1.4, ease(seg(t, tr, d))), shake=9 if tr < t < tr + .5 else 0, f=f); piso(c, "#EFE0C0")
    # cochera de Memo (abierta) con la bici
    c.rect(80, 560, 520, G, fill="#5a5148", out=INK, wd=8); c.text(300, 610, "COCHERA", 40, "#fff")
    bici(c, 300, G, .8, col=RED)
    run = t < tr
    x = lerp(1250, 780, ease(seg(t, 0, tr))) if run else 780
    palito(c, x, G, 1.25, INK, wd=11, p=caminar(t, 3, 34) if run else pose(aL=(120, 20), aR=(-120, -20)), cara="feliz" if t < tn else "miedo", mira=-1, acc=MEMO)
    if run: caja(c, x - 90, G - 180, .6)
    else:
        caja(c, 780, G - 100, .8, rota=seg(t, tr, tr + .4))
        r = random.Random(4)
        for q in range(22):
            kk = seg(t, tr, tr + 1.2); a = r.uniform(-2.6, -.5); v = r.uniform(300, 700)
            px = 780 + math.cos(a) * v * kk; py = G - 160 + math.sin(a) * v * kk + 500 * kk * kk
            c.rect(px - 14, py - 8, px + 14, py + 8, fill=(RED, YEL, BLUE, GRN)[q % 4])
        nota(c, 780, lerp(G - 160, 560, ease(seg(t, tn - .4, tn + .2))), 1.0, seg(t, tn - .4, tn))
    return c.fin()

def e5(t, u, d, w, f):
    c = C("#F2DDB3"); c.cam(540, 960, lerp(1.0, 1.12, u), f=f)
    c.rect(-200, -200, 1300, 2200, fill="#F2DDB3")
    nota(c, 540, 900, 3.0, 1.0, abierta=0.0, rot=0)
    c.rect(90, 1300, 990, 1480, fill=BLUE, out=INK, wd=7, r=40)
    c.text(540, 1390, "COMENTA: ¿QUÉ DECÍA?", 62 * pop(seg(t, .05, .35)), "#fff", stroke=4, sc=INK)
    return c.fin()

def e6(t, u, d, w, f):
    tm = wt(w, "mientras", d * .4); tb = wt(w, "bici", d * .75)
    c = C(BG)
    if t < tb - .2:
        c.cam(540, 900, 1.0, f=f); c.rect(-200, -200, 1300, 2200, fill="#F2DDB3")
        nota(c, 540, 900, 1.15, 1.0, abierta=seg(t, 0, .35))
        if t > .2:
            c.text(540, 780, "INOCENTE", 92, RED, font=FG, rot=3); c.text(540, 900, "PALOMITA", 92, RED, font=FG, rot=3)
        if t > tm: c.text(540, 1040, "atte: tu primo", 50, INK, font=FG, rot=3)
        paloma(c, lerp(200, 860, ease(seg(t, .3, tb))), 520 + 30 * math.sin(t * 4), 1.3, t)
    else:
        uu = seg(t, tb - .2, d); c.cam(lerp(520, 640, uu), 900, 1.1, f=f); piso(c)
        c.rect(-300, 560, 260, G, fill="#5a5148", out=INK, wd=8); c.text(-20, 610, "COCHERA", 40, "#fff")
        palito(c, -20, G, 1.15, INK, wd=11, p=pose(aL=(160, 20), aR=(-160, -20)), cara="grita", mira=1, acc=MEMO)
        x = lerp(380, 900, ease(uu))
        bici(c, x, G, 1.0, rot=-t * 8)
        palito(c, x - 10, G - 160, 1.1, INK, wd=11, p=pose(aL=(150, -40), aR=(130, -30), sit=True, lean=10), cara="feliz", mira=1, acc=LALO)
        c.text(lerp(520, 640, uu), 420, "¡REGRESÓ!", 110 * pop(seg(t, tb, tb + .3)), GRN, stroke=8, sc="#fff", rot=-4)
        paloma(c, x + 60, 560 + 20 * math.sin(t * 5), 1.1, t)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("inocente", ESC, post_papel, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("inocente", ESC, post_papel)
