import sys, math, random
from dosd import *
INK, WALL, WALL2, FLOOR, GOLD = "#2b2118", "#f3e0c0", "#e6c999", "#a7754d", "#FFD36B"
MAR, DIE = "#c0392b", "#3d6fb6"
G = 1320
POST = None
PAL = ["FLOJO", "NUNCA VAS A SERVIR", "INÚTIL", "SIEMPRE TÚ", "¡QUÉ VERGÜENZA!", "NO ESTORBES"]

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def casa(c, t, noche=0.0, sol=0.0):
    c.rect(-900, -500, 2000, G, fill=WALL); c.rect(-900, -500, 2000, 400, fill=WALL2)
    c.rect(-900, G, 2000, 2600, fill=FLOOR); c.line([(-900, G), (2000, G)], INK, 7)
    c.rect(620, 470, 900, 760, fill="#1f2a55" if noche > .5 else "#9fd3f0", out=INK, wd=7); c.line([(760, 470), (760, 760)], INK, 5)
    if noche > .5: c.circ(830, 540, 26, fill="#fff6d0")
    else: c.circ(680, 540, 30, fill="#ffd54f")
    c.rect(-300, 520, -60, 700, fill="#fffaf0", out=INK, wd=6)  # cuadro: cruz
    c.line([(-180, 560), (-180, 670)], "#8b5a2b", 8); c.line([(-215, 590), (-145, 590)], "#8b5a2b", 8)
    c.rect(80, 1060, 560, 1095, fill="#8b5a2b", out=INK, wd=6); c.line([(120, 1095), (120, G)], INK, 9); c.line([(520, 1095), (520, G)], INK, 9)
    if noche > 0: c.rect(-900, -500, 2000, 2600, fill=(20, 18, 50, int(110 * noche)))
    if sol > 0: c.glow(760, 620, 520, (255, 220, 140), int(110 * sol))

def etiqueta(c, x, y, txt, s=1.0, rot=0, col="#c62828", fondo="#fffdf5", brillo=0.0):
    sz = 30 * s; w = max(70, len(txt) * 17) * s / 2 + 18 * s
    if brillo > 0: c.glow(x, y, w * 1.4, (255, 215, 120), int(160 * brillo))
    c.rect(x - w, y - 30 * s, x + w, y + 30 * s, fill=fondo, out=INK, wd=4)
    c.text(x, y, txt, sz, col, rot=rot)

def marta(c, x, y, s=1.15, p=None, cara="neutral", mira=1, etq=None):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]
    if p and p.get("sit"): c.poly([(nx - 40 * s, ny + 10 * s), (nx + 40 * s, ny + 10 * s), (nx + 60 * s, ny + 125 * s), (nx - 60 * s, ny + 125 * s)], fill=MAR, out=INK, wd=5)
    else: c.poly([(nx - 42 * s, ny + 10 * s), (nx + 42 * s, ny + 10 * s), (nx + 76 * s, ny + 165 * s), (nx - 76 * s, ny + 165 * s)], fill=MAR, out=INK, wd=5)
    c.rect(nx - 30 * s + mira * 14 * s, ny + 70 * s, nx + 30 * s + mira * 14 * s, ny + 160 * s, fill="#fff3e0", out=INK, wd=3)  # mandil
    return q

def diego(c, x, y, s=1.15, p=None, cara="neutral", mira=1, n=0, caen=0.0, alto=1.0):
    """n etiquetas en la espalda; caen 0..1 las tira; alto escala la estatura"""
    s2 = s * alto
    q = palito(c, x, y, s2, INK, wd=11, p=p, cara=cara, mira=mira, acc=("pelo",))
    nx, ny = q["neck"]; hx, hy = q["hip"]
    c.poly([(nx - 40 * s2, ny + 10 * s2), (nx + 40 * s2, ny + 10 * s2), (hx + 40 * s2, hy), (hx - 40 * s2, hy)], fill=DIE, out=INK, wd=5)
    for k in range(n):
        v = (k + .5) / max(n, 3)
        bx, by = lerp(nx, hx, v) - mira * 70 * s2, lerp(ny + 20 * s2, hy, v)
        r = random.Random(k)
        if caen > 0:
            kk = ease(seg(caen, k / max(1, n) * .7, k / max(1, n) * .7 + .35))
            bx -= mira * 140 * kk; by = lerp(by, y - 20, kk)
        etiqueta(c, bx, by, PAL[k % len(PAL)], .46 * s, rot=r.uniform(-12, 12))
    return q

def vuela(c, x0, y0, x1, y1, k, txt, s=1.0):
    if 0 < k < 1:
        etiqueta(c, lerp(x0, x1, ease(k)), lerp(y0, y1, ease(k)) - math.sin(k * math.pi) * 120, txt, lerp(1.1, .7, k) * s, rot=k * 40 - 20)

