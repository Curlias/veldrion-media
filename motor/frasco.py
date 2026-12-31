import sys, math, random
from dosd import *
INK, YEL, ORO = "#3b2a1e", "#ffd166", "#ffe8a3"
INES, HIJA, NIE = "#8e7dbe", "#e07a5f", "#81b29a"
PAPS = ("#ffadad", "#ffd6a5", "#fdffb6", "#caffbf", "#9bf6ff", "#bdb2ff", "#ffc6ff")
G = 1300
POST = post_papel

def hud(c, sx, sy, txt, sz, col="#ffffff", u=1.0, rot=0, st=7):
    if u <= 0: return
    c.text(c.cx + (sx - 540) / c.z, c.cy + (sy - 960) / c.z, txt, sz * pop(u) / c.z, col, stroke=st / c.z, sc=INK, rot=rot)

def ines(c, x, y, s=1.05, p=None, cara="neutral", mira=1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("moño",))
    nx, ny = q["neck"]; c.poly([(nx - 40 * s, ny + 12 * s), (nx + 40 * s, ny + 12 * s), (nx + 70 * s, ny + 165 * s), (nx - 70 * s, ny + 165 * s)], fill=INES, out=INK, wd=5)
    c.poly([(nx - 52 * s, ny + 8 * s), (nx + 52 * s, ny + 8 * s), (nx + 30 * s, ny + 70 * s), (nx - 30 * s, ny + 70 * s)], fill="#5e548e", out=INK, wd=4)  # rebozo
    hx, hy = q["head"]; c.circ(hx + mira * 14 * s - 16 * s, hy - 6 * s, 14 * s, out=INK, wd=3); c.circ(hx + mira * 14 * s + 16 * s, hy - 6 * s, 14 * s, out=INK, wd=3)
    return q

def hija(c, x, y, s=1.0, p=None, cara="feliz", mira=-1):
    q = palito(c, x, y, s, INK, wd=11, p=p, cara=cara, mira=mira, acc=("pelo",))
    nx, ny = q["neck"]; c.rect(nx - 40 * s, ny + 12 * s, nx + 40 * s, ny + 125 * s, fill=HIJA, out=INK, wd=5, r=12 * s)
    hx, hy = q["head"]; c.poly([(hx - 44 * s, hy - 10 * s), (hx - 50 * s, hy + 70 * s), (hx - 24 * s, hy + 40 * s)], fill=INK); c.poly([(hx + 44 * s, hy - 10 * s), (hx + 50 * s, hy + 70 * s), (hx + 24 * s, hy + 40 * s)], fill=INK)
    return q

def nieto(c, x, y, s=.65, p=None, cara="feliz", mira=-1):
    q = palito(c, x, y, s, INK, wd=10, p=p, cara=cara, mira=mira, acc=("pelo",))
    nx, ny = q["neck"]; c.rect(nx - 34 * s, ny + 12 * s, nx + 34 * s, ny + 110 * s, fill=NIE, out=INK, wd=4, r=10 * s)
    return q

def frasco(c, x, y, s=1.0, lleno=0.0, brillo=0.0, t=0, tapa=True):
    if brillo > 0:
        for k in range(3): c.circ(x, y - 110 * s, (160 + 60 * k) * s * (1 + .05 * math.sin(t * 4)), fill=(255, 232, 163, int(50 * brillo)))
    c.rect(x - 80 * s, y - 200 * s, x + 80 * s, y, fill=(220, 240, 255, 150), out=INK, wd=5, r=24 * s)
    n = int(40 * lleno)
    for k in range(n):
        r = random.Random(k); px = x + r.uniform(-58, 58) * s; py = y - 14 * s - (k / 40) * 170 * s - r.uniform(0, 10) * s
        c.rect(px - 16 * s, py - 9 * s, px + 16 * s, py + 9 * s, fill=PAPS[k % 7], out=INK, wd=2, r=3 * s)
    if tapa: c.rect(x - 70 * s, y - 228 * s, x + 70 * s, y - 196 * s, fill="#d4a373", out=INK, wd=4, r=6 * s)

