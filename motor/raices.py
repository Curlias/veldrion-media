import sys, math, random
from dosd import *
INK, SKY, SKY2, WALL, DOOR, STREET = "#2b2118", "#ff9f5a", "#ffd08a", "#f3c98b", "#7a3f22", "#5b4a6b"
CHA, PEP, ABU = "#c2185b", "#1f5fa8", "#6a3d9a"
ROOT, LEAF, LEAF2 = "#6b4423", "#2e8b3d", "#57b04a"
G = 1240

def fondo(c, t, puerta=True, carro=True):
    c.rect(-800, -400, 1900, G, fill=SKY); c.rect(-800, -400, 1900, 300, fill=SKY2)
    c.circ(880, 230, 80, fill="#fff3c4")
    c.rect(-800, G, 1900, 2600, fill="#c9a77a"); c.rect(560, G, 1900, 2600, fill=STREET); c.line([(560, G), (560, 2600)], "#3d3248", 8)
    # casa de la abuela
    c.rect(-420, 420, 520, G, fill=WALL, out=INK, wd=8)
    c.poly([(-460, 430), (50, 200), (560, 430)], fill="#b5462e", out=INK, wd=8)
    for k in range(8): c.circ(-380 + k * 120, 470, 16, fill=("#e53935", "#fdd835", "#43a047", "#1e88e5")[k % 4])
    c.line([(-400, 450), (500, 450)], INK, 3)
    if puerta:
        c.rect(40, 700, 300, G, fill="#ffe7a8", out=INK, wd=8); c.glow(170, 950, 180, (255, 230, 150), 70)
        c.poly([(40, 700), (-40, 680), (-40, G + 20), (40, G)], fill=DOOR, out=INK, wd=6)
    c.rect(-330, 640, -110, 860, fill="#ffe7a8", out=INK, wd=8); c.line([(-220, 640), (-220, 860)], INK, 6)
    if carro: auto(c, 900, G + 40)

def auto(c, x, y, puerta=0.0):
    c.rect(x - 220, y - 170, x + 220, y - 40, fill="#2a9d8f", out=INK, wd=8, r=30)
    c.poly([(x - 140, y - 170), (x - 90, y - 270), (x + 110, y - 270), (x + 170, y - 170)], fill="#2a9d8f", out=INK, wd=8)
    c.poly([(x - 110, y - 175), (x - 75, y - 250), (x + 5, y - 250), (x + 5, y - 175)], fill="#bfe3f0", out=INK, wd=5)
    c.poly([(x + 25, y - 175), (x + 25, y - 250), (x + 100, y - 250), (x + 140, y - 175)], fill="#bfe3f0", out=INK, wd=5)
    for dx in (-130, 130): c.circ(x + dx, y - 40, 46, fill="#222", out=INK, wd=6); c.circ(x + dx, y - 40, 16, fill="#bbb")

def raiz(c, x, y, u, s=1.0, seed=1, largo=260):
    """raíces que crecen desde (x,y) hacia abajo y a los lados"""
    if u <= 0: return
    r = random.Random(seed)
    for k in range(7):
        a = math.radians(r.uniform(-75, 75)); L = largo * s * r.uniform(.5, 1.0) * ease(u)
        pts = []
        for q in range(9):
            tt = q / 8; ww = math.sin(tt * 6 + k) * 18 * s
            pts.append((x + math.sin(a) * L * tt + ww * math.cos(a), y + 10 + abs(math.cos(a)) * L * tt * .55))
        c.line(pts, ROOT, max(3, 16 * s * (1 - .5 * k / 7)))

def rama(c, x, y, u, s=1.0, esferas=False):
    if u <= 0: return
    k = pop(u) * s
    c.line([(x, y), (x + 10 * k, y - 70 * k)], ROOT, 12 * k); c.line([(x + 6 * k, y - 40 * k), (x + 50 * k, y - 80 * k)], ROOT, 9 * k)
    for dx, dy, r in ((10, -100, 48), (55, -95, 38), (-30, -80, 34)): c.circ(x + dx * k, y + dy * k, r * k, fill=LEAF, out=INK, wd=4)

