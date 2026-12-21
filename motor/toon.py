"""Motor 3D de PausPlay: pueblo + personajes propios."""
import bpy, bmesh, math, random
from mathutils import Vector
R = math.radians
_M = {}

def lin(h):
    h = h.lstrip('#'); v = [int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4 for c in v)
def mat(hexa, rough=.45, emit=0):
    k = (hexa, rough, emit)
    if k in _M: return _M[k]
    m = bpy.data.materials.new(hexa); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*lin(hexa),1); b.inputs["Roughness"].default_value = rough
    if emit: b.inputs["Emission Color"].default_value = (*lin(hexa),1); b.inputs["Emission Strength"].default_value = emit
    _M[k] = m; return m
def _obj(bm, name, loc, ma, parent, rot):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.shade_smooth(); me.materials.append(ma)
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot; o.parent = parent; return o
def box(size, loc, c, bev=.05, parent=None, rot=(0,0,0), taper=1, rough=.45):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts:
        t = taper if v.co.z > 0 else 1
        v.co = Vector((v.co.x*size[0]*t, v.co.y*size[1]*t, v.co.z*size[2]))
    if bev: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=min(bev, min(size)*.49), segments=4, profile=.5, affect='EDGES')
    return _obj(bm, "box", loc, mat(c, rough), parent, rot)
def ball(r, loc, c, parent=None, sc=(1,1,1), rough=.45, seg=24):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg//2, radius=r)
    o = _obj(bm, "ball", loc, mat(c, rough), parent, (0,0,0)); o.scale = sc; return o
def cone(r1, r2, h, loc, c, parent=None, rot=(0,0,0), seg=24):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r1, radius2=r2, depth=h)
    o = _obj(bm, "cone", loc, mat(c), parent, rot); o.data.shade_flat() if seg < 10 else None; return o
def empty(loc=(0,0,0), parent=None):
    o = bpy.data.objects.new("e", None); bpy.context.scene.collection.objects.link(o); o.location = loc; o.parent = parent; return o
