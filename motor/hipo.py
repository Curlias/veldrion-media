import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klib import *
def todos(i,w): return [max(2,int(t*30)) for x,t in T[i]["w"] if w in x.lower()]
def ramon(loc=(0,0,0),rot=0,face='nervioso'): return nino(loc,rot,face,'#E5602A',.62,'fleco')
def mama(loc=(0,0,0),rot=0,face='malo'): return mujer(loc,rot,face,'#2E8B9B','#22161A','chongo')
def brinco(c,f,h,z0=0,d=14):
    c.root.location.z=z0; c.root.keyframe_insert("location",index=2,frame=f-1); c.root.location.z=z0+h; c.root.keyframe_insert("location",index=2,frame=f+d//2); c.root.location.z=z0; c.root.keyframe_insert("location",index=2,frame=f+d)
    c.pose(f,armL=(-150,20,0),armR=(-150,-20,0)); c.pose(f+d,armL=(-10,14,0),armR=(-10,-14,0))
def grita(m,f0,f1):
    for f in range(f0,f1,10): m.pose(f,armL=(-30,-60,0),armR=(-30,60,0),body=(-8,0,0)); m.pose(f+5,armL=(-40,-70,0),armR=(-40,70,0),body=(0,0,0))
def jarras(m,f=1): m.pose(f,armL=(-20,-70,0),armR=(-20,70,0))
def calle(n,c='dia'): setup(n,c); town()
def sc(i,n):
    if i==0:
        calle(n); r=ramon((0,-6,0),0,'feliz'); r.idle(n); a=mujer((-1.4,-5.4,0),40,'feliz','#5DA0D0'); a.idle(n); p=en(0,'nombre'); a.pose(p-8,armR=(-120,-30,0)); brinco(r,p,.8); r.face('susto',p)
        camera([(1,(.3,-10.5,1.4),(-.3,-6,1.0)),(n,(.3,-9.6,1.3),(-.3,-6,1.0))],30)
    elif i==1:
        calle(n); r=ramon((0,-6,0),0,'susto')
        for k,f in enumerate(todos(1,'hipo')+todos(1,'brinco')): brinco(r,f,1.0+k*.3)
        camera([(1,(.3,-9.8,1.4),(0,-6,1.3)),(n,(.3,-10.4,1.7),(0,-6,1.6))],30)
    elif i==2:
        calle(n); random.seed(5)
        for k,(x,y,rt) in enumerate(((-1.5,-6,30),(-.5,-6.6,10),(.6,-6.4,-10),(1.6,-5.8,-30))):
            c=nino((x,y,0),rt,'feliz',('#5DBB46','#3D8AA8','#F2C230','#F26FA0')[k],.62,('fleco','largo','chongo','fleco')[k]); c.idle(n,ph=k)
            for f in range(1+k*7,n,28): c.pose(f,armR=(-160,-20,0)); c.pose(f+10,armR=(-120,-20,0))
        camera([(1,(.3,-11.5,1.6),(0,-6,.9)),(n,(.3,-10.4,1.4),(0,-6,.9))],30)
    elif i==3:
        calle(n,'tarde'); house(0,-1.2,0,'#F6C667','#C8443A'); m=mama((-.6,-3.3,0),15,'malo'); jarras(m); m.idle(n); r=ramon((.7,-4.4,0),-20,'nervioso'); r.idle(n,ph=1)
        camera([(1,(.6,-10.5,1.8),(0,-3.5,1.4)),(n,(.4,-9.4,1.6),(0,-3.6,1.2))],30)
    elif i==4:
        calle(n,'tarde'); house(0,-1.2,0,'#F6C667','#C8443A'); m=mama((-.6,-3.3,0),15,'malo'); grita(m,1,n); r=ramon((.7,-4.4,0),-20,'susto')
        for k,f in enumerate(todos(4,'ram')): brinco(r,f,1+k*.7,0,16)
        camera([(1,(.6,-10,1.6),(0,-3.6,1.6)),(n,(.6,-11,2.2),(.3,-3.6,2.2))],30)
    elif i==5:
        calle(n,'tarde'); house(0,-1.2,0,'#F6C667','#C8443A'); m=mama((-.6,-3.3,0),15,'malo'); grita(m,1,n); r=ramon((.7,-4.4,0),-20,'susto')
        F=[int(n*a) for a in (.05,.25,.45)]
        for k,f in enumerate(F): brinco(r,f,1.6+k*.9,0,18)
        e=int(n*.65); r.root.keyframe_insert("location",frame=e); r.root.location=(.2,-1.6,3.9); r.root.keyframe_insert("location",frame=e+16)
        camera([(1,(.8,-11,2.0),(0,-3,1.8)),(n,(1.2,-11.5,3.6),(0,-2.4,3.2))],28)
    elif i==6:
        calle(n,'tarde'); house(0,-1.2,0,'#F6C667','#C8443A'); r=ramon((.2,-1.6,3.9),-10,'nervioso'); r.idle(n); m=mama((-.6,-3.8,0),15,'malo'); jarras(m); m.idle(n)
        camera([(1,(1.4,-9.5,3.4),(0,-2,3.1)),(n,(1.0,-8.2,3.6),(.1,-2,3.6))],30)
    elif i==7:
        calle(n,'tarde'); house(0,-1.2,0,'#F6C667','#C8443A'); r=ramon((.2,-1.6,3.9),-10,'susto'); r.idle(n); m=mama((1.4,-3.8,0),150,'malo'); grita(m,1,n); m.pose(1,head=(-30,0,0))
        camera([(1,(-2.2,-8.6,1.2),(.2,-2.4,2.8)),(n,(-2.0,-8.0,1.0),(.3,-2.2,3.2))],28)
    elif i==8:
        setup(n,'int'); room('#F7D9B0','#A9714A'); mesa(n,False); silla(0,-1.1,180); r=ramon((0,-1.15,5),180,'susto'); p=en(8,'cayó')
        r.root.keyframe_insert("location",frame=1); r.root.keyframe_insert("location",frame=p); r.root.location=(0,-1.15,.0); r.root.keyframe_insert("location",frame=p+10); sentado(r); r.face('feliz',p+14)
        m=mama((-1.3,-.6,0),210,'feliz'); m.idle(n)
        camera([(1,(2.8,.9,2.4),(0,-1,1.8)),(n,(2.8,.6,1.6),(-.2,-1.1,.9))],30)
    else:
        setup(n,'int'); room('#F7D9B0','#A9714A'); mesa(n,True); silla(0,-1.1,180); r=ramon((0,-1.15,0),180,'feliz'); sentado(r); r.idle(n)
        m=mama((-.8,-1.4,0),200,'feliz'); m.idle(n); m.pose(1,armR=(-120,30,0))
        camera([(1,(2.6,.7,1.6),(-.2,-1.1,.9)),(n,(3.0,1.2,2.0),(-.4,-1.0,1.0))],30)
correr(sc)