def cocina(c, t, manana=False):
    c.rect(-1400, -900, 2800, G, fill="#fde4cf" if not manana else "#fff1d0"); c.rect(-1400, 400, 2800, 420, fill="#e9c46a")
    for k in range(-6, 12):  # azulejos
        c.rect(k * 120, 420, k * 120 + 118, 600, fill="#f1faee" if k % 2 else "#a8dadc", out=INK, wd=2)
    c.rect(760, 620, 1060, 900, fill="#bde0fe" if not manana else "#ffe8a3", out=INK, wd=6)  # ventana
    c.line([(910, 620), (910, 900)], INK, 5); c.line([(760, 760), (1060, 760)], INK, 5)
    if manana: c.circ(1000, 680, 40, fill="#ffd166")
    c.rect(-1400, G, 2800, 3000, fill="#b08968"); c.line([(-1400, G), (2800, G)], INK, 7)

def repisa(c, x=560, y=980):
    c.rect(x - 220, y, x + 220, y + 26, fill="#7f5539", out=INK, wd=5)
    c.line([(x - 180, y + 26), (x - 180, y + 70)], INK, 6); c.line([(x + 180, y + 26), (x + 180, y + 70)], INK, 6)

def papelito(c, x, y, txt, sz=34, col="#fdffb6", u=1.0, rot=0):
    if u <= 0: return
    k = pop(u); f = fnt(FR, sz * k)
    from PIL import ImageDraw, Image
    bb = ImageDraw.Draw(Image.new("RGB", (1, 1))).textbbox((0, 0), txt, font=f); w_ = (bb[2] - bb[0]) / 2 + 30; h_ = (bb[3] - bb[1]) / 2 + 26
    c.rect(x - w_, y - h_, x + w_, y + h_, fill=col, out=INK, wd=4, r=6); c.text(x, y, txt, sz * k, INK)

def e0(t, u, d, w, f):
    tj = wt(w, "juraba", .4); tn = wt(w, "nada", d * .35); ta = wt(w, "abrió", d * .75); tf = wt(w, "frasco", d * .9)
    k = ease(seg(t, ta - .4, tf + .4))
    c = C("#fff1d0"); c.cam(lerp(560, 600, k), lerp(900, 980, k), lerp(1.7, 1.3, k), f=f); cocina(c, t, True); repisa(c)
    frasco(c, 560, 980, 1.0, lleno=1, brillo=.5 + .5 * seg(t, ta - .3, ta), t=t, tapa=t < ta - .3)
    if t > ta - .3:
        for j in range(14):
            r = random.Random(j); a = seg(t, ta - .3 + j * .05, ta + 1.4 + j * .05)
            if a > 0: c.rect(560 + r.uniform(-300, 300) * a - 16, 760 - r.uniform(100, 400) * math.sin(a * 2.4) - 9, 560 + r.uniform(-300, 300) * a + 16, 760 - r.uniform(100, 400) * math.sin(a * 2.4) + 9, fill=PAPS[j % 7], out=INK, wd=2)
        ines(c, 300, G, 1.05, p=pose(aR=(-150, -30), aL=(150, 30)), cara="miedo", mira=1)
    if t < ta: burbuja(c, 560, 720, "¿agradecer? ¡nada!", 30, u=seg(t, tj, tj + .3))
    if t > tf: hud(c, 540, 1580, "HASTA QUE ABRIÓ", 86, YEL, u=seg(t, tf, tf + .3), rot=-3, st=8); hud(c, 540, 1690, "ESTE FRASCO", 86, "#fff", u=seg(t, tf + .2, tf + .5), rot=-3, st=8)
    return c.fin()

def nube(c, x, y, t, a=1.0):
    if a <= 0: return
    for dx, r in ((-50, 50), (0, 66), (55, 48)): c.circ(x + dx, y, r, fill=(120, 120, 140, int(230 * a)))
    for k in range(5):
        ph = (t * 2 + k / 5) % 1; c.line([(x - 60 + k * 30, y + 50 + ph * 120), (x - 66 + k * 30, y + 74 + ph * 120)], (77, 166, 255, int(255 * a)), 5)

