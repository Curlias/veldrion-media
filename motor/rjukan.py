import bpy, sys, math, random
import numpy as np
from mathutils import Vector, noise
argv = sys.argv[sys.argv.index("--")+1:]
OUT, MODE = argv[0], argv[1]          # MODE: still:<frame> | anim
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.engine = 'BLENDER_EEVEE'
S.render.resolution_x, S.render.resolution_y = 1080, 1920
S.render.fps = 30; S.frame_start, S.frame_end = 1, 190
S.eevee.taa_render_samples = 24
S.view_settings.look = 'AgX - Medium High Contrast'

def mat(name, col, rough=.8, emit=0, metal=0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1)
    b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = emit
    return m

def sm(a, b, x):
    t = max(0, min(1, (x-a)/(b-a))); return t*t*(3-2*t)
def height(x, y):
    wall = 15*sm(3.2, 15, abs(x)) + 4*sm(20, 60, y)
    n = noise.fractal(Vector((x*.16, y*.16, 3)), .9, 2.1, 5)
    return wall + n*(.15 + 2.4*sm(4, 13, abs(x)))

# terreno
NX, NY = 200, 320
verts = [(x, y, height(x, y)) for y in np.linspace(-34, 70, NY) for x in np.linspace(-32, 32, NX)]
faces = [(j*NX+i, j*NX+i+1, (j+1)*NX+i+1, (j+1)*NX+i) for j in range(NY-1) for i in range(NX-1)]
me = bpy.data.meshes.new("t"); me.from_pydata(verts, [], faces); me.shade_smooth()
ter = bpy.data.objects.new("t", me); S.collection.objects.link(ter)
m = bpy.data.materials.new("snow"); m.use_nodes = True
nt = m.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = .9
g = nt.nodes.new("ShaderNodeNewGeometry"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.4; nz.inputs["Detail"].default_value = 8
add = nt.nodes.new("ShaderNodeMath"); add.operation = 'MULTIPLY_ADD'; add.inputs[1].default_value = .35
r = nt.nodes.new("ShaderNodeValToRGB")
r.color_ramp.elements[0].position = .70; r.color_ramp.elements[0].color = (.07, .075, .085, 1)
r.color_ramp.elements[1].position = .86; r.color_ramp.elements[1].color = (.85, .88, .93, 1)
L = nt.links.new
L(g.outputs["Normal"], sep.inputs[0]); L(nz.outputs[0], add.inputs[0]); L(sep.outputs["Z"], add.inputs[2])
L(add.outputs[0], r.inputs[0]); L(r.outputs[0], b.inputs["Base Color"])
me.materials.append(m)

# casas
cols = [mat(f"c{i}", c) for i, c in enumerate([(.45,.06,.04),(.55,.33,.08),(.5,.48,.42),(.12,.2,.3),(.3,.1,.05)])]
roof = mat("roof", (.75,.8,.88)); win = mat("win", (1,.62,.25), emit=6)
def mesh(name, v, f, ma):
    d = bpy.data.meshes.new(name); d.from_pydata(v, [], f); d.materials.append(ma)
    o = bpy.data.objects.new(name, d); S.collection.objects.link(o); return o
def house(x, y, w, l, h):
    z = height(x, y)-.1; a = w/2; c = l/2; e = .08
    o = [mesh("h", [(-a,-c,0),(a,-c,0),(a,c,0),(-a,c,0),(-a,-c,h),(a,-c,h),(a,c,h),(-a,c,h),(0,-c,h+a*.8),(0,c,h+a*.8)],
        [(0,1,5,8,4),(2,3,7,9,6),(1,2,6,5),(3,0,4,7)], random.choice(cols)),
        mesh("r", [(-a-e,-c-e,h-e),(0,-c-e,h+a*.8+e),(a+e,-c-e,h-e),(-a-e,c+e,h-e),(0,c+e,h+a*.8+e),(a+e,c+e,h-e)], [(0,1,4,3),(1,2,5,4)], roof)]
    for wx in (-a*.5, a*.5):
        q = .09
        o.append(mesh("w", [(wx-q,-c-.01,h*.45),(wx+q,-c-.01,h*.45),(wx+q,-c-.01,h*.45+.25),(wx-q,-c-.01,h*.45+.25)], [(0,1,2,3)], win))
    for k in o: k.location = (x, y, z)
for y in np.arange(-13, 40, 1.5):
    for x in np.arange(-3.9, 4, 1.25):
        if math.hypot(x-.2, y-1.5) < 2.5 or random.random() < .18: continue
        house(x+random.uniform(-.2,.2), y+random.uniform(-.3,.3), random.uniform(.6,.85), random.uniform(.7,1.05), random.uniform(.5,.95))
PL = Vector((.2, 1.5, height(.2, 1.5)+.12))
bpy.ops.mesh.primitive_cylinder_add(radius=2.0, depth=.1, vertices=64, location=PL); bpy.context.object.data.materials.append(mat("plaza", (.42,.4,.38)))
# gente en la plaza
pm = [mat(f"p{i}", c) for i, c in enumerate([(.6,.05,.04),(.05,.1,.35),(.7,.5,.08),(.05,.05,.06)])]
for _ in range(60):
    a, rr = random.uniform(0, 6.28), 1.8*math.sqrt(random.random())
    bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=.07, location=PL+Vector((rr*math.cos(a), rr*math.sin(a), .16)))
    bpy.context.object.scale.z = 1.9; bpy.context.object.data.materials.append(random.choice(pm))
