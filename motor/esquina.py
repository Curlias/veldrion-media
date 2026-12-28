import sys, math, random
from dosd import *
BG, INK, RED, PARED, PARED2, VERDE = "#0b0e1a", "#e8ecf5", "#ff2a3a", "#1c2133", "#161a29", (40, 255, 120)
G = 1300
POST = post_terror

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7, font=FR):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc="#000", rot=rot, font=font)

def cuarto(c, t, luna=1.0):
    c.rect(-900, -500, 2000, G, fill=PARED); c.rect(-900, -500, 2000, 380, fill=PARED2)
    # esquina: dos paredes que se juntan a la derecha
    c.poly([(760, 300), (1100, 160), (1100, G + 140), (760, G)], fill="#121624", out="#2a3148", wd=5)
    c.rect(-900, G, 2000, 2600, fill="#10131f"); c.line([(-900, G), (760, G), (1100, G + 140)], "#2a3148", 6)
    # ventana con luna
    c.rect(-60, 470, 260, 790, fill="#0d1430", out="#3a4466", wd=7); c.line([(100, 470), (100, 790)], "#3a4466", 5)
    c.circ(40, 560, 40, fill="#dfe6ff"); c.glow(40, 560, 120, (180, 200, 255), int(50 * luna))
    # cama
    c.rect(-120, 1090, 460, 1180, fill="#3b4a7a", out="#5a6a9c", wd=6, r=20); c.rect(-140, 980, -100, G, fill="#4a3a2a")
    c.rect(-110, 1050, 40, 1100, fill="#dfe6ff", r=20)
    for x in (-100, 440): c.line([(x, 1180), (x, G)], "#4a3a2a", 12)

def cama_ocupada(c, cara="neutral"):
    c.circ(-20, 1040, 40, fill="#11141f", out=INK, wd=8); c.ell(220, 1075, 220, 40, fill="#5468a8", out="#7d8fc9", wd=5)

def sofi(c, x, y, s=1.0, p=None, cara="neutral", mira=1, pijama=True):
    q = palito(c, x, y, s, INK, wd=10, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]; c.rect(nx - 34 * s, ny + 12 * s, nx + 34 * s, ny + 115 * s, fill="#a05a9c" if pijama else "#c0392b", out=INK, wd=4, r=10)
    return q

def sofi_espalda(c, x, y, s=1.0, voltea=0.0):
    """parada viendo la pared; voltea 0..1 gira la cabeza hacia la cámara"""
    q = palito(c, x, y, s, INK, wd=10, p=pose(aL=(8, 0), aR=(-8, 0)), cara="neutral", mira=1, acc=("moño",), ojo="#11141f")
    nx, ny = q["neck"]; c.rect(nx - 34 * s, ny + 12 * s, nx + 34 * s, ny + 115 * s, fill="#a05a9c", out=INK, wd=4, r=10)
    hx, hy = q["head"]; c.circ(hx, hy, q["hr"] - 4, fill="#11141f")
    if voltea > 0:
        for d in (-14, 14): c.circ(hx + d * s - 10 * s, hy - 4 * s, 7 * s * voltea, fill="#ffffff"); c.glow(hx + d * s - 10 * s, hy - 4 * s, 18 * s, (255, 255, 255), int(120 * voltea))
        c.arc(hx - 10 * s, hy + 8 * s, 18 * s, 20, 160, "#ffffff", 4 * s * voltea + .1)
    return q

def rocky(c, x, y, s=1.0, mira=1, ladra=False, t=0, cola=True):
    c.ell(x, y - 70 * s, 95 * s, 46 * s, fill="#6b4a2b", out=INK, wd=5)
    for dx in (-60, -25, 30, 65): c.line([(x + dx * s, y - 40 * s), (x + dx * s, y)], INK, 9 * s)
    c.line([(x - mira * 90 * s, y - 90 * s), (x - mira * 130 * s, y - 120 * s + 10 * math.sin(t * 14) * s)], INK, 8 * s)
    hx, hy = x + mira * 105 * s, y - 120 * s + (6 * math.sin(t * 30) * s if ladra else 0)
    c.circ(hx, hy, 46 * s, fill="#6b4a2b", out=INK, wd=5); c.ell(hx - mira * 22 * s, hy - 38 * s, 16 * s, 30 * s, fill="#3d2a17", out=INK, wd=4)
    for d in (-12, 16): c.circ(hx + mira * d * s, hy - 8 * s, 6 * s, fill=INK)
    c.circ(hx + mira * 40 * s, hy + 8 * s, 10 * s, fill="#000", out=INK, wd=2)
    if ladra: c.ell(hx + mira * 26 * s, hy + 30 * s, 16 * s, 10 + 8 * abs(math.sin(t * 30)) * s, fill="#000", out=INK, wd=3)

def guau(c, x, y, t, t0, txt="¡GUAU!", rot=-6, sz=70):
    if t > t0:
        k = (t - t0) % .6
        c.text(x, y - k * 60, txt, sz * pop(seg(k, 0, .15)), "#ffffff", stroke=6, sc="#000", rot=rot)

