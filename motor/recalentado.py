import sys, math, random
from dosd import *
INK, WALL, TILE, FLOOR = "#2b2118", "#fbe3b6", "#f5d08f", "#b5835a"
YO, MAMA, REP, RED, PIZ = "#ef6c00", "#c2185b", "#d32f2f", "#e53935", "#f4b942"
G = 1300
POST = post_papel

def cocina(c, t, noche=0.0, refri=0.0):
    c.rect(-900, -500, 2000, G, fill=WALL)
    for k in range(-6, 14):
        for j in range(6): c.rect(k * 120, 760 + j * 90, k * 120 + 116, 846 + j * 90, fill=TILE)
    c.rect(-900, G, 2000, 2600, fill=FLOOR); c.line([(-900, G), (2000, G)], INK, 7)
    # alacena y estufa
    c.rect(-300, 420, 260, 640, fill="#a1662f", out=INK, wd=6); c.line([(-20, 420), (-20, 640)], INK, 5)
    c.rect(-300, 1000, 260, G, fill="#e0e0e0", out=INK, wd=6)
    for x in (-200, 0, 160): c.ell(x, 990, 60, 14, fill="#555", out=INK, wd=4)
    c.rect(-160, 900, 20, 985, fill="#9e9e9e", out=INK, wd=5); c.rect(-180, 890, 40, 910, fill="#757575", out=INK, wd=4)
    # calendario
    c.rect(330, 450, 470, 610, fill="#ffffff", out=INK, wd=5); c.rect(330, 450, 470, 495, fill=RED, out=INK, wd=5)
    c.text(400, 472, "DIC", 28, "#ffffff"); c.text(400, 555, "31" if noche else "30", 56, INK)
    # refri
    fridge(c, 760, refri)
    if noche > 0: c.rect(-900, -500, 2000, 2600, fill=(20, 24, 60, int(170 * noche)))

def fridge(c, x, abre=0.0, glow=False):
    c.rect(x - 170, 560, x + 170, G, fill="#eceff1", out=INK, wd=7, r=24)
    c.line([(x - 170, 820), (x + 170, 820)], INK, 5)
    if abre <= 0:
        c.line([(x - 140, 640), (x - 140, 760)], INK, 8); c.line([(x - 140, 880), (x - 140, 1040)], INK, 8)
        c.rect(x - 60, 900, x + 80, 980, fill="#fff59d", out=INK, wd=3); c.text(x + 10, 940, "NO TIRAR", 24, INK)
    else:
        c.rect(x - 150, 580, x + 150, G - 20, fill="#fffde7", r=14)
        for j, y in enumerate((700, 860, 1020, 1180)):
            c.line([(x - 150, y), (x + 150, y)], "#b0bec5", 5)
            for k in range(4): toper(c, x - 105 + k * 70, y - 8, .55, ("PIERNA", "PIERNA", "ROMERITOS", "PIERNA")[(k + j) % 4])
        c.poly([(x + 170, 560), (x + 170 + 200 * abre, 600), (x + 170 + 200 * abre, G - 20), (x + 170, G)], fill="#cfd8dc", out=INK, wd=6)

def toper(c, x, y, s=1.0, label="PIERNA", tapa="#42a5f5"):
    c.rect(x - 60 * s, y - 60 * s, x + 60 * s, y, fill=(255, 255, 255, 220), out=INK, wd=4, r=8 * s)
    c.rect(x - 64 * s, y - 72 * s, x + 64 * s, y - 56 * s, fill=tapa, out=INK, wd=3, r=6 * s)
    c.rect(x - 50 * s, y - 50 * s, x + 50 * s, y - 10 * s, fill="#c97b4a")
    if s > .7: c.rect(x - 52 * s, y - 44 * s, x + 52 * s, y - 16 * s, fill="#fff59d", out=INK, wd=2); c.text(x, y - 30 * s, label, 22 * s, INK)

def yo(c, x, y, s=1.0, p=None, cara="neutral", mira=1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("pelo",))
    nx, ny = q["neck"]; c.rect(nx - 38 * s, ny + 12 * s, nx + 38 * s, ny + 118 * s, fill=YO, out=INK, wd=5, r=10)
    return q

def mama(c, x, y, s=1.15, p=None, cara="neutral", mira=-1, mandil=True):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]
    c.poly([(nx - 44 * s, ny + 12 * s), (nx + 44 * s, ny + 12 * s), (nx + 78 * s, ny + 165 * s), (nx - 78 * s, ny + 165 * s)], fill=MAMA, out=INK, wd=5)
    if mandil: c.rect(nx - 32 * s, ny + 50 * s, nx + 32 * s, ny + 160 * s, fill="#ffffff", out=INK, wd=4, r=8)
    return q