# pinos
tree = mesh("tree", *(lambda n: ([(0,0,1.3)]+[(.32*math.cos(6.283*i/n), .32*math.sin(6.283*i/n), 0) for i in range(n)], [(0,1+i,1+(i+1)%n) for i in range(n)]))(8), mat("pine", (.025,.06,.045)))
for _ in range(1500):
    x = random.choice((-1,1))*random.uniform(4.6, 12); y = random.uniform(-20, 50)
    if abs(x-9.2) < 2.2 and abs(y-3) < 3.4: continue
    o = bpy.data.objects.new("tr", tree.data); o.location = (x, y, height(x,y)-.1); k = random.uniform(.4, .9); o.scale = (k,k,k); S.collection.objects.link(o)

# luces
sun = bpy.data.lights.new("sun", 'SUN'); sun.energy = 5; sun.color = (1,.83,.6); sun.angle = .01
so = bpy.data.objects.new("sun", sun); S.collection.objects.link(so)
sd = Vector((1, .12, -.40)).normalized()      # dirección de la luz
so.rotation_euler = sd.to_track_quat('-Z','Y').to_euler()
w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True
bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (.34,.52,.85,1); bg.inputs[1].default_value = .55

# espejos + rayos
mir = mat("mirror", (.95,.95,.97), rough=.03, metal=1); fr = mat("frame", (.04,.04,.05), rough=.4)
glow = mat("glow", (1,.86,.5), emit=0); gl = glow.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
beam = bpy.data.materials.new("beam"); beam.use_nodes = True
bn = beam.node_tree; bn.nodes.clear()
o_ = bn.nodes.new("ShaderNodeOutputMaterial"); mx = bn.nodes.new("ShaderNodeMixShader"); tr = bn.nodes.new("ShaderNodeBsdfTransparent"); em = bn.nodes.new("ShaderNodeEmission")
em.inputs[0].default_value = (1,.82,.42,1); em.inputs[1].default_value = 2.2
bn.links.new(tr.outputs[0], mx.inputs[1]); bn.links.new(em.outputs[0], mx.inputs[2]); bn.links.new(mx.outputs[0], o_.inputs[0])
beam.surface_render_method = 'BLENDED'
ON0, ON1 = 62, 92
def anim(sock, a, b):
    sock.default_value = a; sock.keyframe_insert("default_value", frame=ON0)
    sock.default_value = b; sock.keyframe_insert("default_value", frame=ON1)
anim(mx.inputs[0], 0, .13); anim(gl, 0, 9)
for i in range(3):
    my = 1.2+i*2.1; mx_ = 8.6
    c = Vector((mx_, my, height(mx_, my)+2.2))
    nrm = ((PL-c).normalized() - sd).normalized()
    rot = nrm.to_track_quat('Z','Y').to_euler()
    for sz, th, ma, off in ((1.75,.1,fr,-.06),(1.6,.02,mir,0)):
        bpy.ops.mesh.primitive_cube_add(size=1, location=c+nrm*off); o = bpy.context.object
        o.scale = (sz, sz, th); o.rotation_euler = rot; o.data.materials.append(ma)
    for s, e in ((c-nrm*.1, Vector((mx_, my, height(mx_,my)-.4))),):
        d = e-s; bpy.ops.mesh.primitive_cylinder_add(radius=.09, depth=d.length, location=(s+e)/2, rotation=d.to_track_quat('Z','Y').to_euler()); bpy.context.object.data.materials.append(fr)
    bpy.ops.mesh.primitive_cube_add(size=1, location=c+nrm*.02); o = bpy.context.object; o.scale = (1.5,1.5,.01); o.rotation_euler = rot; o.data.materials.append(glow)
    o.hide_render = True; o.keyframe_insert("hide_render", frame=1); o.hide_render = False; o.keyframe_insert("hide_render", frame=ON0)
    d = PL-c; bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=1.85, radius2=.75, depth=d.length, end_fill_type='NOTHING', location=(c+PL)/2, rotation=(-d).to_track_quat('Z','Y').to_euler())
    o = bpy.context.object; o.data.materials.append(beam); o.visible_shadow = False
    l = bpy.data.lights.new("sp", 'SPOT'); l.color = (1,.8,.42); l.spot_size = 2*math.atan(2.1/d.length); l.spot_blend = .35; l.shadow_soft_size = .1
    lo = bpy.data.objects.new("sp", l); lo.location = c+nrm*.3; lo.rotation_euler = d.to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(lo)
    l.energy = 0; l.keyframe_insert("energy", frame=ON0); l.energy = 14000; l.keyframe_insert("energy", frame=ON1)

# cámara
cam = bpy.data.cameras.new("c"); cam.lens = 30; co = bpy.data.objects.new("c", cam); S.collection.objects.link(co); S.camera = co
tgt = bpy.data.objects.new("tg", None); S.collection.objects.link(tgt)
k = co.constraints.new('TRACK_TO'); k.target = tgt; k.track_axis = 'TRACK_NEGATIVE_Z'; k.up_axis = 'UP_Y'
for f, p, t in ((1, (-3.2,-24,8.5), (2.6,2,2.4)), (190, (-1.6,-14.5,7.2), (3.6,2,3.6))):
    co.location = p; co.keyframe_insert("location", frame=f); tgt.location = t; tgt.keyframe_insert("location", frame=f)

if MODE.startswith("still"):
    S.render.resolution_percentage = 50
    for f in MODE.split(":")[1].split(","):
        S.frame_set(int(f)); S.render.filepath = f"{OUT}/still_{f}.png"; bpy.ops.render.render(write_still=True)
else:
    S.render.filepath = f"{OUT}/f_"; S.render.image_settings.file_format = 'PNG'; bpy.ops.render.render(animation=True)
