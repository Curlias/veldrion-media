import sys, math, random
from dosd import *
INK, YEL, FUEGO = "#1b1420", "#ffd166", "#ff7b00"
POP, IZT, RIV = "#c1121f", "#fefae0", "#3a0ca3"
G = 1300
POST = post_papel

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def cielo(c, top="#22223b", bot="#f4a261"):
    for k in range(12):
        a = k / 11; col = tuple(int(lerp(int(top[i:i + 2], 16), int(bot[i:i + 2], 16), a)) for i in (1, 3, 5))
        c.rect(-1600, -900 + k * 190, 3000, -900 + (k + 1) * 190 + 2, fill=col)

def estrellas(c, n=40):
    for k in range(n):
        r = random.Random(k); c.circ(r.uniform(-600, 1700), r.uniform(-500, 600), 3, fill="#fff8e1")

def humo(c, x, y, t, s=1.0, a=170):
    for k in range(7):
        ph = (t * .25 + k / 7) % 1
        c.circ(x + math.sin(ph * 5 + k) * 40 * s + ph * 120 * s, y - ph * 420 * s, (30 + ph * 90) * s, fill=(230, 225, 220, int(a * (1 - ph))))

def popo(c, x, y, s=1.0):
    c.poly([(x - 420 * s, y), (x - 70 * s, y - 560 * s), (x + 70 * s, y - 560 * s), (x + 420 * s, y)], fill="#6d597a", out=INK, wd=6)
    c.poly([(x - 120 * s, y - 420 * s), (x - 70 * s, y - 560 * s), (x + 70 * s, y - 560 * s), (x + 120 * s, y - 420 * s), (x + 50 * s, y - 450 * s), (x, y - 410 * s), (x - 50 * s, y - 450 * s)], fill="#fff", out=INK, wd=4)

def izta(c, x, y, s=1.0):
    pts = [(x - 520 * s, y), (x - 430 * s, y - 250 * s), (x - 380 * s, y - 300 * s), (x - 330 * s, y - 250 * s), (x - 250 * s, y - 260 * s),
           (x - 120 * s, y - 360 * s), (x - 40 * s, y - 330 * s), (x + 80 * s, y - 280 * s), (x + 200 * s, y - 330 * s), (x + 300 * s, y - 280 * s), (x + 520 * s, y)]
    c.poly(pts, fill="#7d8597", out=INK, wd=6)
    c.poly([(x - 430 * s, y - 250 * s), (x - 380 * s, y - 300 * s), (x - 330 * s, y - 250 * s), (x - 250 * s, y - 260 * s), (x - 120 * s, y - 360 * s), (x - 40 * s, y - 330 * s),
            (x + 80 * s, y - 280 * s), (x + 200 * s, y - 330 * s), (x + 300 * s, y - 280 * s), (x + 250 * s, y - 230 * s), (x - 100 * s, y - 250 * s), (x - 400 * s, y - 210 * s)], fill="#fff", out=INK, wd=4)

def paisaje(c, t, fx=0.0):
    cielo(c); estrellas(c)
    izta(c, 250, G - 60, .85); popo(c, 950, G - 60, .9); humo(c, 950, G - 560, t, 1.1)
    c.rect(-1600, G - 70, 3000, 3200, fill="#386641"); c.line([(-1600, G - 70), (3000, G - 70)], INK, 6)

def penacho(c, q, s):
    hx, hy = q["head"]
    for k in range(-3, 4):
        a = math.radians(k * 16); col = ("#2a9d8f", "#e9c46a", "#e63946")[k % 3]
        c.line([(hx, hy - 30 * s), (hx + math.sin(a) * 110 * s, hy - 30 * s - math.cos(a) * 110 * s)], col, 16 * s)
    c.rect(hx - 46 * s, hy - 40 * s, hx + 46 * s, hy - 22 * s, fill="#e9c46a", out=INK, wd=3)

def popoca(c, x, y, s=1.0, p=None, cara="neutral", mira=1, antorcha=False, t=0):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira)
    nx, ny = q["neck"]; c.rect(nx - 42 * s, ny + 12 * s, nx + 42 * s, ny + 116 * s, fill=POP, out=INK, wd=5, r=8 * s)
    c.poly([(nx - 42 * s, ny + 116 * s), (nx + 42 * s, ny + 116 * s), (nx, ny + 150 * s)], fill="#fefae0", out=INK, wd=4)
    penacho(c, q, s)
    if antorcha:
        hx, hy = q["hand_r"]; c.line([(hx, hy + 30 * s), (hx, hy - 90 * s)], "#7f5539", 10 * s)
        c.circ(hx, hy - 110 * s, 60 * s, fill=(255, 160, 0, 60))
        for k in range(3): c.circ(hx + math.sin(t * 9 + k) * 6 * s, hy - 100 * s - k * 18 * s, (26 - k * 7) * s, fill=(FUEGO, "#ffb703", "#fff3b0")[k])
    return q

