import sys, math, random
from dosd import *
INK, WALL, WALL2, FLOOR, YEL = "#2b2118", "#d8f3dc", "#b7e4c7", "#e0a96d", "#ffd600"
LUI, MAM, OREJ, OREJ2 = "#7b2cbf", "#ff8fab", "#9e9e9e", "#f8bbd0"
G = 1300
POST = None

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def sala(c, t, techo=None):
    c.rect(-1200, -600, 2400, G, fill=WALL); c.rect(-1200, -600, 2400, 420, fill=WALL2)
    for k in range(-8, 16): c.line([(k * 150, 420), (k * 150, G)], "#c7ecd2", 5)
    if techo is not None: c.rect(-1200, -600, 2400, techo, fill="#95d5b2", out=INK, wd=8)
    c.rect(-1200, G, 2400, 2800, fill=FLOOR); c.line([(-1200, G), (2400, G)], INK, 7)
    c.rect(560, 1060, 1000, 1300, fill="#6a4c93", out=INK, wd=7, r=30); c.rect(560, 980, 1000, 1080, fill="#8063a8", out=INK, wd=7, r=24)  # sillón

def cocina(c, t):
    c.rect(-1200, -600, 2400, G, fill="#fff3cd"); c.rect(-1200, -600, 2400, 420, fill="#ffe08a")
    for k in range(-8, 16):
        for j in range(3): c.rect(k * 120, 460 + j * 110, k * 120 + 110, 560 + j * 110, out="#f6d36b", wd=3)
    c.rect(-1200, G, 2400, 2800, fill="#c98b5a"); c.line([(-1200, G), (2400, G)], INK, 7)
    c.rect(-200, 1000, 400, 1300, fill="#a5a58d", out=INK, wd=7); c.rect(-200, 980, 400, 1010, fill="#6b705c", out=INK, wd=5)
    c.ell(80, 990, 120, 16, fill="#cfd8dc", out=INK, wd=4)

def oreja(c, x, y, L, ang, s=1.0, dobla=0.0):
    """oreja de burro: base (x,y), largo L, ángulo en grados (0 = arriba). dobla 0..1 la quiebra a la mitad"""
    a = math.radians(ang); w = 34 * s
    pts_o, pts_i = [], []
    for k in range(13):
        v = k / 12; aa = a + (math.radians(70) * dobla * max(0, v - .5) * 2 * (1 if ang >= 0 else -1))
        px = x + math.sin(aa) * L * v; py = y - math.cos(aa) * L * v
        ww = w * math.sin(math.pi * min(1, v * .92 + .08)) ** .6
        nx, ny = math.cos(aa), math.sin(aa)
        pts_o.append(((px - nx * ww, py - ny * ww), (px + nx * ww, py + ny * ww)))
    poly = [p[0] for p in pts_o] + [p[1] for p in reversed(pts_o)]
    c.poly(poly, fill=OREJ, out=INK, wd=5 * s)
    inner = [(lerp(p[0][0], p[1][0], .3), lerp(p[0][1], p[1][1], .3)) for p in pts_o[2:11]] + [(lerp(p[0][0], p[1][0], .7), lerp(p[0][1], p[1][1], .7)) for p in reversed(pts_o[2:11])]
    c.poly(inner, fill=OREJ2)

def luis(c, x, y, s=1.0, p=None, cara="neutral", mira=1, L=0.0, audif=True, dobla=0.0, notas=0.0, t=0):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("pelo",))
    nx, ny = q["neck"]; c.rect(nx - 36 * s, ny + 12 * s, nx + 36 * s, ny + 115 * s, fill=LUI, out=INK, wd=5, r=10 * s)
    hx, hy = q["head"]; hr = q["hr"]
    if L > 5:
        oreja(c, hx - hr * .55, hy - hr * .7, L, -18 - 6 * math.sin(t * 5), s, dobla)
        oreja(c, hx + hr * .55, hy - hr * .7, L, 18 + 6 * math.sin(t * 5 + 1), s, dobla)
    if audif:
        c.arc(hx, hy, hr * 1.12, 185, 355, "#212121", 12 * s)
        for d in (-1, 1): c.rect(hx + d * hr * 1.05 - 16 * s, hy - 24 * s, hx + d * hr * 1.05 + 16 * s, hy + 24 * s, fill="#ff006e", out=INK, wd=4, r=10 * s)
    for k in range(int(notas * 4)):
        ph = (t * .8 + k / 4) % 1
        c.text(hx + (k - 1.5) * 70 * s + math.sin(t * 3 + k) * 20, hy - 120 * s - ph * 260 * s, "♪", 60 * s, (255, 0, 110, int(255 * (1 - ph))), stroke=0)
    return q

