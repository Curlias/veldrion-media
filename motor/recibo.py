import sys, math, random
from dosd import *
INK, YEL = "#2b2118", "#ffd600"
FID, MAMA, NINO = "#3a6ea5", "#c1121f", "#f4a261"
NOCHE = "#1d2545"
G = 1300
POST = post_papel

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def fidel(c, x, y, s=1.05, p=None, cara="enojo", mira=1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("bigote",))
    nx, ny = q["neck"]; c.rect(nx - 46 * s, ny + 12 * s, nx + 46 * s, ny + 118 * s, fill=FID, out=INK, wd=5, r=14 * s)
    c.ell(nx, ny + 106 * s, 48 * s, 22 * s, fill=FID)
    hx, hy = q["head"]; c.arc(hx, hy, q["hr"] * .95, 230, 310, INK, 8 * s)  # calvita con pelo a los lados
    return q

def mama(c, x, y, s=1.0, p=None, cara="enojo", mira=-1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]; c.poly([(nx - 40 * s, ny + 12 * s), (nx + 40 * s, ny + 12 * s), (nx + 64 * s, ny + 160 * s), (nx - 64 * s, ny + 160 * s)], fill=MAMA, out=INK, wd=5)
    return q

def nino(c, x, y, s=.7, p=None, cara="feliz", mira=1):
    q = palito(c, x, y, s, INK, wd=10, p=p, cara=cara, mira=mira, acc=("pelo",))
    nx, ny = q["neck"]; c.rect(nx - 34 * s, ny + 12 * s, nx + 34 * s, ny + 110 * s, fill=NINO, out=INK, wd=4, r=10 * s)
    return q

def recibo(c, x, y, s=1.0, rot=0):
    c.rect(x - 150 * s, y - 200 * s, x + 150 * s, y + 200 * s, fill="#fffdf5", out=INK, wd=5 * s, r=6 * s)
    c.rect(x - 150 * s, y - 200 * s, x + 150 * s, y - 130 * s, fill="#2a9d8f", out=INK, wd=5 * s)
    c.text(x, y - 165 * s, "RECIBO DE LUZ", 30 * s, "#fff")
    for k in range(4): c.line([(x - 110 * s, y - 90 * s + k * 40 * s), (x + 110 * s, y - 90 * s + k * 40 * s)], "#ccc", 6 * s)
    c.text(x, y + 100 * s, "TOTAL", 30 * s, INK); c.text(x, y + 150 * s, "$4,000", 66 * s, "#e63946", stroke=3 * s, sc=INK)

def reno(c, x, y, s=1.0, t=0.0, luz=1.0):
    """reno inflable gigante; y = base"""
    if luz > 0:
        c.circ(x, y - 380 * s, 460 * s, fill=(255, 220, 120, int(50 * luz)))
    b = 1 + .02 * math.sin(t * 3)
    c.ell(x, y - 300 * s * b, 230 * s, 170 * s, fill="#a0522d", out=INK, wd=7 * s)  # cuerpo
    for dx in (-140, -60, 60, 140): c.rect(x + dx * s - 24 * s, y - 180 * s, x + dx * s + 24 * s, y, fill="#8b4513", out=INK, wd=5 * s, r=10 * s)
    c.ell(x + 170 * s, y - 520 * s * b, 110 * s, 95 * s, fill="#a0522d", out=INK, wd=7 * s)  # cabeza
    c.line([(x + 130 * s, y - 600 * s), (x + 90 * s, y - 720 * s), (x + 40 * s, y - 760 * s)], "#6f4518", 14 * s); c.line([(x + 95 * s, y - 700 * s), (x + 150 * s, y - 760 * s)], "#6f4518", 12 * s)
    c.line([(x + 210 * s, y - 600 * s), (x + 250 * s, y - 720 * s), (x + 300 * s, y - 760 * s)], "#6f4518", 14 * s); c.line([(x + 245 * s, y - 700 * s), (x + 200 * s, y - 760 * s)], "#6f4518", 12 * s)
    for d in (-30, 30): c.circ(x + 170 * s + d * s, y - 540 * s, 14 * s, fill=INK)
    nr = 34 * s * (1 + .15 * math.sin(t * 8))
    if luz > 0: c.circ(x + 270 * s, y - 500 * s, nr * 2.2, fill=(255, 40, 40, int(90 * luz)))
    c.circ(x + 270 * s, y - 500 * s, nr, fill="#ff2b2b" if luz > 0 else "#7a1d1d", out=INK, wd=4 * s)
    for k in range(14):  # foquitos alrededor
        a = k / 14 * math.pi * 2; on = luz > 0 and (k + int(t * 6)) % 3 != 0
        c.circ(x + 250 * s * math.cos(a), y - 300 * s + 185 * s * math.sin(a), 12 * s, fill=("#ffd166", "#06d6a0", "#ef476f")[k % 3] if on else "#555")

