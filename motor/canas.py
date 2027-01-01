import sys, math, random
from dosd import *
INK, YEL, ORO = "#3b2a1e", "#ffd166", "#fff3b0"
ROC, FER = "#7b2cbf", "#2a9d8f"
PELO = "#3d2b1f"
G = 1300
POST = post_papel

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def pelo(c, q, s, canas=0, brillo=1.0, t=0.0, suelto=False, seed=1, nuevo=-1.0):
    hx, hy = q["head"]; hr = q["hr"]
    if suelto:
        c.poly([(hx - hr * 1.15, hy - hr * .3), (hx - hr * 1.6, hy + hr * 3.2), (hx + hr * 1.6, hy + hr * 3.2), (hx + hr * 1.15, hy - hr * .3)], fill=PELO)
    c.ell(hx, hy - hr * .35, hr * 1.18, hr * .85, fill=PELO)
    r = random.Random(seed)
    for k in range(int(canas)):
        if suelto: px, py = hx + r.uniform(-1.4, 1.4) * hr, hy + r.uniform(-1.1, 3.0) * hr
        else: a = r.uniform(math.pi * 1.05, math.pi * 1.95); rr = r.uniform(.5, 1.05); px, py = hx + math.cos(a) * hr * 1.1 * rr, hy - hr * .35 + math.sin(a) * hr * .8 * rr
        tw = .6 + .4 * math.sin(t * 5 + k)
        if brillo > 0: c.circ(px, py, 14 * s * tw, fill=(255, 243, 176, int(90 * brillo)))
        c.line([(px - 8 * s, py - 6 * s), (px + 8 * s, py + 6 * s)], "#ffffff" if brillo > 0 else "#d9d9d9", 4 * s)
    if nuevo >= 0:  # destello de la cana nueva
        k = nuevo; px, py = hx + hr * .5, hy - hr * .9
        c.circ(px, py, (30 + 40 * k) * s, fill=(255, 243, 176, int(160 * (1 - k * .5))))
        for j in range(8):
            a = j * math.pi / 4; c.line([(px + math.cos(a) * 30 * s, py + math.sin(a) * 30 * s), (px + math.cos(a) * (50 + 50 * k) * s, py + math.sin(a) * (50 + 50 * k) * s)], "#fff", 5 * s)
        c.line([(px - 10 * s, py - 8 * s), (px + 10 * s, py + 8 * s)], "#fff", 5 * s)

def rocio(c, x, y, s=1.05, p=None, cara="neutral", mira=1, canas=0, brillo=1.0, t=0.0, suelto=False):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira)
    nx, ny = q["neck"]; c.poly([(nx - 40 * s, ny + 12 * s), (nx + 40 * s, ny + 12 * s), (nx + 66 * s, ny + 165 * s), (nx - 66 * s, ny + 165 * s)], fill=ROC, out=INK, wd=5)
    pelo(c, q, s, canas, brillo, t, suelto, seed=3)
    palito_cara(c, q, s, cara, mira)
    return q

def fer(c, x, y, s=1.0, p=None, cara="feliz", mira=-1, canas=0, nuevo=-1.0, t=0.0):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira)
    nx, ny = q["neck"]; c.rect(nx - 40 * s, ny + 12 * s, nx + 40 * s, ny + 125 * s, fill=FER, out=INK, wd=5, r=12 * s)
    pelo(c, q, s, canas, 1, t, False, seed=7, nuevo=nuevo)
    hx, hy = q["head"]; c.line([(hx - q["hr"] * 1.1, hy - 10 * s), (hx - q["hr"] * 1.2, hy + 60 * s)], PELO, 18 * s); c.line([(hx + q["hr"] * 1.1, hy - 10 * s), (hx + q["hr"] * 1.2, hy + 60 * s)], PELO, 18 * s)
    palito_cara(c, q, s, cara, mira)
    return q

