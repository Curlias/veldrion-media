import sys, math, random
from dosd import *
BG, INK, RED, MET, MET2, AMB = "#0b0e1a", "#e8ecf5", "#ff2a3a", "#2a3046", "#1d2234", "#ffb347"
G = 1300
POST = post_terror

def cabina(c, t, abre=0.0, piso="12", fuera="pasillo", luz=1.0, vela=None):
    # cuarto del elevador visto de frente: paredes metálicas, puertas al centro
    c.rect(-900, -500, 2000, 2600, fill=MET2)
    c.rect(60, 330, 1020, G, fill=MET, out="#3b4462", wd=8)
    for x in (200, 360, 720, 880): c.line([(x, 360), (x, G - 20)], "#353c56", 4)
    c.rect(-900, G, 2000, 2600, fill="#141826"); c.line([(-900, G), (2000, G)], "#3b4462", 6)
    # pantalla del piso
    c.rect(420, 360, 660, 470, fill="#05070d", out="#3b4462", wd=5, r=10)
    col = RED if piso == "13" else AMB
    c.text(540, 415, piso, 80, col, font=FM); c.glow(540, 415, 90, (255, 60, 60) if piso == "13" else (255, 180, 80), 60)
    # hueco detrás de las puertas
    ox = 280 * ease(abre)
    if abre > 0:
        c.rect(260, 520, 820, G, fill="#05060b")
        if fuera == "pasillo13":
            c.rect(260, 520, 820, G, fill="#120a0d"); c.glow(540, 900, 220, (160, 30, 40), 70)
            for k in range(5): c.line([(300 + k * 120, G), (330 + k * 110, 700)], "#2a1418", 5)
            c.text(540, 600, "13", 90, "#5a1820", font=FG)
    c.rect(260 - ox, 520, 540 - ox, G, fill="#5d6680", out="#8a93ad", wd=6)
    c.rect(540 + ox, 520, 820 + ox, G, fill="#5d6680", out="#8a93ad", wd=6)
    # botonera
    c.rect(880, 640, 980, 1040, fill="#1a1e2c", out="#8a93ad", wd=4, r=10)
    for j in range(7):
        for k in range(2):
            n = 12 - (j * 2 + k)
            if n < 1: continue
            on = (str(n) == piso)
            c.circ(905 + k * 50, 680 + j * 50, 16, fill=AMB if on else "#2b3045", out="#8a93ad", wd=2)
    if luz < 1: c.rect(-900, -500, 2000, 2600, fill=(0, 0, 0, int(200 * (1 - luz))))

def lalo(c, x, y, s=1.1, p=None, cara="neutral", mira=1):
    q = palito(c, x, y, s, INK, wd=10, p=p, cara=cara, mira=mira, acc=("pelo",))
    nx, ny = q["neck"]; c.rect(nx - 36 * s, ny + 12 * s, nx + 36 * s, ny + 115 * s, fill="#2e5c8a", out=INK, wd=4, r=10)
    return q

def senora(c, x, y, s=1.1, p=None, mira=-1, flota=0.0, t=0, cara="neutral"):
    y = y - flota
    q = palito(c, x, y, s, "#cfd6e6", wd=10, p=p or pose(aR=(-110, -60), aL=(10, 0)), cara=cara, mira=mira, acc=("moño",), ojo="#000")
    nx, ny = q["neck"]
    c.poly([(nx - 46 * s, ny + 10 * s), (nx + 46 * s, ny + 10 * s), (nx + 70 * s, ny + 230 * s), (nx - 70 * s, ny + 230 * s)], fill="#8a8f9e", out="#cfd6e6", wd=4)
    hx, hy = q["hand_r"]
    c.rect(hx - 10, hy - 50, hx + 10, hy, fill="#f3efe0", out=INK, wd=2)
    fl = 1 + .15 * math.sin(t * 17)
    c.glow(hx, hy - 70, 90 * fl, (255, 190, 90), 120)
    c.poly([(hx, hy - 95 * fl), (hx - 10, hy - 62), (hx + 10, hy - 62)], fill="#ffcf6b")
    return q

