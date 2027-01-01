import sys, math, random
from dosd import *
INK, LIN, ROJO = "#05060d", "#e8ecf5", "#ff3b3b"
SOFI, MAMA = "#7b6cf6", "#e07a5f"
G = 1300
POST = post_terror

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def canica(c, x, y, r=22, t=0.0, brillo=1.0, col=(120, 200, 255)):
    if brillo > 0:
        c.circ(x, y, r * 4, fill=col + (int(35 * brillo),)); c.circ(x, y, r * 2.2, fill=col + (int(60 * brillo),))
    c.circ(x, y, r, fill="#%02x%02x%02x" % col, out=LIN, wd=2)
    a = t * 9; c.arc(x, y, r * .6, math.degrees(a), math.degrees(a) + 140, "#ffffff", 4)
    c.circ(x - r * .35, y - r * .35, r * .22, fill="#fff")

def sofi(c, x, y, s=1.0, p=None, cara="neutral", mira=1):
    q = palito(c, x, y, s, LIN, wd=10, p=p, cara=cara, mira=mira, acc=("pelo",))
    nx, ny = q["neck"]; c.rect(nx - 38 * s, ny + 12 * s, nx + 38 * s, ny + 120 * s, fill=SOFI, out=LIN, wd=4, r=12 * s)
    hx, hy = q["head"]; c.poly([(hx - 44 * s, hy - 10 * s), (hx - 52 * s, hy + 60 * s), (hx - 26 * s, hy + 36 * s)], fill=LIN); c.poly([(hx + 44 * s, hy - 10 * s), (hx + 52 * s, hy + 60 * s), (hx + 26 * s, hy + 36 * s)], fill=LIN)
    return q

def mama(c, x, y, s=1.05, p=None, cara="feliz", mira=-1):
    q = palito(c, x, y, s, LIN, wd=10, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]; c.poly([(nx - 40 * s, ny + 12 * s), (nx + 40 * s, ny + 12 * s), (nx + 62 * s, ny + 160 * s), (nx - 62 * s, ny + 160 * s)], fill=MAMA, out=LIN, wd=4)
    return q

def pasillo(c, t, puerta_abre=0.0):
    c.rect(-1400, -1400, 2800, G, fill="#141a2e")
    for k in range(-6, 14): c.line([(k * 160, 300), (k * 160, G)], "#1b2340", 6)
    c.rect(620, 520, 960, G, fill="#0b0e1a", out="#3a4670", wd=6)
    if puerta_abre < 1: c.rect(620, 520, lerp(960, 640, puerta_abre), G, fill="#2a324f", out="#3a4670", wd=6)
    c.circ(920, 940, 12, fill="#8d99ae")
    c.rect(-1400, G, 2800, 3000, fill="#0d1120"); c.line([(-1400, G), (2800, G)], "#3a4670", 5)
    for k in range(-8, 16): c.line([(k * 140, G), (k * 140 - 200, 3000)], "#151b30", 4)

def reloj(c, sx, sy, txt="3:00 AM", u=1.0):
    hud(c, sx, sy, txt, 70, ROJO, u=u, st=6)

def tac(c, t, t0, x, y, n=3):
    for k in range(n):
        tk = t0 + k * .45
        if t > tk: hud(c, x + k * 150, y - k * 40, "TAC", 58, "#ffffff", u=seg(t, tk, tk + .2), rot=8 - k * 6, st=6)

def e0(t, u, d, w, f):
    tn = wt(w, "noche", .3); tr = wt(w, "rueda", d * .4); tp = wt(w, "puerta", d * .85)
    x = lerp(260, 760, ease(seg(t, .0, tp)))
    c = C("#141a2e"); c.cam(lerp(420, 720, ease(seg(t, 0, tp))), 1180, lerp(2.0, 1.6, u), shake=2, f=f); pasillo(c, t)
    canica(c, x, G - 22, 24, t, brillo=1)
    for k in range(4): c.circ(x - 60 - k * 50, G - 22, 10 - k * 2, fill=(120, 200, 255, 60 - k * 12))
    reloj(c, 540, 330, u=seg(t, 0, .3))
    tac(c, t, .4, 260, 1600)
    if t > tp: hud(c, 540, 480, "¡SOLA HASTA MI PUERTA!", 66, u=seg(t, tp, tp + .3), st=7)
    return c.fin()

def cuarto(c, t, noche=True):
    c.rect(-1400, -1400, 2800, G, fill="#1a2138" if noche else "#3b4a75")
    c.rect(720, 520, 980, 780, fill="#0b0e1a" if noche else "#8fb3ff", out="#5c6ea8", wd=6); c.line([(850, 520), (850, 780)], "#5c6ea8", 4)
    if noche: c.circ(920, 580, 30, fill="#dfe7ff")
    c.rect(-1400, G, 2800, 3000, fill="#121728"); c.line([(-1400, G), (2800, G)], "#5c6ea8", 5)