def tia(c, x, y, s=1.15, p=None, cara="feliz", mira=1, chongo=True, bolsa=True):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",) if chongo else ())
    hx, hy = q["neck"]; c.poly([(hx - 40 * s, hy + 20 * s), (hx + 40 * s, hy + 20 * s), (hx + 70 * s, hy + 150 * s), (hx - 70 * s, hy + 150 * s)], fill=CHA, out=INK, wd=5)
    if bolsa:
        bx, by = q["hand_r"] if mira < 0 else q["hand_l"]; c.rect(bx - 30 * s, by, bx + 30 * s, by + 50 * s, fill="#f4a261", out=INK, wd=4, r=8)
    return q

def arbolito(c, x, y, s, col, u=1.0, f=0, cara="feliz", bigote=False):
    k = s
    c.line([(x, y), (x, y - 160 * k)], ROOT, 22 * k); raiz(c, x, y, 1, .8 * k, seed=int(x))
    for j, (w_, h_) in enumerate(((190, 150), (150, 130), (105, 110))):
        yy = y - 150 * k - j * 105 * k
        c.poly([(x - w_ * k, yy), (x + w_ * k, yy), (x, yy - h_ * 1.4 * k)], fill=LEAF if j % 2 == 0 else LEAF2, out=INK, wd=6)
    # cara en el tronco del árbol
    fx, fy = x, y - 330 * k
    for d in (-28, 28): c.circ(fx + d * k, fy, 10 * k, fill=INK)
    c.arc(fx, fy + 8 * k, 26 * k, 20, 160, INK, 6 * k)
    if bigote: c.poly([(fx, fy + 22 * k), (fx - 44 * k, fy + 30 * k), (fx - 46 * k, fy + 18 * k), (fx, fy + 12 * k), (fx + 46 * k, fy + 18 * k), (fx + 44 * k, fy + 30 * k)], fill=INK)
    r = random.Random(int(x) + 3)
    cols = ("#e53935", "#fdd835", "#1e88e5", "#ffffff", "#ff7043")
    for q in range(10):
        if u * 10 < q: break
        yy = y - 170 * k - r.uniform(0, 330) * k; half = (190 - (y - 170 * k - yy) / k * .42) * k * .8
        xx = x + r.uniform(-half, half)
        c.circ(xx, yy, 18 * k, fill=cols[q % 5], out=INK, wd=3); c.circ(xx - 5 * k, yy - 5 * k, 5 * k, fill="#fff")
    if u > .9:
        st = x, y - 640 * k; c.poly([(st[0] + 40 * k * math.cos(math.radians(a)) * (1 if i % 2 == 0 else .45), st[1] + 40 * k * math.sin(math.radians(a)) * (1 if i % 2 == 0 else .45)) for i, a in enumerate(range(-90, 270, 36))], fill="#ffd600", out=INK, wd=4)
        if int(f / 6) % 2 == 0: c.glow(st[0], st[1], 70 * k, (255, 230, 100), 90)

def e0(t, u, d, w, f):
    tr = wt(w, "raíces", d * .7); th = wt(w, "tres", d * .45)
    c = C(SKY); c.cam(lerp(200, 170, u), lerp(900, 1000, ease(u)), lerp(1.55, 1.85, ease(u)), shake=6 if t > tr else 0, f=f)
    fondo(c, t)
    k = seg(t, tr - .25, tr + .35)
    tia(c, 170, G, p=pose(aL=(110, 40), aR=(-30, -10), lean=3 * math.sin(t * 6)), cara="miedo" if t > tr else "feliz", mira=1)
    raiz(c, 170, G, lerp(.45, 1.0, k), 1.2, seed=2, largo=300); rama(c, 172, 785, max(.6, k))
    burbuja(c, 250, 600, "¡YA ME VOY!", 60, tail=(-60, 110), u=seg(t, .0, .25) if t < th else 0)
    if t > th: c.text(170, 560, "+3 HORAS", 80 * pop(seg(t, th, th + .3)), "#ffffff", stroke=7, sc=INK, rot=-6)
    if t > tr: c.text(170, 1420, "¡RAÍCES!", 96 * pop(seg(t, tr, tr + .3)), "#ffd600", stroke=8, sc=INK, rot=4)
    return c.fin()