def tube(pts, r, c, parent):
    cu = bpy.data.curves.new("t",'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=3; cu.use_fill_caps=True
    s = cu.splines.new('POLY'); s.points.add(len(pts)-1)
    for p,q in zip(s.points, pts): p.co=(*q,1)
    cu.materials.append(mat(c)); o = bpy.data.objects.new("t",cu); bpy.context.scene.collection.objects.link(o); o.parent=parent; return o

class Char:
    """Figura de juguete de ~1.8 m; mira hacia -Y."""
    def __init__(s, loc=(0,0,0), rot=0, skin='#F2B98F', shirt='#E5202A', pants='#2B3A67', hair='#4A2A18', style='fleco', face='feliz', scale=1, glasses=False):
        s.root = empty(loc); s.root.rotation_euler = (0,0,R(rot)); s.root.scale = (scale,)*3
        s.body = empty((0,0,.55), s.root)
        # torso en gota (pill), sin bloques
        ball(.34, (0,0,.22), shirt, s.body, (1,.8,1.15)); ball(.35, (0,0,.02), pants, s.body, (.94,.76,.6))
        s.legs = []; s.arms = []
        for sx in (-1,1):
            h = empty((sx*.16,0,-.02), s.body); box((.21,.22,.5), (0,0,-.22), pants, .1, h)
            ball(.16, (0,-.07,-.46), '#FFFFFF', h, (.85,1.25,.55)); s.legs.append(h)
            a = empty((sx*.3,0,.42), s.body); a.rotation_euler = (0,R(-sx*14),0)
            box((.17,.19,.42), (0,0,-.17), shirt, .085, a); ball(.115, (0,-.01,-.42), skin, a); s.arms.append(a)
        s.head = empty((0,0,.58), s.body); H = s.head
        ball(.46, (0,0,.4), skin, H, (1.02,.92,.95), seg=40)
        for sx in (-1,1): ball(.1, (sx*.46,.02,.36), skin, H, (.6,.8,1))
        ball(.055, (0,-.435,.32), skin, H)
        # pelo
        hb = ball(.49, (0,.055,.47), hair, H, (1.04,.95,.95), seg=40)
        if style == 'fleco':
            for i,x in enumerate((-.3,-.1,.1,.3)): ball(.17, (x,-.3,.72-abs(x)*.25), hair, H, (.9,.65,.75))
            ball(.12,(.1,-.05,.92),hair,H,(.9,.8,.8))
        elif style == 'largo':
            for sx in (-1,1):
                ball(.2,(sx*.4,.12,.15),hair,H,(.75,1,2)); ball(.2,(sx*.17,-.28,.74),hair,H,(1.1,.6,.6))
            ball(.4,(0,.28,.1),hair,H,(1.05,.6,1.2))
        elif style == 'chongo':
            ball(.2,(0,.1,1.02),hair,H)
            for sx in (-1,1): ball(.2,(sx*.19,-.27,.74),hair,H,(1.1,.6,.55))
        elif style == 'gorra':
            hb.data.materials[0] = mat(hair); ball(.49,(0,.06,.62),'#E5202A',H,(1.04,.97,.8)); box((.52,.4,.05),(0,-.5,.74),'#B50F18',.025,H,(R(-6),0,0))
        s.face(face)
        if glasses:
            for sx in (-1,1):
                tube([(sx*.17+.125*math.cos(t*.4),-.47,.43+.125*math.sin(t*.4)) for t in range(17)], .014, '#22222A', H)
            tube([(-.05,-.48,.43),(.05,-.48,.43)], .014, '#22222A', H)
    def face(s, f, f0=None, f1=None):
        """Cara f; con f0/f1 solo visible entre esos cuadros."""
        old = set(s.head.children); s._face(f); new = [o for o in s.head.children if o not in old]
        s.faces = getattr(s,'faces',[])
        if f0: 
            for o in s.faces[-1]:
                o.hide_render=False; o.keyframe_insert("hide_render",frame=1); o.hide_render=True; o.keyframe_insert("hide_render",frame=f0)
            for o in new:
                o.hide_render=True; o.keyframe_insert("hide_render",frame=1); o.hide_render=False; o.keyframe_insert("hide_render",frame=f0)
        s.faces.append(new)
    def _face(s, f):
        H = s.head
        wide = f in ('susto','llanto')
        for sx in (-1,1):
            x = sx*.17
            ball(.1, (x,-.385,.43), '#FFFFFF', H, (.95,.5,1.25 if wide else 1.1))
            ball(.06, (x*.95,-.428,.425), '#1B1420', H, (.95,.5,1.2)); ball(.02, (x*.95+.02,-.458,.455), '#FFFFFF', H)
            t = {'feliz':0,'susto':.05,'triste':.06,'llanto':.07,'malo':-.06,'nervioso':.03}[f]
            tube([(sx*.09,-.43,.6+t),(sx*.17,-.425,.61),(sx*.26,-.385,.6-t)], .024, '#2A1810', H)
            ball(.07,(sx*.29,-.335,.28),'#F08A7A',H,(1,.35,.6))
            if f=='llanto': tube([(x,-.425,.32),(x*1.15,-.43,.2),(x*1.2,-.4,.08)], .04, '#5BC4FF', H)
        if f == 'feliz':
            ball(.12,(0,-.405,.2),'#7A1020',H,(1.15,.35,.62)); ball(.1,(0,-.43,.235),'#FFFFFF',H,(1.1,.25,.28))
        elif f == 'malo':
            tube([(-.12,-.43,.18),(0,-.44,.16),(.14,-.425,.24)], .02, '#5A1018', H)
        elif f == 'nervioso':
            tube([(-.12,-.43,.18),(-.06,-.44,.21),(0,-.445,.18),(.06,-.44,.21),(.12,-.43,.18)], .02, '#5A1018', H)
        elif f == 'susto': ball(.1,(0,-.405,.17),'#7A1020',H,(.85,.4,1.15))
        else: tube([(-.11,-.425,.14),(0,-.44,.2),(.11,-.425,.14)], .022, '#5A1018', H)
    # --- poses/animación
    def pose(s, f, armL=None, armR=None, head=None, body=None):
        for o, v in ((s.arms[0],armL),(s.arms[1],armR),(s.head,head),(s.body,body)):
            if v is not None: o.rotation_euler = tuple(R(a) for a in v); o.keyframe_insert("rotation_euler", frame=f)
    def idle(s, n, amp=.02, ph=0):
        for f in range(1, n+1, 6):
            k = math.sin(f*.21+ph); s.head.rotation_euler = (R(2*k),0,R(5*math.sin(f*.09+ph))); s.head.keyframe_insert("rotation_euler", frame=f)
            s.body.location.z = getattr(s,'bz',.55)+amp*k*.5; s.body.keyframe_insert("location", frame=f)
    def walk(s, n, a, b):
        s.root.location = a; s.root.keyframe_insert("location", frame=1); s.root.location = b; s.root.keyframe_insert("location", frame=n)
        for f in range(1, n+1, 3):
            k = math.sin(f*.5)
            for i in (0,1):
                sg = 1 if i else -1
                s.legs[i].rotation_euler = (R(38*k*sg),0,0); s.legs[i].keyframe_insert("rotation_euler", frame=f)
                s.arms[i].rotation_euler = (R(-34*k*sg),R(-sg*14),0); s.arms[i].keyframe_insert("rotation_euler", frame=f)
            s.body.location.z = getattr(s,'bz',.55)+.05*abs(k); s.body.keyframe_insert("location", frame=f)
    def size(s, f0, k0, k1, dur=12):
        for f,k in ((f0,k0),(f0+dur//2,k1*.8),(f0+dur*3//4,k1*1.12),(f0+dur,k1)):
            s.root.scale=(k,)*3; s.root.keyframe_insert("scale", frame=f)

def house(x, y, rot, wall, roof, s=1):
    e = empty((x,y,0)); e.rotation_euler=(0,0,R(rot)); e.scale=(s,)*3
    box((3.2,3,2.6),(0,0,1.3),wall,.12,e,rough=.8); box((3.5,3.3,.25),(0,0,.1),'#8C8A94',.06,e)
    bm = bmesh.new(); a,c,h = 2.0,1.85,1.5
    vs=[bm.verts.new(p) for p in ((-a,-c,0),(a,-c,0),(a,c,0),(-a,c,0),(0,-c,h),(0,c,h))]
    for q in ((0,1,4),(2,3,5),(1,2,5,4),(3,0,4,5),(3,2,1,0)): bm.faces.new([vs[i] for i in q])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.1, segments=3, affect='EDGES')
    _obj(bm,"roof",(0,0,2.5),mat(roof,.7),e,(0,0,0))
    box((.8,.12,1.5),(0,-1.5,.85),'#7B4A2B',.08,e); ball(.06,(.27,-1.58,.85),'#FFD24A',e)
    for sx in (-1,1):
        box((.75,.1,.75),(sx*1.05,-1.5,1.45),'#FFFFFF',.06,e); box((.58,.12,.58),(sx*1.05,-1.51,1.45),'#7FC8F0',.04,e,rough=.15)
    box((.45,.45,.9),(.9,.6,3.6),'#A8503C',.05,e)
def tree(x, y, s=1, c='#3FA34D'):
    e = empty((x,y,0)); e.scale=(s,)*3; cone(.18,.13,1.3,(0,0,.65),'#7B4A2B',e)
    for p,r in (((0,0,1.9),.85),((.5,.1,1.6),.55),((-.45,-.1,1.65),.58),((.05,0,2.5),.55)): ball(r,p,c,e,rough=.8)
def lamp(x, y):
    cone(.06,.05,2.8,(x,y,1.4),'#2E2E3A'); ball(.2,(x,y,2.9),'#FFF2C4')
def town():
    G = bpy.data.objects
    box((160,160,.2),(0,0,-.13),'#7CCB5A',0,rough=.95); box((5,160,.06),(0,0,-.02),'#4B4F5C',0,rough=.9)
    for sx in (-1,1): box((1.6,160,.16),(sx*3.3,0,.04),'#D9D3C7',.04,rough=.9)
    for y in range(-40,60,4): box((.18,1.8,.02),(0,y,.02),'#FFE27A',0)
    cols=[('#F6C667','#C8443A'),('#8FD3E8','#3B5B92'),('#F29CB0','#7A4E9B'),('#B8E0A0','#2F7A66'),('#F3E3C3','#C8643A'),('#C7B5EE','#4A4F9B')]
    random.seed(3)
    for i,y in enumerate(range(-24,60,6)):
        for sx in (-1,1):
            w,r=cols[(i*2+(sx>0)*3)%6]; house(sx*7.2,y,-90*sx if False else (90 if sx>0 else -90),w,r)
            tree(sx*4.9,y+3,random.uniform(.6,.85),random.choice(('#3FA34D','#57B84F','#2F8F5B')))
            if i%2: lamp(sx*2.7,y+1.5)
    for i in range(26):
        a=i/26*6.283; d=random.uniform(70,78); ball(random.uniform(12,20),(d*math.cos(a),d*math.sin(a),-2),random.choice(('#6FBF73','#5AA877','#86CB7A')),rough=1)

def vestir(c, tunica, cinto='#7B4A2B', barba=None, manto=None):
    for o in c.root.children_recursive:
        if o.type=='MESH' and o.data.materials and o.data.materials[0].name.split('.')[0] in ('#E5202A','#2B3A67'): o.data.materials[0]=mat(tunica)
    cone(.43,.25,.95,(0,0,-.03),tunica,c.body,seg=40); cone(.365,.35,.09,(0,0,.1),cinto,c.body,seg=40)
    for a in c.arms: cone(.13,.1,.36,(0,0,-.16),tunica,a)
    if barba:
        ball(.3,(0,-.17,.07),barba,c.head,(1.05,.72,.8)); ball(.16,(0,-.3,-.1),barba,c.head,(1,.7,1.2))
        tube([(-.16,-.43,.25),(0,-.455,.29),(.16,-.43,.25)],.035,barba,c.head)
    if manto:
        ball(.52,(0,.1,.5),manto,c.head,(1.04,.92,.95),seg=40); ball(.4,(0,.3,.1),manto,c.head,(1.1,.5,1.3)); cone(.5,.47,.08,(0,.03,.74),cinto,c.head,seg=40)
    return c
def roca(x,y,s=1,c='#B59B7A',z=0):
    o=ball(s,(x,y,z),c,None,(1,.85,.7),rough=.95,seg=10); o.data.shade_flat(); return o
def desierto():
    box((200,200,.2),(0,0,-.1),'#E3C28A',0,rough=1); random.seed(5)
    for i in range(22):
        a=i/22*6.283; d=random.uniform(55,70); ball(random.uniform(12,22),(d*math.cos(a),d*math.sin(a),-4),random.choice(('#D2A86C','#C4935A','#DDB67E')),rough=1)
    for _ in range(60):
        x=random.choice((-1,1))*random.uniform(5,30); roca(x,random.uniform(-12,40),random.uniform(.2,.8))
    for _ in range(40):
        x=random.choice((-1,1))*random.uniform(4,20); e=empty((x,random.uniform(-10,35),0)); k=random.uniform(.4,.8)
        for q in range(5): cone(.05*k,.01,.7*k,(.1*math.cos(q*1.3),.1*math.sin(q*1.3),.3*k),'#7F9A4A',e,(R(25*math.sin(q)),R(25*math.cos(q)),0))
def tienda(x,y,c):
    cone(1.9,.05,2.3,(x,y,1.15),c,seg=6); cone(.5,.02,1.2,(x,y-1.35,.6),'#3A2A20',seg=3)
def palmera(x,y,s=1):
    e=empty((x,y,0)); e.scale=(s,)*3; cone(.16,.1,3,(0,0,1.5),'#8A5F3A',e)
    for q in range(7):
        h=empty((0,0,3),e); h.rotation_euler=(0,R(28),q*.9); ball(.75,(.7,0,0),'#3F9A4D',h,(1,.28,.07))
def mar(c='#2E86C8', amp=.25, n=100, vel=1.5):
    from mathutils import noise
    bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=170,y_segments=170,size=45)
    for v in bm.verts: v.co.z=amp*(noise.noise(Vector((v.co.x*.35,v.co.y*.35,1)))*1.6+.6*noise.noise(Vector((v.co.x*.9,v.co.y*.9,7))))
    o=_obj(bm,"mar",(0,0,0),mat(c,.25),None,(0,0,0)); o.keyframe_insert("location",frame=1); o.location=(vel*n/30*.6,vel*n/30,0); o.keyframe_insert("location",frame=n); return o
def barco(x=0,y=0):
    e=empty((x,y,0)); ball(1,(0,0,.35),'#8A5528',e,(2.6,1.15,.75),rough=.8); ball(1,(0,0,.82),'#C28A52',e,(2.4,1,.12),rough=.8)
    for sx in (-1,1): cone(.12,.05,1.1,(sx*2.45,0,1.1),'#6B4020',e,(0,R(sx*18),0))
    cone(.09,.07,4.2,(0,.35,2.8),'#6B4020',e); box((2.6,.06,2),(0,.3,3.4),'#F3E6CC',.03,e); box((.22,.08,2),(0,.28,3.4),'#C8443A',0,e); return e
def mecer(e,n,a=6,z=.2,w=.1):
    z0=e.location.z
    for f in range(1,n+1,4):
        e.rotation_euler=(R(a*.6*math.sin(f*w*1.3)),R(a*math.sin(f*w)),e.rotation_euler.z); e.location.z=z0+z*math.sin(f*w*.9); e.keyframe_insert("rotation_euler",frame=f); e.keyframe_insert("location",index=2,frame=f)
def lluvia(n,k=160,cy=-4):
    random.seed(9)
    for _ in range(k):
        o=box((.015,.015,.5),(0,0,0),'#C8D8F0',0); x,y=random.uniform(-5,5),cy+random.uniform(-4,6); ph=random.randint(0,17)
        for f in range(1-ph,n+18,18):
            for g,z in ((f,9),(f+17,-1)): o.location=(x-(9-z)*.12,y,z); o.keyframe_insert("location",frame=g)
def pez():
    e=empty(); C='#3C6FB0'; ball(1.5,(0,0,0),C,e,(1,1.75,.95),seg=40); ball(1.45,(0,-.15,-.22),'#CFE0F2',e,(.93,1.7,.82),seg=40)
    ball(1.0,(0,-1.75,-.2),'#4A1020',e,(1.0,.9,.6)); ball(1.12,(0,-1.7,.42),C,e,(1.02,.95,.5)); ball(1.1,(0,-1.7,-.75),'#CFE0F2',e,(1.0,.95,.35))
    for sx in (-1,1):
        ball(.22,(sx*1.0,-1.75,.75),'#FFFFFF',e); ball(.12,(sx*1.08,-1.9,.78),'#111118',e); ball(.7,(sx*1.5,-.2,-.5),C,e,(1,.5,.12))
        t=empty((0,2.7,.2),e); t.rotation_euler=(0,0,R(sx*35)); ball(.8,(sx*.35,.5,0),C,t,(.5,1,.14))
    return e
def setup(n, sky='dia', res=100, samples=16):
    _M.clear(); bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
    s.render.engine='BLENDER_EEVEE'; s.render.resolution_x,s.render.resolution_y=1080,1920; s.render.resolution_percentage=res
    s.render.fps=30; s.frame_start,s.frame_end=1,n; s.eevee.taa_render_samples=samples; s.view_settings.view_transform='Standard'
    P={'tormenta':('#8796B8',.55,(.75,.82,1),1.5,(45,0,-30)),'dia':('#A9DBFF',.62,(1,.93,.8),3.2,(50,0,35)),'tarde':('#FFB27A',.7,(1,.62,.35),3.4,(68,0,50)),'noche':('#2A2E6E',.8,(.55,.62,1),1.4,(45,0,-30)),'int':('#FFF3E0',.65,(1,.92,.8),2.2,(40,0,25))}[sky]
    w=bpy.data.worlds.new("w"); s.world=w; w.use_nodes=True; bg=w.node_tree.nodes["Background"]; bg.inputs[0].default_value=(*lin(P[0]),1); bg.inputs[1].default_value=P[1]
    nt=w.node_tree; b2=nt.nodes.new("ShaderNodeBackground"); b2.inputs[0].default_value=(*lin({'tormenta':'#3F4C6B','dia':'#5CC3FF','tarde':'#FFAE73','noche':'#2A2E6E','int':'#FFF3E0'}[sky]),1); b2.inputs[1].default_value=1; b2.name='cielo'
    lp=nt.nodes.new("ShaderNodeLightPath"); mx=nt.nodes.new("ShaderNodeMixShader"); nt.links.new(lp.outputs["Is Camera Ray"],mx.inputs[0]); nt.links.new(bg.outputs[0],mx.inputs[1]); nt.links.new(b2.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],nt.nodes["World Output"].inputs[0])
    l=bpy.data.lights.new("s",'SUN'); l.energy=P[3]; l.color=P[2]; l.angle=R(3); o=bpy.data.objects.new("s",l); o.rotation_euler=tuple(R(a) for a in P[4]); s.collection.objects.link(o)
    l=bpy.data.lights.new("f",'SUN'); l.energy=.9; l.color=(1,.95,.9); l.use_shadow=False; o=bpy.data.objects.new("f",l); o.rotation_euler=(R(75),0,R(-20)); s.collection.objects.link(o)
    return s
