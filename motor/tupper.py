import sys, math, random
from dosd import *
INK, YEL = "#2b2118", "#ffd600"
LICHA, VEC = "#2a9d8f", "#f77f00"
TAPAS = ("#e63946", "#4361ee", "#ffbe0b", "#8338ec", "#06d6a0", "#ff006e", "#3a86ff", "#fb5607")
G = 1300
POST = None

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def tapa(c, x, y, s=1.0, col="#e63946", rot=0.0, etiqueta=None):
    dx = math.sin(rot) * 12 * s
    c.poly([(x - 64 * s - dx, y + 10 * s), (x + 64 * s - dx, y + 10 * s), (x + 58 * s + dx, y - 12 * s), (x - 58 * s + dx, y - 12 * s)], fill=col, out=INK, wd=4 * s)
    c.rect(x - 22 * s + dx, y - 20 * s, x + 22 * s + dx, y - 10 * s, fill=col, out=INK, wd=3 * s, r=4 * s)
    if etiqueta: c.text(x, y, etiqueta, 18 * s, "#fff", stroke=2, sc=INK)

def torre(c, x, top, n, t=0.0, s=1.0, wob=1.0, seed=0, nuevo=0.0):
    """n tapas apiladas encima de la cabeza; la última aparece con 'nuevo' (0..1)"""
    for k in range(int(n)):
        sw = math.sin(t * 5 + k * .5) * k * 1.6 * wob * s
        y = top - 6 * s - k * 24 * s
        if k == int(n) - 1 and nuevo < 1: y -= (1 - ease(nuevo)) * 300 * s
        tapa(c, x + sw, y, s, TAPAS[(k + seed) % 8], rot=sw * .02)
    return top - 6 * s - int(n) * 24 * s

def tupper(c, x, y, s=1.0, col="#e63946", tapado=False, etiqueta=None):
    c.poly([(x - 60 * s, y - 70 * s), (x + 60 * s, y - 70 * s), (x + 50 * s, y), (x - 50 * s, y)], fill=(230, 240, 250, 220), out=INK, wd=4 * s)
    c.ell(x, y - 30 * s, 36 * s, 18 * s, fill="#bc6c25")
    if tapado: tapa(c, x, y - 76 * s, s * .95, col)
    if etiqueta:
        c.rect(x - 44 * s, y - 50 * s, x + 44 * s, y - 20 * s, fill="#fff", out=INK, wd=2 * s, r=3 * s); c.text(x, y - 35 * s, etiqueta, 20 * s, INK)

def licha(c, x, y, s=1.05, p=None, cara="neutral", mira=1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]; c.poly([(nx - 40 * s, ny + 12 * s), (nx + 40 * s, ny + 12 * s), (nx + 66 * s, ny + 160 * s), (nx - 66 * s, ny + 160 * s)], fill=LICHA, out=INK, wd=5)
    for k in range(3): c.circ(nx + (k - 1) * 30 * s, ny + 90 * s, 8 * s, fill="#fff")
    return q

def vecina(c, x, y, s=1.05, p=None, cara="enojo", mira=-1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("pelo",))
    nx, ny = q["neck"]; c.rect(nx - 42 * s, ny + 12 * s, nx + 42 * s, ny + 150 * s, fill=VEC, out=INK, wd=5, r=12 * s)
    c.rect(nx - 30 * s, ny + 70 * s, nx + 30 * s, ny + 140 * s, fill="#fff", out=INK, wd=3, r=6 * s)  # mandil
    return q

def top_de(q): return q["head"][1] - q["hr"]

def cocina(c, t):
    c.rect(-1400, -900, 2800, G, fill="#ffe8d6"); c.rect(-1400, 420, 2800, 600, fill="#cce3de")
    for k in range(-8, 16): c.line([(k * 110, 420), (k * 110, 600)], "#a4c3b2", 4)
    c.rect(700, 650, 1000, 900, fill="#bde0fe", out=INK, wd=6); c.line([(850, 650), (850, 900)], INK, 5)
    c.rect(-1400, G, 2800, 3000, fill="#b08968"); c.line([(-1400, G), (2800, G)], INK, 7)