def caja_pizza(c, x, y, s=1.0, abierta=False, reb=8):
    if abierta:
        c.poly([(x - 110 * s, y - 30 * s), (x + 110 * s, y - 30 * s), (x + 90 * s, y - 130 * s), (x - 90 * s, y - 130 * s)], fill="#d7a86e", out=INK, wd=4)
    c.rect(x - 110 * s, y - 30 * s, x + 110 * s, y, fill="#d7a86e", out=INK, wd=4)
    c.ell(x, y - 30 * s, 95 * s, 22 * s, fill=PIZ, out=INK, wd=3) if abierta else c.text(x, y - 15 * s, "PIZZA", 26 * s, RED)
    if abierta:
        r = random.Random(1)
        for k in range(reb): c.circ(x + r.uniform(-70, 70) * s, y - 30 * s + r.uniform(-12, 12) * s, 9 * s, fill=RED)

def repartidor(c, x, y, s=1.1, p=None, cara="feliz", mira=-1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira)
    hx, hy = q["head"]; c.arc(hx, hy, q["hr"] * 1.15, 180, 360, REP, 16 * s)
    nx, ny = q["neck"]; c.rect(nx - 40 * s, ny + 12 * s, nx + 40 * s, ny + 120 * s, fill=REP, out=INK, wd=5, r=10)
    return q

def puerta(c, x, abre=1.0):
    c.rect(x - 160, 520, x + 160, G, fill="#1f2a44"); c.glow(x, 900, 170, (80, 110, 200), 60)
    c.rect(x - 175, 505, x + 175, 520, fill="#8b5a2b", out=INK, wd=4)
    c.poly([(x - 160, 520), (x - 160 - 160 * abre * .5, 500), (x - 160 - 160 * abre * .5, G + 20), (x - 160, G)], fill="#8b5a2b", out=INK, wd=6)

def e0(t, u, d, w, f):
    tp = wt(w, "pizza", d * .5); te = wt(w, "Error", d * .85)
    c = C(WALL); c.cam(lerp(560, 520, u), lerp(1000, 1040, ease(u)), lerp(1.35, 1.6, ease(u)), shake=10 if te < t < te + .5 else 0, f=f)
    c.rect(-900, -500, 2000, G, fill=WALL); c.rect(-900, G, 2000, 2600, fill=FLOOR); c.line([(-900, G), (2000, G)], INK, 7)
    puerta(c, 640)
    repartidor(c, 700, G, p=pose(aL=(-100, -10), aR=(-90, -20)), mira=-1)
    q = yo(c, 450, G, p=pose(aR=(-100, -20), aL=(-150, -40), lean=4), cara="miedo" if t > te else "feliz", mira=1)
    hx, hy = q["hand_r"]; caja_pizza(c, hx + 60, hy + 10, .9)
    if t < te: c.text(470, 680, "shhh…", 52, INK, rot=6)
    c.rect(340, 470, 520, 570, fill="#ffffff", out=INK, wd=4); c.text(430, 520, "DÍA 6", 46, RED)
    if t > te:
        k = ease(seg(t, te - .1, te + .25)); mama(c, lerp(-80, 200, k), G, p=pose(aR=(-30, -10), aL=(150, 40)), cara="enojo", mira=1)
        c.text(520, 1470, "¡ERROR!", 110 * pop(seg(t, te, te + .3)), RED, stroke=8, sc=INK, rot=-6)
    return c.fin()

