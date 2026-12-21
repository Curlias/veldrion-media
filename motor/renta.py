import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klib import *
def dueno(loc,rot,face): 
    c=Char(loc,rot,skin='#E0AC82',shirt='#3A4660',pants='#22222A',hair='#55504E',face=face,scale=1.15); tube([(-.15,-.44,.27),(0,-.47,.3),(.15,-.44,.27)],.04,'#55504E',c.head); return c
def marco(n,noche):
    setup(n,'noche' if noche else 'int'); box((14,14,.2),(0,0,-.1),'#A9714A',0); box((5,.2,7),(-3.4,1,3.5),'#BFD3B0',0); box((5,.2,7),(3.4,1,3.5),'#BFD3B0',0); box((2,.2,3.6),(0,1,5.2),'#BFD3B0',0)
    for q in(-.95,.95): box((.15,.3,3.4),(q,.95,1.7),'#6B4020',.02)
    box((2,.3,.15),(0,.95,3.4),'#6B4020',.02)
    if noche: luz((.4,-1.6,3),170)
def ninos():
    a=nino((-.75,.75,0),-15,'feliz'); b=nino((.75,.75,0),15,'feliz','#F26FA0',.55,'largo'); return a,b
def sc(i,n):
    P='#BFD3B0'
    if i==0:
        setup(n); town(); house(0,-4,0,'#F3E3C3','#C8643A'); c=mujer((.9,-6.6,0),150,'triste'); box((.55,.04,.7),(0,-5.62,1.5),'#FFFFFF',.01); 
        for k in range(3): box((.4,.02,.05),(0,-5.65,1.65-.15*k),'#C8302A' if k==0 else '#55504E',0)
        c.root.rotation_euler[2]=R(60); d=dueno((-1.1,-6.8,0),-30,'malo'); d.idle(n); p=en(0,"papel"); d.pose(p,armL=(0,14,0)); d.pose(p+8,armL=(-100,-30,0))
        camera([(1,(1.6,-13,3),(0,-5.6,1.5)),(n,(-.1,-9.9,1.6),(0,-6,1.4))],33)
    elif i==1:
        casa(n,pared=P); mesa(plato2=False); c=mujer((-1.5,.2,0),-40); c.idle(n); a,b=ninos(); a.idle(n); b.idle(n); luz((0,-3,2.6),80); p=en(1,"olla")
        camera([(1,(1,-5.6,2),(-.2,0,1.2)),(p,(.5,-4.6,1.9),(-.3,0,1.1)),(n,(-.5,-2.4,1.6),(-.5,-.2,.92))],33)
    elif i==2:
        marco(n,True); v=viejito((0,1.6,0),0,'triste'); v.idle(n,.015); p=en(2,"señora"); v.pose(p,armL=(0,14,0),armR=(0,-14,0)); v.pose(p+10,armL=(-70,-25,0),armR=(-70,25,0)); camera([(1,(.8,-4.6,1.6),(0,1.2,1.5)),(n,(0,-2.2,1.5),(0,1.6,1.35))],33)
    elif i==3:
        casa(n,pared=P); mesa(); a,b=ninos(); plato(-.2,.45,.9); plato(.25,.45,.9); v=viejito((1.35,-.1,0),55); plato(.6,-.3,.9); c=mujer((-1.35,-.1,0),-50,'feliz'); c.idle(n); v.idle(n); luz((0,-3,2.6),80); p=en(3,"ella"); c.face('triste',p)
        camera([(1,(0,-5.6,2.2),(0,.2,1.15)),(p-1,(.3,-5,2),(.1,.2,1.1)),(p,(-.6,-3,1.6),(-1.2,0,1.3)),(n,(-.7,-2.8,1.6),(-1.2,0,1.3))],33)
    elif i==4:
        casa(n,pared=P); v=viejito((.45,-.6,0),-40); c=mujer((-.5,-.6,0),40,'feliz'); c.idle(n); p=en(4,"dios"); v.pose(p,armR=(0,-14,0)); v.pose(p+10,armR=(-150,-15,0)); luz((0,-3,2.6),100); brillo(v,60)
        camera([(1,(-.9,-4.8,1.6),(0,-.6,1.2)),(n,(0,-3.2,1.4),(.35,-.6,1.4))],33)
    elif i==5:
        casa(n,pared=P); caja(-1.2,.8); caja(1.1,1,.3,.7); caja(1.2,1,.85,.5); caja(-1.1,.8,.75,.45); c=mujer((0,-.2,-.35),0,'llanto'); c.idle(n,.01); manos(c); camera([(1,(1,-5.2,2),(0,0,1.1)),(n,(0,-3,1.1),(0,0,1.05))],33)
    elif i==6:
        marco(n,False); d=dueno((0,1.5,0),0,'susto')
        for f in range(1,n,3): d.root.location.x=.02*((f//3)%2); d.root.keyframe_insert("location",frame=f)
        camera([(1,(.8,-4.4,1.6),(0,1.2,1.5)),(n,(0,-1.9,1.5),(0,1.5,1.45))],33)
    elif i==7:
        marco(n,False); p=en(7,"soñ"); d=dueno((.35,1.2,0),-12,'susto'); d.idle(n); e=empty((-.5,.3,2.75)); e.scale=(.001,)*3; e.keyframe_insert("scale",frame=p); e.scale=(1,)*3; e.keyframe_insert("scale",frame=p+12)
        for dx,dz,r in ((-.45,0,.5),(0,.15,.65),(.45,0,.5),(0,-.25,.55)): ball(r,(dx,.3,dz),'#FFFFFF',e,(1,.4,.9))
        ball(.1,(.4,.2,-.75),'#FFFFFF',e); v=viejito((0,-.15,-.55),0,'feliz',.55); v.root.parent=e; v.idle(n); camera([(1,(.3,-3.6,1.7),(.1,1,1.75)),(n,(0,-3,1.8),(-.05,.8,1.95))],31)
    elif i==8:
        marco(n,False); p=en(8,"rosa"); d=dueno((.55,1,0),-30,'nervioso'); d.pose(1,armR=(0,-14,0)); d.pose(12,armR=(-90,30,0)); c=mujer((-.55,.4,0),130,'triste'); c.face('susto',p); c.root.rotation_euler[2]=R(35)
        e=empty((.02,-.1,1.35)); box((.62,.05,.78),(0,0,0),'#FFFFFF',.02,e); box((.52,.06,.62),(0,-.01,.03),'#8FC4E8',.01,e); v=viejito((0,-.04,-.28),0,'feliz',.32); v.root.parent=e; v.root.scale=(.32,.06,.32)
        camera([(1,(.2,-3.6,1.6),(0,.6,1.4)),(p-1,(.1,-2.2,1.5),(0,0,1.4)),(n,(-.05,-2.3,1.5),(-.1,.1,1.4))],33)
    elif i==9:
        setup(n,'noche'); box((20,20,.2),(0,0,-.1),'#2A3050',0); v=viejito((0,0,0),0,'feliz'); v.idle(n); brillo(v,260); camera([(1,(.5,-5,1.4),(0,0,1.3)),(n,(0,-3,1.4),(0,0,1.45))],33)
    elif i==10:
        casa(n,False,P); mesa(); a,b=ninos(); a.idle(n); b.idle(n,ph=2); c=mujer((-1.35,-.1,0),-40,'feliz'); c.idle(n); plato(-.2,.45,.9); plato(.25,.45,.9); plato(.55,-.25,.9); plato(0,-.6,.9); silla(1.45,.1,60); camera([(1,(.2,-3.2,1.7),(0,0,1.0)),(n,(0,-6,2.2),(0,.3,1.25))],33)
    else:
        casa(n,pared=P); mesa(); ninos(); c=mujer((0,-1.4,0),0,'feliz'); c.idle(n); p=en(11,"mánd"); manos(c); manos(c,p); c.pose(p+10,armR=(-95,6,0)); luz((.4,-4,2.4),110); camera([(1,(.7,-5.4,1.5),(0,-1.4,1.2)),(n,(0,-4.5,1.4),(0,-1.4,1.2))],34)
correr(sc)
