import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
def beto(loc=(0,-6,0),rot=0,face='malo'): return Char(loc,rot,skin='#E0AC82',shirt='#3D8AA8',pants='#22222A',hair='#2A1A12',style='fleco',face=face)
def paty(loc=(1.6,-6,0),rot=-20,face='feliz'): return Char(loc,rot,skin='#C98B5E',shirt='#F26FA0',pants='#3A4660',hair='#22161A',style='largo',face=face)
def nieve(x,y,n,f0=1,k=70,r=1.1,z0=5.5,per=46,seed=1):
    random.seed(seed)
    for _ in range(k):
        o=ball(random.uniform(.035,.07),(x,y,z0),'#FFFFFF',rough=.9,seg=8); px,py=x+random.uniform(-r,r),y+random.uniform(-r,r)*.7; ph=random.randint(0,per-1)
        o.scale=(0,0,0); o.keyframe_insert("scale",frame=1); o.keyframe_insert("scale",frame=max(1,f0)); o.scale=(1,1,1); o.keyframe_insert("scale",frame=f0+2)
        for g in range(f0-ph,n+per,per):
            o.location=(px,py,z0); o.keyframe_insert("location",frame=g); o.location=(px+random.uniform(-.2,.2),py,.05); o.keyframe_insert("location",frame=g+per-1)
def nubecita(c,n,f=1): return nube(c.root,(0,0,3.3),n,False,1.1,f,True)
def monton(x,y,keys):
    o=ball(.9,(x,y,0),'#F4FAFF',sc=(0,0,0),rough=.85)
    for f,k in keys: o.scale=(k,k*.9,k*.45); o.keyframe_insert("scale",frame=max(1,f))
    return o
def tapar(c,f):
    e=empty((0,0,0),c.body); ball(.62,(0,0,.3),'#F4FAFF',e,(1,.95,1.15),rough=.85); ball(.5,(0,0,.95),'#FFFFFF',e,(1,.95,.7),rough=.85)
    h=empty((0,0,HT),c.head); ball(.38,(0,0,0),'#FFFFFF',h,(1.1,1.1,.45),rough=.85)
    for o in (e,h): aparece(o,f,1,12)
def sol(c,f=1,e=260):
    s=empty((0,0,HT+1.3),c.head); o=ball(.32,(0,0,0),'#FFD24A',s); o.data.materials[0]=mat('#FFD24A',.4,6)
    for q in range(8): a=q*.785; b=box((.07,.07,.26),(.55*math.cos(a),0,.55*math.sin(a)),'#FFB020',.02,s,(0,-a+R(90),0)); b.data.materials[0]=mat('#FFB020',.4,5)
    aparece(s,f,1,10); l=luz((0,0,0),e,(1,.85,.5),.5); ob=[q for q in bpy.data.objects if q.data==l][0]; ob.parent=c.root; ob.location=(0,-1.2,3.4)
    for g in range(1,700,30): s.rotation_euler=(0,R(g*1.5),0); s.keyframe_insert("rotation_euler",frame=g)
    return s