def palito_cara(c, q, s, cara, mira):
    """vuelve a dibujar la cara encima del pelo"""
    hx, hy = q["head"]; hr = q["hr"]
    c.circ(hx, hy + 4 * s, hr * .8, fill="#f1e4c8")
    ex = mira * 10 * s; ey = hy
    if cara == "llora":
        for d in (-14, 14): c.line([(hx + d * s - 7 * s + ex, ey), (hx + d * s + 7 * s + ex, ey)], INK, 5 * s); c.ell(hx + d * s + ex, ey + 18 * s, 5 * s, 8 * s, fill="#4aa3ff")
        c.arc(hx + ex, hy + 26 * s, 11 * s, 200, 340, INK, 5 * s); return
    if cara == "miedo":
        for d in (-14, 14): c.circ(hx + d * s + ex, ey, 9 * s, fill="#fff", out=INK, wd=3 * s); c.circ(hx + d * s + ex, ey, 3 * s, fill="#000")
        c.ell(hx + ex, hy + 20 * s, 7 * s, 9 * s, out=INK, wd=4 * s); return
    for d in (-14, 14): c.circ(hx + d * s + ex, ey, 5 * s, fill=INK)
    if cara in ("feliz", "rie"): c.arc(hx + ex, hy + 8 * s, 15 * s, 20, 160, INK, 5 * s)
    elif cara == "triste": c.arc(hx + ex, hy + 28 * s, 12 * s, 210, 330, INK, 5 * s)
    else: c.line([(hx - 8 * s + ex, hy + 18 * s), (hx + 8 * s + ex, hy + 18 * s)], INK, 5 * s)
    if cara == "rie": c.ell(hx + ex, hy + 20 * s, 10 * s, 8 * s, fill=INK)

def bebe(c, x, y, s=1.0, fiebre=0.0):
    c.ell(x, y, 70 * s, 42 * s, fill="#bde0fe", out=INK, wd=4)
    c.circ(x - 50 * s, y - 10 * s, 30 * s, fill="#f1e4c8", out=INK, wd=4)
    if fiebre > 0: c.circ(x - 60 * s, y - 2 * s, 9 * s, fill=(230, 57, 70, int(200 * fiebre))); c.circ(x - 38 * s, y - 2 * s, 9 * s, fill=(230, 57, 70, int(200 * fiebre)))
    c.line([(x - 60 * s, y - 14 * s), (x - 52 * s, y - 14 * s)], INK, 3 * s); c.line([(x - 46 * s, y - 14 * s), (x - 38 * s, y - 14 * s)], INK, 3 * s)

def casa(c, t, noche=False):
    c.rect(-1400, -1400, 2800, G, fill="#2b2d42" if noche else "#ffe5d9")
    c.rect(720, 540, 1000, 800, fill="#0d1b2a" if noche else "#bde0fe", out=INK, wd=6); c.line([(860, 540), (860, 800)], INK, 4)
    if noche:
        for k in range(8): r = random.Random(k); c.circ(r.uniform(740, 980), r.uniform(560, 780), 3, fill="#fff")
    c.rect(-1400, G, 2800, 3000, fill="#6d597a" if noche else "#b08968"); c.line([(-1400, G), (2800, G)], INK, 7)

def espejo(c, x, y, w=220, h=300):
    c.ell(x, y, w / 2 + 16, h / 2 + 16, fill="#d4a373", out=INK, wd=5); c.ell(x, y, w / 2, h / 2, fill="#cde8f6", out=INK, wd=3)
    c.line([(x - w * .25, y - h * .2), (x - w * .1, y - h * .35)], "#fff", 6)

def e0(t, u, d, w, f):
    tb = wt(w, "burló", .4); tc = wt(w, "canas", d * .3); tp = wt(w, "primera", d * .8)
    if t < tp - .3:
        c = C("#ffe5d9"); c.cam(560, 1000, 1.45, f=f); casa(c, t)
        rocio(c, 360, G, 1.05, p=pose(aL=(-150, 20), aR=(150, -20)), cara="triste", mira=1, canas=14, t=t)
        fer(c, 740, G, 1.0, p=pose(aR=(-100, -10), aL=(40, 60 + 20 * math.sin(t * 14))), cara="rie", mira=-1, t=t)
        for k in range(3): c.text(800 + k * 50, 860 - k * 40 - 10 * math.sin(t * 12 + k), "JA", 40, "#fff", stroke=4, sc=INK, rot=10)
        hud(c, 540, 300, "SE BURLÓ", 110, u=seg(t, tb - .2, tb + .1), st=9); hud(c, 540, 420, "DE LAS CANAS DE SU MAMÁ", 54, YEL, u=seg(t, tc - .2, tc + .1))
        return c.fin()
    k = seg(t, tp - .3, tp + .4)
    c = C("#ffe5d9"); c.cam(560, lerp(900, 760, ease(k)), lerp(1.5, 2.2, ease(k)), shake=10 if k < .6 else 1, f=f); casa(c, t)
    espejo(c, 720, 800, 300, 420)
    fer(c, 520, G, 1.0, p=pose(aR=(-160, -20), aL=(40, 10)), cara="miedo", mira=1, nuevo=seg(t, tp - .2, tp + .6), t=t)
    hud(c, 540, 1650, "¡LE SALIÓ LA PRIMERA!", 80, YEL, u=seg(t, tp, tp + .3), rot=-4, st=8)
    return c.fin()

