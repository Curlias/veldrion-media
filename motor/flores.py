import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
def lalo(loc=(0,-6,0),rot=0,face='triste'): return nino(loc,rot,face,'#3D8AA8',.66)
def abuelo(face='triste'):
    v=viejito((0,0,0),0,face); acostado(v,0,.45,.95); return v
def cuarto(n):
    casa(n,False,'#E8D8C0'); cama(0,1.2,'#8FB8E0'); ventana(-2.2,2.88,2.2,1.2,1.1,'#BFE8FF')
def bendice(c,f): c.pose(f-6,armR=(-20,-14,0)); c.pose(f,armR=(-110,-10,0)); c.pose(f+14,armR=(-100,-10,0))
def sc(i,n):
    if i==0:
        calle(n); m=mujer((-.7,-6,0),-40,'feliz','#F26FA0'); m.idle(n); k=lalo((.6,-6.2,0),30,'feliz'); k.idle(n,ph=1)
        p=en(0,'bendiga'); bendice(m,p); flores(k,p+6,5,dt=5)
        camera([(1,(.2,-10,2.0),(0,-6,1.5)),(n,(.4,-8.8,1.7),(.4,-6.1,1.2))],30)
    elif i==1:
        calle(n); g=[]
        for q,(x,col,st) in enumerate(((-1.2,'#F26FA0','largo'),(0,'#5DBB46','fleco'),(1.2,'#F5C518','chongo'))):
            c=nino((x,-5,0),0,'feliz',col,.64,st); c.walk(n,(x,-4,0),(x,-7.4,0)); flores(c,1,6,seed=q); g.append(c)
        camera([(1,(.3,-11.6,2.0),(0,-5.6,1.1)),(n,(.3,-11.0,1.9),(0,-7,1.1))],30)
    elif i==2:
        cuarto(n); v=abuelo('triste'); k=lalo((-1.2,.3,0),70,'triste'); k.idle(n)
        camera([(1,(-1.4,-3.6,2.4),(0,.8,1.0)),(n,(-1.0,-3.0,2.3),(-.3,.8,1.1))],30)
    elif i==3:
        cuarto(n); v=abuelo('triste'); k=lalo((-1.0,.3,0),70,'feliz'); k.idle(n); p=en(3,'dios')
        k.pose(1,armR=(-20,-14,0)); k.pose(p,armR=(-80,-10,0))
        camera([(1,(-2.4,-2.2,1.9),(-.4,.5,1.2)),(n,(-2.0,-1.6,1.8),(-.4,.5,1.2))],30)
    elif i==4:
        cuarto(n); v=abuelo('susto'); k=lalo((-1.0,.3,0),70,'feliz'); k.idle(n); k.pose(1,armR=(-80,-10,0))
        p=en(4,'flor'); fs=flores(v,p,8,dt=max(4,(n-p)//9))
        camera([(1,(.8,-2.4,2.6),(0,.6,1.1)),(n,(.6,-1.8,2.8),(0,.6,1.1))],30)
    elif i==5:
        cuarto(n); v=abuelo('llanto'); flores(v,1,8,dt=0); k=lalo((-1.0,.3,0),70,'feliz'); k.idle(n)
        h=v.arms[0]; p=en(5,'dios'); v.pose(1,armL=(0,14,0)); v.pose(p,armL=(-60,40,0))
        e=flor(k.body,(0,-.32,.3),p+12,'#E8604A',2.4)
        camera([(1,(-2.0,-2.2,2.2),(-.6,.4,1.2)),(n,(-1.8,-1.6,2.0),(-.8,.3,1.1))],30)
    elif i==6:
        calle(n); k=lalo((0,-5,0),0,'feliz'); k.walk(n,(0,-4,0),(0,-6.4,0)); flor(k.body,(0,-.32,.3),1,'#E8604A',2.4)
        g=[nino((-1.4,-7.4,0),-150,'susto','#F26FA0',.64,'largo'),nino((1.4,-7.4,0),150,'susto','#5DBB46',.64)]
        for q,c in enumerate(g): flores(c,1,3,seed=q+5); c.idle(n,ph=q)
        camera([(1,(.6,-11.4,1.9),(0,-5.2,1.0)),(n,(.4,-10.2,1.7),(0,-6.4,1.0))],30)
    else:
        calle(n,'tarde'); v=viejito((-.5,-6,0),15,'feliz'); v.idle(n); flores(v,1,5,dt=0); k=lalo((.6,-6.1,0),-15,'feliz'); k.idle(n,ph=1)
        flor(k.body,(0,-.32,.3),1,'#E8604A',2.4); v.pose(1,armR=(-60,-60,0))
        camera([(1,(.2,-9.6,1.8),(0,-6,1.3)),(n,(.2,-10.4,2.0),(0,-6,1.3))],30)
correr(sc)
