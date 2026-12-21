import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
def chuy(loc=(0,-6,0),rot=0,face='feliz'): return abuela(loc,rot,face,'#2E8B9B')
def padre(loc,rot): return vestir(Char(loc,rot,skin='#E0AC82',hair='#C9C4C2',style='fleco',face='feliz',scale=1.05),'#22222A','#F4EDE4')
def llueve(n,f=1,k=200,cy=-5):
    antes=set(bpy.data.objects); lluvia(n,k,cy)
    if f>1:
        for o in set(bpy.data.objects)-antes: mostrar(o,f)
def milpa(y0=-14,y1=2,seca=True):
    for y in range(y0,y1,2):
        for x in (-5.2,-4.4,4.4,5.2):
            cone(.05,.03,1.6,(x,y,.8),'#B89A5A' if seca else '#5DA84F'); box((.6,.05,.08),(x,y,1.2),'#A88A4A' if seca else '#4F9A44',0,None,(0,R(30),R(40)))
def pueblo(n,c='tarde'): calle(n,c); milpa()
def gente_rezando(pts,f=1):
    out=[]
    for k,(x,y,r) in enumerate(pts):
        c=Char((x,y,0),r,skin=('#D9A074','#C98B5E','#E0AC82')[k%3],shirt=('#E08A3C','#3D8AA8','#5DBB46','#C8302A','#8C4FD0','#F26FA0')[k%6],pants='#3A4660',hair='#22161A',style=('fleco','largo','gorra','chongo')[k%4],face='triste')
        c.idle(400,ph=k); manos(c,f); out.append(c)
    return out
def sc(i,n):
    if i==0:
        calle(n,'tormenta'); llueve(n); ch=chuy((0,-6,0),0,'feliz'); ch.idle(n); paraguas(ch,'#2E3F8F')
        g=gente_rezando([(-1.6,-6.6,20),(1.6,-6.5,-20),(-.9,-5,10),(1,-4.8,-10)])
        for c in g: c.face('susto',1)
        camera([(1,(.4,-11.6,2.6),(0,-6,2.0)),(n,(.4,-10.2,2.6),(0,-6,2.2))],30)
    elif i==1:
        pueblo(n); random.seed(2)
        for x in range(-3,4):
            for y in range(-9,-3): cone(.05,.02,1.0+random.uniform(-.3,.3),(x*.6,y*.7-2,.5),'#B89A5A'); box((.5,.04,.06),(x*.6,y*.7-2,.8),'#A88A4A',0,None,(0,R(35),R(random.uniform(0,180))))
        v=viejito((1.6,-8.4,0),-20,'triste'); v.idle(n)
        camera([(1,(2.8,-14,2.4),(0,-6,.8)),(n,(2.4,-13,2.0),(.6,-7.4,1.2))],30)
    elif i==2:
        pueblo(n); cruz(0,-1.6,2.4,3); p=padre((0,-2.4,0),0); p.idle(n); p.pose(1,armL=(-150,30,0),armR=(-150,-30,0))
        gente_rezando([(x,y,180) for x in(-1.8,-.6,.6,1.8) for y in(-5.4,-6.8)])
        camera([(1,(2.0,-11.4,4.4),(0,-3,1.6)),(n,(1.4,-10.4,4.0),(0,-2.8,1.8))],30)
    elif i==3:
        pueblo(n); g=gente_rezando([(-1.6,-4.6,180),(1.6,-4.8,180),(-.6,-3.6,180),(.8,-3.4,180)])
        ch=chuy((0,-9,0),0,'feliz'); ch.walk(n,(.3,-10,0),(.2,-6.6,0)); paraguas(ch,'#2E3F8F',False)
        camera([(1,(1.4,-13.6,2.2),(0,-8,1.6)),(n,(1.2,-11.2,2.2),(0,-6.6,1.6))],30)
    elif i==4:
        pueblo(n); ch=chuy((0,-6,0),20,'triste'); ch.idle(n); paraguas(ch,'#2E3F8F',False)
        for k,x in enumerate((-1.4,1.4)):
            c=Char((x,-7.2,0),(-30 if x<0 else 30)+0,skin='#C98B5E',shirt=('#C8302A','#3D8AA8')[k],pants='#22222A',hair='#22161A',style=('gorra','fleco')[k],face='feliz',scale=1.08)
            c.root.rotation_euler=(0,0,R(150 if x<0 else -150)); c.idle(n,ph=k); senala(c,1,-1 if x<0 else 1); risa(c,6+k*3,n)
        camera([(1,(-.6,-10.6,2.0),(0,-6.4,1.7)),(n,(-.4,-9.8,2.0),(0,-6.4,1.8))],30)
    elif i==5:
        pueblo(n); ch=chuy((0,-6,0),0,'feliz'); ch.idle(n); paraguas(ch,'#2E3F8F',False); ch.pose(1,armR=(-40,-10,0))
        camera([(1,(.3,-8.8,1.9),(0,-6,1.7)),(n,(.3,-8.2,1.9),(0,-6,1.8))],30)
    elif i==6:
        calle(n,'tormenta'); milpa(seca=False); p=en(6,'llover'); llueve(n,p)
        ch=chuy((0,-6,0),0,'feliz'); ch.idle(n); ch.pose(1,armR=(-20,-14,0)); ch.pose(p,armR=(-55,-25,0))
        u1=paraguas(ch,'#2E3F8F',False); u2=paraguas(ch,'#2E3F8F',True); ocultar(u1,p); mostrar(u2,p); ch.pose(1,armR=(-20,-14,0)); ch.pose(p-1,armR=(-20,-14,0)); ch.pose(p,armR=(-55,-25,0))
        for o in u2.children: pass
        g=gente_rezando([(-1.6,-6.6,20),(1.6,-6.5,-20),(-.9,-5,10),(1,-4.8,-10)])
        for k,c in enumerate(g): c.face('susto',p+k*3); c.pose(p+k*3,head=(-25,0,0))
        camera([(1,(.4,-11,2.4),(0,-6,2.0)),(n,(.4,-12.4,3.0),(0,-6,2.4))],30)
    else:
        calle(n,'tormenta'); llueve(n); ch=chuy((0,-6,0),0,'feliz'); ch.idle(n); paraguas(ch,'#2E3F8F')
        ch.pose(1,armL=(-60,40,0))
        camera([(1,(.3,-9.4,2.0),(0,-6,2.0)),(n,(.3,-8.8,2.1),(0,-6,2.1))],30)
correr(sc)
