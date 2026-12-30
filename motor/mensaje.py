import sys, math, random
from dosd import *
INK, NOCHE, MURO, PISO, YEL = "#0d0d14", "#0b1026", "#2b2f4a", "#1c1a26", "#ffd600"
IKE, ABU, BG2 = "#d00000", "#9d4edd", "#e8ecf5"
G = 1300
POST = post_terror

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def S(c, sx, sy): return c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z

def pantalla(c, msgs, hora="00:00", foto=0.0, t=0, sy=960, zz=1.0):
    """celular a pantalla completa; msgs = [(texto, u)]"""
    z = 1.0
    X = lambda v: v; Y = lambda v: v + sy - 960
    c.rect(X(150), Y(240), X(930), Y(1700), fill="#111", out="#444", wd=10 / z, r=70 / z)
    c.rect(X(180), Y(280), X(900), Y(1660), fill="#0e1621", r=50 / z)
    c.rect(X(180), Y(280), X(900), Y(470), fill="#17212b", r=50 / z)
    c.circ(X(270), Y(390), 46 / z, fill="#5c6bc0"); c.text(X(270), Y(390), "YO", 30 / z, "#fff")
    c.text(X(340), Y(370), "Mi número", 40 / z, "#ffffff", anchor="lm"); c.text(X(340), Y(420), hora, 30 / z, "#9aa6b2", anchor="lm")
    y = 560
    for txt, u in msgs:
        if u <= 0: continue
        if txt == "FOTO":
            k = pop(u); c.rect(X(220), Y(y), X(220 + 460 * k), Y(y + 360 * k), fill="#0a0f1e", out="#2b5278", wd=8 / z, r=20 / z)
            if k > .5:
                c.rect(X(300), Y(y + 130), X(600), Y(y + 330), fill="#3a3f6b", out="#000", wd=4 / z)
                c.poly([(X(280), Y(y + 130)), (X(620), Y(y + 130)), (X(450), Y(y + 50))], fill="#4a2c2a")
                c.rect(X(470), Y(y + 160), X(560), Y(y + 230), fill=(255, 224, 130, int(255 * foto)), out="#000", wd=3 / z)
                c.glow(X(515), Y(y + 195), 60 / z, (255, 224, 130), int(120 * foto))
            y += 400; continue
        k = pop(u); bw = min(660, 70 + len(txt) * (23 if len(txt) < 24 else 18.5))
        c.rect(X(210), Y(y), X(210 + bw * k), Y(y + 110), fill="#182533", r=26 / z)
        if k > .7: c.text(X(240), Y(y + 55), txt, (42 if len(txt) < 24 else 33) / z, "#e8ecf5", anchor="lm")
        y += 140

def comedor(c, t):
    c.rect(-1400, -800, 2800, G, fill=MURO)
    c.rect(-1400, G, 2800, 3000, fill=PISO); c.line([(-1400, G), (2800, G)], "#000", 7)
    c.rect(700, 500, 1000, 850, fill="#050814", out="#000", wd=8)  # ventana
    for k in range(4):
        r = random.Random(k); ph = (t * .5 + k / 4) % 1
        c.circ(760 + r.uniform(0, 180), 560 + r.uniform(0, 200), 10 + 40 * ph, fill=(255, 140, 60, int(160 * (1 - ph))))
    c.rect(-200, 1080, 700, 1115, fill="#4a3426", out="#000", wd=5)
    for x in (-160, 660): c.rect(x - 14, 1115, x + 14, G, fill="#3a2616", out="#000", wd=4)
    c.glow(250, 980, 260, (255, 190, 110), 70)

def iker(c, x, y, s=1.0, p=None, cara="neutral", mira=1, cel=True):
    q = palito(c, x, y, s, BG2, wd=10, p=p, cara=cara, mira=mira, acc=("pelo", "telefono") if cel else ("pelo",))
    nx, ny = q["neck"]; c.rect(nx - 40 * s, ny + 12 * s, nx + 40 * s, ny + 118 * s, fill=IKE, out=BG2, wd=4, r=12 * s)
    if cel:
        hx, hy = q["hand_r"]; c.glow(hx, hy - 20 * s, 70 * s, (160, 190, 255), 110)
    return q

def abuela(c, x, y, s=1.0, p=None, cara="feliz", mira=-1):
    q = palito(c, x, y, s, BG2, wd=10, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]; c.poly([(nx - 40 * s, ny + 12 * s), (nx + 40 * s, ny + 12 * s), (nx + 74 * s, ny + 165 * s), (nx - 74 * s, ny + 165 * s)], fill=ABU, out=BG2, wd=4)
    return q

def figura(c, x, y, s=1.0, k=1.0):
    if k <= 0: return
    q = palito(c, x, y, s, BG2, wd=10, p=pose(aR=(-120, -60), aL=(20, 10)), cara="neutral", mira=0, acc=("pelo",), ojo="#000")
    nx, ny = q["neck"]; c.rect(nx - 40 * s, ny + 12 * s, nx + 40 * s, ny + 118 * s, fill=IKE, out=BG2, wd=4, r=12 * s)
    hx, hy = q["head"]; c.glow(hx, hy + 30 * s, 80 * s, (160, 190, 255), int(150 * k))
    c.circ(hx, hy, q["hr"] * .96, fill="#0a0a14")  # cara en sombra
    if k < 1: c.rect(x - 160 * s, y - 360 * s, x + 160 * s, y + 5, fill=(5, 7, 15, int(255 * (1 - k))))

