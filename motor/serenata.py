import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
def mari(loc=(0,0,0),rot=0,face='triste'):
    return vestir(Char(loc,rot,skin='#D9A074',hair='#C9C4C2',style='chongo',face=face,scale=.95),'#BFD8E8','#9FB8C8')
def en_cama(c):
    c.root.location=(.5,1.75,-.1); sentado(c); box((1.2,1.2,.3),(.5,.95,.92),'#8FB8E0',.12)
def charola(x,y,z):
    box((.7,.45,.04),(x,y,z),'#E8E2D4',.02); box((.16,.16,.12),(x+.1,y,z+.08),'#E8443A',.04).data.materials[0]=mat('#E8443A',.15,.6); cone(.09,.09,.02,(x-.15,y,z+.03),'#FFFFFF',seg=20)
def cohete(x,y,z,f,col,k=14,r=1.6):
    m=mat(col,.4,14)
    for q in range(k):
        a=q/k*6.283; b=((q*7)%5-2)*.3; o=ball(.07,(x,y,z),col); o.data.materials[0]=m
        o.scale=(0,0,0); o.keyframe_insert("scale",frame=1); o.keyframe_insert("scale",frame=f); o.keyframe_insert("location",frame=f)
        o.scale=(1,1,1); o.keyframe_insert("scale",frame=f+3)
        o.location=(x+r*math.cos(a),y+b,z+r*math.sin(a)); o.keyframe_insert("location",frame=f+18)
        o.scale=(0,0,0); o.keyframe_insert("scale",frame=f+26)
def cohetes(n,x0=0,y0=20,z0=9,seed=2):
    random.seed(seed)
    for f in range(1,n,22): cohete(x0+random.uniform(-6,6),y0+random.uniform(-2,2),z0+random.uniform(-2,3),f,random.choice(('#FF5A5A','#FFD24A','#7AD7FF','#B07FE0','#7CFF9A')))
def cuarto(n,cortina=True):
    hospital(n,True); ventana(-1.4,2.86,2.0,1.3,1.2,'#141C40')
    if cortina: box((1.5,.08,1.5),(-1.4,2.75,2.0),'#9FC8C0',.03)
    reloj(1.7,2.85,2.6,.32)
def velita(c):
    e=empty((0,-.08,-.66),c.arms[1]); cone(.05,.05,.3,(0,0,.15),'#FFF6DC',e,seg=12); fl=ball(.05,(0,0,.36),'#FFC050',e,(.7,.7,1.6)); fl.data.materials[0]=mat('#FFC050',.5,25); return e
def edificio(y=4.0):
    e=empty((0,y,0)); W='#D8D4CC'
    box((12,1,2.8),(0,0,1.4),W,.02,e); box((12,1,3),(0,0,6.3),W,.02,e); box((5.2,1,2),(-3.4,0,3.8),W,.02,e); box((5.2,1,2),(3.4,0,3.8),W,.02,e)
    box((3.0,.3,2.6),(0,2.2,3.8),'#F4E6C8',.02,e).data.materials[0]=mat('#F4E6C8',.6,1.2)
    for x in (-4,-2,2,4):
        for z in (1.6,6.0): o=box((1.0,.1,.8),(x,-.52,z),'#FFE6A8',.02,e); o.data.materials[0]=mat('#FFE6A8' if (x+z)%3 else '#2A3050',.4,2 if (x+z)%3 else 0)
    box((12,.2,.2),(0,-.55,2.8),'#B0ABA2',.02,e); box((1.2,.06,.25),(-5,-.55,2.2),'#C8302A',.02,e); box((.25,.06,1.2),(-5,-.56,2.2),'#C8302A',.02,e)
    return e
def afuera(n):
    setup(n,'noche'); box((60,60,.2),(0,0,-.1),'#3A3E48',0,rough=.9)
    for x in (-3,0,3):
        for y in (-6,-2): box((.1,2.2,.01),(x+1.4,y,.01),'#E8E2D4',0)
    edificio(4.0); luz((0,1.5,5.5),160,(1,.85,.6)); luz((0,-2,3),120,(1,.7,.4)); cohetes(n)
