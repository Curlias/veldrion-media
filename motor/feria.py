import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klib import *
def burbuja(f0,loc):
    e=empty(loc); e.scale=(.001,)*3; e.keyframe_insert("scale",frame=f0); e.scale=(1,)*3; e.keyframe_insert("scale",frame=f0+12)
    for dx,dz,r in ((-.45,0,.5),(0,.15,.65),(.45,0,.5),(0,-.25,.55)): ball(r,(dx,.3,dz),'#FFFFFF',e,(1,.4,.9))
    return e
def sc(i,n):
    G=[(-1.7,-5.5,10),(1.8,-6.5,-20),(-1.2,-4,0),(1.3,-3.6,15)]
    if i==0:
        feria(n); gente(G); s=senora_azul((.35,-8.5,0),-10); brillo(s,120); pp=pepe((-.3,-8.4,0),10); l=lucha((-.9,-10.6,0),160,'llanto'); p=en(0,"azul")
        for c,x in ((s,.35),(pp,-.3)): c.walk(n,(x,-6.5,0),(x,-8.6,0))
        camera([(1,(.3,-14.2,1.9),(0,-8,1.3)),(n,(.1,-12.6,1.6),(0,-8.6,1.2))],33)
    elif i==1:
        feria(n); gente(G); l=lucha((0,0,0),180); pp=pepe((0,0,0),180); l.walk(n,(-.3,-12,0),(-.3,-8,0)); pp.walk(n,(.25,-12,0),(.25,-8,0)); p=en(1,"soltó"); l.pose(1,armL=(-25,-20,0)); l.pose(p,armL=(-25,-20,0)); l.pose(p+6,armL=(0,14,0))
        camera([(1,(.5,-15.5,1.9),(0,-10,1.2)),(n,(.4,-12.6,1.8),(0,-8,1.2))],33)
    elif i==2:
        feria(n); gente(G); l=lucha((0,-9,0),0,'susto')
        for f in range(1,n,20): l.root.rotation_euler[2]=R(50); l.root.keyframe_insert("rotation_euler",frame=f); l.root.rotation_euler[2]=R(-50); l.root.keyframe_insert("rotation_euler",frame=f+10)
        l.pose(1,armL=(-100,-30,0),armR=(-100,30,0)); camera([(1,(.6,-13.4,1.8),(0,-9,1.3)),(n,(.2,-11.8,1.6),(0,-9,1.3))],33)
    elif i==3:
        feria(n); l=lucha((0,-9,-.33),0,'llanto'); manos(l); l.idle(n,.01); camera([(1,(1.6,-15,3.4),(0,-9,.9)),(n,(.3,-12,1.4),(0,-9,1.0))],33)
    elif i==4:
        feria(n); l=lucha((0,-9,-.33),0,'llanto'); manos(l); p=en(4,"tráemelo"); l.pose(p-10,head=(8,0,0)); l.pose(p+6,head=(-22,0,0)); luz((0,-9.6,3.2),80,(.7,.9,1)); camera([(1,(0,-12,1.25),(0,-9,1.25)),(n,(0,-11.2,1.2),(0,-9,1.3))],32)
    elif i==5:
        feria(n); l=lucha((-.4,-9.6,-.33),20,'llanto'); manos(l); pp=pepe((.4,-8.4,0),-20); algodon(pp); pp.pose(1,armR=(-70,0,0)); pp.idle(n); p=en(5,"pepe"); l.face('susto',p); l.pose(p,head=(0,0,0)); l.pose(p+8,head=(-15,0,-30))
        camera([(1,(-1.4,-13,1.4),(.3,-8.4,.9)),(n,(-.9,-11.6,1.2),(.2,-8.6,.9))],33)
    elif i==6:
        feria(n); l=lucha((-.3,-9,0),60,'llanto'); pp=pepe((.35,-9,0),-60,'feliz'); l.pose(1,armL=(-30,14,0),armR=(-30,-14,0)); l.pose(14,armL=(-80,-35,0),armR=(-80,35,0),head=(25,0,0)); camera([(1,(1.2,-12.6,1.6),(0,-9,1)),(n,(.4,-11.2,1.4),(0,-9,1.05))],33)
    elif i==7:
        feria(n); pp=pepe((0,-9,0),0,'feliz'); algodon(pp); pp.pose(1,armR=(-70,0,0)); pp.idle(n); p=en(7,"señora"); e=burbuja(p,(-.6,-9.3,2.1)); s=senora_azul((0,-.12,-.6),0,'feliz',.5); s.root.parent=e
        camera([(1,(.3,-12.2,1.4),(-.1,-9,1.3)),(n,(.1,-11.6,1.5),(-.2,-9,1.45))],32)
    elif i==8:
        feria(n); gente(G+[(-.9,-6,0),(.8,-5,0)]); l=lucha((0,-9,0),0,'nervioso')
        for f in range(1,n,24): l.root.rotation_euler[2]=R(40); l.root.keyframe_insert("rotation_euler",frame=f); l.root.rotation_euler[2]=R(-40); l.root.keyframe_insert("rotation_euler",frame=f+12)
        camera([(1,(.6,-12.6,1.8),(0,-8,1.3)),(n,(.2,-11.6,1.7),(0,-8,1.3))],33)
    elif i==9:
        casa(n,pared='#E9D9C0'); cama(.6,1.2,'#9AD7FF'); pp=pepe((0,0,0),0,'feliz'); acostado(pp,.6,.75,1.0); box((1.28,1.1,.3),(.6,.5,.98),'#9AD7FF',.14); l=lucha((-.6,.2,0),-30,'feliz'); s=senora_azul((0,0,0),0,'feliz'); foto(-1.6,2.85,2.6,s,.9,1.2)
        p=en(9,"señora"); pp.pose(p,armR=(0,-14,0)); pp.pose(p+10,armR=(-150,-40,0)); l.face('susto',p+6); luz((-.4,-2.4,3),110)
        camera([(1,(.6,-4.6,2.2),(-.4,1,1.4)),(p,(-.4,-2.4,2.2),(-1.4,2.8,2.4)),(n,(-.9,-1,2.4),(-1.6,2.8,2.5))],33)
    elif i==10:
        casa(n,pared='#E9D9C0'); l=lucha((0,0,0),0,'llanto'); l.idle(n,.01)
        for f,a in ((1,(-20,0,0)),(10,(-160,-40,0)),(20,(-150,-40,0)),(30,(-110,-40,0)),(40,(-130,-10,0)),(50,(-130,-60,0)),(62,(-80,-35,0))): l.pose(f,armR=a)
        luz((0,-.6,3),80,(1,.9,.6)); camera([(1,(.4,-3.6,1.5),(0,0,1.45)),(n,(0,-2.5,1.5),(0,0,1.5))],32)
    else:
        casa(n,pared='#E9D9C0'); l=lucha((-.3,-1.4,0),8,'feliz'); pp=pepe((.5,-1.2,0),-8); pp.idle(n,ph=2); l.idle(n); p=en(11,"comp"); manos(l); manos(l,p); l.pose(p+10,armL=(-95,-6,0)); luz((.4,-4,2.4),120)
        camera([(1,(.7,-5.4,1.4),(.1,-1.3,1.15)),(n,(.1,-4.4,1.3),(.1,-1.3,1.15))],34)
correr(sc)
