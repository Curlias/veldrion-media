import sys, math
from dosd import *
BG, INK, RED, GOLD = "#0a0d18", "#e8ecf5", "#ff2a3a", (255, 200, 70)
SIL = "#b9c0d0"
G = 1120

def campo(c, t, dia=False):
    sky = "#3d4c70" if dia else BG
    c.rect(-800, -400, 1900, G, fill=sky)
    if not dia:
        c.glow(820, 380, 110, (200, 210, 255), 60); c.circ(820, 380, 50, fill="#e4e9ff")
        for k in range(18):
            r = random.Random(k); c.circ(r.uniform(-300, 1400), r.uniform(150, 600), 2.5, fill="#cfd6ff")
    c.poly([(-800, 900), (-300, 780), (100, 860), (500, 760), (900, 850), (1400, 770), (1900, 880), (1900, G), (-800, G)], fill="#121a2e" if not dia else "#4a5a7a")
    c.rect(-800, G, 1900, 2400, fill="#1a1712" if not dia else "#5a4c3a")
    c.poly([(380, G), (700, G), (1300, 2400), (-200, 2400)], fill="#2a241b" if not dia else "#7a6850")
    for x, h in ((80, 170), (1000, 210), (-250, 150)):
        col = "#0e1424" if not dia else "#3e5a46"
        c.rect(x - 18, G - h, x + 18, G, fill=col, r=16); c.rect(x - 60, G - h * .7, x - 30, G - h * .35, fill=col, r=12); c.rect(x + 30, G - h * .8, x + 60, G - h * .45, fill=col, r=12)

def caballo(c, x, y, s=1.0, t=0, anda=0.0, ojos=True):
    col, out = "#0d0f16", SIL
    a = math.sin(t * 6) * 18 * anda
    by = y - 150 * s
    for dx, ph in ((-80, 1), (-55, -1), (60, -1), (85, 1)):
        c.line([(x + dx * s, by + 20 * s), (x + dx * s + a * ph * s, y)], out, 9 * s)
    c.line([(x - 105 * s, by - 10 * s), (x - 150 * s, by + 70 * s)], out, 8 * s)
    c.ell(x, by, 115 * s, 48 * s, fill=col, out=out, wd=5 * s)
    c.poly([(x + 70 * s, by - 30 * s), (x + 120 * s, by - 130 * s), (x + 150 * s, by - 120 * s), (x + 110 * s, by - 10 * s)], fill=col, out=out, wd=5 * s)
    c.ell(x + 160 * s, by - 125 * s, 45 * s, 24 * s, fill=col, out=out, wd=5 * s)
    c.poly([(x + 120 * s, by - 150 * s), (x + 128 * s, by - 180 * s), (x + 140 * s, by - 150 * s)], fill=col, out=out, wd=3 * s)
    if ojos: c.glow(x + 165 * s, by - 132 * s, 20 * s, (255, 40, 60), 160); c.circ(x + 165 * s, by - 132 * s, 6 * s, fill=RED)
    return (x, by - 40 * s)

def charro(c, x, y, s=1.0, t=0, anda=0.0, bolsa=0.0, ojos=True):
    sx, sy = caballo(c, x, y, s, t, anda, ojos)
    r = palito(c, sx - 10 * s, sy + 120 * s * 1.0, 1.0 * s, SIL, wd=10, p=pose(lL=(25, -40), lR=(-5, 10), aR=(80 + 40 * bolsa, -30 * bolsa), aL=(30, 10)),
               cara="neutral", mira=1, acc=("sombrero", "bigote", "#141414"), ojo=RED if ojos else SIL)
    if bolsa > 0:
        hx, hy = r["hand_r"]; c.glow(hx + 10, hy + 30, 70 * bolsa, GOLD, 120)
        c.ell(hx + 10, hy + 40, 34 * s, 40 * s, fill="#7a5a22", out="#f5c84a", wd=4)
        for k in range(5): c.circ(hx - 10 + k * 10, hy + 6 - (k % 2) * 8, 9 * s, fill="#ffd24a", out="#a8801f", wd=2)
    return r

def abuelo(c, x, y, s=1.0, p=None, cara="neutral", mira=1, sombra=False):
    if sombra: c.ell(x - 120 * s, y + 6, 160 * s, 14 * s, fill=(0, 0, 0, 170))
    return palito(c, x, y, s, INK, p=p, cara=cara, mira=mira, acc=("sombrero", "bigote", "#c9a227"))

def e0(t, u, d, w, f):
    c = C(BG); c.cam(560, 960, lerp(1.25, 1.45, ease(u)), shake=4 if t > wt(w, "no") else 0, f=f); campo(c, t)
    charro(c, 560, G, 1.25, t, 0, bolsa=1.0)
    return c.fin()