def e0(t, u, d, w, f):
    tt = wt(w, "tupper", .6); tp = wt(w, "pegó", d * .7); tc = wt(w, "cabeza", d * .85)
    n = 1 + min(11, int(t * 5.5))
    c = C("#ffe8d6"); c.cam(540, lerp(980, 760, ease(seg(t, 0, d))), lerp(1.9, 1.35, ease(seg(t, 0, d))), shake=10 if (t * 5.5) % 1 < .25 else 2, f=f)
    cocina(c, t)
    q = licha(c, 540, G, 1.1, p=pose(aL=(150, 20), aR=(-150, -20), lean=math.sin(t * 6) * 10), cara="grita", mira=0)
    torre(c, q["head"][0], top_de(q), n, t, 1.1, nuevo=(t * 5.5) % 1)
    hud(c, 540, 260, "¡NO DEVOLVIÓ", 96, u=seg(t, .05, .35), st=9)
    hud(c, 540, 380, "UN TUPPER!", 96, YEL, u=seg(t, tt - .2, tt + .1), st=9)
    if t > tp: hud(c, 540, 1650, "¡LA TAPA SE LE PEGÓ!", 80, YEL, u=seg(t, tp, tp + .3), rot=-4, st=8)
    return c.fin()

def e1(t, u, d, w, f):
    te = wt(w, "pueblo", .3); td = wt(w, "devuelves", d * .25); tg = wt(w, "pega", d * .5); tl = wt(w, "Licha", d * .65)
    c = C("#ffe8d6"); c.cam(lerp(500, 470, u), lerp(1000, 960, u), lerp(1.7, 1.85, u), f=f); cocina(c, t)
    # la vecina entrega un tupper por la ventana al inicio
    q = licha(c, 430, G, 1.05, p=pose(aR=(-60, -40), aL=(30, 10)), cara="feliz" if t < tl else "grita", mira=1)
    hx, hy = q["hand_r"]; tupper(c, hx + 40, hy + 40, .9, "#4361ee", etiqueta="TERE")
    if t > tg:
        k = seg(t, tg - .2, tg + .2); tx = lerp(hx + 40, q["head"][0], ease(k)); ty = lerp(hy - 40, top_de(q) - 6, ease(k)) - 160 * math.sin(k * math.pi)
        tapa(c, tx, ty, 1.05, "#4361ee", rot=k * 6)
        if k >= 1:
            for j in range(6): a = j * math.pi / 3 + t * 2; c.line([(q["head"][0] + 90 * math.cos(a), top_de(q) + 60 * math.sin(a)), (q["head"][0] + 120 * math.cos(a), top_de(q) + 80 * math.sin(a))], YEL, 6)
    else: tupper(c, hx + 40, hy + 40, .9, "#4361ee", tapado=True, etiqueta="TERE")
    hud(c, 540, 290, "EN ESTE PUEBLO", 90, u=seg(t, te, te + .3))
    hud(c, 540, 400, "SI NO DEVUELVES UN TUPPER", 56, YEL, u=seg(t, td - .2, td + .1))
    hud(c, 540, 490, "¡SU TAPA SE TE PEGA!", 70, YEL, u=seg(t, tg - .3, tg))
    if t > tl: hud(c, 540, 1620, "Y LICHA NUNCA DEVUELVE UNO", 60, u=seg(t, tl, tl + .3), rot=-4, st=8)
    return c.fin()

