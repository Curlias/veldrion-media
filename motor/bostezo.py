import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klib import *
def rosa(loc=(0,0,0),rot=0,face='feliz'): return mujer(loc,rot,face,'#E85A9A','#3A2418','chongo')
def bosteza(c,f,dur=40):
    c.face('susto',f); c.pose(f-6,armL=(-20,20,0),armR=(-20,-20,0),head=(0,0,0)); c.pose(f+8,armL=(-170,30,0),armR=(-170,-30,0),head=(-25,0,0))
    c.pose(f+dur,armL=(-170,30,0),armR=(-170,-30,0),head=(-25,0,0)); c.pose(f+dur+10,armL=(-10,15,0),armR=(-10,-15,0),head=(0,0,0))
def duerme(c,f,mesa=True):
    c.pose(f,body=(0,0,0),head=(0,0,0)); c.pose(f+10,body=(35 if mesa else 0,0,0),head=(35,0,0),armL=(-80,-20,0) if mesa else (-10,15,0),armR=(-80,20,0) if mesa else (-10,-15,0))
def cae(c,f):
    c.root.keyframe_insert("rotation_euler",frame=f); r=c.root.rotation_euler; c.root.rotation_euler=(R(84),r.y,r.z); c.root.keyframe_insert("rotation_euler",frame=f+12)
def salon(n,c='int'):
    setup(n,c); room('#F3E3C3','#B98A5E'); box((3.6,.1,1.6),(0,2.9,2.3),'#2F5A46',.03); box((3.8,.12,.1),(0,2.86,1.45),'#8A5528',.02)
    box((1.4,.12,1.3),(3.6,2.9,2.4),'#FFFFFF',.05); box((1.2,.14,1.1),(3.6,2.88,2.4),'#9ED8FF',.03)
def pupitre(x,y): box((.9,.6,.06),(x,y,.62),'#E8A33C',.03); box((.06,.06,.6),(x,y,.3),'#7B4A2B',.01)
def ninos(n,y0=-1.4):
    L=[]; cols=('#5DBB46','#3D8AA8','#F2C230','#F26FA0','#8C4FD0','#E5602A')
    for k,(x,y) in enumerate(((-1.6,y0),(0,y0),(1.6,y0),(-1.6,y0-1.6),(0,y0-1.6),(1.6,y0-1.6))):
        pupitre(x,y+.45); c=nino((x,y,0),180,'feliz',cols[k],.6,('fleco','largo','chongo')[k%3]); c.idle(n,ph=k); L.append(c)
    return L
def sc(i,n):
    if i==0:
        setup(n); town(); a=Char((0,-6,0),0,shirt='#3D7BE0',face='feliz',style='fleco'); p=en(0,'bostezas'); bosteza(a,p,30)
        b=Char((-1.3,-6.3,0),20,shirt='#C8443A',face='feliz',style='largo'); d=Char((1.3,-6.3,0),-20,shirt='#F2C230',face='feliz',style='chongo'); q=en(0,'dormidos')
        for c in (b,d): c.idle(q); cae(c,q); c.face('nervioso',q)
        camera([(1,(.3,-11,1.7),(0,-6,1.3)),(n,(.3,-12,2.4),(0,-6,.9))],30)
    elif i==1:
        salon(n); r=rosa((0,2,0),0,'feliz'); r.idle(n); r.pose(1,armR=(-100,-50,0)); ninos(n)
        camera([(1,(.5,-6.5,2.6),(0,.5,1.3)),(n,(.3,-5.6,2.3),(0,.8,1.4))],30)
    elif i==2:
        setup(n,'noche'); room('#3A4470','#5A4A3A'); cama(0,0,'#E8A0B4'); r=rosa((0,0,0),0,'nervioso'); acostado(r,0,.4,1.1); luz((1.2,-1.5,2.4),60,(.6,.7,1))
        for f in range(1,n,20): r.pose(f,head=(0,0,20)); r.pose(f+10,head=(0,0,-20))
        camera([(1,(1.8,-3.2,3.2),(0,.2,1.2)),(n,(1.2,-2.6,2.8),(0,.3,1.2))],30)
    elif i==3:
        salon(n); r=rosa((0,2,0),0,'feliz'); r.idle(n); bosteza(r,en(3,'bostezó'),int(n*.5)); ninos(n)
        camera([(1,(.2,-2.6,2.0),(0,2,1.9)),(n,(.2,-1.6,1.95),(0,2,1.9))],32)
    elif i==4:
        salon(n); r=rosa((0,2,0),0,'susto'); r.idle(n); L=ninos(n); p=en(4,'dormidos')
        for k,c in enumerate(L): c.face('nervioso',p+k*3); duerme(c,p+k*3)
        d=Char((-3.2,.4,0),60,shirt='#F4EDE4',pants='#2B2B3A',hair='#C9C4C2',style='fleco',face='susto',glasses=True); box((.12,.04,.45),(0,-.26,.2),'#C8443A',.02,d.body); q=en(4,'director'); d.idle(q); cae(d,q+6)
        camera([(1,(2.6,1.9,2.6),(-.6,-2.0,.7)),(n,(2.2,1.4,2.3),(-.4,-2.0,.7))],28)
    elif i==5:
        setup(n,'dia'); town(); box((6,.3,4),(0,-2,2),'#F3E3C3',.05); box((1.4,.4,1.3),(0,-2.05,2.4),'#FFFFFF',.05); box((1.2,.44,1.1),(0,-2.06,2.4),'#9ED8FF',.03)
        t=Char((0,-3,0),0,shirt='#F4EDE4',pants='#3A4660',style='gorra',face='feliz'); caja(.65,-3.3,.65,.5); p=en(5,'tamales')
        t.walk(p+6,(-3,-3.1,0),(0,-3.1,0)); t.face('nervioso',p+12); cae(t,p+12)
        camera([(1,(.4,-9.6,1.4),(0,-3,1.1)),(n,(.4,-9,1.1),(0,-3,.7))],30)
    elif i==6:
        salon(n,'tarde'); r=rosa((0,2,0),0,'nervioso'); r.idle(n); L=ninos(n)
        for c in L: c.face('nervioso',2); duerme(c,1)
        camera([(1,(2.6,1.9,2.6),(-.6,-2.0,.7)),(n,(2.2,1.4,2.3),(-.4,-2.0,.7))],28)
    elif i==7:
        salon(n,'tarde'); r=rosa((0,2,0),-10,'feliz'); r.idle(n); L=ninos(n)
        for c in L: c.face('nervioso',2); duerme(c,1)
        e=empty((0,-.12,-.5),r.arms[1]); cone(.11,.09,.22,(0,0,0),'#FFFFFF',e,seg=24); cone(.09,.09,.01,(0,0,.11),'#6B3A1E',e)
        for f in range(1,n,40): r.pose(f,armR=(-70,-10,0)); r.pose(f+15,armR=(-120,-40,0),head=(-10,0,0)); r.pose(f+30,armR=(-70,-10,0),head=(0,0,0))
        camera([(1,(.6,-2.2,2.1),(0,2,1.9)),(n,(.4,-1.5,2.05),(0,2,1.95))],32)
    else:
        salon(n,'tarde'); r=rosa((0,2,0),0,'feliz'); r.idle(n); r.pose(1,armL=(-160,20,0)); L=ninos(n)
        for c in L: c.face('nervioso',2); duerme(c,1)
        camera([(1,(-3.0,-4.6,2.4),(.2,1.0,1.3)),(n,(-3.6,-5.6,2.9),(.2,.6,1.1))],26)
correr(sc)
