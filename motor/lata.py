import sys, math, random
from dosd import *
INK, WALL, WALL2, FLOOR, GOLD = "#2b2118", "#f6ddb0", "#ecc98e", "#9c6b45", "#FFD36B"
ROC, JUA, LATA, LATA2 = "#2e7d5b", "#e07b39", "#2f5fa8", "#d9b44a"
G = 1320
POST = None

def cocina(c, t, noche=1.0):
    c.rect(-900, -500, 2000, G, fill=WALL); c.rect(-900, -500, 2000, 400, fill=WALL2)
    c.rect(-900, G, 2000, 2600, fill=FLOOR); c.line([(-900, G), (2000, G)], INK, 7)
    c.rect(640, 450, 920, 720, fill="#24305e", out=INK, wd=7); c.line([(780, 450), (780, 720)], INK, 5); c.circ(700, 520, 22, fill="#fff6d0")
    c.rect(-360, 430, 200, 620, fill="#a1662f", out=INK, wd=6); c.line([(-80, 430), (-80, 620)], INK, 5)
    # mesa
    c.rect(100, 1060, 760, 1095, fill="#8b5a2b", out=INK, wd=6); c.line([(140, 1095), (140, G)], INK, 9); c.line([(720, 1095), (720, G)], INK, 9)
    c.line([(420, 380), (420, 520)], INK, 4); c.poly([(360, 520), (480, 520), (450, 470), (390, 470)], fill="#ffe08a", out=INK, wd=4)
    c.glow(420, 560, 320, (255, 215, 140), 70)
    if noche > 0: c.rect(-900, -500, 2000, 2600, fill=(25, 20, 50, int(70 * noche)))

def lata(c, x, y, s=1.0, tapa=0.0, llena=0.0, luz=0.0, t=0):
    """y = base. tapa: 0 cerrada, 1 abierta (volando). llena: papeles asomando"""
    w, h = 120 * s, 110 * s
    c.rect(x - w, y - h, x + w, y, fill=LATA, out=INK, wd=5)
    c.ell(x, y, w, 24 * s, fill=LATA, out=INK, wd=5); c.rect(x - w + 3, y - 20 * s, x + w - 3, y, fill=LATA)
    for k in range(7): c.circ(x - w + 20 * s + k * 33 * s, y - 55 * s, 10 * s, fill=LATA2)
    c.line([(x - w, y - 85 * s), (x + w, y - 85 * s)], LATA2, 5 * s); c.line([(x - w, y - 25 * s), (x + w, y - 25 * s)], LATA2, 5 * s)
    c.ell(x, y - h, w, 24 * s, fill="#1f3f73", out=INK, wd=5)
    if luz > 0: c.glow(x, y - h - 40 * s, 200 * s, (255, 225, 140), int(170 * luz))
    if llena > 0:
        r = random.Random(3)
        for k in range(int(3 + 6 * llena)):
            px = x + r.uniform(-.7, .7) * w; py = y - h - r.uniform(10, 60) * s * llena; a = r.uniform(-25, 25)
            c.poly([(px - 34 * s, py + 10 * s), (px + 34 * s, py + 10 * s + a * .3 * s), (px + 30 * s, py - 30 * s), (px - 30 * s, py - 30 * s + a * .3 * s)], fill="#fafafa", out=INK, wd=3)
    if tapa <= 0: c.ell(x, y - h - 4 * s, w + 8 * s, 28 * s, fill=LATA, out=INK, wd=5); c.ell(x, y - h - 10 * s, w * .7, 14 * s, out=LATA2, wd=4)
    else:
        tx, ty = x + lerp(0, 200, tapa) * s, y - h - lerp(4, 160, math.sin(tapa * math.pi / 2)) * s
        c.ell(tx, ty, (w + 8 * s) * lerp(1, .35, tapa), 28 * s, fill=LATA, out=INK, wd=5)