def e1(t, u, d, w, f):
    tv = wt(w, "veinte", d * .6); tc = wt(w, "cinco", d * .9)
    c = C(WALL); c.cam(lerp(100, 160, ease(u)), lerp(1000, 960, u), lerp(1.4, 1.2, ease(u)), shake=6 if tv < t < tv + .4 else 0, f=f)
    cocina(c, t)
    k = pop(seg(t, tv - .3, tv + .1)) if t > tv - .3 else .35
    q = mama(c, 120, G, p=pose(aL=(150, 30), aR=(-150, -30)), cara="feliz", mira=1)
    # charola con pierna gigante
    cx, cy = 120, q["head"][1] - 80 - 140 * k
    c.ell(cx, cy + 60 * k, 230 * k, 40 * k, fill="#cfd8dc", out=INK, wd=5)
    c.ell(cx, cy, 190 * k, 95 * k, fill="#a0522d", out=INK, wd=6); c.ell(cx - 40 * k, cy - 30 * k, 70 * k, 30 * k, fill="#c97b4a")
    for j in range(5): c.circ(cx - 120 * k + j * 60 * k, cy + 50 * k, 14 * k, fill="#ffca28", out=INK, wd=3)
    tf = wt(w, "frijol", d * .35)
    if tf < t < tv: c.text(120, 1450, "NUNCA TIRA NADA", 66 * pop(seg(t, tf, tf + .3)), "#ffffff", stroke=7, sc=INK, rot=-4)
    if t > tv: c.text(120, 1450, "PARA 20", 100 * pop(seg(t, tv, tv + .3)), "#ffd600", stroke=8, sc=INK, rot=-4)
    if t > tc:
        for j in range(5): palito(c, -130 + j * 70, 1660, .4, INK, wd=8, cara="miedo", mira=0)
        c.text(120, 1560, "SOMOS 5", 70 * pop(seg(t, tc, tc + .3)), "#ffffff", stroke=7, sc=INK, rot=3)
    return c.fin()

def e2(t, u, d, w, f):
    ta = wt(w, "otro", d * .55); tt = wt(w, "tamal", d * .85)
    c = C(WALL)
    if t < ta:
        c.cam(lerp(620, 680, u * 2), 1000, 1.35, f=f); cocina(c, t, refri=0)
        k = ease(seg(t, .2, ta - .3))
        q = yo(c, lerp(420, 560, k), G, p=pose(aL=(-160, -20), aR=(-130, -40), lean=10), cara="feliz", mira=1)
        hx, hy = q["hand_l"]
        if k < .9: toper(c, hx + 40, hy + 30, 1.0)
        c.text(640, 1460, "ESCONDIDO", 72, "#ffffff", stroke=7, sc=INK, rot=-5)
    else:
        c.cam(540, lerp(1300, 1340, u), lerp(1.4, 1.65, ease(seg(t, ta, d))), shake=8 if tt < t < tt + .4 else 0, f=f)
        c.rect(-900, -500, 2000, 2600, fill="#ffe0b2")
        for k in range(-6, 14):
            for j in range(8): c.rect(k * 120, 900 + j * 90, k * 120 + 116, 986 + j * 90, fill=TILE)
        yo(c, 540, 1660, 1.2, p=pose(aL=(150, 30), aR=(-150, -30)), cara="grita" if t > tt else "feliz", mira=0)
        c.rect(-900, 1560, 2000, 2600, fill="#a1662f"); c.line([(-900, 1560), (2000, 1560)], INK, 7)
        c.ell(540, 1560, 260, 50, fill="#ffffff", out=INK, wd=6)
        op = ease(seg(t, tt - .3, tt + .2))
        c.poly([(400, 1550), (680, 1550), (640 + 80 * op, 1470 - 40 * op), (440 - 80 * op, 1470 - 40 * op)], fill="#e9c46a", out=INK, wd=5)
        if op > 0: c.ell(540, 1520, 110 * op, 34 * op, fill="#a0522d", out=INK, wd=4); c.text(540, 1690, "PIERNA", 80 * pop(op), "#ffffff", stroke=7, sc=INK)
        if t > tt: burbuja(c, 540, 1000, "¡¿OTRA VEZ?!", 64, tail=(0, 100), u=seg(t, tt, tt + .3))
    return c.fin()

def e3(t, u, d, w, f):
    tl = wt(w, "loco", .5); tr = wt(w, "repartidor", d * .35); tc = wt(w, "cartera", d * .85)
    c = C(WALL); c.cam(lerp(560, 600, u), lerp(1000, 1040, ease(u)), lerp(1.15, 1.4, ease(u)), shake=6 if tc < t < tc + .4 else 0, f=f)
    c.rect(-900, -500, 2000, G, fill=WALL); c.rect(-900, G, 2000, 2600, fill=FLOOR); c.line([(-900, G), (2000, G)], INK, 7)
    puerta(c, 700, abre=1.0 if t > tr else .1)
    if t > tr:
        q = repartidor(c, 790, G, p=pose(aL=(-100, -10), aR=(-90, -20)), cara="miedo" if t > tc else "feliz", mira=-1)
        caja_pizza(c, q["hand_l"][0] - 40, q["hand_l"][1] + 10, .9)
    m = mama(c, 520, G, p=pose(aL=(-60, -110), aR=(60, 110)) if t < tc else pose(aR=(-110, -10), aL=(40, 60)), cara="enojo", mira=1)
    if t > tc: hx, hy = m["hand_r"]; c.rect(hx - 34, hy - 22, hx + 34, hy + 22, fill="#6d4c41", out=INK, wd=4, r=6); c.text(520, 1460, "CON LA CARTERA", 70 * pop(seg(t, tc, tc + .3)), "#ffd600", stroke=8, sc=INK, rot=-4)
    # yo asomándome
    yo(c, 230, G, .95, p=pose(aL=(60, 60), aR=(-60, -60)), cara="miedo", mira=1)
    if t > tr - .3: c.text(820, 520, "DING DONG", 54, "#ffffff", stroke=6, sc=INK, rot=8)
    if t < tl + .7: c.text(560, 420, "¿LO MÁS LOCO?", 84 * pop(seg(t, 0, .3)), "#ffffff", stroke=8, sc=INK)
    return c.fin()