def e2(t, u, d, w, f):
    tc = wt(w, "cuarenta", .3); tt = wt(w, "torre", d * .8)
    n = 1 + int(min(1, t / max(.1, tt)) * 27)
    c = C("#e9edc9"); c.cam(lerp(560, 600, u), lerp(1000, 640, ease(seg(t, tt * .6, tt + .3))), lerp(1.35, 0.95, ease(seg(t, tt * .5, tt + .3))), shake=4, f=f)
    c.rect(-1400, -1400, 2800, G, fill="#e9edc9"); c.rect(-1400, G, 2800, 3000, fill="#a98467"); c.line([(-1400, G), (2800, G)], INK, 7)
    # clóset abierto repleto de tuppers
    c.rect(640, 560, 1100, G, fill="#7f5539", out=INK, wd=7); c.rect(670, 590, 1070, G - 20, fill="#3d2b1f")
    for r in range(5):
        c.line([(670, 700 + r * 130), (1070, 700 + r * 130)], "#b08968", 8)
        for k in range(4):
            if r * 4 + k < n * 1.5: tupper(c, 720 + k * 100, 700 + r * 130, .65, TAPAS[(r + k) % 8])
    q = licha(c, 400, G, 1.05, p=pose(aR=(-100, -20 + 30 * math.sin(t * 9)), aL=(-60, -20), lean=math.sin(t * 3) * 14), cara="feliz" if t < tt else "miedo", mira=1)
    torre(c, q["head"][0], top_de(q), n, t, 1.05, wob=1.4, nuevo=(t * 7) % 1)
    cnt = min(40, int(n * 40 / 28))
    hud(c, 540, 280 if c.z > 1.1 else 330, f"TUPPERS ESCONDIDOS: {cnt}", 56, YEL, u=seg(t, .1, .4), st=7)
    if t > tt: hud(c, 540, 1650, "¡UNA TORRE DE TAPAS!", 80, YEL, u=seg(t, tt, tt + .3), rot=-4, st=8)
    return c.fin()

def puerta(c, abre=0.0):
    c.rect(-1400, -1400, 2800, G, fill="#f1dca7"); c.rect(560, 380, 1060, G, fill="#3d2b1f", out=INK, wd=7)
    if abre < 1: c.rect(560, 380, lerp(1060, 580, abre), G, fill="#9c6644", out=INK, wd=7)
    c.rect(-1400, G, 2800, 3000, fill="#a98467"); c.line([(-1400, G), (2800, G)], INK, 7)

def e3(t, u, d, w, f):
    tl = wt(w, "loco", .4); tv = wt(w, "vecina", d * .35); tc = wt(w, "cobrar", d * .55); tp = wt(w, "propia", d * .75)
    if t < tl + .5:
        c = C("#ffd166"); c.cam(540, 960, 1.0 + .12 * u, f=f); c.rect(-200, -200, 1400, 2200, fill="#ffd166")
        for k in range(16):
            a = k * math.pi / 8 + t; c.poly([(540, 960), (540 + 1600 * math.cos(a), 960 + 1600 * math.sin(a)), (540 + 1600 * math.cos(a + .2), 960 + 1600 * math.sin(a + .2))], fill="#ffb703")
        hud(c, 540, 900, "¿LO MÁS LOCO?", 110, u=seg(t, 0, .3), st=9)
        return c.fin()
    k = ease(seg(t, tl + .5, tl + 1.2))
    c = C("#f1dca7"); c.cam(lerp(560, 700, ease(seg(t, tp - .3, tp + .3))), lerp(900, 760, ease(seg(t, tp - .3, tp + .3))), lerp(1.2, 1.0, ease(seg(t, tp - .3, tp + .3))), shake=8 if tc < t < tc + .4 else 1, f=f)
    puerta(c, abre=k)
    if t < tc + .2:
        for j in range(3): c.text(920 + j * 50, 620 - j * 30, "¡TOC!", 44, "#fff", stroke=5, sc=INK, rot=10)
    q = licha(c, 300, G, 1.0, p=pose(aL=(150, 20), aR=(-150, -20)), cara="miedo", mira=1)
    torre(c, q["head"][0], top_de(q), 27, t, 1.0)
    if k > .5:
        v = vecina(c, 820, G, 1.05, p=pose(aR=(-150, -20), aL=(40, 10)), cara="enojo", mira=-1)
        torre(c, v["head"][0], top_de(v), 22 if t > tp else 4, t, 1.0, seed=3, nuevo=seg(t, tp, tp + .5) if t > tp else 1)
        burbuja(c, 680, 440 if t < tp else 280, "¡mis tuppers, Licha!", 40, u=seg(t, tc - .2, tc + .1))
    if t > tp: hud(c, 540, 1650, "¡TAMBIÉN TRAE TORRE!", 80, YEL, u=seg(t, tp, tp + .3), rot=-4, st=8)
    return c.fin()

