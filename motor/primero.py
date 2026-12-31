import sys, math, random
from dosd import *
INK, YEL = "#2b2118", "#ffd600"
RUB, MAMA, H1, H2 = "#f1faee", "#e76f51", "#2a9d8f", "#ffb703"
G = 1300
POST = post_papel

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def ruben(c, x, y, s=1.0, p=None, cara="neutral", mira=1, mandil=False):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("bigote",))
    nx, ny = q["neck"]; c.rect(nx - 46 * s, ny + 12 * s, nx + 46 * s, ny + 118 * s, fill=RUB, out=INK, wd=5, r=16 * s)
    c.ell(nx, ny + 104 * s, 50 * s, 24 * s, fill=RUB)
    if mandil:
        c.rect(nx - 36 * s, ny + 40 * s, nx + 36 * s, ny + 150 * s, fill="#ff8fab", out=INK, wd=4, r=8 * s)
        for k in range(3): c.circ(nx - 18 * s + k * 18 * s, ny + 95 * s, 6 * s, fill="#fff")
    return q

def mama(c, x, y, s=1.0, p=None, cara="feliz", mira=-1, lentes=False):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]; c.poly([(nx - 38 * s, ny + 12 * s), (nx + 38 * s, ny + 12 * s), (nx + 72 * s, ny + 160 * s), (nx - 72 * s, ny + 160 * s)], fill=MAMA, out=INK, wd=5)
    if lentes:
        hx, hy = q["head"]; c.rect(hx - 36 * s + mira * 10 * s, hy - 18 * s, hx - 4 * s + mira * 10 * s, hy + 2 * s, fill=INK, r=6 * s); c.rect(hx + 4 * s + mira * 10 * s, hy - 18 * s, hx + 36 * s + mira * 10 * s, hy + 2 * s, fill=INK, r=6 * s)
    return q

def nino(c, x, y, s=.7, col=H1, p=None, cara="feliz", mira=1, pelo=True):
    q = palito(c, x, y, s, INK, wd=10, p=p, cara=cara, mira=mira, acc=("pelo",) if pelo else ("moño",))
    nx, ny = q["neck"]; c.rect(nx - 34 * s, ny + 12 * s, nx + 34 * s, ny + 110 * s, fill=col, out=INK, wd=4, r=10 * s)
    return q

def llaves(c, x, y, t, s=1.0):
    a = math.sin(t * 12) * 18
    c.circ(x, y, 14 * s, out=INK, wd=4)
    for k in (-1, 1):
        ex, ey = x + math.sin(math.radians(a + k * 25)) * 50 * s, y + math.cos(math.radians(a + k * 25)) * 50 * s
        c.line([(x, y + 10 * s), (ex, ey)], "#e9c46a", 8 * s); c.circ(ex, ey, 10 * s, fill="#e9c46a", out=INK, wd=3)

def sala(c, t, cal=True):
    c.rect(-1400, -900, 2800, G, fill="#f6e7cb"); c.rect(-1400, -900, 2800, 500, fill="#ead2ac")
    c.rect(-1400, G, 2800, 3000, fill="#a47148"); c.line([(-1400, G), (2800, G)], INK, 7)
    if cal:
        c.rect(700, 520, 940, 760, fill="#fff", out=INK, wd=5); c.rect(700, 520, 940, 590, fill="#e63946", out=INK, wd=5)
        c.text(820, 555, "ENERO", 34, "#fff"); c.text(820, 680, "1", 110, INK)
    c.rect(60, 1010, 620, 1200, fill="#6a994e", out=INK, wd=6, r=24); c.rect(40, 880, 100, 1200, fill="#6a994e", out=INK, wd=6, r=20)
    c.rect(580, 880, 640, 1200, fill="#6a994e", out=INK, wd=6, r=20); c.rect(80, 1200, 120, G, fill=INK); c.rect(560, 1200, 600, G, fill=INK)

