import sys, math, random
from dosd import *
INK, IN1, IN2, OUT1, OUT2, WOOD, GOLD = "#2b2118", "#F6DDA8", "#EFC98A", "#7E9BD1", "#5F7DB8", "#8B5A2B", "#FFD36B"
ROSA, RAMI = "#B0306A", "#2E6E8E"
G = 1300
DX = 540  # la puerta divide: adentro a la izquierda, afuera a la derecha

def casa(c, t, abre=0.0, candado=1.0, luzf=0.0):
    # adentro (cálido)
    c.rect(-900, -600, DX, G, fill=IN1); c.rect(-900, G, DX, 2600, fill=IN2)
    c.rect(-260, 560, -40, 800, fill="#fff6e0", out=INK, wd=6); c.circ(-150, 650, 40, fill="#d9b48a", out=INK, wd=4); c.text(-150, 760, "RAMIRO", 26, INK)
    c.rect(-560, 900, -300, G, fill="#A0703F", out=INK, wd=6); c.line([(-560, 990), (-300, 990)], INK, 4)
    # afuera (noche)
    c.rect(DX, -600, 2000, G, fill=OUT2); c.rect(DX, G, 2000, 2600, fill="#4A5F8A")
    r = random.Random(2)
    for k in range(30): c.circ(DX + 40 + r.uniform(0, 900), r.uniform(-500, 600), r.uniform(2, 5), fill="#fffbe6")
    c.circ(1250, 200, 60, fill="#FFF6D0")
    # muro y marco
    c.rect(DX - 30, 380, DX + 30, G, fill="#C9A27A", out=INK, wd=6)
    if luzf > 0: c.glow(DX, 860, 420, (255, 230, 150), int(140 * luzf))
    # puerta: abre girando hacia adentro (se angosta)
    w_ = lerp(250, 40, ease(abre))
    c.rect(DX - w_ / 2, 540, DX + w_ / 2, G, fill=WOOD, out=INK, wd=7)
    if abre < .5:
        c.rect(DX - w_ / 2 + 30, 580, DX + w_ / 2 - 30, 880, out=INK, wd=4); c.rect(DX - w_ / 2 + 30, 930, DX + w_ / 2 - 30, G - 40, out=INK, wd=4)
    if candado > 0:
        a = int(255 * candado)
        for k in range(5):
            y = 620 + k * 140; sw = math.sin(t * 2 + k) * 8
            c.line([(DX - 140, y + sw), (DX - 10, y + 60 - sw), (DX - 140, y + 120 + sw)], (90, 60, 40, a), 14)
        c.circ(DX - 70, 930, 34, fill=(70, 70, 80, a), out=INK, wd=5); c.rect(DX - 84, 930, DX - 56, 960, fill=(30, 30, 35, a))

def rosa(c, x, y, s=1.15, p=None, cara="neutral", mira=1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]
    c.poly([(nx - 46 * s, ny + 10 * s), (nx + 46 * s, ny + 10 * s), (nx + 80 * s, ny + 160 * s), (nx - 80 * s, ny + 160 * s)], fill=ROSA, out=INK, wd=5)
    return q

def ramiro(c, x, y, s=1.2, p=None, cara="neutral", mira=-1, bebe=True):
    q = palito(c, x, y, s, INK, wd=11, p=p or pose(aL=(-75, -55), aR=(-60, -70)), cara=cara, mira=mira, acc=("pelo",))
    nx, ny = q["neck"]
    c.rect(nx - 40 * s, ny + 10 * s, nx + 40 * s, ny + 130 * s, fill=RAMI, out=INK, wd=5, r=10)
    if bebe:
        bx, by = q["hand_l"]; bebe_(c, bx, by - 10 * s, s)
    return q

def bebe_(c, x, y, s):
    c.ell(x, y, 60 * s, 34 * s, fill="#F9C6D3", out=INK, wd=4); c.circ(x - 40 * s, y - 14 * s, 24 * s, fill="#f1e4c8", out=INK, wd=4)
    c.arc(x - 40 * s, y - 10 * s, 9 * s, 20, 160, INK, 3)

