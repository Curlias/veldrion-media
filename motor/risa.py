import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klib import *
def chuy(loc=(0,0,0),rot=0,face='nervioso',k=1.35):
    c=Char(loc,rot,skin='#D9A074',shirt='#2F8F5B',pants='#3A3A48',hair='#5A5A62',style='fleco',face=face,scale=k)
    ball(.2,(0,-.47,.25),'#5A5A62',c.head,(1.2,.45,.4)); return c
def nieta(loc,rot=0,face='feliz',k=.6): return nino(loc,rot,face,'#F26FA0',k,'largo')
def rie(c,f0,f1,s=6):
    for f in range(f0,f1,s): c.pose(f,body=(-10,0,0),armL=(-40,60,0),armR=(-40,-60,0),head=(-12,0,0)); c.pose(f+s//2,body=(6,0,0),head=(4,0,0))
def taza(x,y,s=1):
    cone(.26*s,.2*s,.42*s,(x,y,.21*s),'#FFFFFF',seg=32); cone(.22*s,.22*s,.02*s,(x,y,.42*s),'#6B3A1E',seg=32)
    tube([(x+.24*s,y,.32*s),(x+.38*s,y,.24*s),(x+.24*s,y,.1*s)],.035*s,'#FFFFFF',None)
def calle(n,c='dia'): setup(n,c); town()
def sc(i,n):
    if i==0:
        calle(n); a=Char((0,-8,0),0,shirt='#C8443A',face='feliz',style='chongo'); b=Char((-1.3,-7.6,0),15,shirt='#3D7BE0',face='susto',style='fleco'); d=Char((1.3,-7.6,0),-15,shirt='#8C4FD0',face='susto',style='largo')
        b.idle(n); d.idle(n,ph=2); p=en(0,'ríes'); rie(a,1,n); a.size(p,1,.75,24); a.size(en(0,'poquito'),.75,.5,24)
        camera([(1,(.3,-12.5,1.6),(0,-8,1.2)),(n,(.3,-11.5,1.2),(0,-8,.8))],30)
    elif i==1:
        calle(n); random.seed(2)
        for k,(x,y) in enumerate(((-1.4,-6),(0,-6.6),(1.4,-6),(-.7,-4.6),(.8,-4.4))):
            c=Char((x,y,0),random.uniform(-15,15),shirt=random.choice(('#C8443A','#3D7BE0','#F2C230','#5DBB46','#8C4FD0')),face=random.choice(('malo','nervioso')),style=random.choice(('fleco','largo','chongo')),hair='#3A2418'); c.pose(1,armL=(-85,70,0),armR=(-85,-70,0)); c.idle(n,ph=k)
        camera([(1,(.2,-12,1.8),(0,-5.6,1.2)),(n,(.4,-10.5,1.5),(0,-5.6,1.1))],30)
    elif i==2:
        calle(n); c=chuy((0,-4,0),0,'nervioso'); c.walk(n,(0,-2,0),(0,-7,0)); m=nino((1.2,-6.5,0),-10,'susto','#5DBB46'); m.idle(n)
        camera([(1,(.8,-10.2,.35),(0,-4,2.0)),(n,(.6,-11.4,.3),(0,-6,2.2))],26)
    elif i==3:
        calle(n,'tarde'); c=chuy((-.5,-6,0),20,'nervioso'); c.idle(n); g=nieta((.7,-6.4,0),-25); g.idle(n,ph=1)
        for f in range(1,n,10): g.pose(f,armR=(-120,-30,0)); g.pose(f+5,armR=(-70,-20,0))
        p=en(3,'aguantar'); c.face('feliz',p); rie(c,p,n,5)
        camera([(1,(.6,-10.5,1.8),(0,-6,1.6)),(n,(.2,-9.6,2.2),(-.4,-6,2.2))],30)
    elif i==4:
        calle(n,'tarde'); c=chuy((0,-6,0),0,'feliz'); rie(c,1,n,5); p=en(4,'rió'); c.size(p,1.35,.6,30); c.size(p+34,.6,.2,30); taza(.55,-6.1,1)
        camera([(1,(.4,-11,1.8),(0,-6,1.6)),(p+30,(.3,-9.5,.9),(0,-6,.6)),(n,(.3,-7.9,.45),(.2,-6,.3))],30)
    elif i==5:
        setup(n,'int'); room('#CDE8F5','#C98B5E'); house(-.6,0,0,'#F29CB0','#7A4E9B',.28)
        c=chuy((-.6,-.62,0),0,'feliz',.16); c.idle(n); caja(.6,-.3,.11,.5); box((.36,.2,.04),(.6,-.3,.2),'#F2EFEA',.02)
        camera([(1,(0,-3.6,.6),(-.3,0,.4)),(n,(.1,-2.6,.4),(.2,-.3,.25))],32)
    elif i==6:
        setup(n,'int'); room('#CDE8F5','#C98B5E'); box((1.5,.8,.07),(0,-5.2,.6),'#E8A33C',.03)
        c=chuy((.2,-5.2,.64),10,'feliz',.16); c.idle(n); g=nieta((-.5,-4.5,0),-10,'feliz'); g.idle(n)
        for f in range(1,n,10): g.pose(f,armR=(-110,-30,0)); g.pose(f+5,armR=(-70,-20,0))
        camera([(1,(.6,-6.8,.95),(.1,-5,.75)),(n,(.4,-6.3,.85),(.15,-5.1,.72))],32)
    elif i==7:
        setup(n,'int'); room('#CDE8F5','#C98B5E'); box((1.5,.8,.07),(0,-5.2,.6),'#E8A33C',.03)
        c=chuy((.2,-5.2,.64),10,'feliz',.16); rie(c,1,n,5); c.size(en(7,'chiquito'),.16,.12,20); g=nieta((-.5,-4.5,0),-10,'feliz'); rie(g,1,n,7)
        camera([(1,(.3,-6.0,.8),(.2,-5.2,.72)),(n,(.6,-6.6,1.0),(.1,-5,.8))],32)
    else:
        setup(n,'int'); room('#CDE8F5','#C98B5E'); box((1.5,.8,.07),(0,-5.2,.6),'#E8A33C',.03); taza(-.4,-5.2,.25)
        c=chuy((.2,-5.2,.64),10,'feliz',.12); c.idle(n); c.pose(1,armL=(-160,20,0)); g=nieta((-.9,-5.6,0),-20,'feliz'); g.idle(n,ph=1); g.pose(1,armR=(-150,-20,0))
        camera([(1,(.2,-7.6,1.1),(-.2,-5.3,.7)),(n,(.3,-9.0,1.4),(-.3,-5.3,.8))],30)
correr(sc)
