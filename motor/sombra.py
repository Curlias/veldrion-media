import sys, math, random
from dosd import *
INK, WALL, WALL2, FLOOR, GOLD = "#2b2118", "#f3dcb4", "#e9c995", "#9c6b45", "#FFD36B"
LUPE, TONO, SOM, SOM2 = "#8e3b6e", "#2e6e8e", "#6d5a7a", "#55708a"
G = 1320
POST = None

def cuarto(c, t, noche=1.0, manana=0.0, puerta=0.0):
    c.rect(-900, -500, 2000, G, fill=WALL); c.rect(-900, G, 2000, 2600, fill=FLOOR); c.line([(-900, G), (2000, G)], INK, 7)
    c.rect(-900, -500, 2000, 380, fill=WALL2)
    # ventana
    sky = (lerp(40, 255, manana), lerp(50, 200, manana), lerp(100, 140, manana))
    c.rect(700, 440, 960, 760, fill="#%02x%02x%02x" % tuple(int(v) for v in sky), out=INK, wd=7); c.line([(830, 440), (830, 760)], INK, 5)
    if manana > 0: c.circ(900, 720, 50 * manana, fill="#fff1b0")
    else:
        c.circ(760, 500, 24, fill="#fff6d0")
    # cama con don Tomás
    c.rect(220, 1080, 700, 1180, fill="#a0703f", out=INK, wd=6); c.rect(220, 990, 250, G, fill="#8b5a2b", out=INK, wd=5); c.rect(680, 1060, 700, G, fill="#8b5a2b", out=INK, wd=5)
    c.ell(300, 1050, 60, 30, fill="#ffffff", out=INK, wd=4)
    c.circ(300, 1020, 40, fill="#f1e4c8", out=INK, wd=6)
    c.poly([(330, 1060), (690, 1050), (690, 1100), (300, 1100)], fill="#7fa7c9", out=INK, wd=5)
    # buró y lámpara
    c.rect(-30, 1100, 150, G, fill="#8b5a2b", out=INK, wd=5)
    c.line([(60, 1100), (60, 980)], INK, 6); c.poly([(10, 990), (110, 990), (90, 930), (30, 930)], fill="#ffe08a", out=INK, wd=4)
    if puerta > 0:
        c.rect(-460, 560, -200, G, fill="#fff3c4"); c.glow(-330, 950, 220, (255, 230, 160), int(120 * puerta))
        c.poly([(-200, 560), (-200 + 90 * puerta, 600), (-200 + 90 * puerta, G - 20), (-200, G)], fill="#7a4a2a", out=INK, wd=6)
    else: c.rect(-460, 560, -200, G, fill="#7a4a2a", out=INK, wd=6); c.circ(-230, 950, 12, fill=GOLD)
    if noche > 0: c.rect(-900, -500, 2000, 2600, fill=(20, 20, 50, int(110 * noche)))
    c.glow(60, 960, 260, (255, 215, 140), int(lerp(110, 30, manana)))

def tomas_ojos(c, abiertos, feliz=False):
    if abiertos:
        for d in (-14, 14): c.circ(300 + d, 1012, 5, fill=INK)
        c.arc(300, 1024, 14, 20, 160, INK, 4) if feliz else None
    else:
        for d in (-14, 14): c.line([(300 + d - 7, 1012), (300 + d + 7, 1012)], INK, 4)
    c.poly([(278, 1036), (322, 1036), (300, 1046)], fill="#dddddd")

def lupe(c, x, y, s=1.1, p=None, cara="neutral", mira=1, dormida=False):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara="neutral" if dormida else cara, mira=mira, acc=("moño",), ojo="#f1e4c8" if dormida else None)
    nx, ny = q["neck"]
    if p and p.get("sit"):
        c.poly([(nx - 40 * s, ny + 10 * s), (nx + 40 * s, ny + 10 * s), (nx + 60 * s, ny + 125 * s), (nx - 60 * s, ny + 125 * s)], fill=LUPE, out=INK, wd=5)
    else:
        c.poly([(nx - 42 * s, ny + 10 * s), (nx + 42 * s, ny + 10 * s), (nx + 74 * s, ny + 160 * s), (nx - 74 * s, ny + 160 * s)], fill=LUPE, out=INK, wd=5)
    if dormida:
        hx, hy = q["head"]
        for d in (-16, 16): c.arc(hx + d * s + mira * 14 * s, hy - 10 * s, 9 * s, 20, 160, INK, 4)
    return q

