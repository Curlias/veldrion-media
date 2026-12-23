import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
ORO='#F2C230'
def chuy(loc=(0,0,0),rot=0,face='triste'):
    return rebozo(loc,rot,face)
def escoba(c):
    e=empty((0,-.05,-.45),c.arms[1]); e.rotation_euler=(R(20),0,0)
    tube([(0,0,.5),(0,0,-1.0)],.025,'#A8783A',e); cone(.16,.08,.35,(0,0,-1.15),'#D9B860',e,seg=10); return e
def barrer(c,n,f0=1):
    for f in range(f0,n,16): c.pose(f,armR=(-30,-35,0),body=(0,0,R(8))); c.pose(f+8,armR=(-30,20,0),body=(0,0,R(-8)))
def campana(parent,loc,f,s=1.0,pop=True):
    e=empty(loc,parent); m=mat(ORO,.25,3)
    for o in (cone(.13,.05,.2,(0,0,0),ORO,e,seg=24),cone(.14,.14,.025,(0,0,-.1),ORO,e,seg=24),ball(.035,(0,0,-.13),'#C9A227',e),ball(.03,(0,0,.11),'#C9A227',e)): o.data.materials[0]=m
    if pop: aparece(e,f,s,8)
    else: e.scale=(s,)*3
    for g in range(max(1,f),f+600,12):
        e.rotation_euler=(0,R(22),0); e.keyframe_insert("rotation_euler",frame=g); e.rotation_euler=(0,R(-22),0); e.keyframe_insert("rotation_euler",frame=g+6)
    return e
def sobre(c,f,k=1,dz=0,seed=1,dt=3,s=1.0):
    random.seed(seed); out=[]
    for q in range(k):
        a=q*2.39996; r=.0 if q==0 else .3+.2*math.sqrt(q); out.append(campana(c.head,(r*math.cos(a),r*math.sin(a)*.5,1.25+dz+.28*math.sqrt(q)+random.uniform(0,.2)),f+q*dt,s))
    return out
def iglesia(x=0,y=2):
    e=empty((x,y,0)); box((5,3,3.6),(0,0,1.8),'#F3E3C3',.06,e,rough=.85); box((5.3,3.3,.3),(0,0,3.7),'#C8643A',.06,e)
    box((1.4,.2,2.2),(0,-1.5,1.1),'#7B4A2B',.06,e); ball(.7,(0,-1.52,2.2),'#7B4A2B',e,(1,.2,1))
    box((1.5,1.5,2.6),(-1.6,0,5.1),'#F3E3C3',.06,e,rough=.85); box((.8,1.6,1.0),(-1.6,0,5.2),'#2A2230',.06,e); cone(1.1,.05,1.2,(-1.6,0,7.0),'#C8643A',e,seg=4,rot=(0,0,R(45)))
    campana(e,(-1.6,-.86,5.3),1,2.4,False)
    box((.12,.12,.9),(-1.6,0,8.0),ORO,.02,e); box((.5,.12,.12),(-1.6,0,8.15),ORO,.02,e)
    for sx in (-1,1): box((.5,.12,.9),(sx*1.7,-1.52,2.2),'#7FC8F0',.04,e)
    return e
def plaza(n,sky='dia'):
    setup(n,sky); box((80,80,.2),(0,0,-.1),'#C9B89A',0,rough=.95); box((10,7,.04),(0,-3,0),'#D9CCB0',0,rough=.9); iglesia(0,2.2)
    for sx in (-1,1):
        house(sx*7.5,-2,90 if sx>0 else -90,'#F29CB0' if sx>0 else '#8FD3E8','#7A4E9B' if sx>0 else '#3B5B92'); tree(sx*4.6,-1,.8)
    if sky=='noche':
        foquitos(-3,3.6); foquitos(-6,3.6); luz((0,-4,3.5),300,(1,.8,.55)); luz((0,-1,2.5),160,(1,.75,.5))
def gente_fila(n,y0=-3.2,x0=.7):
    cs=('#E08A3C','#3D8AA8','#5DBB46','#C8302A','#8C4FD0','#F26FA0','#2E8B9B','#E8C25A'); out=[]
    for q in range(8):
        x=x0+.12*q*(-1)**q; y=y0-q*.8
        c=Char((x,y,0),165,skin=('#D9A074','#C98B5E','#E0AC82')[q%3],shirt=cs[q],pants='#3A4660',hair=('#22161A','#3A2418','#E4E0DC')[q%3],style=('fleco','largo','gorra','chongo')[q%4],face='feliz',scale=.95 if q%3 else .85)
        c.idle(n,ph=q); out.append(c)
    return out
