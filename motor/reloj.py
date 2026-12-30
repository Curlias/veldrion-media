import sys, math, random
from dosd import *
INK, WALL, WALL2, FLOOR, YEL = "#2b2118", "#f6e7cb", "#e9c89b", "#9c6b43", "#ffd600"
CHE, PRI, TIA, MAM = "#c1121f", "#3a86ff", "#8338ec", "#ff8fab"
NOCHE = "#14213d"
G = 1300
POST = post_papel

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def sala(c, t):
    c.rect(-1400, -800, 2800, G, fill=WALL); c.rect(-1400, 900, 2800, G, fill=WALL2)
    c.line([(-1400, 900), (2800, 900)], INK, 5)
    c.rect(-1400, G, 2800, 3000, fill=FLOOR); c.line([(-1400, G), (2800, G)], INK, 7)
    for k in range(-6, 14):
        x = k * 160; c.line([(x, 160), (x + 80, 200 + 10 * math.sin(t * 2 + k)), (x + 160, 160)], "#e63946" if k % 2 else "#2a9d8f", 5)

def reloj(c, x, y, s=1.0, mins=53, t=0, campana=0.0):
    """reloj de péndulo de pared; mins = minutos de las 11 (60 = las 12)"""
    c.rect(x - 110 * s, y - 150 * s, x + 110 * s, y + 330 * s, fill="#7f4f24", out=INK, wd=7 * s, r=20 * s)
    c.circ(x, y - 30 * s, 90 * s, fill="#fffaf0", out=INK, wd=6 * s)
    for h in range(12):
        a = math.radians(h * 30); c.line([(x + 72 * s * math.sin(a), y - 30 * s - 72 * s * math.cos(a)), (x + 82 * s * math.sin(a), y - 30 * s - 82 * s * math.cos(a))], INK, 4 * s)
    am = math.radians(mins * 6); ah = math.radians((11 + mins / 60) * 30)
    c.line([(x, y - 30 * s), (x + 48 * s * math.sin(ah), y - 30 * s - 48 * s * math.cos(ah))], INK, 9 * s)
    c.line([(x, y - 30 * s), (x + 74 * s * math.sin(am), y - 30 * s - 74 * s * math.cos(am))], INK, 6 * s)
    c.circ(x, y - 30 * s, 8 * s, fill=INK)
    c.rect(x - 70 * s, y + 90 * s, x + 70 * s, y + 300 * s, fill="#5c3a1a", out=INK, wd=4 * s, r=10 * s)
    pa = math.radians(18 * math.sin(t * 3.2)); px, py = x + 170 * s * math.sin(pa), y + 100 * s + 170 * s * math.cos(pa)
    c.line([(x, y + 100 * s), (px, py)], "#c9a227", 5 * s); c.circ(px, py, 26 * s, fill="#ffc300", out=INK, wd=4 * s)
    if campana > 0:
        for k in range(3):
            c.arc(x, y - 30 * s, (110 + k * 40 + 60 * campana) * s, 200, 340, (43, 33, 24, int(200 * (1 - campana))), 6 * s)

def cel(c, sx, sy, hora, u=1.0, z=1.0):
    """celular grande en coordenadas de pantalla"""
    if u <= 0: return
    p = pop(u) * z; X = lambda v: c.cx + (sx - 540 + v * p) / c.z; Y = lambda v: c.cy + (sy - 960 + v * p) / c.z
    c.rect(X(-170), Y(-300), X(170), Y(300), fill="#1d1d1f", out=INK, wd=8 / c.z, r=40 * p / c.z)
    c.rect(X(-150), Y(-270), X(150), Y(270), fill="#3a0ca3", r=26 * p / c.z)
    c.text(X(0), Y(-60), hora, 110 * p / c.z, "#ffffff")
    c.text(X(0), Y(40), "31 dic", 44 * p / c.z, "#cdb4db")

def chema(c, x, y, s=1.05, p=None, cara="neutral", mira=1, rojo=0.0):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("bigote", "sombrero"))
    nx, ny = q["neck"]; c.rect(nx - 42 * s, ny + 12 * s, nx + 42 * s, ny + 118 * s, fill=CHE, out=INK, wd=5, r=12 * s)
    if rojo > 0:
        hx, hy = q["head"]; c.circ(hx, hy, q["hr"] * .95, fill=(230, 30, 30, int(140 * rojo)))
        for k in range(3):
            ph = (t_g[0] * 1.5 + k / 3) % 1; c.circ(hx + (k - 1) * 40 * s, hy - 70 * s - ph * 120 * s, (10 + ph * 18) * s, fill=(240, 240, 240, int(200 * (1 - ph))))
    return q
t_g = [0.0]