def room(wall='#F7D9B0', floor='#C98B5E'):
    box((14,12,.2),(0,0,-.1),floor,0,rough=.8); box((14,.2,7),(0,3,3.5),wall,0,rough=.9); box((14,.1,.35),(0,2.87,.17),'#FFFFFF',.03)
def camera(keys, lens=35):
    """keys: [(frame, pos, objetivo)]"""
    s=bpy.context.scene; c=bpy.data.cameras.new("c"); c.lens=lens; o=bpy.data.objects.new("c",c); s.collection.objects.link(o); s.camera=o
    if ESTILO=='realista': c.lens=lens*1.35
    t=empty(); k=o.constraints.new('TRACK_TO'); k.target=t; k.track_axis='TRACK_NEGATIVE_Z'; k.up_axis='UP_Y'
    for f,p,q in keys:
        o.location=p; o.keyframe_insert("location",frame=f); t.location=q; t.keyframe_insert("location",frame=f)


# ================= ESTILOS (env ESTILO: toon | roblox | realista | plastilina) =================
import os
ESTILO = os.environ.get("ESTILO", "toon")
_ToonChar = Char

class RobloxChar(_ToonChar):
    def __init__(s, loc=(0,0,0), rot=0, skin='#F2B98F', shirt='#E5202A', pants='#2B3A67', hair='#4A2A18', style='fleco', face='feliz', scale=1, glasses=False):
        s.root = empty(loc); s.root.rotation_euler = (0,0,R(rot)); s.root.scale = (scale,)*3
        s.bz = .6; s.body = empty((0,0,.6), s.root)
        box((.86,.44,.82),(0,0,.41),shirt,.03,s.body); s.legs=[]; s.arms=[]
        for sx in (-1,1):
            h = empty((sx*.215,0,.02), s.body); box((.42,.44,.62),(0,0,-.3),pants,.03,h); s.legs.append(h)
            a = empty((sx*.64,0,.74), s.body); box((.4,.44,.5),(0,0,-.17),shirt,.03,a); box((.4,.44,.3),(0,0,-.55),skin,.03,a); s.arms.append(a)
        s.head = empty((0,0,.84), s.body); H = s.head
        cone(.27,.27,.5,(0,0,.27),skin,H,seg=32); ball(.27,(0,0,.52),skin,H,(1,1,.25),seg=32); ball(.27,(0,0,.02),skin,H,(1,1,.2),seg=32)
        if style != 'calvo':
            box((.6,.6,.2),(0,.03,.6),hair,.05,H)
            if style == 'fleco': box((.6,.12,.16),(0,-.25,.47),hair,.03,H)
            elif style == 'largo':
                box((.62,.2,.7),(0,.22,.25),hair,.05,H)
                for sx in (-1,1): box((.1,.4,.5),(sx*.3,.05,.3),hair,.03,H)
            elif style == 'chongo': box((.26,.26,.22),(0,.08,.8),hair,.05,H)
            elif style == 'gorra':
                box((.6,.6,.22),(0,.03,.62),'#E5202A',.05,H); box((.56,.3,.05),(0,-.38,.55),'#B50F18',.02,H)
        s.face(face)
        if glasses:
            for sx in (-1,1): box((.16,.02,.1),(sx*.11,-.28,.33),'#111111',.01,H)
    def _face(s, f):
        H = s.head; wide = f in ('susto','llanto'); K='#151515'
        for sx in (-1,1):
            x = sx*.1
            ball(.04,(x,-.27,.33),K,H,(1,.25,1.7 if wide else 1.35))
            if f in ('malo','triste','llanto','nervioso'):
                t = {'malo':-.04,'triste':.04,'llanto':.05,'nervioso':.02}[f]
                box((.12,.02,.025),(x,-.272,.43),K,.005,H,(0,R(sx*(-25 if t<0 else 20)),0))
            if f=='llanto': box((.03,.02,.12),(x,-.272,.22),'#5BC4FF',.01,H)
        if f=='feliz': tube([(-.11,-.272,.2),(-.05,-.276,.15),(.05,-.276,.15),(.11,-.272,.2)],.016,K,H)
        elif f=='susto': ball(.06,(0,-.27,.15),K,H,(1,.25,1.25))
        elif f=='malo': box((.14,.02,.02),(0,-.272,.16),K,.005,H)
        elif f=='nervioso': tube([(-.1,-.272,.16),(-.05,-.276,.19),(0,-.276,.16),(.05,-.276,.19),(.1,-.272,.16)],.012,K,H)
        else: tube([(-.1,-.272,.14),(0,-.276,.19),(.1,-.272,.14)],.016,K,H)