def e0(t, u, d, w, f):
    td = wt(w, "doce", .3); tm = wt(w, "mensaje", d * .4); tp = wt(w, "propio", d * .75)
    c = C(NOCHE); k = ease(seg(t, 0, d))
    c.cam(540, 960, lerp(1.0, 1.25, k), shake=10 if tp < t < tp + .5 else 1, f=f)
    for j in range(6):
        r = random.Random(j); ph = (t * .6 + j / 6) % 1
        c.circ(r.uniform(0, 1080), r.uniform(100, 700), 30 + 200 * ph, fill=(255, 120 + j * 20, 80, int(90 * (1 - ph))))
    pantalla(c, [("ya casi llego a la casa", seg(t, .1, .4))], hora="00:00")
    if t > tp: hud(c, 540, 1780, "DE MI PROPIO NÚMERO", 76, YEL, u=seg(t, tp, tp + .3), rot=-3, st=8)
    return c.fin()

def e1(t, u, d, w, f):
    ti = wt(w, "Iker", .5); ts = wt(w, "suelto", d * .25); ta = wt(w, "Año", d * .45); tdc = wt(w, "decía", d * .6)
    c = C(NOCHE)
    if t < tdc - .1:
        c.cam(lerp(150, 260, ease(u)), 980, 1.4, f=f); comedor(c, t)
        for j, x in enumerate((-80, 460, 600)):
            q = palito(c, x, G, .95, BG2, wd=10, p=pose(aR=(-140 + 10 * math.sin(t * 3 + j), -30)), cara="feliz", mira=1 if x < 250 else -1, acc=(("moño",) if j % 2 else ("pelo",)))
            hx, hy = q["hand_r"]; c.rect(hx - 10, hy - 50, hx + 10, hy, fill=(255, 255, 255, 90), out=BG2, wd=3)
        iker(c, 260, G, 1.0, p=pose(aR=(-130, -60), aL=(20, 10)), cara="neutral", mira=1)
        burbuja(c, 120, 620, "¡salud!", 40, tail=(20, 100), u=seg(t, ta - .4, ta - .1))
        hud(c, 540, 1590, "NUNCA SUELTA EL CELULAR", 56, u=seg(t, ts - .2, ts + .1), rot=-3)
    else:
        c.cam(540, 960, 1.15, f=f)
        pantalla(c, [("ya casi llego a la casa", 1)], hora="00:01")
    return c.fin()

def e2(t, u, d, w, f):
    tf = wt(w, "foto", .5); tv = wt(w, "ventana", d * .6); tpr = wt(w, "prendida", d * .85)
    c = C(NOCHE); c.cam(540, lerp(960, 1080, ease(seg(t, tf, tv))), lerp(1.15, 1.55, ease(seg(t, tf + .3, tpr))), shake=6 if tpr < t < tpr + .4 else 0, f=f)
    pantalla(c, [("ya casi llego a la casa", 1), ("FOTO", seg(t, tf - .2, tf + .2))], hora="00:02", foto=seg(t, tv, tpr))
    if t > tpr: hud(c, 540, 1760, "¡MI CUARTO!", 92, YEL, u=seg(t, tpr, tpr + .3), rot=-4, st=8)
    return c.fin()

def ventana_vista(c, t, fig=1.0, iker_k=1.0):
    c.rect(-1400, -800, 2800, 3000, fill="#05070f")
    c.rect(-1400, G, 2800, 3000, fill="#14121c")
    c.rect(300, 700, 330, G, fill="#333")  # poste
    c.glow(315, 700, 260, (255, 220, 150), 80); c.circ(315, 700, 26, fill="#ffe8a3")
    for k in range(-2, 5): c.rect(k * 420 - 150, 900, k * 420 + 150, G, fill="#1d2036", out="#000", wd=4)
    figura(c, 540, G, 1.0, fig)

def e3(t, u, d, w, f):
    tl = wt(w, "raro", .4); ta = wt(w, "asomé", d * .25); tc = wt(w, "chamarra", d * .6); tce = wt(w, "celular", d * .85)
    c = C(NOCHE)
    if t < ta:
        c.cam(540, 960, 1.0, f=f); ventana_vista(c, t, 0)
        c.rect(-1400, -800, 2800, 3000, fill=(0, 0, 0, 200))
        hud(c, 540, 400, "¿LO MÁS RARO?", 100, u=seg(t, 0, .3), st=8)
    else:
        k = ease(seg(t, ta, tce + .5))
        c.cam(540, lerp(900, 1080, k), lerp(.9, 2.2, k), f=f); ventana_vista(c, t, seg(t, ta + .2, tc))
        # marco de la ventana (pantalla)
        for rr in ((0, 0, 1080, 160), (0, 1760, 1080, 1920), (0, 0, 90, 1920), (990, 0, 1080, 1920)):
            a = S(c, rr[0], rr[1]); b = S(c, rr[2], rr[3]); c.rect(a[0], a[1], b[0], b[1], fill="#2b2f4a")
        if t > tc: hud(c, 540, 1600, "MI MISMA CHAMARRA", 80, "#ff4d4d", u=seg(t, tc, tc + .3), rot=-3, st=8)
    return c.fin()

