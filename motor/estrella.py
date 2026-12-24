import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
def abue(loc=(0,0,0),rot=0,face='triste'): return abuela(loc,rot,face,'#2E6F8E',.95)
def abuelo(loc=(0,0,0),rot=0,face='feliz'): return viejito(loc,rot,face,1.0)
def nina(loc=(0,0,0),rot=0,face='feliz'): return nino(loc,rot,face,'#F2C230',.6,'largo')
def star(r,loc,col='#FFD23A',emit=4,parent=None,th=.08,rot=(R(90),0,0)):
    vs=[]
    for k in range(10):
        a=math.pi/2+k*math.pi/5; rr=r if k%2==0 else r*.45; vs.append((rr*math.cos(a),rr*math.sin(a)))
    V=[(x,y,-th/2) for x,y in vs]+[(x,y,th/2) for x,y in vs]+[(0,0,-th),(0,0,th)]
    F=[]
    for k in range(10):
        j=(k+1)%10; F+= [(k,j,j+10,k+10),(20,j,k),(21,k+10,j+10)]
    me=bpy.data.meshes.new("star"); me.from_pydata(V,[],F); me.update(); me.materials.append(mat(col,.35,emit))
    o=bpy.data.objects.new("star",me); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.parent=parent; return o
def arbol(x,y,s=1.0,luces=True):
    e=empty((x,y,0)); e.scale=(s,)*3; cone(.12,.12,.45,(0,0,.22),'#7B4A2B',e)
    for r,z in ((.95,.85),(.75,1.45),(.52,2.0),(.3,2.45)): cone(r,.05,.85,(0,0,z),'#2F7A3D',e,seg=16)
    if luces:
        random.seed(3)
        for k in range(18):
            a=k*2.3; z=.55+k*.11; r=.9-(z-.45)*.38; o=ball(.06,(r*math.cos(a),r*math.sin(a),z),'#FFD070',e); o.data.materials[0]=mat(('#FFD070','#FF7A5A','#8AD0FF','#FF8AC0')[k%4],.4,5)
    return e
def sala(n,sky='noche'):
    setup(n,sky); room('#E8CFA8','#8E6244'); luz((0,-2,3.6),120,(1,.82,.6)); luz((-1.5,-1,2.2),50,(1,.7,.45))
    ventana(-1.7,2.86,2.0,1.1,1.0,'#141B3A' if sky=='noche' else '#F2B27A'); arbol(1.0,1.6)
    box((1.6,.07,.8),(-.2,2.88,2.4),'#8A5528',.02)
def caja(x,y,z,abierta=1,f=None):
    e=empty((x,y,z)); box((.6,.45,.25),(0,0,.12),'#B5302A',.03,e); box((.62,.47,.04),(0,0,.25),'#E0B23A',.01,e)
    t=empty((0,.23,.26),e); box((.64,.49,.07),(0,-.23,.03),'#B5302A',.03,t)
    t.rotation_euler=(R(-100*abierta),0,0)
    if f: t.keyframe_insert("rotation_euler",frame=max(1,f-8)); t.rotation_euler=(0,0,0); t.keyframe_insert("rotation_euler",frame=f+4)
    return e
def mesa(x,y):
    box((1.4,.8,.07),(x,y,.78),'#A86B3C',.02)
    for a in(-.6,.6):
        for b in(-.3,.3): box((.06,.06,.78),(x+a,y+b,.39),'#7B4A2B',.01)
def carton(loc,parent=None,f=1,brillo=0):
    s=star(.22,loc,'#C9975A',brillo,parent,.05,(R(90),R(12),0))
    random.seed(7)
    for k in range(10):
        a=random.uniform(0,6.28); r=random.uniform(.03,.16); g=ball(.016,(r*math.cos(a),r*math.sin(a),.03),'#FFFFFF',s); g.data.materials[0]=mat(random.choice(('#FFE07A','#BFF0FF','#FF9AD0')),.2,8)
    return s
def cargar(abu,kid,f,dz=.95):
    abu.pose(max(1,f-4),armL=(-30,0,0),armR=(-30,0,0)); abu.pose(f+10,armL=(-165,0,0),armR=(-165,0,0))
    kid.root.keyframe_insert("location",frame=max(1,f-4)); x,y,z=kid.root.location; kid.root.location=(x,y,z+dz); kid.root.keyframe_insert("location",frame=f+12)
    kid.pose(max(1,f-4),armL=(0,20,0),armR=(0,-20,0)); kid.pose(f+12,armL=(-170,0,0),armR=(-170,0,0))