def rocio(c, x, y, s=1.15, p=None, cara="neutral", mira=1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]
    if p and p.get("sit"): c.poly([(nx - 40 * s, ny + 10 * s), (nx + 40 * s, ny + 10 * s), (nx + 60 * s, ny + 125 * s), (nx - 60 * s, ny + 125 * s)], fill=ROC, out=INK, wd=5)
    else: c.poly([(nx - 42 * s, ny + 10 * s), (nx + 42 * s, ny + 10 * s), (nx + 76 * s, ny + 165 * s), (nx - 76 * s, ny + 165 * s)], fill=ROC, out=INK, wd=5)
    return q

def juanito(c, x, y, s=.8, p=None, cara="feliz", mira=-1, pijama=False):
    q = palito(c, x, y, s, INK, wd=10, p=p, cara=cara, mira=mira, acc=("pelo",))
    nx, ny = q["neck"]; c.rect(nx - 36 * s, ny + 12 * s, nx + 36 * s, ny + 118 * s, fill="#8fb8e8" if pijama else JUA, out=INK, wd=4, r=10)
    if pijama:
        for k in range(3): c.circ(nx, ny + 40 * s + k * 28 * s, 6 * s, fill="#fff")
    return q

def recibo(c, x, y, txt, s=1.0, rot=0):
    c.rect(x - 90 * s, y - 60 * s, x + 90 * s, y + 60 * s, fill="#fafafa", out=INK, wd=4)
    c.text(x, y - 25 * s, txt, 34 * s, "#c62828", rot=rot)
    for k in range(3): c.line([(x - 60 * s, y + 5 * s + k * 18 * s), (x + 60 * s, y + 5 * s + k * 18 * s)], "#bdbdbd", 3)

def dibujo(c, x, y, s, k):
    c.rect(x - 100 * s, y - 75 * s, x + 100 * s, y + 75 * s, fill="#fffdf2", out=INK, wd=4)
    if k == 0:  # casita y sol
        c.poly([(x - 50 * s, y + 50 * s), (x + 30 * s, y + 50 * s), (x + 30 * s, y), (x - 10 * s, y - 35 * s), (x - 50 * s, y)], out="#e53935", wd=4)
        c.circ(x + 65 * s, y - 45 * s, 18 * s, out="#fbc02d", wd=5)
    elif k == 1:  # mamá y niño de la mano
        palito(c, x - 30 * s, y + 60 * s, .45 * s, "#2e7d5b", wd=6, p=pose(aR=(-60, 0)), cara="feliz", mira=1, acc=("moño",))
        palito(c, x + 35 * s, y + 60 * s, .32 * s, "#e07b39", wd=6, p=pose(aL=(60, 0)), cara="feliz", mira=-1)
    else:  # corazón
        c.circ(x - 20 * s, y - 10 * s, 24 * s, fill="#e53935"); c.circ(x + 20 * s, y - 10 * s, 24 * s, fill="#e53935")
        c.poly([(x - 43 * s, y), (x + 43 * s, y), (x, y + 50 * s)], fill="#e53935")
        c.text(x, y - 55 * s, "MAMÁ", 26 * s, INK)

def e0(t, u, d, w, f):
    ta = wt(w, "abrió", d * .7); tn = wt(w, "estaban", d * .9)
    c = C(WALL); c.cam(lerp(420, 400, u), lerp(980, 1000, u), lerp(1.4, 1.75, ease(u)), shake=6 if tn < t < tn + .4 else 0, f=f)
    cocina(c, t)
    rocio(c, 230, G, p=pose(aR=(-120, -30), aL=(-60, -60)) if t > ta else pose(aR=(-90, -20), aL=(-70, -40)), cara="miedo" if t > tn else "triste", mira=1)
    op = ease(seg(t, ta - .2, ta + .4))
    lata(c, 470, 1060, 1.0, tapa=op, llena=1.0 if t < ta else 0, luz=op * .6, t=t)
    if t > tn: c.text(420, 1470, "¿Y LAS CUENTAS?", 70 * pop(seg(t, tn, tn + .3)), GOLD, stroke=7, sc=INK)
    return c.fin()