class RealChar(_ToonChar):
    def __init__(s, loc=(0,0,0), rot=0, skin='#F2B98F', shirt='#E5202A', pants='#2B3A67', hair='#4A2A18', style='fleco', face='feliz', scale=1, glasses=False):
        s.root = empty(loc); s.root.rotation_euler = (0,0,R(rot)); s.root.scale = (scale,)*3
        s.bz = .96; s.body = empty((0,0,.96), s.root); s.legs=[]; s.arms=[]
        ball(.2,(0,0,.02),pants,s.body,(1.05,.72,.6),seg=32); cone(.2,.25,.5,(0,0,.3),shirt,s.body,seg=32)
        ball(.25,(0,0,.53),shirt,s.body,(1.08,.7,.42),seg=32)
        for sx in (-1,1):
            h = empty((sx*.1,0,0), s.body); cone(.095,.075,.86,(0,0,-.43),pants,h,seg=20); box((.13,.27,.08),(0,-.06,-.9),'#2A2522',.03,h); s.legs.append(h)
            a = empty((sx*.27,0,.52), s.body); a.rotation_euler=(0,R(-sx*6),0)
            cone(.072,.05,.6,(0,0,-.29),shirt,a,seg=20); ball(.052,(0,-.01,-.63),skin,a,(.8,1,1.3)); s.arms.append(a)
        cone(.055,.055,.12,(0,0,.62),skin,s.body,seg=16)
        s.head = empty((0,0,.66), s.body); H = s.head
        if scale < .8: H.scale = (1.3,)*3
        ball(.15,(0,0,.17),skin,H,(.88,1,1.12),seg=40); ball(.06,(0,-.07,.07),skin,H,(1.4,1,.7))
        for sx in (-1,1): ball(.03,(sx*.135,.01,.17),skin,H,(.5,.9,1.2))
        ball(.022,(0,-.16,.155),skin,H,(1,1.1,1.3))
        if style != 'calvo':
            ball(.155,(0,.012,.2),hair,H,(.92,1.03,1.08),seg=40)
            if style == 'largo':
                ball(.15,(0,.07,.06),hair,H,(1.05,.75,1.6))
            elif style == 'chongo': ball(.06,(0,.11,.34),hair,H)
            elif style == 'gorra': ball(.16,(0,.01,.25),'#C8202A',H,(.95,1.05,.75)); box((.2,.12,.015),(0,-.17,.24),'#A0151E',.006,H)
        s.face(face)
        if glasses:
            for sx in (-1,1): tube([(sx*.055+.032*math.cos(t*.4),-.158,.19+.032*math.sin(t*.4)) for t in range(17)],.004,'#22222A',H)
    def _face(s, f):
        H = s.head; wide = f in ('susto','llanto')
        for sx in (-1,1):
            x = sx*.052
            ball(.022,(x,-.128,.195),'#F4F1EC',H,(1,.6,.75 if not wide else .95)); ball(.011,(x,-.142,.195),'#4A3222',H,(1,.5,1)); ball(.005,(x,-.148,.195),'#0A0A0A',H)
            t = {'feliz':0,'susto':.012,'triste':.01,'llanto':.012,'malo':-.012,'nervioso':.006}[f]
            tube([(sx*.025,-.14,.226+t),(sx*.055,-.144,.232),(sx*.085,-.132,.226-t)],.006,'#2A1810',H)
            if f=='llanto': tube([(x,-.142,.18),(x*1.1,-.145,.14),(x*1.1,-.14,.1)],.007,'#9FDBFF',H)
        L='#A8524E'
        if f=='feliz': tube([(-.04,-.142,.12),(0,-.152,.108),(.04,-.142,.12)],.007,L,H)
        elif f=='susto': ball(.018,(0,-.145,.112),'#3A1218',H,(1,.5,1.3))
        elif f=='malo': tube([(-.035,-.145,.112),(.035,-.145,.108)],.006,L,H)
        elif f=='nervioso': tube([(-.035,-.145,.11),(-.012,-.15,.116),(.012,-.15,.11),(.035,-.145,.116)],.005,L,H)
        else: tube([(-.035,-.142,.104),(0,-.15,.114),(.035,-.142,.104)],.006,L,H)