def casa(c, t, ventanas=(1, 1, 1, 1), azotea_reno=False, luz_reno=1.0):
    c.rect(-1400, -1400, 2800, G, fill=NOCHE)
    for k in range(30): r = random.Random(k); c.circ(r.uniform(-400, 1500), r.uniform(-900, 500), 4, fill="#fff")
    c.rect(180, 560, 900, G, fill="#e9c46a", out=INK, wd=7); c.rect(160, 540, 920, 580, fill="#bc6c25", out=INK, wd=6)
    pos = ((300, 680), (640, 680), (300, 960), (640, 960))
    for (x, y), on in zip(pos, ventanas):
        c.rect(x - 90, y - 80, x + 90, y + 80, fill="#ffe8a3" if on else "#2b2d42", out=INK, wd=6)
        c.line([(x, y - 80), (x, y + 80)], INK, 4); c.line([(x - 90, y), (x + 90, y)], INK, 4)
    c.rect(470, 1100, 570, G, fill="#6f4518", out=INK, wd=5)
    if azotea_reno: reno(c, 560, 540, .55, t, luz_reno)
    c.rect(-1400, G, 2800, 3000, fill="#3a3a3a"); c.line([(-1400, G), (2800, G)], INK, 7)

def e0(t, u, d, w, f):
    ta = wt(w, "apagó", .3); tr = wt(w, "recibo", d * .4); tc = wt(w, "culpable", d * .7)
    ven = tuple(0 if t > ta + k * .25 else 1 for k in range(4))
    k = ease(seg(t, tc - .3, tc + .4))
    c = C(NOCHE); c.cam(560, lerp(900, 660, k), lerp(1.15, 1.05, k), shake=6 if any(abs(t - (ta + j * .25)) < .08 for j in range(4)) else 1, f=f)
    casa(c, t, ven, azotea_reno=True, luz_reno=1.0)
    fidel(c, 780, G, .95, p=pose(aR=(-60, -40), aL=(60, 20), lean=-10), cara="grita" if t < tc else "miedo", mira=-1)
    c.line([(780, G - 40), (900, G), (1100, G)], "#111", 8)
    hud(c, 540, 280, "¡APAGÓ TODA LA CASA!", 76, u=seg(t, ta - .2, ta + .1), st=8)
    if t > tc: hud(c, 540, 1660, "¡Y EL CULPABLE ERA ÉL!", 78, YEL, u=seg(t, tc, tc + .3), rot=-4, st=8)
    return c.fin()

def sala(c, t, tele=True, focos=1.0):
    c.rect(-1400, -1400, 2800, G, fill="#ffd6a5"); c.rect(-1400, G, 2800, 3000, fill="#9c6644"); c.line([(-1400, G), (2800, G)], INK, 7)
    for k in range(12):  # guirnalda de foquitos
        x = 120 + k * 80; y = 520 + 30 * math.sin(k * .9)
        if k < 11: c.line([(x, y), (x + 80, 520 + 30 * math.sin((k + 1) * .9))], "#2d6a4f", 5)
        fy = y + 30 + (1 - focos) * (G - y) * (1 if (k % 2) else .9)
        on = focos >= 1 and (k + int(t * 5)) % 3 != 0
        c.ell(x, min(G - 14, fy), 12, 18, fill=("#ffd166", "#ef476f", "#06d6a0")[k % 3] if on else "#777", out=INK, wd=2)
    c.rect(660, 820, 1000, 1080, fill="#222", out=INK, wd=7, r=10); c.rect(800, 1080, 860, 1150, fill=INK); c.rect(720, 1150, 940, 1170, fill=INK)
    if tele:
        c.rect(680, 840, 980, 1060, fill="#ffafcc"); c.circ(800, 925, 38, fill="#e63946"); c.circ(860, 925, 38, fill="#e63946"); c.poly([(765, 940), (895, 940), (830, 1010)], fill="#e63946")
    c.rect(90, 1040, 560, 1200, fill="#588157", out=INK, wd=6, r=20); c.rect(120, 1200, 150, G, fill=INK); c.rect(500, 1200, 530, G, fill=INK)

