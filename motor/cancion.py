import sys, math, random
from dosd import *
INK, WALL, WALL2, FLOOR, GOLD = "#2b2118", "#f5e3c8", "#e9cfa6", "#9c6b45", "#FFD36B"
TON, PAT, POST_IT = "#7b5ea7", "#2e8b74", "#fff176"
G = 1320
POST = post_papel
NOTAS = [("LLAVES", -260, 560), ("¿YA COMÍ?", 140, 470), ("GAS", 380, 600), ("PASTILLA 8 AM", -60, 760), ("HOY ES MARTES", 560, 860)]

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7, font=FR):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot, font=font)

def postit(c, x, y, txt, s=1.0, rot=0, brillo=0.0):
    if brillo > 0: c.glow(x, y, 160 * s, (255, 225, 120), int(170 * brillo))
    c.rect(x - 85 * s, y - 60 * s, x + 85 * s, y + 60 * s, fill=POST_IT, out=INK, wd=3)
    c.text(x, y, txt, 24 * s, "#5d4037", rot=rot)

def casa(c, t, notas=1.0, puerta=0.0):
    c.rect(-900, -500, 2000, G, fill=WALL); c.rect(-900, -500, 2000, 380, fill=WALL2)
    c.rect(-900, G, 2000, 2600, fill=FLOOR); c.line([(-900, G), (2000, G)], INK, 7)
    # refri
    c.rect(-420, 620, -140, G, fill="#eceff1", out=INK, wd=7, r=20); c.line([(-420, 880), (-140, 880)], INK, 5); c.line([(-180, 700), (-180, 820)], INK, 7)
    # puerta
    c.rect(760, 700, 1000, G, fill="#7f5539", out=INK, wd=7)
    if puerta > 0: c.poly([(760, 700), (760 + 240 * (1 - puerta), 720), (760 + 240 * (1 - puerta), G - 20), (760, G)], fill="#5d3b22", out=INK, wd=6); c.rect(762, 700, 998, G, fill=(255, 240, 200, int(120 * puerta)))
    # sillón
    c.rect(80, 1080, 470, G - 20, fill="#b5838d", out=INK, wd=6, r=30); c.rect(60, 980, 490, 1100, fill="#c99aa3", out=INK, wd=6, r=30)
    k = notas
    for j, (txt, x, y) in enumerate(NOTAS):
        if k > j / len(NOTAS): postit(c, x, y, txt, .8, rot=(j % 3 - 1) * 6)
    postit(c, -280, 760, "~~~", .7)

def tona(c, x, y, s=1.1, p=None, cara="neutral", mira=1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]
    if p and p.get("sit"): c.poly([(nx - 40 * s, ny + 10 * s), (nx + 40 * s, ny + 10 * s), (nx + 60 * s, ny + 125 * s), (nx - 60 * s, ny + 125 * s)], fill=TON, out=INK, wd=5)
    else: c.poly([(nx - 42 * s, ny + 10 * s), (nx + 42 * s, ny + 10 * s), (nx + 76 * s, ny + 165 * s), (nx - 76 * s, ny + 165 * s)], fill=TON, out=INK, wd=5)
    hx, hy = q["head"]; c.arc(hx, hy, q["hr"] * .95, 200, 340, "#cfd8dc", 9 * s)
    for d in (-16, 16): c.circ(hx + d * s + mira * 14 * s, hy - 6 * s, 13 * s, out=INK, wd=3)
    return q

def paty(c, x, y, s=1.1, p=None, cara="neutral", mira=-1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("pelo",))
    nx, ny = q["neck"]
    if p and p.get("sit"): c.poly([(nx - 38 * s, ny + 10 * s), (nx + 38 * s, ny + 10 * s), (nx + 56 * s, ny + 120 * s), (nx - 56 * s, ny + 120 * s)], fill=PAT, out=INK, wd=5)
    else: c.poly([(nx - 40 * s, ny + 10 * s), (nx + 40 * s, ny + 10 * s), (nx + 70 * s, ny + 160 * s), (nx - 70 * s, ny + 160 * s)], fill=PAT, out=INK, wd=5)
    return q

def notas_musica(c, x, y, t, n=6, col=(255, 200, 80)):
    for k in range(n):
        ph = (t * .5 + k / n) % 1
        c.text(x + math.sin(k * 2.3 + t * 1.5) * 140, y - ph * 380, "♪" if k % 2 else "♫", 70, col + (int(255 * (1 - ph)),), font=FG)

