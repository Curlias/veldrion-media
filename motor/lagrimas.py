import sys, math, random
from dosd import *
INK, YEL, AGUA = "#2b2118", "#ffd166", "#4cc9f0"
AMP, EMI = "#6a4c93", "#1982c4"
G = 1300
POST = post_papel

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def amparo(c, x, y, s=1.05, p=None, cara="neutral", mira=1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]; c.poly([(nx - 40 * s, ny + 12 * s), (nx + 40 * s, ny + 12 * s), (nx + 72 * s, ny + 165 * s), (nx - 72 * s, ny + 165 * s)], fill=AMP, out=INK, wd=5)
    c.poly([(nx - 54 * s, ny + 6 * s), (nx + 54 * s, ny + 6 * s), (nx + 34 * s, ny + 74 * s), (nx - 34 * s, ny + 74 * s)], fill="#c1121f", out=INK, wd=4)
    return q

def emilio(c, x, y, s=1.0, p=None, cara="neutral", mira=1, maleta=None):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("sombrero", "#e9c46a"))
    nx, ny = q["neck"]; c.rect(nx - 42 * s, ny + 12 * s, nx + 42 * s, ny + 120 * s, fill=EMI, out=INK, wd=5, r=10 * s)
    if maleta:
        hx, hy = maleta if isinstance(maleta, tuple) else q["hand_r"]
        c.rect(hx - 50 * s, hy, hx + 50 * s, hy + 80 * s, fill="#8d5524", out=INK, wd=4, r=8 * s); c.line([(hx - 16 * s, hy), (hx - 16 * s, hy - 14 * s), (hx + 16 * s, hy - 14 * s), (hx + 16 * s, hy)], INK, 5 * s)
    return q

def gota(c, x, y, s=1.0, col=AGUA):
    c.poly([(x, y - 22 * s), (x + 12 * s, y), (x, y + 12 * s), (x - 12 * s, y)], fill=col, out=INK, wd=2); c.circ(x, y + 2 * s, 12 * s, fill=col)

def nube(c, x, y, s=1.0, col="#adb5bd"):
    for dx, dy, r in ((-140, 10, 80), (-50, -30, 110), (70, -10, 95), (160, 20, 70)): c.circ(x + dx * s, y + dy * s, r * s, fill=col, out=INK, wd=4)
    c.rect(x - 200 * s, y + 10 * s, x + 220 * s, y + 85 * s, fill=col, r=40 * s)

def lluvia(c, t, x0, x1, y0, y1, n=40, salada=False):
    for k in range(n):
        r = random.Random(k); ph = (t * 1.6 + r.random()) % 1; x = r.uniform(x0, x1)
        c.line([(x, lerp(y0, y1, ph)), (x - 6, lerp(y0, y1, ph) + 40)], AGUA, 6)

def campo(c, t, seco=1.0, cielo=None):
    c.rect(-1600, -900, 3000, G, fill=cielo or ("#ffd6a5" if seco > .5 else "#a9def9"))
    if seco > .5 and cielo is None: c.circ(900, 300, 120, fill="#ffb703", out=INK, wd=5)
    c.rect(-1600, G - 60, 3000, 3200, fill="#d4a373" if seco > .5 else "#7f5539"); c.line([(-1600, G - 60), (3000, G - 60)], INK, 6)
    for k in range(-6, 14):
        x = k * 110; h = lerp(260, 150, seco)
        col = "#bc8a5f" if seco > .5 else "#52b788"
        c.line([(x, G - 60), (x + 30 * seco, G - 60 - h)], col, 10)
        c.line([(x + 15 * seco, G - 60 - h * .5), (x + 15 * seco + (60 if seco < .5 else 30), G - 60 - h * .5 + 40 * seco)], col, 8)
    if seco > .5:
        for k in range(8): c.line([(k * 160 - 300, G + 40), (k * 160 - 240, G + 110), (k * 160 - 280, G + 180)], INK, 4)  # grietas

def casita(c, x=-80):
    c.rect(x - 260, 700, x + 260, G - 60, fill="#e5989b", out=INK, wd=6); c.poly([(x - 310, 720), (x, 520), (x + 310, 720)], fill="#6d6875", out=INK, wd=6)
    c.rect(x + 60, 920, x + 210, G - 60, fill="#5e3023", out=INK, wd=5)