def e1(t, u, d, w, f):
    c = C(SKY); c.cam(lerp(60, 140, ease(u)), 930, lerp(1.0, 1.15, u), f=f); fondo(c, t)
    # vecino que ya es árbol (prueba de la regla)
    arbolito(c, -300, G, .55, PEP, u=0, f=f)
    tia(c, 170, G, p=pose(aL=(80 + 25 * math.sin(t * 7), 50), aR=(-40, -20)), cara="feliz", mira=-1)
    palito(c, -40, G, 1.05, INK, wd=11, p=pose(aL=(20, 10), aR=(-60, -40)), cara="neutral", mira=1, acc=("pelo",))
    raiz(c, 170, G, .25, 1.0, seed=2)
    tb = wt(w, "ya", .4)
    if t > tb: c.text(lerp(60, 140, ease(u)), 230, "EN ESTE PUEBLO", 76, "#ffffff", stroke=7, sc=INK)
    if t > wt(w, "echas", d * .4): c.text(lerp(60, 140, ease(u)), 330, "«YA ME VOY» = RAÍZ", 70 * pop(seg(t, wt(w, "echas", d * .4), wt(w, "echas", d * .4) + .3)), "#ffd600", stroke=7, sc=INK)
    tn = wt(w, "nunca", d * .7)
    if t > tn:
        c.text(170, 1430, "NUNCA SE VA", 70 * pop(seg(t, tn, tn + .3)), "#ffffff", stroke=7, sc=INK, rot=-4)
        c.text(170, 1510, "TEMPRANO", 70 * pop(seg(t, tn + .15, tn + .45)), "#ffffff", stroke=7, sc=INK, rot=-4)
    return c.fin()

def e2(t, u, d, w, f):
    tz = wt(w, "reventaron", d * .6)
    c = C(SKY); c.cam(lerp(170, 170, u), lerp(1000, 1130, ease(u)), lerp(1.5, 2.1, ease(u)), shake=8 if tz < t < tz + .5 else 0, f=f)
    fondo(c, t, carro=False)
    tia(c, 170, G, p=pose(aL=(70 + 30 * math.sin(t * 8), 40), aR=(-30, -10)), cara="grita" if int(t * 5) % 2 else "feliz", mira=1)
    raiz(c, 170, G, lerp(.3, 1.0, ease(u)), 1.4, seed=2, largo=320)
    if t < tz:
        for dx in (-34, 34): c.ell(170 + dx, G - 6, 34, 16, fill="#e63946", out=INK, wd=4)
    else:
        kk = seg(t, tz, tz + .8)
        for j, dx in enumerate((-1, 1)):
            c.ell(170 + dx * lerp(34, 300, kk), G - 6 - math.sin(kk * math.pi) * 380, 34, 16, fill="#e63946", out=INK, wd=4)
        c.text(170, 1380, "¡CRACK!", 90 * pop(seg(t, tz, tz + .3)), "#ffffff", stroke=8, sc=INK, rot=-8)
    burbuja(c, 200, 690, "¡y la comadre…!", 44, tail=(-20, 90), u=seg(t, .2, .45))
    return c.fin()

