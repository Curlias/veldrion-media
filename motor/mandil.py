import sys, math, random
from dosd import *
INK, WALL, WALL2, FLOOR, GOLD = "#2b2118", "#fbe8d3", "#f2c6a0", "#8d5b3a", "#ffd166"
PIL_, KAR, HIJ, MAND = "#6a4c93", "#2a9d8f", "#457b9d", "#e63946"
G = 1300
POST = post_papel

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def comedor(c, t, noche=False):
    c.rect(-1400, -800, 2800, G, fill=WALL); c.rect(-1400, 950, 2800, G, fill=WALL2); c.line([(-1400, 950), (2800, 950)], INK, 5)
    c.rect(-1400, G, 2800, 3000, fill=FLOOR); c.line([(-1400, G), (2800, G)], INK, 7)
    c.rect(860, 420, 1140, 720, fill="#1d3557" if noche else "#a8dadc", out=INK, wd=7)
    c.line([(1000, 420), (1000, 720)], INK, 5); c.line([(860, 570), (1140, 570)], INK, 5)
    c.rect(80, 1080, 1000, 1115, fill="#7f4f24", out=INK, wd=6, r=8)
    for x in (120, 960): c.rect(x - 14, 1115, x + 14, G, fill="#5c3a1a", out=INK, wd=4)
    c.rect(-200, 380, -40, 560, fill="#fff3", out=INK, wd=5)  # cuadro
    c.text(-120, 470, "✝", 70, INK)

def cocina(c, t):
    c.rect(-1400, -800, 2800, G, fill="#fff1d6"); c.rect(-1400, -800, 2800, 380, fill="#ffd6a5")
    for k in range(-10, 18):
        for j in range(3): c.rect(k * 110, 900 + j * 100, k * 110 + 100, 990 + j * 100, out="#f6c38b", wd=3)
    c.rect(-1400, G, 2800, 3000, fill="#b07d56"); c.line([(-1400, G), (2800, G)], INK, 7)
    c.rect(560, 980, 980, G, fill="#adb5bd", out=INK, wd=7)  # estufa
    c.rect(560, 960, 980, 990, fill="#6c757d", out=INK, wd=5)
    for x in (640, 780, 900): c.circ(x, 1150, 26, fill="#495057", out=INK, wd=4)
    c.ell(700, 900, 110, 20, fill="#8d0801", out=INK, wd=5); c.rect(590, 900, 810, 960, fill="#8d0801", out=INK, wd=5)  # cazuela
    for k in range(3):
        ph = (t * .6 + k / 3) % 1; c.circ(680 + (k - 1) * 40, 860 - ph * 180, 14 + 22 * ph, fill=(255, 255, 255, int(150 * (1 - ph))))
    c.rect(-600, 300, -300, 600, fill="#bde0fe", out=INK, wd=6)  # ventanita

def mandil(c, x, y, s=1.0, ang=0.0):
    c.poly([(x - 55 * s, y), (x + 55 * s, y), (x + 70 * s, y + 140 * s), (x - 70 * s, y + 140 * s)], fill=MAND, out=INK, wd=4 * s)
    for k in range(4):
        fx, fy = x + (k - 1.5) * 30 * s, y + 60 * s + (k % 2) * 40 * s
        for a in range(0, 360, 72): c.circ(fx + 9 * s * math.cos(math.radians(a + ang)), fy + 9 * s * math.sin(math.radians(a + ang)), 6 * s, fill="#fff")
        c.circ(fx, fy, 5 * s, fill=GOLD)

def pilar(c, x, y, s=1.1, p=None, cara="enojo", mira=1, con_mandil=True):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]; c.poly([(nx - 42 * s, ny + 12 * s), (nx + 42 * s, ny + 12 * s), (nx + 78 * s, ny + 168 * s), (nx - 78 * s, ny + 168 * s)], fill=PIL_, out=INK, wd=5)
    if con_mandil: mandil(c, nx, ny + 45 * s, s * .8)
    return q