def e1(t, u, d, w, f):
    te = wt(w, "pueblo", .3); tn = wt(w, "noche", d * .2); th = wt(w, "hijo", d * .6); tb = wt(w, "brilla", d * .9)
    c = C("#1b263b"); c.cam(lerp(500, 540, u), lerp(980, 940, u), lerp(1.6, 1.8, u), f=f)
    c.rect(-1400, -1400, 2800, 3000, fill="#1b263b")
    for k in range(40): r = random.Random(k); c.circ(r.uniform(-300, 1400), r.uniform(-300, 600), 3, fill="#fff")
    for k in range(3):
        x = 140 + k * 400; c.rect(x - 170, 700, x + 170, G, fill=("#f4a261", "#e9c46a", "#e76f51")[k], out=INK, wd=6)
        c.poly([(x - 200, 710), (x, 560), (x + 200, 710)], fill="#6d597a", out=INK, wd=6)
        c.rect(x - 110, 800, x + 110, 1050, fill="#ffe8a3", out=INK, wd=5)
        n = int(seg(t, tn + k * .3, d) * 10) if k == 1 else 6 + k * 2
        q = rocio(c, x - 30, 1050, .6, p=pose(aL=(-120, -20), aR=(120, 20), lean=10 * math.sin(t * 2 + k)), cara="neutral", mira=1, canas=n, t=t + k) if k == 1 else palito(c, x - 30, 1050, .6, INK, wd=9, cara="neutral", mira=1)
        if k != 1: pelo(c, q, .6, n, 1, t + k, seed=k + 20); palito_cara(c, q, .6, "neutral", 1)
        bebe(c, x + 40, 990, .6)
    c.rect(-1400, G, 2800, 3000, fill="#3a3a55")
    hud(c, 540, 280, "EN ESTE PUEBLO", 90, u=seg(t, te, te + .3))
    hud(c, 540, 390, "CADA DESVELO POR UN HIJO", 56, YEL, u=seg(t, th - .4, th - .1))
    if t > tb - .3: hud(c, 540, 1620, "¡UNA CANA QUE BRILLA!", 78, ORO, u=seg(t, tb - .3, tb), rot=-4, st=8)
    return c.fin()

def e2(t, u, d, w, f):
    tp = wt(w, "pinta", .4); tc = wt(w, "cansada", d * .4); tf = wt(w, "Fer", d * .6); ta = wt(w, "abuela", d * .9)
    c = C("#ffe5d9"); c.cam(lerp(520, 560, u), 1000, 1.5, f=f); casa(c, t)
    espejo(c, 300, 760, 200, 280)
    brillo = 1 - seg(t, tp, tc)
    q = rocio(c, 440, G, 1.05, p=pose(aR=(-160, -40 + 30 * math.sin(t * 8)), aL=(60, 30)), cara="triste", mira=-1, canas=22, brillo=brillo, t=t)
    hx, hy = q["hand_r"]; c.line([(hx, hy), (hx + 10, hy - 50)], "#8d6e63", 8); c.rect(hx - 6, hy - 76, hx + 26, hy - 50, fill=PELO, r=4)  # brocha
    c.ell(560, 1120, 60, 24, fill="#6d4c41", out=INK, wd=4)  # tazón de tinte
    if t > tf: fer(c, 800, G, 1.0, p=pose(aR=(-100, -10), aL=(40, 60)), cara="rie", mira=-1, t=t)
    if t > ta - .5: burbuja(c, 660, 720, "pareces abuela", 40, tail=(120, 100), u=seg(t, ta - .5, ta - .2))
    hud(c, 540, 300, "SE LAS PINTA", 100, u=seg(t, tp - .2, tp + .1), st=8)
    hud(c, 540, 410, "PARA QUE NADIE LA VEA CANSADA", 46, YEL, u=seg(t, tc - .3, tc))
    return c.fin()

