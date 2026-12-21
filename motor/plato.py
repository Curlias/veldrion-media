import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *
def carmen(loc=(0,0,0),rot=0,face='triste',k=1):
    c=vestir(Char(loc,rot,skin='#E0AC82',hair='#C9C4C2',style='chongo',face=face,scale=k,glasses=True),'#8E5AA8','#F4EDE4')
    ball(.34,(0,.02,.4),'#E8A0B4',c.body,(1.12,.95,.5)); box((.36,.04,.5),(0,-.36,-.2),'#F4EDE4',.02,c.body,(R(-10),0,0)); return c
def luis(loc=(0,0,0),rot=0,face='triste'):
    return Char(loc,rot,skin='#E0AC82',shirt='#4F7F6A',pants='#3A4660',hair='#2A1A12',style='fleco',face=face,scale=1.12)
def vecina(loc,rot,t,h,st):
    return vestir(Char(loc,rot,skin='#C98B5E',hair=h,style=st,face='malo'),t,'#F4EDE4')
def luz(loc,e,c=(1,.72,.42),r=.5):
    l=bpy.data.lights.new("p",'POINT'); l.color=c; l.energy=e; l.shadow_soft_size=r; o=bpy.data.objects.new("p",l); o.location=loc; bpy.context.scene.collection.objects.link(o); return l
def cruz(x,y,z,s=1):
    box((.09*s,.06,.6*s),(x,y,z),'#7B4A2B',.02); box((.36*s,.06,.09*s),(x,y,z+.1*s),'#7B4A2B',.02)
def reloj(x,y,z,s=.42):
    cone(s,s,.1,(x,y,z),'#7B4A2B',rot=(R(90),0,0),seg=48); cone(s*.86,s*.86,.12,(x,y,z),'#FFF8EA',rot=(R(90),0,0),seg=48)
    for q in range(12): a=q*math.pi/6; box((.03,.02,.07),(x+s*.72*math.sin(a),y-.07,z+s*.72*math.cos(a)),'#2A2230',0,None,(0,a,0))
    box((.05*s*2,.02,s*.45),(x,y-.08,z-s*.2),'#2A2230',.005); box((.035*s*2,.02,s*.65),(x,y-.09,z+s*.3),'#C8302A',.005)
def plato(x,y,z=.86,lleno=True,parent=None):
    cone(.17,.27,.05,(x,y,z),'#FFFFFF',parent,seg=40)
    if lleno: ball(.17,(x,y,z+.03),'#C8643A',parent,(1,1,.35)); ball(.07,(x+.06,y-.05,z+.08),'#E8C25A',parent); ball(.05,(x-.07,y,z+.08),'#5DA84F',parent)
def mesa(n=None,plato2=True):
    cone(1.05,1.05,.08,(0,0,.8),'#A86B3C',seg=48); cone(.12,.2,.78,(0,0,.4),'#7B4A2B'); cone(1.07,1.07,.02,(0,0,.845),'#F3E3E8',seg=48)
    plato(-.55,-.25); 
    if plato2: plato(.55,-.25,lleno=False)
    cone(.05,.05,.28,(0,.15,1.0),'#FFF6DC'); v=ball(.06,(0,.15,1.2),'#FFD070',sc=(.7,.7,1.5)); v.data.materials[0]=mat('#FFC050',.5,8); luz((0,.1,1.45),28)
def silla(x,y,rot=0):
    e=empty((x,y,0)); e.rotation_euler=(0,0,R(rot)); box((.55,.55,.08),(0,0,.5),'#8A5528',.03,e); box((.55,.07,.75),(0,.26,.9),'#8A5528',.03,e)
    for a in(-.22,.22):
        for b in(-.22,.22): box((.06,.06,.5),(a,b,.25),'#8A5528',.01,e)
