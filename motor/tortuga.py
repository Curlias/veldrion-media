import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
VERDE='#3E8E41'; OSC='#2A6430'
def beto(loc=(0,0,0),rot=0,face='feliz'):
    return Char(loc,rot,skin='#C98B5E',shirt='#E8823A',pants='#2B3A67',hair='#22161A',style='fleco',face=face,scale=.95)
def capa(c,f=1,k=1.0):
    """caparazón de tortuga en la espalda (el muñeco mira hacia -Y)"""
    rb=ESTILO=='roblox'; e=empty((0,.22 if rb else .2,.42 if rb else .22),c.body)
    ball(.5,(0,.02,0),VERDE,e,(1,.55,1.05),rough=.6)
    for x,z in ((0,0),(-.24,.18),(.24,.18),(-.24,-.18),(.24,-.18),(0,.34),(0,-.34)):
        y=.02+.275*math.sqrt(max(0,1-(x/.5)**2-(z/.53)**2))
        ball(.12,(x,y-.03,z),OSC,e,(1,.35,1))
    cone(.52,.52,.06,(0,.02,0),'#C9B26A',e,(R(90),0,0),seg=32)
    aparece(e,f,k,8); return e
def crecer(e,f0,f1,k0,k1):
    for g,k in ((f0,k0),(f1,k1)): e.scale=(k,)*3; e.keyframe_insert("scale",frame=g)
def pared(y=0,col='#E8C25A'):
    """fachada con puerta angosta"""
    box((3.0,.3,3.4),(-2.05,y,1.7),col,.04); box((3.0,.3,3.4),(2.05,y,1.7),col,.04); box((1.1,.3,1.1),(0,y,2.85),col,.04)
    box((1.3,.34,.12),(0,y,2.3),'#7B4A2B',.02)
    for sx in(-1,1): box((.12,.34,2.3),(sx*.6,y,1.15),'#7B4A2B',.02)
    luz((0,y+1.2,2.0),120,(1,.75,.45))
def posada(n):
    calle(n,'noche')
    for y in(-7.5,-5.5,-3.5): foquitos(y,3.4)
    luz((0,-6,3),260,(1,.8,.55)); luz((0,-9,2.5),120,(1,.7,.5))
def sc(i,n):
    if i==0:
        calle(n,'tarde'); b=beto((0,-5.5,0),0,'feliz'); b.walk(n,(0,-4.2,0),(0,-6.0,0))
        c=en(0,'caparazón'); s=capa(b,c); b.face('susto',c)
        g=[mujer((-1.1,-7.6,0),160,'feliz','#2E8B9B','#3A2418','chongo'),nino((1.0,-7.5,0),200,'feliz','#5DBB46')]
        for k,p in enumerate(g): p.idle(n,ph=k); senala(p,c+3,1 if k==0 else -1); risa(p,c+6,n)
        camera([(1,(1.5,-1.6,1.5),(0,-5.0,1.1)),(c,(1.3,-2.4,1.5),(0,-5.6,1.1)),(n,(1.2,-3.6,1.6),(0,-6.3,1.0))],30)
    elif i==1:
        posada(n); reloj(-1.4,-6.1,2.3,.5)
        a=mujer((-.6,-6.8,0),-10,'malo','#C8302A','#3A2418','largo'); a.idle(n); a.pose(1,armL=(-70,-40,0),armR=(-70,40,0))
        v=viejito((.6,-6.9,0),15,'malo',.9); v.idle(n,ph=2)
        b=beto((0,0,0),0,'nervioso'); b.walk(n,(.4,-10.5,0),(.3,-8.0,0))
        o=en(1,'ocho'); a.pose(o,armL=(-90,10,0),head=(0,0,-15))
        camera([(1,(-.4,-9.6,1.7),(-.9,-6.1,2.0)),(o-15,(.2,-11.5,1.8),(.2,-7.4,1.3)),(n,(.4,-12.0,2.0),(.2,-7.4,1.2))],30)
    elif i==2:
        posada(n); b=beto((0,-6,0),20,'nervioso'); b.idle(n); p=en(2,'pum'); capa(b,p); b.face('susto',p)
        b.pose(p,armL=(-30,40,0),armR=(-30,-40,0))
        for f in range(p+6,n,8): b.root.rotation_euler=(0,0,R(20+180*((f-p)/max(1,n-p)))); b.root.keyframe_insert("rotation_euler",frame=f)
        camera([(1,(1.2,-8.6,1.6),(0,-6,1.2)),(p,(1.0,-8.0,1.5),(0,-6,1.2)),(n,(1.4,-8.8,1.8),(0,-6,1.1))],30)
    elif i==3:
        posada(n); pared(-5.0); b=beto((0,-7.6,0),180,'nervioso'); s=capa(b,1)
        crecer(s,4,n//2,1.0,3.0)
        for g,y in ((1,-7.8),(n//2,-6.0),(n//2+5,-6.4),(n//2+15,-5.9),(n//2+22,-6.5)): b.root.location=(0,y,0); b.root.keyframe_insert("location",frame=g)
        b.face('susto',n//2+5)
        q=en(3,'cabía'); b.pose(q,armL=(-20,60,0),armR=(-20,-60,0))
        camera([(1,(2.6,-10.2,2.4),(0,-6,1.3)),(n,(3.2,-10.8,2.8),(0,-6,1.4))],30)
    elif i==4:
        posada(n); b=beto((0,-6.2,0),145,'triste'); s=capa(b,1); s.scale=(2.0,)*3; s.keyframe_insert("scale",frame=1); b.idle(n)
        g=[mujer((-1.4,-6.9,0),20,'feliz','#C8302A','#3A2418','largo'),viejito((1.4,-6.8,0),-20,'nervioso',.9),nino((-.7,-7.6,0),10,'feliz','#F26FA0',.6,'largo'),nino((.8,-7.6,0),-15,'nervioso','#3D8AA8')]
        for k,p in enumerate(g):
            p.idle(n,ph=k)
            if k%2: capa(p,12+k*8,.9); p.root.rotation_euler=(0,0,R(200 if k==3 else 160))
            else: risa(p,6,n)
        camera([(1,(0,-10.4,1.9),(0,-6.6,1.1)),(n,(0,-11.4,2.3),(0,-6.6,1.2))],30)
    else:
        calle(n,'dia'); pared(-5.0,'#8FD3E8'); reloj(1.6,-5.2,2.6,.42)
        b=beto((0,0,0),180,'feliz'); s=capa(b,1,.45); b.walk(n,(0,-8.6,0),(0,-6.6,0)); b.root.rotation_euler=(0,0,R(180))
        ca=en(5,'casi'); b.face('nervioso',ca)
        crecer(s,ca,ca+12,.45,.8)
        camera([(1,(1.4,-5.5,1.7),(0,-8.2,1.2)),(ca,(2.4,-6.6,1.6),(0,-7.4,1.1)),(n,(1.8,-9.8,1.6),(0,-6.8,1.0))],30)
correr(sc)
