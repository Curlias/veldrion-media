import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hogar import *
def papalote(x,y,z,f0,n):
    e=empty((x,y,z)); box((.5,.02,.5),(0,0,0),'#E5202A',.01,e,(0,R(45),0)); box((.04,.025,.7),(0,-.01,0),'#F2C230',0,e,(0,R(45),0))
    tube([(0,0,-.3),(.1,0,-.7),(-.05,0,-1.1),(.08,0,-1.5)],.012,'#F2C230',e)
    for f in range(f0,n+20,20): e.location=(x,y,z); e.keyframe_insert("location",frame=f); e.location=(x+.25,y,z+.18); e.keyframe_insert("location",frame=f+10)
    return e
def hotcakes(x,y,z,parent=None):
    plato(x,y,z,False,parent)
    for q in range(3): cone(.15,.15,.04,(x,y,z+.05+q*.045),'#D9A050',parent,seg=24)
    box((.08,.08,.03),(x,y,z+.2),'#FFE27A',.01,parent)
def sc(i,n):
    if i==0:
        cocina(n,False); tarjeta((0,.25,.95),None,(R(-20),0,0),1.2,sello=2)
        camera([(1,(0,-1.5,1.25),(0,.25,.97)),(n,(0,-1.25,1.2),(0,.25,.97))],30)
    elif i==1:
        casa(n,False); cama(1.0,1.4,'#B5C8E8')
        m=mari((-.2,.2,0),0,'triste',False); m.idle(n); tel(m); m.pose(1,armR=(-130,-25,0))
        h=en(1,'hoy'); m.face('susto',h); c=en(1,'cubierto'); m.face('feliz',c)
        t=texto('6:00 AM',(.75,2.8,2.5),.25,'#E5202A',emit=1.2)
        camera([(1,(-.4,-3.6,1.9),(-.2,.3,1.6)),(n,(-.25,-2.6,1.75),(-.2,.3,1.6))],30)
    elif i==2:
        cz=en(2,'cenaron')
        if True:
            cocina(n,True); m=mari((.45,.9,0),0,'feliz',False); b=beto((-.45,.9,0),0,'feliz'); m.idle(n); b.idle(n,ph=1)
            hotcakes(-.4,.45,.86); hotcakes(.4,.45,.86)
            m.pose(1,armR=(-70,0,0)); b.pose(1,armL=(-70,0,0))
            for q in range(5): cn=texto('♥',(0,.6,1.9+q*.2),.12+.03*q,'#E5202A',emit=2); aparece(cn,cz+q*6,1,6)
        camera([(1,(.0,-3.6,1.75),(0,.7,1.3)),(n,(0,-3.0,1.7),(0,.7,1.3))],30)
    elif i==3:
        fabrica(n);
        m=mari((-.2,-1.8,0),0,'feliz',False); m.walk(n,(-1.6,-1.6,0),(-.2,-.6,0)); m.root.rotation_euler=(0,0,R(-60))
        camera([(1,(1.4,-4.2,1.7),(-.6,-.6,1.2)),(n,(1.0,-3.6,1.6),(-.1,-.2,1.25))],30)
    elif i==4:
        fabrica(n); a=chela((0,.25,0),0,'feliz'); a.idle(n)
        box((.3,.03,.42),(0,-.23,.2),'#F4EDE4',.01,a.body)
        st=empty((0,-.12,-.6),a.arms[1]); cone(.05,.05,.12,(0,0,.06),'#7B4A2B',st); box((.14,.1,.04),(0,0,-.02),'#C8302A',.01,st)
        a.pose(1,armR=(-70,-10,0)); e=en(4,'mamá')
        m=mari((-.9,-.6,0),-55,'susto',False); m.idle(n,ph=1)
        tx=texto('70 AÑOS',(.05,-.1,2.3),.16,'#FFFFFF',emit=1.5); aparece(tx,en(4,'setenta'),1,8)
        camera([(1,(-1.4,-4.0,1.7),(-.4,0,1.3)),(e,(-.6,-3.2,1.6),(0,.2,1.4)),(n,(-.4,-2.8,1.6),(.1,.2,1.45))],30)
    else:
        fabrica(n); a=chela((.35,.2,0),-25,'feliz'); a.idle(n)
        m=mari((-.35,.0,0),30,'llanto',False); m.idle(n,ph=1)
        d=en(5,'él'); a.pose(1,armL=(-60,0,0)); a.pose(d,armL=(-80,0,25))
        g=en(5,'amén'); m.pose(max(1,g-10),armL=(0,0,0),armR=(0,0,0)); m.pose(g,armL=(-95,0,40),armR=(-60,0,0)); m.face('feliz',g)
        l=luz((0,-1,2.4),0,(1,.85,.55),.6); l.keyframe_insert("energy",frame=max(1,g-6)); l.energy=160; l.keyframe_insert("energy",frame=g+15)
        camera([(1,(0,-3.6,1.65),(0,.1,1.35)),(n,(0,-2.9,1.6),(0,.1,1.4))],30)
correr(sc)