def casa(n,noche=True,pared='#E9C9A0'):
    setup(n,'noche' if noche else 'int'); room(pared,'#A9714A')
    if noche: luz((0,-1.2,4),240); luz((2.6,-3,2.2),70,(.5,.6,1))
    cruz(-1.35,2.86,3.1,1.3)
    box((1.3,.06,.95),(0,2.88,2.3),'#8A5528',.03); box((1.12,.08,.78),(0,2.86,2.3),'#BFD8E8',.02); ball(.16,(-.16,2.8,2.35),'#C9C4C2',None,(1,.3,1)); ball(.15,(.2,2.8,2.3),'#2A1A12',None,(1,.3,1)); ball(.13,(-.16,2.76,2.31),'#E0AC82',None,(1,.3,1)); ball(.12,(.2,2.76,2.26),'#E0AC82',None,(1,.3,1))
def puerta(x,y,abierta=False):
    box((1.7,.2,3.2),(x,y,1.6),'#6B4020',.04); box((1.45,.24,3),(x,y,1.5),'#20304E' if abierta else '#A8683A',.03)
    if not abierta: ball(.07,(x+.55,y-.16,1.4),'#FFD24A')
def asientos():
    box((6,12,.1),(0,0,-.05),'#5A6478',0); box((.2,14,5),(1.9,0,2),'#C9D2DC',.02); box((6,.2,6),(0,3.2,2.5),'#C9D2DC',0)
    for y in (-1.6,.2,2):
        box((.06,1.3,1.3),(1.78,y,2.0),'#FFB070',.1)
        if y<0: continue
        box((1.2,.75,.2),(1,y,.55),'#B5303A',.08); box((1.2,.2,1.3),(1,y+.42,1.15),'#B5303A',.1); box((1.2,.75,.2),(-1.6,y,.55),'#B5303A',.08); box((1.2,.2,1.3),(-1.6,y+.42,1.15),'#B5303A',.1)
def sentado(c):
    for h in c.legs: h.rotation_euler=(R(-85),0,0)