def e0(t, u, d, w, f):
    tp = wt(w, "pegaba", d * .45); te = wt(w, "enderezarse", d * .9)
    c = C(WALL); c.cam(lerp(420, 460, u), lerp(1020, 1080, ease(u)), lerp(1.35, 1.6, ease(u)), shake=6 if te < t < te + .4 else 0, f=f)
    casa(c, t)
    n = min(6, int(seg(t, .2, te) * 6) + 1)
    lean = lerp(10, 110, seg(t, .2, te + .3))
    diego(c, 560, G, 1.1, p=pose(lean=lean, aL=(30, 30), aR=(-10, -20), tilt=lean * .6), cara="triste", mira=1, n=n)
    marta(c, 220, G, p=pose(aR=(-110, -10), aL=(30, 10)), cara="enojo", mira=1)
    k = (t * 1.5) % 1
    vuela(c, 330, 840, 520, 1000, k, PAL[n % len(PAL)], .8)
    hud(c, 540, 330, "CADA GRITO", 92, u=seg(t, 0, .3))
    hud(c, 540, 440, "SE LE PEGABA", 92, GOLD, u=seg(t, .2, .5))
    if t > te: hud(c, 540, 1620, "YA NO SE ENDEREZA", 80, u=seg(t, te, te + .3), rot=-3)
    return c.fin()

def e1(t, u, d, w, f):
    te = wt(w, "pueblo", .4); tq = wt(w, "pegado", d * .45); tc = wt(w, "cansada", d * .7); tr = wt(w, "regañaba", d * .85)
    c = C(WALL); c.cam(lerp(380, 420, ease(u)), 1000, lerp(1.2, 1.3, u), f=f); casa(c, t)
    for k in range(4): c.ell(300 + (k % 2) * 30, 1040 - k * 22, 70, 14, fill="#eceff1", out=INK, wd=4)
    marta(c, 220, G, p=pose(aR=(-60, -20), aL=(-50, -30)) if t < tr else pose(aR=(-110, -10), aL=(30, 10)), cara="triste" if t < tr else "enojo", mira=1)
    diego(c, 620, G, 1.1, p=pose(lean=8), cara="neutral" if t < tr else "triste", mira=-1, n=1 if t > tr + .4 else 0)
    if t > tr: vuela(c, 330, 840, 640, 1060, seg(t, tr, tr + .5), "FLOJO", .8)
    hud(c, 540, 330, "EN ESTE PUEBLO", 92, u=seg(t, te, te + .3))
    hud(c, 540, 450, "LO QUE LE DICES", 74, GOLD, u=seg(t, tq - .5, tq - .2))
    hud(c, 540, 540, "A TUS HIJOS SE PEGA", 74, GOLD, u=seg(t, tq - .3, tq))
    if t > tc: hud(c, 540, 1620, "MARTA, CANSADA", 80, u=seg(t, tc, tc + .3), rot=-3)
    return c.fin()

def e2(t, u, d, w, f):
    tf = wt(w, "Flojo", .2); tn = wt(w, "servir", d * .4); to = wt(w, "ojos", d * .85)
    c = C(WALL); c.cam(lerp(560, 600, u), lerp(1000, 1060, ease(u)), lerp(1.3, 1.6, ease(u)), f=f); casa(c, t)
    n = 2 + (t > tn) + int(seg(t, tn, to) * 2)
    lean = lerp(25, 85, seg(t, 0, to))
    marta(c, 220, G, p=pose(aR=(-110, -10), aL=(30, 10)), cara="enojo", mira=1)
    diego(c, 640, G, 1.1, p=pose(lean=-lean, tilt=-lean * .7), cara="llora" if t > to else "triste", mira=-1 if t < to - .6 else 1, n=n)
    if t < tn + .4: burbuja(c, c.cx, 700, "¡NUNCA VAS A SERVIR!", 40, tail=(-20, 110), u=seg(t, tn - .7, tn - .4))
    if t > to: hud(c, 540, 1620, "DEJÓ DE MIRARLA", 86, u=seg(t, to - .3, to), rot=-3)
    return c.fin()

def e3(t, u, d, w, f):
    tl = wt(w, "duro", .4); ta = wt(w, "arrancarlas", d * .45); tn = wt(w, "despegó", d * .85)
    c = C(WALL); c.cam(lerp(520, 480, u), lerp(1020, 1000, u), lerp(1.55, 1.75, ease(u)), shake=4 if ta < t < tn else 0, f=f); casa(c, t)
    q = diego(c, 600, G, 1.1, p=pose(lean=95, tilt=60, aL=(30, 30), aR=(-10, -20)), cara="triste", mira=1, n=6)
    jal = 14 * abs(math.sin(t * 16)) if t > ta else 0
    marta(c, 330 - jal, G, p=pose(aR=(-80 - jal, -20), aL=(-70, -30), lean=-jal * .5), cara="llora" if t > tn - .4 else "miedo", mira=1)
    if t < tl + .8: hud(c, 540, 330, "¿LO MÁS DURO?", 100, u=seg(t, 0, .3), st=8)
    hud(c, 540, 1620, "NINGUNA SE DESPEGÓ", 78, GOLD, u=seg(t, tn - .2, tn + .1), rot=-3)
    return c.fin()