def karla(c, x, y, s=1.0, p=None, cara="triste", mira=-1, con_mandil=False, mand_u=1.0):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("pelo",))
    nx, ny = q["neck"]; c.poly([(nx - 38 * s, ny + 12 * s), (nx + 38 * s, ny + 12 * s), (nx + 70 * s, ny + 160 * s), (nx - 70 * s, ny + 160 * s)], fill=KAR, out=INK, wd=5)
    hx, hy = q["head"]; c.line([(hx - 40 * s, hy - 10 * s), (hx - 50 * s, hy + 60 * s)], INK, 14 * s); c.line([(hx + 40 * s, hy - 10 * s), (hx + 50 * s, hy + 60 * s)], INK, 14 * s)
    if con_mandil: mandil(c, nx, ny + 45 * s + (1 - mand_u) * -120 * s, s * .8)
    return q

def hincada(c, x, y, s=1.0, mira=1, t=0, luz=1.0):
    """Karla hincada, manos juntas"""
    c.glow(x, y - 200 * s, 260 * s, (255, 220, 140), int(120 * luz))
    hip = (x, y - 70 * s); knee = (x + mira * 70 * s, y - 10 * s); c.line([hip, knee, (x - mira * 20 * s, y)], INK, 11 * s)
    neck = (x + mira * 10 * s, hip[1] - 125 * s); c.line([hip, neck], INK, 11 * s)
    c.poly([(neck[0] - 38 * s, neck[1] + 12 * s), (neck[0] + 38 * s, neck[1] + 12 * s), (neck[0] + 66 * s, neck[1] + 150 * s), (neck[0] - 66 * s, neck[1] + 150 * s)], fill=KAR, out=INK, wd=5)
    hand = (neck[0] + mira * 70 * s, neck[1] + 10 * s)
    c.line([(neck[0], neck[1] + 20 * s), (neck[0] + mira * 45 * s, neck[1] + 60 * s), hand], INK, 10 * s)
    hx, hy = neck[0] + mira * 14 * s, neck[1] - 48 * s
    c.line([(hx - 40 * s, hy - 10 * s), (hx - 50 * s, hy + 60 * s)], INK, 14 * s); c.line([(hx + 40 * s, hy - 10 * s), (hx + 50 * s, hy + 60 * s)], INK, 14 * s)
    c.circ(hx, hy, 44 * s, fill="#f1e4c8", out=INK, wd=9 * s); c.arc(hx, hy, 40 * s, 200, 340, INK, 9 * s)
    for d in (-16, 16): c.arc(hx + d * s + mira * 12 * s, hy - 4 * s, 8 * s, 20, 160, INK, 4 * s)
    c.ell(hx + mira * 40 * s + 10 * s * math.sin(t), hy + 26 * s, 5 * s, 8 * s, fill="#4aa3ff")

def uva(c, x, y, r=15): c.circ(x, y, r, fill="#6a994e", out=INK, wd=3)

def e0(t, u, d, w, f):
    tn = wt(w, "nunca", .3); to = wt(w, "oyó", d * .6); tr = wt(w, "rezar", d * .8)
    c = C(WALL); k = ease(seg(t, 0, d))
    c.cam(lerp(440, 500, k), lerp(980, 1000, k), lerp(1.5, 1.2, k), f=f); cocina(c, t)
    hincada(c, 470, G, 1.05, mira=1, t=t, luz=.6 + .4 * math.sin(t * 2) ** 2)
    pilar(c, 230, G, p=pose(aR=(-40, -80), aL=(-60, -40), lean=6), cara="miedo" if t > to else "enojo", mira=1)
    hud(c, 540, 330, "NUNCA QUISO", 96, u=seg(t, tn - .2, tn + .1), st=8)
    hud(c, 540, 450, "A SU NUERA", 84, GOLD, u=seg(t, tn + .3, tn + .6), st=8)
    if t > tr: burbuja(c, 520, 720, "Diosito…", 44, tail=(-20, 100), u=seg(t, tr, tr + .3))
    return c.fin()