def e4(t, u, d, w, f):
    to = wt(w, "Otro", .3); ts = wt(w, "suelta", d * .3); ta = wt(w, "abuela", d * .7); tco = wt(w, "cocina", d * .9)
    c = C(NOCHE); c.cam(540, lerp(1000, 1120, ease(u)), lerp(1.15, 1.25, ease(u)), shake=5 if t > tco else 0, f=f)
    pantalla(c, [("ya casi llego a la casa", 1), ("FOTO", 1), ("suelta el celular", seg(t, ts - .3, ts)), ("tu abuela está sola en la cocina", seg(t, ta - .4, ta - .1))], hora="00:03", foto=1)
    return c.fin()

def cocina(c, t):
    c.rect(-1400, -800, 2800, G, fill="#5a3e2b"); c.rect(-1400, G, 2800, 3000, fill="#2e2118"); c.line([(-1400, G), (2800, G)], "#000", 7)
    c.glow(540, 700, 420, (255, 190, 110), 120)
    c.rect(700, 1000, 1100, G, fill="#7d5a3c", out="#000", wd=5); c.ell(850, 990, 90, 20, fill="#bbb", out="#000", wd=4)
    c.rect(780, 900, 920, 990, fill="#9e9e9e", out="#000", wd=4)  # olla
    for k in range(3):
        ph = (t * .7 + k / 3) % 1; c.circ(850 + (k - 1) * 30, 870 - ph * 160, 12 + 20 * ph, fill=(240, 240, 240, int(120 * (1 - ph))))

def e5(t, u, d, w, f):
    tb = wt(w, "Bajé", .2); ta = wt(w, "abrazó", d * .45); tp = wt(w, "despegaste", d * .8)
    c = C(NOCHE); k = ease(seg(t, ta - .3, ta + .5))
    c.cam(lerp(380, 520, k), lerp(980, 1020, k), lerp(1.1, 1.5, k), f=f); cocina(c, t)
    ax = 620; abuela(c, ax, G, p=pose(aR=(-lerp(20, 100, k), -50 * k), aL=(-lerp(20, 100, k), -50 * k)) if t > ta - .3 else pose(), cara="feliz", mira=-1)
    x = lerp(-200, 470, ease(seg(t, 0, ta)))
    iker(c, x, G, 1.0, p=caminar(t, 3, 34) if t < ta - .3 else pose(aR=(100, 40), aL=(110, 30)), cara="feliz" if t > ta else "miedo", mira=1, cel=False)
    if t > ta:
        for j in range(4):
            ph = (t * .6 + j / 4) % 1; c.text(540 + math.sin(j * 2 + t) * 90, 760 - ph * 200, "♥", 42, (229, 57, 53, int(255 * (1 - ph))))
    if t > tp - .6: burbuja(c, 600, 640, "por fin te despegaste", 38, tail=(10, 100), u=seg(t, tp - .6, tp - .3))
    return c.fin()

def e6(t, u, d, w, f):
    tn = wt(w, "nadie", d * .2); tu = wt(w, "último", d * .4); tg = wt(w, "gracias", d * .55); tc = wt(w, "contestas", d * .75)
    c = C(NOCHE)
    if t < tu - .1:
        c.cam(540, 1000, lerp(1.0, 1.3, ease(seg(t, 0, tu))), f=f); ventana_vista(c, t, 0)
        for rr in ((0, 0, 1080, 160), (0, 1760, 1080, 1920), (0, 0, 90, 1920), (990, 0, 1080, 1920)):
            a = S(c, rr[0], rr[1]); b = S(c, rr[2], rr[3]); c.rect(a[0], a[1], b[0], b[1], fill="#2b2f4a")
        if t > tn - .3: hud(c, 540, 400, "YA NO HABÍA NADIE", 68, u=seg(t, tn - .3, tn))
    else:
        k = ease(seg(t, tg, tg + 1.2))
        c.cam(540, lerp(960, 1200, k), lerp(1.15, 1.4, k), shake=6 if tg < t < tg + .3 else 0, f=f)
        pantalla(c, [("ya casi llego a la casa", 1), ("FOTO", 1), ("suelta el celular", 1), ("tu abuela está sola en la cocina", 1), ("gracias", seg(t, tg - .2, tg + .1))], hora="00:09", foto=0)
        if t > tc - .3:
            hud(c, 540, 330, "¿TÚ LE CONTESTAS?", 84, YEL, u=seg(t, tc - .3, tc), st=8); hud(c, 540, 440, "COMENTA", 70, u=seg(t, tc, tc + .3))
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("mensaje", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("mensaje", ESC, POST)