def mama(c, x, y, s=1.15, p=None, cara="neutral", mira=-1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]; c.poly([(nx - 42 * s, ny + 12 * s), (nx + 42 * s, ny + 12 * s), (nx + 76 * s, ny + 165 * s), (nx - 76 * s, ny + 165 * s)], fill=MAM, out=INK, wd=5)
    c.rect(nx - 30 * s + mira * 10 * s, ny + 70 * s, nx + 30 * s + mira * 10 * s, ny + 160 * s, fill="#fff3e0", out=INK, wd=3)
    return q

def perro(c, x, y, s=1.0, L=0.0, audif=False, t=0, mira=1):
    c.ell(x, y - 70 * s, 95 * s, 48 * s, fill="#c68b59", out=INK, wd=6)
    for d in (-60, -25, 25, 60): c.line([(x + d * s, y - 40 * s), (x + d * s, y)], INK, 10 * s)
    c.line([(x - mira * 90 * s, y - 90 * s), (x - mira * 130 * s, y - 140 * s + 10 * math.sin(t * 14))], INK, 9 * s)
    hx, hy = x + mira * 100 * s, y - 135 * s
    if L > 5:
        oreja(c, hx - 18 * s, hy - 30 * s, L, -15, s * .8); oreja(c, hx + 18 * s, hy - 30 * s, L, 15, s * .8)
    c.circ(hx, hy, 50 * s, fill="#c68b59", out=INK, wd=6)
    c.ell(hx + mira * 40 * s, hy + 14 * s, 26 * s, 18 * s, fill="#e6b98a", out=INK, wd=4); c.circ(hx + mira * 58 * s, hy + 6 * s, 8 * s, fill=INK)
    c.circ(hx + mira * 10 * s, hy - 14 * s, 7 * s, fill=INK)
    if audif:
        c.arc(hx, hy, 58 * s, 185, 355, "#212121", 12 * s)
        for d in (-1, 1): c.rect(hx + d * 54 * s - 15 * s, hy - 22 * s, hx + d * 54 * s + 15 * s, hy + 22 * s, fill="#ff006e", out=INK, wd=4, r=9 * s)

def volumen(c, sx, sy, n, u=1.0):
    if u <= 0: return
    for k in range(10):
        col = ("#06d6a0" if k < 6 else "#ffd166" if k < 8 else "#ef476f") if k < n else "#ffffff"
        x = c.cx + (sx - 540 + (k - 4.5) * 62) / c.z; y = c.cy + (sy - 960) / c.z; h = (30 + k * 10) / c.z
        c.rect(x - 22 / c.z, y - h, x + 22 / c.z, y, fill=col, out=INK, wd=4 / c.z, r=6 / c.z)

def e0(t, u, d, w, f):
    tv = wt(w, "volumen", d * .2); tm = wt(w, "mamá", d * .45); to = wt(w, "orejas", d * .7); tb = wt(w, "burro", d * .85)
    k = ease(seg(t, to - .3, tb + .3))
    c = C(WALL); c.cam(lerp(560, 520, k), lerp(1000, 860, k), lerp(1.35, 1.05, k), shake=12 if to < t < to + .6 else 2, f=f)
    sala(c, t)
    luis(c, 380, G, 1.05, p=pose(aR=(-150, -20), aL=(30, 10)), cara="miedo" if t > to else "feliz", mira=1, L=lerp(25, 380, k) + 25 * seg(t, 0, to), notas=1, t=t)
    mama(c, 760, G, p=pose(aR=(-130, -20), aL=(30, 10)), cara="enojo", mira=-1)
    if t < to: burbuja(c, 700, 620, "¡LUIS! ¡LUIS!", 50, tail=(20, 110), u=seg(t, 0, .2))
    volumen(c, 540, 330, min(10, 3 + int(seg(t, 0, to) * 8)), u=1)
    if t > to: hud(c, 540, 1600, "¡OREJAS DE BURRO!", 92, YEL, u=seg(t, to, to + .3), rot=-4, st=8)
    return c.fin()