def e0(t, u, d, w, f):
    t13 = wt(w, "trece", d * .5); t12 = wt(w, "doce", d * .9)
    c = C(BG); c.cam(540, lerp(820, 860, u), lerp(1.6, 1.25, ease(u)), shake=6 if t13 < t < t13 + .5 else 2, f=f)
    k = int(lerp(9, 13, ease(seg(t, 0, t13))))
    cabina(c, t, piso=str(k))
    lalo(c, 360, G, p=pose(aR=(-160, -10)), cara="miedo" if t > t13 else "neutral", mira=1)
    if t > t12: c.text(540, 1460, "SOLO HAY 12", 86 * pop(seg(t, t12, t12 + .3)), RED, stroke=6)
    return c.fin()

def e1(t, u, d, w, f):
    tm = wt(w, "mamá", d * .3); tn = wt(w, "nunca", d * .8)
    c = C("#121a33"); c.cam(lerp(400, 500, ease(u)), lerp(940, 980, u), lerp(1.05, 1.15, u), f=f)
    c.rect(-900, -500, 2000, G, fill="#1c2546"); c.rect(-900, G, 2000, 2600, fill="#121a33")
    # escaleras a la izquierda, elevador a la derecha
    for k in range(8): c.rect(-200 + k * 60, G - k * 70 - 70, 300, G - k * 70, fill="#2a3352", out="#3b4670", wd=3)
    c.text(80, 620, "ESCALERAS", 40, "#9fb4ff", rot=0)
    c.rect(700, 560, 1000, G, fill="#5d6680", out="#8a93ad", wd=6); c.line([(850, 560), (850, G)], "#8a93ad", 5)
    c.circ(1040, 900, 18, fill=AMB)
    if t > tm:
        q = palito(c, 200, 840, .7, "#d6dcea", wd=8, p=pose(aR=(-120, -10)), cara="enojo", mira=1, acc=("moño",))
        burbuja(c, 380, 560, "¡POR LAS ESCALERAS!", 40, tail=(-140, 100), u=seg(t, tm, tm + .3))
    lalo(c, lerp(520, 760, ease(seg(t, tn - .4, d))), G, p=caminar(t, 1.5, 20) if t > tn - .4 else pose(), cara="feliz", mira=1)
    if t > tn: c.text(480, 1460, "NUNCA HACE CASO", 56 * pop(seg(t, tn, tn + .3)), "#ffd24a", stroke=6, rot=-4)
    return c.fin()

def e2(t, u, d, w, f):
    ta = wt(w, "abrieron", d * .3); te = wt(w, "entró", d * .5); tv = wt(w, "vela", d * .8)
    c = C(BG); c.cam(540, lerp(900, 880, u), lerp(1.15, 1.35, ease(u)), f=f)
    cabina(c, t, abre=seg(t, ta - .5, ta + .4), piso="13", fuera="pasillo13", luz=.85)
    if t > te:
        k = ease(seg(t, te, te + 1.2))
        senora(c, lerp(540, 700, k), G, s=lerp(.8, 1.15, k), t=t)
    lalo(c, 330, G, p=pose(aL=(60, 70), aR=(-60, -70)), cara="miedo", mira=1)
    if t > tv: c.text(540, 1460, "¿QUIÉN ES?", 80 * pop(seg(t, tv, tv + .3)), "#e8ecf5", stroke=5)
    return c.fin()

def e3(t, u, d, w, f):
    tr = wt(w, "raro", .5); td = wt(w, "doce", d * .4); ts = wt(w, "susurró", d * .6)
    c = C(BG); c.cam(lerp(720, 620, ease(seg(t, ts, d))), lerp(900, 860, u), lerp(1.55, 1.3, ease(seg(t, ts, d))), shake=3 if t > ts else 0, f=f)
    cabina(c, t, piso="13", luz=.75)
    s = senora(c, 780, G, s=1.15, t=t, p=pose(aR=(-110, -60), aL=(-130, -20)) if td - .3 < t < td + .6 else None)
    if td - .1 < t < td + .8: c.glow(905, 680, 40, (255, 180, 80), 160)
    lalo(c, 500, G, p=pose(aL=(60, 70), aR=(-60, -70)), cara="miedo", mira=1)
    if t > ts: burbuja(c, 600, 600, "tu mamá me espera…", 46, tail=(80, 110), fill="#111522", col="#e8ecf5", u=seg(t, ts, ts + .3))
    if t < tr + .7: c.text(680, 560, "¿LO MÁS RARO?", 66 * pop(seg(t, 0, .3)), "#e8ecf5", stroke=5)
    return c.fin()