def sc(i,n):
    if i==0:
        calle(n); b=beto(face='malo'); b.idle(n); nubecita(b,n); nieve(0,-6,n); monton(0,-6,[(1,.3),(n,.9)])
        for f in range(1,n,10): b.pose(f,armL=(-20,60,0),armR=(-20,-60,0)); b.pose(f+5,armL=(-30,40,0),armR=(-30,-40,0))
        camera([(1,(.3,-8.4,2.0),(0,-6,1.9)),(n,(.3,-10.4,2.6),(0,-6,2.2))],30)
    elif i==1:
        calle(n); b=beto(face='malo'); b.idle(n); nubecita(b,n); nieve(0,-6,n,k=90)
        keys=[(1,.9)]
        for w,k in (('sol',1.2),('tarea',1.5),('sopa',1.8)): q=en(1,w); keys+=[(q,keys[-1][1]),(q+8,k)]; b.pose(q,armR=(-110,-20,0)); b.pose(q+8,armR=(-30,-14,0))
        monton(0,-6,keys)
        camera([(1,(-.8,-9.6,1.8),(0,-6,1.6)),(n,(.8,-9.6,2.0),(0,-6,1.7))],30)
    elif i==2:
        calle(n); b=beto(face='triste'); b.idle(n,amp=.005); nubecita(b,n); nieve(0,-6,n,k=90); monton(0,-6,[(1,1.8),(n,2.1)]); tapar(b,6)
        g=[Char((-1.8,-7.6,0),30,shirt='#5DBB46',face='feliz'),Char((1.8,-7.6,0),-30,shirt='#E8604A',style='largo',face='feliz')]
        for k,c in enumerate(g): c.idle(n,ph=k); senala(c,1,1 if k==0 else -1); risa(c,10+k*3,n)
        camera([(1,(.2,-9.0,2.2),(0,-6,1.8)),(n,(.2,-11.6,2.8),(0,-6,1.8))],30)
    elif i==3:
        calle(n); p=paty((0,-6,0),0,'feliz'); p.idle(n); sol(p,max(2,en(3,'sol')))
        brazos_arriba(p,en(3,'gracias'),en(3,'gracias')+24)
        camera([(1,(.2,-9.4,2.2),(0,-6,2.0)),(n,(.2,-10.4,2.6),(0,-6,2.6))],30)
    elif i==4:
        calle(n); b=beto((-.9,-6,0),30,'triste'); b.idle(n); nubecita(b,n); nieve(-.9,-6,n,k=50,r=.8); monton(-.9,-6,[(1,1.2)])
        p=paty((.9,-6,0),-30,'feliz'); p.idle(n,ph=1); sol(p,1); b.pose(en(4,'cómo'),armR=(-80,-40,0))
        camera([(1,(.8,-10.0,2.4),(-.3,-6,1.9)),(n,(.4,-9.2,2.2),(-.5,-6,1.9))],30)
    elif i==5:
        calle(n); b=beto((-.9,-6,0),30,'nervioso'); b.idle(n); nubecita(b,n); nieve(-.9,-6,n,k=50,r=.8); monton(-.9,-6,[(1,1.2)])
        p=paty((.9,-6,0),-30,'feliz'); p.idle(n,ph=1); sol(p,1); senala(p,en(5,'fácil'),-1)
        camera([(1,(1.6,-9.4,2.3),(.6,-6,2.0)),(n,(1.2,-8.6,2.2),(.6,-6,2.1))],30)
    elif i==6:
        calle(n); b=beto((0,-6,0),0,'malo'); b.idle(n); nubecita(b,n); nieve(0,-6,n,k=50,r=.8)
        q=en(6,'cayó'); b.face('susto',max(2,q-6))
        random.seed(7)
        for k in range(26):
            o=ball(random.uniform(.25,.55),(0,-6,0),'#F4FAFF',rough=.85); x,y=random.uniform(-.9,.9),-6+random.uniform(-.7,.7); z1=random.uniform(.2,1.9); g=q+k//3
            o.location=(x,y,9); o.keyframe_insert("location",frame=1); o.keyframe_insert("location",frame=g); o.location=(x,y,z1); o.keyframe_insert("location",frame=g+8)
        monton(0,-6,[(1,1.0),(q,1.0),(q+12,2.4)])
        camera([(1,(.2,-9.6,2.0),(0,-6,1.9)),(q,(.2,-9.6,2.0),(0,-6,1.9)),(n,(.4,-12.0,3.0),(0,-6,1.6))],30)
    else:
        calle(n,'tarde'); monton(0,-6,[(1,2.4)])
        for k in range(18): ball(.4,(math.cos(k)*1.0,-6+math.sin(k)*.7,.4+(k%4)*.35),'#F4FAFF',rough=.85)
        h=empty((0,-6,2.0)); ball(.27,(0,0,0),'#E0AC82',h); box((.6,.6,.2),(0,.03,.32),'#2A1A12',.05,h)
        for sx in(-1,1): ball(.04,(sx*.1,-.26,.06),'#151515',h,(1,.25,1.5))
        for f in range(1,n,8): h.rotation_euler=(0,0,R(15)); h.keyframe_insert("rotation_euler",frame=f); h.rotation_euler=(0,0,R(-15)); h.keyframe_insert("rotation_euler",frame=f+4)
        p=paty((1.7,-7,0),-30,'feliz'); p.idle(n); sol(p,1,150); risa(p,1,n)
        camera([(1,(.6,-10.4,2.6),(.3,-6,1.8)),(n,(.6,-11.4,3.0),(.3,-6,1.8))],30)
correr(sc)