def princesa(c, x, y, s=1.0, p=None, cara="feliz", mira=-1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira)
    hx, hy = q["head"]; c.poly([(hx - 46 * s, hy - 10 * s), (hx - 56 * s, hy + 110 * s), (hx - 20 * s, hy + 80 * s)], fill=INK); c.poly([(hx + 46 * s, hy - 10 * s), (hx + 56 * s, hy + 110 * s), (hx + 20 * s, hy + 80 * s)], fill=INK)
    c.arc(hx, hy, 44 * s, 190, 350, INK, 14 * s)
    nx, ny = q["neck"]; c.poly([(nx - 40 * s, ny + 12 * s), (nx + 40 * s, ny + 12 * s), (nx + 70 * s, ny + 170 * s), (nx - 70 * s, ny + 170 * s)], fill=IZT, out=INK, wd=5)
    for k in range(4): c.circ(nx - 30 * s + k * 20 * s, ny + 40 * s, 6 * s, fill="#e63946")
    c.circ(hx + 30 * s, hy - 40 * s, 14 * s, fill="#ff4d6d")
    return q

def dormida(c, x, y, s=1.0):
    """princesa acostada, cabeza a la izquierda"""
    c.ell(x, y - 30 * s, 190 * s, 40 * s, fill=IZT, out=INK, wd=5)
    c.circ(x - 230 * s, y - 40 * s, 44 * s, fill="#f1e4c8", out=INK, wd=9 * s)
    c.poly([(x - 270 * s, y - 70 * s), (x - 330 * s, y + 10 * s), (x - 190 * s, y)], fill=INK)
    for d in (-16, 16): c.line([(x - 230 * s + d * s - 8 * s, y - 46 * s), (x - 230 * s + d * s + 8 * s, y - 46 * s)], INK, 5 * s)
    c.line([(x + 180 * s, y - 30 * s), (x + 300 * s, y - 20 * s)], INK, 10 * s)
    c.line([(x - 60 * s, y - 60 * s), (x + 20 * s, y - 64 * s)], INK, 10 * s)

def palacio(c, t):
    cielo(c, "#ffb4a2", "#ffe8d6")
    c.poly([(380, G - 60), (500, 640), (900, 640), (1020, G - 60)], fill="#ddb892", out=INK, wd=6)
    for k in range(6): c.line([(500 - k * 0 + 20 * k, 640 + 110 * k), (900 - 20 * k, 640 + 110 * k)], INK, 4)
    c.rect(620, 540, 780, 640, fill="#b08968", out=INK, wd=5)
    c.rect(-1600, G - 70, 3000, 3200, fill="#bc6c25"); c.line([(-1600, G - 70), (3000, G - 70)], INK, 6)

def e0(t, u, d, w, f):
    th = wt(w, "humo", d * .35); tg = wt(w, "guerrero", d * .6); td = wt(w, "dormida", d * .9)
    k = ease(seg(t, 0, d))
    c = C("#22223b"); c.cam(lerp(950, 640, k), lerp(760, 1000, k), lerp(1.9, 1.05, k), f=f); paisaje(c, t)
    if t > th: hud(c, 540, 1560, "¡TODAVÍA ECHA HUMO!", 74, YEL, u=seg(t, th, th + .3), rot=-4, st=8)
    if t > td: hud(c, 540, 1670, "Y TIENE UNA RAZÓN", 64, "#fff", u=seg(t, td, td + .3), rot=-4, st=7)
    return c.fin()

def e1(t, u, d, w, f):
    tl = wt(w, "leyenda", .5); tp = wt(w, "Popoca", d * .2); to = wt(w, "orgulloso", d * .3); ts = wt(w, "despedirse", d * .55); tj = wt(w, "juró", d * .65); ti = wt(w, "Izta", d * .9)
    c = C("#ffb4a2"); c.cam(lerp(560, 620, u), 1020, 1.4, f=f); palacio(c, t)
    px = lerp(560, 820, ease(seg(t, ts - .6, d)))
    princesa(c, 330, G - 70, 1.0, p=pose(aR=(-110, -10), aL=(30, 10)) if t > ts - .6 else pose(), cara="triste" if t > ts else "feliz", mira=1)
    popoca(c, px, G - 70, 1.05, p=caminar(t, 1.6, 22) if t > ts - .6 else pose(aR=(-30, -30)), cara="enojo" if t > to else "neutral", mira=1)
    hud(c, 540, 300, "CUENTA LA LEYENDA...", 70, YEL, u=seg(t, tl - .3, tl), st=7)
    if t > tp: hud(c, 540, 1560, "POPOCA", 100, "#fff", u=seg(t, tp, tp + .3), rot=-3, st=8)
    if t > to: hud(c, 540, 1670, "TAN ORGULLOSO QUE NI SE DESPIDIÓ", 46, YEL, u=seg(t, to, to + .3), rot=-3, st=6)
    if t > tj: burbuja(c, min(px - 20, 720), 680, "volveré por ti", 44, tail=(0, 110), u=seg(t, tj, tj + .3))
    return c.fin()