def e1(t, u, d, w, f):
    tn = wt(w, "nunca", .3); tl = wt(w, "Llegó", d * .45); tc = wt(w, "cuatro", d * .8)
    c = C("#ffd6a5"); k = ease(seg(t, tl, tc))
    c.cam(lerp(560, 580, k), lerp(980, 900, k), lerp(1.5, 1.35, k), shake=16 if tc < t < tc + .5 else 0, f=f); sala(c, t)
    q = fidel(c, 610, G, 1.05, p=pose(aR=(-140, -30), aL=(-140, 30)), cara="neutral" if t < tc else "grita", mira=1)
    if t > tl:
        s = lerp(.5, 1.25, ease(seg(t, tc - .2, tc + .3))); recibo(c, lerp(q["hand_r"][0] + 60, 600, ease(seg(t, tc - .2, tc + .3))), lerp(q["hand_r"][1] - 80, 760, ease(seg(t, tc - .2, tc + .3))), s)
    if t < tl: hud(c, 540, 1620, "DON FIDEL NUNCA", 74, u=seg(t, tn - .2, tn + .1), rot=-3, st=8); hud(c, 540, 1720, "ACEPTA UN ERROR", 74, YEL, u=seg(t, tn + .3, tn + .6), rot=-3, st=8)
    if t > tc: hud(c, 540, 300, "¡$4,000 DE LUZ!", 100, YEL, u=seg(t, tc, tc + .3), st=9)
    return c.fin()

def e2(t, u, d, w, f):
    td = wt(w, "Desconectó", .2); tf = wt(w, "foquitos", d * .55); tb = wt(w, "bañó", d * .75); tr = wt(w, "fría", d * .9)
    if t < tb:
        c = C("#ffd6a5"); c.cam(lerp(600, 580, u), 1010, 1.3, shake=10 if td < t < td + .4 else 1, f=f)
        sala(c, t, tele=t < td + .2, focos=1 - seg(t, tf, tf + .5))
        mama(c, 300, 1100, .95, p=pose(sit=True, aR=(-40, 20)), cara="feliz" if t < td + .2 else "enojo", mira=1)
        nino(c, 460, 1100, .75, p=pose(sit=True), cara="feliz" if t < td + .2 else "triste", mira=1)
        x = lerp(1200, 900, ease(seg(t, 0, td)))
        q = fidel(c, x, G, 1.0, p=pose(aR=(-130, -20) if t < tf else (-170, -10), aL=(40, 20), lean=-15), cara="enojo", mira=-1)
        c.line([(q["hand_r"][0], q["hand_r"][1]), (q["hand_r"][0] + 40, q["hand_r"][1] + 20)], "#111", 7)
        if td < t: burbuja(c, 600, 600, "¡se acabó la novela!", 38, tail=(140, 110), u=seg(t, td, td + .3))
        if t > tf: hud(c, 540, 1650, "¡Y LOS FOQUITOS!", 84, YEL, u=seg(t, tf, tf + .3), rot=-4, st=8)
        return c.fin()
    c = C("#caf0f8"); c.cam(540, 980, 1.5, shake=7, f=f)
    c.rect(-400, -400, 1500, 2400, fill="#caf0f8")
    for k in range(-4, 12):
        for j in range(12): c.rect(k * 110, 300 + j * 110, k * 110 + 108, 408 + j * 110, fill="#e0fbfc", out="#90e0ef", wd=2)
    c.line([(540, 560), (540, 640)], "#adb5bd", 14); c.ell(540, 650, 60, 20, fill="#adb5bd", out=INK, wd=4)
    for k in range(18):
        r = random.Random(k); yy = 680 + ((t * 900 + r.uniform(0, 600)) % 600); c.line([(500 + r.uniform(0, 80), yy), (500 + r.uniform(0, 80) + 0, yy + 30)], "#48cae4", 5)
    q = nino(c, 540 + 8 * math.sin(t * 50), 1300, .95, p=pose(aL=(150, 30), aR=(-150, -30)), cara="miedo", mira=0)
    for k in range(4): c.rect(380 + k * 100, 1180 + 30 * math.sin(t * 4 + k), 430 + k * 100, 1230 + 30 * math.sin(t * 4 + k), fill=(255, 255, 255, 170), out="#90e0ef", wd=3, r=6)
    hud(c, 540, 330, "¡AGUA FRÍA!", 110, "#90e0ef", u=seg(t, tr - .3, tr), st=9)
    return c.fin()

