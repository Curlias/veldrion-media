import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
def neto(loc=(0,-6,0),rot=0,face='feliz'):
    c=Char(loc,rot,skin='#C98B5E',shirt='#F2C230',pants='#3A4660',hair='#22161A',style='gorra',face=face,scale=1)
    for h in c.legs: ball(.17,(0,-.08,-.46),'#E5202A',h,(.9,1.3,.6))
    return c
def cabeza(c,keys):
    for f,k in keys: c.head.scale=(k,)*3; c.head.keyframe_insert("scale",frame=max(1,f))
def crece(c,f,k0,k1):
    cabeza(c,[(f,k0),(f+6,k1*1.08),(f+10,k1*.97),(f+14,k1)])
def cel(c): c.pose(1,armR=(-70,-15,0)); return box((.14,.05,.26),(0,-.12,-.5),'#22222A',.03,c.arms[1])
def perro(x,y,rot=0):
    e=empty((x,y,0)); e.rotation_euler=(0,0,R(rot)); C='#C8843A'
    ball(.3,(0,0,.45),C,e,(.8,1.3,.8)); ball(.22,(0,-.42,.7),C,e); ball(.08,(0,-.62,.68),'#2A1A12',e)
    for sx in(-1,1):
        ball(.09,(sx*.15,-.5,.82),'#7B4A2B',e,(.6,.5,1.4)); ball(.04,(sx*.08,-.6,.76),'#1B1420',e)
        for sy in(-1,1): cone(.07,.06,.35,(sx*.15,sy*.25,.17),C,e)
    t=empty((0,.38,.55),e); cone(.05,.02,.35,(0,.12,.12),C,t,(R(-50),0,0))
    for f in range(1,600,8): t.rotation_euler=(0,0,R(30)); t.keyframe_insert("rotation_euler",frame=f); t.rotation_euler=(0,0,R(-30)); t.keyframe_insert("rotation_euler",frame=f+4)
    return e
Y0=56
def frente(n):
    calle(n); house(0,Y0,0,'#F29CB0','#7A4E9B'); tree(-3.2,Y0-1,.8); tree(3.4,Y0-.5,.75)
def sc(i,n):
    if i==0:
        calle(n); t=neto(face='feliz'); t.idle(n); p=en(0,'presumes'); g=en(0,'globo')
        cabeza(t,[(1,1.0),(p,1.0)]); crece(t,p+4,1.0,1.6); crece(t,g,1.6,2.2)
        a=nino((-1.5,-7,0),25,'susto','#F26FA0',.64,'largo'); a.idle(n); senala(a,g,1); risa(a,g,n)
        camera([(1,(.3,-9.2,2.1),(0,-6,2.0)),(n,(.3,-10.6,2.6),(0,-6,2.6))],30)
    elif i==1:
        calle(n); t=neto((0,-6,0),0,'feliz'); t.idle(n); p=en(1,'enseñó'); cabeza(t,[(1,1.0)]); crece(t,p,1.0,1.4)
        t.pose(1,armR=(-20,-14,0)); t.pose(p,armR=(-35,-40,0))
        g=[mujer((-1.6,-7.4,0),30,'susto','#3D8AA8'),viejito((1.6,-7.4,0),-30,'susto'),nino((.9,-8.2,0),-10,'feliz','#5DBB46')]
        for k,c in enumerate(g): c.idle(n,ph=k); c.pose(p,head=(18,0,0))
        camera([(1,(.2,-10.8,.9),(0,-6,.5)),(p,(.2,-10.4,1.4),(0,-6,1.2)),(n,(.3,-11.2,2.2),(0,-6.2,2.0))],30)
    elif i==2:
        calle(n); t=neto((0,-6,0),0,'feliz'); t.idle(n); ph=cel(t); cabeza(t,[(1,1.4)])
        for w,a,b in (('celular',1.4,1.7),('novia',1.7,2.0),('perro',2.0,2.4)): crece(t,en(2,w),a,b)
        nv=mujer((-1.3,-6.3,0),20,'nervioso','#F26FA0'); mostrar(nv.root,en(2,'novia')); nv.idle(n)
        pe=perro(1.3,-6.4,-20); mostrar(pe,en(2,'perro'))
        camera([(1,(.2,-9.4,2.0),(0,-6,2.0)),(n,(.2,-11.6,2.6),(0,-6,2.4))],30)
    elif i==3:
        frente(n); t=neto((0,Y0-4,0),180,'susto'); cabeza(t,[(1,2.5)]); q=en(3,'puerta')
        r=t.root
        for f,y in ((1,Y0-4.2),(q,Y0-2.55),(q+4,Y0-2.85),(q+8,Y0-2.55),(q+12,Y0-2.9),(n,Y0-3.0)): r.location=(0,y,0); r.keyframe_insert("location",frame=f)
        for f in range(1,q,4): t.pose(f,armL=(20,30,0),armR=(-20,-30,0)); t.pose(f+2,armL=(-20,30,0),armR=(20,-30,0))
        a=nino((2.2,Y0-5,0),40,'feliz','#F26FA0',.64,'largo'); a.idle(n); senala(a,1,1); risa(a,q,n)
        camera([(1,(3.2,Y0-6.6,2.0),(0,Y0-2.4,2.0)),(n,(3.8,Y0-7.6,2.4),(0,Y0-2.4,2.2))],30)
    elif i==4:
        calle(n,'tarde'); t=neto((0,-6,0),0,'triste'); t.idle(n,amp=.01); cabeza(t,[(1,2.5)])
        for f in range(1,n,30): cabeza(t,[(f,2.5),(f+15,2.42)])
        g=[nino((-1.6,-7.4,0),30,'feliz','#5DBB46'),nino((1.6,-7.4,0),-30,'feliz','#F26FA0',.62,'largo')]
        for k,c in enumerate(g): c.idle(n,ph=k); senala(c,1,1 if k==0 else -1); risa(c,6+k*3,n)
        camera([(1,(.2,-12.2,2.8),(0,-6,2.4)),(n,(.2,-10.2,2.5),(0,-6,2.5))],30)
    elif i==5:
        calle(n); t=neto((.6,-6,0),-20,'nervioso'); t.idle(n); cabeza(t,[(1,2.5)])
        pr=nino((-1.0,-5.4,0),25,'malo','#3D8AA8',.7); pr.walk(min(n,40),(-3.5,-4.8,0),(-1.0,-5.4,0)); senala(pr,en(5,'primo'),1)
        t.pose(en(5,'perdón'),armR=(-30,-10,0),armL=(-30,10,0),head=(10,0,0))
        camera([(1,(-.2,-10.6,2.4),(.2,-6,2.2)),(n,(.0,-9.8,2.3),(.3,-6,2.3))],30)
    else:
        calle(n); t=neto((0,-6,0),0,'susto'); t.idle(n); q=en(6,'golpe'); p=en(6,'pum')
        cabeza(t,[(1,2.5),(q,2.5),(q+4,.75),(q+8,1.15),(q+12,.95),(q+16,1.0)]); t.face('feliz',p+6)
        g=[nino((-1.5,-7.2,0),30,'feliz','#5DBB46'),mujer((1.6,-7.2,0),-30,'feliz','#F26FA0')]
        for k,c in enumerate(g): c.idle(n,ph=k); brazos_arriba(c,p,n)
        camera([(1,(.2,-11.0,2.6),(0,-6,2.4)),(q+6,(.2,-9.8,2.0),(0,-6,1.7)),(n,(.2,-9.4,1.9),(0,-6,1.6))],30)
correr(sc)
