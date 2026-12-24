import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
BETO='#3D6FA8'; FUNDA='#EAF0F7'
def beto(loc=(0,0,0),rot=0,face='feliz'):
    c=Char(loc,rot,skin='#C98B5E',shirt=BETO,pants='#3A3A44',hair='#22161A',style='fleco',face=face,scale=1.05)
    return c
def abue(loc=(0,0,0),rot=0,face='feliz'): return abuela(loc,rot,face,'#B5303A',.92)
def chico(loc,rot,face='feliz',s='#F2C230',st='fleco'): return nino(loc,rot,face,s,.62,st)
def texto(txt,loc,size=.3,col='#FFFFFF',parent=None):
    cu=bpy.data.curves.new("t",'FONT'); cu.body=txt; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.size=size; cu.extrude=.02
    o=bpy.data.objects.new("t",cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(mat(col,.4,1.5)); o.parent=parent; o.location=loc; o.rotation_euler=(R(90),0,0); return o
def zzz(x,y,z,f0,n,s=1):
    for k in range(3):
        for g0 in range(f0+k*12,n,36):
            o=texto('Z',(x,y,z),.22*s*(1+k*.25)); o.scale=(0,0,0); o.keyframe_insert("scale",frame=max(1,g0-1))
            o.scale=(1,1,1); o.keyframe_insert("scale",frame=g0+4); o.keyframe_insert("location",frame=g0)
            o.location=(x+.35*s+k*.12,y,z+.7*s); o.keyframe_insert("location",frame=g0+30); o.scale=(0,0,0); o.keyframe_insert("scale",frame=g0+32)
            o.location=(x,y,z)
def almoh(x,y,z,s=1,rot=0,cara=True):
    e=empty((x,y,z)); e.rotation_euler=(0,0,R(rot)); e.scale=(s,)*3
    box((1.7,.8,.5),(0,0,0),FUNDA,.24,e); box((1.74,.05,.04),(0,-.405,.2),BETO,.01,e); box((1.74,.05,.04),(0,-.405,-.2),BETO,.01,e)
    for q in(-1,1): ball(.09,(q*.86,0,0),FUNDA,e,(1,1.6,1.8))
    if cara:
        for q in(-1,1): tube([(q*.2-.07,-.41,.08),(q*.2,-.43,.04),(q*.2+.07,-.41,.08)],.014,'#2A1810',e)
        box((.3,.05,.07),(0,-.42,-.06),'#22161A',.03,e)
    return e
def puf(x,y,z,f):
    random.seed(f)
    for q in range(9):
        o=ball(random.uniform(.18,.32),(x+random.uniform(-.6,.6),y-.2,z+random.uniform(-.3,.4)),'#FFFFFF',rough=.9)
        o.scale=(0,0,0); o.keyframe_insert("scale",frame=max(1,f-1)); o.scale=(1.3,)*3; o.keyframe_insert("scale",frame=f+5); o.scale=(0,0,0); o.keyframe_insert("scale",frame=f+16)
def arbol(x,y):
    cone(.1,.1,.4,(x,y,.2),'#7B4A2B')
    for r,z in ((.75,.75),(.58,1.25),(.4,1.7)): cone(r,.04,.75,(x,y,z),'#2F7A3D',seg=16)
    s=ball(.12,(x,y,2.12),'#FFD23A',sc=(1,.5,1)); s.data.materials[0]=mat('#FFD23A',.3,6)
    for k in range(12):
        a=k*2.4; z=.55+k*.11; r=.72-(z-.45)*.4; o=ball(.06,(x+r*math.cos(a),y+r*math.sin(a),z),'#C8302A'); o.data.materials[0]=mat(('#C8302A','#F2C230','#3D8AA8','#FFFFFF')[k%4],.3,2)
def trastes(x,y,z=.86,k=5):
    for q in range(k): cone(.2,.16,.03,(x+(q%2)*.02,y,z+q*.035),'#F4F1EA',seg=24)
def mesa_sucia(x,y):
    box((1.6,.9,.06),(x,y,.8),'#8A5528',.02)
    for a in(-.7,.7):
        for b in(-.35,.35): box((.06,.06,.8),(x+a,y+b,.4),'#6B4020',.01)
    trastes(x-.45,y,.83,7); trastes(x+.1,y+.1,.83,5); trastes(x+.5,y-.1,.83,9)
    cone(.22,.2,.3,(x+.15,y-.25,.98),'#5A5F6A',seg=24); cone(.12,.1,.12,(x-.2,y-.3,.89),'#C8643A',seg=16)
def sala(n,sky='int'):
    setup(n,sky); room('#EED6B0','#8E6244'); luz((0,-2,3.6),180,(1,.85,.65)); luz((-2,1,2.4),70,(1,.65,.35))
    ventana(1.9,2.86,1.9,1.1,1.0,'#1A2350'); arbol(2.4,2.0)
    sillon_suelo(0,1.6,0,'#7A4E9B')
def sentar(c,x,y):
    sentado(c); c.root.location=(x,y,-.26)
def sc(i,n):
    if i==0:
        sala(n); mesa_sucia(-2.3,.6); b=beto((0,1.45,0),0,'feliz'); sentar(b,0,1.45); b.pose(1,head=(-18,0,0),armL=(0,20,0),armR=(0,-20,0))
        zzz(.15,1.1,1.95,4,n); f=en(0,'almohada'); puf(0,1.3,1.1,f); ocultar(b.root,f+2); p=almoh(0,1.35,.9,1); aparece(p,f+2,1,10)
        a=abue((-1.7,-.6,0),40,'malo'); a.idle(n); senala(a,en(0,'trastes'),1)
        camera([(1,(-1.4,-5.4,1.7),(-1.1,.6,1.1)),(f,(-.3,-3.4,1.4),(0,1.2,1.1)),(n,(0,-2.7,1.3),(0,1.3,1.0))],30)
    elif i==1:
        sala(n); mesa_sucia(-1.7,.3); b=beto((0,1.45,0),0,'feliz'); sentar(b,0,1.45)
        r=en(1,'roncaba'); b.pose(1,head=(0,0,0)); b.pose(r-6,head=(-18,0,0),armL=(0,20,0),armR=(0,-20,0)); zzz(.15,1.1,1.95,r,n)
        camera([(1,(-1.6,-3.4,1.5),(-.7,.6,1.0)),(r-10,(-.8,-3.0,1.4),(-.2,.8,1.1)),(n,(-.2,-2.6,1.45),(0,1.3,1.35))],30)
    elif i==2:
        sala(n); b=beto((0,1.45,0),0,'feliz'); sentar(b,0,1.45); b.pose(1,head=(-18,0,0),armL=(0,20,0),armR=(0,-20,0)); zzz(.15,1.1,1.95,1,n)
        f=en(2,'pum'); puf(0,1.3,1.1,f); ocultar(b.root,f+2); p=almoh(0,1.35,.9,1.15); aparece(p,f+2,1.15,10)
        camera([(1,(0,-1.8,1.55),(0,1.4,1.4)),(f,(0,-1.9,1.5),(0,1.4,1.3)),(n,(0,-3.0,1.4),(0,1.4,1.0))],30)
    elif i==3:
        sala(n); p=almoh(0,1.35,.9,1.15)
        k1=chico((-.45,1.2,1.15),0,'feliz','#F2C230'); k2=chico((.45,1.2,1.15),0,'feliz','#F26FA0','largo')
        for k,(c,ph) in enumerate(((k1,0),(k2,7))):
            for g in range(1+ph,n+14,14):
                c.root.location.z=1.15; c.root.keyframe_insert("location",frame=g); c.root.location.z=1.75; c.root.keyframe_insert("location",frame=g+7)
            brazos_arriba(c,1,n)
        for g in range(1,n+14,7): p.scale=(1.15,1.15,1.15*(.82 if (g//7)%2==0 else 1)); p.keyframe_insert("scale",frame=g)
        camera([(1,(.6,-3.6,1.7),(0,1.3,1.3)),(n,(.2,-2.9,1.6),(0,1.3,1.3))],30)
    elif i==4:
        sala(n); mesa_sucia(-1.0,.9); silla(-1.0,.05,0)
        a=abue((-1.0,0,0),0,'feliz'); sentado(a); a.root.location=(-1.0,-.02,-.36); a.idle(n)
        c=en(4,'cerró'); cierra(a,c); a.pose(c,head=(-10,0,R(0)))
        zzz(-.85,-.2,1.6,c+4,n,.7); almoh(1.6,1.35,.9,1.0)
        camera([(1,(-.2,-2.2,1.35),(-1.0,0,1.2)),(n,(-.7,-1.5,1.3),(-1.0,0,1.25))],30)
    elif i==5:
        sala(n); mesa_sucia(-1.0,.9); silla(-1.0,.05,0)
        a=abue((-1.0,0,0),0,'feliz'); sentado(a); a.root.location=(-1.0,-.02,-.36); cierra(a,1); a.pose(1,head=(-10,0,0)); zzz(-.85,-.2,1.6,1,n,.7)
        cb=box((.9,.5,.06),(-1.0,-.32,.72),'#3D8AA8',.03,None,(R(70),0,0)); aparece(cb,en(5,'cansada'),1,8)
        k1=chico((-.1,-.6,0),120,'feliz','#F2C230'); k2=chico((-1.9,-.5,0),-120,'feliz','#F26FA0','largo'); k1.idle(n); k2.idle(n,ph=2)
        p=almoh(.9,1.35,.9,1.0); p.rotation_euler=(0,0,R(-15))
        camera([(1,(-1.0,-3.0,1.4),(-1.0,0,1.0)),(n,(-.4,-3.6,1.6),(-.5,.4,1.0))],30)
    else:
        setup(n,'int'); room('#DCEAF0','#B9A48C'); luz((0,-2,3.4),180,(1,.92,.8))
        box((2.4,.8,.9),(0,1.3,.45),'#E8E2D4',.03); box((.9,.6,.2),(0,1.3,.86),'#9AA6AE',.05); tube([(0,1.0,.9),(0,1.0,1.25),(0,1.2,1.3),(0,1.25,1.2)],.03,'#C9CDD6',None)
        box((2.4,.1,1.2),(0,2.86,1.8),'#7FC8F0',.02)
        b=beto((0,2.0,0),0,'nervioso'); b.idle(n)
        f=empty((0,0,.25),b.body); box((.62,.5,.95),(0,0,0),FUNDA,.22,f); box((.64,.52,.05),(0,0,.25),BETO,.01,f); box((.64,.52,.05),(0,0,-.2),BETO,.01,f)
        for g in range(1,n,12): b.pose(g,armL=(-70,0,-20),armR=(-70,0,20)); b.pose(g+6,armL=(-55,0,10),armR=(-55,0,-10))
        pl=cone(.2,.16,.03,(0,1.35,1.05),'#F4F1EA',None,(R(70),0,0),seg=24)
        trastes(-.85,1.3,.92,11); trastes(.85,1.3,.92,3)
        for k,(x,c) in enumerate(((-1.6,'#F2C230'),(1.5,'#F26FA0'))): ch=chico((x,.9,0),(-30 if x<0 else 30),'feliz',c); risa(ch,4+k*3,n)
        camera([(1,(.6,-2.4,1.7),(0,1.6,1.3)),(n,(.2,-1.6,1.65),(0,1.8,1.45))],30)
def cierra(c,f):
    for sx in(-1,1):
        l=ball(.027,(sx*.052,-.136,.197),'#D9A074',c.head,(1,.8,.85)); mostrar(l,f)
        o=tube([(sx*.052-.02,-.157,.19),(sx*.052,-.161,.186),(sx*.052+.02,-.157,.19)],.004,'#2A1810',c.head); mostrar(o,f)
correr(sc)
