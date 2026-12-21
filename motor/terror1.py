import sys, math
from dosd import *
BG, INK, RED, WALL, FLOOR = "#0b0e1a", "#e8ecf5", "#ff2a3a", "#151b30", "#0e1220"
G = 1120

def cuarto(c, t, ojos=0.0):
    c.rect(-400, 200, 1500, G, fill=WALL); c.rect(-400, G, 1500, 2200, fill=FLOOR); c.line([(-400, G), (1500, G)], "#2a3352", 6)
    c.rect(640, 420, 900, 700, fill="#0a1830", out="#3b4670", wd=10); c.glow(820, 500, 70, (190, 205, 255), 70); c.circ(820, 500, 34, fill="#dfe6ff")
    c.line([(770, 420), (770, 700)], "#3b4670", 8); c.line([(640, 560), (900, 560)], "#3b4670", 8)
    c.rect(70, 620, 340, G, fill="#000", out="#3b4670", wd=12)
    c.poly([(340, 620), (420, 660), (420, G + 30), (340, G)], fill="#1d2540", out="#3b4670", wd=6)
    if ojos > 0:
        a = int(255 * ojos)
        for d in (-26, 26): c.ell(200 + d, 820, 9, 5, fill=(235, 240, 255, a))
    c.rect(560, 960, 960, 1050, fill="#2a3150", out="#4a5683", wd=6, r=10); c.rect(560, 1050, 580, G, fill="#4a5683"); c.rect(940, 1050, 960, G, fill="#4a5683")
    c.rect(880, 930, 950, 975, fill="#dfe6ff", r=20)
    c.rect(460, 1010, 550, G, fill="#2a3150", out="#4a5683", wd=5)
    c.rect(470, 975, 540, 1010, fill="#05060a", out="#4a5683", wd=3, r=6)
    c.text(505, 993, "3:00" if int(t * 2) % 2 == 0 else "3 00", 24, RED, font=FM)

def e0(t, u, d, w, f):
    c = C(BG); c.cam(560, 985, lerp(1.25, 1.38, ease(u)), shake=4 if t > wt(w, "baja") else 0, f=f)
    cuarto(c, t, ojos=.55)
    asustado = t > wt(w, "baja")
    palito(c, 720, 1000, 1.2, INK, p=pose(sit=True, aL=(40, 20), aR=(-40, -20), tilt=-6), cara="miedo" if asustado else "neutral", mira=-1)
    c.rect(780, 990, 960, 1010, fill="#3f4b78", r=8)
    burbuja(c, 390, 520, "¡BAJA, MIJO!", 54, tail=(-70, 110), u=seg(t, wt(w, "baja") - .1, wt(w, "baja") + .25))
    return c.fin()

def e1(t, u, d, w, f):
    c = C(BG); c.cam(540, 985, 1.25); cuarto(c, t)
    x = lerp(660, 400, ease(seg(u, .15, 1)))
    palito(c, x, G, 1.2, INK, p=caminar(t, 1.4, 20) if u > .15 else pose(), cara="neutral", mira=-1)
    return c.fin()

X0, Y0, SW, SH, NS = 40, 640, 92, 60, 8
def escalera(c):
    c.rect(-400, 200, 1500, 2200, fill=WALL)
    pts = [(X0 - 400, Y0)]
    for k in range(NS): pts += [(X0 + k * SW, Y0 + k * SH), (X0 + (k + 1) * SW, Y0 + k * SH)]
    pts += [(X0 + NS * SW, G), (1500, G), (1500, 2200), (X0 - 400, 2200)]
    c.poly(pts, fill="#1b2238"); c.line(pts[:-3], "#4a5683", 7)
    c.line([(X0 + 30, Y0 - 200), (X0 + NS * SW + 30, G - 200)], "#4a5683", 6)
    c.rect(850, 760, 1080, G, fill="#000"); c.line([(850, G), (850, 760), (1080, 760)], "#3b4670", 10)