def e3(t, u, d, w, f):
    tg = wt(w, "gritarle", d * .55); tv = wt(w, "vámonos", d * .75)
    c = C(SKY); c.cam(lerp(500, 380, ease(u)), 900, lerp(1.05, 1.25, ease(u)), shake=9 if t > tv else 0, f=f)
    fondo(c, t)
    tia(c, 170, G, p=pose(aL=(70, 40), aR=(-30, -10)), cara="feliz" if t < tv else "miedo", mira=1)
    raiz(c, 170, G, 1, 1.4, seed=2, largo=320); rama(c, 175, 1000 - 220, 1.0)
    x = lerp(860, 520, ease(seg(t, .1, tg)))
    palito(c, x, G + 40, 1.2, INK, wd=11, p=caminar(t, 2.4, 26) if t < tg else pose(aL=(150, 20), aR=(-150, -20), lean=-8), cara="enojo" if t < tv else "grita", mira=-1, acc=("bigote", "sombrero", "#e9c46a"))
    if t > tv: burbuja(c, 420, 560, "¡YA VÁMONOS, CHAYO!", 50, tail=(80, 120), u=seg(t, tv - .1, tv + .25))
    if t < 1.0: c.text(lerp(500, 380, ease(u)), 300, "¿LO MÁS LOCO?", 80 * pop(seg(t, 0, .3)), "#ffffff", stroke=8, sc=INK)
    return c.fin()

def e4(t, u, d, w, f):
    tb = wt(w, "bueno", d * .5); tt = wt(w, "tamal", d * .85)
    c = C(SKY); c.cam(lerp(340, 300, u), lerp(950, 1020, ease(u)), lerp(1.15, 1.45, ease(u)), shake=5 if t > tt else 0, f=f)
    fondo(c, t)
    tia(c, 170, G, p=pose(aL=(70, 40), aR=(-30, -10)), cara="feliz", mira=1)
    raiz(c, 170, G, 1, 1.4, seed=2, largo=320); rama(c, 175, 780, 1.0)
    # la abuela ofrece tamales desde la puerta
    q = palito(c, -80, G, 1.0, INK, wd=11, p=pose(aR=(-100, 0), aL=(20, 10)), cara="feliz", mira=1, acc=("pelo",))
    grab = t > tt
    hx, hy = q["hand_r"]
    c.ell(hx + 60, hy, 70, 18, fill="#d9d9d9", out=INK, wd=4)
    for j in range(3 - (1 if grab else 0)): c.ell(hx + 30 + j * 30, hy - 14, 18, 12, fill="#e9c46a", out=INK, wd=3)
    pp = palito(c, 470, G, 1.2, INK, wd=11, p=pose(aL=(150 if grab else 30, 20), aR=(-110 if grab else -30, -10)), cara="feliz" if t > tb else "enojo", mira=-1, acc=("bigote", "sombrero", "#e9c46a"))
    if grab: px, py = pp["hand_l"]; c.ell(px, py - 10, 22, 14, fill="#e9c46a", out=INK, wd=3)
    if t > tb: burbuja(c, 430, 640, "bueno… ya me voy", 44, tail=(30, 110), u=seg(t, tb - .1, tb + .2))
    raiz(c, 470, G, seg(t, tt, d), 1.2, seed=7)
    k = seg(t, .05, .35)
    if k > 0 and t < tb + .6:
        c.rect(0, 260, 660, 400, fill="#e53935", out=INK, wd=6, r=30); c.text(330, 330, "SUSCRÍBETE", 84 * pop(k), "#ffffff", stroke=5, sc=INK)
    return c.fin()

def e5(t, u, d, w, f):
    te = wt(w, "esferas", d * .7)
    c = C(SKY); c.cam(lerp(310, 300, u), lerp(860, 820, u), lerp(1.3, 1.0, ease(seg(u, 0, .5))), f=f)
    fondo(c, t)
    deco = seg(t, wt(w, "todo", d * .5) - .4, d * .95)
    arbolito(c, 170, G, 1.0, CHA, u=deco, f=f)
    arbolito(c, 470, G, 1.0, PEP, u=deco, f=f, bigote=True)
    q = palito(c, -120, G, 1.0, INK, wd=11, p=pose(aR=(-160, -10), aL=(160, 10)), cara="feliz", mira=1, acc=("pelo",))
    if t > .2: c.text(320, 300, "EL ARBOLITO", 76 * pop(seg(t, .2, .5)), "#ffffff", stroke=8, sc=INK)
    if t > .5: c.text(320, 390, "DE LA ABUELA", 76 * pop(seg(t, .5, .8)), "#ffd600", stroke=8, sc=INK)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("raices", ESC, None, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("raices", ESC, None)
