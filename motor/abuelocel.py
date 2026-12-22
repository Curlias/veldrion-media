import sys, math, random
from dosd import *
BG, INK, RED, VER, AZ, ROSA, GRIS = "#FFF1DC", "#2b2118", "#E8443A", "#25B366", "#2F7FD8", "#F2558A", "#8A8F98"
G = 1330
def suelo(c, col="#F3D9B0"):
    c.rect(-600, G, 1700, 2600, fill=col); c.line([(-600, G), (1700, G)], INK, 7)
def abuelo(c, x, y, s=1.3, p=None, cara="feliz", mira=1):
    return palito(c, x, y, s, INK, p=p, cara=cara, mira=mira, acc=("bigote", "sombrero", "#E8D9A8"))
def nieto(c, x, y, s=1.0, p=None, cara="feliz", mira=-1):
    return palito(c, x, y, s, INK, p=p, cara=cara, mira=mira, acc=("pelo",))
def cel(c, x, y, w, h, col="#20242e"):
    c.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, fill=col, out=INK, wd=10, r=50)
    c.rect(x - w / 2 + 26, y - h / 2 + 90, x + w / 2 - 26, y + h / 2 - 70, fill="#F7F7F2", r=18)
    c.rect(x - 60, y - h / 2 + 34, x + 60, y - h / 2 + 50, fill="#3a3f4c", r=8)
def barra(c, x0, x1, y, txt, col=VER):
    c.rect(x0, y, x1, y + 110, fill=col); c.circ(x0 + 70, y + 55, 36, fill="#fff"); c.text(x0 + 70, y + 58, txt[0], 40, col)
    c.text(x0 + 130, y + 56, txt, 44, "#fff", anchor="lm")
def titulo(c, x, y, txt, u, sz=92, col=RED, rot=0):
    if u > 0: c.text(x, y, txt, sz * pop(u), col, stroke=7, sc=INK, rot=rot)
def rosa(c, x, y, k=1.0, t=0):
    c.line([(x, y), (x + 10 * k, y + 160 * k)], VER, 12 * k); c.ell(x + 40 * k, y + 90 * k, 34 * k, 16 * k, fill=VER)
    for a in range(0, 360, 60): c.circ(x + 30 * k * math.cos(math.radians(a + t * 40)), y + 30 * k * math.sin(math.radians(a + t * 40)), 34 * k, fill=ROSA, out="#B8255A", wd=4)
    c.circ(x, y, 26 * k, fill="#C8306A")
    for q in range(6):
        a = q * 1.05 + t * 2; r = 90 * k + 14 * math.sin(t * 7 + q)
        sx, sy = x + r * math.cos(a), y + r * math.sin(a); z = 14 * k * (1 + .5 * math.sin(t * 9 + q))
        c.poly([(sx, sy - z), (sx + z * .3, sy - z * .3), (sx + z, sy), (sx + z * .3, sy + z * .3), (sx, sy + z), (sx - z * .3, sy + z * .3), (sx - z, sy), (sx - z * .3, sy - z * .3)], fill="#FFD23A")

def e0(t, u, d, w, f):
    c = C("#FFE3B8"); te = wt(w, "error", d * .75)
    c.cam(540, lerp(1000, 920, ease(u)), lerp(1.35, 1.05, ease(seg(t, 0, te))) if t < te else 1.25, shake=10 if 0 < t - te < .4 else 0, f=f)
    suelo(c); c.glow(540, 700, 380, (255, 255, 255), 80)
    ab = seg(t, .0, .5); h = cl(1 - ab)
    if h > 0:
        c.rect(380, 1130 - 160 * h, 700, 1130, fill=RED, out=INK, wd=7); c.rect(525, 1130 - 160 * h, 555, 1130, fill="#FFD23A")
    a = abuelo(c, 480, G, 1.45, p=pose(aR=(100 + 15 * math.sin(t * 8), 50), aL=(30, 20)), cara="feliz" if t < te else "miedo")
    hx, hy = a["hand_r"]; c.rect(hx - 30, hy - 60, hx + 30, hy + 40, fill="#20242e", out=INK, wd=5, r=10)
    if t < te: c.glow(hx, hy - 10, 90, (140, 190, 255), 90)
    nieto(c, 860, G, 1.05, p=pose(aL=(150, 0), aR=(-150, 0)) if t < te else pose(aL=(170, 20), aR=(-170, -20)), cara="feliz" if t < te else "miedo")
    titulo(c, 540, 440, "NUEVO CELULAR", seg(t, .05, .45), 96, AZ)
    if t > te: titulo(c, 560, 640, "ERROR", seg(t, te, te + .3), 210, RED, rot=10)
    return c.fin()