def e0(t, u, d, w, f):
    tn = wt(w, "nunca", .3); tl = wt(w, "lloraba", d * .35); tc = wt(w, "cielo", d * .75); td = wt(w, "delató", d * .9)
    k = ease(seg(t, tc - .3, td + .3))
    c = C("#2b2d42"); c.cam(lerp(420, 540, k), lerp(1000, 820, k), lerp(1.7, 1.0, k), shake=14 if td < t < td + .5 else 0, f=f)
    campo(c, t, 1, cielo="#2b2d42")
    for j in range(25):
        r = random.Random(j); c.circ(r.uniform(-400, 1500), r.uniform(-300, 500), 3, fill="#fff")
    casita(c, 600)
    q = amparo(c, 400, G - 60, 1.05, p=pose(aR=(-150, -60), aL=(150, 60)), cara="llora", mira=1)
    hx, hy = q["head"]
    for j in range(10):
        ph = (t * .7 + j / 10) % 1; gota(c, hx + math.sin(j * 2 + t) * 50, hy - ph * 900, .9)
    if t > tc - .3: nube(c, 520, 150, 1.4 * seg(t, tc - .3, tc + .3) + .01, "#8d99ae")
    if t > td:
        c.poly([(520, 240), (470, 420), (540, 420), (480, 640)], fill="#fff3b0", out=INK, wd=3)
        hud(c, 540, 1560, "¡EL CIELO", 100, YEL, u=seg(t, td, td + .3), rot=-3, st=8); hud(c, 540, 1680, "LA DELATÓ!", 100, YEL, u=seg(t, td + .1, td + .4), rot=-3, st=8)
    else: hud(c, 540, 1600, "NUNCA LLORABA", 84, "#fff", u=seg(t, tl, tl + .3), rot=-3, st=8)
    return c.fin()

def e1(t, u, d, w, f):
    tp = wt(w, "pueblo", .3); tl = wt(w, "lágrimas", d * .2); te = wt(w, "escondidas", d * .4); ts = wt(w, "suben", d * .5); ta = wt(w, "Amparo", d * .65); te2 = wt(w, "Emilio", d * .95)
    c = C("#2b2d42"); c.cam(lerp(520, 560, u), lerp(1000, 900, u), lerp(1.3, 1.1, u), f=f)
    campo(c, t, 1, cielo="#2b2d42"); casita(c, 560)
    c.rect(300, 780, 820, G - 60, fill="#3d2b40", out=INK, wd=5)  # interior
    q = amparo(c, 460, G - 60, 1.0, p=pose(aR=(-160, -40), aL=(160, 40), lean=10), cara="llora", mira=1)
    c.rect(600, 1000, 760, 1180, fill="#fff3e0", out=INK, wd=4); c.text(680, 1090, "EMILIO", 26, INK)  # foto
    hx, hy = q["head"]; n = int(30 * seg(t, ts - .5, d))
    for j in range(n):
        r = random.Random(j); ph = (t * .5 + r.random()) % 1; gota(c, hx + r.uniform(-60, 60) + ph * 100, lerp(hy, -200, ph), .8)
    nube(c, 640, 0, .6 + .6 * seg(t, ts, d), "#8d99ae")
    hud(c, 540, 280, "EN ESTE PUEBLO", 88, u=seg(t, tp, tp + .3), st=8)
    if t < ta: hud(c, 540, 390, "LAS LÁGRIMAS ESCONDIDAS", 56, YEL, u=seg(t, te - .3, te)); hud(c, 540, 470, "¡SUBEN AL CIELO!", 64, YEL, u=seg(t, ts - .2, ts + .1))
    else: hud(c, 540, 1600, "AMPARO LLORÓ TODO EL AÑO", 52, "#fff", u=seg(t, ta, ta + .3), rot=-3, st=8)
    return c.fin()

def e2(t, u, d, w, f):
    tm = wt(w, "milpa", .4); tg = wt(w, "gota", d * .35); ta = wt(w, "agarró", d * .65); tl = wt(w, "lejos", d * .9)
    c = C("#ffd6a5"); k = ease(seg(t, ta - .3, d)); c.cam(lerp(500, 300, k), 1000, lerp(1.25, 1.45, k), f=f); campo(c, t, 1); casita(c, -80)
    if t < ta:
        emilio(c, 560, G - 60, 1.0, p=pose(sit=False, aR=(-160, -10), aL=(30, 20)), cara="triste", mira=-1)
        c.ell(560, G - 30, 70, 14, fill=(0, 0, 0, 60))
        if t > tg - .3: hud(c, 540, 1600, "MESES SIN UNA GOTA", 74, "#fff", u=seg(t, tg - .3, tg), rot=-3, st=8)
    else:
        x = lerp(560, 260, ease(seg(t, ta, d)))
        emilio(c, x, G - 60, 1.0, p=caminar(t, 1.6, 22) | dict(aR=(10, 0)), cara="triste", mira=-1, maleta=True)
        hud(c, 540, 1600, "¡SE IBA LEJOS!", 90, YEL, u=seg(t, tl - .4, tl), rot=-3, st=8)
    return c.fin()

