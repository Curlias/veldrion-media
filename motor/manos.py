import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
ORO='#FFD27A'
def lety(loc=(0,0,0),rot=0,face='feliz'): return vestir(Char(loc,rot,skin='#C98B5E',hair='#2A1A12',style='chongo',face=face),'#5B7DB0','#F4EDE4')
def vale(loc=(0,0,0),rot=0,face='feliz'): return nino(loc,rot,face,'#F26FA0',.6,'largo')
def brillan(c,f=1,e=60,k=1.0):
    for a in c.arms:
        b=ball(.16*k,(0,-.01,-.42),ORO,a); b.data.materials[0]=mat(ORO,.3,9)
        l=luz((0,0,0),e,(1,.8,.45),.15); o=[q for q in bpy.data.objects if q.data==l][0]; o.parent=a; o.location=(0,-.2,-.45)
        if f>1:
            mostrar(b,f); l.energy=0; l.keyframe_insert("energy",frame=1); l.keyframe_insert("energy",frame=f); l.energy=e; l.keyframe_insert("energy",frame=f+6)
def cocina(n):
    setup(n,'noche'); room('#E9C9A0','#8E6244'); luz((0,-1.5,3.6),40,(1,.8,.6)); luz((2.6,-3,2.2),25,(.5,.6,1))
    ventana(-1.6,2.86,2.0,1.1,1.0,'#141B3A'); cruz(1.2,2.86,2.6,1.0)
    box((1.8,1.0,.08),(0,.9,.82),'#A86B3C',.02)
    for a in(-.8,.8):
        for b in(.5,1.3): box((.07,.07,.8),(a,b,.4),'#7B4A2B',.01)
    cone(.05,.05,.25,(.6,1.1,.98),'#FFF6DC'); v=ball(.05,(.6,1.1,1.16),'#FFC050',sc=(.7,.7,1.5)); v.data.materials[0]=mat('#FFC050',.5,8); luz((.6,1.0,1.4),15)
def muneca(x,y,z,f=1,step=0,parent=None,s=1):
    e=empty((x,y,z),parent); e.scale=(s,)*3
    ps=[cone(.16,.09,.3,(0,0,.15),'#E8604A',e,seg=12),ball(.1,(0,0,.38),'#F2D3B0',e),
        ball(.11,(0,.02,.42),'#5A3A22',e,(1.05,1,.8)),box((.1,.25,.08),(-.14,0,.22),'#5DBB46',.03,e,(0,R(-30),0)),box((.1,.25,.08),(.14,0,.22),'#3D8AA8',.03,e,(0,R(30),0)),
        box((.08,.06,.08),(0,-.16,.18),'#F2C230',.03,e)]
    for sx in(-1,1): ball(.014,(sx*.035,-.095,.4),'#1B1420',e)
    if step:
        for k,p in enumerate(ps): aparece(p,f+k*step,1,6)
    return e
