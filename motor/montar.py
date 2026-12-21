"""uso: montar.py epNN slug "GANCHO"  -> listos/slug.mp4 y -web.mp4"""
import sys, json, pathlib, subprocess, wave
FONT=__import__("os").environ.get("FONT","/System/Library/Fonts/SFNSRounded.ttf")
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import os
ep, slug = sys.argv[1:3]; KAI="kairos" in sys.argv; MUDO=os.environ.get("MUDO")=="1"; HOOK=os.environ.get("HOOK",""); GM=3 if MUDO else 1
R=pathlib.Path(__file__).parent.parent; W=R/"build"/ep; L=R/"listos"; SR=44100; FPS=30
T=json.load(open(W/"tiempos.json")); N=sum(x["n"] for x in T); D=N/FPS
# ---- audio: voz + música + efectos, todo sintetizado aquí (sin derechos de terceros)
A=np.zeros(int(D*SR)+SR)
def put(x,t,g=1):
    i=int(t*SR)
    if i>=len(A): return
    j=min(len(A),i+len(x)); A[i:j]+=x[:j-i]*g
def env(n,d): return np.exp(-np.arange(n)/SR/d)
def pluck(f,d=.35):
    n=int(.8*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*4*t)*np.exp(-t/.05))*env(n,d)*np.minimum(1,t/.003)
def sweep(f0,f1,d):
    t=np.arange(int(d*SR))/SR; f=f0*(f1/f0)**(t/d); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t/.01)*np.minimum(1,(d-t)/.05)
hz=lambda m:440*2**((m-69)/12)
MUS=os.environ.get("MUSICA","")
if MUS=="terror":
    q=np.arange(len(A))/SR; lfo=.6+.4*np.sin(2*np.pi*.13*q)
    A+=(np.sin(2*np.pi*41.2*q)+.6*np.sin(2*np.pi*41.9*q)+.35*np.sin(2*np.pi*61.7*q))*lfo*.05*np.minimum(1,q/2)
    A+=np.sin(2*np.pi*1661*q)*(.5+.5*np.sin(2*np.pi*5.5*q))*.004*np.minimum(1,q/D)
    tb=D*.3
    while tb<D-.4:
        put(pluck(52,.09),tb,.5); put(pluck(48,.09),tb+.22,.35); tb+=max(.55,1.0-(tb/D)*.5)
    T0=np.cumsum([0]+[x["n"]/FPS for x in T])
    for kk in filter(None,os.environ.get("STING","").split(",")):
        k,off=(kk.split("+")+["0"])[:2]; k=int(k); off=float(off)
        n=int(1.6*SR); qq=np.arange(n)/SR; e=np.exp(-qq/.5)*np.minimum(1,qq/.005)
        put((np.random.default_rng(k).normal(size=n)*.5+np.sin(2*np.pi*440*qq)+np.sin(2*np.pi*466*qq)+np.sin(2*np.pi*622*qq)+np.sin(2*np.pi*110*qq))*e,T0[k]+.12+off,.18)
