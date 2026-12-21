import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
def lupe(loc=(0,0,0),rot=0,face='triste'): return mujer(loc,rot,face,'#7A4E9B','#8A8580','chongo')
def tono(loc=(0,0,0),rot=0,face='triste'):
    c=joven(loc,rot,face,'#4F7F6A',False); ball(.54,(0,.03,.82),'#F2C230',c.head,(1.04,1.04,.58)); box((.95,.5,.05),(0,-.3,.56),'#E0A820',.03,c.head); return c
def mariposa(loc=(0,0,0),s=.35,n=300,parent=None,glow=40):
    e=empty(loc,parent); e.scale=(s,)*3; ball(.06,(0,0,0),'#EDE6D8',e,(1,3.2,1)); m=mat('#FFFFFF',.4,1.6)
    for sx in (-1,1):
        w=empty((0,0,0),e)
        for p,r in (((sx*.34,-.12,0),.36),((sx*.27,.26,0),.26)):
            o=ball(r,p,'#FFFFFF',w,(1,.8,.07)); o.data.materials[0]=m
        for f in range(1,n+20,8):
            w.rotation_euler=(0,R(-sx*55),0); w.keyframe_insert("rotation_euler",frame=f)
            w.rotation_euler=(0,R(sx*15),0); w.keyframe_insert("rotation_euler",frame=f+4)
    if glow:
        l=luz((0,0,0),glow,(.9,.95,1),.3); ob=[q for q in bpy.data.objects if q.data==l][0]; ob.parent=e; ob.location=(0,0,.6)
    return e
def vuelo(e,keys):
    for f,p in keys: e.location=p; e.keyframe_insert("location",frame=f)
def recamara(n,ventana_luz=True):
    casa(n,True,'#E9C9A0'); ventana(1.6,2.86,2.2,1.3,1.2,'#1A2350'); ball(.12,(1.9,2.8,2.55),'#F4F1EC',sc=(1,.2,1))
    if ventana_luz: luz((1.6,2.2,2.2),40,(.6,.7,1))
def cerros(n):
    setup(n,'noche'); box((60,60,.2),(0,0,-.1),'#2F4A3A',0,rough=.9)
    for x,y,s in ((-6,10,4),(4,14,5),(12,9,3.5),(-14,16,6),(0,24,7)): ball(s,(x,y,-s*.4),'#2A4436',sc=(1.6,1,1),rough=.9)
    for x,y in ((-3,2),(2.6,4),(-1.4,7),(3.4,9)): tree(x,y,.8,'#234A33')
    luz((0,-2,6),120,(.55,.62,1)); ball(.6,(-6,30,12),'#F4F1EC',rough=.3).data.materials[0]=mat('#F4F1EC',.3,3)
def ciudad(n):
    setup(n,'noche'); box((60,60,.2),(0,0,-.1),'#3A3E48',0); random.seed(4)
    for k in range(14):
        x=-9+k*1.4; h=random.uniform(3,9); y=random.uniform(4,9); box((1.2,1.2,h),(x,y,h/2),'#2A2F3E',.02,rough=.9)
        for z in range(1,int(h)-1):
            if random.random()<.45: o=box((.25,.05,.3),(x+random.choice((-.3,.3)),y-.62,z+.5),'#FFD58A',0); o.data.materials[0]=mat('#FFD58A',.5,2)
    luz((0,0,6),140,(.7,.75,1))