def e0(t, u, d, w, f):
    tc = wt(w, "cantar", d * .8)
    c = C(WALL); c.cam(lerp(330, 360, u), lerp(1000, 960, u), lerp(1.6, 1.4, ease(u)), f=f); casa(c, t)
    tona(c, 240, G - 140, p=pose(sit=True, aL=(-70, -20), aR=(-60, -20)), cara="miedo" if t < tc else "feliz", mira=1)
    paty(c, 470, G - 85, p=pose(sit=True, aL=(-100, -20), aR=(-110, -10)), cara="llora", mira=-1)
    if t > tc - .3: c.glow(350, 980, 300, (255, 215, 120), int(110 * seg(t, tc - .3, tc + .4))); notas_musica(c, 360, 900, t)
    hud(c, 540, 330, "YA NO LA", 92, u=seg(t, 0, .3))
    hud(c, 540, 440, "RECONOCÍA…", 92, GOLD, u=seg(t, .2, .5))
    if t > tc: hud(c, 540, 1620, "…HASTA QUE CANTÓ", 84, u=seg(t, tc, tc + .3), rot=-3)
    return c.fin()

def e1(t, u, d, w, f):
    to = wt(w, "orgullosa", d * .25); tn = wt(w, "notitas", d * .5); tv = wt(w, "olvidaban", d * .85)
    c = C(WALL); c.cam(lerp(200, 160, u), lerp(860, 900, u), lerp(1.1, 1.0, u), f=f)
    casa(c, t, notas=seg(t, tn - .3, tv))
    k = seg(t, tn - .3, tv); x = lerp(0, 520, k)
    q = tona(c, x, G, p=dict(caminar(t, 1.4, 20), aR=(-150, -20)) if k < 1 else pose(aR=(-150, -20)), cara="neutral" if t < tv else "miedo", mira=1)
    hx, hy = q["hand_r"]; postit(c, hx + 10, hy - 30, "¿?", .5)
    hud(c, 540, 1620, "ORGULLOSA", 92, GOLD, u=seg(t, to - .2, to + .1), rot=-3)
    if t > tv: hud(c, 540, 1720, "SE LE OLVIDABA TODO", 70, u=seg(t, tv, tv + .3), rot=-3)
    return c.fin()

def e2(t, u, d, w, f):
    tl = wt(w, "llegó", .4); tq = wt(w, "quién", d * .3); tr = wt(w, "rezó", d * .6); tre = wt(w, "recuerde", d * .85)
    c = C(WALL)
    if t < tr - .2:
        c.cam(lerp(640, 620, u), lerp(1000, 980, u), lerp(1.35, 1.5, ease(u)), f=f); casa(c, t, puerta=ease(seg(t, tl - .3, tl + .3)))
        paty(c, 840, G, p=pose(aL=(-150, -20), aR=(150, 20)) if t < tq else pose(), cara="feliz" if t < tq else "llora", mira=-1)
        tona(c, 520, G, p=pose(aR=(-60, -30)), cara="neutral", mira=1)
        if t > tq - .4: burbuja(c, c.cx, 720, "¿usted quién es, señorita?", 36, tail=(-60, 110), u=seg(t, tq - .4, tq - .1))
    else:
        c.cam(lerp(840, 860, u), lerp(980, 1000, u), lerp(1.6, 1.8, ease(u)), f=f); casa(c, t, puerta=1)
        c.rect(-900, -500, 2000, 2600, fill=(30, 20, 60, 60))
        paty(c, 860, G - 85, p=pose(sit=True, aL=(-150, 40), aR=(-150, -40)), cara="llora", mira=-1)
        c.glow(860, 780, 200, (255, 220, 150), 80)
        hud(c, 540, 330, "«DIOS MÍO,", 86, u=seg(t, tr - .2, tr + .1))
        hud(c, 540, 440, "QUE ME RECUERDE»", 80, GOLD, u=seg(t, tre - .5, tre - .2))
    return c.fin()