def trastes(c, x, y, n=8, s=1.0, sucio=True):
    for k in range(n):
        yy = y - k * 26 * s; xx = x + math.sin(k * 1.7) * 16 * s
        c.ell(xx, yy, 90 * s, 18 * s, fill="#fff", out=INK, wd=4)
        if sucio: c.circ(xx + 30 * s, yy - 4 * s, 9 * s, fill="#bc6c25")

def e0(t, u, d, w, f):
    tl = wt(w, "levantó", .4); ts = wt(w, "sillón", d * .3); tm = wt(w, "mamá", d * .55); tc = wt(w, "castigó", d * .7); tr = wt(w, "regla", d * .9)
    k = ease(seg(t, tm - .3, tc + .3))
    c = C("#f6e7cb"); c.cam(lerp(360, 560, k), lerp(1000, 980, k), lerp(1.7, 1.3, k), f=f); sala(c, t)
    ruben(c, 300, 1020, 1.05, p=pose(sit=True, aR=(-60, -60), aL=(60, 40), lean=-14), cara="feliz", mira=1)
    c.text(300, 760 + 10 * math.sin(t * 3), "z z z", 40, INK) if t < tm else None
    if t > tm - .3:
        q = mama(c, 820, G, 1.05, p=pose(aR=(-120, -60), aL=(60, 60)), cara="enojo" if t < tc else "feliz", mira=-1, lentes=True)
        llaves(c, q["hand_r"][0], q["hand_r"][1], t)
    if t > tc: hud(c, 540, 1560, "¡LO CASTIGÓ CON", 80, YEL, u=seg(t, tc, tc + .3), rot=-4, st=8)
    if t > tr - .3: hud(c, 540, 1670, "SU PROPIA REGLA!", 80, YEL, u=seg(t, tr - .3, tr), rot=-4, st=8)
    return c.fin()

def e1(t, u, d, w, f):
    tn = wt(w, "nunca", .4); td = wt(w, "dijo", d * .3); th = wt(w, "hagas", d * .4); ta = wt(w, "año", d * .7); tz = wt(w, "descanso", d * .9)
    c = C("#f6e7cb"); c.cam(lerp(480, 430, u), 1000, 1.45, f=f); sala(c, t, cal=False)
    trastes(c, 780, 1080, 10)  # pila al fondo
    c.rect(680, 1090, 880, G, fill="#adb5bd", out=INK, wd=5)
    ruben(c, 300, 1020, 1.05, p=pose(sit=True, aR=(-150, -20), aL=(60, 40), lean=-14), cara="feliz", mira=1)
    if t < tn + 1.4: hud(c, 540, 330, "DON RUBÉN", 96, u=seg(t, 0, .3), st=8); 
    if t < tn + 1.4: hud(c, 540, 440, "NUNCA AYUDA EN LA CASA", 46, YEL, u=seg(t, tn, tn + .3))
    if t > td: burbuja(c, 430, 640, "lo que hagas hoy,", 42, u=seg(t, td, td + .3))
    if t > th + .4: burbuja(c, 430, 740, "lo haces todo el año", 42, tail=(-80, 120), u=seg(t, th + .4, th + .7))
    if t > tz - .2: hud(c, 540, 1600, "«YO DESCANSO»", 100, YEL, u=seg(t, tz - .2, tz + .1), rot=-4, st=8)
    return c.fin()

def casa_fuera(c, t):
    c.rect(-1400, -900, 3200, G, fill="#a8dadc")
    c.rect(-300, 560, 560, G, fill="#f4a261", out=INK, wd=7); c.poly([(-360, 580), (130, 330), (620, 580)], fill="#9c6644", out=INK, wd=7)
    c.rect(300, 720, 500, 900, fill="#caf0f8", out=INK, wd=5); c.rect(40, 880, 220, G, fill="#6f4518", out=INK, wd=6)
    c.rect(-1400, G, 3200, 3200, fill="#6c757d"); c.line([(-1400, G), (3200, G)], INK, 7)

