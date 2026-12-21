import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klib import *
H='#4A2C1C'
def lupe(loc=(0,0,0),rot=0,face='nervioso'):
    c=vestir(Char(loc,rot,skin='#E0AC82',hair=H,style='largo',face=face),'#7A4E9B','#F4EDE4')
    m=empty((0,.35,1.75),c.root); box((.78,.26,1),(0,0,-.5),H,.12,m); m.scale.z=1.6
    t=empty((0,.45,.04),c.root); box((.7,1,.08),(0,.5,0),H,.04,t); t.scale.y=.01
    return c,m,t
def crece(o,ax,keys):
    for f,v in keys: setattr(o.scale,ax,v); o.keyframe_insert("scale",frame=f)
def susurra(a,f0,f1):
    for f in range(f0,f1,12): a.pose(f,head=(0,-20,25),armR=(-100,-60,0)); a.pose(f+6,head=(0,-14,20))
def calle(n,c='dia'): setup(n,c); town()
def sc(i,n):
    if i==0:
        calle(n); a=mujer((-.6,-6,0),-40,'feliz','#5DA0D0'); susurra(a,1,n)
        b=vestir(Char((.5,-6.2,0),30,skin='#D9A074',hair='#3A2418',style='largo',face='feliz'),'#F2C230','#F4EDE4'); b.idle(n)
        m=empty((0,.35,1.75),b.root); box((.78,.26,1),(0,0,-.5),'#3A2418',.12,m); p=en(0,'chisme'); crece(m,'z',[(1,.2),(p,.2),(p+30,1.7),(n,1.9)])
        camera([(1,(.3,-10.5,1.8),(0,-6,1.5)),(n,(.8,-9.5,1.6),(.3,-6,1.3))],30)
    elif i==1:
        calle(n); c,m,t=lupe((0,-6,0),0,'feliz'); c.idle(n); t.scale.y=.6
        camera([(1,(3.6,-8.6,2.2),(0,-5.6,1.8)),(n,(4.2,-8.0,.6),(0,-4.8,.3))],30)
    elif i==2:
        calle(n); c,m,t=lupe((0,-4,0),0,'feliz'); c.walk(n,(-3.2,-2,0),(-3.2,-7,0)); crece(t,'y',[(1,2),(n,7)])
        for k in range(8): ball(.08,(-3.2+random.uniform(-.6,.6),-6-random.uniform(0,4),.06),'#B5A890')
        camera([(1,(1.6,-5.4,1.3),(-3.2,-3.6,.7)),(n,(1.6,-9.6,1.2),(-3.2,-5.6,.6))],30)
    elif i==3:
        calle(n,'tarde'); c,m,t=lupe((.5,-6,0),25,'feliz'); t.scale.y=2; v=mujer((-.6,-6.2,0),-35,'feliz','#5DA0D0'); susurra(v,1,n); c.idle(n)
        p=en(3,'grande'); c.face('susto',p); c.pose(p,armL=(-120,40,0),armR=(-120,-40,0))
        camera([(1,(.4,-10,1.9),(0,-6,1.7)),(n,(.6,-8.8,2.0),(.3,-6,1.9))],30)
    elif i==4:
        calle(n,'tarde'); c,m,t=lupe((0,-4,0),0,'feliz'); c.walk(n,(0,0,0),(0,-9,0)); crece(t,'y',[(1,2),(n,11)])
        for f in range(1,n,3): c.arms[0].rotation_euler.x=R(-150); c.arms[0].keyframe_insert("rotation_euler",frame=f)
        camera([(1,(3.4,-3.0,1.3),(0,-.6,1.0)),(n,(3.4,-11.6,1.3),(0,-7.6,1.0))],30)
    elif i==5:
        calle(n,'tarde'); c,m,t=lupe((0,-6,0),0,'nervioso'); c.idle(n); crece(t,'y',[(1,10),(n,14)]); crece(m,'z',[(1,1.6),(n,1.8)])
        camera([(1,(.2,-9,2.1),(0,-6,2.1)),(n,(.2,-8.3,2.05),(0,-6,2.05))],32)
    elif i==6:
        calle(n,'tarde'); c,m,t=lupe((-2.5,-4.5,0),-20,'susto'); t.scale.y=2.2; lamp(-2.7,-2.4)
        tube([(-2.7+.18*math.cos(a*.8),-2.4+.18*math.sin(a*.8),.3+a*.08) for a in range(24)],.07,H,None)
        p=en(6,'enredó'); c.walk(p,(-2.5,-3.0,0),(-2.5,-4.5,0)); c.pose(p,armL=(-90,30,0),armR=(-90,-30,0),body=(-10,0,0))
        camera([(1,(1.2,-9.6,1.8),(-2.5,-3.6,1.4)),(n,(.6,-9,1.6),(-2.5,-3.8,1.3))],30)
    elif i==7:
        calle(n,'tarde'); c,m,t=lupe((-2.5,-4.5,0),-20,'triste'); t.scale.y=2.2; lamp(-2.7,-2.4); c.idle(n); c.pose(1,armL=(-85,70,0),armR=(-85,-70,0))
        tube([(-2.7+.18*math.cos(a*.8),-2.4+.18*math.sin(a*.8),.3+a*.08) for a in range(24)],.07,H,None)
        a=nino((1.2,0,0),180,'feliz','#5DBB46'); a.walk(n,(1.2,0,0),(1.2,-8,0)); a.root.rotation_euler.z=0
        camera([(1,(.4,-10.5,1.6),(-1.6,-4,1.2)),(n,(.2,-10,1.4),(-1.8,-4.2,1.1))],30)
    else:
        calle(n,'tarde'); c,m,t=lupe((0,-6,0),0,'feliz'); c.idle(n); m.scale.z=.6; t.scale.y=.01
        e=empty((0,-.12,-.55),c.arms[1])
        for s in (-1,1): k=box((.04,.02,.32),(0,0,.12),'#C9CCD6',.01,e,(0,R(s*14),0))
        ball(.07,(-.08,0,-.04),'#E5202A',e,(1,.4,1)); ball(.07,(.08,0,-.04),'#E5202A',e,(1,.4,1))
        for f in range(1,n,16): c.pose(f,armR=(-110,-20,0)); c.pose(f+8,armR=(-90,-20,0))
        camera([(1,(.3,-9.2,1.9),(0,-6,1.6)),(n,(.4,-10.4,1.7),(0,-6,1.3))],30)
correr(sc)
