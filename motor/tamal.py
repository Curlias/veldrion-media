import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
HOJA='#DCC27A'
def memo(loc=(0,0,0),rot=0,face='feliz'):
    return Char(loc,rot,skin='#C98B5E',shirt='#3D8AA8',pants='#3A4660',hair='#22161A',style='fleco',face=face,scale=.82)
def tamalito(parent,loc):
    e=empty(loc,parent); ball(.12,(0,0,0),HOJA,e,(1,.75,1.7)); ball(.08,(0,-.06,.02),'#F2DFA0',e,(1,.6,1.4)); return e
def en_mano(c): c.pose(1,armR=(-60,-20,0)); return tamalito(c.arms[1],(0,-.12,-.5))
def envuelve(c,f):
    """hoja de maíz del cuerpo hasta el cuello"""
    e=empty((0,0,.15),c.body)
    cone(.5,.36,1.25,(0,0,-.05),HOJA,e,seg=9)
    for q in range(5):
        a=q*1.2566; tube([(.44*math.cos(a),.44*math.sin(a),-.66),(.36*math.cos(a),.36*math.sin(a),.55)],.025,'#B79A4E',e)
    box((.12,.05,.5),(.38,-.3,.62),HOJA,.02,e,(0,R(-25),R(20)))
    aparece(e,f,1,10)
    for a in c.arms: ocultar(a,f+4)
    return e
def cabeza(c,f):
    e=empty((0,0,.35),c.head); cone(.58,.05,1.25,(0,0,.45),HOJA,e,seg=9)
    for q in range(5):
        a=q*1.2566+.6; tube([(.52*math.cos(a),.52*math.sin(a),-.15),(.05*math.cos(a),.05*math.sin(a),1.05)],.022,'#B79A4E',e)
    aparece(e,f,1,10); return e