def bote(c, x, y, s=1.0):
    c.poly([(x - 70 * s, y - 180 * s), (x + 70 * s, y - 180 * s), (x + 56 * s, y), (x - 56 * s, y)], fill="#4a5578", out=LIN, wd=4)
    for k in range(3): c.line([(x - 30 * s + k * 30 * s, y - 150 * s), (x - 26 * s + k * 26 * s, y - 20 * s)], "#2b3352", 5)

def e1(t, u, d, w, f):
    ts = wt(w, "Sofi", .4); tf = wt(w, "fantasmas", d * .45); tt = wt(w, "tiré", d * .7); tb = wt(w, "basura", d * .85)
    c = C("#3b4a75"); c.cam(lerp(520, 560, u), 1020, 1.45, f=f); cuarto(c, t, noche=False)
    q = sofi(c, 380, G, 1.05, p=pose(aR=(-130 if t < tt else -60, -20), aL=(40, 10)), cara="feliz" if t < tt else "neutral", mira=1)
    bote(c, 820, G)
    if t < tt: canica(c, q["hand_r"][0] + 10, q["hand_r"][1] - 20, 18, t, .4)
    else:
        k = seg(t, tt, tt + .6); canica(c, lerp(q["hand_r"][0], 820, k), lerp(q["hand_r"][1], G - 180, k) - 260 * math.sin(k * math.pi), 18, t, .4 * (1 - k))
    hud(c, 540, 300, "SOFI", 110, u=seg(t, ts - .2, ts + .1), st=8)
    hud(c, 540, 420, "NO CREE EN FANTASMAS", 60, "#b8c0ff", u=seg(t, tf - .3, tf), st=6)
    if t > tb: hud(c, 540, 1650, "¡A LA BASURA!", 96, "#ffffff", u=seg(t, tb, tb + .3), rot=-4, st=8)
    return c.fin()

def e2(t, u, d, w, f):
    te = wt(w, "tres", .3); tt = wt(w, "tac", d * .3); to = wt(w, "otra", d * .7)
    c = C("#141a2e")
    if t < to - .3:
        c.cam(540, 1060, 1.35, f=f); cuarto(c, t)
        c.rect(120, 1100, 620, 1200, fill="#3d348b", out=LIN, wd=4, r=10); c.rect(100, 1020, 140, G, fill="#2b2d42", out=LIN, wd=3)
        sofi(c, 330, 1090, .9, p=pose(sit=True, aL=(150, 10), aR=(-150, -10)), cara="miedo" if t > tt else "neutral", mira=1)
        reloj(c, 540, 330, u=seg(t, 0, .3))
        tac(c, t, tt, 560, 880)
    else:
        k = ease(seg(t, to - .3, to + .4)); c.cam(760, lerp(1100, 1220, k), lerp(1.4, 2.2, k), shake=8 if t < to + .3 else 2, f=f); pasillo(c, t, puerta_abre=1)
        canica(c, 790, G - 24, 24, t, brillo=1)
        hud(c, 540, 1650, "¡OTRA VEZ AHÍ!", 96, ROJO, u=seg(t, to, to + .3), rot=-4, st=8)
    return c.fin()

def escalera(c, t):
    c.rect(-1400, -1400, 2800, 3000, fill="#10141f")
    for k in range(10):
        x0 = 60 + k * 80; y0 = 1500 - k * 100
        c.rect(x0, y0, 1400, y0 + 100, fill="#1f2740", out="#3a4670", wd=4)
    c.rect(760, 220, 960, 560, fill="#070910", out="#3a4670", wd=5)  # hueco del ático

def e3(t, u, d, w, f):
    tl = wt(w, "raro", .4); tg = wt(w, "grabé", d * .3); te = wt(w, "escaleras", d * .6); ta = wt(w, "ático", d * .85)
    if t < tl + .5:
        c = C("#1a0000"); c.cam(540, 960, 1.0 + .1 * u, shake=3, f=f); c.rect(-200, -200, 1400, 2200, fill="#1a0000")
        for k in range(16):
            a = k * math.pi / 8 - t * .6; c.poly([(540, 960), (540 + 1600 * math.cos(a), 960 + 1600 * math.sin(a)), (540 + 1600 * math.cos(a + .2), 960 + 1600 * math.sin(a + .2))], fill="#3a0a0a")
        hud(c, 540, 900, "¿LO MÁS RARO?", 110, ROJO, u=seg(t, 0, .3), st=9)
        return c.fin()
    c = C("#10141f"); c.cam(560, 960, 1.0, f=f); escalera(c, t)
    k = seg(t, tg + .2, ta); st = min(9, int(k * 10)); fr = k * 10 - st
    x = 100 + st * 80 + fr * 80; y = 1500 - st * 100 - 24 - (fr > .7) * (fr - .7) / .3 * 100
    canica(c, x, y, 24, t, brillo=1)
    # marco de cámara del celular
    c.rect(60, 180, 1020, 1740, out="#ffffff", wd=4, r=20)
    if int(t * 2) % 2 == 0: c.circ(140, 260, 18, fill=ROJO)
    c.text(230, 260, "REC", 40, "#ffffff", font=FM)
    c.text(860, 260, "03:07", 40, "#ffffff", font=FM)
    if t > te: hud(c, 540, 1640, "¡RODÓ HACIA ARRIBA!", 84, ROJO, u=seg(t, te, te + .3), rot=-4, st=8)
    return c.fin()