def e1(t, u, d, w, f):
    tb = wt(w, "bien", d * .45); ta = wt(w, "Aunque", d * .65)
    c = C(WALL); c.cam(lerp(340, 400, ease(u)), 960, lerp(1.2, 1.35, ease(u)), f=f)
    cocina(c, t)
    lata(c, 600, 1060, .8, llena=.6)
    fake = t < ta
    rocio(c, 300, G, p=pose(aL=(-150, -30), aR=(60, 40)) if fake else pose(aL=(40, 60), aR=(-40, -60)), cara="feliz" if fake else "llora", mira=1)
    juanito(c, 540, G, .85, p=pose(aR=(-30, -10)), cara="feliz", mira=-1 if fake else 1)
    if tb - .5 < t < ta + .1: burbuja(c, 300, 640, "todo está bien, mijo", 44, tail=(0, 110), u=seg(t, tb - .5, tb - .2))
    if t > ta: c.text(400, 1470, "POR DENTRO", 76 * pop(seg(t, ta, ta + .3)), "#fff", stroke=7, sc=INK); c.text(400, 1560, "YA NO PUEDE", 76 * pop(seg(t, ta + .2, ta + .5)), GOLD, stroke=7, sc=INK)
    return c.fin()

def e2(t, u, d, w, f):
    tl, tr, tf = wt(w, "luz", .3), wt(w, "renta", .8), wt(w, "fiado", 1.3)
    tk = wt(w, "rodillas", d * .55); ty = wt(w, "puedo", d * .9)
    c = C(WALL)
    if t < tk - .3:
        c.cam(470, lerp(900, 940, u), lerp(1.6, 1.4, u), f=f); cocina(c, t)
        n = sum(t > x for x in (tl, tr, tf))
        lata(c, 470, 1060, 1.1, tapa=.0 if n == 0 else 1.0, llena=n / 3)
        for j, (tx, txt) in enumerate(((tl, "LUZ"), (tr, "RENTA"), (tf, "FIADO"))):
            k = seg(t, tx - .5, tx)
            if 0 < k < 1: recibo(c, lerp(-100 + j * 400, 470, ease(k)), lerp(500, 900, ease(k)), txt, lerp(1.2, .5, k), rot=0)
        if t > tf: c.text(470, 1470, "YA NO CIERRA", 74 * pop(seg(t, tf, tf + .3)), "#fff", stroke=7, sc=INK, rot=-4)
    else:
        c.cam(lerp(200, 230, u), lerp(980, 960, u), lerp(1.3, 1.45, ease(u)), f=f); cocina(c, t, noche=1.4)
        lata(c, 330, 1060, .8, llena=1)
        rocio(c, -10, G, p=pose(sit=True, aL=(-170, -10), aR=(170, 10), lean=-6), cara="llora", mira=1)
        if t > ty - .9: burbuja(c, 150, 760, "ya no puedo sola", 50, tail=(0, 110), u=seg(t, ty - .9, ty - .6))
    return c.fin()

def e3(t, u, d, w, f):
    tl = wt(w, "lata", d * .3); tn = wt(w, "recibo", d * .5); td = wt(w, "dibujos", d * .75)
    c = C(WALL); c.cam(470, lerp(860, 840, u), lerp(1.5, 1.3, ease(seg(t, tn, d))), shake=3 if tn < t < tn + .3 else 0, f=f)
    cocina(c, t)
    op = ease(seg(t, tl - .3, tl + .3))
    lata(c, 470, 1060, 1.1, tapa=op, luz=op)
    if t > tn - .1:
        c.text(470, 520, "NI UN RECIBO", 72 * pop(seg(t, tn - .1, tn + .2)), "#fff", stroke=7, sc=INK)
    for k in range(3):
        kk = ease(seg(t, td - .6 + k * .2, td + k * .2))
        if kk > 0: dibujo(c, lerp(470, 220 + k * 250, kk), lerp(940, 720 - (k == 1) * 60, kk), lerp(.3, .95, kk), k)
    if t < tl + .4: c.text(470, 400, "¿QUÉ HABÍA?", 80 * pop(seg(t, 0, .3)), GOLD, stroke=8, sc=INK)
    return c.fin()

