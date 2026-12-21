"""Motor 2D de muñecos de palitos (PIL). Uso desde un guion: from dosd import *; render(ep, ESCENAS, estilo)"""
import sys, json, math, pathlib, random
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageFilter
import numpy as np
W, H, SS, FPS = 1080, 1920, 2, 30
R = pathlib.Path(__file__).parent
import os
FR = os.environ.get("FONT", "/System/Library/Fonts/SFNSRounded.ttf")
FG = os.environ.get("FONT_SERIF", "/System/Library/Fonts/Supplemental/Georgia Bold.ttf")
FM = os.environ.get("FONT_MONO", "/System/Library/Fonts/Menlo.ttc")

def fnt(path, sz, black=True):
    f = ImageFont.truetype(path, max(4, int(sz)))
    if black and path == FR:
        try: f.set_variation_by_name("Black")
        except Exception: f.set_variation_by_axes([900])
    return f

def lerp(a, b, u): return a + (b - a) * u
def cl(u): return max(0.0, min(1.0, u))
def ease(u): u = cl(u); return u * u * (3 - 2 * u)
def pop(u):
    u = cl(u)
    return 0 if u <= 0 else 1 + 0.25 * math.sin(u * math.pi) * (1 - u) * 4 if u < 1 else 1
def seg(t, a, b): return cl((t - a) / max(1e-6, b - a))

class C:
    def __init__(s, bg):
        s.im = Image.new("RGB", (W * SS, H * SS), bg); s.g = ImageDraw.Draw(s.im, "RGBA")
        s.cx, s.cy, s.z, s.sx, s.sy = 540, 960, 1.0, 0, 0
    def cam(s, cx=540, cy=960, z=1.0, shake=0, f=0):
        s.cx, s.cy, s.z = cx, cy, z
        r = random.Random(f)
        s.sx, s.sy = (r.uniform(-shake, shake), r.uniform(-shake, shake)) if shake else (0, 0)
    def p(s, x, y): return (((x - s.cx) * s.z + 540 + s.sx) * SS, ((y - s.cy) * s.z + 960 + s.sy) * SS)
    def k(s, v): return max(1, int(round(v * s.z * SS)))
    def line(s, pts, col, wd=8):
        P = [s.p(*q) for q in pts]; w = s.k(wd)
        s.g.line(P, fill=col, width=w, joint="curve"); r = w / 2
        for q in P: s.g.ellipse((q[0] - r, q[1] - r, q[0] + r, q[1] + r), fill=col)
    def circ(s, x, y, r, fill=None, out=None, wd=0):
        X, Y = s.p(x, y); Rr = r * s.z * SS
        s.g.ellipse((X - Rr, Y - Rr, X + Rr, Y + Rr), fill=fill, outline=out, width=s.k(wd) if wd else 0)
    def ell(s, x, y, rx, ry, fill=None, out=None, wd=0):
        X, Y = s.p(x, y)
        s.g.ellipse((X - rx * s.z * SS, Y - ry * s.z * SS, X + rx * s.z * SS, Y + ry * s.z * SS), fill=fill, outline=out, width=s.k(wd) if wd else 0)
    def poly(s, pts, fill=None, out=None, wd=0):
        P = [s.p(*q) for q in pts]
        if fill: s.g.polygon(P, fill=fill)
        if out: s.line(pts + [pts[0]], out, wd or 6)
    def rect(s, x0, y0, x1, y1, fill=None, out=None, wd=0, r=0):
        a, b = s.p(x0, y0), s.p(x1, y1)
        s.g.rounded_rectangle((min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])), radius=r * s.z * SS, fill=fill, outline=out, width=s.k(wd) if wd else 0)
    def arc(s, x, y, r, a0, a1, col, wd=6):
        pts = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in np.linspace(a0, a1, 24)]
        s.line(pts, col, wd)
    def text(s, x, y, t, sz, col, font=FR, stroke=0, sc="#000", anchor="mm", rot=0):
        f = fnt(font, sz * s.z * SS); X, Y = s.p(x, y)
        if not rot:
            s.g.text((X, Y), t, font=f, fill=col, anchor=anchor, stroke_width=int(stroke * s.z * SS), stroke_fill=sc); return
        bb = s.g.textbbox((0, 0), t, font=f, anchor="lt", stroke_width=int(stroke * s.z * SS)); w_, h_ = bb[2] + 20, bb[3] + 20
        im = Image.new("RGBA", (w_, h_)); ImageDraw.Draw(im).text((10, 10), t, font=f, fill=col, anchor="lt", stroke_width=int(stroke * s.z * SS), stroke_fill=sc)
        im = im.rotate(rot, expand=True, resample=Image.BICUBIC); s.im.paste(im, (int(X - im.width / 2), int(Y - im.height / 2)), im)
    def glow(s, x, y, r, col, a=90):
        lay = Image.new("RGBA", s.im.size); g = ImageDraw.Draw(lay); X, Y = s.p(x, y); Rr = r * s.z * SS
        g.ellipse((X - Rr, Y - Rr, X + Rr, Y + Rr), fill=col + (a,))
        lay = lay.filter(ImageFilter.GaussianBlur(Rr / 2.2)); s.im.paste(lay, (0, 0), lay)
    def fin(s): return s.im.resize((W, H), Image.LANCZOS)

