import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
def lalo(loc=(0,-6,0),rot=0,face='malo'): return Char(loc,rot,skin='#E0AC82',shirt='#C8302A',pants='#3A3A48',hair='#5A3A28',style='calvo',face=face,scale=1.08)
def grita(c,f0,f1):
    for f in range(f0,f1,8): c.pose(f,armL=(-30,70,0),armR=(-30,-70,0),body=(R(-8),0,0)); c.pose(f+4,armL=(-60,50,0),armR=(-60,-50,0),body=(R(4),0,0))
def carro(x,y,col='#2E6FB5'):
    box((3.6,1.8,.8),(x,y,.75),col,.18)
    box((1.9,1.7,.1),(x-.2,y,1.8),col,.04)
    for dx in(-1.1,.7):
        for dy in(-.8,.8): box((.1,.1,.7),(x+dx,y+dy,1.45),col,.02)
    for dx in(-1.2,1.2):
        for dy in(-.92,.92): ball(.38,(x+dx,y+dy,.38),'#1E1E22',None,(1,.45,1))
    for dy in(-.6,.6): ball(.12,(x+1.8,y+dy,.85),'#FFE9A0',None,(.4,1,1))
def dentro(x,y,face='malo'):
    l=lalo((x-.2,y,-.4),0,face); return l
def sc(i,n):
    if i in (0,2):
        calle(n); carro(0,-6); l=dentro(0,-6); l.idle(n); grita(l,1,n); boca_burbujas(l,1,n,26,.8,1+i)
        f0=1 if i==0 else max(1,en(2,'llenó')-6)
        for k in range(8): burbujas(random.uniform(-1.1,.7),-6+random.uniform(-.7,.7),random.uniform(1.0,1.6),f0+k*3,n,7,.9,k+20*i)
        if i==0: camera([(1,(1.4,-11.5,2.6),(0,-6,1.4)),(n,(1.0,-10.2,2.4),(0,-6,1.5))],30)
        else: camera([(1,(.4,-9.6,2.0),(-.2,-6,1.4)),(n,(.6,-11.6,3.0),(-.2,-6,1.8))],30)
    elif i==1:
        calle(n)
        for k,(x,col) in enumerate(((-4.6,'#E0B030'),(0,'#2E6FB5'),(4.6,'#4FA040'),(9.2,'#E8E2D4'),(-9.2,'#C8302A'))): carro(x,-6,col)
        l=dentro(0,-6,'malo'); l.idle(n)
        for f in range(1,n,10): l.pose(f,armR=(-70,-20,0)); l.pose(f+5,armR=(-90,-20,0))
        p=en(1,'atorado'); boca_burbujas(l,p,n,6,.6,7)
        camera([(1,(3,-19,5.5),(0,-6,1.2)),(n,(1.6,-14.5,3.8),(0,-6,1.4))],30)
    elif i==3:
        casa(n,False); tele(1.4,2.7,1.7,False); sillon_suelo(-1.2,1.4,0,'#7A4E9B')
        l=lalo((-.4,.2,0),35,'feliz'); l.idle(n); p=en(3,'cayó'); l.face('malo',p); grita(l,p,n); boca_burbujas(l,p+4,n,14,.7,11)
        camera([(1,(-.6,-5.2,2.0),(.2,1.2,1.6)),(n,(-.4,-4.4,2.0),(.2,1.2,1.7))],30)
    elif i==4:
        calle(n); l=lalo((0,-6,0),0,'susto'); l.idle(n); brazos_arriba(l,1,n)
        l.root.keyframe_insert("location",frame=1); l.root.location=(0,-6,4.2); l.root.keyframe_insert("location",frame=n)
        for k in range(14): burbujas(random.uniform(-.9,.9),-6+random.uniform(-.6,.6),random.uniform(-.3,.8),1+k*2,n,8,1.4,k+40)
        boca_burbujas(l,1,n,20,.9,44)
        camera([(1,(.4,-12.6,1.8),(0,-6,1.6)),(n,(.4,-13.6,3.6),(0,-6,4.6))],30)
    elif i in (5,6):
        calle(n); l=lalo((-.9,-6,0),20,'nervioso' if i==6 else 'feliz'); l.idle(n)
        s=abuela((1.0,-6,0),-25,'malo','#6A3E8F')
        if i==5:
            s.walk(n,(4.5,-6,0),(1.0,-6,0)); l.face('nervioso',en(5,'suegra'))
            camera([(1,(.6,-12.4,2.2),(.6,-6,1.6)),(n,(.2,-11.2,2.2),(.2,-6,1.7))],30)
        else:
            s.idle(n,ph=1); p=en(6,'salió'); boca_burbujas(l,p,min(n,p+30),1,.35,51)
            camera([(1,(-.1,-10.4,2.3),(0,-6,2.0)),(n,(-.2,-9.6,2.3),(-.1,-6,2.05))],30)
    else:
        calle(n,'tarde'); l=lalo((0,-6,0),0,'feliz'); l.idle(n); senala(l,1,1); burbujas(0,-5.2,1.0,1,n,24,1.1,60)
        for f in range(1,n,20): l.pose(f,armR=(-95,-5,0)); l.pose(f+10,armR=(-85,-5,0))
        camera([(1,(.5,-10.8,2.1),(0,-6,1.9)),(n,(.4,-10,2.1),(0,-6,2.0))],30)
correr(sc)
