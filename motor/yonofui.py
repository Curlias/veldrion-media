import sys, math, random
from dosd import *
INK, WALL, WALL2, FLOOR, RED = "#2b2118", "#ffd9a0", "#ffc978", "#c98b5a", "#e53935"
BRA, ABU, PAP = "#1e88e5", "#8e44ad", "#2a9d8f"
G = 1300
POST = None

def sala(c, t, florero=0.0):
    """florero: 0 entero, >0 roto (pedazos en el piso)"""
    c.rect(-900, -500, 2000, G, fill=WALL); c.rect(-900, -500, 2000, 380, fill=WALL2)
    for k in range(-4, 10): c.line([(k * 160, 380), (k * 160, G)], "#f7c98a", 5)
    c.rect(-900, G, 2000, 2600, fill=FLOOR); c.line([(-900, G), (2000, G)], INK, 7)
    # ventana y cortina
    c.rect(620, 470, 960, 820, fill="#bfe3f0", out=INK, wd=7); c.line([(790, 470), (790, 820)], INK, 5)
    c.poly([(600, 450), (700, 450), (650, 860), (590, 860)], fill="#e76f51", out=INK, wd=5)
    # cuadro de la abuela
    c.rect(-180, 520, 40, 720, fill="#fff3d6", out=INK, wd=6); c.circ(-70, 600, 40, fill="#d9b48a", out=INK, wd=4); c.arc(-70, 610, 16, 20, 160, INK, 4)
    # mesita
    c.rect(330, 1050, 560, 1080, fill="#8b5a2b", out=INK, wd=5); c.line([(350, 1080), (350, G)], INK, 8); c.line([(540, 1080), (540, G)], INK, 8)
    if florero <= 0:
        c.poly([(410, 1050), (480, 1050), (500, 960), (470, 900), (420, 900), (390, 960)], fill="#4fc3f7", out=INK, wd=5)
        for dx in (-20, 0, 22): c.line([(445, 900), (445 + dx * 2, 820)], "#2e8b3d", 6); c.circ(445 + dx * 2, 815, 18, fill="#ff5c8a", out=INK, wd=3)
    else:
        r = random.Random(4)
        for k in range(6):
            x = 300 + k * 55 + r.uniform(-15, 15); y = G - 10 - r.uniform(0, 10)
            c.poly([(x, y), (x + 38, y - 8), (x + 22, y - 34)], fill="#4fc3f7", out=INK, wd=4)
        for dx in (-50, 30, 90): c.line([(380 + dx, G - 6), (420 + dx, G - 30)], "#2e8b3d", 6); c.circ(420 + dx, G - 34, 16, fill="#ff5c8a", out=INK, wd=3)

def nariz(c, q, mira, r, honk=False, f=0):
    if r <= 0: return
    hx, hy = q["head"]; s = q["hr"] / 44
    x, y = hx + mira * 14 * s, hy + 10 * s
    c.circ(x, y, r, fill=RED, out=INK, wd=5); c.circ(x - r * .35, y - r * .35, r * .25, fill="#ff8a80")
    return (x, y)

def brayan(c, x, y, s=1.0, p=None, cara="neutral", mira=1, nz=0.0, f=0):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira)
    hx, hy = q["head"]; hr = q["hr"]
    c.poly([(hx - hr, hy - hr * .55), (hx + hr, hy - hr * .55), (hx + hr * .9, hy - hr * 1.05), (hx - hr * .9, hy - hr * 1.05)], fill=BRA, out=INK, wd=4)
    c.poly([(hx + mira * hr * .6, hy - hr * .55), (hx + mira * hr * 1.7, hy - hr * .5), (hx + mira * hr * 1.0, hy - hr * .75)], fill=BRA, out=INK, wd=4)
    nx, ny = q["neck"]; c.rect(nx - 36 * s, ny + 12 * s, nx + 36 * s, ny + 115 * s, fill=BRA, out=INK, wd=5, r=10)
    nariz(c, q, mira, nz * s, f=f)
    return q

def abuela(c, x, y, s=1.1, p=None, cara="neutral", mira=-1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]; c.poly([(nx - 44 * s, ny + 12 * s), (nx + 44 * s, ny + 12 * s), (nx + 78 * s, ny + 160 * s), (nx - 78 * s, ny + 160 * s)], fill=ABU, out=INK, wd=5)
    hx, hy = q["head"]
    for d in (-16, 16): c.circ(hx + d * s + mira * 14 * s, hy - 6 * s, 13 * s, out=INK, wd=3)
    return q

