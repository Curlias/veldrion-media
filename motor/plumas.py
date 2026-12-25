import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hogar import *
def licha(loc=(0,0,0),rot=0,face='feliz'): return mujer(loc,rot,face,'#2E8B9B','#3A2418','chongo')
def hijo(loc,rot,face='feliz',s='#E5202A',k=.7,st='fleco'): return nino(loc,rot,face,s,k,st)
def santi(loc=(0,0,0),rot=0,face='feliz'): return nino(loc,rot,face,'#F2C230',.55,'fleco')
def pluma(loc,f,parent=None,cae=1.6,s=1):
    e=empty(loc,parent); s=s*1.6; e.scale=(s,)*3
    b=ball(.11,(0,0,0),'#FFFFFF',e,(.35,.08,1.2)); b.data.materials[0]=mat('#FFFFFF',.4,1.2); tube([(0,-.01,-.16),(0,-.01,.12)],.006,'#E8E0D0',e)
    x,y,z=loc; e.location=(x,y,z+cae); e.keyframe_insert("location",frame=max(1,f)); e.rotation_euler=(0,R(-25),0); e.keyframe_insert("rotation_euler",frame=max(1,f))
    for k,g in enumerate(range(f+8,f+48,8)):
        e.location=(x+.12*math.sin(k*1.7),y,z+cae*(1-(k+1)/5)); e.keyframe_insert("location",frame=g)
        e.rotation_euler=(0,R(25*(-1)**k),0); e.keyframe_insert("rotation_euler",frame=g)
    mostrar(e,max(1,f)); return e
def comedor(n,noche=True):
    cocina(n,noche); box((2.2,.9,.07),(0,.6,.78),'#A86B3C',.02)
