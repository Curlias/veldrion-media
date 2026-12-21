import sys, math
from dosd import *
BG, INK, RED, WALL, FLOOR = "#0a0d18", "#e8ecf5", "#ff2a3a", "#161c31", "#0e1220"
G = 1120
CX0, CX1, CY0 = 120, 430, 560   # clóset

def closet(c, ab=0.0, ojos=0.0, col_ojo=(235, 240, 255)):
    c.rect(CX0 - 14, CY0 - 14, CX1 + 14, G, fill="#232b47", out="#3b4670", wd=8)
    c.rect(CX0, CY0, CX1, G, fill="#000")
    w = (CX1 - CX0) * (1 - .82 * ease(ab))
    c.poly([(CX0, CY0), (CX0 + w, CY0 + 30 * ab), (CX0 + w, G - 10 * ab), (CX0, G)], fill="#2a3355", out="#4a5683", wd=6)
    if w > 40: c.circ(CX0 + w - 28, 850, 9, fill="#9aa3c5")
    if ojos > 0:
        a = int(255 * cl(ojos)); ex = (CX0 + w + CX1) / 2
        c.glow(ex, 760, 70, (255, 40, 60), int(70 * cl(ojos)))
        for d in (-17, 17): c.ell(ex + d, 760, 9, 5, fill=col_ojo + (a,)); c.circ(ex + d, 760, 2.5, fill=(255, 40, 60, a))
    return CX0 + w

def cuarto(c, t, ab=0.0, ojos=0.0, ventana_perro=False, dia=False):
    c.rect(-400, 160, 1500, G, fill="#1d2848" if dia else WALL); c.rect(-400, G, 1500, 2200, fill=FLOOR); c.line([(-400, G), (1500, G)], "#2a3352", 6)
    # ventana
    c.rect(560, 380, 860, 640, fill="#2b4a7a" if dia else "#0a1830", out="#3b4670", wd=10)
    c.line([(710, 380), (710, 640)], "#3b4670", 8); c.line([(560, 510), (860, 510)], "#3b4670", 8)
    if not dia: c.glow(800, 440, 60, (190, 205, 255), 60); c.circ(800, 440, 26, fill="#dfe6ff")
    if ventana_perro:
        perro(c, 630, 625, .55, INK, dormido=True)
    closet(c, ab, ojos)
    # cama
    c.rect(600, 960, 1060, 1050, fill="#2a3150", out="#4a5683", wd=6, r=10); c.rect(600, 1050, 620, G, fill="#4a5683"); c.rect(1040, 1050, 1060, G, fill="#4a5683")
    c.rect(990, 900, 1060, 960, fill="#4a5683", r=8)
    # buró con celular
    c.rect(470, 1000, 570, G, fill="#2a3150", out="#4a5683", wd=5)

def cel_buro(c, t, rec=True):
    c.rect(500, 950, 540, 1000, fill="#20242e", out="#9fb4ff", wd=3, r=6)
    if rec and int(t * 2) % 2 == 0: c.circ(520, 965, 6, fill=RED)

def dormido(c, t):
    c.ell(780, 945, 170, 40, fill="#3b4670", out="#5a6798", wd=5)
    c.circ(965, 925, 38, fill="#11141f", out=INK, wd=8)
    for d in (-12, 12): c.line([(965 + d - 7, 922), (965 + d + 7, 922)], INK, 4)
    zz = (t * .8) % 1
    c.text(1000 + 30 * zz, 860 - 80 * zz, "z", 40 + 20 * zz, (200, 210, 240, int(255 * (1 - zz))))

def perro(c, x, y, s=1.0, col=INK, cola=0.0, dormido=False):
    w = 9 * s
    if dormido:
        c.ell(x, y - 30 * s, 70 * s, 30 * s, out=col, wd=w); c.circ(x + 70 * s, y - 40 * s, 26 * s, out=col, wd=w)
        c.ell(x + 62 * s, y - 62 * s, 9 * s, 14 * s, fill=col); return
    c.line([(x - 60 * s, y - 70 * s), (x + 50 * s, y - 70 * s)], col, w)
    for dx in (-55, -35, 30, 50): c.line([(x + dx * s, y - 70 * s), (x + (dx + 6) * s, y)], col, w)
    a = math.radians(-60 + 35 * math.sin(cola))
    c.line([(x - 60 * s, y - 70 * s), (x - 60 * s - 45 * s * math.cos(a), y - 70 * s + 45 * s * math.sin(a))], col, w)
    c.line([(x + 50 * s, y - 70 * s), (x + 70 * s, y - 105 * s)], col, w)
    c.circ(x + 82 * s, y - 120 * s, 26 * s, fill="#11141f", out=col, wd=w)
    c.ell(x + 70 * s, y - 145 * s, 9 * s, 16 * s, fill=col); c.circ(x + 90 * s, y - 124 * s, 5 * s, fill=col); c.circ(x + 108 * s, y - 112 * s, 6 * s, fill=col)

