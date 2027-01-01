import sys, math, random
from dosd import *
INK, YEL, ORO = "#3b2a1e", "#ffd166", "#ffe8a3"
ROSA, DIEGO = "#c9184a", "#1d3557"
G = 1300
POST = post_papel

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def rosa(c, x, y, s=1.05, p=None, cara="neutral", mira=1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]; c.poly([(nx - 40 * s, ny + 12 * s), (nx + 40 * s, ny + 12 * s), (nx + 66 * s, ny + 165 * s), (nx - 66 * s, ny + 165 * s)], fill=ROSA, out=INK, wd=5)
    c.poly([(nx - 50 * s, ny + 8 * s), (nx + 50 * s, ny + 8 * s), (nx + 30 * s, ny + 64 * s), (nx - 30 * s, ny + 64 * s)], fill="#6a4c93", out=INK, wd=4)  # rebozo
    return q

def diego(c, x, y, s=.95, p=None, cara="feliz", mira=-1, toga=False):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("pelo",))
    nx, ny = q["neck"]
    if toga:
        c.poly([(nx - 44 * s, ny + 12 * s), (nx + 44 * s, ny + 12 * s), (nx + 60 * s, ny + 180 * s), (nx - 60 * s, ny + 180 * s)], fill="#22223b", out=INK, wd=5)
        hx, hy = q["head"]; top = hy - q["hr"]
        c.poly([(hx - 60 * s, top), (hx, top - 24 * s), (hx + 60 * s, top), (hx, top + 18 * s)], fill="#22223b", out=INK, wd=3); c.line([(hx + 40 * s, top), (hx + 50 * s, top + 50 * s)], YEL, 4 * s)
    else:
        c.rect(nx - 40 * s, ny + 12 * s, nx + 40 * s, ny + 120 * s, fill="#fff", out=INK, wd=5, r=12 * s); c.poly([(nx - 8 * s, ny + 14 * s), (nx + 8 * s, ny + 14 * s), (nx, ny + 60 * s)], fill=DIEGO)
    return q

def zapato(c, x, y, s=1.0, d=1, roto=True, nuevo=False, t=0.0):
    col = "#5e3b1f" if not nuevo else "#1b1b1b"
    c.poly([(x - 70 * d * s, y), (x - 70 * d * s, y - 50 * s), (x - 10 * d * s, y - 60 * s), (x + 60 * d * s, y - 30 * s), (x + 80 * d * s, y)], fill=col, out=INK, wd=5 * s)
    c.rect(min(x - 74 * d * s, x + 84 * d * s), y - 8 * s, max(x - 74 * d * s, x + 84 * d * s), y + 8 * s, fill="#2b2118", r=4 * s)
    if roto:
        c.rect(x - 10 * s, y - 50 * s, x + 40 * s, y - 20 * s, fill="#d9d9d9", out="#999", wd=2 * s)  # cinta
        c.line([(x - 6 * s, y - 35 * s), (x + 36 * s, y - 35 * s)], "#aaa", 2 * s)
        c.poly([(x + 60 * d * s, y - 10 * s), (x + 80 * d * s, y - 14 * s), (x + 74 * d * s, y)], fill="#f1e4c8")  # dedo asomado
    if nuevo:
        c.circ(x - 20 * d * s, y - 40 * s, 10 * s, fill="#fff"); c.line([(x + 10 * d * s, y - 50 * s), (x + 40 * d * s, y - 36 * s)], "#fff", 4 * s)

def calle(c, t, amanecer=0.0):
    sky = (lerp(255, 255, amanecer), lerp(183, 214, amanecer), lerp(130, 165, amanecer))
    c.rect(-3000, -1400, 5000, G, fill="#%02x%02x%02x" % tuple(int(v) for v in sky))
    c.circ(840, lerp(1150, 700, amanecer), 110, fill="#ffd166")
    for k in range(-10, 20):
        x = k * 260 - (t * 120) % 260; c.poly([(x - 160, G), (x, G - 180 - (k % 3) * 60), (x + 160, G)], fill="#e9c46a" if k % 2 else "#f4a261")
    c.rect(-3000, G, 5000, 3000, fill="#bc8a5f"); c.line([(-3000, G), (5000, G)], INK, 7)

