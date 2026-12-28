import sys, math, random
from dosd import *
INK, NIGHT, NIGHT2, CALLE, GOLD = "#2b2118", "#1d2b5c", "#2c3f7a", "#6d6875", "#ffd166"
TER, MAL, NI1, NI2 = "#8e44ad", "#e63946", "#2a9d8f", "#f4a261"
G = 1320
POST = post_papel

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def cohetes(c, t, x0=-300, x1=1400):
    r = random.Random(7)
    for k in range(5):
        x = r.uniform(x0, x1); y = r.uniform(80, 420); ph = (t * .7 + k * .23) % 1
        col = ("#ff595e", "#ffca3a", "#8ac926", "#1982c4", "#ff70a6")[k]
        if ph < .7:
            rr = 40 + ph * 220
            for a in range(0, 360, 30):
                ax, ay = x + math.cos(math.radians(a)) * rr, y + math.sin(math.radians(a)) * rr
                c.circ(ax, ay, 9 * (1 - ph), fill=col)

def calle(c, t, fuegos=True):
    c.rect(-1200, -500, 2400, G, fill=NIGHT); c.rect(-1200, 600, 2400, G, fill=NIGHT2)
    for k in range(40):
        r = random.Random(k); c.circ(r.uniform(-1200, 2400), r.uniform(-400, 500), 4, fill="#fff6d0")
    if fuegos: cohetes(c, t)
    for k, x in enumerate(range(-1200, 2400, 420)):
        col = ("#f4a261", "#e9c46a", "#90be6d", "#f28482")[k % 4]
        c.rect(x, 760, x + 380, G, fill=col, out=INK, wd=6)
        c.rect(x + 40, 860, x + 150, 980, fill="#ffe8a3", out=INK, wd=5); c.rect(x + 230, 1080, x + 330, G, fill="#7f5539", out=INK, wd=5)
        c.line([(x, 760), (x + 380, 760)], INK, 10)
    c.rect(-1200, G, 2400, 2600, fill=CALLE); c.line([(-1200, G), (2400, G)], INK, 7)
    for x in range(-1200, 2400, 260): c.rect(x, G + 200, x + 140, G + 225, fill="#f1faee")

def tere(c, x, y, s=1.1, p=None, cara="neutral", mira=1, lentes=True):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]
    c.poly([(nx - 44 * s, ny + 12 * s), (nx + 44 * s, ny + 12 * s), (nx + 80 * s, ny + 160 * s), (nx - 80 * s, ny + 160 * s)], fill=TER, out=INK, wd=5)
    c.poly([(nx - 52 * s, ny + 14 * s), (nx + 52 * s, ny + 14 * s), (nx + 30 * s, ny + 60 * s), (nx - 30 * s, ny + 60 * s)], fill="#5e548e", out=INK, wd=4)  # rebozo
    if lentes:
        hx, hy = q["head"]
        for d in (-16, 16): c.circ(hx + d * s + mira * 14 * s, hy - 6 * s, 13 * s, out=INK, wd=3)
    return q

def nieto(c, x, y, s=.85, p=None, cara="feliz", mira=1, col=NI1, nina=False):
    q = palito(c, x, y, s, INK, wd=10, p=p, cara=cara, mira=mira, acc=("moño",) if nina else ("pelo",))
    nx, ny = q["neck"]; c.rect(nx - 36 * s, ny + 12 * s, nx + 36 * s, ny + 115 * s, fill=col, out=INK, wd=4, r=10)
    return q