def gente(n):
    random.seed(7); out=[]
    cs=('#C8302A','#3D8AA8','#5DBB46','#E08A3C','#8C4FD0','#F26FA0','#2E8B9B','#E8C25A','#7B4A2B','#3A4660','#F2EFEA','#C8643A')
    for q in range(14):
        x=-3.2+(q%7)*1.05+random.uniform(-.2,.2); y=-1.0-(q//7)*1.2+random.uniform(-.2,.2)
        k=.62 if q in (2,5,9,12) else 1.0
        c=Char((x,y,0),180+random.uniform(-15,15),skin=random.choice(('#D9A074','#C98B5E','#E0AC82')),shirt=cs[q%12],pants='#3A4660',hair=random.choice(('#22161A','#3A2418','#C9C4C2')),style=('fleco','largo','gorra','chongo')[q%4],face='feliz',scale=k)
        c.idle(n,ph=q); c.pose(1,armR=(-70,-10,0)); velita(c); out.append(c)
    return out
def ventanal(n,cara='susto',f=1):
    m=mari((-.15,4.1,2.8),0,cara); m.idle(n); e=enf((.45,4.5,2.8),-15,'feliz'); e.idle(n,ph=1); return m,e
def sc(i,n):
    if i==0:
        afuera(n); m,e=ventanal(n,'triste'); ocultar(e.root,1)
        v=en(0,'ventana'); m.pose(v,armL=(-60,20,0)); l=luz((0,4.2,4.4),0,(1,.85,.6)); l.keyframe_insert("energy",frame=1); l.energy=60; l.keyframe_insert("energy",frame=v)
        camera([(1,(2.0,-6.0,1.2),(0,4,5.5)),(v,(.6,-2.0,3.2),(0,4.6,3.9)),(n,(.3,-.2,3.7),(0,4.6,3.95))],30)
    elif i==1:
        cuarto(n); m=mari(); en_cama(m); m.idle(n)
        e=enf((-.7,-.3,0),25,'triste'); e.idle(n,ph=1); vv=en(1,'visitas'); e.pose(vv,head=(0,0,-20)); e.pose(vv+8,head=(0,0,20)); e.pose(vv+16,head=(0,0,-20)); e.pose(vv+24,head=(0,0,0))
        camera([(1,(2.6,-3.0,1.7),(.2,1.2,1.2)),(n,(2.0,-2.4,1.6),(-.2,.8,1.25))],30)
    elif i==2:
        cuarto(n,False); m=mari(); en_cama(m); m.idle(n); m.pose(1,head=(0,0,35)); charola(.5,1.1,1.12)
        for f in range(1,n,22):
            l=luz((-1.4,3.6,2.2),0,random.choice(((1,.4,.4),(1,.85,.3),(.5,.8,1)))); l.keyframe_insert("energy",frame=f); l.energy=180; l.keyframe_insert("energy",frame=f+2); l.energy=0; l.keyframe_insert("energy",frame=f+10)
        camera([(1,(1.5,-1.6,1.7),(.4,1.5,1.4)),(n,(1.1,-1.0,1.6),(.2,1.6,1.45))],30)
    elif i==3:
        cuarto(n); m=mari(); en_cama(m); m.idle(n); manos(m,1); m.pose(1,head=(-12,0,0))
        l=luz((.5,.8,2.8),0,(1,.85,.6)); l.keyframe_insert("energy",frame=1); l.energy=90; l.keyframe_insert("energy",frame=n)
        camera([(1,(.5,-1.2,1.6),(.5,1.7,1.5)),(n,(.5,-.4,1.55),(.5,1.7,1.55))],30)
    elif i==4:
        cuarto(n); m=mari(); en_cama(m); m.idle(n,amp=.005); manos(m,1); m.pose(1,head=(-20,0,0)); m.face('llanto',2)
        camera([(1,(.9,-.2,1.6),(.5,1.75,1.6)),(n,(.7,.4,1.62),(.5,1.75,1.62))],30)
    elif i==5:
        afuera(n); m,e=ventanal(n,'susto'); g=gente(n)
        ab=en(5,'abajo'); c=box((1.6,.08,1.9),(0,3.45,3.8),'#9FC8C0',.03)
        c.keyframe_insert("location",frame=2); c.location=(1.65,3.45,3.8); c.keyframe_insert("location",frame=ab)
        ca=en(5,'cantándole'); m.face('llanto',ca); m.pose(ca,armL=(-140,20,0))
        for q,p in enumerate(g):
            for f in range(ca+q%4,n,16): p.pose(f,body=(0,R(5),0)); p.pose(f+8,body=(0,R(-5),0))
        camera([(1,(0,-.8,3.9),(0,4.1,3.8)),(ab,(0,-1.2,3.6),(0,3.6,3.6)),(ab+20,(3.6,2.4,2.0),(-.6,-1.6,1.4)),(n,(3.2,2.8,2.6),(-.6,-1.4,1.3))],30)
    elif i==6:
        afuera(n); m,e=ventanal(n,'llanto'); e.pose(1,armL=(-90,40,0)); g=gente(n)
        camera([(1,(0,.6,3.9),(0,4.7,3.95)),(n,(0,-.6,3.6),(0,4.7,3.8))],30)
    else:
        afuera(n); m,e=ventanal(n,'feliz'); g=gente(n)
        for q,p in enumerate(g):
            for f in range(1+q%4,n,16): p.pose(f,body=(0,R(5),0)); p.pose(f+8,body=(0,R(-5),0))
        camera([(1,(3.0,1.5,1.7),(-.5,-1.6,1.3)),(n,(0,-9.5,5.0),(0,3,5.0))],30)
correr(sc)
