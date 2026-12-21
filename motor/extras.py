import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klib import *
HT={'roblox':.78,'realista':.37}.get(ESTILO,.95)
BOCA={'roblox':(0,-.3,.2),'realista':(0,-.17,.08)}.get(ESTILO,(0,-.45,.2))
def calle(n,c='dia'): setup(n,c); town()
def aparece(o,f,k=1,dur=8):
    o.scale=(0,0,0); o.keyframe_insert("scale",frame=1); o.keyframe_insert("scale",frame=max(1,f))
    o.scale=(k*1.25,)*3; o.keyframe_insert("scale",frame=f+dur*2//3); o.scale=(k,)*3; o.keyframe_insert("scale",frame=f+dur)
def ocultar(o,f):
    for q in [o,*o.children_recursive]: q.hide_render=False; q.keyframe_insert("hide_render",frame=1); q.hide_render=True; q.keyframe_insert("hide_render",frame=f)
def mostrar(o,f):
    for q in [o,*o.children_recursive]: q.hide_render=True; q.keyframe_insert("hide_render",frame=1); q.hide_render=False; q.keyframe_insert("hide_render",frame=f)
def brazos_arriba(c,f0,f1,s=8):
    for f in range(f0,f1,s): c.pose(f,armL=(0,145,0),armR=(0,-145,0)); c.pose(f+s//2,armL=(0,120,0),armR=(0,-120,0))
def senala(c,f=1,lado=1):
    if lado>0: c.pose(f,armR=(-90,-10,0))
    else: c.pose(f,armL=(-90,10,0))
def risa(c,f0,f1):
    for f in range(f0,f1,6): c.pose(f,body=(R(10),0,0)); c.pose(f+3,body=(R(-3),0,0))
# --- palomitas azules de "visto"
def palomita(parent,loc,s=1):
    e=empty(loc,parent); e.scale=(s,)*3; m=mat('#2F9BFF',.3,3)
    o=tube([(-.16,0,.02),(-.04,0,-.12),(.2,0,.2)],.045,'#2F9BFF',e)
    o.data.materials.clear(); o.data.materials.append(m); return e
def visto(c,f=1,n=1,dz=0):
    out=[]
    for k in range(n):
        row,col=divmod(k,2); e=empty((0,0,HT+.25+row*.32+dz),c.head)
        p=palomita(e,(-.17+col*.34,-.05,0),1.0); aparece(e,f+k*5); out.append(e)
    return out
# --- sillón pegado
def sillon(c,col='#B5303A',f=None):
    e=empty((0,.42,0),c.body); box((1.5,.6,.35),(0,.2,-.3),col,.12,e); box((1.5,.3,1.2),(0,.4,.25),col,.14,e)
    for sx in(-1,1): box((.3,.7,.65),(sx*.78,.15,-.1),col,.12,e)
    if f: aparece(e,f)
    return e
def sillon_suelo(x,y,rot=0,col='#B5303A'):
    e=empty((x,y,0)); e.rotation_euler=(0,0,R(rot)); box((1.8,.9,.45),(0,0,.4),col,.14,e); box((1.8,.3,1.0),(0,.35,.9),col,.14,e)
    for sx in(-1,1): box((.3,.9,.75),(sx*.92,0,.55),col,.12,e)
    return e
# --- nube de deudas
def nube(parent,loc,n,lluvia_on=True,s=1,f=1,tormenta=False):
    e=empty(loc,parent); e.scale=(s,)*3; c='#4A4F5E' if tormenta else '#8C93A3'
    for p,r in (((0,0,0),.42),((.38,0,-.05),.32),((-.38,0,-.05),.34),((.15,.1,.2),.3),((-.18,-.05,.18),.28)): ball(r,p,c,e,rough=.9)
    if lluvia_on:
        random.seed(int(loc[0]*10)+7)
        for _ in range(int(14*s)+6):
            o=box((.02,.02,.22),(0,0,0),'#9CC8FF',0,e); x,y=random.uniform(-.55,.55),random.uniform(-.3,.3); ph=random.randint(0,11)
            for g in range(1-ph,n+14,12):
                o.location=(x,y,-.25); o.keyframe_insert("location",frame=g); o.location=(x,y,-2.6); o.keyframe_insert("location",frame=g+11)
            for fc in (o.animation_data.action.fcurves if hasattr(o.animation_data.action,'fcurves') else []):
                for kp in fc.keyframe_points: kp.interpolation='LINEAR'
    if f>1: aparece(e,f,s)
    if tormenta:
        l=luz((0,0,0),0,(.8,.85,1),.3); ob=[q for q in bpy.data.objects if q.data==l][0]; ob.parent=e; ob.location=(0,-.6,-.4)
        for g in range(10,n,37): l.energy=0; l.keyframe_insert("energy",frame=g); l.energy=900; l.keyframe_insert("energy",frame=g+2); l.energy=0; l.keyframe_insert("energy",frame=g+5)
    return e
# --- paraguas
def paraguas(c,col='#2E3F8F',abierto=True):
    if abierto:
        e=empty((.32,-.3,.9),c.root); tube([(0,0,0),(0,0,1.45)],.025,'#2A2230',e); cone(1.0,.05,.45,(-.25,.25,1.55),col,e,seg=12)
        tube([(0,0,0),(.06,0,-.12),(.12,0,-.04)],.025,'#2A2230',e); c.pose(1,armR=(-55,-25,0))
    else:
        e=empty((.55,-.15,0),c.root); tube([(0,0,0),(0,0,1.0),(-.08,0,1.12),(-.16,0,1.02)],.025,'#2A2230',e); cone(.11,.03,.75,(0,0,.6),col,e,seg=8)
    return e
# --- burbujas de grosería
def burbujas(x,y,z,f0,f1,k=10,sp=1.0,seed=1):
    random.seed(seed); m=mat('#D8F2FF',.05)
    for q in range(k):
        r=random.uniform(.08,.22)*sp; o=ball(r,(x,y,z),'#D8F2FF',rough=.05)
        g=f0+int(q*(f1-f0)/max(1,k)*.8); o.scale=(0,0,0); o.keyframe_insert("scale",frame=1); o.keyframe_insert("scale",frame=g)
        o.scale=(1,1,1); o.keyframe_insert("scale",frame=g+5); o.keyframe_insert("location",frame=g)
        o.location=(x+random.uniform(-.9,.9)*sp,y-random.uniform(.3,1.2)*sp,z+random.uniform(.6,2.2)*sp); o.keyframe_insert("location",frame=g+45)
def boca_burbujas(c,f0,f1,k=8,sp=.7,seed=1):
    bpy.context.view_layer.update(); w=c.head.matrix_world @ mathutils.Vector(BOCA)
    burbujas(w.x,w.y,w.z,f0,f1,k,sp,seed)
# --- velas y flores
def vela(x,y,z,f_apaga=None,e=60):
    cone(.07,.07,.35,(x,y,z+.17),'#FFF6DC'); fl=ball(.05,(x,y,z+.42),'#FFC050',sc=(.7,.7,1.6)); fl.data.materials[0]=mat('#FFC050',.5,12)
    l=luz((x,y-.15,z+.6),e,(1,.65,.3),.2)
    if f_apaga:
        l.keyframe_insert("energy",frame=f_apaga-1); l.energy=0; l.keyframe_insert("energy",frame=f_apaga); ocultar(fl,f_apaga)
    return fl
def flor(parent,loc,f,col='#F26FA0',s=1):
    e=empty(loc,parent)
    for q in range(5): a=q*1.2566; ball(.09,(.08*math.cos(a),-.02,.08*math.sin(a)),col,e,(1,.4,1))
    ball(.055,(0,-.05,0),'#F5C518',e); aparece(e,f,s); return e
def flores(c,f0,k=4,cols=('#F26FA0','#F5C518','#FFFFFF','#E8604A','#B07FE0'),dt=6,seed=2):
    random.seed(seed); out=[]
    spots=[(0,-.3,.35),(-.22,-.3,.15),(.22,-.3,.2),(0,-.28,-.05),(-.25,-.25,.42),(.25,-.25,.0),(.1,-.3,.5),(-.1,-.3,-.1)]
    for q in range(k):
        p=spots[q%len(spots)]; out.append(flor(c.body,p,f0+q*dt,cols[q%len(cols)],1.3))
    return out
def ventana(x,y,z,w=1.3,h=1.2,col='#2A3050'):
    box((w+.2,.15,h+.2),(x,y,z),'#7B4A2B',.03); box((w,.18,h),(x,y,z),col,.01); box((.06,.2,h),(x,y,z),'#7B4A2B',0); box((w,.2,.06),(x,y,z),'#7B4A2B',0)
import mathutils