def maleta(c, x, y, s=1.0, rueda=True, abierta=0.0, rot=0):
    """y = piso bajo las ruedas"""
    w, h = 110 * s, 150 * s; by = y - 24 * s
    if abierta > 0:
        c.rect(x - w, by - 60 * s, x + w, by, fill="#b5172b", out=INK, wd=5, r=12 * s)
        c.rect(x - w + 14 * s, by - 50 * s, x + w - 14 * s, by - 8 * s, fill="#fbe7c6")
        ang = lerp(0, 1, abierta)
        c.poly([(x - w, by - 60 * s), (x + w, by - 60 * s), (x + w * lerp(1, .9, ang), by - 60 * s - lerp(h - 60 * s, 30 * s, 0) * ang), (x - w * lerp(1, .9, ang), by - 60 * s - (h - 60 * s) * ang)], fill=MAL, out=INK, wd=5)
    else:
        c.rect(x - w, by - h, x + w, by, fill=MAL, out=INK, wd=5, r=16 * s)
        for k in (-1, 1): c.line([(x + k * w * .45, by - h + 10 * s), (x + k * w * .45, by - 10 * s)], "#b5172b", 6 * s)
        c.rect(x - 40 * s, by - h - 30 * s, x + 40 * s, by - h, out=INK, wd=6 * s, r=10 * s)
    c.circ(x - w * .7, y - 12 * s, 13 * s, fill="#222", out=INK, wd=3)
    if rueda: c.circ(x + w * .7, y - 12 * s, 13 * s, fill="#222", out=INK, wd=3)
    return (x - 40 * s, by - h - 30 * s)

def playa(c, t):
    c.rect(-1200, -500, 2400, 900, fill="#8ecae6"); c.circ(820, 320, 110, fill="#ffd166"); c.glow(820, 320, 260, (255, 220, 120), 60)
    c.rect(-1200, 900, 2400, 1180, fill="#219ebc")
    for k in range(-10, 30): c.arc(k * 90 + (t * 60) % 90, 960 + (k % 3) * 60, 30, 200, 340, "#e0fbfc", 5)
    yy = 1180 + 14 * math.sin(t * 2.4)
    c.poly([(-1200, yy), (2400, yy), (2400, yy + 40), (-1200, yy + 40)], fill="#e0fbfc")
    c.rect(-1200, yy + 40, 2400, 2600, fill="#f2cc8f"); c.line([(-1200, yy + 40), (2400, yy + 40)], INK, 5)

def camion(c, x, y, s=1.0, t=0):
    c.rect(x - 380 * s, y - 330 * s, x + 380 * s, y - 50 * s, fill="#ffb703", out=INK, wd=7, r=40 * s)
    for k in range(5): c.rect(x - 340 * s + k * 140 * s, y - 290 * s, x - 230 * s + k * 140 * s, y - 190 * s, fill="#cdeffd", out=INK, wd=5)
    c.text(x, y - 120 * s, "PLAYA", 60 * s, INK)
    for dx in (-240, 240): c.circ(x + dx * s, y - 40 * s, 52 * s, fill="#222", out=INK, wd=5); c.circ(x + dx * s, y - 40 * s, 18 * s, fill="#999")

def e0(t, u, d, w, f):
    tl = wt(w, "lejos", d * .85)
    c = C(NIGHT)
    if t < tl - .1:
        x = lerp(150, 650, u * d / max(.1, tl))
        c.cam(lerp(250, 520, u), 1060, 1.25, shake=2, f=f); calle(c, t)
        q = tere(c, x, G, p=caminar(t, 3.0, 34), cara="feliz", mira=1)
        hx, hy = q["hand_l"]; maleta(c, hx - 190, G, .9)
        c.line([(hx, hy), (hx - 190, hy + 30)], INK, 6)
        hud(c, 540, 330, "30 AÑOS CORRIENDO", 80, GOLD, u=seg(t, .0, .3))
        hud(c, 540, 440, "CON LA MALETA", 80, u=seg(t, .2, .5))
    else:
        c.cam(540, 1000, lerp(1.0, 1.1, seg(t, tl, d)), f=f); playa(c, t)
        tere(c, 520, 1290, 1.1, p=pose(aL=(-150, -10), aR=(150, 10)), cara="feliz", mira=1)
        hud(c, 540, 400, "…Y ESTE AÑO, LEJOS", 80, GOLD, u=seg(t, tl, tl + .3))
    return c.fin()

