import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klib import *
T1='#E8A0B4'
def ana(loc=(0,0,0),rot=0,face='triste',p=True):
    c=mujer(loc,rot,face,T1,'#3A2418','largo')
    if p: panza(c,T1)
    return c
def tona(loc=(0,0,0),rot=0,face='triste'): return abuela(loc,rot,face,'#3F8F7A')
def acostada(face='triste'):
    c=ana((0,0,0),0,face); acostado(c,.5,.85,1.0); c.root.rotation_euler=(R(-84),0,0); box((1.3,1.0,.3),(.5,.6,.98),'#F4FAFC',.14); return c
def cuna(x,y):
    box((1.2,.7,.1),(x,y,.7),'#F4EDE4',.03)
    for q in range(7): box((.05,.05,.5),(x-.55+q*.18,y-.33,.95),'#F4EDE4',.01)
    box((1.2,.06,.08),(x,y-.33,1.2),'#F4EDE4',.02)
    for a in(-.55,.55): box((.08,.7,1.2),(x+a,y,.6),'#F4EDE4',.02)
def sc(i,n):
    if i==0:
        hospital(n,False); a=ana((-.2,-.4,0),20,'llanto'); d=doctor((.85,-.2,0),-30,'triste'); t=tona((-1.15,-.7,0),25,'malo'); p=en(0,"aceptó"); t.pose(1,armL=(-60,-40,0),armR=(-60,40,0)); t.pose(p,head=(0,0,0)); t.pose(p+8,head=(0,0,-15)); t.pose(p+16,head=(0,0,15))
        camera([(1,(.2,-5.4,1.8),(0,-.3,1.3)),(p,(-.6,-3.6,1.6),(-.8,-.5,1.4)),(n,(-.9,-3.1,1.6),(-1,-.6,1.45))],33)
    elif i==1:
        casa(n,False,'#F3D6DC'); cuna(1.2,1.6); a=ana((-.3,-.2,0),15,'feliz'); a.idle(n); a.pose(1,armL=(-35,-25,0),armR=(-35,25,0))
        for q,(x,c) in enumerate(((-1.6,'#9AD7FF'),(-1.25,'#F7A8C8'),(-.9,'#FFF2B0'))): box((.3,.04,.36),(x,2.8,1.6),c,.06)
        tube([(-1.9,2.82,1.85),(-.6,2.82,1.85)],.012,'#FFFFFF',None); camera([(1,(1.4,-5,1.8),(0,.6,1.2)),(n,(.2,-3.2,1.5),(-.1,0,1.25))],33)
    elif i==2:
        hospital(n,False); acostada(); d=doctor((-.75,.6,0),-80,'feliz'); p=en(2,"callado"); d.face('triste',p); d.pose(1,head=(10,0,30)); d.pose(p,head=(10,0,30)); d.pose(p+10,head=(14,0,-10))
        camera([(1,(-.4,-3,2.1),(-.4,1.6,1.5)),(n,(-.2,-2.6,1.9),(-.3,1.2,1.45))],33)
    elif i==3:
        hospital(n,False); a=ana((.4,-.5,0),-45,'llanto'); t=tona((-.5,-.5,0),45,'triste'); p=en(3,"agarró"); t.pose(p,armR=(0,-14,0)); t.pose(p+8,armR=(-70,30,0)); a.pose(p,armL=(0,14,0)); a.pose(p+8,armL=(-70,-30,0))
        camera([(1,(.2,-4.8,1.6),(0,-.5,1.3)),(n,(-.5,-3.2,1.5),(-.2,-.5,1.35))],33)
    elif i==4:
        hospital(n); acostada(); t=tona((-.65,.4,-.33),-70,'llanto'); manos(t); t.idle(n,.01); reloj(-1.8,2.88,3.1); camera([(1,(-.8,-4,2),(-.2,.6,1.1)),(n,(-.9,-2.6,1.5),(-.5,.4,1.05))],33)
    elif i==5:
        hospital(n); t=tona((0,0,-.33),0,'llanto'); manos(t); p=en(5,"hoy"); t.pose(p,head=(10,0,0)); t.pose(p+14,head=(-18,0,0)); luz((0,-.4,3.2),90,(1,.9,.6)); camera([(1,(0,-3.2,1.3),(0,0,1.25)),(n,(0,-2.3,1.25),(0,0,1.3))],32)
    elif i==6:
        hospital(n,False); d=doctor((.5,-.5,0),-40,'nervioso'); t=tona((-.5,-.5,0),40,'malo'); p=en(6,"sola"); t.pose(p,armR=(0,-14,0)); t.pose(p+8,armR=(-120,-10,0)); camera([(1,(.3,-4.6,1.6),(0,-.5,1.35)),(n,(-.2,-3.2,1.5),(0,-.5,1.4))],33)
    elif i==7:
        hospital(n,False); acostada(); d=doctor((-.55,.9,0),-70,'nervioso'); t=tona((1.5,-.3,0),-30,'triste'); p=en(7,"algo"); corazon(-.75,2.24,1.8,n,p); d.face('susto',p+4); t.face('susto',p+4)
        camera([(1,(.6,-3.8,2),(-.2,1.2,1.5)),(p,(.3,-1.4,2.1),(-.7,2.3,1.7)),(n,(.1,-.6,2.0),(-.72,2.3,1.75))],33)
    elif i==8:
        hospital(n,False); corazon(-.75,2.24,1.8,n,1,.11); camera([(1,(-.75,.9,1.8),(-.75,2.3,1.75)),(n,(-.75,1.3,1.78),(-.75,2.3,1.75))],33)
    elif i==9:
        hospital(n,False); corazon(-.75,2.24,1.8,n,1); d=doctor((-.2,1.2,0),150,'susto'); d.root.rotation_euler[2]=R(30)
        for f in range(10,n,24): d.pose(f,head=(0,0,-20)); d.pose(f+12,head=(0,0,20))
        camera([(1,(.8,-2.8,1.8),(-.3,1.2,1.6)),(n,(.4,-1.8,1.8),(-.3,1.3,1.7))],33)
    elif i==10:
        casa(n,False,'#F3D6DC'); cuna(1.4,1.6); a=ana((-.3,-.4,0),10,'feliz',False); bebe(a); a.pose(1,armL=(-70,-30,0),armR=(-70,30,0)); t=tona((-1.3,-.2,0),30,'llanto'); t.idle(n); luz((0,-3,2.6),100)
        camera([(1,(.6,-5.2,1.8),(-.4,0,1.3)),(n,(-.3,-3,1.5),(-.4,-.3,1.35))],33)
    else:
        casa(n,False,'#F3D6DC'); a=ana((.55,-1.1,0),-8,'feliz',False); bebe(a); a.pose(1,armL=(-70,-30,0),armR=(-70,30,0)); t=tona((-.35,-1.4,0),8,'feliz'); t.idle(n); p=en(11,"comp"); manos(t); manos(t,p); t.pose(p+10,armL=(-95,-6,0)); luz((.4,-4,2.4),120)
        camera([(1,(.7,-5.6,1.5),(.1,-1.3,1.25)),(n,(.1,-4.6,1.4),(.1,-1.3,1.25))],34)
correr(sc)