def escenario(c, t, luz=None):
    c.rect(-1400, -1400, 2800, 3000, fill="#3c1642")
    c.rect(-200, 300, 1300, 380, fill="#c9184a", out=INK, wd=5); c.text(540, 340, "GRADUACIÓN 2027", 48, "#fff", stroke=3, sc=INK)
    for k in range(-2, 12): c.rect(k * 120, 380, k * 120 + 60, 900, fill="#7b2cbf")
    c.rect(-1400, 900, 2800, 960, fill="#5a189a", out=INK, wd=5)
    if luz: c.poly([(luz[0] - 60, -200), (luz[0] + 60, -200), (luz[0] + 180, luz[1]), (luz[0] - 180, luz[1])], fill=(255, 240, 180, 70))

def e0(t, u, d, w, f):
    tz = wt(w, "zapatos", .6); tg = wt(w, "graduación", d * .55); te = wt(w, "escenario", d * .9)
    if t < tg - .2:
        c = C("#ffb782"); c.cam(560, 1250, 2.3, shake=2, f=f); calle(c, t * 2, .3)
        ph = math.sin(t * 9)
        zapato(c, 470 + 50 * ph, G - max(0, ph) * 40, 1.1, 1, t=t); zapato(c, 620 - 50 * ph, G - max(0, -ph) * 40, 1.1, 1, t=t)
        hud(c, 540, 330, "1 AÑO", 130, u=seg(t, .05, .35), st=9); hud(c, 540, 470, "CON LOS ZAPATOS ROTOS", 56, YEL, u=seg(t, tz - .3, tz))
        return c.fin()
    c = C("#3c1642"); k = ease(seg(t, tg - .2, te)); c.cam(540, lerp(900, 1000, k), lerp(1.3, 1.1, k), f=f)
    escenario(c, t, luz=(lerp(700, 300, k), 1500))
    diego(c, 760, 900, 1.0, p=pose(aR=(-100, -20), aL=(-150, 30)), toga=True, cara="feliz", mira=-1)
    c.line([(680, 900), (680, 700)], "#444", 6); c.circ(680, 692, 14, fill="#222")
    for k2 in range(6): palito(c, 40 + k2 * 200 + (60 if k2 >= 2 else 0), 1500, .9, INK, wd=9, cara="feliz", mira=0)
    rosa(c, 340, 1500, 1.0, p=pose(aL=(150, 30), aR=(-150, -30)), cara="miedo", mira=1)
    if t > te: hud(c, 540, 1700, "¡LA LLAMÓ AL ESCENARIO!", 70, YEL, u=seg(t, te, te + .3), rot=-3, st=8)
    return c.fin()

def e1(t, u, d, w, f):
    tn = wt(w, "nunca", .3); tc = wt(w, "cinta", d * .4); te = wt(w, "escuela", d * .8)
    c = C("#fde4cf"); c.cam(lerp(560, 580, u), 1030, 1.5, f=f)
    c.rect(-1400, -1400, 2800, G, fill="#fde4cf"); c.rect(-1400, G, 2800, 3000, fill="#b08968"); c.line([(-1400, G), (2800, G)], INK, 7)
    c.rect(480, 1060, 900, 1090, fill="#7f5539", out=INK, wd=5); c.rect(520, 1090, 550, G, fill=INK); c.rect(830, 1090, 860, G, fill=INK)
    q = rosa(c, 380, G, 1.05, p=pose(aR=(-80, -60 + 20 * math.sin(t * 6)), aL=(-60, -40)), cara="neutral", mira=1)
    zapato(c, 600, 1058, 1.0, 1, roto=t > tc - .3)
    if t < tc: c.circ(560, 1020, 30, out="#aaa", wd=10)
    # frasco de colegiatura
    c.rect(700, 900, 840, 1058, fill=(220, 240, 255, 170), out=INK, wd=4, r=14)
    for j in range(int(6 + seg(t, te - .5, te + .5) * 8)): c.ell(770, 1046 - j * 10, 40, 8, fill="#e9c46a", out=INK, wd=2)
    c.rect(680, 960, 860, 1000, fill="#fff", out=INK, wd=2); c.text(770, 980, "ESCUELA DIEGO", 20, INK)
    hud(c, 540, 300, "DOÑA ROSA", 100, u=seg(t, 0, .3), st=8); hud(c, 540, 410, "NUNCA SE COMPRA NADA", 56, YEL, u=seg(t, tn - .2, tn + .1))
    if t > tc: hud(c, 540, 1650, "¡ZAPATOS CON CINTA!", 80, YEL, u=seg(t, tc, tc + .3), rot=-4, st=8)
    return c.fin()