def e1(t, u, d, w, f):
    tc = wt(w, "camión", d * .45); td = wt(w, "doce", d * .7)
    c = C(NIGHT)
    if t < td - .1:
        c.cam(lerp(420, 380, u), 1040, lerp(1.25, 1.4, ease(u)), f=f); calle(c, t, fuegos=False)
        bx = lerp(1700, -900, seg(t, tc - .6, tc + 1.4))
        camion(c, bx, G + 60, .8, t)
        dx = 380 if t > tc - .3 else 300
        tere(c, 300, G, p=pose(aL=(-160, -30), aR=(160, 30), lean=-6) if t > tc - .3 else pose(), cara="miedo" if t > tc - .3 else "neutral", mira=1)
        hud(c, 540, 330, "NUNCA HA SALIDO", 82, u=seg(t, 0, .3))
        hud(c, 540, 440, "DEL PUEBLO", 82, GOLD, u=seg(t, .2, .5))
        if t > tc - .2: hud(c, 540, 1600, "¡LE DA MIEDO EL CAMIÓN!", 70, u=seg(t, tc - .2, tc + .1), rot=-3)
    else:
        k = seg(t, td, d)
        c.cam(lerp(420, 560, k), 1060, 1.3, shake=3, f=f); calle(c, t)
        q = tere(c, lerp(200, 700, k), G, p=caminar(t, 3.2, 36), cara="feliz", mira=1)
        hx, hy = q["hand_l"]; maleta(c, hx - 190, G, .9); c.line([(hx, hy), (hx - 190, hy + 30)], INK, 6)
        c.circ(lerp(500, 600, k), 620, 90, fill="#fffbe6", out=INK, wd=6); c.line([(lerp(500, 600, k), 620), (lerp(500, 600, k), 550)], INK, 8); c.line([(lerp(500, 600, k), 620), (lerp(500, 600, k) + 10, 545)], INK, 6)
        hud(c, 540, 1600, "¡LAS DOCE!", 110, GOLD, u=seg(t, td, td + .3), rot=-3)
    return c.fin()

def e2(t, u, d, w, f):
    tr = wt(w, "rueda", d * .3); tc = wt(w, "cayó", d * .5); ts = wt(w, "sirvo", d * .85)
    c = C(NIGHT)
    caida = ease(seg(t, tc - .2, tc + .3))
    x = lerp(150, 430, ease(seg(t, 0, tc)))
    c.cam(lerp(300, 420, ease(u)), lerp(1050, 1120, caida), lerp(1.3, 1.55, caida), shake=12 if tc < t < tc + .4 else 2, f=f); calle(c, t)
    if caida < .5:
        q = tere(c, x, G, p=caminar(t, 3.2, 36) if t < tr else pose(aL=(-150, -20), aR=(150, 20), lean=8), cara="feliz" if t < tr else "miedo", mira=1)
    else:
        q = tere(c, x + 40, G - 88, p=pose(sit=True, aL=(-40, -20), aR=(-60, -40), lean=-10), cara="llora" if t > ts - .9 else "miedo", mira=1)
    maleta(c, x - 190, G, .9, rueda=t < tr)
    if t > tr:
        k = seg(t, tr, d); c.circ(lerp(x - 125, x + 500, k), G - 12 - abs(math.sin(k * 9)) * 60 * (1 - k), 12, fill="#222", out=INK, wd=3)
        hud(c, 540, 330, "¡CRACK!", 100, "#ffffff", u=seg(t, tr, tr + .3), rot=6) if t < tc + .5 else None
    if t > ts - .9: burbuja(c, c.cx, 820, "ya ni pa' correr sirvo", 40, tail=(0, 100), u=seg(t, ts - .9, ts - .6))
    return c.fin()

