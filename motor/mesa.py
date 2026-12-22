import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
def chela(loc=(0,0,0),rot=0,face='feliz'): return abuela(loc,rot,face,'#C8643A')
def ramon(loc=(0,0,0),rot=0,face='triste'): return viejito(loc,rot,face,.95)
def vecina2(loc,rot=0,face='feliz'): return mujer(loc,rot,face,'#2E8B9B','#3A2418','chongo')
class Mesa:
    """mesa rectangular que se estira a lo largo de X"""
    def __init__(s,x,y,L=1.0,rot=0):
        s.e=empty((x,y,0)); s.e.rotation_euler=(0,0,R(rot)); s.t=empty((0,0,0),s.e)
        box((1,1.0,.08),(0,0,.85),'#A86B3C',.02,s.t); box((1.02,1.04,.02),(0,0,.9),'#F3E3E8',.005,s.t)
        s.p=[]
        for sx in(-1,1):
            h=empty((0,0,0),s.e)
            for b in(-.42,.42): box((.08,.08,.85),(0,b,.42),'#7B4A2B',.01,h)
            s.p.append(h)
        s.largo(1,L)
    def largo(s,f,L):
        s.t.scale=(L,1,1); s.t.keyframe_insert("scale",frame=f)
        for sx,h in zip((-1,1),s.p): h.location=(sx*(L/2-.08),0,0); h.keyframe_insert("location",frame=f)
    def crece(s,f,L0,L1,dur=10):
        for g,L in ((f,L0),(f+dur*2//3,L1*1.06),(f+dur,L1)): s.largo(g,L)
def ollita(x,y,z=.91,parent=None):
    e=empty((x,y,z),parent); cone(.2,.16,.24,(0,0,.12),'#B5302A',e,seg=24); cone(.19,.19,.02,(0,0,.23),'#E8C88A',e,seg=24)
    for q in range(3): ball(.03,(.08*math.cos(q*2),.08*math.sin(q*2),.25),'#F2EFEA',e)
    for sx in(-1,1): ball(.04,(sx*.21,0,.18),'#B5302A',e,(1,.6,.6))
    return e
def jarra(x,y,z=.91): e=empty((x,y,z)); cone(.12,.1,.26,(0,0,.13),'#E8A23A',e,seg=20); cone(.1,.1,.02,(0,0,.26),'#9A4A2A',e,seg=20); return e
def charola(x,y,z=.91): e=empty((x,y,z)); cone(.26,.26,.03,(0,0,.015),'#C9A86A',e,seg=32); [ball(.07,(.12*math.cos(q*1.26),.12*math.sin(q*1.26),.06),'#E8D27A',e,(1,.6,1.6)) for q in range(5)]; return e
def interior(n):
    casa(n,True,'#EAD7B8'); ventana(1.8,2.86,2.0,1.2,1.1,'#2A3050'); luz((0,-.5,2.6),90,(1,.75,.45))
def platos(m,L,f=None,dt=4):
    out=[]
    for k in range(int(L/.7)):
        x=-L/2+.35+k*.7
        for b in(-.3,.3):
            e=empty((x,b,0),m.e); plato(0,0,.93,True,e)
            if f: aparece(e,f+k*dt,1,6)
            out.append(e)
    return out
def sc(i,n):
    if i==0:
        calle(n,'noche'); foquitos(-6.5,3.2); foquitos(-4.5,3.2); luz((0,-5.5,2.8),220,(1,.78,.5))
        m=Mesa(0,-5.5,1.2); ollita(0,-5.5)
        c=chela((-.8,-5.1,0),-20,'feliz'); c.idle(n)
        iv=en(0,'invitas'); cr=en(0,'crece')
        r=ramon((0,0,0),0,'feliz'); r.walk(iv+10,(2.2,-6.8,0),(.85,-5.3,0)); r.root.rotation_euler=(0,0,R(30)); r.idle(n,ph=1)
        c.pose(iv,armR=(-90,-50,0)); m.crece(cr,1.2,3.0)
        platos(m,3.0,cr+4)
        camera([(1,(.2,-8.2,1.5),(0,-5.4,1.0)),(cr,(.3,-8.8,1.7),(0,-5.4,1.0)),(n,(.4,-9.8,2.3),(0,-5.4,.9))],30)
    elif i==1:
        interior(n); m=Mesa(0,.6,1.0); ollita(0,.6); plato(-.3,.45,.93,False); plato(.3,.45,.93,False)
        silla(-.35,1.25,180); silla(.35,1.25,180)
        c=chela((-.9,0,0),30,'triste'); c.idle(n); c.pose(en(1,'ollita'),armR=(-70,-30,0))
        camera([(1,(-.8,-2.8,1.5),(-.35,.5,1.0)),(n,(-.6,-2.1,1.4),(-.3,.5,1.0))],30)
    elif i==2:
        calle(n,'noche'); luz((-2.6,-6,2.0),90,(1,.7,.45))
        box((.6,1.4,.08),(-3.1,-6,.46),'#8A5528',.02); box((.08,1.4,.5),(-3.38,-6,.75),'#8A5528',.02)
        for b in(-.6,.6): box((.5,.08,.44),(-3.1,-6+b,.22),'#6B4020',.01)
        r=ramon((-3.1,-6,0),90,'triste'); sentado(r); r.root.location=(-3.05,-6,.0); r.idle(n,amp=.01); r.pose(1,head=(20,0,0))
        lamp(-2.7,-4.6)
        camera([(1,(-.4,-8.4,1.2),(-3.0,-6,.8)),(n,(-1.4,-7.6,1.0),(-3.0,-6,.8))],30)
    elif i==3:
        interior(n); m=Mesa(0,.7,1.0); ollita(0,.7)
        c=chela((-.7,-.4,0),-30,'feliz'); c.idle(n); r=ramon((.9,-.6,0),40,'triste'); r.idle(n,ph=1)
        v=en(3,'véngase'); cr=en(3,'crac')
        c.pose(v,armR=(-80,-60,0),armL=(-60,40,0)); r.face('feliz',v+20)
        m.crece(cr,1.0,1.9); platos(m,1.9,cr+3,3)
        camera([(1,(0,-3.4,1.7),(0,.2,1.0)),(cr,(0,-3.8,1.8),(0,.4,1.0)),(n,(0,-4.3,2.0),(0,.5,1.0))],30)
    elif i==4:
        interior(n); m=Mesa(0,.7,1.9); ollita(0,.7); platos(m,1.9)
        c=chela((-.6,1.45,0),0,'feliz'); r=ramon((.6,1.45,0),0,'feliz')
        for k,p in enumerate((c,r)): sentado(p); p.root.location.z=.08; p.idle(n,ph=k); p.pose(1,armL=(-60,0,0),armR=(-60,0,0))
        risa(r,20,n); brillo(c,50)
        camera([(1,(0,-1.4,1.5),(0,.9,1.2)),(n,(0,-.9,1.4),(0,.9,1.2))],30)
    elif i==5:
        interior(n); m=Mesa(0,.9,1.9); ollita(0,.9); platos(m,1.9)
        c=chela((-1.2,1.6,0),0,'feliz'); r=ramon((-.4,1.6,0),0,'feliz')
        for k,p in enumerate((c,r)): p.idle(n,ph=k)
        t=en(5,'tamales'); po=en(5,'ponche'); s=en(5,'siguió')
        v=vecina2((0,0,0),-20,'feliz'); v.walk(t+10,(-2.6,-2.2,0),(-1.2,-.3,0)); v.pose(1,armR=(-80,0,0),armL=(-80,0,0))
        ch=charola(0,0,0); ch.parent=v.body; ch.location=(0,-.55,.1)
        ninos=[nino((0,0,0),20,'feliz','#F2C230'),nino((0,0,0),20,'feliz','#F26FA0',.6,'largo')]
        for k,p in enumerate(ninos): p.walk(min(n,po+12),(2.8+k*.6,-2.4,0),(1.0+k*.6,-.4,0)); p.idle(n,ph=k+3)
        m.crece(t+6,1.9,3.0); m.crece(s,3.0,4.4); platos(m,4.4,s+4,2)
        jarra(1.6,.9); charola(-1.6,.9)
        camera([(1,(0,-3.6,1.9),(0,.6,1.0)),(n,(0,-5.2,2.4),(0,.6,1.0))],30)
    elif i==6:
        calle(n,'noche')
        for y in(-14,-11,-8,-5,-2): foquitos(y,3.3)
        for y in(-12,-6,0): luz((0,y,3),260,(1,.78,.5))
        m=Mesa(0,-6,16,90); platos(m,16)
        for k,y in enumerate(range(-13,1,3)): ollita(0,y) if k%2 else charola(0,y)
        random.seed(4); pts=[]
        for y in [-13.4,-11.6,-9.8,-8,-6.2,-4.4,-2.6,-.8]:
            pts+=[(-.95,y,-90),(.95,y+.6,90)]
        gente(pts)
        c=chela((-.95,.6,0),-90,'feliz'); r=ramon((.95,1.2,0),90,'feliz')
        camera([(1,(2.2,-16.5,2.6),(0,-10,1.0)),(n,(2.8,-19.5,5.2),(0,-6,.6))],30)
    else:
        calle(n,'noche'); foquitos(-6.4,3.2); foquitos(-4.6,3.2); luz((0,-5.5,2.8),240,(1,.78,.5))
        m=Mesa(0,-5.0,6,0); platos(m,6); ollita(0,-5.0)
        c=chela((-.4,-5.8,0),0,'feliz'); r=ramon((.4,-5.8,0),0,'feliz'); brillo(c,90)
        for k,p in enumerate((c,r)): p.idle(n,ph=k)
        c.pose(12,armR=(-150,-20,0)); r.pose(16,armL=(-150,20,0))
        gente([(-2.0,-4.3,180),(-1.0,-4.3,180),(1.0,-4.3,180),(2.0,-4.3,180)])
        camera([(1,(0,-7.6,1.5),(0,-5.6,1.3)),(n,(0,-9.6,2.6),(0,-5.4,1.6))],30)
correr(sc)