def e2(t, u, d, w, f):
    tc = wt(w, "Caminaba", .3); th = wt(w, "hora", d * .2); tr = wt(w, "rezando", d * .45); tf = wt(w, "falte", d * .85)
    c = C("#ffb782"); c.cam(500, 1020, 1.6, f=f); calle(c, t, amanecer=u)
    rosa(c, 420, G, 1.0, p=caminar(t, 1.6, 26) if t < tr else pose(aL=(-160, 40), aR=(160, -40), lL=(8, 0), lR=(-8, 0)), cara="neutral" if t < tr else "triste", mira=1)
    hud(c, 540, 300, "1 HORA", 100, u=seg(t, th - .3, th), st=8); hud(c, 540, 400, "CAMINANDO CADA MAÑANA", 50, YEL, u=seg(t, th, th + .3))
    if t > tr: burbuja(c, 500, 720, "que a mi hijo no le falte nada", 30, tail=(-60, 100), u=seg(t, tr, tr + .3))
    if t > tr: c.glow(420, 870, 120, (255, 232, 163), 80)
    return c.fin()

def escuela(c):
    c.rect(-1400, -1400, 2800, G, fill="#a8dadc"); c.rect(300, 500, 1400, G, fill="#f1faee", out=INK, wd=6)
    c.rect(300, 440, 1400, 520, fill="#457b9d", out=INK, wd=5); c.text(850, 480, "SECUNDARIA", 50, "#fff")
    for k in range(8): c.line([(560 + k * 40, 760), (560 + k * 40, G)], "#555", 8)
    c.line([(540, 760), (880, 760)], "#555", 10)
    c.rect(-1400, G, 2800, 3000, fill="#adb5bd"); c.line([(-1400, G), (2800, G)], INK, 7)

def e3(t, u, d, w, f):
    td = wt(w, "dejaba", .4); tv = wt(w, "vergüenza", d * .85); tp = wt(w, "creyó", d * .6)
    c = C("#a8dadc"); k = ease(seg(t, tp - .2, tp + .5)); c.cam(lerp(560, 330, k), lerp(1000, 1200, k), lerp(1.35, 2.0, k), f=f); escuela(c)
    diego(c, 660, G, .95, p=pose(aL=(-100, -10), aR=(20, 10)), cara="neutral", mira=-1)
    q = rosa(c, 330, G, 1.05, p=pose(aR=(-40, -20)), cara="triste" if t > td else "feliz", mira=1 if t < tp else 0)
    if t > td: burbuja(c, 700, 650, "aquí nomás, ma", 40, tail=(-20, 110), u=seg(t, td, td + .3))
    if t > tp:  # mira sus zapatos
        c.circ(330, G - 20, 90, out=YEL, wd=6)
    if t > tv: hud(c, 540, 1650, "¿LE DABA VERGÜENZA?", 80, YEL, u=seg(t, tv, tv + .3), rot=-4, st=8)
    return c.fin()

def e4(t, u, d, w, f):
    tb = wt(w, "bonito", .5); tg = wt(w, "graduación", d * .45); tm = wt(w, "micrófono", d * .65); tn = wt(w, "nombre", d * .85)
    if t < tb + .5:
        c = C("#ffd166"); c.cam(540, 960, 1.0 + .1 * u, f=f); c.rect(-200, -200, 1400, 2200, fill=ORO)
        for k in range(16):
            a = k * math.pi / 8 + t * .6; c.poly([(540, 960), (540 + 1600 * math.cos(a), 960 + 1600 * math.sin(a)), (540 + 1600 * math.cos(a + .2), 960 + 1600 * math.sin(a + .2))], fill="#ffd166")
        hud(c, 540, 900, "¿LO MÁS BONITO?", 104, u=seg(t, 0, .3), st=9)
        return c.fin()
    k = ease(seg(t, tn - .2, tn + .5))
    c = C("#3c1642"); c.cam(lerp(660, 420, k), lerp(820, 1200, k), lerp(1.5, 1.2, k), f=f); escenario(c, t, luz=(lerp(700, 300, k), 1500 if k > .5 else 900))
    diego(c, 760, 900, 1.0, p=pose(aR=(-100, -20), aL=(-150, 30)), toga=True, cara="feliz", mira=-1)
    c.line([(680, 900), (680, 700)], "#444", 6); c.circ(680, 692, 14, fill="#222")
    for k2 in range(6): palito(c, 40 + k2 * 200 + (60 if k2 >= 2 else 0), 1500, .9, INK, wd=9, cara="feliz", mira=0)
    rosa(c, 340, 1500, 1.0, p=pose(aL=(150, 30), aR=(-150, -30)) if t > tn else pose(), cara="miedo" if t > tn else "neutral", mira=1)
    if t > tm: burbuja(c, 560, 580, "¡ROSA, MI MAMÁ!", 44, tail=(120, 100), u=seg(t, tn - .3, tn))
    return c.fin()