def papa(c, x, y, s=1.2, p=None, cara="neutral", mira=-1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("bigote",))
    nx, ny = q["neck"]; c.rect(nx - 42 * s, ny + 12 * s, nx + 42 * s, ny + 125 * s, fill=PAP, out=INK, wd=5, r=10)
    return q

def perro(c, x, y, s=1.0, cara="neutral", t=0):
    c.ell(x, y - 70 * s, 95 * s, 48 * s, fill="#c68642", out=INK, wd=5)
    for dx in (-60, -25, 30, 65): c.line([(x + dx * s, y - 40 * s), (x + dx * s, y)], INK, 9 * s)
    c.line([(x + 90 * s, y - 90 * s), (x + 130 * s, y - 130 * s + 10 * math.sin(t * 14) * s)], INK, 8 * s)
    hx, hy = x - 105 * s, y - 120 * s
    c.circ(hx, hy, 46 * s, fill="#c68642", out=INK, wd=5); c.ell(hx + 22 * s, hy - 40 * s, 16 * s, 30 * s, fill="#8d5524", out=INK, wd=4)
    if cara == "miedo":
        for d in (-18, 12): c.circ(hx + d * s, hy - 6 * s, 11 * s, fill="#fff", out=INK, wd=3); c.circ(hx + d * s, hy - 6 * s, 4 * s, fill="#000")
    else:
        for d in (-18, 12): c.circ(hx + d * s, hy - 6 * s, 6 * s, fill=INK)
    c.circ(hx - 38 * s, hy + 10 * s, 10 * s, fill=INK)

def honk(c, x, y, t, t0, rot=-8):
    if t > t0: c.text(x, y, "¡HONK!", 92 * pop(seg(t, t0, t0 + .3)), "#ffffff", stroke=8, sc=INK, rot=rot)

def e0(t, u, d, w, f):
    tf = wt(w, "fui", d * .4); tn = wt(w, "nariz", d * .8)
    c = C(WALL); c.cam(lerp(330, 300, u), lerp(1000, 1060, ease(u)), lerp(1.5, 1.75, ease(u)), shake=10 if tn < t < tn + .5 else 3 if t < .4 else 0, f=f)
    sala(c, t, florero=1)
    nz = 24 * pop(seg(t, tn - .1, tn + .3)) if t > tn - .1 else 0
    brayan(c, 210, G, 1.05, p=pose(aL=(-160, -10), aR=(160, 10)) if t < tf else pose(aL=(40, 60), aR=(-40, -60)), cara="miedo" if t < tf else ("grita" if t > tn else "feliz"), mira=1, nz=nz, f=f)
    abuela(c, 480, G, p=pose(aR=(-120, -20), aL=(20, 10)), cara="enojo", mira=-1)
    if t < tf: c.text(330, 1450, "¡CRASH!", 96 * pop(seg(t, 0, .3)), "#4fc3f7", stroke=8, sc=INK, rot=6)
    burbuja(c, 300, 680, "¡YO NO FUI!", 62, tail=(10, 110), u=seg(t, tf - .25, tf + .1) if t < tn + .3 else 0)
    honk(c, 260, 640, t, tn + .3)
    return c.fin()

def e1(t, u, d, w, f):
    c = C(WALL); c.cam(lerp(240, 300, ease(u)), 1010, lerp(1.1, 1.25, u), f=f); sala(c, t)
    # vecino de prueba en la ventana, con nariz
    q = palito(c, 790, 980, .7, INK, wd=9, p=pose(aR=(-150, -10)), cara="triste", mira=-1, acc=("bigote",)); nariz(c, q, -1, 22)
    tb = wt(w, "Brayan", d * .7)
    brayan(c, 120, G, 1.05, p=pose(aL=(80, 60), aR=(-80, -60), lean=-4) if t > tb else pose(), cara="feliz" if t > tb else "neutral", mira=1, nz=24)
    te = wt(w, "pueblo", .4)
    if t > te: c.text(270, 430, "EN ESTE PUEBLO", 76, "#ffffff", stroke=7, sc=INK)
    ts = wt(w, "payaso", d * .45)
    if t > ts: c.text(270, 520, "MENTIR = NARIZ DE PAYASO", 54 * pop(seg(t, ts - .2, ts + .2)), "#ffd600", stroke=7, sc=INK)
    if t > tb:
        c.text(150, 1430, "NUNCA ACEPTA", 66 * pop(seg(t, tb, tb + .3)), "#ffffff", stroke=7, sc=INK, rot=-4)
        c.text(150, 1510, "UNA CULPA", 66 * pop(seg(t, tb + .15, tb + .45)), "#ffffff", stroke=7, sc=INK, rot=-4)
    return c.fin()