def coche(c, x, y, s=1.0, gente=0):
    c.rect(x - 260 * s, y - 170 * s, x + 260 * s, y - 50 * s, fill="#e63946", out=INK, wd=6, r=30 * s)
    c.poly([(x - 150 * s, y - 170 * s), (x - 90 * s, y - 270 * s), (x + 120 * s, y - 270 * s), (x + 190 * s, y - 170 * s)], fill="#e63946", out=INK, wd=6)
    c.poly([(x - 120 * s, y - 175 * s), (x - 75 * s, y - 250 * s), (x + 100 * s, y - 250 * s), (x + 155 * s, y - 175 * s)], fill="#caf0f8")
    for k in range(gente): c.circ(x - 60 * s + k * 70 * s, y - 210 * s, 26 * s, fill="#f1e4c8", out=INK, wd=4)
    for dx in (-160, 160): c.circ(x + dx * s, y - 50 * s, 48 * s, fill=INK); c.circ(x + dx * s, y - 50 * s, 20 * s, fill="#adb5bd")

def e2(t, u, d, w, f):
    ts = wt(w, "sonrió", .5); tl = wt(w, "llaves", d * .35); tb = wt(w, "subió", d * .65); tc = wt(w, "coche", d * .9)
    if t < tl + .5:
        c = C("#f6e7cb"); c.cam(700, 900, 1.9, f=f); sala(c, t, cal=False)
        q = mama(c, 700, G, 1.05, p=pose(aR=(-130, -60), aL=(30, 20)), cara="feliz", mira=1, lentes=True)
        if t > tl - .3: llaves(c, q["hand_r"][0], q["hand_r"][1], t, 1.3); hud(c, 540, 1560, "*clin clin*", 80, YEL, u=seg(t, tl - .3, tl), rot=-3, st=7)
        return c.fin()
    c = C("#a8dadc"); c.cam(620, 1040, 1.25, f=f); casa_fuera(c, t)
    k = seg(t, tb, tc + .2); cx = lerp(900, 900, 0) + 900 * ease(seg(t, tc + .3, d + .3))
    coche(c, cx, G + 10, 1.0, gente=int(4 * k))
    for j, col in enumerate((H1, H2)):
        if k < .4 + j * .3: nino(c, lerp(300 + j * 100, 800, ease(seg(t, tl + .5 + j * .2, tb + j * .3))), G, .7, col, p=caminar(t + j, 2.4, 26), mira=1)
    if k < .9: mama(c, lerp(150, 780, ease(seg(t, tl + .5, tc))), G, .95, p=caminar(t, 2, 22), cara="feliz", mira=1)
    ruben(c, 400, 900, .6, p=pose(), cara="miedo", mira=1) if t > tc else None  # en la ventana
    c.rect(300, 720, 500, 900, out=INK, wd=5)
    if t > tc: hud(c, 540, 1600, "¡TODOS AL COCHE!", 92, YEL, u=seg(t, tc, tc + .3), rot=-4, st=8)
    return c.fin()

def playa(c, t):
    c.rect(-1400, -900, 2800, 1000, fill="#90e0ef"); c.circ(880, 420, 110, fill="#ffd166", out=INK, wd=5)
    c.rect(-1400, 1000, 2800, 1140, fill="#0077b6")
    for k in range(-8, 16): c.arc(k * 120 + 40 * math.sin(t * 2), 1010 + 30 * (k % 2), 50, 200, 340, "#fff", 6)
    c.rect(-1400, 1140, 2800, 3000, fill="#f9dcc4"); c.line([(-1400, 1140), (2800, 1140)], INK, 5)
    c.line([(160, G), (220, 780)], INK, 10); c.poly([(30, 820), (220, 700), (400, 830)], fill="#ef476f", out=INK, wd=6)

