import sys, math, random
from dosd import *
INK, PAPEL, SEPIA, VERDE, ROJO, YEL, ROSA = "#2b2118", "#f3e6c8", "#d9c39a", "#2e7d32", "#c62828", "#ffd166", "#ff80ab"
SA = "#1d2a55"
G = 1320
POST = post_papel

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def fondo(c, col=PAPEL):
    c.rect(-1400, -800, 2600, G, fill=col); c.rect(-1400, G, 2600, 2800, fill=SEPIA); c.line([(-1400, G), (2600, G)], INK, 7)

def santa(c, x, y, s=1.15, p=None, cara="neutral", mira=1, viejo=False):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("bicornio", "bigote", "muleta") if not viejo else ("bigote", "muleta"))
    nx, ny = q["neck"]; c.rect(nx - 42 * s, ny + 12 * s, nx + 42 * s, ny + 125 * s, fill=SA if not viejo else "#6d6d6d", out=INK, wd=5, r=10 * s)
    if not viejo:
        for d in (-1, 1): c.rect(nx + d * 46 * s - 16 * s, ny + 6 * s, nx + d * 46 * s + 16 * s, ny + 22 * s, fill=YEL, out=INK, wd=3)
        c.circ(nx + 18 * s, ny + 60 * s, 9 * s, fill=YEL, out=INK, wd=2)
    return q

def inventor(c, x, y, s=1.1, p=None, cara="neutral", mira=-1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("pelo",))
    nx, ny = q["neck"]; c.poly([(nx - 40 * s, ny + 12 * s), (nx + 40 * s, ny + 12 * s), (nx + 58 * s, ny + 175 * s), (nx - 58 * s, ny + 175 * s)], fill="#fafafa", out=INK, wd=5)
    return q

def mapa(c, x, y, s, k):
    """mapa de México simplificado; k 0..1 lo parte y el norte se va"""
    N = [(-260, -200), (260, -220), (300, -40), (-300, -40)]
    S = [(-300, -40), (300, -40), (240, 60), (120, 120), (160, 200), (60, 230), (-40, 150), (-140, 60), (-260, 20)]
    dx, dy, rot = 380 * ease(k), -260 * ease(k), 0
    c.poly([(x + (px + dx) * s, y + (py + dy) * s) for px, py in N], fill="#cfa86e" if k > 0 else "#a5d6a7", out=INK, wd=6)
    c.poly([(x + px * s, y + py * s) for px, py in S], fill="#a5d6a7", out=INK, wd=6)
    c.text(x, y + 60 * s, "MÉXICO", 40 * s, INK)
    if k > .2: c.text(x + (dx) * s, y + (dy - 120) * s, "¡PERDIDO!", 38 * s, ROJO)

def globo(c, x, y, r):
    if r <= 2: return
    c.circ(x, y, r, fill=ROSA, out=INK, wd=5); c.ell(x - r * .35, y - r * .35, r * .22, r * .12, fill="#ffffff")

def arbol(c, x, y, s=1.0, t=0, cortes=1.0):
    c.rect(x - 50 * s, y - 520 * s, x + 50 * s, y, fill="#6d4c41", out=INK, wd=6)
    for k in range(6):
        r = random.Random(k); c.circ(x + r.uniform(-200, 200) * s, y - 560 * s + r.uniform(-120, 80) * s, r.uniform(90, 140) * s, fill="#388e3c", out=INK, wd=5)
    for k in range(int(cortes * 5)):
        yy = y - 120 * s - k * 70 * s; c.line([(x - 40 * s, yy), (x + 40 * s, yy - 40 * s)], "#3e2723", 6)
    ph = (t * .7) % 1; c.ell(x + 30 * s, y - 100 * s + ph * 80 * s, 10 * s, 14 * s, fill="#fff3e0", out=INK, wd=2)
    c.rect(x - 10 * s, y - 50 * s, x + 80 * s, y, fill="#8d6e63", out=INK, wd=4)

def selva(c, t):
    fondo(c, "#c8e6c9")
    for k in range(8):
        r = random.Random(k + 9); x = r.uniform(-1300, 2400)
        c.rect(x - 30, 500, x + 30, G, fill="#5d4037"); c.circ(x, 480, r.uniform(160, 240), fill="#66bb6a", out=INK, wd=4)

