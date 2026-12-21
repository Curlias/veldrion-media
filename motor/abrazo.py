import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
COLS=('#FFB020','#FF2A2A','#2AA8FF','#2AE84A','#FF3AC0')
def chuy(loc=(0,-6,0),rot=0,face='malo'):
    c=viejito(loc,rot,face); return c
def sofi(loc,rot=0,face='feliz'): return nino(loc,rot,face,'#F26FA0',.62,'largo')
def prende(c,f,k=12,seed=1,e=30,s=1.0):
    """foquitos de colores sobre el cuerpo desde el cuadro f"""
    random.seed(seed); g=empty((0,0,0),c.body)
    for q in range(k):
        a=random.uniform(0,6.283); z=random.uniform(-.25,.5)
        o=ball(.055*s,(.36*math.cos(a),.3*math.sin(a),z),'#FFD070',g); o.data.materials[0]=mat(COLS[q%5],.5,2.5)
    for p in ((-.3,-.2,.4),(.3,-.2,.4)):
        o=ball(.05*s,p,'#FFD070',g); o.data.materials[0]=mat(COLS[(int(p[0]*10))%5],.5,2.5)
    aparece(g,f,1,8)
    if e:
        l=luz((0,0,0),0,(1,.85,.55),.4); ob=[q for q in bpy.data.objects if q.data==l][0]; ob.parent=c.root; ob.location=(0,-1.1,2.2)
        l.keyframe_insert("energy",frame=max(1,f)); l.energy=e; l.keyframe_insert("energy",frame=f+8)
    return g,l if e else None
def abrazar(a,b,f):
    for c in (a,b): c.pose(max(1,f-8),armL=(-10,14,0),armR=(-10,-14,0)); c.pose(f,armL=(-85,-35,0),armR=(-85,35,0))
def tira(y,z=3.4,hasta=None):
    out=[]
    for q in range(13):
        x=-3+q*.5; o=ball(.08,(x,y,z-.35*math.sin(math.pi*q/12)),'#FFD070'); o.data.materials[0]=mat(COLS[q%5],.5,2.5); out.append(o)
        if hasta: ocultar(o,hasta)
    return out
def noche(n,hasta=None):
    calle(n,'noche'); ls=[]
    for y in (-3,-7,-11): tira(y,3.6,hasta); l=luz((0,y,3.3),160,(1,.8,.55)); ls.append(l)
    if hasta:
        for l in ls: l.keyframe_insert("energy",frame=hasta-1); l.energy=0; l.keyframe_insert("energy",frame=hasta)
