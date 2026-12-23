import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
CAFE='#8A5A32'
def lalo(loc=(0,0,0),rot=0,face='feliz'):
    return Char(loc,rot,skin='#D9A074',shirt='#2F7A66',pants='#3A4660',hair='#3A2418',style='fleco',face=face,scale=.9)
PUNTAS={}
def cuerno(parent,sx):
    e=empty((sx*.26,.05,.8),parent); e.rotation_euler=(0,R(sx*22),0)
    tube([(0,0,0),(sx*.14,0,.3),(sx*.34,.03,.55),(sx*.42,.05,.78)],.05,CAFE,e); pts=[(sx*.42,.05,.78)]
    for p in ((sx*.1,0,.22),(sx*.25,.02,.42),(sx*.36,.04,.62)):
        q=(p[0]-sx*.02,-.06,p[2]+.26); tube([p,q],.035,CAFE,e); pts.append(q)
    PUNTAS[e.name]=pts
    return e
def cuernos(c,f,k=1.0,pop=True):
    e=empty((0,0,0),c.head); cuerno(e,-1); cuerno(e,1)
    if pop: aparece(e,f,k,8)
    else:
        for cu in e.children: cu.scale=(k,)*3
    return e
def crecer(e,keys):
    for cu in e.children:
        for g,k in keys: cu.scale=(k,)*3; cu.keyframe_insert("scale",frame=g)
def bunuelo(x,y,z,parent=None,s=1):
    e=empty((x,y,z),parent); e.scale=(s,)*3; cone(.16,.16,.03,(0,0,0),'#E0A050',e,seg=20); ball(.03,(.06,-.02,.02),'#F7E9C8',e); ball(.025,(-.05,.04,.02),'#F7E9C8',e); return e
def charola(x,y,z):
    e=empty((x,y,z)); cone(.4,.42,.04,(0,0,0),'#C9CDD6',e,seg=32); return e
def esfera(parent,loc,col,f=1):
    e=empty(loc,parent); tube([(0,0,0),(0,0,-.08)],.008,'#E0B23A',e); o=ball(.075,(0,0,-.15),col,e); o.data.materials[0]=mat(col,.25,2)
    if f>1: aparece(e,f,1,6)
    return e
def cocina(n):
    setup(n,'int'); room('#F2C9A0','#9A6040'); luz((0,-1.5,4),200,(1,.85,.65)); reloj(1.6,2.85,2.6,.45)
    ventana(-1.6,2.86,2.3,1.3,1.0,'#1A2350')
    box((2.2,1.0,.08),(0,.8,.85),'#A86B3C',.03); box((2.24,1.04,.02),(0,.8,.9),'#E8D8F0',.01)
    for a in(-1.0,1.0):
        for b in(.4,1.2): box((.08,.08,.85),(a,b,.42),'#7B4A2B',.01)
def luces(z=3.0,y=0):
    for q in range(17):
        x=-4+q*.5; o=ball(.08,(x,y,z-.3*math.sin(math.pi*q/16)),'#FFD070'); o.data.materials[0]=mat(('#FFD070','#FF8A5A','#9AD7FF','#FF7FB0')[q%4],.5,10)
    tube([(-4+q*.25,y,z-.3*math.sin(math.pi*q/32)+.06) for q in range(33)],.012,'#2F5A3A',None)