def sc(i,n):
    if i==0:
        calle(n,'tarde'); l=licha((0,-6,0),0,'feliz'); l.idle(n)
        t=en(0,'hambre'); l.pose(max(1,t-6),armR=(-20,0,0)); l.pose(t,armR=(-60,0,-25))
        pluma((.15,-6.35,1.5),en(0,'pluma')-30,cae=2.2,s=1.4)
        camera([(1,(.8,-10.4,2.2),(0,-6,1.6)),(n,(.3,-8.6,2.0),(0,-6,1.6))],30)
    elif i==1:
        comedor(n); platos(0,.45,.86,3)
        for k,(x,c_) in enumerate(((-.7,'#E5202A'),(0,'#3D8AA8'))): h=hijo((x,1.15,0),0,'feliz',c_); h.idle(n,ph=k)
        s=santi((.7,1.15,0),0,'feliz'); s.idle(n,ph=2)
        l=licha((1.15,.0,0),-50,'feliz'); l.idle(n,ph=3); l.pose(1,armR=(-75,0,0))
        for q in range(4): pluma((1.0+.15*q,-.3,1.3),8+q*int(n/5),cae=1.6)
        camera([(1,(.5,-4.4,1.8),(.35,.5,1.1)),(n,(.4,-3.8,1.7),(.35,.5,1.1))],30)
    elif i==2:
        comedor(n); platos(0,.45,.86,3)
        for k,(x,c_) in enumerate(((-.7,'#E5202A'),(0,'#3D8AA8'))): h=hijo((x,1.15,0),0,'feliz',c_); h.idle(n,ph=k)
        s=santi((.7,1.15,0),0,'feliz'); s.idle(n,ph=2)
        l=licha((1.35,.0,0),-45,'feliz'); l.idle(n,ph=3); h_=en(2,'hambre'); l.pose(max(1,h_-10),armL=(0,0,0)); l.pose(h_,armL=(-60,0,25))
        pluma((1.35,-.3,1.3),h_,cae=1.8,s=1.3)
        camera([(1,(1.2,-4.0,1.7),(.5,.4,1.1)),(h_,(1.4,-3.2,1.6),(.9,.2,1.2)),(n,(1.4,-2.8,1.55),(1.0,.1,1.2))],30)
    elif i==3:
        casa(n,True); cama(1.3,1.6,'#C8A0D0')
        l=licha((.3,-.2,0),0,'feliz'); l.walk(n,(.3,-.6,0),(.9,.9,0)); l.root.rotation_euler=(0,0,R(150))
        s=santi((-1.2,-.4,0),-60,'susto'); s.walk(n,(-1.6,-.6,0),(-.7,.0,0))
        p=pluma((-.7,-.3,1.0),2,cae=1.4,s=1.2)
        camera([(1,(-2.0,-4.2,1.6),(-.2,.3,1.0)),(n,(-1.2,-3.4,1.5),(0,.4,1.0))],30)
    elif i==4:
        casa(n,True); cama(1.3,1.8,'#C8A0D0')
        s=santi((-.3,-.3,0),20,'susto'); s.idle(n); s.pose(1,armL=(0,0,-30),armR=(0,0,30))
        a=en(4,'costal'); co=empty((.4,.9,0)); ball(.55,(0,0,.5),'#C9A86A',co,(1,.85,1.05),rough=.95); ball(.2,(0,0,1.08),'#B5935A',co)
        random.seed(4)
        for q in range(26):
            th=random.uniform(0,6.28); r=random.uniform(.0,.45); pluma((.4+r*math.cos(th),.9+r*math.sin(th)*.5-.1,1.15+random.uniform(0,.3)),a+q*2,cae=.01,s=.9)
        for q in range(30):
            x=random.uniform(-1.4,1.8); y=random.uniform(-.2,1.6); o=ball(.09,(x,y,.03),'#FFFFFF',None,(.35,1.2,.08)); mostrar(o,en(4,'miles')+q)
        l=luz((.4,.5,1.8),0,(1,.95,.85),.6); l.keyframe_insert("energy",frame=max(1,a-5)); l.energy=200; l.keyframe_insert("energy",frame=a+15)
        camera([(1,(-.4,-3.2,1.5),(.2,.6,.9)),(n,(-.2,-2.4,1.3),(.25,.6,.9))],30)
    elif i==5:
        calle(n,'noche'); l=licha((-.5,-6,0),15,'feliz'); s=santi((.5,-6,0),-20,'feliz'); l.idle(n); s.idle(n,ph=1)
        for q in range(8): pluma((-1.6+q*.45,-6.4,1.5+(q%3)*.3),4+q*int(n/9),cae=2.0)
        camera([(1,(0,-10.0,2.0),(0,-6,1.3)),(n,(0,-9.0,1.9),(0,-6,1.3))],30)
    else:
        comedor(n,False); platos(0,.45,.86,3)
        l=licha((0,1.2,0),0,'susto'); l.idle(n)
        s=santi((.75,.3,0),-70,'feliz'); s.idle(n,ph=1); s.pose(1,armR=(-80,0,0),armL=(-80,0,0))
        p=en(6,'primer'); pl=empty((.55,.35,.95)); plato(0,0,0,True,pl); pl.keyframe_insert("location",frame=max(1,p-6)); pl.location=(0,.45,.86); pl.keyframe_insert("location",frame=p+10)
        h=en(6,'hambre'); s.face('feliz',h); l.face('llanto',h+12)
        c=en(6,'cayó'); pluma((.75,.2,1.2),c-20,cae=1.8,s=1.5)
        g=luz((.75,.0,2.3),0,(1,.9,.6),.4); g.keyframe_insert("energy",frame=max(1,c-6)); g.energy=220; g.keyframe_insert("energy",frame=c+20)
        camera([(1,(.8,-2.8,1.6),(.3,.6,1.15)),(c,(.9,-2.2,1.5),(.6,.3,1.1)),(n,(.9,-1.9,1.45),(.7,.2,1.1))],30)
correr(sc)
