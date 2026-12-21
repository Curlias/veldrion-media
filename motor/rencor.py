import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
def rosa(loc=(0,-6,0),rot=0,face='triste'): return abuela(loc,rot,face,'#3D8AA8')
def lupe(loc=(0,-6,0),rot=0,face='triste'): return abuela(loc,rot,face,'#B04A6A')
def piedra(c,k=1.0,enc=18):
    e=empty((0,.42+.2*k,.3+.15*k),c.body); o=ball(.42*k,(0,0,0),'#8C8A94',e,(1.1,.85,1),rough=.95,seg=10); o.data.shade_flat()
    ball(.2*k,(.25*k,-.05,.25*k),'#7A7882',e,(1,.8,.9),rough=.95,seg=8)
    tube([(-.3,-.55-.2*k,.25),(-.35,-.1,.3*k+.2),(-.3,.1,.1)],.03,'#7B4A2B',e); tube([(.3,-.55-.2*k,.25),(.35,-.1,.3*k+.2),(.3,.1,.1)],.03,'#7B4A2B',e)
    c.pose(1,body=(enc,0,0)); return e
def canasta(c):
    c.pose(1,armR=(-55,-20,0)); e=empty((0,-.1,-.5),c.arms[1]); cone(.24,.18,.22,(0,0,0),'#B5803A',e,seg=16)
    for q in range(5): ball(.07,(-.12+q*.06,0,.12),'#E8D9A8',e,(1,.6,1.6))
    tube([(-.2,0,.08),(0,0,.4),(.2,0,.08)],.02,'#8A5528',e); return e
def nochebuena(n):
    calle(n,'noche')
    for y in (-3,-7,-11): foquitos(y,3.8)
    luz((0,-6,3.5),220,(1,.78,.5)); luz((0,-10,3.2),150,(1,.7,.45))
Y0=47
def fachada(n,col='#F3E3C3',abierta=False):
    calle(n,'noche'); box((7,.3,3.6),(0,Y0,1.8),col,.05,rough=.8); box((7.4,.6,.3),(0,Y0,3.65),'#C8643A',.08)
    puerta(0,Y0-.1,abierta); ventana(-2.2,Y0-.12,2.0,1.0,1.0,'#FFD58A'); ventana(2.2,Y0-.12,2.0,1.0,1.0,'#FFD58A')
    foquitos(Y0-.35,3.5); luz((0,Y0-2.2,3.0),160,(1,.78,.5)); luz((2.5,Y0-4,2.4),60,(1,.6,.45))