def obra(n):
    setup(n,'noche'); box((30,30,.2),(0,0,-.1),'#7A6A58',0,rough=.95); box((8,.3,3),(0,3,1.5),'#8A8F98',.02,rough=.9)
    for x in (-3,-1,1,3): box((.25,.25,4.5),(x,2.6,2.25),'#6E737C',.01)
    for q in range(10): box((.4,.2,.2),(-2.8+(q%5)*.42,1.6,.1+(q//5)*.21),'#B5543A',.01)
    caja(1.6,.4,.3,.6); luz((-1.2,-1.0,2.6),120,(1,.75,.45)); luz((2,-2.4,2.0),40,(.6,.7,1))
def sc(i,n):
    if i==0:
        calle(n,'noche'); l=lupe((0,-6,0),0,'triste'); l.idle(n); manos(l,1)
        e=mariposa((0,-6.8,1.1),.3,n,glow=12); r=en(0,'reza'); v=en(0,'vuela')
        vuelo(e,[(1,(0,-6.8,1.05)),(r,(0,-6.9,1.25)),(v,(.6,-7.2,2.6)),(n,(2.2,-8.6,4.4))])
        l.face('feliz',v); l.pose(v,head=(-25,0,0))
        camera([(1,(.2,-8.2,1.7),(0,-6.4,1.7)),(v,(.4,-9.4,2.3),(.3,-7,2.2)),(n,(1.2,-11.6,3.4),(1.6,-8.2,3.6))],30)
    elif i==1:
        casa(n,True); l=lupe((.2,.3,0),0,'triste'); l.idle(n,amp=.01); manos(l,1)
        foto(1.3,2.85,2.0,tono((0,0,0),0,'feliz'),.7,.9)
        for k in range(3): vela(-1.2+k*.3,2.2,0,None,25)
        box((1.2,.5,.9),(-1.0,2.3,.45),'#8A5528',.04)
        t=en(1,'toño')
        camera([(1,(.2,-3.8,1.6),(.2,.3,1.5)),(t,(.6,-3.4,1.9),(1.2,2,1.9)),(n,(.9,-2.4,2.0),(1.3,2.8,2.0))],30)
    elif i==2:
        recamara(n); l=lupe((1.6,1.6,0),180,'triste'); l.idle(n,amp=.01); manos(l,1)
        tube([(0,-.25,.25),(.06,-.3,0),(0,-.32,-.25),(-.06,-.3,0),(0,-.25,.25)],.02,'#C9A86A',l.body)
        camera([(1,(-1.2,-2.4,1.8),(1.4,1.6,1.7)),(n,(-.2,-1.0,1.8),(1.6,2.0,1.9))],30)
    elif i==3:
        cerros(n); e=mariposa((0,0,0),.6,n,glow=60)
        vuelo(e,[(1,(-1.6,-.5,1.4)),(n//2,(.4,4,2.6)),(n,(2.4,9,3.8))])
        camera([(1,(-2.8,-4.0,1.6),(-1.6,-.5,1.4)),(n//2,(-1.2,.2,2.4),(.4,4,2.6)),(n,(.8,4.8,3.2),(2.4,9,3.8))],30)
    elif i==4:
        ciudad(n); e=mariposa((0,0,0),.45,n,glow=60)
        vuelo(e,[(1,(-4,-1,5)),(n,(3,1.5,2.4))])
        camera([(1,(-4.6,-5.8,4.6),(-4,-1,4.8)),(n,(1.2,-3.6,2.6),(3,1.5,2.4))],30)
    elif i==5:
        obra(n); t=tono((1.6,-.2,.25),-10,'triste'); t.idle(n,amp=.01)
        for h in t.legs: h.rotation_euler=(R(-80),0,0)
        t.pose(1,armR=(-75,-20,0)); ball(.12,(0,-.1,-.5),'#D9A35A',t.arms[1],(1.2,1,.8))
        h=en(5,'hombro'); e=mariposa((0,0,0),.22,n,glow=40)
        vuelo(e,[(1,(-2.5,-2,2.6)),(h-6,(1.0,-.6,1.9)),(h,(1.18,-.3,1.55)),(n,(1.18,-.3,1.55))])
        t.face('susto',h); t.pose(h,head=(0,0,35))
        camera([(1,(-1.0,-4.4,1.7),(1.0,0,1.3)),(h,(.4,-3.2,1.9),(1.5,-.2,1.6)),(n,(.9,-2.6,1.9),(1.5,-.2,1.6))],30)
    elif i==6:
        obra(n); t=tono((1.6,-.2,.25),-10,'llanto'); t.idle(n,amp=.01)
        for h in t.legs: h.rotation_euler=(R(-80),0,0)
        tel(t); t.pose(1,armR=(-150,-20,0))
        e=mariposa((1.18,-.3,1.55),.22,n,glow=25)
        camera([(1,(.6,-3.0,1.8),(1.5,-.2,1.6)),(n,(1.2,-2.2,1.8),(1.6,-.2,1.7))],30)
    else:
        recamara(n); l=lupe((1.6,1.4,0),-25,'feliz'); l.idle(n); tel(l); l.pose(1,armR=(-150,-20,0)); brillo(l,90)
        e=mariposa((0,0,0),.22,n,glow=40); vuelo(e,[(1,(1.6,3.2,2.4)),(n//2,(1.2,1.3,2.3)),(n,(1.25,1.15,1.75))])
        camera([(1,(-.4,-2.6,1.7),(1.5,1.4,1.7)),(n,(.4,-1.6,1.8),(1.6,1.6,1.9))],30)
correr(sc)