# ---------- muñeco de palitos
def pose(**kw):
    p = dict(aL=(25, 10), aR=(-25, -10), lL=(12, 0), lR=(-12, 0), lean=0, sit=False, tilt=0)
    p.update(kw); return p

def caminar(t, vel=2.2, amp=28):
    a = math.sin(t * vel * math.pi * 2) * amp
    return pose(lL=(a, max(0, -a) * .8 + 4), lR=(-a, max(0, a) * .8 + 4), aL=(-a * .7, -10), aR=(a * .7, 10))

def palito(c, x, y, s=1.0, col="#fff", wd=10, p=None, cara="neutral", mira=0, acc=(), pierna=True, ojo=None):
    """y = suelo bajo los pies. acc: 'bicornio','chef','sombrero','kepi','bigote','pelo','moño','fusil','espada','muleta','telefono'"""
    p = p or pose(); s_ = s; w = wd * s
    L1, L2, A1, A2 = 62 * s, 62 * s, 52 * s, 50 * s
    hip = (x, y - (L1 + L2) + (0 if not p["sit"] else 0))
    if p["sit"]: hip = (x, y)
    lean = p["lean"] * s
    neck = (hip[0] + lean, hip[1] - 125 * s)
    head = (neck[0] + p["tilt"] * s * .4, neck[1] - 48 * s); hr = 44 * s
    sh = (neck[0], neck[1] + 14 * s)
    def limb(base, a1, a2, l1, l2):
        b = (base[0] + l1 * math.sin(math.radians(a1)), base[1] + l1 * math.cos(math.radians(a1)))
        e = (b[0] + l2 * math.sin(math.radians(a1 + a2)), b[1] + l2 * math.cos(math.radians(a1 + a2)))
        return [base, b, e]
    if p["sit"]:
        c.line([hip, (hip[0] + 90 * s * (1 if mira >= 0 else -1), hip[1]), (hip[0] + 90 * s * (1 if mira >= 0 else -1), hip[1] + 80 * s)], col, w)
    else:
        c.line(limb(hip, *p["lL"], L1, L2), col, w)
        if pierna: c.line(limb(hip, *p["lR"], L1, L2), col, w)
    c.line([hip, neck], col, w)
    hand_l = limb(sh, *p["aL"], A1, A2); hand_r = limb(sh, *p["aR"], A1, A2)
    c.line(hand_l, col, w); c.line(hand_r, col, w)
    if "muleta" in acc:
        hx, hy = hand_l[2]; c.line([(hx, hy - 10 * s), (hx + 8 * s, y)], "#8a5a2b", 9 * s); c.line([(hx - 18 * s, hy - 12 * s), (hx + 18 * s, hy - 12 * s)], "#8a5a2b", 9 * s)
    if "fusil" in acc:
        hx, hy = hand_r[2]; c.line([(hx, hy + 30 * s), (hx, hy - 140 * s)], "#3a2b1e", 9 * s)
    if "espada" in acc:
        hx, hy = hand_r[2]; c.line([(hx, hy), (hx + 40 * s, hy - 110 * s)], "#b9b9b9", 7 * s)
    if "telefono" in acc:
        hx, hy = hand_r[2]; c.rect(hx - 16 * s, hy - 30 * s, hx + 16 * s, hy + 22 * s, fill="#20242e", out="#9fb4ff", wd=3 * s, r=6 * s)
    # cabeza
    fill = "#0b0e1a" if col.lower() in ("#fff", "#ffffff", "#e8ecf5") else None
    hf = "#11141f" if col.lower() in ("#e8ecf5",) else None
    c.circ(head[0], head[1], hr, fill=hf or ("#f1e4c8" if col == "#2b2118" else hf), out=col, wd=w * .85)
    if "pelo" in acc: c.arc(head[0], head[1], hr * .92, 200, 340, col, w * .9)
    if "moño" in acc: c.circ(head[0] - mira * 10 * s, head[1] - hr - 10 * s, 18 * s, fill=col)
    ex = mira * 14 * s; ey = head[1] - 6 * s
    oj = ojo or col
    if cara == "miedo":
        for d in (-16, 16): c.circ(head[0] + d * s + ex, ey, 11 * s, fill="#fff", out=oj, wd=3 * s); c.circ(head[0] + d * s + ex, ey, 3.5 * s, fill="#000")
        c.ell(head[0] + ex, head[1] + 20 * s, 8 * s, 11 * s, out=oj, wd=4 * s)
    elif cara == "llora":
        for d in (-16, 16): c.line([(head[0] + d * s - 8 * s + ex, ey), (head[0] + d * s + 8 * s + ex, ey)], oj, 5 * s)
        c.arc(head[0] + ex, head[1] + 28 * s, 13 * s, 200, 340, oj, 5 * s)
        for d in (-18, 18): c.ell(head[0] + d * s + ex, ey + 22 * s, 5 * s, 9 * s, fill="#4aa3ff")
    else:
        for d in (-16, 16): c.circ(head[0] + d * s + ex, ey, 6 * s, fill=oj)
        if cara == "feliz": c.arc(head[0] + ex, head[1] + 6 * s, 20 * s, 20, 160, oj, 5 * s)
        elif cara == "triste": c.arc(head[0] + ex, head[1] + 32 * s, 15 * s, 210, 330, oj, 5 * s)
        elif cara == "grita": c.ell(head[0] + ex, head[1] + 20 * s, 11 * s, 14 * s, fill=oj)
        elif cara == "enojo":
            for d in (-1, 1): c.line([(head[0] + d * 26 * s + ex, ey - 18 * s), (head[0] + d * 8 * s + ex, ey - 10 * s)], oj, 5 * s)
            c.line([(head[0] - 12 * s + ex, head[1] + 22 * s), (head[0] + 12 * s + ex, head[1] + 22 * s)], oj, 5 * s)
        else: c.line([(head[0] - 10 * s + ex, head[1] + 20 * s), (head[0] + 10 * s + ex, head[1] + 20 * s)], oj, 5 * s)
    if "bigote" in acc:
        bx, by = head[0] + ex, head[1] + 10 * s
        c.poly([(bx, by), (bx - 30 * s, by + 6 * s), (bx - 36 * s, by - 4 * s), (bx - 4 * s, by - 6 * s), (bx + 4 * s, by - 6 * s), (bx + 36 * s, by - 4 * s), (bx + 30 * s, by + 6 * s)], fill=col)
    top = head[1] - hr
    if "bicornio" in acc:
        hc = acc_col(acc, "#1d2a55")
        c.poly([(head[0] - 70 * s, top + 12 * s), (head[0], top - 48 * s), (head[0] + 70 * s, top + 12 * s), (head[0], top - 2 * s)], fill=hc, out=col, wd=4 * s)
        c.circ(head[0], top - 14 * s, 9 * s, fill="#c8323a" if hc != "#c8323a" else "#fff")
    if "kepi" in acc:
        c.rect(head[0] - 34 * s, top - 40 * s, head[0] + 34 * s, top + 6 * s, fill=acc_col(acc, "#2e5c3a"), out=col, wd=4 * s, r=4 * s)
        c.line([(head[0] - 40 * s, top + 6 * s), (head[0] + 44 * s * (1 if mira >= 0 else -1), top + 10 * s)], col, 6 * s)
    if "chef" in acc:
        c.rect(head[0] - 34 * s, top - 30 * s, head[0] + 34 * s, top + 8 * s, fill="#fff", out=col, wd=4 * s)
        for d in (-26, 0, 26): c.circ(head[0] + d * s, top - 44 * s, 26 * s, fill="#fff", out=col, wd=4 * s)
        c.rect(head[0] - 30 * s, top - 34 * s, head[0] + 30 * s, top - 4 * s, fill="#fff")
    if "sombrero" in acc:
        c.ell(head[0], top + 4 * s, 90 * s, 18 * s, fill=acc_col(acc, "#c9a227"), out=col, wd=4 * s)
        c.ell(head[0], top - 18 * s, 38 * s, 30 * s, fill=acc_col(acc, "#c9a227"), out=col, wd=4 * s)
    return dict(head=head, hr=hr, hand_l=hand_l[2], hand_r=hand_r[2], hip=hip, neck=neck)