def e4(t, u, d, w, f):
    tb = wt(w, "bonito", d * .35); tm = wt(w, "mañana", d * .5); tp = wt(w, "perdóname", d * .65); to = wt(w, "orgullosa", d * .85)
    c = C(WALL)
    if t < tm - .1:
        c.cam(lerp(-60, -20, u), 1000, lerp(1.35, 1.5, ease(u)), f=f); casa(c, t, noche=1.0)
        c.glow(-180, 620, 220, (255, 220, 150), 90)
        marta(c, -120, G - 85, p=pose(sit=True, aL=(-150, 40), aR=(-150, -40)), cara="llora", mira=-1)
        burbuja(c, c.cx, 760, "enséñame a hablarle bonito", 34, tail=(-30, 100), u=seg(t, .4, .7))
    else:
        c.cam(lerp(440, 460, u), lerp(1000, 1040, u), lerp(1.35, 1.5, ease(u)), f=f); casa(c, t, sol=ease(seg(t, tm, tm + .8)))
        marta(c, 300, G, p=pose(aR=(-90, -40), aL=(-80, -30)), cara="llora" if t < to else "feliz", mira=1)
        diego(c, 600, G, 1.1, p=pose(lean=-85, tilt=-55), cara="triste" if t < to else "miedo", mira=-1, n=6)
        if t > tp - .2: burbuja(c, c.cx, 700, "perdóname, mijo", 38, tail=(-10, 110), u=seg(t, tp - .2, tp + .1)) if t < to - .2 else None
        if t > to - .2: burbuja(c, c.cx, 700, "estoy orgullosa de ti", 36, tail=(-10, 110), u=seg(t, to - .2, to + .1))
    return c.fin()

def e5(t, u, d, w, f):
    tc = wt(w, "cayeron", d * .3); te = wt(w, "enderezó", d * .55); ta = wt(w, "alto", d * .85)
    c = C(WALL); c.cam(lerp(460, 470, u), lerp(1040, 960, ease(seg(t, te, ta))), lerp(1.45, 1.25, ease(seg(t, te, ta))), f=f); casa(c, t, sol=1)
    k = ease(seg(t, te - .2, ta))
    marta(c, 300, G, p=pose(aR=(-150, -10), aL=(150, 10)) if t > ta else pose(aR=(-90, -40), aL=(-80, -30)), cara="feliz", mira=1)
    diego(c, 600, G, 1.1, p=pose(lean=-lerp(85, 0, k), tilt=-lerp(55, 0, k)), cara="miedo" if t < te else "feliz", mira=-1, n=6, caen=seg(t, tc - .3, te + .2), alto=lerp(1.0, 1.3, k))
    if t > ta: hud(c, 540, 1620, "MÁS ALTO QUE ELLA", 84, GOLD, u=seg(t, ta - .2, ta + .1), rot=-3)
    return c.fin()

def e6(t, u, d, w, f):
    tn = wt(w, "nueva", d * .35); tm = wt(w, "mejor", d * .65); ta = wt(w, "amén", d * .9)
    c = C(WALL); c.cam(lerp(450, 320, ease(seg(t, tn - .5, tm))), lerp(960, 1010, u), lerp(1.25, 1.9, ease(seg(t, tn - .5, tm))), f=f); casa(c, t, sol=1)
    for k in range(6):
        r = random.Random(k); etiqueta(c, 560 + r.uniform(-260, 120), G - 20 - r.uniform(0, 30), PAL[k], .5, rot=r.uniform(-30, 30), col="#9e9e9e")
    # abrazo: Diego (alto) abraza a Marta
    diego(c, 470, G, 1.1, p=pose(aL=(-100, -40), aR=(-110, -30)), cara="feliz", mira=-1, alto=1.3)
    q = marta(c, 360, G, p=pose(aR=(100, 30), aL=(110, 20)), cara="feliz", mira=1)
    nx, ny = q["neck"]
    if t > tn - .3:
        k = ease(seg(t, tn - .3, tn + .3)); etiqueta(c, nx - 10, ny + 60, "LA MEJOR MAMÁ", lerp(.3, .85, k), rot=-6, col="#1565c0", brillo=k)
    for k in range(5):
        ph = (t * .6 + k / 5) % 1; c.text(420 + math.sin(k * 2 + t) * 120, 760 - ph * 200, "♥", 40, (229, 57, 53, int(255 * (1 - ph))))
    if t > ta - .6:
        hud(c, 540, 1560, "COMENTA", 90, GOLD, u=seg(t, ta - .6, ta - .3))
        hud(c, 540, 1670, "AMÉN 🙏" if False else "AMÉN", 100, "#ffffff", u=seg(t, ta - .4, ta - .1))
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("etiquetas", ESC, None, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("etiquetas", ESC, None)