def e0(t, u, d, w, f):
    tn = wt(w, "no", d * .7); tc = wt(w, "tocar", d * .4)
    c = C(IN1); c.cam(lerp(560, 540, u), lerp(900, 880, u), lerp(1.25, 1.45, ease(u)), shake=7 if t > tn else 3 if t < .5 else 0, f=f)
    casa(c, t)
    k = int(t * 4) % 2
    ramiro(c, 760, G, p=pose(aL=(-75, -55), aR=(-140 if k else -110, -20)), cara="triste", mira=-1)
    if t < tn + .2: c.text(760, 450, "TOC TOC", 64, "#fff", stroke=6, sc=INK, rot=8 if k else -8)
    pull = math.sin(t * 9) * 8 if t > tc else 0
    rosa(c, 300, G, p=pose(aR=(80, 10), aL=(100, 20), lean=-12 + pull), cara="miedo" if t > tn else "llora", mira=1)
    if t > tn: c.text(540, 360, "NO SE ABRE", 90 * pop(seg(t, tn, tn + .3)), "#fff", stroke=8, sc=INK)
    c.text(540, 1480, "5 AÑOS", 80 * pop(seg(t, 0, .3)), GOLD, stroke=7, sc=INK)
    return c.fin()

def e1(t, u, d, w, f):
    c = C("#3E5590"); c.cam(540, lerp(980, 940, u), lerp(1.0, 1.1, u), f=f)
    c.rect(-200, -200, 1300, 2200, fill="#3E5590"); c.rect(-200, 1250, 1300, 2200, fill="#4A5F8A")
    tp = wt(w, "perdonaste", d * .8)
    for j, x in enumerate((180, 540, 900)):
        c.rect(x - 160, 760, x + 160, 1250, fill=("#E7B98A", "#D9A3A3", "#B9C98A")[j], out=INK, wd=6)
        c.poly([(x - 190, 770), (x, 600), (x + 190, 770)], fill="#9C4A33", out=INK, wd=6)
        op = j == 1 and t > tp
        c.rect(x - 55, 1030, x + 55, 1250, fill="#FFE39A" if op else WOOD, out=INK, wd=5)
        if op:
            c.glow(x, 1140, 150, (255, 230, 150), 120)
            palito(c, x - 20, 1250, .7, INK, wd=9, p=pose(aR=(120, 30), aL=(-120, -30)), cara="feliz", mira=1, acc=("moño",))
            palito(c, x + 30, 1250, .75, INK, wd=9, p=pose(aR=(-120, -30), aL=(120, 30)), cara="feliz", mira=-1, acc=("pelo",))
    c.text(540, 330, "EN ESTE PUEBLO", 74, "#fff", stroke=7, sc=INK)
    tt = wt(w, "solo", d * .4)
    if t > tt: c.text(540, 440, "LA PUERTA SOLO ABRE", 58 * pop(seg(t, tt, tt + .3)), GOLD, stroke=6, sc=INK)
    if t > tp: c.text(540, 520, "SI YA PERDONASTE", 58 * pop(seg(t, tp, tp + .3)), GOLD, stroke=6, sc=INK)
    return c.fin()

def e2(t, u, d, w, f):
    tr = wt(w, "reza", d * .6); tt = wt(w, "tráemelo", d * .85)
    c = C(IN1); c.cam(lerp(-60, -140, u), 930, lerp(1.25, 1.4, ease(u)), f=f)
    casa(c, t)
    if t < tr:
        q = rosa(c, -20, G, p=pose(aL=(-30, -110), aR=(30, 110)), cara="enojo", mira=-1)
        c.text(-120, 400, "ORGULLOSA", 62 * pop(seg(t, .2, .5)), "#fff", stroke=6, sc=INK, rot=-6)
        if t > wt(w, "fue", d * .4): c.text(-150, 470 + 0, "", 10, INK)
    else:
        c.rect(-900, -600, 2000, 2600, fill=(20, 25, 60, 90))
        c.glow(-150, 650, 120, (255, 220, 150), 60)
        rosa(c, -40, G - 80, p=pose(sit=True, aL=(170, -20), aR=(-170, 20)), cara="llora", mira=-1)
        burbuja(c, -130, 470, "Señor, tráemelo", 48, tail=(80, 110), u=seg(t, tt - .3, tt))
    return c.fin()

def e3(t, u, d, w, f):
    tk = wt(w, "tocaron", .5); tb = wt(w, "bebé", d * .4); tm = wt(w, "manija", d * .7); tn = wt(w, "nada", d * .9)
    c = C(IN1); c.cam(lerp(740, 470, ease(seg(t, tb, tm))), 880, lerp(1.4, 1.2, ease(seg(t, tb, tm))), shake=8 if t > tn else 0, f=f)
    casa(c, t)
    ramiro(c, 760, G, cara="neutral", mira=-1)
    if t < tb + .3: c.text(760, 430, "TOC TOC", 64, "#fff", stroke=6, sc=INK)
    if t > tb: c.text(lerp(740, 470, ease(seg(t, tb, tm))) + 120, 1450, "¡UNA BEBÉ!", 70 * pop(seg(t, tb, tb + .3)), GOLD, stroke=6, sc=INK)
    x = lerp(-200, 330, ease(seg(t, tk, tb)))
    pull = math.sin(t * 12) * 10 if t > tm else 0
    rosa(c, x, G, p=caminar(t, 2.4, 26) if t < tb else pose(aR=(85, 10), aL=(100, 20), lean=-16 + pull), cara="feliz" if t < tm else ("miedo" if t > tn else "grita"), mira=1)
    return c.fin()

