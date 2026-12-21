import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
def mama(loc,rot,face='triste'): return mujer(loc,rot,face,'#7A4E9B','#6A5A50','chongo',.98)
def daniel(loc,rot,face='triste'): return joven(loc,rot,face,'#5A6A4A',True)
def fachada(n,cielo='noche',vela_on=True,apaga=None):
    setup(n,cielo); box((40,40,.2),(0,0,-.1),'#6A5E52',0,rough=.95); box((8,.4,4.2),(0,0,2.1),'#D8B890',.04,rough=.9); box((8.4,1.2,.25),(0,-.3,4.3),'#8A3A2A',.04)
    ventana(-1.6,-.21,2.1,1.4,1.3,'#3A3020'); box((1.6,.4,.1),(-1.6,-.35,1.42),'#7B4A2B',.02); puerta(1.5,-.12)
    if vela_on: vela(-1.6,-.45,1.47,apaga,90); luz((-1.6,-.1,2.1),40,(1,.6,.3),.6)
    luz((0,-6,5),40,(.5,.6,1)); tree(-5.6,-1.5,.9); tree(5.4,-1.2,.8); house(-11,1,0,'#F3E3C3','#C8643A'); house(11,1,0,'#8FD3E8','#3B5B92'); lamp(3.2,-2.4)
def sala(n):
    casa(n,True,'#D9C3A0'); ventana(1.8,2.88,2.0,1.3,1.2,'#1A2040'); box((1.5,.4,.1),(1.8,2.72,1.35),'#7B4A2B',.02)
def tocar(c,f0,f1):
    for f in range(f0,f1,10): c.pose(f,armR=(-80,-5,0)); c.pose(f+5,armR=(-95,-5,0))
def sc(i,n):
    if i==0:
        fachada(n); lluvia(n,140,-3); d=daniel((1.5,-1.4,0),180,'llanto'); d.idle(n); p=en(0,'tocaron'); tocar(d,p,n)
        camera([(1,(-3.4,-9.6,2.2),(-1.2,-.4,1.9)),(p,(-1.4,-8.6,2.0),(.4,-.6,1.8)),(n,(-.2,-7.4,1.9),(1.0,-.8,1.8))],30)
    elif i==1:
        fachada(n,'tarde',False); d=daniel((1.5,-1.6,0),0,'triste'); d.walk(n,(1.5,-1.6,0),(2.5,-8,0))
        camera([(1,(-2.6,-10.4,1.9),(1.2,-3,1.5)),(n,(-2.0,-11.6,1.9),(2.0,-6.6,1.5))],30)
    elif i==2:
        sala(n); p=en(2,'prendía'); vela(1.8,2.62,1.4,None,70); m=mama((1.2,1.9,0),200,'triste'); m.idle(n); manos(m,1)
        camera([(1,(3.6,-.4,1.9),(1.5,2.2,1.5)),(n,(3.2,.2,1.9),(1.5,2.2,1.6))],30)
    elif i==3:
        fachada(n); m=mama((1.5,-.9,0),0,'triste'); m.idle(n)
        for k,(x,r) in enumerate(((.4,-40),(2.6,40))):
            v=vecina((x,-2.4,0),r+180,('#5DBB46','#E8604A')[k],'#3A2418',('largo','chongo')[k]); v.root.rotation_euler=(0,0,R(180+(-40 if k==0 else 40))); v.idle(n,ph=k); v.pose(1,armR=(-40,-20,0))
        camera([(1,(1.5,-7.6,2.0),(1.5,-1.4,1.6)),(n,(1.5,-6.8,2.0),(1.5,-1.4,1.7))],30)
    elif i==4:
        sala(n); vela(1.8,2.62,1.4,None,80); m=mama((1.4,1.9,0),0,'feliz'); m.idle(n); manos(m,1)
        camera([(1,(1.6,-1.6,1.8),(1.6,2.1,1.6)),(n,(1.6,-.8,1.8),(1.6,2.1,1.7))],30)
    elif i==5:
        fachada(n); lluvia(n,160,-3); d=daniel((3.6,-3,0),0,'llanto'); d.walk(int(n*.55),(4.2,-4.2,0),(1.6,-1.4,0)); d.root.keyframe_insert("rotation_euler",frame=int(n*.4)); d.root.rotation_euler=(0,0,R(180)); d.root.keyframe_insert("rotation_euler",frame=int(n*.55))
        tocar(d,int(n*.6),n)
        camera([(1,(-1.6,-8.6,2.0),(2.0,-2,1.6)),(n,(-.6,-6.6,1.9),(1.6,-1.2,1.8))],30)
    elif i==6:
        setup(n,'noche'); box((40,40,.2),(0,0,-.1),'#6A5E52',0); box((8,.4,4.2),(0,.6,2.1),'#D8B890',.04); puerta(0,.5,True); luz((0,.2,2.6),160,(1,.75,.45),.8)
        lluvia(n,100,-3); m=mama((-.3,-.7,0),90,'llanto'); d=daniel((.32,-.7,0),-90,'llanto')
        m.pose(1,armL=(-80,-50,0),armR=(-80,50,0)); d.pose(1,armL=(-80,-50,0),armR=(-80,50,0)); m.idle(n); d.idle(n,ph=1)
        camera([(1,(.6,-4.8,1.9),(0,-.7,1.7)),(n,(.4,-3.8,1.9),(0,-.7,1.8))],30)
    else:
        sala(n); vela(1.8,2.62,1.4,None,80); m=mama((1.0,1.6,0),0,'feliz'); d=daniel((2.1,1.7,0),-10,'feliz'); m.idle(n); d.idle(n,ph=1); d.pose(1,armR=(-60,-70,0))
        camera([(1,(1.5,-3.0,1.9),(1.5,1.8,1.7)),(n,(1.5,-3.8,2.0),(1.5,1.8,1.7))],30)
correr(sc)
