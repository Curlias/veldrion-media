import sys, math, random
from dosd import *
INK, WALL, WALL2, FLOOR, YEL = "#2b2118", "#cfe8ff", "#b3d7f5", "#d9a066", "#ffd600"
KEV, MAM, HER, PAP = "#e53935", "#43a047", "#ec407a", "#3949ab"
G = 1300
POST = None

def cuarto(c, t, tele=True):
    c.rect(-900, -500, 2000, G, fill=WALL); c.rect(-900, -500, 2000, 380, fill=WALL2)
    for k in range(-5, 12): c.line([(k * 150, 380), (k * 150, G)], "#c4e0fa", 5)
    c.rect(-900, G, 2000, 2600, fill=FLOOR); c.line([(-900, G), (2000, G)], INK, 7)
    if tele:
        c.rect(560, 700, 940, 960, fill="#20242e", out=INK, wd=8, r=14)
        ph = int(t * 6) % 3; col = ("#ff7043", "#7c4dff", "#26c6da")[ph]
        c.rect(585, 725, 915, 935, fill=col, r=8)
        c.text(750, 830, "NIVEL 99", 40, "#ffffff", stroke=4, sc=INK)
        c.rect(600, 960, 900, 1300, fill="#8d6e63", out=INK, wd=6)

def cocina(c, t):
    c.rect(-900, -500, 2000, G, fill="#fff1c9"); c.rect(-900, -500, 2000, 380, fill="#ffe39a")
    for k in range(-6, 14):
        for j in range(4): c.rect(k * 120, 420 + j * 110, k * 120 + 110, 520 + j * 110, out="#f3d27a", wd=3)
    c.rect(-900, G, 2000, 2600, fill="#c98b5a"); c.line([(-900, G), (2000, G)], INK, 7)
    c.rect(150, 1020, 950, 1060, fill="#8b5a2b", out=INK, wd=6); c.line([(190, 1060), (190, G)], INK, 9); c.line([(910, 1060), (910, G)], INK, 9)

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    """texto fijo en pantalla (coordenadas de 1080x1920), sin importar la cámara"""
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def kevin(c, x, y, s=1.0, p=None, cara="neutral", mira=1, control=True):
    q = palito(c, x, y, s, INK, wd=11 * min(1, s * 2 + .3), p=p, cara=cara, mira=mira, acc=("pelo",))
    nx, ny = q["neck"]; c.rect(nx - 36 * s, ny + 12 * s, nx + 36 * s, ny + 115 * s, fill=KEV, out=INK, wd=max(2, 5 * s), r=10 * s)
    if control:
        hx, hy = q["hand_r"]; mando(c, hx, hy - 6 * s, .5 * s)
    return q

def mando(c, x, y, s):
    c.rect(x - 70 * s, y - 34 * s, x + 70 * s, y + 34 * s, fill="#37474f", out=INK, wd=max(2, 5 * s), r=30 * s)
    c.circ(x - 38 * s, y, 13 * s, fill="#90a4ae"); c.circ(x + 34 * s, y - 10 * s, 9 * s, fill="#ef5350"); c.circ(x + 50 * s, y + 8 * s, 9 * s, fill="#66bb6a")

def mama(c, x, y, s=1.15, p=None, cara="neutral", mira=-1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]; c.poly([(nx - 42 * s, ny + 12 * s), (nx + 42 * s, ny + 12 * s), (nx + 76 * s, ny + 165 * s), (nx - 76 * s, ny + 165 * s)], fill=MAM, out=INK, wd=5)
    return q

def hermana(c, x, y, s=.8, p=None, cara="feliz", mira=-1):
    q = palito(c, x, y, s, INK, wd=10, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]; c.poly([(nx - 34 * s, ny + 12 * s), (nx + 34 * s, ny + 12 * s), (nx + 60 * s, ny + 120 * s), (nx - 60 * s, ny + 120 * s)], fill=HER, out=INK, wd=4)
    return q

def papa(c, x, y, s=1.2, p=None, cara="neutral", mira=-1):
    wd = 11 * min(1, s * 2 + .3)
    q = palito(c, x, y, s, INK, wd=wd, p=p, cara=cara, mira=mira, acc=("bigote",))
    nx, ny = q["neck"]; c.rect(nx - 42 * s, ny + 12 * s, nx + 42 * s, ny + 125 * s, fill=PAP, out=INK, wd=max(2, 5 * s), r=10 * s)
    return q

def frijol(c, x, y, s=1.0, rot=0):
    c.ell(x, y, 30 * s, 18 * s, fill="#6d3b1f", out=INK, wd=3); c.ell(x - 8 * s, y - 6 * s, 9 * s, 4 * s, fill="#a0643e")

def plato(c, x, y, s=1.0):
    c.ell(x, y, 180 * s, 46 * s, fill="#fafafa", out=INK, wd=5); c.ell(x, y - 4 * s, 120 * s, 28 * s, fill="#eeeeee")

def zas(c, x, y, txt, t, t0, sz=80, col="#ffffff", rot=-6):
    if t > t0: c.text(x, y, txt, sz * pop(seg(t, t0, t0 + .3)), col, stroke=8, sc=INK, rot=rot)