def pie(x):
    k = cl((x - X0) / SW / NS) * NS; return Y0 + k * SH if x < X0 + NS * SW else G

def e2(t, u, d, w, f):
    c = C(BG); x = lerp(80, 720, ease(u) * .55 + u * .45)
    z = lerp(1.35, 1.5, u); c.cam(lerp(380, 700, u), pie(x) - 190 / z, z); escalera(c)
    palito(c, x, pie(x) - 4, 1.15, INK, p=caminar(t, 1.3, 18), cara="neutral" if u < .6 else "miedo", mira=1)
    return c.fin()

HX, HY = 745, 809
def e3(t, u, d, w, f):
    c = C(BG); zt = seg(t, wt(w, "Era") - .3, wt(w, "mensaje"))
    c.cam(lerp(720, HX, ease(zt)), lerp(985, HY, ease(zt)), lerp(1.35, 3.2, ease(zt)), shake=3 if t > wt(w, "vibró") and zt < .1 else 0, f=f)
    escalera(c)
    if t > wt(w, "vibró"): c.glow(HX, HY, 120, (120, 150, 255), 110)
    palito(c, 700, G, 1.0, INK, p=pose(aR=(120, 60), aL=(20, 10)), cara="miedo", mira=1, acc=("telefono",))
    if t > wt(w, "vibró"):
        c.rect(HX - 14, HY - 26, HX + 14, HY + 18, fill="#9fb4ff", r=5)
        c.text(HX, HY - 4, "Mamá", 7, "#0b0e1a")
        if zt < .2 and int(t * 12) % 2 == 0:
            for d_ in (-1, 1): c.arc(HX, HY - 4, 34, 90 + 70 * d_ - 25, 90 + 70 * d_ + 25, INK, 3)
    return c.fin()

def e4(t, u, d, w, f):
    c = C("#000"); c.cam(540, 900, lerp(1.0, 1.06, u), shake=2 if t > wt(w, "Yo") else 0, f=f)
    c.glow(540, 860, 520, (60, 80, 160), 60)
    c.rect(250, 330, 830, 1420, fill="#0d1117", out="#3a4256", wd=14, r=60)
    c.rect(250, 330, 830, 470, fill="#161b26", r=60); c.rect(250, 420, 830, 470, fill="#161b26")
    c.circ(330, 410, 32, fill="#c9a0dc"); c.text(330, 410, "M", 34, "#161b26"); c.text(380, 410, "Mamá", 40, "#ffffff", anchor="lm")
    if t > .02:
        burbuja(c, 440, 620, "No bajes.", 60, fill="#262d3d", col="#ffffff", u=seg(t, .02, .3))
    ty = wt(w, "Yo")
    if 1.0 < t < ty:
        for k in range(3): c.circ(330 + k * 30, 800, 9 + 3 * math.sin(t * 9 + k), fill="#9aa3b5")
    if t > ty:
        burbuja(c, 540, 800, "Yo también la escuché.", 46, fill="#262d3d", col="#ffffff", u=seg(t, ty - .05, ty + .25))
    return c.fin()

def e5(t, u, d, w, f):
    c = C(BG); c.cam(lerp(760, 900, ease(u)), lerp(985, 930, u), lerp(1.3, 1.75, ease(u)), shake=6 if t < .5 else 1.5, f=f)
    escalera(c)
    o = seg(t, .1, .35)
    if o > 0:
        c.glow(965, 900, 90, (255, 40, 60), int(60 * o))
        for d_ in (-30, 30): c.ell(965 + d_, 880, 16 * o + 1, 9 * o + 1, fill="#f4f6ff"); c.circ(965 + d_, 880, 4 * o + .5, fill=RED)
        c.arc(965, 905, 46, 25, 155, "#f4f6ff", 5 * o + 1)
    palito(c, 700, G, 1.2, INK, p=pose(aL=(30, 30), aR=(-30, -30), lean=-6), cara="miedo", mira=1)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:] == ["still"]: still("terror1", ESC, post_terror)
    else: render("terror1", ESC, post_terror)