def e2(t, u, d, w, f):
    tr = wt(w, "rival", d * .2); tc = wt(w, "celoso", d * .3); tm = wt(w, "mentira", d * .55); tq = wt(w, "murió", d * .9)
    k = ease(seg(t, tm, tq + .3))
    c = C("#ffb4a2"); c.cam(lerp(520, 400, k), lerp(1020, 960, k), lerp(1.3, 1.75, k), shake=8 if tq < t < tq + .5 else 0, f=f); palacio(c, t)
    princesa(c, 330, G - 70, 1.0, p=pose(aR=(-30, -20), aL=(30, 20)) if t < tq else pose(aR=(-150, -50), aL=(150, 50)), cara="feliz" if t < tq else "llora", mira=1)
    rx = lerp(1100, 560, ease(seg(t, 0, tm)))
    q = palito(c, rx, G - 70, 1.05, INK, wd=11, p=caminar(t, 1.4, 18) if t < tm else pose(aR=(-120, -30)), cara="enojo", mira=-1, acc=("bigote",))
    nx, ny = q["neck"]; c.rect(nx - 42 * rx / rx, ny + 12, nx + 42, ny + 120, fill=RIV, out=INK, wd=5, r=8)
    if t > tc: hud(c, 540, 300, "UN RIVAL CELOSO", 84, "#c77dff", u=seg(t, tc, tc + .3), st=8)
    if t > tm: burbuja(c, min(rx, 500), 720, "Popoca murió", 42, tail=(0, 110), u=seg(t, tm, tm + .3))
    if t > tq: hud(c, 540, 1600, "¡MENTIRA!", 110, "#ff4d6d", u=seg(t, tq, tq + .3), rot=-4, st=9)
    return c.fin()

def e3(t, u, d, w, f):
    tt = wt(w, "triste", .4); tc = wt(w, "creyó", d * .35); td = wt(w, "dormida", d * .6); ts = wt(w, "siempre", d * .75)
    if t < tt + .6:
        c = C("#14213d"); c.cam(540, 960, 1.0 + .08 * u, f=f); c.rect(-200, -200, 1400, 2200, fill="#14213d"); estrellas(c, 60)
        hud(c, 540, 900, "¿LO MÁS TRISTE?", 104, u=seg(t, 0, .3), st=9)
        return c.fin()
    k = ease(seg(t, tt + .6, d))
    c = C("#22223b"); c.cam(560, lerp(1060, 1100, k), lerp(1.5, 1.8, k), f=f); cielo(c, "#22223b", "#4a4e69"); estrellas(c)
    c.rect(-1600, G - 70, 3000, 3200, fill="#3a5a40")
    c.rect(320, 1150, 820, 1230, fill="#ddb892", out=INK, wd=5)
    dormida(c, 600, 1150, 1.0)
    for j in range(9):
        r = random.Random(j); c.circ(r.uniform(320, 820), 1150 + r.uniform(-10, 10), 12, fill=("#ff4d6d", "#ffd166", "#fff")[j % 3], out=INK, wd=2)
    if t > tc and t < td: burbuja(c, 560, 820, "le creyó...", 44, u=seg(t, tc, tc + .3))
    if t > td: hud(c, 540, 1560, "SE QUEDÓ DORMIDA", 70, "#fff", u=seg(t, td, td + .3), rot=-3, st=8)
    if t > ts: hud(c, 540, 1670, "PARA SIEMPRE", 72, YEL, u=seg(t, ts, ts + .3), rot=-3, st=8)
    return c.fin()