def e1(t, u, d, w, f):
    tq = wt(w, "quiero", d * .2); tp = wt(w, "probaba", d * .45); th = wt(w, "lado", d * .7); tg = wt(w, "gusta", d * .9)
    c = C(WALL); k = ease(seg(t, tp - .3, th))
    c.cam(lerp(420, 560, k), lerp(980, 1020, k), lerp(1.3, 1.45, k), f=f); comedor(c, t)
    pilar(c, 360, G, p=pose(aR=(-lerp(30, 120, seg(t, tp - .3, tp)), -50), aL=(30, 10)), cara="enojo", mira=1)
    karla(c, 760, G, p=pose(aR=(-30, -20), aL=(30, 10)), cara="feliz" if t < th else "triste", mira=-1)
    px = lerp(600, lerp(520, 680, ease(seg(t, th - .2, th + .4))), 1)
    c.ell(px, 1068, 90, 20, fill="#fff", out=INK, wd=4); c.ell(px, 1060, 62, 12, fill="#6f1d1b")
    if t > tq - .6: hud(c, 540, 330, "JAMÁS DICE «TE QUIERO»", 66, u=seg(t, tq - .6, tq - .3))
    if t > tg - .7: burbuja(c, 420, 720, "a mi hijo así no le gusta", 38, tail=(0, 100), u=seg(t, tg - .7, tg - .4))
    return c.fin()

def e2(t, u, d, w, f):
    tk = wt(w, "Karla", d * .25); te = wt(w, "encerró", d * .4); tp = wt(w, "Pilar", d * .65); tr = wt(w, "reclamarle", d * .9)
    c = C(WALL)
    c.cam(lerp(320, 620, ease(u)), 1000, 1.2, f=f); comedor(c, t, noche=True)
    c.rect(820, 700, 1000, G, fill="#5c3a1a", out=INK, wd=6)  # puerta de la cocina
    kx = lerp(500, 910, ease(seg(t, 0, te)))
    if t < te + .1: karla(c, kx, G, p=caminar(t, 2, 26), cara="llora", mira=1)
    else: c.rect(820, 700, 1000, G, fill="#3e2510", out=INK, wd=6); c.text(910, 980, "¡PAM!", 60 * pop(seg(t, te + .1, te + .4)), GOLD, stroke=5, sc=INK)
    px = lerp(120, 700, ease(seg(t, tp - .3, d)))
    pilar(c, px, G, p=caminar(t, 2.2, 30) if t > tp - .3 else pose(aL=(-40, -60), aR=(-30, -60)), cara="enojo", mira=1)
    c.text(910, 640, "31 DIC", 44, INK)
    return c.fin()

def e3(t, u, d, w, f):
    tb = wt(w, "bonito", .5); tk = wt(w, "hincada", d * .25); td = wt(w, "Diosito", d * .45); tm = wt(w, "mamá", d * .65); tq = wt(w, "quererla", d * .9)
    c = C(WALL)
    if t < tk - .2:
        c.cam(540, 960, 1.0, f=f); cocina(c, t); c.rect(-1400, -800, 2800, 3000, fill=(30, 20, 10, 170))
        hud(c, 540, 400, "¿LO MÁS BONITO?", 92, u=seg(t, 0, .3), st=8)
    else:
        k = ease(seg(t, tk - .2, d))
        c.cam(lerp(540, 470, k), lerp(1000, 1060, k), lerp(1.1, 1.55, k), f=f); cocina(c, t)
        hincada(c, 520, G, 1.05, mira=1, t=t)
        if t > td - .2: burbuja(c, 470, 720, "yo no tuve mamá…", 40, tail=(-10, 90), u=seg(t, td - .2, td + .1))
        if t > tm + .3: burbuja(c, 470, 610, "que mi suegra me deje quererla", 30, u=seg(t, tm + .3, tm + .6))
        pilar(c, 240, G, p=pose(aR=(-20, -100), aL=(-30, -90)), cara="llora" if t > tq else "miedo", mira=1)
    return c.fin()

def e4(t, u, d, w, f):
    ts = wt(w, "Suscríbete", .1); tq = wt(w, "quitó", d * .5); tm = wt(w, "madre", d * .9)
    c = C(WALL); k = ease(seg(t, tq - .4, tm))
    c.cam(lerp(330, 340, k), lerp(980, 960, k), lerp(1.2, 1.55, k), f=f); cocina(c, t)
    hincada(c, 460, G, 1.05, mira=1, t=t, luz=.5)
    pilar(c, 200, G, p=pose(aR=(-lerp(20, 60, k), -lerp(40, 100, k)), aL=(lerp(20, 60, k), lerp(40, 100, k))), cara="llora", mira=1, con_mandil=t < tq)
    if t > tq:
        q = ease(seg(t, tq, tq + 1.2)); mandil(c, 260 + 110 * q, 1010 - 40 * math.sin(q * math.pi), .9, ang=t * 20)
        c.glow(300 + 110 * q, 1060, 120, (255, 210, 140), int(120 * q))
    if t < tq - .2:
        hud(c, 540, 330, "SUSCRÍBETE", 96, u=seg(t, 0, .3), st=8); hud(c, 540, 440, "Y BENDICE A TU FAMILIA", 60, GOLD, u=seg(t, .15, .45))
    if t > tm - .3: hud(c, 540, 1600, "ERA DE SU MAMÁ", 84, GOLD, u=seg(t, tm - .3, tm), rot=-3, st=8)
    return c.fin()