def e0(t, u, d, w, f):
    ta = wt(w, "voy", d * .35); tf = wt(w, "frijol", d * .8)
    k = ease(seg(t, ta, tf + .2))
    c = C(WALL); c.cam(lerp(420, 300, k), lerp(1000, 1230, k), lerp(1.3, 2.2, k), shake=10 if tf < t < tf + .5 else 2, f=f)
    cuarto(c, t)
    s = lerp(1.0, .16, k)
    kevin(c, 300, G, s, p=pose(aR=(-110, -30), aL=(-60, -40)), cara="miedo" if t > ta + .3 else "neutral", mira=1, control=k < .5)
    if k >= .5: mando(c, 360, G - 20, .5)
    mama(c, 760, G, p=pose(aR=(-130, -20)), cara="enojo", mira=-1)
    if t < ta + .5: burbuja(c, 300, 560, "¡AHORITA VOY!", 58, tail=(0, 110), u=seg(t, 0, .25))
    zas(c, 300, 1150, "¡FIUUU!", t, ta + .3, 60, YEL)
    if t > tf: c.text(300, 1060, "¿¡FRIJOL!?", 50 * pop(seg(t, tf, tf + .3)), "#ffffff", stroke=6, sc=INK)
    return c.fin()

def e1(t, u, d, w, f):
    te = wt(w, "pueblo", .4); tn = wt(w, "encoges", d * .5); tk = wt(w, "Kevin", d * .65)
    c = C(WALL); c.cam(lerp(560, 480, ease(u)), lerp(960, 1000, u), lerp(1.15, 1.3, u), f=f); cuarto(c, t)
    kevin(c, 380, G, 1.0, p=pose(aL=(-110, -30), aR=(-100, -30), lL=(12 + 6 * math.sin(t * 9), 0)), cara="feliz", mira=1)
    hud(c, 540, 330, "EN ESTE PUEBLO", 92, u=seg(t, te, te + .3))
    hud(c, 540, 450, "«AHORITA» = TE ENCOGES", 70, YEL, u=seg(t, tn - .2, tn + .2))
    hud(c, 540, 1560, "NUNCA SUELTA", 86, u=seg(t, tk, tk + .3), rot=-4)
    hud(c, 540, 1670, "EL VIDEOJUEGO", 86, YEL, u=seg(t, tk + .15, tk + .45), rot=-4)
    return c.fin()

def e2(t, u, d, w, f):
    a1 = wt(w, "Ahorita", .2); ws = [x for x in w if x[0].lower() == "ahorita"]; a2 = ws[1][1] if len(ws) > 1 else d * .3
    tc = wt(w, "control", d * .6)
    s = 1.0 if t < a1 else (.65 if t < a2 else lerp(.65, .28, ease(seg(t, a2, a2 + .5))))
    c = C(WALL); c.cam(lerp(430, 380, ease(u)), lerp(1060, 1200, ease(u)), lerp(1.35, 1.9, ease(u)), shake=7 if abs(t - a2) < .3 or abs(t - a1) < .3 else 0, f=f)
    cuarto(c, t)
    if s > .5:
        kevin(c, 380, G, s, p=pose(aR=(-110, -30), aL=(-100, -30)), cara="miedo", mira=1)
    else:
        mando(c, 400, G - 60, 1.25)
        kevin(c, 300, G, s, p=pose(aL=(-160, -10), aR=(160, 10)), cara="grita", mira=1, control=False)
    for tt, yy in ((a1, 650), (a2, 760)):
        if tt - .1 < t < tt + 1.0: burbuja(c, 260, yy, "ahorita…", 46, tail=(30, 90), u=seg(t, tt - .1, tt + .15))
    hud(c, 540, 1560, "EL CONTROL ES", 86, u=seg(t, tc, tc + .3))
    hud(c, 540, 1670, "MÁS GRANDE QUE ÉL", 80, YEL, u=seg(t, tc + .2, tc + .5))
    return c.fin()

def casita(c, x, y, s=1.0):
    c.rect(x - 230 * s, y - 330 * s, x + 230 * s, y, fill="#f8bbd0", out=INK, wd=6)
    c.poly([(x - 260 * s, y - 330 * s), (x + 260 * s, y - 330 * s), (x, y - 520 * s)], fill="#ad1457", out=INK, wd=6)
    c.line([(x - 230 * s, y - 165 * s), (x + 230 * s, y - 165 * s)], INK, 6)
    c.rect(x - 200 * s, y - 310 * s, x - 40 * s, y - 185 * s, fill="#fff8e1", out=INK, wd=4)
    c.rect(x + 40 * s, y - 145 * s, x + 200 * s, y - 20 * s, fill="#fff8e1", out=INK, wd=4)

