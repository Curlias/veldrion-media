"""uso: voz.py epNN  -> build/epNN/voz_XX.wav + tiempos.json"""
import sys, json, asyncio, pathlib, subprocess, math, os, base64, urllib.request, edge_tts
ep=sys.argv[1]; VZ=sys.argv[2] if len(sys.argv)>2 else "es-MX-JorgeNeural"; RT=sys.argv[3] if len(sys.argv)>3 else "+6%"; PT="+4Hz" if len(sys.argv)<3 else "+0Hz"; R=pathlib.Path(__file__).parent; W=R.parent/"build"/ep; W.mkdir(parents=True,exist_ok=True)
EK=os.environ.get("ELEVENLABS_API_KEY","").strip()
EV={"es-MX-JorgeNeural":"ojGau167OE7nUATM1xDa","es-MX-DaliaNeural":"iBGVhgcEZS6A5gTOjqSJ"}.get(VZ)
RESERVA=int(os.environ.get("ELEVEN_RESERVA","30000"))
def xi(url,body=None):
    r=urllib.request.Request("https://api.elevenlabs.io"+url,data=json.dumps(body).encode() if body else None,headers={"xi-api-key":EK,"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r,timeout=90))
def eleven_ok(chars):
    if not (EK and EV): return False
    try:
        s=xi("/v1/user/subscription"); libre=s["character_limit"]-s["character_count"]
        print("elevenlabs libre",libre,"necesita",chars); return libre-chars>RESERVA
    except Exception as e: print("elevenlabs no disponible",e); return False
def eleven(t,out):
    d=xi(f"/v1/text-to-speech/{EV}/with-timestamps?output_format=mp3_44100_128",dict(text=t,model_id=os.environ.get("ELEVEN_MODEL","eleven_multilingual_v2"),
        voice_settings=dict(stability=.45,similarity_boost=.8,style=.25,speed=1.05 if "Jorge" in VZ else 1.0)))
    out.write_bytes(base64.b64decode(d["audio_base64"])); a=d["alignment"]
    w=[]; cur=""; st=en=0
    for c,s0,s1 in zip(a["characters"],a["character_start_times_seconds"],a["character_end_times_seconds"]):
        if c.isspace():
            if cur: w.append((cur,st,en)); cur=""
            continue
        if not cur: st=s0
        cur+=c; en=s1
    if cur: w.append((cur,st,en))
    w=[(x.strip(".,;:!?¡¿…\"“”«»()—-"),a,b) for x,a,b in w]
    return [x for x in w if x[0]]
USE_EL=None
async def one(t, out):
    if USE_EL:
        for k in range(3):
            try: return eleven(t,out)
            except Exception as e: print("elevenlabs reintento",k,e)

    for k in range(6):
        try:
            w=[]; a=b""
            async for c in edge_tts.Communicate(t,VZ,rate=RT,pitch=PT,boundary="WordBoundary").stream():
                if c["type"]=="audio": a+=c["data"]
                else: w.append((c["text"],c["offset"]/1e7,(c["offset"]+c["duration"])/1e7))
            out.write_bytes(a); return w
        except Exception as e: print("reintento",k,type(e).__name__); await asyncio.sleep(6)
    sys.exit("sin voz")
FR=[x["texto"] if isinstance(x,dict) else x for x in json.load(open(R/f"{ep}.json"))]; USE_EL=eleven_ok(sum(len(t) for t in FR)); print("voz:", "elevenlabs" if USE_EL else "edge-tts")
T=[]
for i,t in enumerate(FR):
    mp3=W/f"v{i:02d}.mp3"; w=asyncio.run(one(t,mp3)); s0=max(0,w[0][1]-.05); n=math.ceil((w[-1][2]-s0+.22)*30); d=n/30
    subprocess.run(["ffmpeg","-y","-loglevel","error","-ss",f"{s0}","-i",mp3,"-af",f"apad","-t",f"{d}","-ar","44100","-ac","1",W/f"v{i:02d}.wav"],check=True)
    T.append(dict(n=n,w=[(x,a-s0) for x,a,b in w],t=t))
json.dump(T,open(W/"tiempos.json","w"),ensure_ascii=False); print(sum(x["n"] for x in T)/30,"s",sum(x["n"] for x in T),"cuadros")