def sc(i,n):
    if i==0:
        casa(n); mesa(); silla(-.6,.75); silla(.65,.75); c=carmen((-1.35,-.1,0),-50); c.idle(n); p=en(0,"vac"); c.pose(1,armL=(-40,14,0),armR=(-40,-14,0)); c.pose(p,head=(0,0,0)); c.pose(p+10,head=(16,0,25))
        camera([(1,(1.8,-6.4,2.6),(-.1,0,1.2)),(p,(1.0,-4.2,1.9),(.1,0,1.05)),(n,(.9,-3.2,1.8),(.4,0,.95))],34)
    elif i==1:
        casa(n); box((.95,.06,1.15),(0,.5,1.7),'#8A5528',.04); box((.78,.08,.98),(0,.47,1.7),'#8FC4E8',.02); l=luis((0,.42,.95),0,'feliz'); l.root.scale=(.52,.2,.52)
        c=carmen((-.72,-.3,0),140); c.idle(n); c.pose(1,armR=(-95,10,0)); luz((0,-1.6,2.6),60)
        camera([(1,(.9,-4.6,1.7),(-.1,.3,1.5)),(n,(.25,-3.1,1.65),(0,.4,1.6))],34)
    elif i==2:
        setup(n); town(); a=vecina((.75,-9,0),-28,'#E08A3C','#22161A','largo'); b=vecina((1.5,-8.2,0),-32,'#3D8AA8','#7A3F1A','chongo'); c=carmen((-.75,-9,0),25); c.idle(n); b.idle(n)
        for f in range(1,n,14): a.pose(f,armL=(-70,14,0),head=(0,0,-6)); a.pose(f+7,armL=(-100,14,0),head=(0,0,6))
        c.pose(n//2,head=(0,0,0)); c.pose(n//2+14,head=(20,0,15)); camera([(1,(.6,-14.4,1.9),(.2,-9,1.2)),(n,(-.4,-12.6,1.5),(-.2,-9,1.15))],33)
    elif i==3:
        setup(n,'int'); room('#F0D2A8','#A9714A'); cruz(0,2.8,3,2.6); reloj(1.5,2.85,2.7); box((2.6,2.2,.6),(-2.2,1.4,.4),'#E8A0B4',.15); box((.8,.5,.25),(-2.2,2.2,.8),'#FFFFFF',.12); luz((0,1,3.2),90)
        c=carmen((.15,.4,-.35),-32); c.pose(1,armL=(-85,-38,0),armR=(-85,38,0),head=(10,0,0)); c.pose(n//2,head=(10,0,0)); c.pose(n//2+20,head=(-14,0,0))
        camera([(1,(-.6,-5,1.4),(.1,.6,1.45)),(n,(-.5,-3.7,1.1),(.1,.8,1.45))],32)
    elif i==4:
        casa(n); mesa(); silla(.65,.75); c=carmen((-1.25,-.1,0),-45,'llanto'); c.idle(n); p=en(4,"plato")
        box((1.5,.1,1.5),(-1.9,2.92,2.0),'#16223E',.04); random.seed(3)
        for _ in range(30): box((.01,.02,.18),(-1.9+random.uniform(-.7,.7),2.85,2+random.uniform(-.6,.6)),'#8FB4E8',0)
        camera([(1,(-.4,-4.2,1.6),(-.7,0,1.2)),(p-6,(-.2,-3.8,1.6),(-.6,0,1.15)),(n,(.8,-2.7,1.5),(.45,-.1,.95))],34)
    elif i==5:
        casa(n); mesa(plato2=False); p=en(5,"tocaron"); c=carmen((.6,-1.2,0),0,'llanto'); c.idle(n); e=empty((0,-.5,.5),c.body); plato(0,0,0,False,e); c.pose(1,armL=(-55,-30,0),armR=(-55,30,0),head=(14,0,0)); c.pose(p,head=(14,0,0)); c.pose(p+8,head=(-4,0,40)); c.face('susto',p); puerta(2.3,2.7)
        camera([(1,(.2,-4.6,1.5),(.6,-1.2,1.15)),(p-1,(.4,-4.2,1.5),(.6,-1.2,1.2)),(p+6,(-.9,-5.0,1.8),(1.2,0,1.3)),(n,(-.8,-4.8,1.8),(1.3,0,1.3))],33)
    elif i==6:
        setup(n,'noche'); box((14,14,.2),(0,0,-.1),'#5A5048',0); box((5,.2,7),(-3.4,1,3.5),'#E9C9A0',0); box((5,.2,7),(3.4,1,3.5),'#E9C9A0',0); box((2,.2,3.6),(0,1,5.2),'#E9C9A0',0); box((.15,.3,3.4),(-.95,.95,1.7),'#6B4020',.02); box((.15,.3,3.4),(.95,.95,1.7),'#6B4020',.02); box((2,.3,.15),(0,.95,3.4),'#6B4020',.02)
        l=luis((0,1.6,0),0,'triste'); l.pose(1,head=(24,0,0)); p=en(6,"mam"); l.pose(p,head=(24,0,0)); l.pose(p+10,head=(-2,0,0)); l.idle(n,.01) if False else None; random.seed(1)
        for _ in range(140):
            o=box((.012,.012,.35),(0,0,0),'#9FC0EC',0); x,y=random.uniform(-2.5,2.5),random.uniform(2,6); ph=random.randint(0,15)
            for f in range(1-ph,n+16,16):
                for g,z in ((f,6),(f+15,-.5)): o.location=(x,y,z); o.keyframe_insert("location",frame=g)
        luz((.4,-1.6,2.6),130); camera([(1,(.8,-5,1.6),(0,1.2,1.5)),(p,(.3,-3.4,1.5),(0,1.5,1.35)),(n,(0,-2.2,1.45),(0,1.6,1.35))],33)
    elif i==7:
        setup(n,'int'); asientos(); p=en(7,"soñ"); l=luis((.95,.1,.28),0,'feliz'); sentado(l); l.pose(1,head=(14,0,-22)); l.pose(n,head=(18,0,-26))
        for sx in(-1,1): ball(.13,(sx*.17,-.39,.43),'#E0AC82',l.head,(1,.55,1))
        e=empty((-.35,-.9,2.55)); e.scale=(.001,)*3; e.keyframe_insert("scale",frame=p); e.scale=(1,)*3; e.keyframe_insert("scale",frame=p+12)
        for dx,dz,r in ((-.55,0,.5),(0,.15,.62),(.55,0,.5),(0,-.2,.55)): ball(r,(dx,.3,dz),'#FFFFFF',e,(1,.4,.85))
        for dx,dz,r in ((.55,-.62,.12),(.75,-.85,.08)): ball(r,(dx,.2,dz),'#FFFFFF',e)
        cone(.5,.5,.06,(0,-.05,-.18),'#A86B3C',e,seg=40); cone(.06,.1,.3,(0,-.05,-.35),'#7B4A2B',e); plato(0,-.12,-.1,True,e); luz((-.5,-3,3),120)
        for f in range(1,n,5): bpy.context.scene.objects[l.root.name].location.z=.28+.015*((f//5)%2); l.root.keyframe_insert("location",frame=f)
        camera([(1,(-.6,-4.6,2),(.4,0,1.6)),(n,(-.4,-3.9,2.0),(.3,0,1.75))],31)
    elif i==8:
        p=en(8,"misma"); setup(n,'int'); asientos(); reloj(-.1,.6,2.3,.55); l=luis((.95,-.2,.28),-12,'susto'); sentado(l); l.pose(1,head=(0,0,20)); luz((-.5,-3,3),120)
        box((40,.3,40),(30,3.0,0),'#F0D2A8',0); box((20,12,.2),(30,0,-.1),'#A9714A',0); l2=luz((30,-4,2.5),80,(1,.9,.75)); cruz(30,2.8,3,2.6); c=carmen((30.1,.2,-.35),20,'triste'); c.pose(1,armL=(-85,-38,0),armR=(-85,38,0),head=(8,0,0)); luz((30,-1,3.2),200); reloj(31.3,2.8,2.9)
        camera([(1,(-.2,-4.2,1.9),(.4,0,1.7)),(p-1,(-.1,-2.6,2.0),(.2,0,1.85)),(p,(30.8,-4.4,1.5),(30.2,.2,1.4)),(n,(30.4,-3.3,1.3),(30.1,.2,1.4))],32)
    elif i==9:
        casa(n); p=en(9,"sirvi"); puerta(2.3,2.7); c=carmen((-.36,-.9,0),62,'feliz'); l=luis((.36,-.9,0),-62,'llanto')
        for q in(c,l): q.pose(1,armL=(-30,14,0),armR=(-30,-14,0)); q.pose(18,armL=(-95,-30,0),armR=(-95,30,0),head=(10,0,0))
        luz((0,-3,2.4),90); camera([(1,(1.6,-5.2,1.6),(0,-.9,1.2)),(n,(-.8,-4.1,1.5),(0,-.9,1.2))],34)
    elif i==10:
        casa(n); mesa(); silla(-.6,.75); silla(.65,.75); plato(.55,-.25,.9); c=carmen((-.95,.55,0),-25,'feliz'); l=luis((.95,.55,0),25,'feliz'); c.idle(n); l.idle(n,ph=2); luz((0,-3,2.6),90)
        camera([(1,(.3,-3.0,1.6),(.3,0,1.0)),(n,(0,-6.2,2.2),(0,.3,1.3))],34)
    else:
        casa(n); mesa(); plato(.55,-.25,.9); l=luis((1.1,.9,0),20,'feliz'); l.idle(n); c=carmen((0,-1.4,0),0,'feliz'); c.idle(n); p=en(11,"am"); c.pose(1,armL=(-75,-38,0),armR=(-75,38,0)); p=en(11,"comp"); c.pose(p,armL=(-75,-38,0),armR=(-75,38,0)); c.pose(p+10,armL=(-75,-38,0),armR=(-95,6,0)); luz((.4,-4,2.4),110)
        camera([(1,(.7,-5.4,1.5),(0,-1.4,1.2)),(n,(0,-4.5,1.4),(0,-1.4,1.2))],34)
correr(sc)