def silla(c, x, y):
    c.rect(x - 70, y - 150, x + 70, y - 125, fill="#8b5a2b", out=INK, wd=5)
    c.line([(x - 60, y - 125), (x - 60, y)], INK, 7); c.line([(x + 60, y - 125), (x + 60, y)], INK, 7)
    c.rect(x - 75, y - 330, x - 55, y - 130, fill="#8b5a2b", out=INK, wd=4)

def sombra(c, x, y, s=1.8, p=None, col=SOM, acc=("moño",), mira=1):
    q = palito(c, x, y, s, col, wd=14, p=p, cara="neutral", mira=mira, acc=acc, ojo=col)
    nx, ny = q["neck"]
    if "moño" in acc: c.poly([(nx - 42 * s, ny + 10 * s), (nx + 42 * s, ny + 10 * s), (nx + 74 * s, ny + 160 * s), (nx - 74 * s, ny + 160 * s)], fill=col)
    hx, hy = q["head"]; c.circ(hx, hy, q["hr"], fill=col)
    return q

def zzz(c, x, y, t):
    for k in range(3):
        ph = (t * .8 + k / 3) % 1
        c.text(x + ph * 60, y - ph * 120, "z", 40 + 20 * ph, (255, 255, 255, int(255 * (1 - ph))), stroke=3, sc=INK)

SIT = pose(sit=True, aL=(40, 60), aR=(-40, -60))

def e0(t, u, d, w, f):
    ts = wt(w, "sombra", d * .6)
    c = C(WALL); c.cam(lerp(200, 260, ease(u)), lerp(900, 920, u), lerp(1.45, 1.2, ease(u)), f=f)
    cuarto(c, t)
    k = ease(seg(t, ts - .4, ts + .4))
    sombra(c, 120, 1020, 1.7, p=pose(aR=(-60 - 40 * k, -30), aL=(20, 10)), mira=1)
    silla(c, 60, G); lupe(c, 60, G - 150, 1.0, p=pose(sit=True, aL=(40, 60), aR=(-40, -60), tilt=18), mira=1, dormida=True)
    zzz(c, 120, 900, t); tomas_ojos(c, False)
    if t > ts: c.text(260, 1470, "SU SOMBRA", 80 * pop(seg(t, ts, ts + .3)), GOLD, stroke=7, sc=INK); c.text(260, 1560, "SIGUIÓ DESPIERTA", 66 * pop(seg(t, ts + .2, ts + .5)), "#fff", stroke=7, sc=INK)
    return c.fin()

def e1(t, u, d, w, f):
    tp = wt(w, "pueblo", .4); tt = wt(w, "terca", d * .7)
    c = C(WALL); c.cam(lerp(160, 220, ease(u)), 940, lerp(1.15, 1.3, u), f=f)
    cuarto(c, t, noche=.6)
    sombra(c, 150, 1020, 1.7, p=pose(aR=(-100, -30), aL=(20, 10)), mira=1)
    tomas_ojos(c, False)
    q = lupe(c, 60, G, 1.1, p=pose(aR=(-120, -10), aL=(20, 10)) if t > tt else pose(aR=(-80, -40), aL=(30, 20)), cara="enojo" if t > tt else "neutral", mira=-1 if t > tt else 1)
    if t > tt:
        palito(c, -260, G, 1.0, INK, wd=10, p=pose(aR=(-90, -10)), cara="triste", mira=1, acc=("pelo",))
        burbuja(c, 80, 620, "¡YO PUEDO!", 56, tail=(-20, 110), u=seg(t, tt, tt + .3))
        c.text(80, 1480, "TERCA", 90 * pop(seg(t, tt, tt + .3)), GOLD, stroke=7, sc=INK, rot=-5)
    if t > tp: c.text(200, 380, "EN ESTE PUEBLO", 66, "#fff", stroke=7, sc=INK)
    tv = wt(w, "vela", d * .5)
    if t > tv and t < tt: c.text(200, 470, "TU SOMBRA VELA CONTIGO", 48 * pop(seg(t, tv, tv + .3)), GOLD, stroke=6, sc=INK)
    return c.fin()