def gente(c, x, y, s, col, p=None, cara="feliz", mira=1, acc=("pelo",)):
    q = palito(c, x, y, s, INK, wd=10, p=p, cara=cara, mira=mira, acc=acc)
    nx, ny = q["neck"]; c.rect(nx - 36 * s, ny + 12 * s, nx + 36 * s, ny + 112 * s, fill=col, out=INK, wd=5, r=10 * s)
    return q

def uva(c, x, y, r=14):
    c.circ(x, y, r, fill="#6a994e", out=INK, wd=3)

def cuetes(c, t, t0, xs, y=200):
    for j, x in enumerate(xs):
        ph = (t - t0 - j * .25) % 1.2 / 1.2
        if t < t0 + j * .25: continue
        col = ("#ffbe0b", "#fb5607", "#ff006e", "#8338ec", "#3a86ff")[j % 5]
        for a in range(0, 360, 30):
            r = 30 + ph * 170; aa = math.radians(a)
            c.circ(x + r * math.cos(aa), y + r * math.sin(aa) + ph * 40, 10 * (1 - ph) + 2, fill=col)

def azotea(c, t, n_casas=5):
    c.rect(-1600, -900, 3600, 3000, fill=NOCHE)
    for k in range(40):
        r = random.Random(k); c.circ(r.uniform(-1600, 2400), r.uniform(-600, 700), 3, fill="#fff8e1")
    for k in range(-3, 6):
        x = k * 420; hh = 520 + (k * 53) % 140
        c.rect(x - 190, G - hh, x + 190, G + 600, fill=("#e76f51", "#2a9d8f", "#e9c46a", "#a8dadc")[k % 4], out=INK, wd=6)
        c.rect(x - 60, G - hh + 120, x + 60, G - hh + 240, fill="#ffe082", out=INK, wd=4)

def e0(t, u, d, w, f):
    t_g[0] = t; tf = wt(w, "feliz", .3); tm = wt(w, "faltaban", d * .6); ts = wt(w, "siete", d * .8)
    c = C(WALL)
    if t < tm - .1:
        k = ease(seg(t, 0, tf + .5))
        c.cam(lerp(420, 480, k), lerp(820, 900, k), lerp(1.7, 1.2, k), shake=10 if tf < t < tf + .5 else 2, f=f); sala(c, t)
        reloj(c, 300, 520, 1.0, mins=lerp(59.3, 60, seg(t, 0, tf)), t=t, campana=seg(t, tf, tf + 1) if t > tf else 0)
        chema(c, 620, G, p=pose(aR=(-170, -10), aL=(170, 10)), cara="grita", mira=-1)
        burbuja(c, 560, 640, "¡FELIZ AÑO!", 50, tail=(0, 100), u=seg(t, tf - .1, tf + .2))
        for k2 in range(6):
            r = random.Random(k2); ph = (t * .8 + k2 / 6) % 1
            x_ = 620 + r.uniform(-300, 300); c.rect(x_, 600 + ph * 700, x_ + 22, 622 + ph * 700, fill=("#ffbe0b", "#ff006e", "#3a86ff")[k2 % 3])
    else:
        c.cam(540, 960, 1.0, shake=6 if t < tm + .4 else 0, f=f); sala(c, t)
        c.rect(-1400, -800, 2800, 3000, fill=(20, 20, 40, 150))
        cel(c, 540, 900, "11:53", u=seg(t, tm - .1, tm + .2), z=1.2)
        hud(c, 540, 1560, "¡FALTABAN 7 MINUTOS!", 80, YEL, u=seg(t, ts - .2, ts + .1), rot=-4, st=8)
    return c.fin()

def e1(t, u, d, w, f):
    t_g[0] = t; ta = wt(w, "acepta", d * .3); tr = wt(w, "reloj", d * .6); tf = wt(w, "falla", d * .9)
    c = C(WALL); c.cam(lerp(560, 420, ease(u)), lerp(900, 820, ease(u)), lerp(1.15, 1.4, ease(u)), f=f); sala(c, t)
    reloj(c, 300, 520, 1.0, mins=60 + t / 10, t=t)
    chema(c, 620, G, p=pose(aR=(-130, -60), aL=(40, 10), lean=-4), cara="enojo", mira=-1)
    hud(c, 540, 330, "NUNCA ACEPTA", 90, u=seg(t, ta - .4, ta - .1))
    hud(c, 540, 440, "QUE SE EQUIVOCA", 76, YEL, u=seg(t, ta, ta + .3))
    if t > tr - .3: burbuja(c, 640, 600, "¡nunca falla!", 52, tail=(0, 100), u=seg(t, tr - .3, tr))
    return c.fin()

