import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
def regalo(x,y,s,col='#C8302A',f=None,parent=None):
    e=empty((x,y,0),parent); box((s,s,s*.9),(0,0,s*.45),col,.03*s,e)
    box((s*1.02,s*.14,s*.92),(0,0,s*.45),'#F5C518',.01,e); box((s*.14,s*1.02,s*.92),(0,0,s*.45),'#F5C518',.01,e)
    ball(s*.14,(-s*.12,0,s*.95),'#F5C518',e,(1.5,.6,1)); ball(s*.14,(s*.12,0,s*.95),'#F5C518',e,(1.5,.6,1))
    if f: aparece(e,f,1,10)
    return e
def arbol(x,y):
    cone(.15,.15,.5,(x,y,.25),'#8A5528')
    for r,z in ((1.0,.95),(.78,1.65),(.52,2.25)): cone(r,.06,.95,(x,y,z),'#2E8B57')
    ball(.16,(x,y,2.8),'#FFD24A')
    random.seed(4)
    for k in range(14):
        a=random.uniform(0,6.28); z=random.uniform(.6,2.4); r=(2.7-z)*.4
        ball(.07,(x+r*math.cos(a),y+r*math.sin(a),z),('#C8302A','#F5C518','#3D8AA8','#FFFFFF')[k%4])
def sala(n):
    casa(n,False,'#F2D7B0'); arbol(-2.6,1.8)
    regalo(-1.7,1.4,.45,'#3D8AA8'); regalo(-3.3,1.2,.4,'#F5C518'); regalo(-2.4,.9,.35,'#5DBB46')
def sofi(loc=(0,0,0),rot=0,face='feliz'): return nino(loc,rot,face,'#F26FA0',.62,'largo')
def tono(loc=(0,0,0),rot=0,face='triste'): return nino(loc,rot,face,'#3D8AA8',.62,'fleco')
def her(loc=(0,0,0),rot=0,face='feliz'): return nino(loc,rot,face,'#B07FE0',.58,'chongo')
def papa(loc=(0,0,0),rot=0,face='nervioso'): return Char(loc,rot,skin='#E0AC82',shirt='#C8302A',pants='#3A4660',hair='#2A1A12',style='fleco',face=face,scale=1.1)
def mama(loc=(0,0,0),rot=0,face='feliz'): return mujer(loc,rot,face,'#2E8B57')
def lupa(x,y,z,parent=None):
    e=empty((x,y,z),parent); pts=[(.32*math.cos(a),0,.32*math.sin(a)) for a in [i*6.2832/24 for i in range(25)]]
    tube(pts,.045,'#2A2A30',e); box((.08,.08,.5),(0,0,-.55),'#8A5528',.02,e); return e
import math
def sc(i,n):
    if i==0:
        sala(n); s=sofi((.9,0,0),-15); t=tono((-.5,0,0),15); s.idle(n); t.idle(n,ph=1); brazos_arriba(s,1,n)
        regalo(1.9,.9,2.0,'#C8302A',4); regalo(-.6,-.5,.12,'#3D8AA8')
        camera([(1,(.6,-5.2,1.5),(.5,.5,1.1)),(n,(.6,-4.6,1.4),(.5,.5,1.1))],30)
    elif i==1:
        casa(n,False,'#F2D7B0'); puerta(0,2.9,True); e=regalo(0,2.4,2.6,'#C8302A'); e.scale=(1,.4,1)
        s=sofi((-.2,0,0),0); s.idle(n); brazos_arriba(s,1,n)
        camera([(1,(.6,-5.6,1.8),(0,1.6,1.6)),(n,(.4,-4.6,1.7),(0,1.6,1.6))],30)
    elif i==2:
        sala(n); t=tono((0,0,0),0,'triste'); t.idle(n); h=her((1.0,.2,0),-30,'feliz'); h.idle(n,ph=1); risa(h,en(2,'cajita'),n)
        regalo(.1,-.45,.1,'#3D8AA8',en(2,'llegó'))
        camera([(1,(0,-4.2,1.2),(0,0,.7)),(n,(0,-3.2,.9),(0,-.2,.5))],30)
    elif i==3:
        sala(n); p=papa((0,0,0),0,'nervioso'); p.idle(n)
        for k,c in enumerate((sofi((-1.3,-.4,0),40,'susto'),tono((1.2,-.4,0),-40,'susto'),mama((2.0,.4,0),-50,'malo'))): c.idle(n,ph=k)
        camera([(1,(0,-6.4,2.2),(0,.4,1.4)),(n,(0,-5.4,2.0),(0,.4,1.5))],30)
    elif i==4:
        sala(n); m=mama((.2,.6,0),0,'susto'); m.idle(n); lupa(-.3,-.2,.42); regalo(-.3,-.24,.035,'#C8302A')
        p=papa((1.2,.9,0),-20,'nervioso'); p.idle(n)
        camera([(1,(-.1,-2.8,1.0),(-.3,0,.4)),(n,(-.2,-1.9,.75),(-.3,-.2,.35))],30)
    elif i==5:
        sala(n); box((1.8,.9,.08),(0,.6,.85),'#A9714A',.02)
        for sx in(-1,1):
            for sy in(-1,1): box((.08,.08,.85),(sx*.8,.6+sy*.35,.42),'#A9714A',.01)
        for k in range(7): ball(.09,(-.6+k*.12,.55+random.uniform(-.1,.1),.92),'#E8D9A0',None,(1.8,1,.8))
        p=papa((0,1.3,0),180+180,'feliz'); p.idle(n)
        for f in range(1,n,14): p.pose(f,armR=(-110,-10,0)); p.pose(f+7,armR=(-60,-10,0))
        for k,c in enumerate((sofi((-1.6,-.2,0),30,'malo'),tono((1.6,-.2,0),-30,'malo'))): c.idle(n,ph=k)
        camera([(1,(0,-5.4,2.2),(0,.8,1.3)),(n,(0,-4.6,2.0),(0,.8,1.4))],30)
    else:
        sala(n); s=sofi((-.4,0,0),0); s.idle(n); senala(s,1,1); regalo(1.3,.9,1.6,'#C8302A')
        for f in range(1,n,20): s.pose(f,armR=(-95,-5,0)); s.pose(f+10,armR=(-85,-5,0))
        camera([(1,(.3,-5.2,1.5),(.2,.4,1.1)),(n,(.3,-4.6,1.4),(.2,.4,1.1))],30)
correr(sc)
