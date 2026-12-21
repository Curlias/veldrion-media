import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *
def jonas(loc=(0,0,0),rot=0,face='feliz',parent=None,k=1):
    c=vestir(Char(loc,rot,skin='#D9A074',hair='#3A2418',face=face,scale=k),'#2F8F86','#B5532E',barba='#4A2E1C'); c.root.parent=parent; return c
def marino(loc,rot,face,sd,parent=None):
    random.seed(sd); c=vestir(Char(loc,rot,skin=random.choice(('#C98B5E','#D9A074','#8A5638')),hair='#22161A',face=face,scale=.9),random.choice(('#B8573A','#D9A441','#6A7FA8')),'#4A3420',barba=random.choice((None,'#22161A')),manto=random.choice((None,'#F0E2C4'))); c.root.parent=parent; return c
def ninive():
    desierto(); M='#D9B27C'
    for sx in (-1,1):
        box((9,1.4,5),(sx*6.6,8,2.5),M,.06,rough=.9); box((2.4,2.4,7.5),(sx*2.9,8,3.75),'#CFA36A',.06,rough=.9)
        for k in range(8): box((.7,1.4,.7),(sx*(2.9+k*1.2),8,5.4 if k>1 else 7.8),M,.04)
        box((1.2,.1,2),(sx*2.9,6.75,4.8),'#3C6FB0',.04)
    box((3.6,1.2,1.4),(0,8,6),M,.06); box((3.4,.4,5.2),(0,8.6,2.6),'#5A3A1E',.04)
    for x,y,h in ((-4,16,9),(3.5,18,11),(0,22,13)): box((4,4,h),(x,y,h/2),'#C99A62',.06); box((2.6,2.6,2),(x,y,h+1),'#B5834E',.06)
    for x in (-5,5): palmera(x,3.5)
def playa(n):
    desierto(); m=mar('#3BA6DC',.12,n); m.animation_data_clear(); m.location.z=.22
    box((200,30,.5),(0,-14.5,.1),'#F0D9A0',.1,rough=1)
def agua_fondo(n):
    s=setup(n,'noche'); w=bpy.context.scene.world.node_tree
    for b in w.nodes:
        if b.type=='BACKGROUND': b.inputs[0].default_value=(*lin('#0E5A8C'),1); b.inputs[1].default_value=1
    random.seed(4)
    for _ in range(50):
        o=ball(random.uniform(.03,.12),(0,0,0),'#BFE6FF',seg=12); x,y,z=random.uniform(-3,3),random.uniform(-2,4),random.uniform(-4,3)
        for f,q in ((1,z),(n,z+3.5)): o.location=(x,y,q); o.keyframe_insert("location",frame=f)