def medidor(c, x, y, s, giro):
    c.rect(x - 160 * s, y - 220 * s, x + 160 * s, y + 220 * s, fill="#adb5bd", out=INK, wd=6 * s, r=20 * s)
    c.circ(x, y - 40 * s, 120 * s, fill="#e9ecef", out=INK, wd=6 * s)
    for k in range(4):
        a = giro + k * math.pi / 2
        c.poly([(x, y - 40 * s), (x + 110 * s * math.cos(a), y - 40 * s + 110 * s * math.sin(a)), (x + 110 * s * math.cos(a + .5), y - 40 * s + 110 * s * math.sin(a + .5))], fill=("#e63946", "#ffd166", "#06d6a0", "#4361ee")[k], out=INK, wd=3 * s)
    c.circ(x, y - 40 * s, 14 * s, fill=INK)
    c.rect(x - 110 * s, y + 110 * s, x + 110 * s, y + 170 * s, fill="#212529"); c.text(x, y + 140 * s, f"{int(giro * 37) % 100000:05d}", 40 * s, "#80ffdb", font=FM)

def e3(t, u, d, w, f):
    tl = wt(w, "loco", .6); ta = wt(w, "apagado", d * .5); tg = wt(w, "girando", d * .75); tr = wt(w, "rehilete", d * .9)
    if t < tl + .5:
        c = C("#ffd166"); c.cam(540, 960, 1.0 + .12 * u, f=f); c.rect(-200, -200, 1400, 2200, fill="#ffd166")
        for k in range(16):
            a = k * math.pi / 8 + t; c.poly([(540, 960), (540 + 1600 * math.cos(a), 960 + 1600 * math.sin(a)), (540 + 1600 * math.cos(a + .2), 960 + 1600 * math.sin(a + .2))], fill="#ffb703")
        hud(c, 540, 900, "¿LO MÁS LOCO?", 110, u=seg(t, 0, .3), st=9)
        return c.fin()
    c = C("#22223b"); z = lerp(1.2, 1.6, ease(seg(t, tg - .4, tg + .4))); c.cam(560, 900, z, shake=5 if t > tg else 0, f=f)
    c.rect(-1400, -1400, 2800, G, fill="#22223b"); c.rect(-1400, G, 2800, 3000, fill="#4a4e69")
    c.poly([(230, 760), (560, 820), (560, 1000), (230, 1060)], fill=(255, 240, 180, 60))  # linterna
    sp = 2 if t < tg else 30; medidor(c, 640, 900, 1.0, t * sp)
    if t > tg:
        for k in range(6): a = k * math.pi / 3 + t * 20; c.arc(640, 860, 170, math.degrees(a), math.degrees(a) + 30, "#fff", 6)
    fidel(c, 340, G, .95, p=pose(aR=(-100, -10)), cara="neutral" if t < tg else "miedo", mira=1)
    hud(c, 540, 330, "TODO APAGADO...", 80, u=seg(t, ta - .3, ta), st=8)
    if t > tg: hud(c, 540, 1650, "¡Y SEGUÍA GIRANDO!", 84, YEL, u=seg(t, tg, tg + .3), rot=-4, st=8)
    return c.fin()