def e4(t, u, d, w, f):
    tdb = wt(w, "Debajo", d * .6); tn = wt(w, "nota", d * .8)
    c = C(WALL); c.cam(lerp(420, 470, u), lerp(920, 980, u), lerp(1.3, 1.6, ease(u)), f=f)
    cocina(c, t)
    lata(c, 560, 1060, 1.0, tapa=1, luz=.6)
    for k in range(3): dibujo(c, 200 + k * 110, 1015 - (k % 2) * 20, .45, k)
    q = rocio(c, 290, G, p=pose(aR=(-130, -10), aL=(-100, -20)), cara="triste" if t < tn else "miedo", mira=1)
    if t > tdb:
        k = ease(seg(t, tdb, tn + .3)); hx, hy = q["hand_r"]
        x, y = lerp(560, hx + 110, k), lerp(940, hy - 60, k)
        c.rect(x - 70, y - 45, x + 70, y + 45, fill="#fffde7", out=INK, wd=4); c.text(x, y, "~~~", 30, "#1565c0")
    kk = seg(t, .05, .35)
    if kk > 0 and t < tdb:
        c.rect(60, 450, 780, 600, fill="#c62828", out=INK, wd=6, r=30); c.text(420, 525, "COMENTA: AMÉN", 62 * pop(kk), "#fff", stroke=5, sc=INK)
    return c.fin()

def e5(t, u, d, w, f):
    tc = wt(w, "cargamos", d * .3); tp = wt(w, "primera", d * .55); tr = wt(w, "rio", d * .7); tb = wt(w, "Bendice", d * .85)
    c = C(WALL)
    if t < tp - .2:
        c.cam(540, 960, lerp(1.0, 1.1, u), f=f)
        c.rect(-200, -200, 1300, 2300, fill="#3b2f4a")
        c.rect(120, 520, 960, 1400, fill="#fffde7", out=INK, wd=8)
        for k in range(12): c.line([(160, 620 + k * 64), (920, 620 + k * 64)], "#bbdefb", 3)
        lines = ["Mami, tus papeles", "los guardé yo.", "Ahora los cargamos", "entre los dos.", "", "     Juanito"]
        for j, ln in enumerate(lines):
            kk = seg(t, j * .55, j * .55 + .4)
            if kk > 0 and ln: c.text(540 + (j % 2) * 12 - 6, 640 + j * 120, ln, 58, "#1565c0", font=FG, rot=(j % 3 - 1) * 2)
        c.circ(860, 1310, 40, fill="#e53935")
    else:
        c.cam(lerp(420, 400, u), lerp(980, 940, u), lerp(1.5, 1.2, ease(seg(u, .4, .9))), f=f); cocina(c, t, noche=.3)
        c.glow(420, 900, 360, (255, 220, 150), 80)
        lata(c, 680, 1060, .7, tapa=1)
        rocio(c, 330, G, p=pose(aL=(-120, -60), aR=(120, 60), lean=6), cara="feliz" if t > tr else "llora", mira=1)
        q = juanito(c, 470, G, .85, p=pose(aL=(120, 60), aR=(-120, -60)), cara="feliz", mira=-1, pijama=True)
        c.rect(520, 1180, 600, 1260, fill="#e07b39", out=INK, wd=4, r=10)
        if t > tr:
            for k in range(5):
                ph = (t * .6 + k / 5) % 1; c.text(400 + math.sin(k * 2 + t) * 120, 760 - ph * 200, "♥", 40, (229, 57, 53, int(255 * (1 - ph))))
        if t > tb:
            c.text(400, 1470, "BENDICE", 76 * pop(seg(t, tb, tb + .3)), GOLD, stroke=7, sc=INK)
            c.text(400, 1560, "A TUS HIJOS", 76 * pop(seg(t, tb + .2, tb + .5)), "#fff", stroke=7, sc=INK)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("lata", ESC, None, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("lata", ESC, None)