def e2(t, u, d, w, f):
    th = wt(w, "hijo", d * .35); tp = wt(w, "puedo", d * .85)
    c = C(WALL); c.cam(lerp(120, 100, u), lerp(980, 960, u), lerp(1.5, 1.7, ease(u)), f=f)
    cuarto(c, t)
    n = int(lerp(1, 15, ease(seg(t, 0, th))))
    c.rect(-120, 440, 140, 640, fill="#fff", out=INK, wd=5); c.rect(-120, 440, 140, 500, fill="#c62828", out=INK, wd=5)
    c.text(10, 470, "NOCHE", 30, "#fff"); c.text(10, 575, str(n), 80, INK)
    silla(c, 60, G)
    q = lupe(c, 60, G - 150, 1.0, p=pose(sit=True, aR=(-150, -30), aL=(40, 60)), cara="triste", mira=1)
    hx, hy = q["hand_r"]; c.rect(hx - 16, hy - 30, hx + 16, hy + 22, fill="#20242e", out=INK, wd=3, r=6)
    hx0, hy0 = q["head"]
    for d_ in (-16, 16): c.arc(hx0 + d_ + 14, hy0 + 6, 9, 20, 160, "#8a6a9a", 4)
    if t > th: burbuja(c, 200, 700, "déjame ir, mamá", 44, tail=(-60, 100), fill="#dff1ff", u=seg(t, th, th + .3) if t < tp - .2 else 0)
    if t > tp - .2: burbuja(c, 100, 720, "yo puedo sola", 50, tail=(-20, 100), u=seg(t, tp - .2, tp + .1))
    return c.fin()

def e3(t, u, d, w, f):
    tc = wt(w, "cansó", d * .4); tb = wt(w, "bonito", d * .9)
    c = C(WALL); c.cam(lerp(160, 200, ease(u)), lerp(940, 900, u), lerp(1.3, 1.45, ease(u)), f=f)
    cuarto(c, t)
    k = ease(seg(t, tc - .4, tc + .5))
    if k < 1: sombra(c, 150, lerp(1020, 1080, k), 1.7, p=pose(aR=(-60, -30), aL=(20, 10), lean=lerp(0, 25, k)), mira=1)
    if k > 0: sombra(c, 230, 1180, 1.5, p=pose(sit=True, aL=(10, 40), aR=(-10, -40), tilt=30), mira=1) if k >= 1 else None
    silla(c, 60, G); lupe(c, 60, G - 150, 1.0, p=pose(sit=True, aL=(40, 60), aR=(-40, -60), tilt=22), mira=1, dormida=True)
    zzz(c, 120, 900, t); tomas_ojos(c, False)
    if t > tb - .9: c.text(200, 400, "¿LO MÁS BONITO?", 72 * pop(seg(t, tb - .9, tb - .6)), "#fff", stroke=7, sc=INK)
    return c.fin()

def e4(t, u, d, w, f):
    to = wt(w, "otra", d * .25); tt = wt(w, "Toño", d * .5); tm = wt(w, "manejó", d * .7)
    c = C(WALL); c.cam(lerp(160, 60, ease(seg(t, tt - .3, d))), lerp(920, 940, u), lerp(1.35, 1.1, ease(seg(t, tt - .3, d))), f=f)
    cuarto(c, t, puerta=seg(t, tt - .6, tt))
    a = ease(seg(t, to - .3, to + .5))
    sombra(c, 150, 1020, 1.7, p=pose(aR=(-60, -30), aL=(20, 10)), mira=1)
    if a > 0: sombra(c, 340, 1020, 1.75 * a, p=pose(aL=(60, 40), aR=(-30, -10)), col=SOM2, acc=("pelo",), mira=-1)
    silla(c, 60, G); lupe(c, 60, G - 150, 1.0, p=pose(sit=True, aL=(40, 60), aR=(-40, -60), tilt=22), mira=1, dormida=t < tt)
    if t > tt:
        k = ease(seg(t, tt, tt + .8)); q = palito(c, lerp(-330, -200, k), G, 1.2, INK, wd=11, p=caminar(t, 1.2, 16) if k < 1 else pose(), cara="feliz", mira=1, acc=("pelo",))
        nx, ny = q["neck"]; c.rect(nx - 40 * 1.2, ny + 12 * 1.2, nx + 40 * 1.2, ny + 125 * 1.2, fill=TONO, out=INK, wd=5, r=10)
        c.rect(nx - 140, G - 90, nx - 60, G, fill="#5d4037", out=INK, wd=4, r=8)
    tomas_ojos(c, False)
    if t > tm: c.text(60, 1480, "6 HORAS", 90 * pop(seg(t, tm, tm + .3)), GOLD, stroke=7, sc=INK, rot=-4); c.text(60, 1570, "MANEJANDO", 66, "#fff", stroke=7, sc=INK, rot=-4)
    return c.fin()

