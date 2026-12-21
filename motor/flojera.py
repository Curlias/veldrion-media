import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
def tono(loc=(0,-6,0),rot=0,face='feliz'): return Char(loc,rot,skin='#C98B5E',shirt='#F2C230',pants='#2B3A67',hair='#22161A',style='gorra',face=face,scale=1)
def sala(n):
    casa(n,False,'#BFE0D0'); sillon_suelo(0,1.9,0,'#8C4FD0'); box((1.2,.7,.5),(2.2,0,.25),'#7B4A2B',.03); tele(2.2,.1,1.1,False)
def sentar(c,z=.05): sentado(c); c.root.location.z=z
def mama(loc,rot,face='malo'): return mujer(loc,rot,face,'#E8604A','#3A2418','chongo')
def sc(i,n):
    if i==0:
        calle(n); t=tono((0,-5,0),0,'feliz'); sillon(t); t.walk(n,(0,-4,0),(0,-7.6,0))
        g=[Char((-1.6,-8,0),35,shirt='#3D8AA8',style='largo',hair='#3A2418',face='susto'),viejito((-2.6,-7.0,0),45,'susto')]
        for k,c in enumerate(g): c.idle(n,ph=k); senala(c,1,1 if k==0 else -1)
        camera([(1,(4.6,-9.4,2.2),(-.4,-5.4,1.5)),(n,(4.2,-10.6,2.1),(-.4,-7.0,1.5))],30)
    elif i==1:
        sala(n); t=tono((0,1.5,0),0,'feliz'); sentar(t); s=sillon(t)
        p=en(1,'pegado'); t.root.keyframe_insert("location",frame=p-10); t.root.location=(0,-.4,0); t.root.keyframe_insert("location",frame=p+6)
        for h in t.legs: h.keyframe_insert("rotation_euler",frame=p-10); h.rotation_euler=(0,0,0); h.keyframe_insert("rotation_euler",frame=p+6)
        mostrar(s,p-10); t.face('susto',p)
        # el sillón de la sala desaparece cuando se le pega
        for o in bpy.data.objects:
            if o.type=='EMPTY' and o.parent is None and abs(o.location.y-1.9)<.01: o.keyframe_insert("scale",frame=p-11); o.scale=(0,0,0); o.keyframe_insert("scale",frame=p-10)
        camera([(1,(1.8,-4.6,1.8),(0,1.2,1.1)),(n,(2.6,-3.8,2.0),(0,.2,1.3))],30)
    elif i==2:
        calle(n); t=tono((0,-6,0),0,'feliz'); sillon(t); t.idle(n)
        b=ball(.22,(0,-7,.22),'#FFFFFF'); k=nino((1.0,-8.8,0),150,'feliz','#E8604A',.7); k.idle(n,ph=1)
        q=en(2,'juega')
        for f in range(q,n,24):
            b.location=(.2,-6.6,.22); b.keyframe_insert("location",frame=f); b.location=(.5,-7.7,.9); b.keyframe_insert("location",frame=f+6); b.location=(.9,-8.4,.22); b.keyframe_insert("location",frame=f+12)
            b.location=(.5,-7.5,.9); b.keyframe_insert("location",frame=f+18)
            t.pose(f,body=(0,0,0)); t.pose(f+3,body=(R(-12),0,0)); t.pose(f+8,body=(0,0,0))
        for sx in(-1,1):
            for z in(0,): mochila=None
        camera([(1,(-2.6,-12.4,2.2),(.3,-7.2,1.1)),(n,(-2.2,-11.8,2.1),(.3,-7.2,1.1))],28)
    elif i==3:
        calle(n,'tarde'); t=tono((0,-6,0),0,'feliz'); sillon(t); t.idle(n); senala(t,1,1)
        for f in range(1,n,20): t.pose(f,armR=(-95,-5,0)); t.pose(f+10,armR=(-85,-5,0))
        camera([(1,(.6,-9.2,2.0),(0,-6,1.9)),(n,(.5,-8.6,2.0),(0,-6,2.0))],30)
    elif i==4:
        sala(n); t=tono((0,1.5,0),0,'feliz'); sentar(t); sillon(t); t.idle(n)
        m=mama((-1.6,-.2,0),-60,'malo'); m.idle(n,ph=1); senala(m,1,1); bolsa=ball(.38,(-2.2,.4,.35),'#1B1B24',sc=(1,1,1.2))
        camera([(1,(-.2,-6.4,2.2),(-.7,.7,1.2)),(n,(0,-5.6,2.2),(-.7,.7,1.3))],30)
    elif i==5:
        sala(n); t=tono((0,1.5,0),0,'feliz'); sentar(t); sillon(t); t.idle(n)
        p=en(5,'levantó'); t.root.keyframe_insert("location",frame=p); t.root.location=(0,1.0,0); t.root.keyframe_insert("location",frame=p+8)
        for h in t.legs: h.keyframe_insert("rotation_euler",frame=p); h.rotation_euler=(0,0,0); h.keyframe_insert("rotation_euler",frame=p+8)
        q=en(5,'miró'); t.pose(1,head=(0,0,0)); t.pose(q,head=(0,0,R(0)+35))
        m=mama((-1.6,-.2,0),-60,'malo'); m.idle(n,ph=1)
        camera([(1,(.6,-3.4,1.8),(0,1.2,1.6)),(n,(.4,-2.6,1.9),(0,1.0,1.9))],30)
    else:
        sala(n); t=tono((0,1.0,0),0,'susto'); sillon(t); t.idle(n); p=en(6,'salió')
        e=empty((0,0,HT+.1),t.head); s2=empty((0,0,0),e); box((1.5,.6,.35),(0,0,.2),'#3D8AA8',.12,s2); box((1.5,.3,1.0),(0,.3,.6),'#3D8AA8',.14,s2)
        for sx in(-1,1): box((.3,.7,.6),(sx*.78,0,.35),'#3D8AA8',.12,s2)
        aparece(e,p,.8,10)
        m=mama((-1.6,-.2,0),-60,'susto'); m.idle(n,ph=1); m.pose(p,armL=(-160,0,0)); m.pose(1,armL=(-10,10,0)); m.pose(p-1,armL=(-10,10,0))
        camera([(1,(0,-4.6,2.4),(-.7,.8,1.9)),(n,(.2,-5.6,2.6),(-.7,.8,2.0))],30)
correr(sc)