def sc(i,n):
    if i==0:
        noche(n); a=mujer((-.35,-6,0),70,'feliz','#3D8AA8'); b=joven((.35,-6,0),-70,'feliz','#E8A23A',False)
        p=en(0,'abrazo'); f=en(0,'foquitos')
        a.walk(p,(-1.4,-6,0),(-.35,-6,0)); b.walk(p,(1.4,-6,0),(.35,-6,0)); abrazar(a,b,p)
        prende(a,f,12,1,40); prende(b,f+3,12,2,40)
        camera([(1,(.3,-10.6,1.7),(0,-6,1.2)),(f,(.3,-9.6,1.6),(0,-6,1.2)),(n,(.3,-10.4,1.9),(0,-6,1.3))],30)
    elif i==1:
        noche(n); ch=en(1,'chuy')
        for k,(x,y,r) in enumerate(((-2.2,-4.5,20),(2.0,-4.8,-20),(-1.0,-3.4,10))):
            c=(mujer((x,y,0),r,'feliz',('#F26FA0','#5DBB46','#E8A23A')[k]) if k!=2 else nino((x,y,0),r,'feliz','#5DBB46')); c.idle(n,ph=k); prende(c,1,10,k+3,25)
        d=chuy((1.4,-7.0,0),-15,'malo'); d.idle(n); d.pose(1,armL=(-70,-45,0),armR=(-70,45,0))
        camera([(1,(-.6,-10.2,2.0),(-.4,-4.4,1.3)),(ch,(-.2,-10.2,1.8),(.4,-5.6,1.2)),(n,(1.0,-9.6,1.5),(1.3,-7,1.3))],30)
    elif i==2:
        calle(n,'noche'); d=chuy((0,-6,0),0,'triste'); d.idle(n,amp=.01); d.pose(1,armL=(-70,-45,0),armR=(-70,45,0))
        for k,(x0,x1) in enumerate(((-3,3),(3.5,-3))):
            c=mujer((x0,-4.2-k,0),90 if x0<0 else -90,'feliz',('#F26FA0','#5DBB46')[k]); c.walk(n,(x0,-4.2-k,0),(x1,-4.2-k,0)); prende(c,1,10,k+7,25)
        camera([(1,(.2,-10.6,2.0),(0,-6,1.4)),(n,(.2,-8.6,1.6),(0,-6,1.5))],30)
    elif i==3:
        q=en(3,'luz'); noche(n,q)
        g=[mujer((-1.2,-6,0),15,'feliz','#3D8AA8'),nino((.2,-6.4,0),0,'feliz','#F2C230'),joven((1.4,-6,0),-15,'feliz','#C8302A',False)]
        for k,c in enumerate(g): c.idle(n,ph=k); c.face('susto',q+3); c.pose(q+3,head=(-20,0,0))
        camera([(1,(.2,-10.0,2.6),(0,-6,2.6)),(q,(.2,-10.0,2.4),(0,-6,2.0)),(n,(.2,-10.6,1.8),(0,-6,1.4))],30)
    elif i==4:
        calle(n,'noche'); d=chuy((.4,-6,0),-60,'malo'); d.idle(n); s=sofi((-3,-6,0),90,'feliz'); p=en(4,'abrazó')
        s.walk(p,(-3,-6.1,0),(-.15,-6.1,0)); s.pose(p,armL=(-80,-35,0),armR=(-80,35,0))
        d.face('nervioso',en(4,'refunfuñó')); d.pose(en(4,'refunfuñó'),armL=(-20,14,0),armR=(-20,-14,0))
        prende(s,1,8,9,20,.8)
        camera([(1,(-1.2,-9.4,1.5),(-1,-6,1.0)),(p,(-.2,-8.8,1.4),(0,-6,1.0)),(n,(.1,-8.2,1.5),(.2,-6,1.2))],30)
    elif i==5:
        calle(n,'noche'); d=chuy((.4,-6,0),-30,'feliz'); d.idle(n); s=sofi((-.2,-6.3,0),40,'feliz'); s.idle(n)
        b=en(5,'brilló'); abrazar(d,s,1); _,l=prende(d,b,26,11,60,1.2); prende(s,1,10,12,20,.8)
        l.keyframe_insert("energy",frame=b+10); l.energy=220; l.keyframe_insert("energy",frame=min(n-2,b+40))
        g=[mujer((-2.4,-8.4,0),30,'susto','#3D8AA8'),nino((2.3,-8.6,0),-30,'susto','#5DBB46'),joven((3.2,-7.2,0),-50,'susto','#C8302A',False)]
        for k,c in enumerate(g): c.idle(n,ph=k); c.face('feliz',en(5,'iluminó')); brazos_arriba(c,en(5,'iluminó'),n)
        camera([(1,(.2,-8.6,1.6),(.1,-6,1.3)),(b,(.2,-8.8,1.6),(.1,-6,1.3)),(n,(.2,-12.6,3.0),(0,-6.6,1.4))],30)
    else:
        noche(n); pts=((-1.1,-6,15),(-.4,-6.2,5),(.4,-6.2,-5),(1.1,-6,-15))
        g=[sofi((pts[1][0],pts[1][1],0),5,'feliz'),chuy((pts[2][0],pts[2][1],0),-5,'feliz'),mujer((pts[0][0],pts[0][1],0),15,'feliz','#3D8AA8'),joven((pts[3][0],pts[3][1],0),-15,'feliz','#C8302A',False)]
        for k,c in enumerate(g): c.idle(n,ph=k); c.pose(1,armL=(-30,60,0),armR=(-30,-60,0)); prende(c,1,12,20+k,25)
        camera([(1,(.2,-8.2,1.5),(0,-6,1.3)),(n,(.2,-10.4,2.2),(0,-6,1.4))],30)
correr(sc)