def e3(t, u, d, w, f):
    tl = wt(w, "loco", .4); tp = wt(w, "playa", d * .3); tg = wt(w, "gritó", d * .45); th = wt(w, "hago", d * .65); ta = wt(w, "año", d * .9)
    if t < tl + .5:
        c = C("#ffd166"); c.cam(540, 960, 1.0 + .1 * u, f=f); c.rect(-200, -200, 1400, 2200, fill="#ffd166")
        for k in range(16):
            a = k * math.pi / 8 + t; c.poly([(540, 960), (540 + 1600 * math.cos(a), 960 + 1600 * math.sin(a)), (540 + 1600 * math.cos(a + .2), 960 + 1600 * math.sin(a + .2))], fill="#f4a261")
        hud(c, 540, 900, "¿LO MÁS LOCO?", 110, u=seg(t, 0, .3), st=9)
        return c.fin()
    k = ease(seg(t, tg - .3, tg + .5))
    c = C("#90e0ef"); c.cam(lerp(540, 600, k), lerp(1060, 1020, k), lerp(1.2, 1.55, k), f=f); playa(c, t)
    nino(c, 330, G, .7, H1, p=caminar(t, 2.8, 30), mira=1); nino(c, 900, G, .7, H2, p=pose(aR=(-160, -10), aL=(160, 10)), mira=-1, pelo=False)
    mama(c, 620, G, 1.05, p=pose(aR=(-170, -10), aL=(170, 10)) if t > tg else pose(aR=(-40, -20), aL=(40, 20)), cara="grita" if t > tg else "feliz", mira=1, lentes=True)
    if t > tp: hud(c, 540, 330, "¡A LA PLAYA!", 84, YEL, u=seg(t, tp, tp + .3), st=8)
    if t > tg: burbuja(c, 620, 700, "¡lo que hago hoy,", 36, u=seg(t, tg, tg + .3))
    if t > th: burbuja(c, 620, 800, "lo hago todo el año!", 36, tail=(0, 110), u=seg(t, th, th + .3))
    return c.fin()

def cel(c, sx, sy, t, foto=1.0):
    X = lambda v: c.cx + (sx + v - 540) / c.z; Y = lambda v: c.cy + (sy + v - 960) / c.z; z = c.z
    c.rect(X(-260), Y(-460), X(260), Y(460), fill="#111", out="#444", wd=10 / z, r=60 / z)
    c.rect(X(-235), Y(-420), X(235), Y(420), fill="#e5ddd5", r=40 / z)
    c.rect(X(-235), Y(-420), X(235), Y(-300), fill="#075e54", r=40 / z); c.text(X(0), Y(-360), "FAMILIA", 40 / z, "#fff")
    if foto > 0:
        k = pop(foto); c.rect(X(-200), Y(-260), X(-200 + 400 * k), Y(-260 + 330 * k), fill="#90e0ef", out="#fff", wd=10 / z)
        if k > .6:
            c.rect(X(-200), Y(-120), X(200), Y(-30), fill="#0077b6"); c.rect(X(-200), Y(-30), X(200), Y(70), fill="#f9dcc4")
            c.circ(X(120), Y(-200), 34 / z, fill="#ffd166")
            for j in range(3): c.circ(X(-120 + j * 90), Y(-10), 26 / z, fill="#f1e4c8", out=INK, wd=3 / z)
        c.rect(X(-200), Y(110), X(180), Y(200), fill="#dcf8c6", r=14 / z); c.text(X(-180), Y(155), "¡lo que hago hoy...!", 30 / z, "#111", anchor="lm")