def e4(t, u, d, w, f):
    tq = wt(w, "quitó", d * .45); tm = wt(w, "metió", d * .65); tr = wt(w, "recalentado", d * .85)
    c = C(WALL); c.cam(lerp(420, 600, ease(u)), 1020, lerp(1.3, 1.2, u), f=f)
    cocina(c, t, refri=ease(seg(t, tm - .5, tm)))
    k = ease(seg(t, tq, tm))
    m = mama(c, lerp(300, 560, k), G, p=pose(aR=(-120, -20), aL=(-100, -20)), cara="feliz", mira=1)
    hx, hy = m["hand_r"]
    if t < tm + .3: caja_pizza(c, hx + 90, hy + 30, .9)
    else:
        caja_pizza(c, 760, 1180, .7)
        c.rect(690, 1100, 830, 1150, fill="#fff59d", out=INK, wd=3); c.text(760, 1125, "RECALENTADO", 22, INK)
    yo(c, lerp(150, 230, k), G, .95, p=pose(aL=(-150, -30), aR=(150, 30)) if t < tq else pose(aL=(20, 20), aR=(-20, -20)), cara="grita" if t < tq else "llora", mira=1)
    if t > tr: burbuja(c, 520, 700, "¡PA'L RECALENTADO!", 50, tail=(20, 110), u=seg(t, tr - .1, tr + .2))
    kk = seg(t, .05, .35)
    if kk > 0 and t < tq + .3:
        c.rect(110, 430, 810, 580, fill=RED, out=INK, wd=6, r=30); c.text(460, 505, "SUSCRÍBETE", 84 * pop(kk), "#ffffff", stroke=5, sc=INK)
    return c.fin()

def e5(t, u, d, w, f):
    tc = wt(w, "caché", d * .25); th = wt(w, "harté", d * .8)
    c = C("#1a1f3a"); c.cam(lerp(700, 620, ease(u)), lerp(980, 1020, u), lerp(1.55, 1.3, ease(seg(u, .3, .9))), shake=7 if tc < t < tc + .4 else 0, f=f)
    cocina(c, t, noche=1.0, refri=1.0)
    c.glow(760, 900, 360, (255, 245, 200), 150)
    m = mama(c, 700, G, p=pose(aR=(-160, -20), aL=(-40, -60)), cara="feliz" if t < tc else "miedo", mira=-1, mandil=False)
    hx, hy = m["hand_r"]; c.poly([(hx, hy), (hx + 70, hy - 60), (hx + 90, hy + 10)], fill=PIZ, out=INK, wd=4); c.circ(hx + 55, hy - 15, 9, fill=RED)
    caja_pizza(c, 960, G - 340, .7, abierta=True, reb=3)
    if t > tc:
        k = ease(seg(t, tc - .3, tc + .2)); q = yo(c, lerp(200, 380, k), G, p=pose(aR=(-100, -10), aL=(20, 10)), cara="enojo", mira=1)
        lx, ly = q["hand_r"]; c.poly([(lx, ly), (lx + 260, ly - 120), (lx + 260, ly + 120)], fill=(255, 250, 200, 70))
        c.text(560, 1460, "¡TE CACHÉ!", 96 * pop(seg(t, tc, tc + .3)), "#ffd600", stroke=8, sc=INK, rot=-5)
    if t > th - .9: burbuja(c, 640, 640, "yo también me harté", 46, tail=(30, 110), u=seg(t, th - .9, th - .6))
    if t > th - .2: c.text(640, 760, "de la pierna…", 50 * pop(seg(t, th - .2, th + .1)), "#ffffff", stroke=6, sc=INK)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("recalentado", ESC, post_papel, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("recalentado", ESC, post_papel)
