import sys, math, random
from dosd import *
INK, CIELO, YEL = "#2b2118", "#8ecae6", "#ffd600"
RIGO, SUE, TEN, TEN2 = "#e63946", "#7b2cbf", "#06d6a0", "#ffffff"
G = 1300
POST = None

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def pies(x, y, s, p):
    L = 62 * s; hip = (x, y - 2 * L) if not p["sit"] else (x, y); out = []
    for k in ("lL", "lR"):
        a1, a2 = p[k]
        b = (hip[0] + L * math.sin(math.radians(a1)), hip[1] + L * math.cos(math.radians(a1)))
        out.append((b[0] + L * math.sin(math.radians(a1 + a2)), b[1] + L * math.cos(math.radians(a1 + a2))))
    return out

def teni(c, x, y, s=1.0, d=1, brillo=0.0, t=0):
    if brillo > 0: c.circ(x + 10 * d * s, y - 14 * s, 60 * s, fill=(6, 214, 160, int(70 * brillo)))
    c.poly([(x - 30 * d * s, y), (x - 30 * d * s, y - 34 * s), (x + 4 * d * s, y - 40 * s), (x + 48 * d * s, y - 16 * s), (x + 52 * d * s, y)], fill=TEN, out=INK, wd=4 * s)
    c.rect(x - 32 * s if d > 0 else x - 54 * s, y - 6 * s, x + 54 * s if d > 0 else x + 32 * s, y + 6 * s, fill=TEN2, out=INK, wd=3 * s, r=4 * s)
    for k in range(3): c.line([(x + (k * 10 - 8) * d * s, y - 34 * s + k * 4 * s), (x + (k * 10 + 4) * d * s, y - 30 * s + k * 4 * s)], "#fff", 3 * s)

def rigo(c, x, y, s=1.0, p=None, cara="neutral", mira=1, tenis=True, brillo=0.0, t=0):
    p = p or pose()
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("bigote",))
    nx, ny = q["neck"]; c.rect(nx - 44 * s, ny + 12 * s, nx + 44 * s, ny + 116 * s, fill=RIGO, out=INK, wd=5, r=14 * s)
    c.ell(nx, ny + 104 * s, 46 * s, 22 * s, fill=RIGO)  # pancita
    if tenis and not p["sit"]:
        for fx, fy in pies(x, y, s, p): teni(c, fx, fy, s * .9, 1 if mira >= 0 else -1, brillo, t)
    return q

def suegra(c, x, y, s=1.05, p=None, cara="feliz", mira=-1, tenis=False, t=0):
    p = p or pose()
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]; c.rect(nx - 40 * s, ny + 12 * s, nx + 40 * s, ny + 120 * s, fill=SUE, out=INK, wd=5, r=12 * s)
    c.line([(nx - 40 * s, ny + 40 * s), (nx + 40 * s, ny + 40 * s)], "#fff", 6 * s)
    c.line([(nx, ny + 14 * s), (nx + 26 * s * mira, ny + 70 * s)], "#ffd166", 3 * s); c.circ(nx + 26 * s * mira, ny + 76 * s, 9 * s, fill="#ffd166", out=INK, wd=2)  # silbato
    hx, hy = q["head"]; c.line([(hx - 44 * s, hy - 22 * s), (hx + 44 * s, hy - 22 * s)], "#ef476f", 10 * s)  # banda
    if tenis:
        for fx, fy in pies(x, y, s, p): teni(c, fx, fy, s * .9, 1 if mira >= 0 else -1, 0, t)
    return q

def calle(c, t, x0=-1400, x1=3000, letrero=None):
    c.rect(x0, -900, x1, G, fill=CIELO)
    for k in range(-6, 14):
        x = k * 330; hh = 380 + (k * 53) % 160; col = ("#ffb703", "#fb8500", "#f4a261", "#e9c46a", "#90be6d")[k % 5]
        c.rect(x - 150, G - hh, x + 150, G - 40, fill=col, out=INK, wd=6)
        c.rect(x - 50, G - hh + 70, x + 50, G - hh + 160, fill="#caf0f8", out=INK, wd=4)
        c.rect(x - 40, G - 200, x + 40, G - 40, fill="#6f4518", out=INK, wd=4)
    c.rect(x0, G - 40, x1, G + 30, fill="#adb5bd", out=INK, wd=5); c.rect(x0, G + 30, x1, 3200, fill="#495057")

def rayas(c, x, y, n=5, d=1, t=0):
    for k in range(n):
        yy = y - 220 + k * 70; l = 120 + 60 * math.sin(t * 9 + k)
        c.line([(x - d * 120, yy), (x - d * (120 + l), yy)], "#ffffff", 7)

