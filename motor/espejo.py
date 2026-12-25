import sys, math, random
from dosd import *
BG, INK, RED, WALL, FLOOR, REF = "#0b0e1a", "#e8ecf5", "#ff2a3a", "#151b30", "#0e1220", "#9fb4ff"
G = 1180
MX0, MX1, MY0, MY1 = 230, 570, 470, 1165

def espejo(c, t, vacio=False):
    c.rect(MX0 - 26, MY0 - 26, MX1 + 26, MY1 + 10, fill="#3a2c22", out="#5a4632", wd=8, r=10)
    c.rect(MX0, MY0, MX1, MY1, fill="#18223e")
    c.glow((MX0 + MX1) / 2, MY0 + 160, 140, (150, 175, 255), 45)
    c.line([(MX0 + 40, MY0 + 60), (MX0 + 120, MY0 + 20)], "#2c3a64", 6); c.line([(MX1 - 60, MY1 - 120), (MX1 - 20, MY1 - 160)], "#2c3a64", 5)
    c.rect(MX0 - 10, MY1 - 20, MX1 + 10, MY1 + 4, fill="#2a3258")

def pasillo(c, t, puerta=True, rendija=0.0):
    c.rect(-600, 0, 1700, G, fill=WALL); c.rect(-600, G, 1700, 2400, fill=FLOOR); c.line([(-600, G), (1700, G)], "#2a3352", 6)
    for k in range(-4, 8): c.line([(k * 190, G), (k * 190 - 120, 2400)], "#141a2c", 4)
    if puerta:
        c.rect(1180, 560, 1460, G, fill="#1f2640", out="#3b4670", wd=10); c.circ(1210, 880, 12, fill="#c9a227")
        c.rect(1250, 640, 1390, 700, fill="#d8c8f0", r=10); c.text(1320, 670, "LUCÍA", 34, "#3a2a60")
        if rendija > 0: c.glow(1320, G - 6, 120, (255, 120, 40), int(110 * rendija)); c.rect(1180, G - 10, 1460, G, fill=(255, 140, 60, int(200 * rendija)))
    c.glow(700, 300, 120, (255, 220, 160), 25); c.circ(700, 300, 26, fill="#3a3f55")

def mpose(p):
    q = dict(p)
    for k in ("aL", "aR", "lL", "lR"): q[k] = (-p[k][0], -p[k][1])
    q["lean"] = -p["lean"]; q["aL"], q["aR"] = q["aR"], q["aL"]; return q

def saludo(t):
    k = math.sin(max(0, t - .3) * 5.2) if t > .3 else 0
    return pose(aL=(-150 + 30 * k, -15), aR=(-25, -10), tilt=-4 * k)

def e0(t, u, d, w, f):
    c = C(BG); c.cam(lerp(470, 430, ease(u)), lerp(900, 880, u), lerp(1.05, 1.45, ease(u)), shake=2 if t > wt(w, "después", d * .6) else 0, f=f)
    pasillo(c, t, puerta=False); espejo(c, t)
    palito(c, 790, G, 1.15, INK, p=saludo(t), cara="feliz" if t < wt(w, "después", d * .6) else "miedo", mira=-1)
    palito(c, 400, MY1 - 22, 1.0, REF, p=mpose(saludo(t - .9)), cara="neutral", mira=1)
    tl = wt(w, "segundo", d * .5)
    if t > tl:
        uu = seg(t, tl, tl + .3); c.text(400, MY0 + 70, "-1 s", 70 * pop(uu), RED, stroke=5)
    return c.fin()

def e1(t, u, d, w, f):
    c = C("#121a33"); c.cam(540, lerp(940, 960, u), lerp(1.0, 1.08, u), f=f)
    c.rect(-600, 0, 1700, G, fill="#1c2546"); c.rect(-600, G, 1700, 2400, fill="#121a33")
    c.rect(150, 880, 930, 960, fill="#3a2c22", r=14); c.rect(180, 960, 220, G, fill="#3a2c22"); c.rect(860, 960, 900, G, fill="#3a2c22")
    tn = wt(w, "Dani", .5)
    dani = palito(c, 250, G, 1.15, INK, p=pose(aL=(-140, -20), aR=(140, 20)) if t > tn else pose(), cara="grita" if t > tn else "feliz", mira=1)
    jj = int(t * 6) % 2
    for k, (x, s_, acc) in enumerate(((540, 1.1, ("bigote",)), (720, 1.05, ("pelo",)), (880, .78, ("moño",)))):
        palito(c, x, G - 14 * ((jj + k) % 2), s_, "#d6dcea", p=pose(aL=(30, 60), aR=(-30, -60), lean=-6 if jj else 6), cara="feliz", mira=-1, acc=acc)
    tb = wt(w, "bromas", d * .4)
    if t > tb: c.text(250, 520, "BROMISTA", 60, "#ffd24a", stroke=6, rot=8)
    tc = wt(w, "creyó", d * .75)
    burbuja(c, 680, 640, "¡AJÁ, DANI!", 56, tail=(40, 110), u=seg(t, tc - .2, tc + .15))
    return c.fin()

