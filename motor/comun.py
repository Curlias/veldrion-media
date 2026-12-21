import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, random; from toon import *
W, MODE = sys.argv[-2], sys.argv[-1]
T = json.load(open(W+"/tiempos.json"))
def en(i,w): return next((max(2,int(t*30)) for x,t in T[i]["w"] if w in x.lower()), T[i]["n"]//2)
def vivos(l,n):
    for i,c in enumerate(l): c.idle(n,ph=i*1.7)
def correr(sc):
    segs=[int(x) for x in os.environ["SEGS"].split(",")] if os.environ.get("SEGS") else range(len(T))
    for i in segs:
        n=T[i]["n"]; sc(i,n); estilo_final(); s=bpy.context.scene
        if MODE=="still":
            s.render.resolution_percentage=35
            for k,f in (("a",int(n*.25)),("b",int(n*.9))): s.frame_set(f); s.render.filepath=f"{W}/st_{i:02d}{k}.png"; bpy.ops.render.render(write_still=True)
        else:
            d=f"{W}/f{i:02d}"; os.makedirs(d,exist_ok=True); s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=94; s.render.use_overwrite=False; s.render.filepath=d+"/"; bpy.ops.render.render(animation=True)
