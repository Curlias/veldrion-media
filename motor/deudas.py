import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
def rafa(loc=(0,-6,0),rot=0,face='triste',sh='#5A6A7A'): return Char(loc,rot,skin='#C98B5E',shirt=sh,pants='#3A3A48',hair='#5A5A60',style='fleco',face=face,scale=1.05)
def billete(c,f):
    b=box((.3,.02,.16),(0,-.15,-.62),'#4FA35A',.01,c.arms[1]); aparece(b,f); return b
def sc(i,n):
    if i==0:
        calle(n); r=rafa((0,-5,0),0,'triste'); r.walk(n,(0,-4.5,0),(0,-7,0)); nube(r.root,(0,0,2.7),n,s=1.1,tormenta=True)
        g=[Char((-1.3,-7.2,0),35,shirt='#E8604A',style='largo',hair='#3A2418',face='feliz'),Char((1.3,-7.4,0),-35,shirt='#3D8AA8',style='gorra',hair='#22161A',face='feliz')]
        for k,c in enumerate(g): c.idle(n,ph=k); senala(c,1,1 if k==0 else -1)
        camera([(1,(1.6,-14,2.4),(0,-5.6,2.0)),(n,(1.2,-13,2.2),(0,-6.6,1.9))],30)
    elif i==1:
        calle(n)
        for k,(x,s,t) in enumerate(((-1.25,.5,False),(0,.8,False),(1.25,1.2,True))):
            c=Char((x,-6,0),0,shirt=('#3D8AA8','#8C4FD0','#5A6A7A')[k],style=('largo','fleco','gorra')[k],hair='#22161A',face=('nervioso','triste','llanto')[k]); c.idle(n,ph=k)
            nube(c.root,(0,0,2.5+s*.3),n,s=s,f=en(1,'debes')+k*8,tormenta=t)
        camera([(1,(0,-13.5,2.3),(0,-6,2.0)),(n,(.4,-12.8,2.4),(.4,-6,2.2))],30)
    elif i==2:
        calle(n,'tormenta'); r=rafa((0,-6,0),0,'llanto'); r.idle(n); nube(r.root,(0,0,2.9),n,s=1.5,tormenta=True)
        for k,x in enumerate((-2.4,-1.4,1.4,2.4)):
            c=Char((x,-7.6+abs(x)*.3,0),180+(-25 if x<0 else 25),shirt=('#E8604A','#F5C518','#3D8AA8','#5DBB46')[k],style=('largo','gorra','fleco','chongo')[k],hair='#22161A',face='malo'); c.idle(n,ph=k)
            c.pose(1,armL=(-85,70,0),armR=(-85,-70,0))
        camera([(1,(.4,-12.5,2.2),(0,-6.6,2.0)),(n,(.4,-11.2,2.3),(0,-6.4,2.3))],30)
    elif i==3:
        casa(n,False,'#E9D9B0'); silla(0,1.5,0); mesa(); r=rafa((0,1.5,.05),0,'triste','#F5C518'); sentado(r); r.idle(n)
        ball(.2,(0,0,0),'#F5C518',r.head,(1,1,.7)).location=(0,.02,HT-.03)
        nube(r.root,(0,0,2.5),n,s=.8)
        camera([(1,(.3,-4.6,2.6),(0,1.2,1.5)),(n,(.3,-3.8,2.5),(0,1.2,1.7))],30)
    elif i==4:
        calle(n); r=rafa((0,-6,0),-20,'nervioso'); r.idle(n); e=nube(r.root,(0,0,2.7),n,s=1.2)
        g=[Char((1.4,-7,0),150,shirt=('#E8604A','#3D8AA8','#5DBB46')[k],style=('largo','gorra','chongo')[k],hair='#22161A',face='malo') for k in range(3)]
        p=en(4,'pagó'); q=en(4,'peso')
        for k,c in enumerate(g):
            c.idle(n,ph=k); f=p+k*int((n-p)/3)
            hide=[o for o in bpy.data.objects if o.parent and o.parent.parent==c.root]
            c.root.location=(1.4,-7,0)
            if k: c.root.keyframe_insert("location",frame=1); c.root.location=(4,-7,0); c.root.keyframe_insert("location",frame=1); c.root.location=(4,-7,0); c.root.keyframe_insert("location",frame=f-12); c.root.location=(1.4,-7,0); c.root.keyframe_insert("location",frame=f-2)
            if k<2: c.root.keyframe_insert("location",frame=f+int((n-p)/3)-14); c.root.location=(-4,-8,0); c.root.keyframe_insert("location",frame=f+int((n-p)/3)-2)
            c.face('feliz',f+6)
            r.pose(f,armR=(-20,-14,0)); r.pose(f+5,armR=(-80,-30,0)); r.pose(f+14,armR=(-20,-14,0))
            e.scale=(1.2*(1-k*.3),)*3; e.keyframe_insert("scale",frame=f+4); e.scale=(1.2*(1-(k+1)*.3),)*3; e.keyframe_insert("scale",frame=f+12)
        camera([(1,(-1.4,-11.6,2.2),(.6,-6.4,1.9)),(n,(-1.0,-11,2.2),(.6,-6.4,1.9))],30)
    elif i==5:
        calle(n,'tarde'); r=rafa((0,-6,0),0,'triste'); r.idle(n); e=nube(r.root,(0,0,2.7),n,s=.35); p=en(5,'desapareció')
        e.keyframe_insert("scale",frame=p); e.scale=(0,0,0); e.keyframe_insert("scale",frame=p+8); r.face('feliz',p+6); brazos_arriba(r,p+10,n,12)
        camera([(1,(.3,-10.6,2.2),(0,-6,2.0)),(n,(.3,-11.6,2.6),(0,-6,2.2))],30)
    else:
        calle(n,'tarde'); r=rafa((0,-6,0),0,'feliz','#3D8AA8'); r.idle(n); senala(r,1,1)
        camera([(1,(.3,-9.8,2.0),(0,-6,1.9)),(n,(.3,-9.2,2.0),(0,-6,2.0))],30)
correr(sc)
