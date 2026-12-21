"""uso: portada.py EP slug "LINEA 1|linea 2|linea 3" [toma]  -> agrega 0.3 s de portada al final y rehace -web.mp4"""
import sys, pathlib, subprocess, json
FONT=__import__("os").environ.get("FONT","/System/Library/Fonts/SFNSRounded.ttf")
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ep, slug, txt = sys.argv[1:4]; toma = int(sys.argv[4]) if len(sys.argv) > 4 else None
R = pathlib.Path(__file__).parent.parent; W = R/"build"/ep; L = R/"listos"
T = json.load(open(W/"tiempos.json")); toma = len(T)-2 if toma is None else toma
fs = sorted((W/f"f{toma:02d}").glob("*.jpg")); bg = Image.open(fs[len(fs)//2]).convert("RGB").resize((1080, 1920))
im = bg.copy(); sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); g = ImageDraw.Draw(sh)
for y in range(900):
    g.line([(0, y), (1080, y)], fill=(10, 6, 16, int(200*(1-y/900))))
im = Image.alpha_composite(im.convert("RGBA"), sh); g = ImageDraw.Draw(im)
def font(s):
    f = ImageFont.truetype(FONT, s)
    try: f.set_variation_by_name("Black")
    except Exception: f.set_variation_by_axes([900])
    return f
y = 230
for i, l in enumerate(txt.split("|")):
    s = 150 if i == 0 else 92; f = font(s)
    while g.textlength(l, font=f) > 980: s -= 6; f = font(s)
    g.text((540, y), l, font=f, anchor="mm", fill="#FFC83D" if i == 0 else "#FFFFFF", stroke_width=14 if i == 0 else 10, stroke_fill="#14101A")
    y += s + 40
im.convert("RGB").save(W/"portada.png")
run = lambda c: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *map(str, c)], check=True)
src = L/f"{slug}.mp4"; out = W/"conportada.mp4"
D = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]))
run(["-i", src, "-loop", "1", "-t", "0.3", "-r", "30", "-i", W/"portada.png", "-f", "lavfi", "-t", "0.3", "-i", "anullsrc=r=44100:cl=stereo",
     "-filter_complex", "[1:v]format=yuv420p,setsar=1[p];[0:v]setsar=1[a];[a][0:a][p][2:a]concat=n=2:v=1:a=1[v][o]",
     "-map", "[v]", "-map", "[o]", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", out])
D += .3; kb = int(9.4*8*1024/D)-112
for ps in (1, 2): run(["-i", out, "-c:v", "libx264", "-preset", "slow", "-b:v", f"{kb}k", "-pass", ps, "-passlogfile", W/"xp", *(["-an", "-f", "mp4", "/dev/null"] if ps == 1 else ["-c:a", "aac", "-b:a", "112k", "-movflags", "+faststart", L/f"{slug}-web.mp4"])])
print(L/f"{slug}-web.mp4", D)