def atico(c, t):
    c.rect(-1400, -1400, 2800, 3000, fill="#0a0c14")
    c.poly([(-400, 700), (540, 160), (1500, 700)], fill="#121626", out="#262d48", wd=6)
    for k in range(-3, 9): c.line([(k * 160, 560), (540, 160)], "#1c2238", 4)
    c.rect(-1400, G, 2800, 3000, fill="#151a2b"); c.line([(-1400, G), (2800, G)], "#3a4670", 5)

def caja(c, x, y, s=1.0):
    c.rect(x - 140 * s, y - 160 * s, x + 140 * s, y, fill="#6b4f2c", out=LIN, wd=4); c.line([(x - 140 * s, y - 110 * s), (x + 140 * s, y - 110 * s)], "#4a361e", 6)
    c.text(x, y - 60 * s, "ABUELO", 34 * s, "#d8c3a5")

def e4(t, u, d, w, f):
    ts = wt(w, "seguí", .2); tc = wt(w, "caja", d * .35); tn = wt(w, "nota", d * .6); tj = wt(w, "juega", d * .75)
    c = C("#0a0c14"); k = ease(seg(t, tn - .2, tn + .4)); c.cam(lerp(500, 700, k), lerp(1050, 1120, k), lerp(1.3, 1.9, k), f=f); atico(c, t)
    q = sofi(c, 300, G, 1.0, p=pose(aR=(-80, -10), aL=(20, 10)), cara="miedo", mira=1)
    hx, hy = q["hand_r"]; c.poly([(hx, hy), (1100, hy - 260), (1100, hy + 200)], fill=(255, 240, 190, 40))
    c.rect(hx - 10, hy - 14, hx + 30, hy + 14, fill="#8d99ae", out=LIN, wd=2)
    caja(c, 760, G)
    for j in range(7): r = random.Random(j); canica(c, 680 + r.uniform(0, 160), G - 170 - r.uniform(0, 20), 12, t, .2, col=((255, 120, 120), (120, 255, 160), (255, 220, 120), (120, 200, 255))[j % 4])
    canica(c, lerp(400, 600, seg(t, 0, tc)), G - 22, 22, t, brillo=1)
    if t > tn:
        a = pop(seg(t, tn, tn + .3)); c.rect(760 - 150 * a, 980 - 60 * a, 760 + 150 * a, 980 + 60 * a, fill="#f2e6c9", out="#8a7a5a", wd=3, r=4)
        if a > .9: c.text(760, 965, "juega conmigo,", 28, "#3b2a1e", font=FG); c.text(760, 1005, "mija", 28, "#3b2a1e", font=FG)
    if t > tj: hud(c, 540, 1650, "«JUEGA CONMIGO, MIJA»", 66, ROJO, u=seg(t, tj, tj + .3), rot=-3, st=8)
    return c.fin()

def e5(t, u, d, w, f):
    tr = wt(w, "Rodé", .2); td = wt(w, "dos", d * .3); tm = wt(w, "mamá", d * .45); ta = wt(w, "abuelo", d * .7); tc = wt(w, "Comenta", d * .85)
    warm = seg(t, tm - .3, tm + .8)
    c = C("#0a0c14"); c.cam(lerp(540, 560, u), 1080, 1.35, f=f); atico(c, t)
    if warm > 0: c.circ(300, 1000, 600, fill=(255, 190, 110, int(70 * warm)))
    q = sofi(c, 540, G, .95, p=pose(aR=(-40, -20), aL=(20, 10), lean=20), cara="feliz" if t > td else "neutral", mira=1)
    # canica de ida
    k1 = seg(t, tr, tr + 1.0); canica(c, lerp(600, 1200, k1), G - 20, 20, t, brillo=1 - k1)
    # regresan dos
    for j, col in enumerate(((120, 200, 255), (255, 200, 120))):
        k2 = seg(t, td - .6 + j * .15, td + .4 + j * .15)
        if k2 > 0: canica(c, lerp(1200, 660 + j * 60, ease(k2)), G - 20, 20, t + j, brillo=1, col=col)
    if t > tm - .3:
        mama(c, 290, G, 1.05, p=pose(aR=(-30, -20), aL=(30, 10)), cara="feliz", mira=1)
        burbuja(c, 480, 700, "así jugaba tu abuelo", 34, tail=(-160, 110), u=seg(t, tm, tm + .3))
    if t > td: hud(c, 540, 330, "¡REGRESARON DOS!", 80, "#ffd166", u=seg(t, td, td + .3), st=8)
    if t > tc: hud(c, 540, 1650, "COMENTA: ¿TÚ JUGARÍAS?", 64, "#ffffff", u=seg(t, tc, tc + .3), rot=-3, st=8)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("canicas", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("canicas", ESC, POST)