def brinca(c,n,a,b,f0=1,dt=10,h=.35):
    r=c.root
    for k,f in enumerate(range(f0,n+1,dt)):
        u=(f-f0)/max(1,n-f0); x=a[0]+(b[0]-a[0])*u; y=a[1]+(b[1]-a[1])*u
        r.location=(x,y,0); r.keyframe_insert("location",frame=f); r.location=(x,y,h); r.keyframe_insert("location",frame=f+dt//2)
def olla(x,y,z=0,humo=True,n=300):
    e=empty((x,y,z)); cone(.55,.48,.75,(0,0,.38),'#8A97A8',e,seg=32); cone(.58,.58,.06,(0,0,.76),'#6E7A8A',e,seg=32)
    for q in range(6): a=q*1.05; tamalito(e,(.25*math.cos(a),.25*math.sin(a),.85))
    if humo:
        for q in range(5):
            o=ball(.12,(0,0,0),'#FFFFFF',e,rough=.9); ph=q*9
            for g in range(1-ph,n+40,45):
                o.location=(-.2+q*.1,0,.9); o.scale=(.3,)*3; o.keyframe_insert("location",frame=g); o.keyframe_insert("scale",frame=g)
                o.location=(-.3+q*.15,.1,2.0); o.scale=(1.2,)*3; o.keyframe_insert("location",frame=g+44); o.keyframe_insert("scale",frame=g+44)
    return e
def cocina(n):
    setup(n,'int'); room('#F2D3A0','#B9714A'); luz((0,-1.5,4),220,(1,.85,.65))
    box((2.4,.9,1.0),(1.4,2.3,.5),'#E8E2D4',.04); box((2.4,.9,.08),(1.4,2.3,1.02),'#C8643A',.02)
    box((2.2,1.2,.1),(-1.4,.8,.9),'#A86B3C',.03)
    for a in(-2.4,-.4):
        for b in(.3,1.3): box((.08,.08,.88),(a,b,.44),'#7B4A2B',.01)
    ventana(-1.4,2.86,2.3,1.4,1.0,'#9CD8FF')
def sc(i,n):
    if i==0:
        calle(n); m=memo((0,-6,0),0,'feliz'); m.idle(n); t=en_mano(m); r=en(0,'robas'); v=en(0,'envuelves')
        m.pose(r,armR=(-120,-10,0)); m.face('susto',v)
        envuelve(m,v); ocultar(t,v)
        g=[nino((-1.5,-7.2,0),30,'feliz','#F26FA0',.6,'largo'),viejito((1.6,-7.3,0),-30,'susto',.9)]
        for k,c in enumerate(g): c.idle(n,ph=k); senala(c,v,1 if k==0 else -1)
        risa(g[0],v+4,n)
        camera([(1,(.3,-8.4,1.6),(0,-6,1.2)),(v,(.3,-9.6,1.8),(0,-6,1.2)),(n,(.3,-10.6,2.2),(0,-6,1.4))],30)
    elif i==1:
        cocina(n); olla(-1.1,.8,.95,True,n); a=abuela((1.3,1.9,0),160,'feliz','#C8643A'); a.idle(n)
        for f in range(1,n,10): a.pose(f,armR=(-70,-10,0)); a.pose(f+5,armR=(-55,-10,0))
        m=memo((.6,-1.6,0),-150,'feliz'); m.walk(min(n,45),(1.8,-2.6,0),(-.3,-.6,0)); m.root.rotation_euler=(0,0,R(-150))
        q=en(1,'aguantó'); m.pose(q,head=(-15,0,0),armR=(-80,-10,0)); m.face('malo',q)
        camera([(1,(-2.8,-4.2,2.4),(-.6,.4,1.0)),(n,(-2.2,-2.2,2.0),(-1.0,.6,1.1))],30)
    elif i==2:
        cocina(n); olla(-1.1,.8,.95,False,n); m=memo((-.3,-.5,0),-30,'malo'); m.idle(n)
        t=en_mano(m); z=en(2,'zas'); m.pose(en(2,'comió'),armR=(-150,-20,0),head=(-10,0,0))
        envuelve(m,z); ocultar(t,z); m.face('susto',z)
        camera([(1,(-2.4,-3.4,1.6),(-.4,-.4,1.1)),(z,(-2.0,-2.8,1.5),(-.3,-.4,1.0)),(n,(-2.6,-3.8,1.8),(-.3,-.4,1.0))],30)
    elif i==3:
        calle(n); m=memo((0,-6,0),0,'nervioso'); envuelve(m,1); brinca(m,n,(-1.5,-5,0),(1.2,-6.4,0))
        g=[nino((-2.2,-8,0),20,'feliz','#5DBB46'),mujer((2.3,-8,0),-20,'feliz','#F26FA0')]
        for k,c in enumerate(g): c.idle(n,ph=k); risa(c,6+k*4,n)
        camera([(1,(-1.0,-9.0,1.5),(-1,-5.4,1.0)),(n,(1.0,-9.6,1.8),(.8,-6.2,1.1))],30)
    elif i==4:
        cocina(n); olla(-1.1,.8,.95,False,n); a=abuela((.4,-.4,0),-20,'malo','#C8643A'); a.idle(n)
        for f in range(1,min(n,50),8): a.pose(f,armR=(-80,-30,0)); a.pose(f+4,armR=(-80,-5,0))
        a.pose(en(4,'quién'),armR=(-30,-10,0),armL=(-40,20,0),head=(0,0,-25))
        m=memo((1.6,-1.0,0),40,'nervioso'); envuelve(m,1); m.idle(n,amp=.05)
        camera([(1,(-.4,-4.6,1.9),(.2,-.2,1.3)),(n,(.4,-3.6,1.7),(.8,-.6,1.2))],30)
    elif i==5:
        cocina(n); a=abuela((-.6,-.4,0),40,'malo','#C8643A'); a.idle(n); m=memo((.7,-.9,0),-40,'nervioso'); envuelve(m,1); m.idle(n)
        p=en(5,'pum'); cabeza(m,p); a.face('feliz',p+6); risa(a,p+6,n); senala(a,p+6,1)
        camera([(1,(.8,-3.6,1.5),(.6,-.8,1.1)),(p,(.8,-3.2,1.5),(.6,-.8,1.2)),(n,(.4,-4.6,1.9),(.1,-.6,1.3))],30)
    else:
        calle(n,'tarde'); m=memo((0,-6,0),0,'nervioso'); envuelve(m,1); cabeza(m,1); brinca(m,n,(1.4,-5.6,0),(-.6,-6.2,0),dt=12,h=.45)
        olla(-1.6,-7.2,0,True,n)
        g=[nino((1.9,-7.6,0),-25,'feliz','#F2C230'),abuela((-2.5,-7.0,0),30,'feliz','#C8643A')]
        for k,c in enumerate(g): c.idle(n,ph=k); brazos_arriba(c,8,n) if k==0 else risa(c,4,n)
        camera([(1,(.2,-10.2,1.9),(0,-6,1.3)),(n,(.2,-11.8,2.6),(0,-6,1.5))],30)
correr(sc)