def e3(t, u, d, w, f):
    tl = wt(w, "loco", .4); th = wt(w, "hermanita", d * .35); tm = wt(w, "metió", d * .55); tc = wt(w, "muñecas", d * .8)
    c = C(WALL); c.cam(lerp(520, 470, ease(u)), lerp(1000, 1060, ease(u)), lerp(1.2, 1.45, ease(u)), f=f)
    cuarto(c, t, tele=False)
    casita(c, 340, G, 1.0)
    k = ease(seg(t, tm - .3, tc))
    q = hermana(c, lerp(700, 560, ease(seg(t, th - .4, tm))), G, .9, p=pose(aR=(-lerp(60, 150, k), -20), aL=(30, 10)), cara="feliz", mira=-1)
    hx, hy = q["hand_r"]
    kx, ky = (lerp(hx, 220, k), lerp(hy + 30, G - 175, k)) if t > th else (900, G)
    if t > th:
        kevin(c, kx, ky, .2, p=pose(aL=(-160, -20), aR=(160, 20), lL=(30, 10), lR=(-30, 10)), cara="grita", mira=1, control=False)
    if t > tc:
        # vestido de muñeca y moño a Kevin
        c.poly([(kx - 18, ky - 45), (kx + 18, ky - 45), (kx + 28, ky - 5), (kx - 28, ky - 5)], fill="#f48fb1", out=INK, wd=3)
        c.circ(kx, ky - 98, 7, fill="#ff4081"); hud(c, 540, 1600, "LA MUÑECA NUEVA", 84, YEL, u=seg(t, tc, tc + .3), rot=-4)
        burbuja(c, 230, ky - 190, "¡NOOO!", 34, tail=(0, 60), u=seg(t, tc, tc + .2))
    if t < tl + .8: hud(c, 540, 330, "¿LO MÁS LOCO?", 100, u=seg(t, 0, .3), st=8)
    return c.fin()

def e4(t, u, d, w, f):
    tk = wt(w, "Kevin", d * .35); tp = wt(w, "paso", d * .8)
    c = C("#fff1c9")
    kk = seg(t, tk, d)
    if t < tk:
        c.cam(540, 960, 1.0, f=f); cuarto(c, t)
        kevin(c, 540, G, .2, p=caminar(t, 3), cara="grita", mira=1, control=False)
        c.rect(30, 440, 1050, 600, fill="#e53935", out=INK, wd=6, r=30); c.text(540, 520, "COMENTA", 84 * pop(seg(t, 0, .3)) + 1, "#ffffff", stroke=5, sc=INK)
        c.text(540, 680, "¿QUÉ HARÍAS TÚ?", 62, "#ffffff", stroke=6, sc=INK)
    else:
        x = lerp(-100, 520, ease(kk)); s = lerp(.22, .95, kk)
        c.cam(lerp(150, 500, ease(kk)), lerp(1180, 1000, ease(kk)), lerp(1.8, 1.15, ease(kk)), f=f); cocina(c, t)
        for j in range(4):
            px = lerp(-100, 520, ease(j / 4)) - 30
            if px < x - 40: c.circ(px, G + 10, 10, fill="#a0643e")
        plato(c, 650, 1010, .7)
        kevin(c, x, G, s, p=caminar(t, 3.2, 34), cara="feliz" if t > tp else "grita", mira=1, control=False)
        hud(c, 540, 400, "¡A CADA PASO CRECE!", 80, YEL, u=seg(t, tp, tp + .3))
    return c.fin()

def e5(t, u, d, w, f):
    tl = wt(w, "tiempo", .6); tf = wt(w, "frijol", d * .35); tpa = wt(w, "papá", d * .5); tt = wt(w, "trastes", d * .85)
    c = C("#fff1c9")
    z = lerp(1.15, 2.7, ease(seg(t, tf - .4, tpa + .2)))
    c.cam(lerp(450, 640, ease(seg(t, tf - .4, tpa))), lerp(1000, 980, ease(seg(t, tf - .4, tpa))), z, shake=8 if tpa < t < tpa + .4 else 0, f=f)
    cocina(c, t)
    mama(c, 980, G, p=pose(aR=(-120, -40), aL=(30, 10)), cara="feliz" if t < tt else "enojo", mira=-1)
    kevin(c, 380, G, 1.0, p=pose(aL=(40, 40), aR=(-120, -30)) if t > tf else pose(aL=(-150, -20), aR=(150, 20)), cara="miedo" if t > tf else "feliz", mira=1, control=False)
    plato(c, 640, 1010, .7)
    for j, (dx, dy) in enumerate(((-60, -10), (-20, 4), (50, -6), (80, 8))): frijol(c, 640 + dx, 1000 + dy, .55)
    papa(c, 600, 1004, .16, p=pose(aL=(-150, -10), aR=(150, 10)), cara="grita", mira=1)
    if t > tpa: burbuja(c, 600, 880, "¡AYUDA!", 22, tail=(0, 40), u=seg(t, tpa, tpa + .2))
    if t > tt:
        hud(c, 540, 1500, "«AHORITA LAVO", 88, u=seg(t, tt, tt + .3), rot=-3)
        hud(c, 540, 1610, "LOS TRASTES»", 88, YEL, u=seg(t, tt + .15, tt + .45), rot=-3)
    if t < tl + .5: hud(c, 540, 400, "¡A TIEMPO!", 100, YEL, u=seg(t, 0, .3), st=8)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("ahorita", ESC, None, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("ahorita", ESC, None)