def e3(t, u, d, w, f):
    tl = wt(w, "loco", .4); tv = wt(w, "vacía", d * .55); tp = wt(w, "Pesaba", d * .8)
    c = C(NIGHT); c.cam(lerp(360, 330, u), lerp(1100, 1150, u), lerp(1.4, 1.8, ease(u)), shake=8 if tp < t < tp + .4 else 0, f=f); calle(c, t, fuegos=False)
    tere(c, 150, G - 88, p=pose(sit=True, aL=(-40, -20), aR=(-60, -40)), cara="miedo" if t > tv else "triste", mira=1)
    lift = 8 * abs(math.sin(t * 14)) if t > tv else 0
    maleta(c, 380, G - lift, .9, rueda=False)
    nieto(c, 520, G, .85, p=pose(aR=(-150, -10), aL=(-150, -10), lean=-14, lL=(25, 10), lR=(-25, 10)), cara="grita", mira=-1)
    for k in range(3):
        if t > tv: c.ell(560 + 30 * k, 840 - 20 * k, 10, 14, fill="#8ecae6")
    hud(c, 540, 330, "¿LO MÁS LOCO?", 100, u=seg(t, 0, .3), st=8) if t < tl + .9 else None
    hud(c, 540, 1600, "¡PESABA!", 110, GOLD, u=seg(t, tp, tp + .3), rot=-4)
    return c.fin()

def boleto(c, x, y, s, k, brillo):
    c.glow(x, y, 120 * s, (255, 210, 90), int(120 * brillo))
    c.rect(x - 110 * s, y - 50 * s, x + 110 * s, y + 50 * s, fill="#fff3b0", out=INK, wd=4, r=10 * s)
    c.line([(x + 50 * s, y - 50 * s), (x + 50 * s, y + 50 * s)], INK, 3); c.text(x - 25 * s, y - 12 * s, "PLAYA", 34 * s, "#d62828"); c.text(x - 25 * s, y + 24 * s, "1 ENE", 24 * s, INK)
    c.text(x + 80 * s, y, str(k + 1), 40 * s, INK)

def e4(t, u, d, w, f):
    ta = wt(w, "Adentro", d * .4); ts = wt(w, "sombrero", d * .55); tb = wt(w, "boletos", d * .85)
    c = C(NIGHT); c.cam(lerp(420, 440, u), lerp(1060, 1000, u), lerp(1.55, 1.35, ease(u)), f=f); calle(c, t)
    op = ease(seg(t, ta - .2, ta + .3))
    tere(c, 180, G - 88, p=pose(sit=True, aL=(-120, -30), aR=(-140, -20)), cara="miedo" if t > ts else "triste", mira=1)
    nieto(c, 700, G, .85, p=pose(aL=(-150, -10), aR=(150, 10)), cara="feliz", mira=-1)
    nieto(c, 820, G, .7, p=pose(aL=(-150, -10), aR=(150, 10)), cara="feliz", mira=-1, col=NI2, nina=True)
    maleta(c, 440, G, .9, rueda=False, abierta=op)
    if t > ts:
        k = ease(seg(t, ts - .2, ts + .4)); sx, sy = lerp(440, 300, k), lerp(1200, 900, k)
        c.ell(sx, sy, 110, 26, fill="#e9c46a", out=INK, wd=5); c.ell(sx, sy - 30, 50, 40, fill="#e9c46a", out=INK, wd=5); c.line([(sx - 45, sy - 12), (sx + 45, sy - 12)], "#e76f51", 10)
    for k in range(3):
        kk = ease(seg(t, tb - .4 + k * .15, tb + .2 + k * .15))
        if kk > 0: boleto(c, lerp(440, 280 + k * 160, kk), lerp(1200, 760 - (k == 1) * 70, kk), lerp(.3, .8, kk), k, kk)
    if t < ta:
        c.rect(c.cx - 470 / c.z, c.cy - 560 / c.z, c.cx + 470 / c.z, c.cy - 410 / c.z, fill="#d62828", out=INK, wd=6 / c.z, r=30 / c.z)
        hud(c, 540, 475, "SUSCRÍBETE", 90, u=seg(t, 0, .3), st=5)
        hud(c, 540, 620, "SI TU ABUELA TAMBIÉN CORRE", 52, GOLD, u=seg(t, .2, .5))
    return c.fin()