def e3(t, u, d, w, f):
    tb = wt(w, "bonito", d * .3); tc = wt(w, "cruzar", d * .5); tn = wt(w, "nube", d * .7); tm = wt(w, "milpa", d * .92)
    if t < tb + .5:
        c = C("#3d405b"); c.cam(540, 960, 1.0 + .06 * u, f=f); c.rect(-200, -200, 1400, 2200, fill="#3d405b")
        for k in range(24):
            r = random.Random(k); gota(c, r.uniform(0, 1080), (r.uniform(0, 1900) + t * 200) % 1900, .8, "#90e0ef")
        hud(c, 540, 860, "¿SABES QUÉ ES", 90, u=seg(t, 0, .3), st=8); hud(c, 540, 980, "LO MÁS BONITO?", 90, YEL, u=seg(t, .2, .5), st=8)
        return c.fin()
    k = ease(seg(t, tn - .3, tm)); c = C("#ffd6a5"); c.cam(lerp(260, 520, k), lerp(1000, 820, k), lerp(1.4, 1.0, k), f=f); campo(c, t, 1); casita(c, -80)
    emilio(c, 220, G - 60, 1.0, p=pose(aR=(10, 0)), cara="miedo" if t > tn else "triste", mira=1, maleta=True)
    nx = lerp(1500, 700, ease(seg(t, tc, tn + .4)))
    nube(c, nx, 380, 1.2, "#8d99ae")
    if t > tn + .4: c.rect(400, 470, 1000, G - 60, fill=(76, 201, 240, int(60 * seg(t, tn + .4, tm)))); lluvia(c, t, 460, 960, 480, G - 60, 30)
    if t > tm - .3: hud(c, 540, 1600, "¡SOLO SOBRE SU MILPA!", 74, YEL, u=seg(t, tm - .3, tm), rot=-3, st=8)
    return c.fin()

def e4(t, u, d, w, f):
    ts = wt(w, "Suscríbete", .1); tg = wt(w, "gotas", d * .4); tsa = wt(w, "saladas", d * .55); tq = wt(w, "quién", d * .85)
    c = C("#a9def9"); c.cam(lerp(420, 340, u), 1000, 1.4, f=f); campo(c, t, .3, cielo="#8d99ae"); casita(c, -80)
    lluvia(c, t, -400, 1200, 300, G - 60, 60)
    emilio(c, 420, G - 60, 1.0, p=pose(aR=(10, 0), aL=(-160, -20)), cara="miedo" if t < tq else "llora", mira=-1 if t > tq else 1, maleta=True)
    if t > tq: amparo(c, 0, G - 60, 1.0, p=pose(aR=(-160, -40), aL=(160, 40)), cara="llora", mira=1)
    if t < tg:
        hud(c, 540, 300, "SUSCRÍBETE", 100, u=seg(t, 0, .3), st=8); hud(c, 540, 410, "Y BENDICE A TU MAMÁ", 62, YEL, u=seg(t, .2, .5))
    if t > tsa - .3: hud(c, 540, 1600, "¡SALADAS!", 110, AGUA, u=seg(t, tsa - .3, tsa), rot=-3, st=9)
    if t > tq: burbuja(c, 300, 640, "¿amá...?", 50, tail=(-60, 110), u=seg(t, tq, tq + .3))
    return c.fin()

def e5(t, u, d, w, f):
    tso = wt(w, "Soltó", .3); ta = wt(w, "abrazó", d * .3); tp = wt(w, "primera", d * .7); tll = wt(w, "llorar", d * .85)
    k = ease(seg(t, ta, tp)); c = C("#a9def9"); c.cam(lerp(300, 260, k), lerp(1000, 960, k), lerp(1.3, 1.7, k), f=f)
    campo(c, t, lerp(.3, 0, seg(t, ta, d)), cielo="#a9def9"); casita(c, -80)
    lluvia(c, t, -400, 1200, 300, G - 60, 50)
    for j in range(3): c.arc(560, 900, 420 + j * 40, 200, 340, ("#ff595e", "#ffca3a", "#8ac926")[j], 14) if t > tp else None
    ex = lerp(420, 300, ease(seg(t, 0, ta)))
    if t < ta: emilio(c, ex, G - 60, 1.0, p=caminar(t, 2, 20), cara="llora", mira=-1)
    else: emilio(c, 300, G - 60, 1.0, p=pose(aR=(-100, -60), aL=(-100, -60)), cara="llora", mira=-1)
    amparo(c, 200, G - 60, 1.0, p=pose(aR=(100, 60), aL=(100, 60)) if t > ta else pose(aR=(-60, -40)), cara="llora", mira=1)
    mx = lerp(470, 560, seg(t, tso, tso + .5)); c.rect(mx - 50, G - 140, mx + 50, G - 60, fill="#8d5524", out=INK, wd=4, r=8)
    if t > tp: hud(c, 540, 1560, "POR PRIMERA VEZ", 84, "#fff", u=seg(t, tp, tp + .3), rot=-3, st=8)
    if t > tll: hud(c, 540, 1670, "LA VIO LLORAR", 92, YEL, u=seg(t, tll, tll + .3), rot=-3, st=8)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("lagrimas", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("lagrimas", ESC, POST)
