import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klib import *
def beto(loc=(0,0,0),rot=0,face='malo',peluca=True):
    c=Char(loc,rot,skin='#E0AC82',shirt='#C8443A',pants='#5A4A3A',hair='#E0AC82',style='calvo',face=face,scale=1.05)
    ball(.2,(0,-.47,.25),'#E4E0DC',c.head,(1.3,.5,.45))
    for sx in (-1,1): ball(.14,(sx*.42,.05,.55),'#E4E0DC',c.head,(.6,1,.8))
    t=None
    if peluca: t=empty((0,.03,.9),c.head); ball(.4,(0,0,0),'#3A2418',t,(1.2,1.15,.38)); ball(.14,(0,-.36,-.02),'#3A2418',t,(1.8,.8,.6))
    return c,t
def flota(c,keys):
    for f,z in keys: c.root.location.z=z; c.root.keyframe_insert("location",index=2,frame=f)
def bob(c,n,z,a=.12,f0=1):
    for f in range(f0,n+1,8): c.root.location.z=z+a*math.sin(f*.12); c.root.keyframe_insert("location",index=2,frame=f)
def bravo(c,f0,f1,s=8):
    for f in range(f0,f1,s): c.pose(f,armL=(-60,40,0),armR=(-60,-40,0)); c.pose(f+s//2,armL=(-110,30,0),armR=(-110,-30,0))
def cruzado(c,f=1): c.pose(f,armL=(-85,70,0),armR=(-85,-70,0))
def cuerda(c,dz,dx=0,dy=0): return tube([(0,0,.5),(dx*.5,dy*.5,(.5-dz)*.55),(dx,dy,-dz)],.022,'#C9A86A',c.root)
def calle(n,cielo='dia'): setup(n,cielo); town()
def viento(n):
    for o in bpy.data.objects:
        if o.type=='EMPTY' and o.parent is None and abs(abs(o.location.x)-4.9)<.01:
            for f in range(1,n,10): o.rotation_euler=(0,R(6*math.sin(f*.3)),0); o.keyframe_insert("rotation_euler",frame=f)
def sc(i,n):
    if i==0:
        calle(n); k=nino((0,-8,0),0,'malo','#F2C230',.62); p=en(0,'enojas'); q=en(0,'flotas')
        for f in range(1,n,6): k.pose(f,armL=(-30,20,0),armR=(-30,-20,0),body=(0,R(6),0)); k.pose(f+3,armL=(-60,20,0),armR=(-60,-20,0),body=(0,R(-6),0))
        flota(k,[(p,0),(q,1.4),(n,2.0)])
        camera([(1,(.4,-10.6,.9),(0,-8,.7)),(p,(.4,-11,1.0),(0,-8,.9)),(n,(.6,-12,1.3),(0,-8,2.4))],32)
    elif i==1:
        calle(n); random.seed(4)
        for x,y,z0,z1,c in ((-1.2,-6,.3,.6,'#5DBB46'),(1.1,-4,1.6,2.4,'#3D7BE0'),(-.2,0,4,6,'#8C4FD0')):
            g=Char((x,y,z0),0,shirt=c,face='malo',style=random.choice(('fleco','largo','chongo')),hair='#3A2418'); bravo(g,1,n,10); flota(g,[(1,z0),(n,z1)])
        camera([(1,(.5,-11,1.2),(0,-5,1.2)),(n,(.8,-13,2.2),(0,-2,4.2))],28)
    elif i==2:
        calle(n); b,t=beto((-3.6,-6,3.2),25); cruzado(b); bob(b,n,3.2); cuerda(b,3.2,-1.2,0)
        for f in range(1,n,16): b.pose(f,head=(0,0,15)); b.pose(f+8,head=(0,0,-15))
        camera([(1,(-2.0,-10.2,2.8),(-3.5,-6,3.9)),(n,(-2.8,-9.0,3.6),(-3.6,-6,4.3))],30)
    elif i==3:
        calle(n); b,t=beto((-3.4,-6,3.0),25); cruzado(b); bob(b,n,3.0,.25); cuerda(b,3.0,-1.4,.2)
        v=mujer((-2.4,-7.4,0),20,'feliz','#5DA0D0'); v.idle(n); h=viejito((-1.6,-7.2,0),-10,'feliz'); h.idle(n,ph=2)
        for f in range(1,n,14): v.pose(f,armR=(-150,-10,0)); v.pose(f+7,armR=(-120,-10,0))
        camera([(1,(.2,-12.2,1.8),(-2.6,-6.6,2.2)),(n,(.6,-12.8,2.0),(-2.8,-6.4,2.4))],28)
    elif i==4:
        calle(n,'tormenta'); viento(n); b,t=beto((-3.4,-6,3.0),25,'susto'); r=cuerda(b,3.0,-1.4,.2); p=en(4,'rompió')
        bob(b,p,3.0,.35); r.hide_render=False; r.keyframe_insert("hide_render",frame=1); r.hide_render=True; r.keyframe_insert("hide_render",frame=p)
        b.root.keyframe_insert("location",frame=p); b.root.location=(-1.8,-5.4,4.6); b.root.keyframe_insert("location",frame=n); bravo(b,p,n,6)
        camera([(1,(-1.2,-10.2,3.0),(-3.2,-6,3.5)),(n,(-.6,-10.4,3.6),(-1.9,-5.6,5.0))],28)
    elif i==5:
        calle(n,'tormenta'); b,t=beto((-1,-6,4),20,'malo'); bravo(b,1,n,6); b.root.location=(-1,-6,4); b.root.keyframe_insert("location",frame=1); b.root.location=(1,-4,11); b.root.keyframe_insert("location",frame=n)
        camera([(1,(.8,-12,3.2),(-1,-6,4.6)),(n,(2.6,-11,10.4),(1,-4,11.6))],30)
    elif i==6:
        calle(n,'tarde'); box((3,3,4.6),(3.2,-2,2.3),'#F3E3C3',.05); box((3.2,3.2,.2),(3.2,-2,4.65),'#C8643A',.03)
        ni=nino((2.6,-2.8,4.75),-60,'feliz','#F26FA0',.6,'largo'); ni.idle(n); a=en(6,'señor'); ni.pose(a,armR=(-90,-50,0))
        b,t=beto((-1.5,-5,5.4),40,'malo'); bravo(b,1,a,8); b.root.location=(-1.5,-5,5.4); b.root.keyframe_insert("location",frame=1); b.root.location=(.9,-3.6,6.0); b.root.keyframe_insert("location",frame=n)
        v=en(6,'volando'); t.keyframe_insert("location",frame=v); t.keyframe_insert("rotation_euler",frame=v); t.location=(-.9,.5,1.9); t.rotation_euler=(R(40),R(-60),0); t.keyframe_insert("location",frame=n); t.keyframe_insert("rotation_euler",frame=n)
        camera([(1,(-1.2,-11.5,5.4),(.6,-3.6,5.2)),(n,(-.2,-10.2,5.8),(1,-3.6,5.8))],30)
    elif i==7:
        calle(n,'tarde'); b,t=beto((0,-6,5),10,'susto',False); bob(b,n,5,.08); p=en(7,'tocó'); q=en(7,'carcajada')
        b.pose(1,armR=(-20,-14,0)); b.pose(p,armR=(-170,-40,0)); b.pose(q-8,armR=(-170,-40,0)); b.face('feliz',q)
        for f in range(q,n,6): b.pose(f,body=(R(8),0,0),armR=(-60,-40,0),armL=(-60,40,0)); b.pose(f+3,body=(R(-4),0,0))
        camera([(1,(.3,-9.2,5.9),(0,-6,6.0)),(n,(.3,-8.6,5.9),(0,-6,6.1))],32)
    elif i==8:
        calle(n,'tarde'); b,t=beto((0,-6,4),10,'feliz',False); p=en(8,'bajó'); flota(b,[(1,4),(p,.6),(p+14,0)])
        g=[mujer((-1.4,-7.2,0),20,'feliz','#5DA0D0'),viejito((1.4,-7.1,0),-20,'feliz'),nino((-.6,-7.8,0),10,'feliz','#F26FA0',.6,'largo')]
        for k,c in enumerate(g):
            c.idle(n,ph=k)
            for f in range(p,n,10): c.pose(f,armR=(-160,-20,0),armL=(-160,20,0)); c.pose(f+5,armR=(-120,-20,0),armL=(-120,20,0))
        camera([(1,(.4,-12,3.0),(0,-6,3.4)),(n,(.4,-11.6,1.5),(0,-6,1.3))],30)
    else:
        calle(n,'tarde'); b,t=beto((0,-6,0),10,'feliz',False); b.idle(n); b.pose(1,armL=(-150,30,0))
        ni=nino((.9,-6.4,0),-15,'feliz','#F26FA0',.6,'largo'); ni.idle(n,ph=1); v=mujer((-1.1,-5.8,0),15,'feliz','#5DA0D0'); v.idle(n,ph=2)
        e=empty((0,0,0)); ball(.36,(0,0,0),'#3A2418',e,(1.15,1.1,.32)); e.parent=b.arms[0]; e.location=(0,-.1,-.6)
        camera([(1,(.3,-9.4,1.6),(0,-6,1.3)),(n,(.4,-11.4,2.2),(0,-6,1.3))],30)
correr(sc)