def e1(t, u, d, w, f):
    c = C("#D7ECFF"); c.cam(540, 960, lerp(1.0, 1.1, ease(u)), f=f)
    cel(c, 540, 980, 720, 1400); barra(c, 206, 874, 351, "Abuelo", VER)
    c.rect(206, 461, 874, 1620, fill="#9FC6E8")
    dy = 40 * math.sin(t * 5) + 25 * math.sin(t * 13)
    c.circ(540, 1500 + dy, 420, fill="#f1e4c8", out=INK, wd=10)
    c.arc(540, 1500 + dy, 380, 225, 315, INK, 8)
    for d_ in (-1, 1): c.line([(540 + d_ * 150, 1330 + dy), (540 + d_ * 60, 1310 + dy)], INK, 10)
    c.rect(206, 1620, 874, 1690, fill="#F7F7F2")
    tf = wt(w, "frente", d * .7)
    if t > tf:
        k = pop(seg(t, tf, tf + .3)); c.line([(740, 760), (620, 1060 + dy)], RED, 12 * k)
        titulo(c, 720, 700, "FRENTE", seg(t, tf, tf + .3), 84, RED)
    c.rect(450, 1540, 630, 1600, fill=RED, r=30); c.text(540, 1570, "colgar", 30, "#fff")
    return c.fin()

def e2(t, u, d, w, f):
    c = C("#E5F6E0"); c.cam(540, 960, lerp(1.08, 1.0, ease(u)), f=f)
    cel(c, 540, 980, 720, 1400); barra(c, 206, 874, 351, "Abuelo", VER)
    ts = wt(w, "siete", d * .4); tc = wt(w, "comieron", d * .8)
    mins = min(7 * 60 + 12, int(seg(t, .2, ts + .3) * 432)); lab = f"{mins // 60}:{mins % 60:02d}"
    k = pop(seg(t, .05, .3))
    if k > 0:
        c.rect(250, 600, 830, 760, fill="#D9FDD3", out=INK, wd=4, r=30)
        c.poly([(300, 650), (300, 710), (345, 680)], fill=INK)
        for q in range(22):
            hh = 14 + 46 * abs(math.sin(q * 1.7 + t * 6)) * (1 if q / 22 < seg(t, .2, ts + .3) + .05 else .3)
            c.line([(375 + q * 17, 680 - hh / 2), (375 + q * 17, 680 + hh / 2)], VER, 7)
        c.text(780, 730, lab, 34, INK, anchor="rm")
    if t > ts: titulo(c, 540, 900, lab + " MIN", seg(t, ts, ts + .3), 110, RED)
    if t > tc:
        burbuja(c, 540, 1250, "¿ya comieron?", 64, u=seg(t, tc, tc + .3))
    return c.fin()

def e3(t, u, d, w, f):
    c = C("#1B2140"); c.cam(540, 960, lerp(1.0, 1.12, ease(u)), shake=4 if t < .4 else 0, f=f)
    c.text(540, 250, "5:00 AM", 120 * pop(seg(t, 0, .3)), "#FFD23A", stroke=6, sc="#000")
    tr = wt(w, "rosa", d * .45)
    rosa(c, 540, 620, 1.6 * pop(seg(t, tr - .1, tr + .3)) if t > tr - .1 else .001, t)
    titulo(c, 540, 880, "BUENOS DÍAS", seg(t, wt(w, "buenos", .5), wt(w, "buenos", .5) + .3), 96, ROSA)
    nombres = ["Tía Lola", "El del gas", "Su dentista", "Grupo de la iglesia", "Número desconocido", "El jefe de mi papá"]
    tc = wt(w, "contactos", d * .8) - .6
    for q, nm in enumerate(nombres):
        uu = seg(t, tc + q * .18, tc + q * .18 + .25)
        if uu > 0:
            y = 1060 + q * 125; c.rect(160, y, 920, y + 105, fill="#F7F7F2", out=INK, wd=4, r=22)
            c.text(200, y + 52, f"Enviado a: {nm}", 44 * min(1, pop(uu)), INK, anchor="lm")
    return c.fin()