def e4(t, u, d, w, f):
    ts = wt(w, "salí", d * .4); tg = wt(w, "golpeé", d * .8)
    c = C("#121a33"); c.cam(lerp(300, 620, ease(seg(t, ts, tg))), lerp(940, 980, u), 1.25, shake=8 if t > tg else 0, f=f)
    c.rect(-900, -500, 2000, G, fill="#1c2546"); c.rect(-900, G, 2000, 2600, fill="#121a33")
    for k in range(-4, 10): c.line([(k * 190, G), (k * 190 - 120, 2600)], "#141a2c", 4)
    c.rect(-60, 560, 240, G, fill="#5d6680", out="#8a93ad", wd=6)
    c.rect(-60, 560, 240, G, fill="#05060b") if t > ts else None
    c.rect(760, 560, 1000, G, fill="#3a2c22", out="#5a4632", wd=8); c.circ(790, 930, 12, fill="#c9a227"); c.text(880, 640, "12-B", 40, "#e8ecf5")
    x = lerp(150, 700, ease(seg(t, ts, tg)))
    lalo(c, x, G, p=caminar(t, 3.0, 34) if ts < t < tg else pose(aR=(-160, -30), aL=(-120, -20)) if t > tg else pose(), cara="grita" if t > ts else "miedo", mira=1)
    if t > tg: c.text(880, 520, "¡PUM PUM!", 64, "#e8ecf5", stroke=5, rot=8 if int(t * 6) % 2 else -8)
    k = seg(t, .05, .35)
    if k > 0 and t < ts + .5:
        c.rect(0, 380, 640, 520, fill=RED, out="#000", wd=6, r=30); c.text(320, 450, "COMENTA", 76 * pop(k), "#ffffff", stroke=4)
        c.text(320, 590, "¿TÚ TE BAJAS?", 56, "#ffffff", stroke=5)
    return c.fin()

def e5(t, u, d, w, f):
    th = wt(w, "hablabas", d * .35); tc = wt(w, "clausurado", d * .75)
    c = C("#2a2016"); c.cam(lerp(680, 500, ease(seg(t, tc - .5, tc + .5))), lerp(960, 940, u), lerp(1.4, 1.1, ease(seg(t, tc - .5, tc + .5))), shake=4 if t > tc else 0, f=f)
    # departamento cálido de mamá a la derecha, pasillo con el elevador a la izquierda
    c.rect(-900, -500, 2000, G, fill="#1c2546"); c.rect(-900, G, 2000, 2600, fill="#121a33")
    c.rect(560, 520, 1100, G, fill="#6b4f33"); c.glow(820, 900, 300, (255, 200, 130), 90)
    palito(c, 840, G, 1.15, "#f3e6d0", wd=10, p=pose(aR=(-60, -40), aL=(60, 40)), cara="neutral", mira=-1, acc=("moño",))
    lalo(c, 640, G, p=pose(aL=(40, 60), aR=(-40, -60)), cara="miedo", mira=-1 if t > th else 1)
    if th - .3 < t < tc + .2: burbuja(c, 760, 560, "¿con quién hablabas?", 46, tail=(30, 110), u=seg(t, th - .3, th))
    # elevador clausurado
    c.rect(140, 560, 460, G, fill="#5d6680", out="#8a93ad", wd=6)
    if t > tc - .3:
        for k in range(2): c.line([(120, 700 + k * 260), (480, 900 + k * 260)], "#f4c20d", 34); c.line([(120, 900 + k * 260), (480, 700 + k * 260)], "#f4c20d", 34)
        c.rect(190, 760, 410, 860, fill="#e8ecf5", out="#000", wd=3); c.text(300, 810, "CLAUSURADO", 24, "#000")
        c.text(300, 640, "DESDE HACE 1 AÑO", 44 * pop(seg(t, tc, tc + .3)), RED, stroke=4)
        # la vela sigue prendida adentro
        if t > tc + .5: c.glow(300, 1180, 50, (255, 190, 90), int(150 * (0.6 + .4 * math.sin(t * 15))))
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("piso13", ESC, post_terror, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("piso13", ESC, post_terror)
