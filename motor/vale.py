import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hogar import *
def sc(i,n):
    if i==0:
        cocina(n,True); arbolito(1.4,1.8,.7)
        m=mari((.3,.15,0),-25,'feliz'); m.idle(n); b=beto((-.55,-.15,0),35,'feliz'); b.idle(n,ph=1)
        b.pose(1,armR=(-70,-10,0),armL=(-70,10,0)); tj=tarjeta((.0,-.42,-.55),b.arms[1],(R(70),0,R(-20)),1.1)
        p=en(0,'podía'); m.face('triste',p)
        camera([(1,(-.1,-4.4,1.45),(-.1,-.1,1.05)),(n,(-.05,-3.6,1.4),(-.1,-.1,1.05))],30)
    elif i==1:
        fabrica(n); m=mari((0,.2,0),0,'triste'); m.idle(n,amp=.03)
        for f in range(1,n,20): m.pose(f,armL=(-60,0,0),armR=(-60,0,0)); m.pose(f+10,armL=(-50,10,0),armR=(-70,-10,0))
        t=texto('2 TURNOS',(0,1.2,2.55),.32,'#E5202A',emit=1.5); aparece(t,en(1,'doble'),1,8)
        camera([(1,(.5,-3.4,1.7),(0,.4,1.55)),(n,(.2,-2.8,1.65),(0,.4,1.6))],30)
    elif i==2:
        cocina(n,True); platos(0,.45,.86,2); reloj(1.4,2.85,2.6,.35)
        b=beto((0,1.15,0),0,'triste'); d=en(2,'dormido')
        b.pose(1,body=(0,0,0),head=(0,0,0),armL=(-60,0,0),armR=(-60,0,0)); b.pose(max(2,d-12),body=(0,0,0),head=(0,0,0)); b.pose(d+10,body=(30,0,0),head=(25,0,0),armL=(-95,0,15),armR=(-95,0,-15))
        camera([(1,(.8,-2.6,1.5),(0,.7,.95)),(n,(.5,-2.0,1.35),(0,.7,.9))],30)
    elif i==3:
        cocina(n,True); arbolito(-1.3,1.8,.75)
        m=mari((.45,-.1,0),-30,'feliz'); m.idle(n); b=beto((-.35,-.3,0),35,'feliz'); b.idle(n,ph=1)
        b.pose(1,armR=(-75,-10,0)); m.pose(1,armL=(-55,10,0))
        tarjeta((.05,-.75,1.05),None,(R(-8),0,R(8)),1.3)
        j=en(3,'juguetes'); m.face('llanto',j)
        camera([(1,(.1,-3.6,1.5),(.1,-.3,1.2)),(n,(.05,-2.6,1.3),(.05,-.6,1.08))],30)
    elif i==4:
        setup(n,'int'); box((14,12,.2),(0,0,-.1),'#D8DCE2',0); box((14,.2,7),(0,1.6,3.5),'#A8C4D4',0)
        for x in(-1.2,1.2): box((.9,.5,.9),(x,1.3,.45),'#F4F4F4',.06)
        box((1.2,.05,.9),(0,1.48,1.7),'#C8D8E4',.02); luz((0,-1,3),140,(.9,.95,1))
        m=mari((0,.3,0),0,'llanto'); llorar(m,1)
        for f in range(1,n,10): m.pose(f,body=(R(6),0,0)); m.pose(f+5,body=(R(2),0,0))
        camera([(1,(.3,-2.4,1.5),(0,.3,1.35)),(n,(.15,-1.9,1.5),(0,.3,1.4))],30)
    elif i==5:
        casa(n,True); cama(1.0,1.2,'#B5C8E8')
        m=mari((-.2,.3,0),0,'triste',False); rezar(m,1); m.idle(n,amp=.01)
        l=luz((-.2,-.6,2.2),0,(1,.85,.55),.5); d=en(5,'dáselo'); l.keyframe_insert("energy",frame=max(1,d-10)); l.energy=180; l.keyframe_insert("energy",frame=d+20)
        camera([(1,(-.4,-3.4,1.9),(-.6,1.2,1.6)),(n,(-.3,-2.4,1.7),(-.4,.8,1.5))],30)
    else:
        cocina(n,False); platos(0,.6,.86,2,False)
        s=en(6,'sello'); tarjeta((0,.25,.95),None,(R(-20),0,0),1.2,sello=en(6,'concedido'))
        m=mari((.9,.5,0),-55,'feliz',False); m.idle(n); m.face('susto',en(6,'concedido'))
        camera([(1,(.4,-2.0,1.5),(0,.4,.95)),(en(6,'concedido'),(.1,-1.25,1.2),(0,.25,.95)),(n,(0,-1.0,1.15),(0,.25,.95))],30)
correr(sc)