def e4(t, u, d, w, f):
    c = C("#FFE3B8"); c.cam(540, lerp(980, 940, u), lerp(1.12, 1.0, ease(u)), f=f); suelo(c)
    s = .5 + .5 * math.sin(t * 7)
    nieto(c, 360, G, 1.4, p=pose(aR=(-120 - 30 * s, -20), aL=(40, 20)), cara="feliz", mira=1)
    abuelo(c, 780, G, 1.25, p=pose(aR=(-60, -40), aL=(30, 10)), cara="feliz", mira=-1)
    burbuja(c, 540, 420, "¿TU ABUELO TAMBIÉN?", 70, fill="#fff", u=seg(t, .05, .4))
    k = pop(seg(t, .5, .8))
    if k > 0:
        c.rect(380, 620, 700, 820, fill=AZ, out=INK, wd=6, r=40); c.poly([(430, 810), (480, 810), (420, 880)], fill=AZ, out=INK, wd=6)
        for q in range(3): c.circ(460 + q * 80, 720, 18 * k, fill="#fff")
    return c.fin()

def e5(t, u, d, w, f):
    c = C("#22284A"); c.cam(lerp(560, 600, u), lerp(1020, 900, u), lerp(1.0, 1.45, ease(u)), f=f)
    c.rect(-600, G, 1700, 2600, fill="#2E3560"); c.line([(-600, G), (1700, G)], "#5A6390", 7)
    c.circ(860, 330, 70, fill="#F4EBC8"); c.glow(860, 330, 140, (255, 240, 200), 60)
    c.rect(330, 1230, 570, 1262, fill="#8A5A2B", out=INK, wd=5); c.rect(320, 900, 356, 1262, fill="#8A5A2B", out=INK, wd=5)
    c.rect(345, 1262, 365, G, fill="#8A5A2B"); c.rect(535, 1262, 555, G, fill="#8A5A2B")
    tap = 14 * abs(math.sin(t * 10))
    a = abuelo(c, 450, 1230, 1.25, p=pose(sit=True, aR=(115, 45), aL=(95 + tap, 40)), cara="neutral", mira=1)
    hx, hy = a["hand_r"]; c.glow(hx, hy, 160, (150, 190, 255), 110)
    c.rect(hx - 34, hy - 56, hx + 34, hy + 56, fill="#9fb4ff", out=INK, wd=4, r=10)
    titulo(c, 540, 300, "FAMILIA", seg(t, wt(w, "grupo", d * .7), wt(w, "grupo", d * .7) + .3), 90, "#FFD23A")
    if t > wt(w, "solito", d * .5):
        for q in range(3): c.circ(hx - 22 + q * 22, hy - 110, 9 + 4 * math.sin(t * 9 + q), fill="#fff")
    return c.fin()

def e6(t, u, d, w, f):
    c = C("#FFE9EF"); c.cam(540, 960, lerp(1.0, 1.08, ease(u)), f=f)
    cel(c, 540, 980, 720, 1400); barra(c, 206, 874, 351, "Familia", VER)
    k = seg(t, .1, .45)
    if k > 0:
        c.rect(230, 520, 850, 720, fill="#fff", out=INK, wd=4, r=30); c.text(260, 555, "Abuelo", 32, VER, anchor="lm")
        c.text(540, 640, "LOZ KIERO MUSHO MIJOS", 44 * pop(k), INK)
    tf = wt(w, "faltas", d * .5)
    for q, (x, y) in enumerate(((345, 640), (515, 640), (730, 640))):
        if t > tf + q * .2: c.ell(x, y + 4, 70 if q < 2 else 85, 34, out=RED, wd=5)
    te = wt(w, "entendió", d * .8)
    rs = ["¡Y nosotros a ti, abue!", "Te quiero, apá", "Abue, aquí ya comimos"]
    for q, r in enumerate(rs):
        uu = seg(t, te - .5 + q * .35, te - .2 + q * .35)
        if uu > 0:
            y = 800 + q * 170; c.rect(330, y, 850, y + 130, fill="#D9FDD3", out=INK, wd=4, r=30); c.text(590, y + 66, r, 40 * pop(uu), INK)
    if t > te:
        for q in range(7):
            yy = 1500 - ((t - te) * 380 + q * 90) % 700; xx = 300 + q * 80 + 20 * math.sin(t * 3 + q)
            c.circ(xx - 12, yy, 16, fill=RED); c.circ(xx + 12, yy, 16, fill=RED); c.poly([(xx - 27, yy + 6), (xx + 27, yy + 6), (xx, yy + 38)], fill=RED)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("abuelocel", ESC, post_papel, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("abuelocel", ESC, post_papel)