if ESTILO == 'roblox': Char = RobloxChar
elif ESTILO == 'realista': Char = RealChar

_setup_base = setup
def setup(n, sky='dia', res=100, samples=16):
    s = _setup_base(n, sky, res, 48 if ESTILO=='realista' else samples)
    if os.environ.get("RES_PCT"): s.render.resolution_percentage = int(os.environ["RES_PCT"])
    if os.environ.get("SAMPLES"): s.eevee.taa_render_samples = min(s.eevee.taa_render_samples, int(os.environ["SAMPLES"]))
    if ESTILO == 'realista':
        try: s.view_settings.view_transform='AgX'
        except Exception: s.view_settings.view_transform='Filmic'
        s.view_settings.look='None'
    return s

def estilo_final():
    """Ajustes de material/geometría por estilo, después de armar la escena."""
    if ESTILO == 'toon': return
    for m in bpy.data.materials:
        if not m.use_nodes or "Principled BSDF" not in m.node_tree.nodes: continue
        nt = m.node_tree; b = nt.nodes["Principled BSDF"]
        if ESTILO == 'roblox':
            b.inputs["Roughness"].default_value = .32
            if "Specular IOR Level" in b.inputs: b.inputs["Specular IOR Level"].default_value = .6
        elif ESTILO == 'realista':
            b.inputs["Roughness"].default_value = max(.55, b.inputs["Roughness"].default_value)
            c = b.inputs["Base Color"].default_value
            if c[0] > c[2]*1.3 and c[0] > .25 and c[1] > .2 and "Subsurface Weight" in b.inputs:
                b.inputs["Subsurface Weight"].default_value = .25; b.inputs["Subsurface Radius"].default_value = (.4,.15,.08)
            nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 180
            bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .06
            nt.links.new(nz.outputs[0], bp.inputs["Height"]); nt.links.new(bp.outputs[0], b.inputs["Normal"])
        elif ESTILO == 'plastilina':
            b.inputs["Roughness"].default_value = .88
            if "Specular IOR Level" in b.inputs: b.inputs["Specular IOR Level"].default_value = .2
            nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 14; nz.inputs["Detail"].default_value = 8; nz.inputs["Roughness"].default_value = .65
            bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .9
            nt.links.new(nz.outputs[0], bp.inputs["Height"]); nt.links.new(bp.outputs[0], b.inputs["Normal"])
    if ESTILO == 'plastilina':
        tx = bpy.data.textures.new("barro", 'CLOUDS'); tx.noise_scale = .12
        for o in bpy.data.objects:
            if o.type == 'MESH' and max(o.dimensions) < 4:
                d = o.modifiers.new("barro", 'DISPLACE'); d.texture = tx; d.strength = .045; d.texture_coords = 'GLOBAL'
        for ac in bpy.data.actions:
            fcs = []
            try: fcs = list(ac.fcurves)
            except Exception: pass
            try:
                for ly in ac.layers:
                    for st in ly.strips:
                        for cb in st.channelbags: fcs += list(cb.fcurves)
            except Exception: pass
            for fc in fcs:
                if not any(m.type=='STEPPED' for m in fc.modifiers): m = fc.modifiers.new('STEPPED'); m.frame_step = 2
