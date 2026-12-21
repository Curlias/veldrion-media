import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klib import *
def chole(loc=(0,0,0),rot=0,face='triste'): return vestir(Char(loc,rot,skin='#D9A074',hair='#E4E0DC',style='chongo',face=face,scale=.95,glasses=True),'#3F8F7A','#F4EDE4')
def tono(loc=(0,0,0),rot=0,face='malo'): return Char(loc,rot,skin='#D9A074',shirt='#22222A',pants='#3A4660',hair='#22161A',style='fleco',face=face,scale=1.12)
def calle(n):
    setup(n,'noche'); town(); luz((-2.5,-10.5,3),300); luz((1.5,-12.5,3.4),160)
def patea(c,n):
    for f in range(8,n,18): c.pose(f,body=(0,0,0)); c.pose(f+6,body=(22,0,0)); c.pose(f+12,body=(0,0,0))
def sc(i,n):
    P='#D8C0A0'
    if i==0:
        calle(n); moto(.1,-9.2,8); t=tono((-.5,-8.6,0),-10); patea(t,n); camera([(1,(2.4,-14.5,3),(0,-9,1)),(n,(.5,-12.4,1.4),(-.1,-9,1.1))],33)
    elif i==1:
        calle(n); t=tono((0,-9,0),0); t.idle(n); amigo(-1.2,-8,10,'#8C4FD0').idle(n); amigo(1.2,-8,-10,'#C8302A').idle(n); p=en(1,"abuelita"); c=chole((30.2,0,0),-15,'feliz'); box((14,.2,8),(30,2,3),P,0); box((14,12,.2),(30,0,-.1),'#A9714A',0); ch=nino((29.5,-.2,0),15,'feliz','#22222A'); luz((30,-2.4,3),240); cruz(30.9,1.85,2.9)
        camera([(1,(1,-13.4,1.6),(0,-9,1.3)),(p-1,(.3,-12.4,1.5),(0,-9,1.3)),(p,(30.3,-4.4,1.5),(29.95,0,1.2)),(n,(30,-3.7,1.4),(29.95,0,1.2))],33)
    elif i==2:
        casa(n,pared=P); puerta(2.2,2.7); cama(-2,1.4); c=chole((0,.1,-.3),-10); manos(c); c.idle(n,.01); t=tono((1.6,1.5,0),150); p=en(2,"ella"); t.walk(p,(1.2,.9,0),(2.2,2.4,0)); t.root.location=(2.2,9,0); t.root.keyframe_insert("location",frame=p+2); camera([(1,(.5,-5.4,1.8),(.8,.5,1.3)),(p,(.3,-4.6,1.6),(.5,.3,1.2)),(n,(0,-3,1.1),(0,.1,1.1))],33)
    elif i==3:
        casa(n,pared=P); t=tono((.6,-.4,0),-45); c=chole((-.7,-.4,0),45); p=en(3,"deja"); t.pose(p,armL=(0,14,0)); t.pose(p+6,armL=(-120,30,0),armR=(-100,-40,0))
        for f in range(p+8,n,10): t.pose(f,body=(6,0,0)); t.pose(f+5,body=(-4,0,0))
        luz((0,-3,2.6),80); camera([(1,(-.4,-4.8,1.6),(0,-.4,1.3)),(n,(-.6,-3.3,1.4),(.35,-.4,1.4))],33)
    elif i==4:
        casa(n,pared=P); t=tono((.55,-.4,0),-45,'nervioso'); c=chole((-.55,-.4,0),45,'feliz'); c.pose(6,armL=(0,14,0)); c.pose(18,armL=(-85,14,0)); t.pose(6,armR=(0,-14,0)); t.pose(18,armR=(-85,-14,0)); medalla(-.02,-.75,.95,.11); luz((0,-3,2.6),80); p=en(4,"dios"); camera([(1,(.1,-2.6,1.2),(0,-.6,1.0)),(int(n*.4),(0,-3.6,1.4),(0,-.5,1.2)),(n,(.4,-3.2,1.4),(-.4,-.4,1.35))],33)
    elif i==5:
        casa(n,pared=P); mesa(plato2=False); puerta(2.2,2.7); p=en(5,"mesa"); e=empty((1.2,.6,1.8)); medalla(0,0,0,.12,e)
        for f,l in ((1,(1.1,.4,1.5)),(p,(.5,0,1.7)),(p+8,(.35,-.5,.92))): e.location=l; e.keyframe_insert("location",frame=f)
        e.rotation_euler=(R(-75),0,0); t=tono((1.4,.5,0),30); t.walk(n,(1.3,.6,0),(2.2,2.3,0)); luz((0,-3,2.6),70); camera([(1,(.2,-4.8,1.9),(.8,.4,1.3)),(p+10,(.2,-3.6,1.7),(.6,.1,1.1)),(n,(.3,-2.3,1.5),(.35,-.4,.95))],33)
    elif i==6:
        calle(n); moto(.1,-9.2,8); t=tono((-.5,-8.6,0),-10); patea(t,n); p=en(6,"cansaron"); a=amigo(-2,-7.5,0,'#8C4FD0'); b=amigo(2,-7.5,0,'#C8302A')
        for q,x in((a,-2),(b,2)):
            q.root.keyframe_insert("location",frame=p); q.root.rotation_euler[2]=R(0); q.root.keyframe_insert("rotation_euler",frame=p-4); q.root.rotation_euler[2]=R(180); q.root.keyframe_insert("rotation_euler",frame=p+4); q.root.location=(x,4,0); q.root.keyframe_insert("location",frame=n+10)
        camera([(1,(1.4,-12.6,1.8),(0,-9,1.1)),(p,(.6,-12.8,1.7),(0,-8.8,1.2)),(n,(-.2,-13.6,2.2),(0,-8,1.3))],33)
    elif i==7:
        casa(n,pared=P); p=en(7,"teléfono"); t=tono((0,-.6,0),0,'malo'); t.idle(n); t.face('susto',p); box((.5,.45,.75),(.95,0,.4),'#7B4A2B',.04); e=empty((.95,0,.86)); box((.36,.28,.14),(0,0,0),'#C8302A',.05,e); box((.46,.12,.1),(0,0,.13),'#C8302A',.05,e)
        for f in range(p,n,3): e.rotation_euler=(0,R(7 if (f//3)%2 else -7),0); e.keyframe_insert("rotation_euler",frame=f)
        t.pose(p+8,armR=(0,-14,0)); t.pose(p+20,armR=(-150,20,0)); t.pose(p+20,head=(0,0,0)); t.pose(p+34,head=(18,0,0)); luz((0,-3.4,2.6),70); camera([(1,(.6,-5,1.7),(.2,-.4,1.3)),(p,(.5,-4.2,1.5),(.4,-.3,1.2)),(n,(0,-3.1,1.4),(.1,-.5,1.35))],33)
    elif i==8:
        calle(n); e=moto(.1,-9.2,8); t=tono((-.5,-8.6,0),-10,'nervioso'); p=en(8,"prend"); t.face('susto',p); t.pose(1,armL=(-75,-20,0),armR=(-75,-20,0))
        for f in range(p,n,2): e.location.z=.02*((f//2)%2); e.keyframe_insert("location",frame=f)
        l=luz((.9,-9.7,1.1),0); l.keyframe_insert("energy",frame=p-1); l.energy=140; l.keyframe_insert("energy",frame=p+2); camera([(1,(1.6,-12.6,1.8),(0,-9,1.1)),(n,(.6,-11.9,1.4),(0,-9,1.2))],33)
    elif i==9:
        calle(n); moto(.1,-9.2,8); t=tono((-.6,-8.4,0),-10,'susto'); o=medalla(.62,-9.75,1.02,.14); l=luz((.62,-10.6,1.4),30,(1,.85,.4)); camera([(1,(.3,-12.2,1.5),(.1,-9.2,1.2)),(n,(.66,-11.1,1.25),(.5,-9.6,1.13))],33)
    elif i==10:
        casa(n,pared=P); cama(0,1.2); c=chole((0,0,0),0,'feliz'); acostado(c,0,.75,.98); box((1.28,1.2,.3),(0,.55,1.0),'#E8A0B4',.14)
        for sx in(-1,1): ball(.135,(sx*.17,-.39,.43),'#D9A074',c.head,(1,.55,1))
        for sx in(-.07,.07): ball(.12,(sx,.95,1.28),'#D9A074')
        t=tono((-1.35,.6,0),-70,'llanto'); t.idle(n,.01); luz((-.4,-2.4,3),110); luz((0,1.6,2.9),50,(1,.9,.6)); camera([(1,(.8,-4.2,2.6),(-.3,.7,1.1)),(n,(.1,-2.6,2.7),(-.2,1,1.1))],33)
    else:
        casa(n,pared=P); c=chole((-.3,-1.4,0),8,'feliz'); t=tono((.55,-1.1,0),-8,'feliz'); t.idle(n,ph=2); c.idle(n); p=en(11,"comp"); manos(c); manos(c,p); c.pose(p+10,armL=(-95,-6,0)); luz((.4,-4,2.4),120); camera([(1,(.7,-5.6,1.5),(.1,-1.3,1.25)),(n,(.1,-4.6,1.4),(.1,-1.3,1.25))],34)
correr(sc)