def e1(t, u, d, w, f):
    te = wt(w, "pueblo", .4); tn = wt(w, "oyes", d * .3); tc = wt(w, "crecen", d * .45); tl = wt(w, "Luis", d * .6); ta = wt(w, "audífonos", d * .9)
    c = C(WALL); c.cam(lerp(300, 620, ease(u)), 1000, 1.25, f=f); sala(c, t)
    x = lerp(150, 700, u)
    luis(c, x, G, 1.0, p=caminar(t, 1.6, 22), cara="feliz", mira=1, L=lerp(60, 150, seg(t, tc, d)), notas=1, t=t)
    hud(c, 540, 330, "EN ESTE PUEBLO", 92, u=seg(t, te, te + .3))
    hud(c, 540, 450, "SI NO OYES A MAMÁ", 70, YEL, u=seg(t, tn - .2, tn + .1))
    hud(c, 540, 545, "¡TE CRECEN OREJAS!", 70, YEL, u=seg(t, tc - .2, tc + .1))
    hud(c, 540, 1580, "NUNCA SE QUITA", 86, u=seg(t, tl, tl + .3), rot=-4)
    hud(c, 540, 1690, "LOS AUDÍFONOS", 86, "#ff006e", u=seg(t, ta - .4, ta - .1), rot=-4)
    return c.fin()

def e2(t, u, d, w, f):
    tv = wt(w, "volumen", .3); tc = wt(w, "chocaron", d * .6); tt = wt(w, "techo", d * .85)
    k = ease(seg(t, 0, tc))
    c = C(WALL); c.cam(470, lerp(900, 700, k), lerp(1.2, .95, k), shake=14 if tc < t < tc + .5 else 0, f=f)
    sala(c, t, techo=180)
    L = lerp(150, 760, k); db = ease(seg(t, tc, tc + .4))
    luis(c, 450, G, 1.0, p=pose(aR=(-150, -20), aL=(-150, 20)), cara="grita" if t > tc else "feliz", mira=1, L=L, dobla=db, notas=1 - db, t=t)
    volumen(c, 540, 1620, min(10, 4 + int(seg(t, 0, tc) * 7)), u=1)
    if t > tc: hud(c, 540, 1460, "¡TONK!", 110, YEL, u=seg(t, tc, tc + .25), rot=-6, st=8)
    return c.fin()

def e3(t, u, d, w, f):
    tl = wt(w, "loco", .4); tp = wt(w, "pueblo", d * .3); to = wt(w, "oyó", d * .55); tm = wt(w, "escucha", d * .85)
    c = C(WALL)
    if t < to - .1:
        c.cam(470, 760, .95, f=f); sala(c, t, techo=180)
        luis(c, 450, G, 1.0, p=pose(aR=(-60, -20), aL=(60, 20)), cara="miedo", mira=1, L=760, dobla=1, t=t)
        for k in range(5):
            ph = (t * 1.2 + k / 5) % 1; r = 80 + ph * 520
            c.arc(450, 640, r, 150, 210, (43, 33, 24, int(220 * (1 - ph))), 8); c.arc(450, 640, r, -30, 30, (43, 33, 24, int(220 * (1 - ph))), 8)
        if t > tp:
            for k, txt in enumerate(("¡tamales!", "guau guau", "¡ya llegó el gas!")):
                burbuja(c, (90, 840, 450)[k], (380, 470, 230)[k], txt, 36, u=seg(t, tp + k * .2, tp + k * .2 + .2))
        if t < tl + .9: hud(c, 540, 330, "¿LO MÁS LOCO?", 100, u=seg(t, 0, .3), st=8)
    else:
        c.cam(lerp(160, 120, u), 1020, lerp(1.4, 1.65, ease(seg(t, to, d))), f=f); cocina(c, t)
        mama(c, 120, G, p=pose(aR=(-60, -40), aL=(-70, -30), lean=-6), cara="llora", mira=1)
        burbuja(c, c.cx, 700, "ya ni me escucha…", 42, tail=(-10, 100), u=seg(t, to, to + .3))
    return c.fin()