def e3(t, u, d, w, f):
    tl = wt(w, "bonito", .8); tr = wt(w, "refri", d * .35); tc = wt(w, "cántame", d * .9); tn = wt(w, "notita", d * .5)
    c = C(WALL)
    k = ease(seg(t, tr - .4, tn + .4))
    c.cam(lerp(300, -280, k), lerp(1000, 760, k), lerp(1.2, 2.6, k), f=f); casa(c, t)
    paty(c, 60, G, p=pose(aR=(-150, -20)), cara="miedo", mira=-1)
    if t > tn - .2:
        b = seg(t, tn - .2, tn + .5)
        c.glow(-280, 760, 160, (255, 225, 120), int(160 * b))
        c.rect(-375, 690, -185, 830, fill="#fffde7", out=INK, wd=3)
        c.text(-280, 715, "Si un día", 19, "#1565c0", font=FG); c.text(-280, 745, "no te reconozco,", 17, "#1565c0", font=FG)
        c.text(-280, 780, "cántame.", 22, "#c62828", font=FG); c.text(-245, 812, "Mamá", 15, "#1565c0", font=FG)
    if t < tl + .4: hud(c, 540, 330, "¿LO MÁS BONITO?", 92, u=seg(t, 0, .3), st=8)
    if t > tc - .3: hud(c, 540, 1620, "«CÁNTAME»", 110, GOLD, u=seg(t, tc - .3, tc), rot=-3)
    return c.fin()

def e4(t, u, d, w, f):
    tp = wt(w, "Paty", d * .3); tc = wt(w, "cantó", d * .55); tl = wt(w, "luna", d * .75)
    c = C(WALL); c.cam(lerp(360, 340, u), lerp(980, 1000, u), lerp(1.35, 1.6, ease(u)), f=f); casa(c, t)
    tona(c, 240, G - 140, p=pose(sit=True, aL=(-70, -20), aR=(-60, -20)), cara="neutral", mira=1)
    paty(c, 470, G - 85, p=pose(sit=True, aL=(-100, -20), aR=(-110, -10)), cara="llora", mira=-1)
    if t > tc: notas_musica(c, 400, 900, t)
    if t > tl - .6:
        hud(c, 540, 1560, "duérmete, mi luna,", 70, "#ffffff", u=seg(t, tl - .6, tl - .3), font=FG)
        hud(c, 540, 1660, "que mamá te cuida", 70, GOLD, u=seg(t, tl, tl + .3), font=FG)
    if t < tp:
        c.rect(c.cx - 470 / c.z, c.cy - 560 / c.z, c.cx + 470 / c.z, c.cy - 410 / c.z, fill="#c62828", out=INK, wd=6 / c.z, r=30 / c.z)
        hud(c, 540, 475, "SUSCRÍBETE", 90, u=seg(t, 0, .3), st=5)
        hud(c, 540, 620, "SI AMAS A TU MAMÁ", 64, GOLD, u=seg(t, .2, .5))
    return c.fin()

def e5(t, u, d, w, f):
    tt = wt(w, "terminó", d * .25); tp = wt(w, "Paty", d * .5); tl = wt(w, "lloras", d * .7); tb = wt(w, "Bendice", d * .85)
    c = C(WALL)
    abrazo = t > tl + .2
    c.cam(lerp(360, 360, u), lerp(980, 1000, u), lerp(1.6, 1.4, ease(u)), f=f); casa(c, t)
    c.glow(360, 950, 340, (255, 215, 120), int(120 * seg(t, tt, tp)))
    if not abrazo:
        tona(c, 240, G - 140, p=pose(sit=True, aL=(-80, -20), aR=(-110, -20)), cara="feliz", mira=1)
        paty(c, 470, G - 85, p=pose(sit=True, aL=(-100, -20), aR=(-110, -10)), cara="llora" if t < tp else "miedo", mira=-1)
    else:
        tona(c, 260, G - 140, p=pose(sit=True, aL=(-100, 60), aR=(-120, 40)), cara="feliz", mira=1)
        paty(c, 400, G - 85, p=pose(sit=True, aL=(-110, -30), aR=(-120, -20)), cara="feliz", mira=-1)
    notas_musica(c, 330, 900, t, col=(255, 180, 90))
    if tp - .3 < t < tb: burbuja(c, c.cx, 690, "Paty, mi niña… ¿por qué lloras?", 32, tail=(-60, 110), u=seg(t, tp - .3, tp))
    if t > tb:
        hud(c, 540, 1560, "BENDICE", 92, GOLD, u=seg(t, tb, tb + .3))
        hud(c, 540, 1670, "A TU MAMÁ", 92, "#ffffff", u=seg(t, tb + .2, tb + .5))
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("cancion", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("cancion", ESC, POST)