def e2(t, u, d, w, f):
    tp = wt(w, "perro", d * .4); tg = wt(w, "creció", d * .6)
    c = C(WALL); c.cam(lerp(420, 330, ease(u)), lerp(1060, 1000, ease(u)), lerp(1.4, 1.2, ease(u)), shake=9 if tg < t < tg + .6 else 0, f=f)
    sala(c, t, florero=1)
    perro(c, 600, G, 1.0, cara="miedo" if t > tg else "neutral", t=t)
    k = ease(seg(t, tg - .1, d * .95))
    nz = lerp(24, 105, k) + (6 * math.sin(t * 20) if t > tg else 0)
    brayan(c, 220, G, 1.05, p=pose(aR=(-100, -5), aL=(30, 10), lean=6 * k) if t > tp - .3 else pose(), cara="miedo" if t > tg else "feliz", mira=1, nz=nz, f=f)
    if tp - .2 < t < tg + .3: burbuja(c, 340, 640, "¡FUE EL PERRO!", 56, tail=(-10, 110), u=seg(t, tp - .2, tp + .1))
    honk(c, 300, 560, t, tg + .25, rot=6)
    if tp < t < tg: c.text(600, 1050, "?", 120, "#ffffff", stroke=7, sc=INK)
    return c.fin()