def e2(t, u, d, w, f):
    t_g[0] = t; tp = wt(w, "primo", .3); tc = wt(w, "celular", d * .3); tu = wt(w, "uvas", d * .6); tr = wt(w, "rió", d * .85)
    c = C(WALL); k = ease(seg(t, tu - .3, tr))
    c.cam(lerp(500, 560, k), lerp(900, 960, k), lerp(1.3, 1.0, k), shake=6 if t > tr else 0, f=f); sala(c, t)
    c.rect(100, 1080, 1100, 1120, fill="#8d5524", out=INK, wd=6, r=8)
    for x in (140, 1060): c.rect(x - 15, 1120, x + 15, G, fill="#6f4518", out=INK, wd=4)
    chema(c, 260, G, p=pose(aR=(-30, -20), aL=(30, 10)), cara="triste" if t > tr else "neutral", mira=1)
    gente(c, 480, G, .95, PRI, p=pose(aR=(-120, -40), aL=(30, 10)), cara="feliz", mira=-1, acc=("pelo", "telefono"))
    if t > tc: burbuja(c, 480, 690, "11:53, abue", 42, tail=(-20, 100), u=seg(t, tc, tc + .3))
    for j, (x, col) in enumerate(((700, TIA), (860, MAM), (1010, "#06d6a0"))):
        ri = seg(t, tr - .2 + j * .1, tr + j * .1)
        q = gente(c, x, G, .9, col, p=pose(aR=(-lerp(30, 140, ri), -20), aL=(lerp(30, 140, ri), 20), lean=6 * math.sin(t * 14) * ri), cara="feliz", mira=-1, acc=(("moño",) if j % 2 else ("pelo",)))
        hx, hy = q["head"]
        if t > tu: uva(c, hx - 4, hy + 22, 12)
        if t > tr: c.text(hx, hy - 110 - 10 * math.sin(t * 10 + j), "JAJA", 40, "#ff006e", stroke=4, sc=INK)
    return c.fin()

def e3(t, u, d, w, f):
    t_g[0] = t; tl = wt(w, "loco", .4); tr = wt(w, "rojo", d * .3); ts = wt(w, "azotea", d * .55); tc = wt(w, "contar", d * .8)
    c = C(NOCHE)
    if t < ts - .2:
        c.cam(560, 900, 1.6, shake=5 if t > tr else 0, f=f); sala(c, t)
        chema(c, 560, G, p=pose(aR=(-40, -60), aL=(40, 60)), cara="enojo", mira=-1, rojo=seg(t, tr - .3, tr + .3))
        hud(c, 540, 330, "¿LO MÁS LOCO?", 100, u=seg(t, 0, .3), st=8)
    else:
        k = ease(seg(t, ts - .2, ts + .8))
        c.cam(lerp(0, 0, k), lerp(1100, 760, k), lerp(1.3, 1.1, k), shake=8 if t > tc else 0, f=f); azotea(c, t)
        q = chema(c, 0, G - 520, 1.1, p=pose(aR=(-170, -10), aL=(170, 10)), cara="grita", mira=1, rojo=.6)
        if t > tc:
            n = 10 - min(6, int((t - tc) * 3.2))
            hud(c, 540, 380, f"¡{n}!", 160, YEL, u=seg((t - tc) * 3.2 % 1, 0, .3), rot=-5, st=9)
    return c.fin()