elif not KAI:
    beat=60/116; chords=[(60,64,67),(57,60,64),(65,69,72),(67,71,74)]
    t=0; b=0
    while t<D-.5:
        c=chords[(b//4)%4]; put(pluck(hz(c[0]-24),.3),t,.06)
        for k,m in enumerate((c[0],c[2],c[1],c[2])[b%4:b%4+1]): put(pluck(hz(m+12),.18),t,.028); put(pluck(hz(c[1]+12),.15),t+beat/2,.02)
        b+=1; t+=beat
else:
    ch=[(57,60,64),(53,57,60),(60,64,67),(55,59,62)]; t=0; k=0
    while t<D:
        n=int(min(5,D-t+1)*SR); q=np.arange(n)/SR; e=np.minimum(1,q/1.2)*np.minimum(1,np.maximum(0,(n/SR-q))/1.2)
        for nn in (ch[k%4][0]-12,)+ch[k%4]: put(e*(np.sin(2*np.pi*hz(nn)*q)+.5*np.sin(2*np.pi*hz(nn)*1.004*q)),t,.022*GM)
        for z in range(4): put(pluck(hz(ch[k%4][z%3]+12),.6),t+z,.03*GM)
        t+=4; k+=1
t0=0; caps=[]; rng=np.random.default_rng(1)
for i,s in enumerate(T):
    w=wave.open(str(W/f"v{i:02d}.wav")); v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
    if not MUDO: put(v,t0,1)
    if i: put(rng.normal(size=int(.16*SR))*np.hanning(int(.16*SR)),t0-.08,.035)
    if MUDO: caps.append([s["t"],t0+.15])
    for x,a in ([] if MUDO else s["w"]):
        caps.append([x,t0+a])
        if "pum" in x.lower(): put(sweep(*((350,1300) if "crec" in s["t"] else (1100,180)),.35),t0+a+.1,.16); put(pluck(90,.12),t0+a,.35)
    t0+=s["n"]/FPS
A=A[:int(D*SR)]; A*=.95/max(1e-9,np.abs(A).max())
with wave.open(str(W/"mezcla.wav"),"wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((A*32767).astype(np.int16).tobytes())
# ---- subtítulos: una palabra a la vez
F=ImageFont.truetype(FONT,118)
try: F.set_variation_by_name("Black")
except Exception: F.set_variation_by_axes([900])
P=W/"pal"; P.mkdir(exist_ok=True); lst=[]; Image.new("RGBA",(1080,300)).save(P/"v.png")
KEY=set(filter(None,os.environ.get("KEYS","").split(",")))|({"gigante","david","goliat","dios","señor","jonás","pez","piedra","honda","mar","oró","nínive","mamá","hijo","amén","bendición","plato","seis","milagro","señor","abuela","virgen","milagros","corazón","latido","azul","nieto"} if KAI else {"mentira","encoges","pum","verdad","toda","cena","zancos","lata","astronauta","gato"})
def d(p,s): lst.append(f"file '{p}'\nduration {s:.4f}\n")
if caps[0][1]>0: d(P/"v.png",caps[0][1])
for k,(x,a) in enumerate(caps):
    e=caps[k+1][1] if k+1<len(caps) else D; im=Image.new("RGBA",(1080,300)); g=ImageDraw.Draw(im)
    if MUDO:
        import textwrap
        for sz in range(78,40,-4):
            F2=ImageFont.truetype(FONT,sz)
            try: F2.set_variation_by_name("Black")
            except Exception: F2.set_variation_by_axes([900])
            tx=textwrap.fill(x,int(22*78/sz)); bb=g.multiline_textbbox((540,150),tx,font=F2,anchor="mm",align="center",stroke_width=11,spacing=10)
            if bb[3]-bb[1]<=280 and bb[2]-bb[0]<=1040: break
        g.multiline_text((540,150),tx,font=F2,anchor="mm",align="center",fill="#FFFFFF",stroke_width=11,stroke_fill="#14101A",spacing=10); p=P/f"{k}.png"; im.save(p); d(p,e-a); continue
    x=x.strip(".,¡!¿?:").lower()
    g.text((540,150),x,font=F,anchor="mm",fill=("#FFC83D" if KAI else "#FF3B30") if x in KEY else "#FFFFFF",stroke_width=13,stroke_fill="#14101A"); p=P/f"{k}.png"; im.save(p); d(p,e-a)
lst.append(f"file '{P/'v.png'}'\n"); (W/"pal.txt").write_text("".join(lst))
fr=[]
for i,s in enumerate(T):
    fs=sorted((W/f"f{i:02d}").glob("*.jpg")); assert len(fs)==s["n"],(i,len(fs),s["n"]); fr+=fs
(W/"fr.txt").write_text("".join(f"file '{f}'\nduration {1/FPS:.6f}\n" for f in fr))
run=lambda c: subprocess.run(["ffmpeg","-y","-loglevel","error",*map(str,c)],check=True)
out=L/f"{slug}.mp4"; wm=R/"brand/final/marca-de-agua.png"
if KAI:
    av=Image.open(R/"brand/canales/kairos-avatar.png").convert("RGBA"); mk=Image.new("L",av.size,0); ImageDraw.Draw(mk).ellipse((0,0,*av.size),fill=255); av.putalpha(mk); wm=W/"wm.png"; av.save(wm)
hk=W/"hook.png"; im=Image.new("RGBA",(1080,1920)); g=ImageDraw.Draw(im); y=300
for i,l in enumerate([q for q in HOOK.split("|") if q]):
    s_=128 if i==0 else 84; f_=ImageFont.truetype(FONT,s_)
    try: f_.set_variation_by_name("Black")
    except Exception: f_.set_variation_by_axes([900])
    while g.textlength(l,font=f_)>990: s_-=6; f_=ImageFont.truetype(FONT,s_); f_.set_variation_by_axes([900])
    g.text((540,y),l,font=f_,anchor="mm",fill="#FFC83D" if i==0 else "#FFFFFF",stroke_width=14 if i==0 else 10,stroke_fill="#14101A"); y+=s_+34
im.save(hk)
run(["-r",FPS,"-f","concat","-safe","0","-i",W/"fr.txt","-f","concat","-safe","0","-i",W/"pal.txt","-i",wm,"-i",W/"mezcla.wav","-loop","1","-t",3.2,"-i",hk,"-filter_complex",
 f"[0:v]scale=1080:1920:flags=lanczos,setpts=N/{FPS}/TB,eq=saturation=1.08[b];[1:v]fps={FPS},format=rgba[c];[b][c]overlay=0:1180:eof_action=repeat[v];[2:v]scale=110:-1,format=rgba,colorchannelmixer=aa=.8[w];[v][w]overlay=W-w-50:70[v2];[4:v]fps={FPS},format=rgba,fade=t=out:st=2.7:d=0.5:alpha=1[h];[v2][h]overlay=0:0:eof_action=pass,format=yuv420p[o]",
 "-map","[o]","-map","3:a","-t",D,"-r",FPS,"-c:v","libx264","-crf","18","-preset","medium","-c:a","aac","-b:a","192k",out])
kb=int(9.4*8*1024/D)-112
for ps in (1,2): run(["-i",out,"-c:v","libx264","-preset","slow","-b:v",f"{kb}k","-pass",ps,"-passlogfile",W/"x",*(["-an","-f","mp4","/dev/null"] if ps==1 else ["-c:a","aac","-b:a","112k","-movflags","+faststart",L/f"{slug}-web.mp4"])])
print(out,D)