def e4(t, u, d, w, f):
    ts = wt(w, "Suscríbete", .1); tv = wt(w, "foto", d * .3); tm = wt(w, "mar", d * .55); tp = wt(w, "pila", d * .8); tt = wt(w, "trastes", d * .9)
    if t < tm + .3:
        c = C("#f6e7cb"); c.cam(540, 960, 1.0, f=f); sala(c, t, cal=False)
        cel(c, 540, 1080, t, foto=seg(t, tv - .3, tv))
        hud(c, 540, 330, "SUSCRÍBETE", 100, u=seg(t, 0, .3), st=8); hud(c, 540, 440, "SI TU PAPÁ ES DON RUBÉN", 56, YEL, u=seg(t, .2, .5))
        return c.fin()
    k = ease(seg(t, tm + .3, tp + .3))
    c = C("#f6e7cb"); c.cam(560, lerp(1000, 900, k), lerp(1.5, 1.15, k), shake=10 if tp < t < tp + .5 else 2, f=f); sala(c, t, cal=False)
    c.rect(560, 1090, 1100, G, fill="#adb5bd", out=INK, wd=5)
    for j in range(4): trastes(c, 640 + j * 120, 1090, 6 + j * 3 + int(8 * seg(t, tp - .3, tp + .4)), .8)
    ruben(c, 380, G, 1.05, p=pose(aR=(-120, -40), aL=(120, 40)), cara="miedo", mira=1)
    if t > tt - .2: hud(c, 540, 1600, "¡Y ÉL CON LOS TRASTES!", 76, YEL, u=seg(t, tt - .2, tt + .1), rot=-4, st=8)
    return c.fin()

def e5(t, u, d, w, f):
    tn = wt(w, "noche", .5); tb = wt(w, "brillaba", d * .25); tm = wt(w, "mandil", d * .45); tl = wt(w, "lavo", d * .65); ta = wt(w, "año", d * .9)
    k = ease(seg(t, tm - .3, tm + .4))
    c = C("#f6e7cb"); c.cam(lerp(620, 470, k), lerp(980, 960, k), lerp(1.2, 1.5, k), f=f); sala(c, t, cal=False)
    c.rect(-1400, -900, 2800, 260, fill="#1d3557"); c.circ(820, 120, 50, fill="#fff3b0")
    c.rect(560, 1090, 1100, G, fill="#adb5bd", out=INK, wd=5)
    for j in range(4): trastes(c, 640 + j * 120, 1090, 6, .8, sucio=False)
    if t > tb:
        for j in range(10):
            r = random.Random(j); ph = (t * 1.5 + j * .3) % 1; x, y = r.uniform(560, 1100), r.uniform(800, 1080)
            sz = 30 * math.sin(ph * math.pi); c.poly([(x, y - sz), (x + sz * .3, y), (x, y + sz), (x - sz * .3, y)], fill="#fff"); c.poly([(x - sz, y), (x, y - sz * .3), (x + sz, y), (x, y + sz * .3)], fill="#fff")
    ruben(c, 420, G, 1.05, p=pose(aR=(-150, -30), aL=(60, 40)), cara="feliz", mira=1, mandil=t > tm - .5)
    mama(c, 900, G, 1.0, p=pose(aR=(-60, -80), aL=(60, 80)), cara="feliz", mira=-1, lentes=True)
    nino(c, 1020, G, .65, H1, mira=-1); nino(c, 780, G, .65, H2, mira=-1, pelo=False)
    if t > tb: hud(c, 540, 330, "LA COCINA BRILLABA", 80, YEL, u=seg(t, tb, tb + .3), st=8)
    if t > tl - .3: burbuja(c, 470, 640, "si lavo hoy, ¿me llevan", 38, u=seg(t, tl - .3, tl))
    if t > tl + .4: burbuja(c, 470, 740, "todo el año?", 44, tail=(-20, 110), u=seg(t, tl + .4, tl + .7))
    if t > ta: hud(c, 540, 1620, "¡TODO EL AÑO!", 100, YEL, u=seg(t, ta, ta + .3), rot=-4, st=8)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("primero", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("primero", ESC, POST)