def e4(t, u, d, w, f):
    tc = wt(w, "Comenta", .1); tp = wt(w, "Popoca", d * .5); tv = wt(w, "volvió", d * .6); te = wt(w, "despertar", d * .9)
    c = C("#22223b"); c.cam(lerp(640, 560, u), 1080, 1.35, f=f); cielo(c, "#22223b", "#4a4e69"); estrellas(c)
    c.rect(-1600, G - 70, 3000, 3200, fill="#3a5a40"); c.rect(320, 1150, 820, 1230, fill="#ddb892", out=INK, wd=5); dormida(c, 600, 1150, 1.0)
    if t > tv - .3:
        x = lerp(1200, 880, ease(seg(t, tv - .3, tv + .8)))
        popoca(c, x, G - 70 + (0 if t < tv + .8 else 60), 1.05, p=caminar(t, 2.4, 30) if t < tv + .8 else pose(aR=(-140, -30), aL=(-120, -30), lL=(90, -90), lR=(-10, 0)), cara="llora" if t > te - .4 else "feliz", mira=-1)
    if t < tp:
        hud(c, 540, 330, "COMENTA", 104, u=seg(t, 0, .3), st=8); hud(c, 540, 445, "¿CONOCÍAS ESTA LEYENDA?", 56, YEL, u=seg(t, .2, .5))
    if t > te: hud(c, 540, 1600, "NO DESPERTÓ", 96, "#fff", u=seg(t, te, te + .3), rot=-3, st=8)
    return c.fin()

def e5(t, u, d, w, f):
    tc = wt(w, "cargó", .3); tm = wt(w, "montaña", d * .25); th = wt(w, "hincó", d * .4); ta = wt(w, "antorcha", d * .55); tv = wt(w, "volcanes", d * .9)
    c = C("#22223b")
    if t < th - .2:
        k = seg(t, 0, th - .2); c.cam(lerp(300, 700, k), lerp(1100, 800, k), 1.3, f=f); cielo(c, "#22223b", "#4a4e69"); estrellas(c)
        c.poly([(-800, G + 400), (1600, 500), (2400, G + 400)], fill="#6d597a", out=INK, wd=6)
        x = lerp(200, 800, k); y = lerp(G + 70, 820, k) - 40
        popoca(c, x, y, 1.0, p=caminar(t, 1.2, 18) | dict(aL=(-90, -10), aR=(-80, -10)), cara="triste", mira=1)
        dormida(c, x + 230 * 0 + 40, y - 190, .45)
        if t > tm: hud(c, 540, 1600, "HASTA LA MONTAÑA", 82, "#fff", u=seg(t, tm, tm + .3), rot=-3, st=8)
        return c.fin()
    mor = seg(t, tv - .8, tv + .3)
    c.cam(560, lerp(1000, 900, mor), lerp(1.4, .95, mor), f=f); cielo(c); estrellas(c)
    if mor < 1:
        c.poly([(-600, G + 200), (150, 830), (950, 830), (1700, G + 200)], fill="#6d597a", out=INK, wd=6)
        c.rect(220, 760, 640, 830, fill="#ddb892", out=INK, wd=4); dormida(c, 460, 770, .7)
        popoca(c, 800, 885, .9, p=pose(aR=(-170, 10), aL=(30, 20), lL=(90, -90), lR=(-10, 0)), cara="triste", mira=-1, antorcha=t > ta - .3, t=t)
    if mor > 0:
        lay = C("#22223b"); lay.cam(c.cx, c.cy, c.z, f=f); paisaje(lay, t)
        from PIL import Image as _I
        c.im = _I.blend(c.im, lay.im, mor)
    if t > ta - .3 and mor < .5: hud(c, 540, 330, "CON UNA ANTORCHA", 78, YEL, u=seg(t, ta - .3, ta), st=8)
    if t > tv: hud(c, 540, 1600, "¡SE VOLVIERON VOLCANES!", 66, YEL, u=seg(t, tv, tv + .3), rot=-3, st=8)
    return c.fin()

def e6(t, u, d, w, f):
    td = wt(w, "dormida", d * .2); ti = wt(w, "Iztaccíhuatl", d * .35); tp = wt(w, "Popo", d * .55); th = wt(w, "humo", d * .7); ta = wt(w, "antorcha", d * .9)
    k = ease(seg(t, tp - .3, ta))
    c = C("#22223b"); c.cam(lerp(330, 900, k), lerp(980, 760, k), lerp(1.15, 1.6, k), f=f); paisaje(c, t)
    if t > ti - .3 and t < tp: hud(c, 540, 330, "IZTACCÍHUATL", 92, "#fff", u=seg(t, ti - .3, ti), st=8); hud(c, 540, 440, "«LA MUJER DORMIDA»", 58, YEL, u=seg(t, ti, ti + .3))
    if t > tp: hud(c, 540, 330, "POPOCATÉPETL", 92, "#fff", u=seg(t, tp, tp + .3), st=8)
    if t > ta - .3:
        c.circ(950, 725, 70 * (1 + .1 * math.sin(t * 8)), fill=(255, 140, 0, int(110 * seg(t, ta - .3, ta + .4))))
        hud(c, 540, 1620, "ES SU ANTORCHA", 100, YEL, u=seg(t, ta - .3, ta), rot=-3, st=9)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("volcanes", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("volcanes", ESC, POST)