def e3(t, u, d, w, f):
    tb = wt(w, "bonito", .4); tf = wt(w, "fiebre", d * .6); td = wt(w, "durmió", d * .9)
    if t < tb + .5:
        c = C(ORO); c.cam(540, 960, 1.0 + .1 * u, f=f); c.rect(-200, -200, 1400, 2200, fill=ORO)
        for k in range(16):
            a = k * math.pi / 8 + t * .6; c.poly([(540, 960), (540 + 1600 * math.cos(a), 960 + 1600 * math.sin(a)), (540 + 1600 * math.cos(a + .2), 960 + 1600 * math.sin(a + .2))], fill="#ffd166")
        hud(c, 540, 900, "¿LO MÁS BONITO?", 104, u=seg(t, 0, .3), st=9)
        return c.fin()
    c = C("#2b2d42"); c.cam(620, 1060, 1.75, f=f); casa(c, t, noche=True)
    c.rect(560, 1000, 900, 1180, fill="#e9c46a", out=INK, wd=5); c.rect(580, 1180, 600, G, fill=INK); c.rect(860, 1180, 880, G, fill=INK)  # cuna
    for k in range(8): c.line([(580 + k * 42, 1000), (580 + k * 42, 1180)], INK, 4)
    bebe(c, 740, 1060, 1.0, fiebre=seg(t, tf - .5, tf))
    fer(c, 400, G, 1.0, p=pose(aR=(-100, -30), aL=(30, 10)), cara="miedo", mira=1, t=t)
    if t > tf - .3:
        c.rect(780, 880, 940, 960, fill="#fff", out=INK, wd=4, r=10); c.text(860, 920, "39.5°", 40, "#e63946")
    if t > td: hud(c, 540, 1650, "¡NO DURMIÓ!", 100, YEL, u=seg(t, td, td + .3), rot=-4, st=8)
    return c.fin()

def e4(t, u, d, w, f):
    tm = wt(w, "meció", .3); ta = wt(w, "amanecer", d * .3); te = wt(w, "espejo", d * .65); tb = wt(w, "brillando", d * .9)
    if t < te - .3:
        dawn = seg(t, tm, ta + .6)
        sky = tuple(int(lerp(a, b, dawn)) for a, b in ((13, 255), (27, 183), (42, 130)))
        c = C("#2b2d42"); c.cam(520, 1020, 1.7, f=f)
        c.rect(-1400, -1400, 2800, G, fill="#%02x%02x%02x" % tuple(int(lerp(a, b, dawn)) for a, b in ((43, 255), (45, 229), (66, 217))))
        c.rect(720, 540, 1000, 800, fill="#%02x%02x%02x" % sky, out=INK, wd=6); c.line([(860, 540), (860, 800)], INK, 4)
        if dawn > .3: c.circ(900, lerp(820, 700, dawn), 40, fill="#ffd166")
        c.rect(-1400, G, 2800, 3000, fill="#6d597a"); c.line([(-1400, G), (2800, G)], INK, 7)
        rk = math.sin(t * 2.4) * 8
        c.rect(320, 1100, 620, 1140, fill="#7f5539", out=INK, wd=4); c.line([(340, 1140), (320, G)], INK, 8); c.line([(600, 1140), (620, G)], INK, 8); c.line([(300, G - 10), (640, G - 10)], INK, 8)
        q = fer(c, 450 + rk, 1130, 1.0, p=pose(sit=True, aL=(-140, -40), aR=(-110, -60)), cara="triste", mira=1, t=t)
        bebe(c, 560 + rk, 1090, .8, fiebre=1 - dawn)
        if t > tm + .5: c.glow(450, 880, 140, (255, 232, 163), int(80 * seg(t, tm + .5, tm + 1.2)))
        hud(c, 540, 300, "HASTA EL AMANECER", 76, u=seg(t, ta - .3, ta), st=8)
        return c.fin()
    c = C("#ffe5d9"); k = seg(t, te - .3, te + .3); c.cam(560, 820, lerp(1.6, 2.2, ease(k)), f=f); casa(c, t)
    espejo(c, 720, 800, 300, 420)
    fer(c, 520, G, 1.0, p=pose(aR=(-150, -20), aL=(40, 10)), cara="llora", mira=1, nuevo=seg(t, tb - .4, tb + .5), t=t)
    if t > tb - .2: hud(c, 540, 1650, "SU PRIMERA CANA", 90, ORO, u=seg(t, tb - .2, tb + .1), rot=-4, st=8)
    return c.fin()