def e2(t, u, d, w, f):
    c = C(BG); c.cam(lerp(560, 430, ease(u)), lerp(980, 900, u), lerp(1.25, 1.05, ease(u)), f=f)
    pasillo(c, t); espejo(c, t)
    on = seg(t, wt(w, "grabando", d * .4) - .2, wt(w, "grabando", d * .4) + .1)
    x = lerp(980, 820, ease(seg(u, 0, .45)))
    palito(c, x, G, 1.15, INK, p=caminar(t, 1.4, 18) if u < .45 else pose(aL=(-80, -10)), cara="enojo", mira=-1)
    c.line([(700, G), (720, 980)], "#3b4670", 6); c.line([(740, G), (720, 980)], "#3b4670", 6)
    c.rect(690, 900, 750, 990, fill="#20242e", out="#9fb4ff", wd=4, r=8)
    if on > 0 and int(t * 2) % 2 == 0: c.circ(720, 920, 10, fill=RED)
    if on > 0: c.text(720, 860, "REC", 34, RED)
    tn = wt(w, "noche", d * .8); dk = seg(t, tn - .3, d)
    if dk > 0: c.rect(-600, 0, 1700, 2400, fill=(0, 0, 0, int(170 * dk)))
    return c.fin()

def marco_video(c, t, hora="03:00"):
    c.rect(60, 180, 1020, 1740, out="#3a4256", wd=12, r=40)
    if int(t * 2) % 2 == 0: c.circ(140, 260, 14, fill=RED)
    c.text(170, 260, "REC", 40, RED, anchor="lm"); c.text(960, 260, hora, 44, "#e8ecf5", font=FM, anchor="rm")

def e3(t, u, d, w, f):
    c = C("#000"); c.cam(540, 960, 1.0, f=f)
    c.rect(-200, 0, 1300, 2200, fill="#000"); c.rect(60, 180, 1020, 1740, fill="#05060a", r=40)
    c.rect(90, 320, 990, 1700, fill="#0a0f1e")
    # escena del video (pasillo oscuro, sin Dani)
    c.rect(90, 1290, 990, 1700, fill="#080b16"); c.line([(90, 1290), (990, 1290)], "#1f2742", 5)
    c.rect(330, 560, 690, 1280, fill="#3a2c22", r=10); c.rect(356, 586, 664, 1270, fill="#111a33"); c.glow(510, 760, 120, (120, 150, 255), 40)
    tr = wt(w, "parado", d * .35)
    sway = math.sin(t * 1.3) * 2
    palito(c, 510, 1250, 1.05, REF, p=pose(aL=(10, 0), aR=(-10, 0), tilt=sway), cara="neutral", mira=0)
    if t > tr:
        uu = seg(t, tr, tr + .3); c.text(510, 470, "¿QUIÉN ES?", 64 * pop(uu), "#e8ecf5", stroke=5)
    tp = wt(w, "Pero", d * .6)
    if t > tp:
        uu = ease(seg(t, tp, tp + .35)); x0 = lerp(1100, 560, uu)
        c.rect(x0, 1360, x0 + 400, 1640, fill="#1a2140", out="#e8ecf5", wd=6, r=16)
        c.rect(x0 + 40, 1520, x0 + 360, 1600, fill="#3a4a80", r=12); c.circ(x0 + 90, 1500, 34, fill="#11141f", out=INK, wd=6)
        c.text(x0 + 250, 1440, "Z z z", 50, "#9fb4ff")
        c.text(x0 + 200, 1340, "MI CUARTO · 03:00", 30, "#e8ecf5", font=FM)
    s_ = int(t * 30) % 60
    marco_video(c, t, f"03:00:{s_:02d}")
    return c.fin()

def e4(t, u, d, w, f):
    c = C(BG); tg = wt(w, "pegó", d * .7)
    c.cam(400, lerp(860, 780, ease(u)), lerp(1.3, 2.3, ease(u)), shake=5 if t > tg else 0, f=f)
    pasillo(c, t, puerta=False); espejo(c, t)
    k = ease(seg(t, .2, tg)); s_ = lerp(1.0, 1.3, k)
    pal = pose(aL=(10, 0), aR=(lerp(-10, 105, ease(seg(t, tg - .5, tg))), lerp(0, 60, ease(seg(t, tg - .5, tg)))))
    q_ = palito(c, 400, MY1 - 22 + 20 * k, s_, REF, p=pal, cara="neutral", mira=0)
    if t > tg:
        hx, hy = q_["hand_r"]; c.glow(hx, hy, 70, (200, 220, 255), 90)
        c.ell(hx, hy, 30, 38, fill=(225, 235, 255, 150))
        for q in range(4): c.line([(hx - 24 + q * 16, hy - 30), (hx - 26 + q * 17, hy - 70)], (225, 235, 255, 170), 9)
    c.rect(-600, 0, 1700, 2400, fill=(0, 0, 0, 60))
    return c.fin()

def e5(t, u, d, w, f):
    c = C(BG); ts = wt(w, "señaló", .3); tm = wt(w, "hermanita", d * .4)
    pan = ease(seg(t, ts, tm + .6))
    c.cam(lerp(420, 1180, pan), lerp(880, 900, pan), lerp(1.6, 1.25, pan), shake=2 if t > tm else 0, f=f)
    pasillo(c, t, rendija=seg(t, tm, tm + .8) * (.6 + .4 * math.sin(t * 13))); espejo(c, t)
    a = lerp(-10, 90, ease(seg(t, ts - .2, ts + .3)))
    palito(c, 400, MY1 - 22, 1.0, REF, p=pose(aR=(a, 0), aL=(10, 0)), cara="neutral", mira=1)
    if t > wt(w, "Sígueme", d * .75):
        c.text(lerp(420, 1180, pan), 380, "PARTE 2", 110, "#ffffff", stroke=8)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("espejo", ESC, post_terror, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("espejo", ESC, post_terror)