def camara(c, t, f, hora="03:00"):
    """vista del celular: tinte verde, REC y hora"""
    c.rect(-2000, -2000, 4000, 4000, fill=VERDE + (38,))
    rr = random.Random(f)
    for k in range(6):
        y = rr.uniform(c.cy - 960 / c.z, c.cy + 960 / c.z); c.line([(c.cx - 600 / c.z, y), (c.cx + 600 / c.z, y)], (200, 255, 210, 40), 3 / c.z)
    if int(t * 2) % 2 == 0: c.circ(c.cx - 400 / c.z, c.cy - 800 / c.z, 18 / c.z, fill=RED)
    hud(c, 230, 160, "REC", 50, "#ffffff", st=3, font=FM)
    hud(c, 840, 160, hora, 50, "#ffffff", st=3, font=FM)

def e0(t, u, d, w, f):
    tv = wt(w, "video", d * .7)
    c = C(BG); c.cam(lerp(780, 700, ease(u)), lerp(1050, 1000, u), lerp(1.7, 1.25, ease(u)), shake=5 if int(t * 3) % 2 == 0 else 0, f=f)
    cuarto(c, t); cama_ocupada(c)
    rocky(c, 560, G, 1.0, mira=1, ladra=True, t=t)
    c.glow(950, 700, 200, (120, 150, 255), 30 + int(20 * math.sin(t * 5)))
    guau(c, 760, 900, t, 0.0)
    a = int(60 * (.5 + .5 * math.sin(t * 3)))
    c.ell(940, 820, 40, 46, fill=(5, 6, 12, a)); c.poly([(900, 860), (980, 860), (1000, G + 40), (880, G + 40)], fill=(5, 6, 12, a))
    if t > tv:
        camara(c, t, f); hud(c, 540, 1600, "…ENTENDÍ POR QUÉ", 80, RED, u=seg(t, tv, tv + .3), rot=-3)
    else:
        hud(c, 540, 330, "CADA NOCHE", 84, u=seg(t, 0, .3))
        hud(c, 540, 440, "A LA MISMA ESQUINA", 76, RED, u=seg(t, .2, .5))
    return c.fin()

def e1(t, u, d, w, f):
    tn = wt(w, "nada", d * .4); tg = wt(w, "grabando", d * .75)
    c = C(BG); c.cam(lerp(300, 360, ease(u)), lerp(980, 1000, u), lerp(1.4, 1.25, ease(u)), f=f)
    cuarto(c, t)
    rocky(c, 640, G, .9, mira=-1, t=t)
    q = sofi(c, 360, G, 1.05, p=pose(aR=(-150, -20), aL=(-30, -60)) if t > tg - .5 else pose(aL=(-40, -80), aR=(40, 80)), cara="feliz", mira=1)
    if t > tg - .5:
        hx, hy = q["hand_r"]; c.rect(hx - 22, hy - 40, hx + 22, hy + 40, fill="#20242e", out=INK, wd=4, r=8)
        if int(t * 2) % 2 == 0: c.circ(hx, hy - 20, 7, fill=RED)
    hud(c, 540, 330, "«NO LE TENGO", 84, u=seg(t, tn - .6, tn - .3))
    hud(c, 540, 440, "MIEDO A NADA»", 84, RED, u=seg(t, tn - .4, tn - .1))
    if t > tg: hud(c, 540, 1600, "CELULAR GRABANDO", 80, u=seg(t, tg, tg + .3), rot=-3)
    return c.fin()

def e2(t, u, d, w, f):
    tg = wt(w, "gruñe", d * .45); tp = wt(w, "para", d * .65)
    c = C(BG); c.cam(lerp(420, 520, ease(u)), 1040, lerp(1.05, 1.25, ease(u)), f=f)
    cuarto(c, t, luna=.6); cama_ocupada(c)
    k = ease(seg(t, tp - .3, tp + .5))
    rocky(c, lerp(260, 640, k), G, 1.0, mira=1, ladra=t > tg, t=t)
    if t > tg: guau(c, lerp(400, 760, k), 900, t, tg, "GRRR…", sz=60)
    if t > tp:
        hud(c, 540, 1620, "SE PUSO EN MEDIO", 80, RED, u=seg(t, tp + .2, tp + .5), rot=-3)
    camara(c, t, f)
    return c.fin()

def e3(t, u, d, w, f):
    tl = wt(w, "raro", .6); tv = wt(w, "vacía", d * .45); te = wt(w, "esquina", d * .75); ty = wt(w, "yo", d * .92)
    c = C(BG)
    if t < te - .4:
        c.cam(lerp(200, 160, u), 1080, lerp(1.4, 1.6, ease(seg(t, tv - .4, tv + .2))), f=f)
    else:
        k = ease(seg(t, te - .4, te + .4)); c.cam(lerp(160, 930, k), lerp(1080, 1000, k), lerp(1.6, 2.0, k), shake=10 if t > ty else 0, f=f)
    cuarto(c, t, luna=.5)
    rocky(c, 640, G, 1.0, mira=1, ladra=True, t=t)
    sofi_espalda(c, 940, G + 60, 1.05, voltea=ease(seg(t, ty - .1, ty + .3)))
    camara(c, t, f)
    if t < tl + .8: hud(c, 540, 330, "¿LO MÁS RARO?", 100, u=seg(t, 0, .3), st=8)
    elif t < te - .4: hud(c, 540, 1600, "LA CAMA ESTÁ VACÍA", 80, RED, u=seg(t, tv, tv + .3), rot=-3)
    if t > ty: hud(c, 540, 1600, "…SOY YO", 120, RED, u=seg(t, ty, ty + .3), rot=-4)
    return c.fin()