def e5(t, u, d, w, f):
    tc = wt(w, "Corrió", .2); tq = wt(w, "quitó", d * .35); tt = wt(w, "tinte", d * .55); te = wt(w, "entendí", d * .85)
    c = C("#ffe5d9"); c.cam(lerp(560, 540, u), 1000, 1.5, f=f); casa(c, t)
    espejo(c, 300, 760, 200, 280)
    q = rocio(c, 430, G, 1.05, p=pose(aR=(-100, -20), aL=(40, 20)), cara="neutral" if t < te else "llora", mira=1, canas=22, brillo=.2, t=t)
    x = lerp(1300, 680, ease(seg(t, 0, tq)))
    fer(c, x, G, 1.0, p=caminar(t, 2.6, 34) if t < tq else pose(aR=(-100, -20), aL=(-80, -20)), cara="triste" if t < te else "llora", mira=-1, canas=1, t=t)
    k = seg(t, tq, tt + .3); bx = lerp(q["hand_r"][0] + 20, x - 70, ease(k)); c.ell(bx, q["hand_r"][1], 50, 20, fill="#6d4c41", out=INK, wd=4)
    if t > te - .4: burbuja(c, 620, 640, "ya entendí, ma", 46, tail=(40, 110), u=seg(t, te - .4, te - .1))
    if tq < t < te: hud(c, 540, 1650, "¡LE QUITÓ EL TINTE!", 80, YEL, u=seg(t, tq, tq + .3), rot=-4, st=8)
    return c.fin()

def e6(t, u, d, w, f):
    ts = wt(w, "soltó", .3); te = wt(w, "encendió", d * .35); tc = wt(w, "estrellas", d * .55); ta = wt(w, "amén", d * .85)
    k = seg(t, te - .3, tc + .3)
    bg = tuple(int(lerp(a, b, k)) for a, b in ((255, 27), (229, 38), (217, 59)))
    c = C("#ffe5d9"); c.cam(530, lerp(1000, 960, u), lerp(1.75, 1.6, u), f=f)
    c.rect(-1400, -1400, 2800, 3000, fill="#%02x%02x%02x" % bg)
    if k > 0:
        for j in range(70): r = random.Random(j); c.circ(r.uniform(-300, 1400), r.uniform(-300, 2000), 4 * (.6 + .4 * math.sin(t * 4 + j)), fill=(255, 243, 176, int(255 * k)))
    c.rect(-1400, G, 2800, 3000, fill="#%02x%02x%02x" % tuple(int(lerp(a, b, k)) for a, b in ((176, 58), (137, 58), (104, 85))))
    if k > .2: c.glow(420, 900, 340, (255, 232, 163), int(110 * k))
    rocio(c, 420, G, 1.1, p=pose(aL=(150, 20), aR=(-40, -20)) if t > te else pose(), cara="llora" if t > te else "neutral", mira=1, canas=int(lerp(22, 90, seg(t, ts, tc))), brillo=max(.2, seg(t, ts, te)), t=t, suelto=t > ts)
    fer(c, 650, G, 1.0, p=pose(aL=(-150, -20), aR=(-120, 20)), cara="feliz", mira=-1, canas=1, t=t)
    if t > tc - .3: hud(c, 540, 1620, "¡UN CIELO DE ESTRELLAS!", 74, ORO, u=seg(t, tc - .3, tc), rot=-4, st=8)
    if t > ta - .4: hud(c, 540, 300, "ESCRIBE AMÉN", 100, u=seg(t, ta - .4, ta - .1), st=8); hud(c, 540, 410, "POR TU MAMÁ", 70, YEL, u=seg(t, ta - .1, ta + .2), st=8)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("canas", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("canas", ESC, POST)