def e4(t, u, d, w, f):
    ta = wt(w, "ajenos", d * .35); tv = wt(w, "vecina", d * .6); tl = wt(w, "Licha", d * .85)
    c = C("#f1dca7"); c.cam(lerp(560, 580, u), 1020, 1.3, shake=10 if tl < t < tl + .4 else 1, f=f); puerta(c, 1)
    q = licha(c, 300, G, 1.0, p=pose(aL=(40, 10), aR=(-60, -40)), cara="grita" if t > tl else "enojo", mira=1)
    torre(c, q["head"][0], top_de(q), 27, t, 1.0)
    v = vecina(c, 820, G, 1.05, p=pose(aR=(-100, -20), aL=(100, 20)), cara="miedo" if t > tl else "enojo", mira=-1)
    torre(c, v["head"][0], top_de(v), 22, t, 1.0, seed=3)
    if t > tv:  # la vecina abre su bolsa: tuppers con el nombre de Licha
        k = ease(seg(t, tv, tv + .5))
        for j in range(3): tupper(c, lerp(760, 440 + j * 150, k), lerp(1150, 1060 - (j % 2) * 50, k), 1.3, TAPAS[j + 2], etiqueta="LICHA")
    if t < tv:
        hud(c, 540, 300, "SUSCRÍBETE", 100, u=seg(t, 0, .3), st=8); hud(c, 540, 410, "SI TIENES TUPPERS AJENOS", 52, YEL, u=seg(t, ta - .3, ta))
    if t > tl: hud(c, 540, 1650, "¡ERAN DE LICHA!", 96, YEL, u=seg(t, tl, tl + .3), rot=-4, st=8)
    return c.fin()

def e5(t, u, d, w, f):
    tc = wt(w, "cambiaron", .3); tv = wt(w, "volaron", d * .35); tm = wt(w, "menos", d * .5); ts = wt(w, "suegra", d * .8)
    c = C("#f1dca7"); z = lerp(1.0, 1.55, ease(seg(t, tm, tm + .6))); c.cam(lerp(560, 330, ease(seg(t, tm, tm + .6))), lerp(900, 800, ease(seg(t, tm, tm + .6))), z, f=f); puerta(c, 1)
    q = licha(c, 330, G, 1.0, p=pose(aL=(150, 20), aR=(-150, -20)) if t > tv else pose(aR=(-90, 0)), cara="feliz" if t < ts else "grita", mira=1)
    v = vecina(c, 820, G, 1.05, p=pose(aR=(-150, -20), aL=(150, 20)) if t > tv else pose(aR=(-90, 0)), cara="feliz", mira=-1)
    if t < tv:
        k = ease(seg(t, tc, tv))  # intercambio de tuppers
        tupper(c, lerp(420, 730, k), 1060 - 120 * math.sin(k * math.pi), .9, "#4361ee", etiqueta="TERE")
        tupper(c, lerp(730, 420, k), 1060 - 160 * math.sin(k * math.pi), .9, "#ffbe0b", etiqueta="LICHA")
        torre(c, q["head"][0], top_de(q), 27, t, 1.0); torre(c, v["head"][0], top_de(v), 22, t, 1.0, seed=3)
    else:
        k = seg(t, tv, tv + 1.1)
        for who, n, sd in (((q, 27, 0), (v, 22, 3)) if k < 1 else ()):
            for j in range(n):
                r = random.Random(j * 13 + sd); a = r.uniform(-2.6, -.5); sp = r.uniform(500, 1100)
                x = who["head"][0] + math.cos(a) * sp * k; y = top_de(who) - j * 24 + math.sin(a) * sp * k + 2600 * k * k
                tapa(c, x, y, 1.0, TAPAS[(j + sd) % 8], rot=k * r.uniform(-8, 8))
        if t > tm:  # la única que queda
            gl = .5 + .5 * math.sin(t * 6); c.circ(q["head"][0], top_de(q) - 10, 90, fill=(157, 78, 221, int(60 + 50 * gl)))
            tapa(c, q["head"][0], top_de(q) - 8, 1.15, "#9d4edd", etiqueta="SUEGRA")
        if t > ts - .6: burbuja(c, 420, 470, "esa es de tu suegra, mija", 30, tail=(-60, 110), u=seg(t, ts - .6, ts - .3))
        if t > ts: hud(c, 540, 1660, "¡DESDE 1998!", 100, YEL, u=seg(t, ts, ts + .3), rot=-4, st=8)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("tupper", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("tupper", ESC, POST)