def sc(i,n):
    if i==0:
        calle(n,'noche'); luz((0,-6,3),260,(1,.8,.55)); foquitos(-7.5,3.4); foquitos(-5,3.4)
        l=lalo((0,-6,0),0,'malo'); l.idle(n); l.pose(1,armL=(-80,40,0),armR=(-80,-40,0)); bunuelo(0,-.45,.25,l.body,.9)
        c=en(0,'cuernos'); cuernos(l,c); l.face('susto',c)
        g=[nino((-1.0,-7.2,0),30,'malo','#F26FA0',.6,'largo'),mujer((1.0,-7.3,0),-30,'susto','#C8302A','#3A2418','chongo')]
        for k,p in enumerate(g): p.idle(n,ph=k); senala(p,c+2,1 if k==0 else -1); risa(p,c+8,n)
        camera([(1,(.3,-9.6,1.9),(0,-6,1.3)),(c,(.2,-8.6,1.7),(0,-6,1.45)),(n,(.4,-8.2,1.8),(0,-6,1.6))],30)
    elif i==1:
        cocina(n); ch=charola(0,.7,.92); b=bunuelo(0,.7,.96)
        l=lalo((-.5,-.3,0),0,'feliz'); l.idle(n); g=en(1,'agarró'); l.pose(g,armR=(-110,-10,0)); l.pose(g+10,armR=(-80,-40,0))
        b2=bunuelo(0,-.08,-.5,l.arms[1],.9); mostrar(b2,g+10); ocultar(b,g+10)
        m=en(1,'mío'); l.face('malo',m); l.pose(m,armR=(-60,-60,0),head=(0,0,-10))
        k=nino((.7,-.2,0),-20,'triste','#F2C230'); k.idle(n,ph=1); k.pose(g+8,armL=(-80,10,0))
        camera([(1,(0,-2.6,1.6),(0,.4,.95)),(n,(-.3,-2.2,1.5),(-.2,0,1.1))],30)
    elif i==2:
        cocina(n); l=lalo((0,0,0),0,'malo'); l.idle(n); bunuelo(0,-.08,-.5,l.arms[1],.9); l.pose(1,armR=(-60,-60,0))
        p=en(2,'pum'); cuernos(l,p); l.face('susto',p); l.pose(p+2,armL=(-150,30,0),armR=(-150,-30,0))
        camera([(1,(0,-3.0,1.4),(0,0,1.4)),(p,(0,-2.5,1.6),(0,0,1.6)),(n,(0,-3.0,1.8),(0,0,1.8))],30)
    elif i==3:
        cocina(n); luces(2.9,-.3); l=lalo((0,-.3,0),0,'malo'); l.idle(n); bunuelo(0,-.08,-.5,l.arms[1],.9)
        e=cuernos(l,1); m=[en(3,'mío'),en(3,'más'),en(3,'enredaron')]
        crecer(e,((1,1),(m[0],1),(m[0]+8,1.3),(m[1],1.3),(m[1]+8,1.6),(m[2],1.6),(m[2]+10,1.85)))
        for cu in e.children:
            for q,p in enumerate(PUNTAS[cu.name]):
                o=ball(.05,p,'#FFD070',cu); o.data.materials[0]=mat(('#FFD070','#FF8A5A','#9AD7FF','#FF7FB0')[q%4],.5,10); aparece(o,m[2]+4+q*2,1,5)
        l.face('nervioso',m[2]); l.pose(m[2],armL=(-150,30,0),armR=(-150,-30,0))
        camera([(1,(0,-3.4,1.7),(0,-.3,1.8)),(n,(0,-5.4,2.0),(0,-.3,2.1))],30)
    elif i==4:
        cocina(n); luces(2.9,-.3); l=lalo((0,-.3,0),0,'nervioso'); l.idle(n); e=cuernos(l,1,1.8,False)
        g=[mujer((-1.3,-.6,0),30,'feliz','#C8302A','#3A2418','chongo'),nino((1.2,-.7,0),-30,'feliz','#F26FA0',.6,'largo'),viejito((1.9,.2,0),-40,'feliz',.9)]
        for k,p in enumerate(g): p.idle(n,ph=k); risa(p,4+k*3,n)
        camera([(1,(0,-4.4,2.0),(0,-.3,1.9)),(n,(0,-5.0,2.1),(0,-.3,1.8))],30)
    else:
        setup(n,'noche'); room('#F2C9A0','#9A6040'); luz((0,-1.5,4),180,(1,.85,.65)); luz((0,-.8,2.6),80,(1,.6,.3)); ventana(-1.6,2.86,2.3,1.3,1.0,'#1A2350')
        l=lalo((0,.2,0),0,'feliz'); l.idle(n,amp=.005); e=cuernos(l,1,1.8,False)
        cols=('#C8302A','#F2C230','#3D8AA8','#F26FA0','#F2EFEA','#5DBB46')
        f0=en(5,'cuelgan'); k=0
        for cu in e.children:
            for p in PUNTAS[cu.name]: esfera(cu,p,cols[k%6],f0+k*4); k+=1
        st=ball(.12,(0,0,1.45),'#FFD23A',l.head,(1,.5,1)); st.data.materials[0]=mat('#FFD23A',.3,8); aparece(st,f0+k*4,1,6)
        for q in range(4): box((.4,.4,.35),(-1.3+q*.85+(.4 if q>1 else 0)-.2,-.1,.18),cols[q],.02)
        g=[nino((-1.4,-.9,0),30,'feliz','#F2C230'),mujer((1.4,-.9,0),-30,'feliz','#C8302A','#3A2418','chongo')]
        for q,p in enumerate(g): p.idle(n,ph=q); p.pose(f0,armR=(-140,-10,0) if q==0 else None,armL=(-140,10,0) if q==1 else None)
        camera([(1,(0,-3.3,1.9),(0,.2,2.2)),(n,(0,-4.2,2.0),(0,.2,2.0))],30)
correr(sc)