def e4(t, u, d, w, f):
    tc = wt(w, "cable", .4); ta = wt(w, "azotea", d * .3); tr = wt(w, "reno", d * .5); tp = wt(w, "prendido", d * .7)
    k = ease(seg(t, tc, ta + .3))
    c = C(NOCHE); c.cam(560, lerp(1150, 520, k), lerp(1.3, 1.0, k), shake=6 if tr < t < tr + .4 else 0, f=f)
    casa(c, t, (0, 0, 0, 0))
    # cable que sube por la pared
    pts = [(920, 1100), (940, 900), (930, 700), (950, 560), (760, 520)]; n = 1 + int(k * (len(pts) - 1))
    c.line(pts[:n + 1], "#ffd166", 10)
    c.circ(pts[min(n, 4)][0], pts[min(n, 4)][1], 16 + 6 * math.sin(t * 12), fill="#fff3b0")
    if t > tr - .4: reno(c, 560, 540, .8 * pop(seg(t, tr - .4, tr)), t, 1)
    fidel(c, 960, G, .9, p=pose(aR=(-160, -20)), cara="miedo", mira=-1)
    if t > tr: hud(c, 540, 1620 if k < .5 else 1560, "¡SU RENO INFLABLE!", 84, YEL, u=seg(t, tr, tr + .3), rot=-4, st=8)
    if t > tp: hud(c, 540, 1680, "PRENDIDO 24 H DESDE DICIEMBRE", 48, u=seg(t, tp, tp + .3), rot=-4, st=7)
    return c.fin()

def e5(t, u, d, w, f):
    tp = wt(w, "pegó", .3); ta = wt(w, "ahora", d * .3); tf = wt(w, "fría", d * .45); tc = wt(w, "Comenta", d * .6)
    if t < ta:
        c = C(NOCHE); c.cam(520, 620, 1.3, shake=10 if tp < t < tp + .3 else 0, f=f); casa(c, t, (0, 0, 0, 0), azotea_reno=False)
        reno(c, 560, 740, .8, t, 1)
        m = mama(c, 250, 740, .95, p=pose(aR=(-110, -20)), cara="enojo", mira=1)
        if t > tp: recibo(c, 650, 450, .45)
        else: recibo(c, m["hand_r"][0] + 30, m["hand_r"][1] - 40, .4)
        if t > tp: hud(c, 540, 1500, "¡PAGAS TÚ, VIEJO!", 84, YEL, u=seg(t, tp, tp + .3), rot=-4, st=8)
        return c.fin()
    c = C("#caf0f8"); c.cam(540, 980, 1.35, shake=6, f=f)
    c.rect(-400, -400, 1500, 2400, fill="#caf0f8")
    for k in range(-4, 12):
        for j in range(12): c.rect(k * 110, 300 + j * 110, k * 110 + 108, 408 + j * 110, fill="#e0fbfc", out="#90e0ef", wd=2)
    c.line([(540, 560), (540, 640)], "#adb5bd", 14); c.ell(540, 650, 60, 20, fill="#adb5bd", out=INK, wd=4)
    for k in range(18):
        r = random.Random(k); yy = 680 + ((t * 900 + r.uniform(0, 600)) % 600); c.line([(500 + r.uniform(0, 80), yy), (500 + r.uniform(0, 80), yy + 30)], "#48cae4", 5)
    fidel(c, 540 + 8 * math.sin(t * 50), 1320, 1.0, p=pose(aL=(150, 30), aR=(-150, -30)), cara="llora", mira=0)
    hud(c, 540, 300, "¡AHORA EL DEL AGUA", 74, u=seg(t, ta, ta + .3), st=8); hud(c, 540, 400, "FRÍA ES ÉL!", 90, "#90e0ef", u=seg(t, tf - .3, tf), st=8)
    if t > tc: hud(c, 540, 1620, "COMENTA: ¿QUIÉN GASTA", 60, YEL, u=seg(t, tc, tc + .3), rot=-3, st=8); hud(c, 540, 1710, "MÁS LUZ EN TU CASA?", 60, YEL, u=seg(t, tc + .2, tc + .5), rot=-3, st=8)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("recibo", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("recibo", ESC, POST)
