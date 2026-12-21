import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klib import *
COL=('#C8302A','#3D8AA8','#5DBB46','#E8A23A','#8C4FD0','#F26FA0','#2F7A66')
def abue(loc=(0,0,0),rot=0,face='feliz'): return abuela(loc,rot,face,'#B04A5A',.95)
def paty(loc=(0,0,0),rot=0,face='feliz'): return mujer(loc,rot,face,'#5DA0D0','#3A2418','largo')
def cobija(x,y,z,c,s=1,rot=0): return box((.9*s,.7*s,.12*s),(x,y,z),c,.05,None,(0,0,R(rot)))
def pila(x,y,k=6):
    for q in range(k): cobija(x,y,.1+q*.13,COL[q%7],1,random.uniform(-8,8))
def tejer(c,n):
    for sx in(-1,1): tube([(0,0,-.3),(sx*.12,-.25,-.62)],.012,'#D8D0C0',c.arms[0 if sx<0 else 1])
    c.pose(1,armL=(-55,-30,0),armR=(-55,30,0))
    for f in range(4,n,10): c.pose(f,armL=(-62,-26,0)); c.pose(f+5,armL=(-50,-32,0))
def sala(n): casa(n,pared='#F2D7B6'); random.seed(2); luz((0,-3,2.6),80)
def sc(i,n):
    if i==0:
        sala(n); silla(0,.2,0); a=abue((0,.15,.1),0); sentado(a); tejer(a,n); ball(.13,(.35,-.35,.62),'#F26FA0'); pila(1.3,.2,7)
        camera([(1,(.9,-2.6,1.2),(0,0,1.05)),(n,(.4,-2.0,1.15),(0,0,1.05))],32)
    elif i==1:
        sala(n); pila(-.6,0,8); pila(.6,.1,6)
        camera([(1,(1.6,-2.4,.9),(0,0,.7)),(n,(-1.4,-2.4,1.3),(0,0,.7))],32)
    elif i==2:
        sala(n); silla(0,.4,0); a=abue((0,.35,.1),0,'feliz'); sentado(a); a.pose(1,armL=(-80,-20,0),armR=(-80,20,0)); cobija(0,-.25,1.0,'#FFE08A',.45)
        ns=[nino((-1.3,-.6,0),30,'nervioso','#5DBB46',.7),nino((1.3,-.7,0),-30,'nervioso','#C8302A',.66),joven((-1.0,.7,0),40,'nervioso','#3D8AA8',False)]
        for j,c in enumerate(ns): c.idle(n,ph=j)
        camera([(1,(0,-3.8,1.5),(0,0,1.0)),(n,(0,-3.0,1.35),(0,0,1.0))],32)
    elif i==3:
        sala(n); puerta(1.6,2.75,True); p=paty((0,0,0),180); p.walk(n,(1.6,2.3,0),(1.1,.6,0))
        camera([(1,(-1.2,-3.4,1.5),(1.4,1.6,1.3)),(n,(-.8,-2.6,1.5),(1.1,.6,1.3))],33)
    elif i==4:
        sala(n); p=paty((.5,-.3,0),-30,'feliz'); p.pose(1,armL=(-40,30,0),armR=(-40,-30,0)); p.idle(n); a=abue((-.6,-.3,0),30,'susto'); a.face('feliz',int(n*.55))
        camera([(1,(.1,-3.2,1.5),(0,-.3,1.2)),(n,(.6,-2.4,1.5),(.4,-.3,1.35))],33)
    elif i==5:
        sala(n); p=paty((.5,-.3,0),-30,'llanto'); a=abue((-.5,-.3,0),30,'feliz'); brillo(a,100); e=empty((-.15,-.55,1.0)); box((.4,.3,.06),(0,0,0),'#FFE08A',.03,e)
        a.pose(1,armL=(-70,-10,0),armR=(-70,10,0)); e.keyframe_insert("location",frame=int(n*.3)); e.location=(.2,-.6,1.0); e.keyframe_insert("location",frame=int(n*.65)); p.pose(int(n*.6),armL=(-70,-10,0),armR=(-70,10,0))
        camera([(1,(0,-2.6,1.35),(0,-.4,1.15)),(n,(-.4,-2.0,1.3),(-.2,-.4,1.2))],33)
    else:
        sala(n); pila(1.9,.6,7); a=abue((0,-.3,0),0,'feliz'); p=paty((.7,-.25,0),-15,'feliz'); cs=[nino((-.7,-.4,0),15,'feliz','#5DBB46',.7),nino((-1.25,-.2,0),20,'feliz','#C8302A',.66),joven((1.35,.1,0),-25,'feliz','#3D8AA8',False)]
        for j,c in enumerate([a,p]+cs): c.idle(n,ph=j)
        camera([(1,(.2,-3.4,1.4),(0,-.2,1.1)),(n,(.2,-4.8,1.8),(0,-.2,1.2))],33)
correr(sc)
