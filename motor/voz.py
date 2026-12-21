"""uso: voz.py epNN  -> build/epNN/voz_XX.wav + tiempos.json"""
import sys, json, asyncio, pathlib, subprocess, math, edge_tts
ep=sys.argv[1]; VZ=sys.argv[2] if len(sys.argv)>2 else "es-MX-JorgeNeural"; RT=sys.argv[3] if len(sys.argv)>3 else "+6%"; PT="+4Hz" if len(sys.argv)<3 else "+0Hz"; R=pathlib.Path(__file__).parent; W=R.parent/"build"/ep; W.mkdir(parents=True,exist_ok=True)
async def one(t, out):
    for k in range(6):
        try:
            w=[]; a=b""
            async for c in edge_tts.Communicate(t,VZ,rate=RT,pitch=PT,boundary="WordBoundary").stream():
                if c["type"]=="audio": a+=c["data"]
                else: w.append((c["text"],c["offset"]/1e7,(c["offset"]+c["duration"])/1e7))
            out.write_bytes(a); return w
        except Exception as e: print("reintento",k,type(e).__name__); await asyncio.sleep(6)
    sys.exit("sin voz")
T=[]
for i,t in enumerate(json.load(open(R/f"{ep}.json"))):
    mp3=W/f"v{i:02d}.mp3"; w=asyncio.run(one(t,mp3)); s0=max(0,w[0][1]-.05); n=math.ceil((w[-1][2]-s0+.22)*30); d=n/30
    subprocess.run(["ffmpeg","-y","-loglevel","error","-ss",f"{s0}","-i",mp3,"-af",f"apad","-t",f"{d}","-ar","44100","-ac","1",W/f"v{i:02d}.wav"],check=True)
    T.append(dict(n=n,w=[(x,a-s0) for x,a,b in w],t=t))
json.dump(T,open(W/"tiempos.json","w"),ensure_ascii=False); print(sum(x["n"] for x in T)/30,"s",sum(x["n"] for x in T),"cuadros")