def e4(t, u, d, w, f):
    ts = wt(w, "Suscríbete", .1); ta = wt(w, "aventó", d * .35); tc = wt(w, "corrió", d * .55); tq = wt(w, "decías", d * .8)
    c = C(WALL)
    if t < tc:
        c.cam(470, lerp(760, 900, ease(seg(t, ta, tc))), lerp(.95, 1.15, ease(seg(t, ta, tc))), f=f); sala(c, t, techo=180)
        thr = seg(t, ta - .2, ta + .2)
        luis(c, 450, G, 1.0, p=pose(aR=(-lerp(60, 170, thr), -20), aL=(60, 20)), cara="grita", mira=1, L=760, dobla=1, audif=t < ta, t=t)
        if t > ta:
            k = seg(t, ta, tc + .3); ax, ay = lerp(450, 1100, k), lerp(560, 300, k) + 900 * (k - .3) ** 2
            c.arc(ax, ay, 40, 185, 355, "#212121", 12); c.rect(ax - 60, ay - 20, ax - 30, ay + 25, fill="#ff006e", out=INK, wd=4, r=8); c.rect(ax + 30, ay - 20, ax + 60, ay + 25, fill="#ff006e", out=INK, wd=4, r=8)
        if t < ta + .4:
            hud(c, 540, 380, "SUSCRÍBETE", 100, "#ffffff", u=seg(t, 0, .3), st=8)
            hud(c, 540, 500, "SI TÚ TAMBIÉN 🎧" if False else "SI TÚ TAMBIÉN", 70, YEL, u=seg(t, .15, .45))
    else:
        k = seg(t, tc, d)
        c.cam(lerp(500, 260, ease(k)), 980, 1.2, f=f); cocina(c, t)
        mama(c, 130, G, p=pose(aR=(-60, -40), aL=(-70, -30)), cara="llora" if t < tq else "miedo", mira=1)
        luis(c, lerp(800, 400, ease(k)), G, 1.0, p=caminar(t, 3, 34) if k < .8 else pose(), cara="triste", mira=-1, L=620, dobla=.6, audif=False, t=t)
        if t > tq - .3: burbuja(c, c.cx + 60, 600, "¿qué decías, ma?", 44, tail=(30, 100), u=seg(t, tq - .3, tq))
    return c.fin()

def e5(t, u, d, w, f):
    te = wt(w, "encogieron", d * .25); tp = wt(w, "perro", d * .85)
    c = C("#fff3cd")
    k = ease(seg(t, te - .3, te + .9))
    if t < tp - .5:
        c.cam(200, lerp(860, 1000, k), lerp(1.1, 1.3, k), f=f); cocina(c, t)
        mama(c, 60, G, p=pose(aR=(100, 30), aL=(110, 20)), cara="feliz", mira=1)
        luis(c, 230, G, 1.0, p=pose(aL=(-100, -40), aR=(-110, -30)), cara="feliz", mira=-1, L=lerp(620, 0, k), dobla=.6 * (1 - k), audif=False, t=t)
        for j in range(4):
            ph = (t * .6 + j / 4) % 1; c.text(140 + math.sin(j * 2 + t) * 90, 760 - ph * 200, "♥", 42, (229, 57, 53, int(255 * (1 - ph))))
    else:
        kk = ease(seg(t, tp - .5, tp + .6))
        c.cam(560, lerp(1150, 1050, kk), lerp(1.8, 1.4, kk), shake=8 if tp < t < tp + .4 else 0, f=f); sala(c, t)
        perro(c, 560, G, 1.2, L=lerp(0, 260, ease(seg(t, tp, tp + .7))), audif=True, t=t)
        for j in range(3):
            ph = (t * .8 + j / 3) % 1; c.text(560 + (j - 1) * 90, 960 - ph * 240, "♪", 60, (255, 0, 110, int(255 * (1 - ph))))
        hud(c, 540, 1600, "¡AHORA EL PERRO!", 96, YEL, u=seg(t, tp, tp + .3), rot=-4, st=8)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("orejas", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("orejas", ESC, POST)