def e1(t, u, d, w, f):
    tq = wt(w, "queja", d * .2); tn = wt(w, "nieto", d * .5); tf = wt(w, "frasco", d * .62); tp = wt(w, "bendición", d * .85)
    c = C("#fde4cf"); c.cam(lerp(520, 560, u), 1000, 1.4, f=f); cocina(c, t)
    ines(c, 380, G, 1.05, p=pose(aR=(-130, -40), aL=(130, 40)) if t < tn else pose(aR=(-60, -40), aL=(40, 20)), cara="enojo", mira=1)
    nube(c, 380, 640, t, 1 - seg(t, tn, tn + .5) * .6)
    if t < tn:
        hud(c, 540, 300, "DOÑA INÉS", 96, u=seg(t, 0, .3), st=8); hud(c, 540, 410, "SE QUEJA DE TODO", 64, YEL, u=seg(t, .3, .6))
    else:
        x = lerp(900, 640, ease(seg(t, tn - .2, tf)))
        q = nieto(c, x, G, .7, p=caminar(t, 2.2, 22) if t < tf else pose(aR=(-110, -20)), cara="feliz", mira=-1)
        frasco(c, q["hand_r"][0] - 10, q["hand_r"][1] + 30, .45)
        if t > tp - .6: burbuja(c, 650, 700, "pon una bendición cada día", 36, tail=(-10, 110), u=seg(t, tp - .6, tp - .3))
        hud(c, 540, 1600, "AÑO NUEVO", 90, "#fff", u=seg(t, tn, tn + .3), rot=-3, st=8)
    return c.fin()

def e2(t, u, d, w, f):
    tr = wt(w, "repisa", d * .25); tv = wt(w, "vacío", d * .5); tm = wt(w, "mal", d * .9)
    c = C("#fde4cf"); k = ease(seg(t, tv, tm)); c.cam(lerp(560, 480, k), lerp(1000, 960, k), lerp(1.3, 1.55, k), f=f); cocina(c, t); repisa(c)
    fx = lerp(420, 560, ease(seg(t, 0, tr))); fy = lerp(1060, 980, ease(seg(t, 0, tr)))
    ines(c, 330, G, 1.05, p=pose(aR=(-130, -20)) if t < tr else pose(aR=(-30, -20), aL=(30, 20)), cara="enojo", mira=1)
    frasco(c, fx, fy, .7)
    nieto(c, 780, G, .7, cara="triste" if t > tv else "feliz", mira=-1)
    if t > tv - .5: burbuja(c, 420, 690, "se va a quedar vacío, mijo", 34, tail=(-40, 110), u=seg(t, tv - .5, tv - .2))
    if t > tm - .3: hud(c, 540, 1600, "«A MÍ TODO ME SALE MAL»", 64, YEL, u=seg(t, tm - .3, tm), rot=-3, st=8)
    return c.fin()

def e3(t, u, d, w, f):
    tb = wt(w, "bonito", d * .3); tm = wt(w, "mañana", d * .5); tl = wt(w, "lleno", d * .75); tp = wt(w, "papelitos", d * .9)
    if t < tb + .5:
        c = C("#3d405b"); c.cam(540, 960, 1.0 + .06 * u, f=f); c.rect(-200, -200, 1400, 2200, fill="#3d405b")
        for k in range(30):
            r = random.Random(k); c.circ(r.uniform(0, 1080), r.uniform(0, 1900), 4 + 2 * math.sin(t * 3 + k), fill=ORO)
        hud(c, 540, 860, "¿SABES QUÉ ES", 90, u=seg(t, 0, .3), st=8); hud(c, 540, 980, "LO MÁS BONITO?", 90, YEL, u=seg(t, .2, .5), st=8)
        return c.fin()
    k = ease(seg(t, tm, tp))
    c = C("#fff1d0"); c.cam(560, lerp(960, 880, k), lerp(1.3, 2.0, k), f=f); cocina(c, t, True); repisa(c)
    frasco(c, 560, 980, .7 + .3 * seg(t, tl - .3, tl), lleno=seg(t, tm, tl), brillo=seg(t, tm, tl), t=t)
    if t > tl: hud(c, 540, 1600, "¡LLENO DE PAPELITOS!", 78, YEL, u=seg(t, tl, tl + .3), rot=-3, st=8)
    return c.fin()