def sc(i,n):
    if i==0:
        calle(n); r=rosa((.8,-3,0),0,'triste'); piedra(r,1.0); r.walk(n,(.8,-3.4,0),(.8,-6.4,0))
        camera([(1,(3.6,-6.0,1.7),(.8,-3.8,1.3)),(n,(3.9,-9.0,1.9),(.8,-6.2,1.3))],30)
    elif i==1:
        calle(n,'tarde'); r=rosa((-1.3,-6,0),-70,'malo'); piedra(r,1.1,14); r.idle(n)
        l=lupe((1.3,-6,0),70,'malo'); piedra(l,1.1,14); l.idle(n,ph=1); p=en(1,'lupe')
        camera([(1,(0,-11.0,2.2),(0,-6,1.3)),(n,(0,-12.2,2.5),(0,-6,1.3))],30)
    elif i==2:
        calle(n); r=rosa((.8,-5,0),0,'llanto'); piedra(r,1.35,28); r.walk(n,(.8,-5,0),(.8,-5.9,0))
        l=lupe((-1.4,-8.4,0),180,'triste'); piedra(l,1.35,28); mostrar(l.root,en(2,'lupe')); l.idle(n)
        camera([(1,(1.6,-8.4,1.4),(.8,-5,1.3)),(en(2,'lupe'),(1.0,-8.8,1.6),(.2,-6,1.3)),(n,(-.4,-10.4,2.0),(-1.2,-7.2,1.3))],30)
    elif i==3:
        nochebuena(n); r=rosa((-2.6,-6,0),90,'nervioso'); piedra(r,1.35,24); canasta(r); r.walk(n,(-2.6,-6,0),(2.2,-6,0))
        camera([(1,(-.8,-11.6,2.2),(-2,-6,1.3)),(n,(1.0,-11.0,2.0),(2,-6,1.3))],30)
    elif i==4:
        fachada(n); r=rosa((0,Y0-1.4,0),180,'nervioso'); piedra(r,1.35,24); canasta(r); r.idle(n)
        for f in range(1,30,8): r.pose(f,armL=(-100,0,0)); r.pose(f+4,armL=(-80,0,0))
        r.pose(32,armL=(0,14,0)); r.pose(min(n-1,60),head=(0,0,20))
        camera([(1,(1.4,Y0-6.0,1.7),(0,Y0-1.2,1.5)),(n,(1.0,Y0-4.4,1.6),(0,Y0-1.2,1.5))],30)
    elif i==5:
        fachada(n,abierta=True); q=en(5,'abrió'); r=rosa((.6,Y0-1.6,0),160,'susto'); piedra(r,1.35,24); canasta(r); r.idle(n)
        l=lupe((-.3,Y0-.6,0),-20,'llanto'); piedra(l,1.35,24); mostrar(l.root,q); l.idle(n,ph=1)
        l.pose(en(5,'perdóname'),armL=(-70,20,0),armR=(-70,-20,0)); r.face('llanto',en(5,'hermana'))
        camera([(1,(-1.4,Y0-5.4,1.9),(0,Y0-1.0,1.6)),(n,(-1.0,Y0-4.4,1.8),(0,Y0-1.0,1.6))],30)
    elif i==6:
        fachada(n,abierta=True); q=en(6,'cayeron'); a=en(6,'abrazaron')
        r=rosa((.45,Y0-1.6,0),150,'llanto'); pr=piedra(r,1.35,24); l=lupe((-.35,Y0-1.0,0),-30,'llanto'); pl=piedra(l,1.35,24)
        for c,pz,x in ((r,pr,1.2),(l,pl,-1.1)):
            c.idle(n); pz.keyframe_insert("location",frame=q); pz.location=(0,1.3,-.9); pz.keyframe_insert("location",frame=q+7); ocultar(pz,q+8)
            c.pose(q,body=(24,0,0)); c.pose(q+10,body=(0,0,0)); c.pose(a,armL=(-20,14,0),armR=(-20,-14,0)); c.pose(a+10,armL=(-85,-35,0),armR=(-85,35,0)); c.face('feliz',a+12)
            o=roca(x,Y0-1.0,.4,'#8C8A94',.2); aparece(o,q+7,1,6)
        for f,(x,y) in ((a,(.45,Y0-1.6)),(a+12,(.25,Y0-1.45))): r.root.location=(x,y,0); r.root.keyframe_insert("location",frame=f)
        camera([(1,(1.4,Y0-5.4,1.6),(0,Y0-1.2,1.4)),(n,(1.0,Y0-4.2,1.7),(0,Y0-1.2,1.6))],30)
    else:
        nochebuena(n); r=rosa((-.45,-6,0),15,'feliz'); l=lupe((.45,-6,0),-15,'feliz')
        for k,c in enumerate((r,l)): c.idle(n,ph=k)
        r.pose(1,armR=(-70,-60,0)); l.pose(1,armL=(-70,60,0)); brillo(r,90)
        e=empty((0,-6.6,0)); cone(.24,.18,.22,(0,0,.6),'#B5803A',e,seg=16)
        camera([(1,(.2,-9.0,1.6),(0,-6,1.4)),(n,(.2,-11.0,2.3),(0,-6,1.6))],30)
correr(sc)