def e5(t, u, d, w, f):
    ta = wt(w, "amarró", d * .15); tb = wt(w, "bajito", d * .5); tm = wt(w, "mamá", d * .8)
    c = C(WALL); k = ease(seg(t, tb - .3, d))
    c.cam(lerp(420, 400, k), lerp(980, 960, k), lerp(1.4, 1.75, k), f=f); cocina(c, t)
    mu = ease(seg(t, 0, ta + .4))
    abr = ease(seg(t, tb - .3, tb + .3))
    karla(c, lerp(470, 440, abr), G, p=pose(aR=(-lerp(20, 110, abr), -40 * abr), aL=(30, 10)), cara="llora" if t < tm else "feliz", mira=-1, con_mandil=True, mand_u=mu)
    pilar(c, lerp(260, 330, abr), G, p=pose(aR=(-lerp(60, 110, abr), -40), aL=(-40, -60)), cara="feliz", mira=1, con_mandil=False)
    if t > tb - .2: burbuja(c, 400, 640, "aquí ya tienes mamá, mija", 36, tail=(-40, 100), u=seg(t, tb - .2, tb + .1))
    if t > tm:
        for j in range(5):
            ph = (t * .6 + j / 5) % 1; c.text(390 + math.sin(j * 2 + t) * 100, 760 - ph * 220, "♥", 44, (229, 57, 53, int(255 * (1 - ph))))
    return c.fin()

def e6(t, u, d, w, f):
    td = wt(w, "doce", d * .15); tp = wt(w, "primera", d * .3); th = wt(w, "hijo", d * .55); tk = wt(w, "Karla", d * .85)
    c = C(WALL); k = ease(seg(t, th, tk))
    c.cam(lerp(560, 600, k), lerp(980, 1000, k), lerp(1.15, 1.45, k), f=f); comedor(c, t, noche=True)
    for j in range(4):
        ph = (t * .7 + j * .3) % 1.2 / 1.2
        for a in range(0, 360, 40):
            r = 20 + ph * 90; c.circ(950 + (j - 1.5) * 60 + r * math.cos(math.radians(a)), 520 + r * math.sin(math.radians(a)), 6 * (1 - ph) + 1, fill=("#ffbe0b", "#ff006e", "#3a86ff", "#06d6a0")[j])
    pilar(c, 560, G, p=pose(aR=(-lerp(30, 90, k), -lerp(10, 30, k)) if True else None, aL=(30, 10)), cara="feliz", mira=1 if t > th else -1, con_mandil=False)
    q = palito(c, 330, G, 1.05, INK, wd=11, p=pose(aR=(-100, -40), aL=(30, 10)), cara="grita" if t > th else "feliz", mira=1, acc=("pelo",))
    nx, ny = q["neck"]; c.rect(nx - 40 * s1, ny + 12 * s1, nx + 40 * s1, ny + 118 * s1, fill=HIJ, out=INK, wd=5, r=12)
    karla(c, 790, G, p=pose(aR=(-lerp(20, 110, k), -30), aL=(30, 10)), cara="feliz", mira=-1, con_mandil=True)
    ux = lerp(lerp(560, 420, seg(t, tp, th)), 690, k); uva(c, ux + 60, 1000 - 60 * math.sin(k * math.pi), 18)
    if t > td - .3: hud(c, 540, 330, "A LAS 12…", 90, u=seg(t, td - .3, td), st=8)
    if t > tk: hud(c, 540, 1600, "¡LA PRIMERA UVA, PA' ELLA!", 62, GOLD, u=seg(t, tk, tk + .3), rot=-3, st=8)
    return c.fin()
s1 = 1.05

ESC = [e0, e1, e2, e3, e4, e5, e6]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("mandil", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("mandil", ESC, POST)