def e4(t, u, d, w, f):
    t_g[0] = t; ts = wt(w, "Suscríbete", .1); tv = wt(w, "vecinos", d * .25); tt = wt(w, "tres", d * .7); td = wt(w, "dos", d * .8); tu = wt(w, "uno", d * .9)
    c = C(NOCHE); k = ease(seg(t, tv, tt))
    c.cam(lerp(0, 420, k), lerp(760, 700, k), lerp(1.1, .75, k), f=f); azotea(c, t)
    chema(c, 0, G - 520, 1.1, p=pose(aR=(-170, -10), aL=(170, 10)), cara="grita", mira=1)
    for j, x in enumerate((420, 840, 1260, -420)):
        hh = 520 + ((x // 420) * 53) % 140
        if t > tv + j * .2:
            gente(c, x, G - hh, 1.0, (PRI, TIA, MAM, "#06d6a0")[j], p=pose(aR=(-170, -10), aL=(170, 10)), cara="grita", mira=-1 if x > 0 else 1, acc=("pelo",))
    for tk, n in ((tt, "¡3!"), (td, "¡2!"), (tu, "¡1!")):
        if (tk - .05 < t < tk + .5 and not (n == "¡2!" and t > tu - .05)) or (n == "¡1!" and t > tu): hud(c, 540, 400, n, 190, YEL, u=seg(t, tk - .05, tk + .2), rot=-5, st=10)
    if t < tv + .6:
        hud(c, 540, 1500, "SUSCRÍBETE", 100, u=seg(t, 0, .3), st=8); hud(c, 540, 1615, "SI TU ABUELO ES IGUAL", 62, YEL, u=seg(t, .15, .45))
    if t > tu: cuetes(c, t, tu, (200, 700, 1100, -200))
    return c.fin()

def e5(t, u, d, w, f):
    t_g[0] = t; tc = wt(w, "celular", d * .2); td = wt(w, "doce", d * .35); tco = wt(w, "colonia", d * .55); ts = wt(w, "siete", d * .75)
    c = C(NOCHE)
    if t < td + .5:
        c.cam(540, 960, 1.0, f=f); azotea(c, t); cuetes(c, t, 0, (100, 600, 1000))
        c.rect(-1600, -900, 3600, 3000, fill=(10, 10, 30, 120))
        cel(c, 540, 900, "11:59" if t < td - .1 else "12:00", u=1, z=1.2 + .2 * seg(t, td - .1, td + .2))
    else:
        k = ease(seg(t, td + .5, d))
        c.cam(540, lerp(1120, 1080, k), lerp(1.35, 1.2, k), f=f)
        c.rect(-1600, -900, 3600, 3000, fill=NOCHE); cuetes(c, t, td, (0, 500, 900, 1300), y=300)
        c.rect(-1600, G, 3600, 3000, fill="#3d405b")
        cols = (CHE, PRI, TIA, MAM, "#06d6a0", "#ffbe0b", "#fb5607", "#8338ec")
        for j in range(8):
            x = 140 + j * 115; sway = 8 * math.sin(t * 4 + j)
            if j == 3:
                chema(c, x, G, 1.05, p=pose(aR=(-120, -40), aL=(120, 40)), cara="feliz", mira=1)
            else:
                gente(c, x, G, .9 + (j % 3) * .05, cols[j], p=pose(aR=(-110 + sway, -40), aL=(110 - sway, 40), lean=sway), cara="feliz", mira=1 if j % 2 else -1, acc=(("moño",) if j % 2 else ("pelo",)))
        hud(c, 540, 380, "TODA LA COLONIA", 84, u=seg(t, tco - .2, tco + .1))
        hud(c, 540, 490, "7 MINUTOS ABRAZÁNDOSE", 62, YEL, u=seg(t, ts - .2, ts + .1))
    return c.fin()

def e6(t, u, d, w, f):
    t_g[0] = t; tp = wt(w, "primo", .2); ts = wt(w, "solito", d * .3); tu = wt(w, "uvas", d * .6); tpe = wt(w, "perro", d * .85)
    c = C(NOCHE); k = ease(u)
    c.cam(lerp(620, 540, k), lerp(1100, 1060, k), lerp(1.2, 1.55, k), f=f)
    c.rect(-1600, -900, 3600, 3000, fill=NOCHE); c.rect(-1600, G, 3600, 3000, fill="#6b705c")
    for j in range(8): c.rect(-400 + j * 200, 900, -230 + j * 200, G, fill="#7f5539", out=INK, wd=4)  # barda
    q = gente(c, 470, G, .95, PRI, p=pose(sit=True, aR=(-120, -30), aL=(30, 10)), cara="triste", mira=1, acc=("pelo", "telefono"))
    c.rect(400, 1180, 560, G, fill="#adb5bd", out=INK, wd=5)  # cubeta de asiento
    px = 720; c.ell(px, G - 70, 95, 48, fill="#c68b59", out=INK, wd=6)
    for dd in (-60, -25, 25, 60): c.line([(px + dd, G - 40), (px + dd, G)], INK, 10)
    c.line([(px + 90, G - 90), (px + 130, G - 140 + 12 * math.sin(t * 14))], INK, 9)
    hx, hy = px - 100, G - 135; c.circ(hx, hy, 50, fill="#c68b59", out=INK, wd=6); c.circ(hx - 10, hy - 14, 7, fill=INK); c.ell(hx - 40, hy + 14, 26, 18, fill="#e6b98a", out=INK, wd=4)
    if t > tu:
        a = ((t - tu) * 1.2) % 1; uva(c, lerp(q["hand_r"][0], hx - 40, a), lerp(q["hand_r"][1], hy, a) - 60 * math.sin(a * math.pi), 12)
    if t > tpe: burbuja(c, 560, 760, "feliz año, Firulais…", 40, tail=(-60, 100), u=seg(t, tpe - .2, tpe + .1))
    hud(c, 540, 1600, "SOLITO CON EL PERRO", 78, YEL, u=seg(t, ts, ts + .3), rot=-4, st=8)
    cuetes(c, t, 0, (100, 900), y=300)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("reloj", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("reloj", ESC, POST)