def e0(t, u, d, w, f):
    c = C(BG); ab = .08 + .5 * seg(t, wt(w, "mañanas") - .2, d - .1)
    c.cam(lerp(560, 300, ease(u)), lerp(900, 840, u), lerp(1.15, 1.7, ease(u)), shake=3 if t < .4 else 0, f=f)
    cuarto(c, t, ab=ab, ojos=0); dormido(c, t)
    return c.fin()

def e1(t, u, d, w, f):
    c = C(BG); c.cam(lerp(620, 520, ease(u)), lerp(860, 960, ease(u)), lerp(1.3, 2.6, ease(seg(u, .2, 1))), f=f)
    cuarto(c, t)
    if t < wt(w, "dormí", d * .7):
        palito(c, 560, G, 1.15, INK, p=pose(aR=(70, 40), aL=(20, 10)), cara="neutral", mira=-1)
        cel_buro(c, t, rec=t > wt(w, "grabando", d * .5))
    else:
        dormido(c, t); cel_buro(c, t)
    return c.fin()

def pantalla(c, t, d):
    c.rect(-200, 0, 1300, 2000, fill="#000")
    c.rect(150, 420, 930, 1500, fill="#0d1117", out="#3a4256", wd=14, r=50)
    c.rect(190, 520, 890, 1400, fill="#061a0e")

def mini(c, ab, perro_x=None, cola=0.0):
    # cuarto en visión nocturna dentro del teléfono
    g = "#7dff9a"
    c.rect(190, 1220, 890, 1400, fill="#0a2a14"); c.line([(190, 1220), (890, 1220)], "#2d6b3c", 4)
    c.rect(260, 760, 520, 1220, fill="#000", out="#2d6b3c", wd=6)
    w_ = 260 * (1 - .82 * ease(ab))
    c.poly([(260, 760), (260 + w_, 785 * 1 + 0 * ab), (260 + w_, 1210), (260, 1220)], fill="#0f3a1e", out="#3f8f55", wd=5)
    c.rect(600, 1120, 880, 1200, fill="#0f3a1e", out="#3f8f55", wd=4)
    if perro_x is not None: perro(c, perro_x, 1220, .7, g, cola=cola)

def hud(c, t, t0):
    s = int(t0 + t); c.text(540, 470, f"03:{4 + s // 60:02d}:{s % 60:02d}", 34, "#ffffff", font=FM)
    if int(t * 2) % 2 == 0: c.circ(250, 470, 10, fill=RED); c.text(300, 470, "REC", 26, RED, font=FM)

def e2(t, u, d, w, f):
    c = C("#000"); zt = seg(t, wt(w, "tres") - .2, d)
    c.cam(540, lerp(960, 1000, zt), lerp(1.0, 1.35, ease(zt)), f=f)
    pantalla(c, t, d); ab = seg(t, wt(w, "empezó"), d + .6) * .6
    mini(c, ab); hud(c, t, 0) if t > wt(w, "tres") else c.text(540, 470, "▶ VIDEO", 34, "#ffffff", font=FM)
    return c.fin()

def e3(t, u, d, w, f):
    c = C("#000"); c.cam(540, 1050, lerp(1.35, 1.5, u), f=f)
    pantalla(c, t, d); px = lerp(330, 700, ease(seg(t, wt(w, "salió") - .1, d)))
    mini(c, .6 + .4 * ease(u), perro_x=px, cola=t * 14); hud(c, t, 6)
    return c.fin()

def e4(t, u, d, w, f):
    c = C(BG); tp = wt(w, "patio", d * .8)
    miedo = t > wt(w, "acordé", d * .5)
    if t < tp: c.cam(lerp(700, 640, u), 930, 1.35, f=f)
    else: c.cam(710, 520, lerp(2.0, 2.3, seg(t, tp, d)), shake=6 if t - tp < .5 else 2, f=f)
    cuarto(c, t, ab=.15 * seg(t, tp, d), ventana_perro=True, dia=False)
    palito(c, 760, G, 1.15, INK, p=pose(aL=(30, 30), aR=(-30, -30), lean=-6) if miedo else pose(aR=(70, 40)), cara="miedo" if miedo else "feliz", mira=-1, acc=("telefono",))
    return c.fin()

def e5(t, u, d, w, f):
    c = C(BG); c.cam(lerp(420, 380, ease(u)), lerp(900, 770, ease(u)), lerp(1.4, 2.8, ease(u)), shake=5 if t < .4 else 1.5, f=f)
    cuarto(c, t, ab=.5 + .2 * u, ojos=seg(t, .1, .5))
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("closet", ESC, post_terror, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("closet", ESC, post_terror)