def e1(t, u, d, w, f):
    c = C(BG); c.cam(560, 975, 1.25); campo(c, t)
    ta = wt(w, "apareció")
    x = lerp(150, 420, min(u, ta / d))
    abuelo(c, x, G, 1.15, p=caminar(t, 1.5, 22) if t < ta else pose(aL=(20, 20), aR=(-20, -20)), cara="neutral" if t < ta else "miedo", mira=1)
    o = seg(t, ta - .2, ta + .4)
    if o > 0:
        lay = C(BG); lay.cam(560, 975, 1.25); campo(lay, t); charro(lay, 820, G, 1.15, t, 0)
        abuelo(lay, x, G, 1.15, p=pose(aL=(20, 20), aR=(-20, -20)), cara="miedo", mira=1)
        return Image.blend(c.fin(), lay.fin(), 1.0) if o >= 1 else Image.composite(lay.fin(), c.fin(), Image.new("L", (W, H), int(255 * o)))
    return c.fin()

def e2(t, u, d, w, f):
    c = C(BG); z = lerp(1.6, 2.1, ease(u)); c.cam(700, 820, z); campo(c, t)
    charro(c, 600, G, 1.25, t, 0, bolsa=min(1, .3 + u))
    return c.fin()

def e3(t, u, d, w, f):
    tv = wt(w, "vio") - .1; ts = wt(w, "sombra")
    c = C(BG)
    if t < tv: c.cam(560, 960, 1.3)
    else:
        q = ease(seg(t, tv, tv + .8)); c.cam(lerp(560, 640, q), lerp(960, 1080, q), lerp(1.3, 1.7, q), shake=8 if ts < t < ts + .35 else 0, f=f)
    campo(c, t)
    c.ell(240, G + 6, 160, 14, fill=(0, 0, 0, 170))
    charro(c, 720, G, 1.15, t, 0, bolsa=1.0)
    reach = ease(seg(t, wt(w, "agarrarla") - .5, wt(w, "agarrarla") + .3)) * (0 if t > tv + .3 else 1)
    abuelo(c, 380, G, 1.15, p=pose(aR=(30 + 60 * reach, -10), aL=(20, 10)), cara="miedo" if t > tv else "feliz", mira=1)
    if t > ts:
        a = seg(t, ts, ts + .3)
        c.text(560, 620, "SIN SOMBRA", 64 * pop(a), RED, font=FR, stroke=6, sc="#000")
    return c.fin()

def iglesia(c, x):
    c.rect(x - 160, 760, x + 160, G, fill="#141b30", out=SIL, wd=5)
    c.poly([(x - 180, 770), (x, 620), (x + 180, 770)], fill="#141b30", out=SIL, wd=5)
    c.rect(x - 40, 500, x + 40, 640, fill="#141b30", out=SIL, wd=5); c.line([(x, 410), (x, 500)], SIL, 8); c.line([(x - 30, 440), (x + 30, 440)], SIL, 8)
    c.glow(x, 940, 60, (255, 190, 90), 140); c.rect(x - 40, 880, x + 40, G, fill="#ffcf6a", r=30)

def e4(t, u, d, w, f):
    c = C(BG); x = lerp(800, 160, u); c.cam(x - 120, 975, 1.25, shake=3, f=f); campo(c, t)
    iglesia(c, -220)
    charro(c, x + 620, G, .9, t, 1.0)
    abuelo(c, x, G, 1.15, p=caminar(t, 2.8, 40), cara="miedo", mira=-1)
    return c.fin()

def e5(t, u, d, w, f):
    tc = wt(w, "moneda") - .2; th = wt(w, "caliente")
    c = C(BG); q = ease(seg(t, tc, tc + 1.2)); c.cam(lerp(560, 640, q), lerp(975, 1110, q), lerp(1.25, 2.6, q)); campo(c, t, dia=True)
    abuelo(c, 330, G, 1.15, p=pose(aR=(60, 40)), cara="miedo", mira=1)
    palito(c, 470, G, .8, INK, p=pose(aR=(40, 20)), cara="miedo", mira=1, acc=("pelo",))
    if t > wt(w, "había") - .2:
        c.glow(640, G - 2, 40, (255, 140, 40), 140); c.ell(640, G - 4, 22, 9, fill="#ffb02e", out="#a8601f", wd=3)
        if t > th - .3:
            for k in range(3):
                ph = (t * 1.5 + k * .33) % 1
                c.line([(640 + (k - 1) * 14 + math.sin(ph * 9) * 4, G - 20 - ph * 60), (640 + (k - 1) * 14 - math.sin(ph * 9) * 4, G - 30 - ph * 60)], "#e8ecf5", 3)
    return c.fin()

def e6(t, u, d, w, f):
    c = C(BG); c.cam(560, 975, lerp(1.2, 1.6, ease(u))); campo(c, t)
    charro(c, 560, G, lerp(.7, 1.05, ease(u)), t, 0, bolsa=1.0)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6]
if __name__ == "__main__":
    if sys.argv[1:] == ["still"]: still("charro", ESC, post_terror)
    else: render("charro", ESC, post_terror)
