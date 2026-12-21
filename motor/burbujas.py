import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
def lalo(loc=(0,-6,0),rot=0,face='malo'): return Char(loc,rot,skin='#E0AC82',shirt='#C8302A',pants='#3A3A48',hair='#5A3A28',style='calvo',face=face,scale=1.08)
def grita(c,f0,f1):
    for f in range(f0,f1,8): c.pose(f,armL=(-30,70,0),armR=(-30,-70,0),body=(R(-8),0,0)); c.pose(f+4,armL=(-60,50,0),armR=(-60,-50,0),body=(R(4),0,0))
def cancha(n):
    setup(n,'dia'); box((60,80,.2),(0,0,-.1),'#4FA040',0,rough=.95)
    for x in(-6,6): box((.12,40,.03),(x,0,.01),'#FFFFFF',0)
    box((12,.12,.03),(0,6,.01),'#FFFFFF',0); box((12,.12,.03),(0,-14,.01),'#FFFFFF',0)
    for x in(-1.8,1.8): cone(.07,.07,2.2,(x,6,1.1),'#FFFFFF')
    tube([(-1.8,6,2.2),(1.8,6,2.2)],.07,'#FFFFFF',None); box((3.6,1.5,.02),(0,6.75,2.2),'#E8E8E8',0); box((3.6,.02,2.2),(0,7.5,1.1),'#E8E8E8',0)
    for y in range(-12,8,4):
        for x in(-8.5,8.5): box((2,3.6,1.2),(x,y,.6),'#9A9AA8',.05)
    random.seed(3)
    gente([(sx*(7.5+random.uniform(0,1.5)),y+random.uniform(-1,1),90*sx) for y in range(-12,6,2) for sx in(-1,1)])
def sc(i,n):
    if i==0:
        calle(n); l=lalo(); l.idle(n); grita(l,1,n); boca_burbujas(l,1,n,18,.8,1)
        a=Char((-1.4,-7.2,0),30,shirt='#F5C518',style='largo',hair='#3A2418',face='feliz'); a.idle(n); risa(a,1,n); senala(a,1,1)
        camera([(1,(.6,-10.4,2.2),(0,-6,2.2)),(n,(.4,-9.2,2.3),(0,-6,2.5))],30)
    elif i==1:
        calle(n); a=lalo((-1.0,-6,0),-70,'malo'); b=Char((1.0,-6,0),70,skin='#C98B5E',shirt='#3D8AA8',pants='#22222A',hair='#22161A',style='gorra',face='malo',scale=1.08)
        a.idle(n); b.idle(n,ph=1); grita(a,1,n); grita(b,5,n); p=en(1,'burbujas')
        boca_burbujas(a,1,n,10,.6,2); boca_burbujas(b,6,n,10,.6,3)
        camera([(1,(.2,-11.6,2.1),(0,-6,1.9)),(n,(.2,-10.6,2.2),(0,-6,2.1))],30)
    elif i==2:
        calle(n); l=lalo((0,-6,0),0,'feliz'); l.idle(n); h=empty((0,-.12,-.52),l.arms[1]); cone(.035,.035,.6,(0,0,.15),'#8A5528',h); box((.3,.12,.12),(0,0,.45),'#55555F',.02,h)
        p=en(2,'pegó'); q=en(2,'volando')
        for f in range(1,p,12): l.pose(f,armR=(-130,-10,0)); l.pose(f+6,armR=(-60,-10,0))
        l.face('susto',p); l.pose(p,armL=(-20,14,0)); l.pose(p+4,armL=(-160,30,0))
        boca_burbujas(l,p,n,40,1.4,4)
        l.root.keyframe_insert("location",frame=q-6); l.root.location=(0,-6,1.6); l.root.keyframe_insert("location",frame=q+8); l.root.location=(0,-6,0); l.root.keyframe_insert("location",frame=min(n,q+24))
        camera([(1,(.4,-9.6,2.0),(0,-6,1.8)),(n,(.4,-10.6,2.6),(0,-6,2.6))],30)
    elif i==3:
        cancha(n); random.seed(1)
        for k in range(4):
            c=Char((random.uniform(-3,3),random.uniform(-4,2),0),random.uniform(-90,90),shirt=('#C8302A','#F5F5F5')[k%2],pants='#22222A',hair='#22161A',style='fleco',face='malo')
            c.walk(n,c.root.location.copy(),(random.uniform(-3,3),random.uniform(-4,2),0))
        b=ball(.2,(0,-1,.2),'#FFFFFF'); b.keyframe_insert("location",frame=1); b.location=(1.5,1,.2); b.keyframe_insert("location",frame=n)
        camera([(1,(0,-16,5),(0,0,1)),(n,(0,-14,4),(0,1,1))],28)
    elif i==4:
        cancha(n); p=en(4,'perdió'); q=en(4,'minuto')
        k=Char((0,1.6,0),180,shirt='#C8302A',pants='#22222A',hair='#22161A',style='gorra',face='susto'); k.root.location=(0,5.4,0); k.root.rotation_euler=(0,0,R(0))
        k.pose(p,armL=(-90,60,0),armR=(-90,-60,0))
        b=ball(.2,(0,-1,.2),'#FFFFFF'); b.keyframe_insert("location",frame=1); b.keyframe_insert("location",frame=p-12); b.location=(1.2,6.4,1.4); b.keyframe_insert("location",frame=p); b.location=(1.0,7.2,.2); b.keyframe_insert("location",frame=p+8)
        camera([(1,(-1,-6,1.6),(0,3,1.2)),(n,(-.6,-2,1.8),(.4,6,1.2))],30)
    elif i==5:
        calle(n,'tarde'); random.seed(7); p=en(5,'desapareció'); f=max(2,p-25)
        for k in range(26): burbujas(random.uniform(-8,8),random.uniform(-20,6),random.uniform(.5,3),f+k,n,9,3.2,k+10)
        camera([(1,(4,-26,7),(0,-6,2)),(n,(3,-22,9),(0,-6,4))],28)
    else:
        calle(n,'tarde'); l=lalo((0,-6,0),0,'nervioso'); l.idle(n); senala(l,1,1); burbujas(0,-6.6,1.0,1,n,30,1.1,30)
        for f in range(1,n,20): l.pose(f,armR=(-95,-5,0)); l.pose(f+10,armR=(-85,-5,0))
        camera([(1,(.5,-9.2,2.0),(0,-6,1.9)),(n,(.4,-8.6,2.0),(0,-6,2.0))],30)
correr(sc)