def e5(t, u, d, w, f):
    tb = wt(w, "bendice", .3); tc = wt(w, "caja", d * .45); ta = wt(w, "ahorrando", d * .7); tl = wt(w, "lonche", d * .9)
    c = C("#3c1642"); c.cam(lerp(530, 540, u), 780, 1.9, f=f); escenario(c, t, luz=(520, 900))
    rosa(c, 380, 900, .9, p=pose(aL=(150, 30), aR=(-150, -30)), cara="llora", mira=1)
    q = diego(c, 680, 900, .85, p=pose(aR=(-120, -20), aL=(-120, 20)), toga=True, cara="feliz", mira=-1)
    if t > tc - .3:
        a = pop(seg(t, tc - .3, tc)); c.rect(540 - 70 * a, 780 - 50 * a, 540 + 70 * a, 780 + 50 * a, fill="#e5989b", out=INK, wd=4); c.line([(540, 730), (540, 830)], YEL, 8); c.line([(470, 780), (610, 780)], YEL, 8)
    if t < tc:
        hud(c, 540, 1500, "SUSCRÍBETE", 100, u=seg(t, 0, .3), st=8); hud(c, 540, 1610, "Y BENDICE A TU MAMÁ", 60, YEL, u=seg(t, tb - .2, tb + .1))
    if t > ta:
        hud(c, 540, 1520, "1 AÑO AHORRANDO", 80, u=seg(t, ta, ta + .3), rot=-3, st=8); hud(c, 540, 1630, "LO DE SU LONCHE", 80, YEL, u=seg(t, tl - .3, tl), rot=-3, st=8)
    return c.fin()

def e6(t, u, d, w, f):
    tz = wt(w, "zapatos", .4); tn = wt(w, "nota", d * .3); ts = wt(w, "sola", d * .55); ta = wt(w, "acompaño", d * .9)
    if t < ts:
        c = C("#3c1642"); c.cam(540, 800, 1.8, f=f); escenario(c, t, luz=(540, 900))
        c.glow(540, 820, 180, (255, 232, 163), int(120 * seg(t, 0, .6)))
        c.rect(420, 780, 660, 880, fill="#e5989b", out=INK, wd=4)
        zapato(c, 480, 800, .75, 1, roto=False, nuevo=True); zapato(c, 600, 800, .75, 1, roto=False, nuevo=True)
        if t > tn:
            a = pop(seg(t, tn, tn + .3)); c.rect(540 - 200 * a, 560 - 70 * a, 540 + 200 * a, 560 + 70 * a, fill="#fffdf5", out=INK, wd=3, r=4)
            if a > .9: c.text(540, 540, "para que ya no", 28, INK, font=FG); c.text(540, 580, "camines sola, ma", 28, INK, font=FG)
        hud(c, 540, 1500, "¡ZAPATOS NUEVOS!", 90, YEL, u=seg(t, tz - .2, tz + .1), rot=-3, st=8)
        return c.fin()
    c = C("#ffb782"); c.cam(560, 1050, 1.45, f=f); calle(c, t, amanecer=1)
    rosa(c, 420, G, 1.0, p=caminar(t, 1.6, 26), cara="feliz", mira=1)
    diego(c, 620, G, .95, p=caminar(t + .3, 1.6, 26), cara="feliz", mira=-1)
    c.line([(470, 1080), (570, 1080)], INK, 10)  # de la mano
    hud(c, 540, 330, "«AHORA YO", 100, u=seg(t, ts, ts + .3), st=8); hud(c, 540, 450, "TE ACOMPAÑO»", 100, YEL, u=seg(t, ta - .4, ta - .1), st=8)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("zapatos", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("zapatos", ESC, POST)