def sc(i,n):
    if i==0:
        setup(n); m=mar(n=n); b=barco(); mecer(b,n,4,.12); j=jonas((-.9,-.1,.85),0,'malo',b,.8); p=en(0,"barco"); marino((1.2,.2,.85),0,'feliz',4,b)
        camera([(1,(2,-8.5,3.2),(-.4,0,2)),(n,(-1.6,-6.4,2.4),(-.5,0,2))],32)
    elif i==1:
        setup(n,'tarde'); ninive(); p=en(1,"huy"); g=jonas((0,-3,0),180,'nervioso'); g.walk(n,(0,-3,0),(0,-3,0)); 
        for a in (g.root,): pass
        q=jonas((0,-3,0),0,'nervioso'); 
        for c,h in ((g,(False,True)),(q,(True,False))):
            for o in [c.root]+list(c.root.children_recursive):
                o.hide_render=h[0]; o.keyframe_insert("hide_render",frame=1); o.hide_render=h[1]; o.keyframe_insert("hide_render",frame=int(n*.62))
        q.walk(n,(0,1.5,0),(0,-5.5,0)); camera([(1,(2,-13,4),(0,6,3.5)),(int(n*.6),(.8,-8.5,1.8),(0,3,2.8)),(n,(.4,-9.8,1.5),(0,-3,1.6))],30)
    elif i in(2,3,4):
        setup(n,'tormenta'); mar('#2B5578',.75,n,4); b=barco(); mecer(b,n,13 if i==2 else 7,.4,.16); lluvia(n)
        if i==2:
            for x,s in ((-1.3,1),(0,2),(1.3,3)): c=marino((x,-.1,.85),0,'susto',s,b); c.pose(1,armL=(-150,30,0),armR=(-150,-30,0))
            camera([(1,(4,-11,4.5),(0,0,2)),(n,(-2,-8.6,2.2),(0,0,2))],30)
        elif i==3:
            p=en(3,"jonás"); c=marino((1.1,-.1,.85),0,'susto',3,b); k=marino((.1,.1,.85),0,'llanto',2,b)
            for f in range(1,n,14): c.pose(f,armL=(-160,20,0),armR=(-100,-20,0)); c.pose(f+7,armL=(-90,20,0),armR=(-160,-20,0)); k.pose(f,armL=(-100,0,0),armR=(-100,0,0)); k.pose(f+7,armL=(-150,0,0),armR=(-150,0,0))
            j=jonas((-1.1,-.25,1.2),0,'feliz',b,.85); j.root.rotation_euler=(R(-80),0,R(70)); box((.6,.4,.5),(-1.9,-.2,1.1),'#B98A55',.05,b)
            camera([(1,(.8,-5.6,2.4),(.6,0,1.8)),(p-1,(.6,-5.2,2.2),(.6,0,1.8)),(p,(-1.4,-4.4,2.6),(-1.2,0,1.2)),(n,(-1.3,-3.8,2.4),(-1.2,0,1.2))],32)
        else:
            j=jonas((-.2,-.3,.85),0,'triste',b); j.idle(n); p=en(4,"échen"); j.pose(p-4,armR=(0,-14,0)); j.pose(p+6,armR=(-60,-50,0),armL=(-60,50,0))
            marino((-1.5,.1,.85),15,'susto',3,b).idle(n); marino((1.2,.1,.85),-15,'nervioso',1,b).idle(n)
            camera([(1,(.8,-6.4,2.3),(0,0,1.8)),(n,(-.1,-4.6,2),(-.2,0,1.8))],32)
    elif i==5:
        p=en(5,"silencio")-12; setup(n,'tormenta'); m=mar('#2B5578',.7,n,4); m.keyframe_insert("scale",frame=p); m.scale.z=.12; m.keyframe_insert("scale",frame=p+14); b=barco(); mecer(b,p,10,.3,.16)
        for f,r in ((p+16,(0,0,0)),): b.rotation_euler=r; b.keyframe_insert("rotation_euler",frame=f)
        for x,s in ((-1,1),(.9,3)): marino((x,0,.85),0,'susto',s,b).idle(n)
        j=jonas((.1,-.5,1.6),0,'susto'); t=en(5,"lanz")
        for f,l,r in ((1,(.1,-.4,.95),0),(t,(.1,-.4,1.0),0),(t+9,(.4,-1.9,3),-70),(t+20,(.6,-3,-1.8),-170)): j.root.location=l; j.root.rotation_euler=(R(r),0,0); j.root.keyframe_insert("location",frame=f); j.root.keyframe_insert("rotation_euler",frame=f)
        if t<p: 
            for k in range(14):
                o=ball(.14,(.6,-3,-1),'#E8F4FF'); a=k*.45
                for f,q in ((t+18,(.6,-3,-.6)),(t+25,(.6+1.1*math.cos(a),-3+.7*math.sin(a),1.3)),(t+36,(.6+1.7*math.cos(a),-3+1.1*math.sin(a),-1))): o.location=q; o.keyframe_insert("location",frame=f)
        k=bpy.context.scene.world.node_tree.nodes['cielo'].inputs[0]; k.keyframe_insert('default_value',frame=p); k.default_value=(*lin('#7CCBFF'),1); k.keyframe_insert('default_value',frame=p+24)
        lg=[o for o in bpy.data.lights if o.name.startswith('s')]
        for l in lg: l.keyframe_insert("energy",frame=p); l.energy=3.4; l.keyframe_insert("energy",frame=p+20)
        camera([(1,(2,-9,3),(0,0,1.8)),(t,(1.2,-8.6,2.6),(.2,-.6,1.7)),(n,(0,-10.5,3.4),(0,0,1.8))],30)
    elif i==6:
        agua_fondo(n); p=en(6,"trag"); j=jonas((0,0,0),0,'susto',k=.8); f=pez()
        for t,l,r in ((1,(0,0,1.8),-20),(p-4,(0,0,-.5),15),(p+2,(0,.8,-.4),30),(p+5,(0,2,-.4),30)): j.root.location=l; j.root.rotation_euler=(R(r),R(r),0); j.root.keyframe_insert("location",frame=t); j.root.keyframe_insert("rotation_euler",frame=t)
        for t,l in ((1,(0,18,-2)),(int(p*.5),(0,11,-1)),(p,(0,2.4,0)),(min(n,p+30),(0,1.6,0))): f.location=l; f.keyframe_insert("location",frame=t)
        camera([(1,(.6,-5.4,.8),(0,0,.8)),(n,(0,-6.6,.3),(0,0,.1))],30)
    elif i in(7,10):
        setup(n,'noche')
        for b in bpy.context.scene.world.node_tree.nodes:
            if b.type=='BACKGROUND': b.inputs[0].default_value=(*lin('#3A1420'),1); b.inputs[1].default_value=.35
        box((14,14,.2),(0,0,-.1),'#8C3A48',0); 
        for k in range(8):
            y=-1+k*1.1; tube([(2.8*math.cos(t*.3),y,2.9*math.sin(t*.3)) for t in range(-1,12)],.24,'#D99A94' if k%2 else '#C47A78',None)
        ball(6,(0,3,1),'#7A2C3C',None,(.62,1.2,.62))
        for f in bpy.data.objects: pass
        bpy.data.objects[-1]; o=[q for q in bpy.data.objects if q.type=='MESH' and abs(q.scale.y-1.2)<.01][0]; o.hide_render=True
        box((14,.2,10),(0,7,4),'#5A1E2C',0)
        j=jonas((0,0,-.05),0,'triste' if i==7 else 'feliz'); j.idle(n,.01); j.pose(1,armL=(-75,-38,0),armR=(-75,38,0),head=(12,0,0)) if i==7 else j.pose(1,armL=(-140,30,0),armR=(-140,-30,0))
        for c,e,loc in (((1,.82,.45),260 if i==7 else 520,(0,-1.4,3.4)),((.4,.6,1),70,(-2,-2,1.5))):
            l=bpy.data.lights.new("p",'POINT'); l.color=c; l.energy=e; l.shadow_soft_size=.4; q=bpy.data.objects.new("p",l); q.location=loc; bpy.context.scene.collection.objects.link(q)
        camera([(1,(1.2,-6.4,2),(0,0,1.2)),(n,(0,-4.2,1.3),(0,0,1.1))],32)
    elif i==8:
        setup(n); playa(n); f=pez(); f.location=(2.2,5,.3); f.rotation_euler=(0,0,R(-15)); j=jonas((-.3,-.6,.35),10,'susto'); j.idle(n); p=en(8,"dios"); j.pose(p,head=(0,0,0)); j.pose(p+10,head=(-22,0,-8)); j.face('feliz',p+10); palmera(-2.2,-1.5,.9)
        camera([(1,(1.6,-7.6,2.2),(.3,.4,1.2)),(n,(.4,-5.6,1.6),(-.1,0,1.3))],31)
    elif i==9:
        setup(n); ninive(); g=[]; random.seed(8)
        for k in range(6): g.append(marino(((k-2.5)*1.05,4+random.uniform(-.4,.4),0),-(k-2.5)*6,'feliz',k*3+1))
        for k,c in enumerate(g):
            for f in range(1,n,16): c.pose(f+k,armL=(-70,20,0),armR=(-70,-20,0)); c.pose(f+8+k,armL=(-150,20,0),armR=(-150,-20,0))
        p=en(9,"rey"); r=vestir(Char((1.1,0,0),-15,hair='#22161A',skin='#C98B5E',face='triste',scale=1.1),'#8A2A22','#E0B23A',barba='#22161A'); cone(.4,.46,.26,(0,.03,.86),'#F2C230',r.head,seg=8); r.pose(p-4,body=(0,0,0)); r.pose(p+10,body=(38,0,0)); j=jonas((-.9,0,0),15); j.idle(n)
        camera([(1,(2.4,-11,4),(0,4,3)),(p,(.4,-6.4,1.7),(.1,1,1.4)),(n,(.6,-5.4,1.6),(.4,0,1.2))],31)
    else:
        setup(n,'tarde'); playa(n); p=en(11,"has") if i==11 else n//2; j=jonas((0,-1.2,.35),0,'feliz'); j.idle(n); palmera(1.7,.5,1); palmera(-2.3,1,.8); j.pose(p,armR=(0,-14,0)); j.pose(p+10,armR=(-95,6,0))
        camera([(1,(1.6,-8,2.6),(0,-1.2,1.6)),(n,(0,-4.6,1.6),(0,-1.2,1.4))],34)
correr(sc)