def sc(i,n):
    if i==0:
        cocina(n); l=lety((0,1.55,0),0,'feliz'); l.idle(n); brillan(l,1,70)
        cone(.28,.25,.35,(0,.9,1.03),'#5A5F6A',seg=24)
        for g in range(1,n,10): l.pose(g,armL=(-60,10,10),armR=(-60,-10,-10)); l.pose(g+5,armL=(-55,-5,-10),armR=(-55,5,10))
        camera([(1,(0,-.5,1.25),(0,1.0,.95)),(n,(-.4,-3.6,2.0),(0,1.2,1.3))],30)
    elif i==1:
        calle(n,'dia'); l=lety((-.3,-5,0),0,'feliz'); l.idle(n); brillan(l,1,30)
        box((1.3,.7,.6),(-.3,-5.8,.3),'#B9C6CC',.04); box((1.1,.5,.1),(-.3,-5.8,.61),'#8FB8E0',.02)
        for g in range(1,n,8): l.pose(g,armL=(-70,0,0),armR=(-70,0,0)); l.pose(g+4,armL=(-55,0,0),armR=(-55,0,0))
        tube([(-2.6,-4.6,2.0),(2.4,-4.6,2.0)],.015,'#EEEEEE',None)
        for k,x in enumerate((-2.2,-1.5,-.8,.8,1.5,2.1)): box((.5,.05,.6),(x,-4.6,1.65),('#E5202A','#F2C230','#3D8AA8','#FFFFFF','#5DBB46','#F26FA0')[k],.03)
        tn=en(1,'noche'); l.face('triste',tn)
        camera([(1,(1.0,-11.0,2.6),(-.2,-5,1.4)),(n,(.6,-9.8,2.4),(-.3,-5,1.3))],30)
    elif i==2:
        cocina(n); l=lety((0,1.55,0),0,'triste'); l.idle(n); brillan(l,1,70)
        tm=en(2,'medianoche'); l.face('feliz',tm)
        for g in range(1,n,8): l.pose(g,armL=(-65,0,15),armR=(-65,0,-15)); l.pose(g+4,armL=(-75,0,5),armR=(-60,0,-25))
        muneca(-.4,.7,.86,en(2,'muñeca')-24,6)
        camera([(1,(.9,-2.2,1.7),(0,1.0,1.2)),(n,(.4,-1.6,1.55),(-.2,.8,1.05))],30)
    elif i==3:
        setup(n,'noche'); room('#C9B8E0','#8E6244'); cama(0,1.1)
        v=vale((0,0,0),0,'feliz'); acostado(v,0,1.25,.95)
        d=en(3,'despertó'); v.root.keyframe_insert("rotation_euler",frame=max(1,d-2)); v.root.rotation_euler=(R(-15),0,0); v.root.keyframe_insert("rotation_euler",frame=d+10)
        v.root.keyframe_insert("location",frame=max(1,d-2)); v.root.location=(0,1.3,.62); v.root.keyframe_insert("location",frame=d+10); v.face('susto',d)
        box((.1,.1,2.6),(1.7,2.0,1.3),'#7B4A2B',.02); box((1.2,.12,2.4),(2.4,2.9,1.2),'#FFE7A8',.01).data.materials[0]=mat('#FFE7A8',.3,3)
        l=luz((2.3,1.8,1.4),0,(1,.78,.4),.4); il=en(3,'iluminada'); l.keyframe_insert("energy",frame=max(1,il-6)); l.energy=500; l.keyframe_insert("energy",frame=il+8)
        camera([(1,(-.6,-2.4,1.9),(0,1.1,.9)),(n,(-.3,-1.6,1.7),(.2,1.3,1.0))],30)
    elif i==4:
        cocina(n); l=lety((0,1.55,0),0,'triste'); l.idle(n); brillan(l,1,110,1.25)
        for g in range(1,n,8): l.pose(g,armL=(-65,0,15),armR=(-65,0,-15)); l.pose(g+4,armL=(-75,0,5),armR=(-60,0,-25))
        muneca(0,.75,.86); v=vale((-1.4,-.4,0),-30,'susto'); v.idle(n)
        camera([(1,(-1.7,-3.4,1.5),(-.5,.8,1.1)),(en(4,'ojos'),(-1.2,-1.2,1.6),(0,1.3,1.6)),(n,(-.7,-.4,1.75),(0,1.5,1.8))],30)
    elif i==5:
        cocina(n); l=lety((.5,.0,0),-90,'feliz'); l.idle(n); brillan(l,1,90)
        v=vale((-.7,0,0),90,'feliz'); v.idle(n,ph=1)
        l.pose(1,armL=(-45,0,0),armR=(-45,0,0)); v.pose(1,armL=(-85,0,0),armR=(-85,0,0))
        d=en(5,'dijo'); l.face('llanto',d)
        muneca(0,.75,.86)
        camera([(1,(0,-4.4,1.6),(0,0,1.15)),(n,(0,-3.6,1.5),(0,0,1.2))],30)
    else:
        calle(n,'noche'); bpy.data.objects
        l=lety((.5,-4.2,0),-20,'feliz'); v=vale((-.2,-4.3,0),20,'feliz'); l.idle(n); v.idle(n,ph=1); brillan(l,1,120)
        l.pose(1,armL=(-70,0,-30),armR=(-70,0,30)); v.pose(1,armL=(-120,0,0),armR=(-120,0,0))
        muneca(.2,-.45,.4,parent=v.body,s=1.4)
        for k in range(10): luz((random.uniform(-6,6),random.uniform(-2,20),2.2),40,(1,.8,.45),.3)
        camera([(1,(0,-7.0,1.6),(.1,-4.2,1.3)),(n,(0,-10.5,3.8),(.1,-3.5,1.4))],30)
correr(sc)