def e4(t, u, d, w, f):
    tp = wt(w, "perdonado", d * .4); te = wt(w, "ella", d * .85)
    c = C(IN1)
    if t < tp:
        c.cam(820, 860, 1.5, f=f); casa(c, t)
        q = ramiro(c, 760, G, cara="feliz", mira=-1)
        c.glow(760, 900, 220, (255, 220, 150), 70)
        c.text(820, 380, "¿LO MÁS FUERTE?", 62 * pop(seg(t, 0, .3)), "#fff", stroke=7, sc=INK)
    else:
        zz = ease(seg(t, tp, te)); c.cam(lerp(820, 380, zz), lerp(860, 900, zz), lerp(1.5, 1.7, zz), shake=5 if t > te else 0, f=f); casa(c, t)
        ramiro(c, 760, G, cara="feliz", mira=-1); c.glow(760, 900, 220, (255, 220, 150), 70)
        rosa(c, 330, G, p=pose(aR=(40, 40), aL=(-40, -40), tilt=-8), cara="triste", mira=1)
        if t > tp + .3: c.text(lerp(820, 380, zz), 400, "ÉL YA PERDONÓ", 56, GOLD, stroke=6, sc=INK)
        if t > te: c.text(380, 1240, "LA CERRABA ELLA", 56 * pop(seg(t, te, te + .3)), "#fff", stroke=7, sc=INK, rot=-4)
    return c.fin()

def e5(t, u, d, w, f):
    c = C(IN1); c.cam(lerp(420, 470, u), lerp(900, 860, u), lerp(1.5, 1.8, ease(u)), f=f)
    casa(c, t, candado=lerp(1, .7, u))
    q = rosa(c, 360, G, p=pose(aR=(130, 10), aL=(30, 10), lean=6), cara="llora", mira=1)
    k = seg(t, .05, .35)
    if k > 0:
        c.rect(230, 410, 710, 510, fill="#D2232E", out=INK, wd=6, r=30); c.text(470, 460, "SUSCRÍBETE", 60 * pop(k), "#fff", stroke=5, sc=INK)
    tb = wt(w, "bendice", d * .3)
    if t > tb:
        c.text(470, 1170, "BENDICE", 64 * pop(seg(t, tb, tb + .3)), GOLD, stroke=6, sc=INK); c.text(470, 1240, "A TU FAMILIA", 56 * pop(seg(t, tb, tb + .3)), GOLD, stroke=6, sc=INK)
    return c.fin()

def e6(t, u, d, w, f):
    ta = wt(w, "abrió", d * .3); td = wt(w, "dio", d * .55); tr = wt(w, "llama", d * .8)
    c = C(IN1)
    ab = ease(seg(t, ta - .3, ta + .5))
    c.cam(lerp(430, 540, ab), lerp(880, 900, ab), lerp(1.6, 1.25, ab), f=f)
    casa(c, t, abre=ab, candado=1 - seg(t, ta - .5, ta), luzf=ab)
    if t < ta - .3: burbuja(c, 430, 520, "Perdóname tú a mí, hijo", 38, tail=(10, 120), u=seg(t, 0, .25))
    gv = ease(seg(t, td - .2, td + .5))
    rx = lerp(760, 600, ab)
    q = ramiro(c, rx, G, p=pose(aL=(lerp(-110, -90, gv), -40), aR=(-80, -60)), cara="feliz", mira=-1, bebe=gv < .5)
    rq = rosa(c, lerp(330, 430, ab), G, p=pose(aR=(lerp(40, 100, gv), 40), aL=(lerp(-40, 100, gv), 30)) if ab > 0 else pose(aR=(130, 10), aL=(30, 10)), cara="llora" if ab < 1 else "feliz", mira=1)
    if gv >= .5:
        hx, hy = rq["hand_r"]; bebe_(c, hx - 10, hy - 6, 1.15)
    if t > tr:
        c.text(540, 360, "SE LLAMA ROSA", 80 * pop(seg(t, tr, tr + .3)), "#fff", stroke=7, sc=INK)
        for k in range(6):
            yy = 900 - ((t - tr) * 120 + k * 90) % 500; c.text(380 + k * 60, yy, "♥", 50, "#E0457B")
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("puerta", ESC, None, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("puerta", ESC, None)