def arrastre(t, amp=40):
    a = math.sin(t * 14) * amp
    return pose(lL=(70 + a * .3, -20), lR=(55 - a * .3, -10), aL=(-150 + a, -30), aR=(-130 - a, 20), lean=-60)

def e0(t, u, d, w, f):
    tj = wt(w, "juró", .3); tr = wt(w, "rastras", d * .8); tt = wt(w, "tenis", d * .6)
    x = lerp(200, 1500, u)
    c = C(CIELO); c.cam(x + 60, 1060, 1.6, shake=8, f=f); calle(c, t)
    rayas(c, x - 60, 1150, t=t)
    q = rigo(c, x, G, 1.05, p=arrastre(t), cara="grita", mira=1, brillo=1, t=t)
    for k in range(6):
        r = random.Random(k + f // 3); c.circ(x - 160 - k * 40, G - 20 - r.uniform(0, 50), 18 + k * 3, fill=(220, 220, 220, 180))
    burbuja(c, x + 60, 820, "¡dije ESTE año, no HOY!", 34, tail=(-30, 100), u=seg(t, .2, .5))
    if t > tt: hud(c, 540, 1600, "¡SUS TENIS LO SACARON", 66, YEL, u=seg(t, tt, tt + .3), rot=-4, st=8)
    if t > tr: hud(c, 540, 1700, "A RASTRAS!", 96, YEL, u=seg(t, tr, tr + .3), rot=-4, st=8)
    return c.fin()

def e1(t, u, d, w, f):
    te = wt(w, "pueblo", .3); tr = wt(w, "rompes", d * .2); to = wt(w, "obligan", d * .45); tn = wt(w, "nunca", d * .7)
    c = C("#ffe5d9"); c.cam(lerp(600, 560, u), 1030, lerp(1.25, 1.35, u), f=f)
    c.rect(-1400, -900, 2800, G, fill="#ffe5d9"); c.rect(-1400, G, 2800, 3000, fill="#b5835a"); c.line([(-1400, G), (2800, G)], INK, 7)
    # lista de propósitos de Rigo
    c.rect(560, 760, 1000, 1290, fill="#fffdf5", out=INK, wd=6, r=10)
    c.text(780, 800, "PROPÓSITOS", 40, INK)
    for k in range(9):
        yy = 850 + k * 48; a = seg(t, tn + k * .12, tn + k * .12 + .2)
        if t > .4 + k * .08:
            c.text(600, yy, f"{2018 + k}: ir al gym", 32, INK, anchor="lm")
        if a > 0: c.line([(590, yy), (lerp(590, 960, a), yy - 4)], "#e63946", 6)
    rigo(c, 330, G, 1.05, p=pose(aR=(-120, -40), aL=(40, 10)), cara="feliz" if t < tn else "neutral", mira=1, brillo=.5 * seg(t, to - .3, to))
    for fx in (300, 360):
        if t > to: c.text(fx + 10, G - 110 - 20 * abs(math.sin(t * 8 + fx)), "!", 46, "#06d6a0", stroke=4, sc=INK)
    hud(c, 540, 300, "EN ESTE PUEBLO", 90, u=seg(t, te, te + .3))
    hud(c, 540, 415, "SI ROMPES TU PROPÓSITO", 62, YEL, u=seg(t, tr - .2, tr + .1))
    hud(c, 540, 505, "¡TUS TENIS TE OBLIGAN!", 66, YEL, u=seg(t, to - .3, to))
    if t > tn: hud(c, 540, 1600, "RIGO NUNCA CUMPLE", 84, u=seg(t, tn, tn + .3), rot=-4, st=8)
    return c.fin()

def sala(c, t):
    c.rect(-1400, -900, 2800, G, fill="#cdb4db"); c.rect(-1400, G, 2800, 3000, fill="#9c6644"); c.line([(-1400, G), (2800, G)], INK, 7)
    c.rect(880, 760, 1120, G, fill="#6f4518", out=INK, wd=6)  # puerta
    c.circ(910, 1040, 10, fill=YEL, out=INK, wd=2)
    c.rect(120, 1000, 640, 1200, fill="#457b9d", out=INK, wd=6, r=24); c.rect(100, 880, 160, 1200, fill="#457b9d", out=INK, wd=6, r=20)
    c.rect(600, 880, 660, 1200, fill="#457b9d", out=INK, wd=6, r=20); c.rect(140, 1200, 180, G, fill=INK); c.rect(580, 1200, 620, G, fill=INK)

def e2(t, u, d, w, f):
    ts = wt(w, "sillón", .3); tr = wt(w, "recalentado", d * .35); tj = wt(w, "jalaron", d * .7); tc = wt(w, "calle", d * .9)
    c = C("#cdb4db"); k = ease(seg(t, tj, tc + .4))
    c.cam(lerp(420, 800, k), 1040, lerp(1.6, 1.3, k), shake=12 if tj < t < tj + .6 else 2, f=f); sala(c, t)
    if t < tj:
        rigo(c, 340, 1010, 1.0, p=pose(sit=True, aR=(-100, -40), aL=(60, 40)), cara="feliz", mira=1)
        c.ell(420, 980, 70, 18, fill="#fff", out=INK, wd=4); c.ell(420, 970, 46, 12, fill="#bc6c25")  # plato
        for j in range(2):
            jj = math.sin(t * (18 if t > tr else 0) + j) * 10
            teni(c, 400 + j * 90 + jj, G, 1.0, 1, brillo=seg(t, tr, tj), t=t)
        if t > tr: hud(c, 540, 1600, "¡LOS TENIS SE MOVIERON!", 64, "#06d6a0", u=seg(t, tr, tr + .3), rot=-3, st=8)
    else:
        x = lerp(340, 1250, ease(seg(t, tj, tc + .4)))
        rigo(c, x, G, 1.0, p=arrastre(t), cara="grita", mira=1, brillo=1, t=t); rayas(c, x - 40, 1150, t=t)
        r0 = seg(t, tj, tj + .8); c.ell(lerp(420, 300, r0), lerp(980, 1180, r0) - 200 * math.sin(r0 * math.pi), 70, 18, fill="#fff", out=INK, wd=4)
        burbuja(c, 720, 760, "¡mi recalentadoooo!", 40, tail=(80, 100), u=seg(t, tj, tj + .3))
    return c.fin()

def e3(t, u, d, w, f):
    tl = wt(w, "loco", .4); tg = wt(w, "gym", d * .35); ta = wt(w, "arrastraron", d * .6); ts = wt(w, "suegra", d * .9)
    if t < tl + .6:
        c = C("#ffd166"); c.cam(540, 960, 1.0 + .1 * u, f=f); c.rect(-200, -200, 1400, 2200, fill="#ffd166")
        for k in range(16):
            a = k * math.pi / 8 + t; c.poly([(540, 960), (540 + 1600 * math.cos(a), 960 + 1600 * math.sin(a)), (540 + 1600 * math.cos(a + .2), 960 + 1600 * math.sin(a + .2))], fill="#ffb703")
        hud(c, 540, 900, "¿LO MÁS LOCO?", 110, u=seg(t, 0, .3), st=9)
        return c.fin()
    x = lerp(300, 1700, ease(seg(t, tl + .6, d)))
    c = C(CIELO); c.cam(x + 80, 1050, 1.45, shake=6, f=f); calle(c, t)
    # letrero del gym (se queda atrás)
    c.rect(700, 820, 720, G - 40, fill=INK); c.rect(560, 760, 900, 860, fill="#ef476f", out=INK, wd=6, r=8); c.text(730, 810, "GYM", 54, "#fff")
    if t > tg: c.line([(560, 760), (900, 860)], INK, 10); c.line([(900, 760), (560, 860)], INK, 10)
    # letrero suegra
    c.rect(1890, 820, 1910, G - 40, fill=INK); c.rect(1700, 760, 2100, 860, fill="#7b2cbf", out=INK, wd=6, r=8); c.text(1900, 810, "SUEGRA →", 50, "#fff")
    rigo(c, x, G, 1.0, p=arrastre(t), cara="miedo", mira=1, brillo=1, t=t); rayas(c, x - 40, 1150, t=t)
    if t > ta: hud(c, 540, 1600, "¡A CASA DE SU SUEGRA!", 70, YEL, u=seg(t, ts - .4, ts), rot=-4, st=8)
    return c.fin()

def puerta_suegra(c, abre=0.0):
    c.rect(-1400, -900, 2800, G, fill=CIELO); c.rect(380, 520, 1400, G - 40, fill="#f4acb7", out=INK, wd=7)
    c.poly([(330, 540), (890, 300), (1450, 540)], fill="#9d4edd", out=INK, wd=7)
    for k in range(4): c.circ(520 + k * 90, 680, 24, fill=("#ef476f", "#ffd166", "#06d6a0", "#118ab2")[k], out=INK, wd=3)  # macetas flores
    c.rect(700, 820, 920, G - 40, fill="#3d2b1f", out=INK, wd=6)
    if abre < 1: c.rect(700, 820, lerp(920, 720, abre), G - 40, fill="#8d5524", out=INK, wd=6)
    c.rect(-1400, G - 40, 2800, G + 30, fill="#adb5bd", out=INK, wd=5); c.rect(-1400, G + 30, 2800, 3200, fill="#495057")

def e4(t, u, d, w, f):
    tc = wt(w, "Comenta", .1); tr = wt(w, "Rigo", d * .55); tj = wt(w, "jurado", d * .75); tv = wt(w, "visitarla", d * .9)
    c = C(CIELO); c.cam(lerp(520, 560, u), 1000, 1.25, f=f); puerta_suegra(c)
    rigo(c, 520, G, 1.0, p=pose(aR=(-30, -20), aL=(30, 20)), cara="miedo" if t < tv else "triste", mira=1, brillo=.4)
    if t < tr:
        hud(c, 540, 300, "COMENTA", 104, u=seg(t, 0, .3), st=8); hud(c, 540, 415, "¿QUÉ PROPÓSITO YA ROMPISTE?", 46, YEL, u=seg(t, .2, .5))
    else:
        a = seg(t, tr, tr + .3); c.rect(140, 340, 620, 640, fill="#fffdf5", out=INK, wd=6, r=10)
        c.text(380, 390, "PROPÓSITOS 2026", 34, INK)
        c.text(180, 460, "1. ir al gym", 32, INK, anchor="lm"); c.line([(170, 460), (420, 456)], "#e63946", 6)
        c.text(180, 530, "2. visitar a", 32, INK, anchor="lm"); c.text(180, 580, "   mi suegra", 32, INK, anchor="lm")
        if t > tj: c.circ(560, 555, 48 * pop(seg(t, tj, tj + .3)), out="#e63946", wd=7)
        if t > tv: hud(c, 540, 1600, "¡TAMBIÉN LO JURÓ!", 92, YEL, u=seg(t, tv, tv + .3), rot=-4, st=8)
    return c.fin()

def e5(t, u, d, w, f):
    tp = wt(w, "pants", d * .25); tf = wt(w, "fin", d * .45); tv = wt(w, "vueltas", d * .75); tz = wt(w, "plaza", d * .9)
    if t < tv - .3:
        c = C(CIELO); k = ease(seg(t, 0, tp + .4)); c.cam(lerp(620, 680, k), lerp(1000, 980, k), lerp(1.3, 1.6, k), f=f)
        puerta_suegra(c, abre=ease(seg(t, .1, .6)))
        rigo(c, 520, G, 1.0, p=pose(aR=(-30, -20), aL=(30, 20)), cara="miedo", mira=1, brillo=.4)
        if t > .3: suegra(c, 810, G - 40, 1.05, p=pose(aR=(-160, -20), aL=(40, 20)), cara="feliz", mira=-1, tenis=True, t=t)
        if t > tp: hud(c, 540, 1620, "¡EN PANTS!", 100, "#c77dff", u=seg(t, tp, tp + .3), rot=-4, st=8)
        if t > tf - .3: burbuja(c, 800, 560, "¡al fin, mijo!", 50, tail=(-10, 110), u=seg(t, tf - .3, tf))
        return c.fin()
    # vueltas a la plaza
    c = C("#bde0fe"); c.cam(540, 1150, 1.45, f=f)
    c.rect(-200, -200, 1400, 2400, fill="#bde0fe"); c.ell(540, 1260, 620, 260, fill="#95d5b2", out=INK, wd=6)
    c.rect(440, 980, 640, 1220, fill="#fff", out=INK, wd=6); c.poly([(400, 990), (540, 860), (680, 990)], fill="#e63946", out=INK, wd=6)  # kiosco
    for j, (who, ph) in enumerate((("s", 0.0), ("r", -.55))):
        a = (t - tv) * 1.6 + ph; x = 540 + 380 * math.cos(a); y = 1300 + 140 * math.sin(a); dd = -1 if math.sin(a) > 0 else 1
        if who == "s": suegra(c, x, y, .8, p=caminar(t, 2.6, 34), cara="feliz", mira=dd, tenis=True, t=t)
        else: rigo(c, x, y, .8, p=caminar(t, 2.6, 34), cara="llora", mira=dd, brillo=.6, t=t)
    n = 1 + int(max(0, t - tv) * 1.6 / (2 * math.pi) * 6)
    hud(c, 540, 380, f"VUELTA {min(10, n)} DE 10", 84, YEL, u=seg(t, tv - .3, tv), st=8)
    if t > tz: burbuja(c, 540, 600, "¡arriba esas rodillas, mijo!", 42, u=seg(t, tz, tz + .3))
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("tenis", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("tenis", ESC, POST)