def e5(t, u, d, w, f):
    tm = wt(w, "mar", d * .75); tpv = wt(w, "metió", d * .6)
    c = C("#8ecae6")
    if t < tpv - .1:
        k = seg(t, 0, tpv)
        c.cam(540, 1000, 1.05, shake=4, f=f); calle(c, t, fuegos=False)
        camion(c, lerp(1500, 540, ease(k * 1.6)), G + 60, 1.0, t)
        hx = lerp(1500, 540, ease(k * 1.6))
        for j, (dx, col) in enumerate(((-60, NI1), (40, NI2))): c.circ(hx - 230 + j * 140, G - 330 + 60, 34, fill="#f1e4c8", out=INK, wd=5)
        c.circ(hx + 50, G - 270, 34, fill="#f1e4c8", out=INK, wd=5); c.circ(hx + 40, G - 314, 12, fill=INK)
        for dd in (-12, 12): c.circ(hx + 50 + dd, G - 276, 7, fill="#fff", out=INK, wd=2)
        hud(c, 540, 380, "¡SE SUBIÓ!", 100, GOLD, u=seg(t, .2, .5))
    else:
        c.cam(lerp(520, 520, u), lerp(1050, 1150, ease(seg(t, tpv, d))), lerp(1.1, 1.45, ease(seg(t, tpv, d))), f=f); playa(c, t)
        yy = 1180 + 14 * math.sin(t * 2.4) + 120
        nieto(c, 300, yy, .85, p=pose(aL=(-150, -10), aR=(150, 10)), cara="feliz", mira=1)
        tere(c, 520, yy, 1.1, p=pose(aL=(-130, -20), aR=(130, 20)), cara="feliz" if t > tm else "miedo", mira=1)
        nieto(c, 740, yy, .7, p=pose(aL=(-150, -10), aR=(150, 10)), cara="feliz", mira=-1, col=NI2, nina=True)
        c.poly([(-1200, yy - 30), (2400, yy - 30), (2400, yy + 10), (-1200, yy + 10)], fill=(224, 251, 252, 160))
        hud(c, 540, 1600, "¡POR PRIMERA VEZ!", 96, GOLD, u=seg(t, tm, tm + .3), rot=-3)
    return c.fin()

def e6(t, u, d, w, f):
    tj = wt(w, "Japón", d * .8)
    c = C("#8ecae6"); c.cam(lerp(560, 480, u), 1120, lerp(1.25, 1.15, u), f=f); playa(c, t)
    yy = 1180 + 120
    c.line([(880, yy), (880, yy - 330)], "#7f5539", 14)
    c.poly([(800, yy - 330), (1020, yy - 330), (1060, yy - 290), (1020, yy - 250), (800, yy - 250)], fill="#fefae0", out=INK, wd=5)
    c.text(925, yy - 290, "JAPÓN →", 44, "#d62828")
    x = 500 + 230 * math.sin(t * 2.2)
    mira = 1 if math.cos(t * 2.2) > 0 else -1
    q = tere(c, x, yy, 1.05, p=caminar(t, 3.4, 36), cara="feliz", mira=mira)
    hx, hy = q["hand_l"]; maleta(c, hx - 190 * mira, yy, .8); c.line([(hx, hy), (hx - 190 * mira, hy + 30)], INK, 6)
    c.ell(x, q["head"][1] - 60, 100, 22, fill="#e9c46a", out=INK, wd=5); c.ell(x, q["head"][1] - 88, 46, 34, fill="#e9c46a", out=INK, wd=5)
    nieto(c, 90, yy, .8, p=pose(aL=(-160, -20), aR=(40, 60)), cara="feliz", mira=1)
    hud(c, 540, 380, "¡PA' JAPÓN!", 100, GOLD, u=seg(t, tj, tj + .3), rot=-4)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("maleta", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("maleta", ESC, POST)