def acc_col(acc, d):
    for a in acc:
        if isinstance(a, str) and a.startswith("#"): return a
    return d

def burbuja(c, x, y, txt, sz=64, tail=(0, 0), fill="#fff", col="#111", font=FR, u=1.0):
    if u <= 0: return
    sc = pop(u); f = fnt(font, sz * sc)
    tw = ImageDraw.Draw(Image.new("RGB", (1, 1))).textbbox((0, 0), txt, font=f)
    w_, h_ = (tw[2] - tw[0]) / 2 + 34 * sc, (tw[3] - tw[1]) / 2 + 26 * sc
    if tail != (0, 0): c.poly([(x - 24, y + h_ - 6), (x + 24, y + h_ - 6), (x + tail[0], y + tail[1])], fill=fill, out=col, wd=5)
    c.rect(x - w_, y - h_, x + w_, y + h_, fill=fill, out=col, wd=5, r=28 * sc)
    if tail != (0, 0): c.poly([(x - 20, y + h_ - 8), (x + 20, y + h_ - 8), (x + tail[0] * .8, y + tail[1] * .8)], fill=fill)
    c.text(x, y, txt, sz * sc, col, font=font)

# ---------- post (a resolución final)
_POST = {}
def post_terror(im, f):
    if "v" not in _POST:
        yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2)
        v = np.clip(1.15 - d ** 2 * .9, .18, 1); _POST["v"] = Image.fromarray((np.dstack([v] * 3) * 255).astype(np.uint8))
        rg = np.random.default_rng(3); _POST["n"] = [Image.fromarray(rg.integers(0, 255, (H // 2, W // 2), dtype=np.uint8)).resize((W, H)).convert("RGB") for _ in range(6)]
    im = ImageChops.multiply(im, _POST["v"])
    im = Image.blend(im, _POST["n"][f % 6], .05)
    fl = 1 - .06 * (random.Random(f * 7).random() < .08)
    if fl < 1: im = im.point(lambda q: int(q * fl))
    return im

def post_papel(im, f):
    if "p" not in _POST:
        rg = np.random.default_rng(5); n = rg.normal(0, 1, (H // 8, W // 8)); n = Image.fromarray(np.uint8(np.clip(128 + n * 7, 0, 255))).resize((W, H), Image.BICUBIC)
        yy, xx = np.mgrid[0:H, 0:W]; d = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2); v = np.clip(1.08 - d * .55, .7, 1)
        _POST["p"] = (n.convert("RGB"), Image.fromarray((np.dstack([v * np.array([1, .97, .9])[i] for i in range(3)]) * 255).astype(np.uint8)))
    n, v = _POST["p"]; im = ImageChops.multiply(im, v); return ImageChops.overlay(im, n) if hasattr(ImageChops, "overlay") else Image.blend(im, n, .06)

# ---------- render
_JOB = {}
def _seg(i):
    ep, esc, post, T = _JOB["ep"], _JOB["esc"], _JOB["post"], _JOB["T"]
    out = R.parent / "build" / ep / f"f{i:02d}"; out.mkdir(parents=True, exist_ok=True)
    n = T[i]["n"]; words = T[i]["w"]
    for f in range(n):
        t = f / FPS
        im = esc[i](t, f / max(1, n - 1), n / FPS, words, f)
        if post: im = post(im, f + i * 1000)
        im.save(out / f"{f:04d}.jpg", quality=92)
    return i

def wt(words, palabra, d=0.0):
    for x, a in words:
        if palabra.lower() in x.lower(): return a
    return d

def render(ep, esc, post=None, solo=None):
    T = json.load(open(R.parent / "build" / ep / "tiempos.json")); assert len(T) == len(esc), (len(T), len(esc))
    idx = solo if solo is not None else range(len(T))
    with Pool(6, initializer=_init, initargs=(ep, esc, post, T)) as pl: list(pl.imap_unordered(_seg, idx))

def _init(ep, esc, post, T): _JOB.update(ep=ep, esc=esc, post=post, T=T)

def still(ep, esc, post=None, out=None):
    """una hoja con el cuadro de en medio de cada escena"""
    T = json.load(open(R.parent / "build" / ep / "tiempos.json")); ims = []
    for i, s in enumerate(T):
        for uu in (.15, .75):
            f = int((s["n"] - 1) * uu); im = esc[i](f / FPS, uu, s["n"] / FPS, s["w"], f)
            ims.append((post(im, f) if post else im).resize((270, 480)))
    cols = len(T); sh = Image.new("RGB", (270 * cols, 960))
    for k, im in enumerate(ims): sh.paste(im, ((k // 2) * 270, (k % 2) * 480))
    sh.save(out or f"/private/tmp/claude-501/s/882261306605/scratchpad/{ep}.jpg", quality=85)