def e5(t, u, d, w, f):
    tl = wt(w, "Lupe", d * .45); td = wt(w, "durmió", d * .9)
    c = C(WALL); c.cam(lerp(-20, 20, u), 940, lerp(1.15, 1.25, ease(u)), f=f)
    cuarto(c, t)
    sombra(c, 150, 1020, 1.7, p=pose(aR=(-60, -30), aL=(20, 10)), mira=1)
    sombra(c, 330, 1020, 1.75, p=pose(aR=(-60, -30), aL=(60, 40)), col=SOM2, acc=("pelo",), mira=-1)
    silla(c, 60, G)
    q = palito(c, 60, G - 150, 1.15, INK, wd=11, p=pose(sit=True, aR=(-100, -10), aL=(40, 60)), cara="feliz", mira=1, acc=("pelo",))
    nx, ny = q["neck"]; c.rect(nx - 40, ny + 12, nx + 40, ny + 120, fill=TONO, out=INK, wd=5, r=10)
    # Lupe en el sillón
    c.rect(-480, 1150, -160, G, fill="#b5651d", out=INK, wd=6, r=20); c.rect(-480, 1080, -440, G, fill="#b5651d", out=INK, wd=6, r=14)
    dorm = t > td
    lupe(c, -310, G - 160, .95, p=pose(sit=True, aL=(40, 60), aR=(-40, -60), tilt=20 if dorm else 0), cara="feliz", mira=1, dormida=dorm)
    if dorm: zzz(c, -260, 860, t)
    if tl < t < td + .4: burbuja(c, -110, 680, "quédate tú, mijo", 46, tail=(-60, 110), u=seg(t, tl, tl + .3))
    k = seg(t, .05, .35)
    if k > 0 and t < tl:
        c.rect(-330, 380, 370, 530, fill="#c62828", out=INK, wd=6, r=30); c.text(20, 455, "SUSCRÍBETE", 80 * pop(k), "#fff", stroke=5, sc=INK)
    tomas_ojos(c, False)
    return c.fin()

def e6(t, u, d, w, f):
    ta = wt(w, "apretó", d * .3); tv = wt(w, "vieja", d * .55); tb = wt(w, "Bendice", d * .7)
    c = C(WALL); c.cam(lerp(320, 300, u), lerp(1000, 950, u), lerp(1.7, 1.2, ease(seg(u, .25, .7))), f=f)
    cuarto(c, t, noche=0, manana=ease(seg(t, 0, 1.5)))
    c.glow(830, 600, 380, (255, 220, 150), 90)
    tomas_ojos(c, True, feliz=t > tv)
    silla(c, 470, G)
    lupe(c, 470, G - 150, 1.0, p=pose(sit=True, aL=(40, 60), aR=(-130, -20)), cara="llora" if t > tv else "feliz", mira=-1)
    if t > ta:
        c.line([(340, 1080), (400, 1110)], INK, 10); c.circ(400, 1110, 14, fill="#f1e4c8", out=INK, wd=4)
        c.glow(400, 1110, 60, (255, 220, 120), 120)
    if t > tv - .6: burbuja(c, 260, 820, "descansaste, vieja", 46, tail=(30, 110), u=seg(t, tv - .6, tv - .3))
    if t > tb:
        c.text(300, 1460, "BENDICE A", 60 * pop(seg(t, tb, tb + .3)), GOLD, stroke=7, sc=INK)
        c.text(300, 1545, "QUIEN TE CUIDA", 60 * pop(seg(t, tb + .2, tb + .5)), "#fff", stroke=7, sc=INK)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("sombra", ESC, None, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("sombra", ESC, None)