def ciudad(c, t):
    fondo(c, "#cfd8dc")
    for k in range(-8, 16):
        r = random.Random(k); h = r.uniform(400, 900); x = k * 150
        c.rect(x, G - h, x + 140, G, fill=("#90a4ae", "#78909c", "#b0bec5")[k % 3], out=INK, wd=5)
        for j in range(int(h // 110)):
            c.rect(x + 25, G - h + 30 + j * 110, x + 60, G - h + 75 + j * 110, fill="#fff59d" if (j + k) % 3 else "#546e7a")
            c.rect(x + 80, G - h + 30 + j * 110, x + 115, G - h + 75 + j * 110, fill="#fff59d" if (j + k) % 2 else "#546e7a")

def e0(t, u, d, w, f):
    tp = wt(w, "perdió", d * .15); tc = wt(w, "chicle", d * .55); tr = wt(w, "rico", d * .9)
    c = C(PAPEL)
    if t < tc - .2:
        c.cam(540, 900, lerp(1.25, 1.1, u), shake=8 if tp < t < tp + .5 else 0, f=f); fondo(c)
        mapa(c, 620, 700, 1.0, seg(t, tp, tp + .9))
        santa(c, 260, G, p=pose(aR=(-140, -20)), cara="miedo" if t > tp else "neutral", mira=1)
        hud(c, 540, 300, "PERDIÓ MEDIO MÉXICO", 62, YEL, u=seg(t, tp - .2, tp + .1), st=8)
    else:
        k = seg(t, tc - .2, tr - .2)
        c.cam(540, 960, 1.2, shake=14 if t > tr - .2 and t < tr + .3 else 0, f=f); fondo(c)
        q = santa(c, 420, G, p=pose(aR=(-60, -40), aL=(30, 10)), cara="feliz", mira=1)
        hx, hy = q["head"]
        if t < tr - .2: globo(c, hx + 70, hy + 30, lerp(10, 300, ease(k)))
        else:
            for j in range(10):
                a = j * 36; rr = 120 + 400 * seg(t, tr - .2, tr + .3); c.ell(hx + 70 + math.cos(math.radians(a)) * rr, hy + 30 + math.sin(math.radians(a)) * rr, 30, 20, fill=ROSA, out=INK, wd=3)
            hud(c, 540, 1600, "¡Y NO SE HIZO RICO!", 64, YEL, u=seg(t, tr - .2, tr + .1), rot=-4, st=8)
        hud(c, 540, 300, "TAMBIÉN NOS DIO", 64, u=seg(t, tc - .2, tc + .1), st=8)
        hud(c, 540, 400, "EL CHICLE", 110, ROSA, u=seg(t, tc, tc + .3), st=9)
    return c.fin()

def e1(t, u, d, w, f):
    tp = wt(w, "poder", d * .3); tn = wt(w, "York", d * .65); td = wt(w, "dinero", d * .9)
    c = C(PAPEL); c.cam(lerp(440, 520, u), lerp(1000, 1060, u), lerp(1.25, 1.45, ease(u)), f=f); ciudad(c, t)
    q = santa(c, 480, G, p=pose(aL=(-30, 0), aR=(30, 0)) if t < td else pose(aL=(80, 40), aR=(-80, -40)), cara="triste" if t > tn else "feliz", mira=1)
    if t > td:
        for dd in (-1, 1):
            hx, hy = q["hand_l"] if dd < 0 else q["hand_r"]; c.rect(hx - 22, hy - 10, hx + 22, hy + 30, fill="#fafafa", out=INK, wd=3)
        c.text(c.cx, 820, "🪰" if False else "· · ·", 40, INK)
    if t < tn: burbuja(c, 480, 700, "¡volveré a mandar!", 40, tail=(0, 110), u=seg(t, .1, .4))
    hud(c, 540, 330, "SANTA ANNA", 100, YEL, u=seg(t, 0, .3), st=8)
    hud(c, 540, 1560, "EXILIADO EN", 80, u=seg(t, tn - .5, tn - .2), rot=-3)
    hud(c, 540, 1670, "NUEVA YORK", 90, YEL, u=seg(t, tn - .3, tn), rot=-3)
    if t > td: hud(c, 540, 450, "Y SIN DINERO", 80, ROJO, u=seg(t, td - .2, td + .1))
    return c.fin()

def e2(t, u, d, w, f):
    tr = wt(w, "resina", d * .2); ta = wt(w, "árbol", d * .4); tm = wt(w, "masca", d * .75)
    c = C(PAPEL); c.cam(lerp(500, 560, u), lerp(980, 1020, u), lerp(1.2, 1.45, ease(u)), f=f); selva(c, t)
    arbol(c, 360, G, 1.0, t, seg(t, 0, ta))
    if t > tm - .3:
        q = palito(c, 760, G, 1.05, INK, wd=11, p=pose(aR=(-60, -40)), cara="feliz", mira=-1, acc=("pelo",))
        nx, ny = q["neck"]; c.rect(nx - 38, ny + 12, nx + 38, ny + 120, fill="#ffffff", out=INK, wd=5, r=8)
        hx, hy = q["head"]; jaw = 6 * abs(math.sin(t * 9)); c.ell(hx - 30, hy + 20 + jaw, 12, 8, fill=ROSA)
    hud(c, 540, 330, "CHICLE =", 90, u=seg(t, 0, .3), st=8)
    hud(c, 540, 450, "RESINA DE UN ÁRBOL", 64, YEL, u=seg(t, tr - .2, tr + .1))
    if t > tm: hud(c, 540, 1600, "¡SE MASCA HACE SIGLOS!", 62, ROSA, u=seg(t, tm - .2, tm + .1), rot=-4)
    return c.fin()

def e3(t, u, d, w, f):
    th = wt(w, "hule", d * .3); tr = wt(w, "rico", d * .6); tm = wt(w, "mandar", d * .9)
    c = C(PAPEL); c.cam(540, lerp(960, 1000, u), lerp(1.1, 1.2, u), f=f); fondo(c)
    c.rect(130, 420, 950, 1000, fill="#33473b", out="#8d6e63", wd=16)
    pasos = [("CHICLE", ROSA, .1), ("HULE", "#ffffff", th), ("$$$", YEL, tr), ("PODER", "#ff8a80", tm)]
    for k, (tx, col, tt) in enumerate(pasos):
        x, y = 300 + (k % 2) * 480, 540 + (k // 2) * 300
        if t > tt - .3:
            c.text(x, y, tx, 70 * pop(seg(t, tt - .3, tt)), col)
            if k: 
                px, py = 300 + ((k - 1) % 2) * 480, 540 + ((k - 1) // 2) * 300
                c.line([(lerp(px, x, .3), lerp(py, y, .3) + 10), (lerp(px, x, .7), lerp(py, y, .7) + 10)], "#ffffff", 7)
    santa(c, 220, G, p=pose(aR=(-150, -10)), cara="feliz", mira=1)
    hud(c, 540, 300, "SU PLAN", 100, YEL, u=seg(t, 0, .3), st=8)
    return c.fin()

def e4(t, u, d, w, f):
    tl = wt(w, "loco", .5); tn = wt(w, "servía", d * .35); ti = wt(w, "inventor", d * .7); tm = wt(w, "meses", d * .9)
    c = C(PAPEL)
    if t < tl + .7:
        c.cam(540, 960, lerp(1.0, 1.15, u), f=f); fondo(c, "#2b2118")
        c.text(540, 900, "¿PERO SABES", 90 * pop(seg(t, 0, .3)) + 1, "#ffffff", stroke=6, sc=INK)
        c.text(540, 1030, "QUÉ ES LO MÁS LOCO?", 74 * pop(seg(t, .2, .5)) + 1, YEL, stroke=6, sc=INK)
        return c.fin()
    c.cam(lerp(560, 520, u), 1020, lerp(1.35, 1.5, ease(u)), shake=6 if tn < t < tn + .4 else 0, f=f); fondo(c)
    c.rect(140, 1080, 940, 1110, fill="#8d6e63", out=INK, wd=5)
    st = 1 + .4 * abs(math.sin(t * 3)); rot = t * 90
    cx, cy = 560, 980
    if t < tn:
        for a in range(0, 360, 45): c.line([(cx, cy), (cx + math.cos(math.radians(a + rot)) * 80, cy + math.sin(math.radians(a + rot)) * 80)], INK, 6)
        c.circ(cx, cy, 90, out="#5d4037", wd=24)
    else:
        c.ell(cx, cy + 60, 150, 30, fill="#d7a9c0", out=INK, wd=5); c.line([(cx - 120, cy + 50), (cx - 160, cy - 40)], "#d7a9c0", 14)
        hud(c, 540, 1560, "¡NO SERVÍA", 90, ROJO, u=seg(t, tn, tn + .3), rot=-4, st=8)
        hud(c, 540, 1670, "COMO HULE!", 90, u=seg(t, tn + .1, tn + .4), rot=-4, st=8)
    inventor(c, 820, G, p=pose(aR=(-120, -40), aL=(-80, -30)), cara="enojo" if t > tn else "neutral", mira=-1)
    if t > ti:
        for k in range(int(seg(t, ti, d) * 8)):
            r = random.Random(k); ph = seg(t, ti + k * .15, ti + k * .15 + 1)
            c.rect(lerp(860, 1100, ph) + r.uniform(-30, 30) - 40, lerp(560, 300, ph) - 50, lerp(860, 1100, ph) + 40, lerp(560, 300, ph) + 50, fill="#fffde7", out=INK, wd=3)
        hud(c, 540, 330, "MESES Y MESES…", 66, u=seg(t, tm - .3, tm))
    return c.fin()

def e5(t, u, d, w, f):
    ti = wt(w, "idea", d * .2); tg = wt(w, "goma", d * .45); te = wt(w, "éxito", d * .7)
    c = C(PAPEL)
    if t < te - .3:
        c.cam(lerp(620, 600, u), 1000, lerp(1.45, 1.6, ease(u)), f=f); fondo(c)
        q = inventor(c, 620, G, p=pose(aR=(-160, -10)), cara="feliz" if t > ti else "neutral", mira=-1)
        hx, hy = q["head"]
        if t > ti:
            k = seg(t, ti, ti + .3); c.glow(hx, hy - 150, 90, (255, 230, 120), int(200 * k)); c.circ(hx, hy - 150, 40 * pop(k), fill=YEL, out=INK, wd=5)
        if t > tg - .2:
            for j in range(3):
                c.rect(300 + j * 60 - 50, 1180 - j * 90, 300 + j * 60 + 50, 1250 - j * 90, fill=ROSA, out=INK, wd=4, r=6)
            hud(c, 540, 1600, "GOMA DE MASCAR", 72, ROSA, u=seg(t, tg - .2, tg + .1), rot=-4, st=8)
    else:
        c.cam(540, 960, lerp(1.0, 1.1, seg(t, te, d)), f=f); fondo(c, "#bbdefb")
        c.circ(540, 900, 300, fill="#64b5f6", out=INK, wd=7)
        for k in range(5): c.ell(540 + math.cos(k * 1.3 + t) * 180, 900 + math.sin(k * 2.1) * 180, 90, 50, fill="#81c784", out=INK, wd=4)
        for k in range(7):
            a = k / 7 * math.tau + t; globo(c, 540 + math.cos(a) * 380, 900 + math.sin(a) * 380, 40 + 30 * pop(seg(t, te + k * .1, te + k * .1 + .4)))
        hud(c, 540, 1500, "ÉXITO MUNDIAL", 100, YEL, u=seg(t, te - .2, te + .1), rot=-4, st=8)
    return c.fin()

def e6(t, u, d, w, f):
    tn = wt(w, "nunca", d * .1); tp = wt(w, "poder", d * .35); tc = wt(w, "Comenta", d * .5)
    c = C(PAPEL); c.cam(lerp(400, 470, u), lerp(1060, 980, u), lerp(1.5, 1.25, ease(u)), f=f); fondo(c, "#d7ccc8")
    santa(c, 380, G, p=pose(lean=18, aL=(20, 20), aR=(-20, -10), tilt=20), cara="triste", mira=1, viejo=True)
    for k in range(3):
        ph = (t * .5 + k / 3) % 1; globo(c, 700 + k * 80, lerp(1200, 400, ph), 30 + k * 6)
    hud(c, 540, 330, "NUNCA VOLVIÓ", 90, u=seg(t, tn, tn + .3), st=8)
    hud(c, 540, 440, "AL PODER", 90, ROJO, u=seg(t, tp - .3, tp), st=8)
    if t > tc - .2:
        c.rect(c.cx - 420 / c.z, c.cy + (1480 - 960) / c.z, c.cx + 420 / c.z, c.cy + (1760 - 960) / c.z, fill="#e53935", out=INK, wd=6 / c.z, r=30 / c.z)
        hud(c, 540, 1560, "COMENTA", 96, u=seg(t, tc - .2, tc + .1), st=8)
        hud(c, 540, 1680, "¿LO SABÍAS?", 80, YEL, u=seg(t, tc, tc + .3), st=8)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("chicle", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("chicle", ESC, POST)