def sc(i,n):
    if i==0:
        sala(n); a=abue((-.9,.3,0),20,'triste'); a.idle(n)
        cone(.02,.02,.2,(1.0,1.6,2.95),'#2F7A3D')
        camera([(1,(.8,-1.4,1.0),(1.0,1.6,1.1)),(int(n*.6),(1.0,-1.8,2.6),(1.0,1.6,2.8)),(n,(.4,-3.6,2.4),(.3,1.0,1.9))],30)
    elif i==1:
        sala(n,'tarde'); ab=abuelo((.05,1.0,0),90,'feliz'); a=abue((.42,1.0,0),90,'feliz'); a.root.scale=(.85,)*3
        ab.idle(n); cargar(ab,a,en(1,'cargando'),1.05)
        s=star(.24,(1.0,1.6,2.95),'#FFD23A',6); aparece(s,en(1,'acomodara'),1,10)
        luz((0,-2,3),200,(1,.7,.4))
        camera([(1,(.2,-3.0,1.7),(.4,1.0,1.7)),(n,(.4,-2.6,2.3),(.6,1.2,2.3))],30)
    elif i==2:
        sala(n); mesa(-.6,.2); a=abue((-.6,.9,0),0,'triste'); a.idle(n)
        c=caja(-.6,.15,.82,1,en(2,'caja')+20); s=star(.18,(-.6,.15,.98),'#FFD23A',3,rot=(0,0,0))
        ocultar(s,en(2,'caja')+24); a.pose(1,armL=(-70,0,0),armR=(-70,0,0))
        camera([(1,(-.4,-1.6,1.7),(-.6,.3,1.0)),(n,(-.5,-2.3,1.9),(-.6,.4,1.3))],30)
    elif i==3:
        sala(n); mesa(-.2,.1); k=nina((-.2,.8,0),0,'feliz'); k.idle(n)
        k.pose(1,armL=(-80,0,0),armR=(-80,0,0)); carton((.12,.45,1.2))
        for q in range(8): b=box((.12,.12,.01),(-.7+q*.14,-.05,.83),random.choice(('#C9975A','#E0B23A','#F26FA0')),.005,None,(0,0,R(q*20)))
        camera([(1,(.2,-1.8,1.9),(-.1,.6,1.0)),(n,(.05,-1.4,1.8),(-.05,.6,1.05))],30)
    elif i==4:
        sala(n); a=abue((.2,.2,0),-30,'triste'); a.idle(n); k=nina((-.7,-.4,0),40,'feliz'); k.idle(n,ph=1)
        k.pose(1,armL=(-140,0,0),armR=(-140,0,0)); carton((0,-.15,-.62),k.arms[1],1,0.2)
        camera([(1,(-.2,-3.6,1.6),(-.25,0,1.2)),(n,(-.1,-2.7,1.6),(-.2,.1,1.35))],30)
    elif i==5:
        sala(n); a=abue((.55,.75,0),0,'feliz'); a.idle(n); k=nina((.55,.45,0),0,'feliz')
        cargar(a,k,en(5,'cargó'),1.35); cs=carton((0,-.36,-.05),k.arms[1])
        p=en(5,'ponla'); s=star(.24,(1.0,1.6,2.95),'#E0B048',2,rot=(R(90),R(12),0)); aparece(s,p+10,1,8); ocultar(cs,p+10)
        camera([(1,(-.9,-3.6,1.7),(.6,.8,1.5)),(n,(-.6,-3.2,2.3),(.8,1.0,2.2))],30)
    else:
        sala(n); a=abue((-.2,.3,0),15,'feliz'); k=nina((.2,-.1,0),-10,'feliz'); a.idle(n); k.idle(n,ph=1); a.pose(1,armR=(-60,-30,0))
        s=star(.24,(1.0,1.6,2.95),'#E0B048',2,rot=(R(90),R(12),0)); l=luz((1.0,1.3,2.9),0,(1,.85,.5),.3)
        g=en(6,'manda'); l.keyframe_insert("energy",frame=max(1,g-4)); l.energy=600; l.keyframe_insert("energy",frame=g+20)
        m=s.data.materials[0]; b=m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; b.default_value=2; b.keyframe_insert("default_value",frame=max(1,g-4)); b.default_value=14; b.keyframe_insert("default_value",frame=g+20)
        camera([(1,(.2,-2.2,1.6),(.2,.6,1.6)),(n,(-.2,-5.0,2.4),(.4,1.0,1.7))],30)
correr(sc)