def e4(t, u, d, w, f):
    tt = wt(w, "temblando", .5); tf = wt(w, "fiebre", d * .35); tc = wt(w, "caldo", d * .55); th = wt(w, "hijos", d * .9)
    c = C("#fff1d0"); c.cam(480, 980, 1.35, f=f); cocina(c, t, True); repisa(c, 760)
    frasco(c, 760, 980, .7, lleno=.8)
    ines(c, 340, G, 1.05, p=pose(aR=(-120 + 6 * math.sin(t * 20), -60), aL=(120, 60)), cara="llora" if t > tc else "miedo", mira=1)
    papelito(c, 540, 420, "gracias por cuidarme la fiebre", 36, PAPS[0], u=seg(t, tf - .6, tf - .3), rot=0)
    papelito(c, 540, 560, "gracias por tu caldo", 40, PAPS[3], u=seg(t, tc - .4, tc - .1))
    papelito(c, 540, 690, "gracias por esperarme despierta", 34, PAPS[4], u=seg(t, tc + .6, tc + .9))
    if t > th - .3: hud(c, 540, 1600, "LA LETRA DE SUS HIJOS", 72, YEL, u=seg(t, th - .3, th), rot=-3, st=8)
    return c.fin()

def e5(t, u, d, w, f):
    tp = wt(w, "puerta", d * .2); tl = wt(w, "llevamos", d * .35); tb = wt(w, "bendición", d * .9)
    k = ease(seg(t, tl, tb)); c = C("#fff1d0"); c.cam(lerp(620, 560, k), 980, lerp(1.2, 1.45, k), f=f); cocina(c, t, True)
    c.rect(880, 760, 1100, G, fill="#7f5539", out=INK, wd=6)
    c.rect(880, 760, 1100, G, fill="#fff8e1")
    hija(c, 980, G, 1.0, p=pose(aR=(-60, -60), aL=(60, 60)), cara="feliz", mira=-1)
    nieto(c, 870, G, .65, cara="feliz", mira=-1)
    ines(c, 360, G, 1.05, p=pose(aR=(-60, -40), aL=(60, 40)), cara="llora", mira=1)
    if t > tl: burbuja(c, 600, 640, "llevamos un año guardándolos, ma", 28, tail=(200, 120), u=seg(t, tl, tl + .3))
    if t > tb - .6: hud(c, 540, 1600, "«TÚ ERES NUESTRA", 76, YEL, u=seg(t, tb - .6, tb - .3), rot=-3, st=8); hud(c, 540, 1700, "BENDICIÓN»", 86, "#fff", u=seg(t, tb - .2, tb + .1), rot=-3, st=8)
    return c.fin()

def e6(t, u, d, w, f):
    tm = wt(w, "metió", .5); tg = wt(w, "gracias", d * .3); te = wt(w, "ellos", d * .5); ta = wt(w, "amén", d * .75)
    k = ease(seg(t, te, ta)); c = C("#fff1d0"); c.cam(lerp(520, 600, k), lerp(960, 1000, k), lerp(1.5, 1.15, k), f=f); cocina(c, t, True); repisa(c)
    frasco(c, 560, 980, .8, lleno=1, brillo=.6 + .4 * seg(t, te, te + .5), t=t, tapa=False)
    a = seg(t, tg, te + .3)
    q = ines(c, 320, G, 1.05, p=pose(aR=(-140 + 40 * a, -20)), cara="feliz", mira=1)
    hx, hy = q["hand_r"]; c.rect(lerp(hx, 560, a) - 22, lerp(hy, 760, a) - 12, lerp(hx, 560, a) + 22, lerp(hy, 760, a) + 12, fill="#fff", out=INK, wd=3, r=3)
    hija(c, 840, G, 1.0, p=pose(aR=(-150, -20), aL=(30, 20)), cara="feliz", mira=-1); nieto(c, 720, G, .65, cara="feliz", mira=-1)
    if t < te + .6: papelito(c, 540, 470, "gracias, Dios mío, por ellos", 38, "#fff", u=seg(t, tg - .3, tg))
    if t > ta - .5: hud(c, 540, 330, "ESCRIBE AMÉN", 96, u=seg(t, ta - .5, ta - .2), st=8); hud(c, 540, 440, "SI TU MAMÁ ES TU BENDICIÓN", 52, YEL, u=seg(t, ta - .2, ta + .1))
    return c.fin()

ESC = [e0, e1, e2, e3, e4, e5, e6]
if __name__ == "__main__":
    if sys.argv[1:2] == ["still"]: still("frasco", ESC, POST, out=sys.argv[2] if len(sys.argv) > 2 else None)
    else: render("frasco", ESC, POST)