def sc(i,n):
    if i==0:
        plaza(n); a=Char((-.7,-4,0),-60,skin='#C98B5E',shirt='#3D8AA8',pants='#3A4660',hair='#22161A',face='feliz'); b=mujer((.7,-4,0),60,'feliz','#F26FA0','#3A2418','largo')
        a.idle(n); b.idle(n,ph=1); a.pose(1,armL=(-80,-20,0)); box((.25,.2,.12),(0,-.12,-.52),'#C98B5E',.05,a.arms[0])
        g=en(0,'gracias'); b.pose(g,armR=(-60,-30,0)); sobre(a,g,1)
        v=viejito((-2.0,-5.4,0),-20,'feliz',.9); v.idle(n,ph=2); sobre(v,1,2,s=.9,dt=1,seed=3); m=nino((2.0,-5.6,0),20,'feliz','#F2C230'); m.idle(n,ph=3); sobre(m,1,1,s=.9)
        camera([(1,(.6,-10.5,2.2),(0,-4.2,1.6)),(g,(.2,-8.0,2.0),(-.3,-4,1.8)),(n,(-.2,-7.2,2.1),(-.5,-4,2.1))],30)
    elif i==1:
        plaza(n); c=chuy((0,-1.0,0),0,'triste'); escoba(c); barrer(c,n); c.root.location=(0,-.6,0)
        for g,x in ((1,-1.0),(n,.8)): c.root.location=(x,-.6,0); c.root.keyframe_insert("location",frame=g)
        camera([(1,(-1.2,-5.0,1.5),(0,-.6,1.3)),(n,(1.0,-4.6,1.6),(.4,-.6,1.35))],30)
    elif i==2:
        plaza(n); c=chuy((0,-1.2,0),-10,'triste'); escoba(c); barrer(c,n)
        cs=('#E08A3C','#5DBB46','#C8302A')
        for q in range(3):
            p=Char((0,0,0),90,skin='#D9A074',shirt=cs[q],pants='#3A4660',hair='#22161A',style=('fleco','largo','gorra')[q],face='malo')
            p.walk(n,(-3.2+q*1.3,-2.4-q*.4,0),(2.4+q*1.3,-2.4-q*.4,0)); p.root.rotation_euler=(0,0,R(90))
        nv=en(2,'nunca'); c.pose(nv,head=(R(0),0,0),armR=(-10,0,0)); c.face('llanto',nv)
        camera([(1,(2.2,-6.0,1.7),(0,-1.2,1.3)),(nv,(.6,-4.0,2.2),(0,-1.2,2.0)),(n,(.4,-3.6,2.6),(0,-1.2,2.4))],30)
    elif i==3:
        plaza(n,'noche'); c=chuy((0,-1.6,0),-30,'triste'); escoba(c); c.idle(n)
        k=nino((0,0,0),0,'feliz','#F26FA0',.6,'largo'); k.walk(min(n,int(n*.45)),(1.8,-3.8,0),(.8,-2.4,0)); k.root.rotation_euler=(0,0,R(150)); k.idle(n)
        g=en(3,'gracias'); k.pose(g,armR=(-120,-10,0),armL=(-120,10,0)); c.face('susto',g); c.root.rotation_euler=(0,0,R(-30)); c.root.keyframe_insert("rotation_euler",frame=g); c.root.rotation_euler=(0,0,R(-60)); c.root.keyframe_insert("rotation_euler",frame=g+10)
        camera([(1,(1.8,-7.0,1.5),(.6,-2.2,1.0)),(n,(.6,-5.6,1.3),(.4,-2.0,1.0))],30)
    elif i==4:
        plaza(n,'noche'); c=chuy((0,-1.6,0),-40,'susto'); escoba(c); c.idle(n)
        k=nino((.8,-2.4,0),140,'feliz','#F26FA0',.6,'largo'); k.idle(n)
        s=en(4,'sonó'); sobre(c,s,1,s=1.2); c.face('llanto',s+10); c.pose(s+10,armL=(-120,30,0)); l=luz((0,-2.4,3.0),0); l.keyframe_insert("energy",frame=s); l.energy=120; l.keyframe_insert("energy",frame=s+8)
        camera([(1,(-.4,-5.0,1.6),(0,-1.6,1.6)),(s,(-.3,-4.4,2.0),(0,-1.6,2.1)),(n,(-.2,-4.2,2.2),(0,-1.6,2.3))],30)
    elif i==5:
        plaza(n,'noche'); c=chuy((-.5,-1.4,0),-40,'feliz'); escoba(c); c.idle(n); c.face('llanto',2)
        k=nino((.3,-2.3,0),130,'feliz','#F26FA0',.6,'largo'); k.idle(n)
        gente_fila(n); sobre(c,1,1,s=1.2,dt=1)
        s=en(5,'sonaron'); sobre(c,s,24,dz=.1,seed=5,dt=2)
        camera([(1,(-4.2,-8.0,2.2),(.4,-4.0,1.3)),(s,(-2.4,-7.6,2.6),(-.4,-1.6,2.3)),(n,(-2.0,-8.0,3.3),(-.4,-1.6,3.0))],30)
    else:
        plaza(n,'noche'); c=chuy((0,-1.4,0),0,'feliz'); escoba(c); c.idle(n); sobre(c,1,25,dz=.1,seed=5,dt=0,s=1.0)
        gente_fila(n,-3.0,2.2)
        camera([(1,(-.6,-6.5,2.0),(0,-1.4,2.2)),(n,(-.6,-11.0,3.2),(0,1.5,4.6))],30)
correr(sc)