def phone(c, x, y, s, t, t0):
    c.rect(x - 150 * s, y - 260 * s, x + 150 * s, y + 260 * s, fill="#20242e", out=INK, wd=6, r=30 * s)
    c.rect(x - 130 * s, y - 230 * s, x + 130 * s, y + 230 * s, fill="#e9f5e1", r=16 * s)
    c.rect(x - 130 * s, y - 230 * s, x + 130 * s, y - 170 * s, fill="#2e7d32", r=16 * s)
    c.text(x, y - 200 * s, "FAMILIA", 34 * s, "#ffffff")
    c.rect(x - 110 * s, y - 150 * s, x + 60 * s, y + 20 * s, fill="#ffffff", out="#9e9e9e", wd=3, r=14 * s)
    c.circ(x - 25 * s, y - 70 * s, 44 * s, out=INK, wd=5); c.circ(x - 10 * s, y - 60 * s, 18 * s, fill=RED, out=INK, wd=3)
    n = int(lerp(0, 47, ease(seg(t, t0, t0 + 1.6))))
    if n:
        for k in range(min(4, 1 + n // 12)):
            c.rect(x - 110 * s + (k % 2) * 70 * s, y + 40 * s + k * 42 * s, x + 20 * s + (k % 2) * 90 * s, y + 74 * s + k * 42 * s, fill="#dcf8c6", out="#9e9e9e", wd=2, r=10 * s)
            c.text(x - 45 * s + (k % 2) * 80 * s, y + 57 * s + k * 42 * s, ("jajaja", "JAJAJA", "jsjsjs", "ay Brayan")[k], 24 * s, INK)
        c.circ(x + 110 * s, y - 190 * s, 28 * s, fill=RED); c.text(x + 110 * s, y - 190 * s, str(n), 26 * s, "#ffffff")

def e3(t, u, d, w, f):
    tl = wt(w, "loco", .5); tf = wt(w, "foto", d * .5); tm = wt(w, "mandó", d * .7)
    c = C(WALL); c.cam(lerp(400, 430, ease(u)), lerp(960, 930, u), lerp(1.15, 1.3, ease(u)), f=f)
    sala(c, t, florero=1)
    brayan(c, 200, G, 1.05, p=pose(aL=(30, 30), aR=(-30, -30)), cara="miedo" if t > tf else "triste", mira=1, nz=105 + 5 * math.sin(t * 8))
    a = abuela(c, 640, G, p=pose(aR=(-150, -40), aL=(20, 10)), cara="feliz", mira=-1)
    hx, hy = a["hand_r"]; c.rect(hx - 26, hy - 44, hx + 26, hy + 44, fill="#20242e", out=INK, wd=4, r=8)
    if tf < t < tf + .25: c.rect(-900, -500, 2000, 2600, fill=(255, 255, 255, 200)); 
    if t > tm: phone(c, lerp(900, 420, ease(seg(t, tm, tm + .4))), 560, .95, t, tm + .2)
    if t < tl + .7: c.text(430, 420, "¿LO MÁS LOCO?", 84 * pop(seg(t, 0, .3)), "#ffffff", stroke=8, sc=INK)
    return c.fin()

def e4(t, u, d, w, f):
    ty = wt(w, "yo", d * .5); tv = wt(w, "volando", d * .85)
    c = C(WALL); c.cam(lerp(280, 330, u), lerp(1030, 980, ease(u)), lerp(1.4, 1.2, ease(u)), shake=8 if ty < t < ty + .4 else 0, f=f)
    sala(c, t, florero=1)
    nz = lerp(105, 24, ease(seg(t, ty, ty + .6))) if t < tv else 0
    q = brayan(c, 220, G, 1.05, p=pose(aL=(-150, -20), aR=(150, 20)) if t > ty else pose(aL=(20, 20), aR=(-20, -20)), cara="grita" if t > ty else "triste", mira=1, nz=nz, f=f)
    if t > tv:
        k = seg(t, tv, d); hx, hy = q["head"]
        x, y = lerp(hx + 14, 1100, k), hy + 10 - math.sin(k * math.pi) * 380
        c.circ(x, y, 30, fill=RED, out=INK, wd=5)
        for j in range(4): c.line([(x - 50 - j * 30, y + 6 * j - 10), (x - 70 - j * 30, y + 6 * j - 10)], "#ffffff", 6)
    if ty < t: burbuja(c, 260, 720, "¡FUI YO!", 66, tail=(0, 110), u=seg(t, ty - .1, ty + .2))
    k = seg(t, .05, .35)
    if k > 0 and t < ty:
        c.rect(-20, 430, 680, 580, fill=RED, out=INK, wd=6, r=30); c.text(330, 505, "COMENTA", 82 * pop(k), "#ffffff", stroke=5, sc=INK)
        c.text(330, 640, "¿QUÉ HARÍAS TÚ?", 56, "#ffffff", stroke=6, sc=INK)
    return c.fin()

def e5(t, u, d, w, f):
    tp = wt(w, "pegó", d * .2); tb = wt(w, "buñuelos", d * .8)
    c = C(WALL); c.cam(lerp(700, 540, ease(u)), lerp(1000, 1040, u), lerp(1.5, 1.15, ease(seg(u, .2, .8))), shake=9 if tp < t < tp + .5 else 0, f=f)
    sala(c, t, florero=1)
    hit = t > tp
    q = papa(c, 800, G, p=pose(aR=(-110, -10), aL=(100, 20)), cara="miedo" if hit else "feliz", mira=-1)
    hx, hy = q["hand_r"]; c.ell(hx - 40, hy, 70, 16, fill="#e0e0e0", out=INK, wd=4)
    for k in range(4): c.circ(hx - 70 + k * 18, hy - 8, 4, fill="#e9c46a")
    nx, ny = q["head"]
    if hit:
        rr = 30 * pop(seg(t, tp, tp + .3)); c.circ(nx - 14 * 1.2, ny + 12, rr, fill=RED, out=INK, wd=5); c.circ(nx - 30, ny - 4, rr * .25, fill="#ff8a80")
    else:
        k = seg(t, 0, tp); c.circ(lerp(300, nx - 17, k), lerp(500, ny + 12, k), 30, fill=RED, out=INK, wd=5)
    for k in range(6): c.circ(nx - 20 + (k % 3) * 18, ny + 60 + (k // 3) * 14, 5, fill="#e9c46a")
    brayan(c, 250, G, 1.0, p=pose(aL=(-150, -30), aR=(150, 30)), cara="feliz", mira=1, nz=0)
    abuela(c, 480, G, p=pose(aR=(-120, -40), aL=(110, 40)), cara="enojo" if t > tb else "feliz", mira=1)
    if hit: honk(c, 800, 560, t, tp + .1, rot=8)
    if t > tb: c.text(560, 1450, "SE LO MERECÍA", 84 * pop(seg(t, tb, tb + .3)), "#ffd600", stroke=8, sc=INK, rot=-5)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("yonofui", ESC, None, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("yonofui", ESC, None)