def e4(t, u, d, w, f):
    tl = wt(w, "Llevaba", d * .45); tr = wt(w, "Rocky", d * .8)
    c = C(BG)
    if t < tl - .1:
        c.cam(540, 960, 1.0, f=f); cuarto(c, t)
        c.rect(30, 440, 1050, 600, fill="#b0172a", out="#000", wd=6, r=30); c.text(540, 520, "COMENTA", 84 * pop(seg(t, 0, .3)) + 1, "#ffffff", stroke=5, sc="#000")
        c.text(540, 690, "¿DUERMES CON", 62, "#ffffff", stroke=6, sc="#000"); c.text(540, 780, "LA LUZ PRENDIDA?", 62, RED, stroke=6, sc="#000")
        c.circ(540, 1000, 60 + 10 * math.sin(t * 4), fill="#ffe8a3"); c.glow(540, 1000, 220, (255, 230, 150), 90)
    else:
        k = seg(t, tl, d)
        c.cam(lerp(300, 460, k), 1020, 1.3, f=f); cuarto(c, t, luna=.8)
        x = lerp(100, 620, k)
        sofi(c, x, G, 1.05, p=dict(caminar(t, 1.0, 18), aL=(-95, -5), aR=(-95, 5)), cara="neutral", mira=1, ojo="#11141f") if False else None
        q = palito(c, x, G, 1.05, INK, wd=10, p=dict(caminar(t, 1.0, 18), aL=(-95, -5), aR=(-95, 5)), cara="neutral", mira=1, acc=("moño",))
        nx, ny = q["neck"]; c.rect(nx - 34, ny + 12, nx + 34, ny + 120, fill="#a05a9c", out=INK, wd=4, r=10)
        hx, hy = q["head"]
        for dd in (-16, 16): c.line([(hx + dd + 6, hy - 6), (hx + dd + 22, hy - 6)], "#11141f", 5)
        c.text(hx + 40, hy - 90, "z z z", 40, "#9fb4ff")
        rocky(c, x + 300, G, .95, mira=-1, ladra=t > tr, t=t)
        if t > tr: guau(c, x + 120, 820, t, tr)
        hud(c, 540, 330, "UN MES", 92, u=seg(t, tl, tl + .3))
        hud(c, 540, 440, "CAMINANDO DORMIDA", 76, RED, u=seg(t, tl + .2, tl + .5))
    return c.fin()

def e5(t, u, d, w, f):
    tp = wt(w, "pared", d * .45); tl = wt(w, "ladraba", d * .85)
    c = C(BG)
    k = ease(seg(t, tp, tl))
    c.cam(lerp(900, 560, k), lerp(1040, 1100, k), lerp(1.7, 1.5, k), shake=9 if t > tl else 0, f=f)
    cuarto(c, t, luna=.5)
    # Rocky sentado viendo la pared
    rocky(c, 900, G + 60, .95, mira=1, t=0)
    # Sofi a gatas ladrando
    x, y = 470, G
    c.line([(x - 90, y - 70), (x + 70, y - 90)], INK, 11)
    for dx, dy in ((-90, -70), (70, -90)):
        c.line([(x + dx, y + dy), (x + dx - 10, y)], INK, 11); c.line([(x + dx, y + dy), (x + dx + 20, y)], INK, 11)
    c.rect(x - 10, y - 130, x + 80, y - 70, fill="#a05a9c", out=INK, wd=4, r=10)
    hx, hy = x + 120, y - 140 + (6 * math.sin(t * 30) if t > tl - .4 else 0)
    c.circ(hx, hy, 46, fill="#11141f", out=INK, wd=9); c.circ(hx - 10, hy - 56, 16, fill=INK)
    for dd in (-14, 16): c.circ(hx + dd + 12, hy - 8, 9, fill="#ffffff"); c.glow(hx + dd + 12, hy - 8, 22, (255, 255, 255), 120)
    if t > tl - .4: c.ell(hx + 24, hy + 22, 14, 8 + 8 * abs(math.sin(t * 30)), fill="#000", out=INK, wd=3)
    if t > tl - .4: guau(c, hx + 40, 1000, t, tl - .4)
    camara(c, t, f, "03:00")
    hud(c, 540, 330, "ANOCHE VOLVÍ", 84, u=seg(t, 0, .3))
    hud(c, 540, 440, "A GRABAR", 84, RED, u=seg(t, .2, .5))
    if t > tl: hud(c, 540, 1600, "…LA QUE LADRABA ERA YO", 66, RED, u=seg(t, tl, tl + .3), rot=-3)
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("esquina", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("esquina", ESC, POST)
