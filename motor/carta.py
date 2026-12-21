import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
def mateo_(loc=(0,0,0),rot=0,face='triste'): return nino(loc,rot,face,'#3D8AA8',.62)
def ana(loc=(0,0,0),rot=0,face='triste'): return Char(loc,rot,skin='#D9A074',shirt='#7A9E8E',pants='#3A4660',hair='#2A1A12',style='largo',face=face)
def chela(loc=(0,0,0),rot=0,face='feliz'): return abuela(loc,rot,face,'#5A6E9B')
def arbol(x,y):
    cone(.15,.15,.5,(x,y,.25),'#8A5528')
    for r,z in ((1.0,.95),(.78,1.65),(.52,2.25)): cone(r,.06,.95,(x,y,z),'#2E8B57')
    o=ball(.16,(x,y,2.8),'#FFD24A'); o.data.materials[0]=mat('#FFD24A',.4,6); random.seed(4)
    for k in range(16):
        a=random.uniform(0,6.28); z=random.uniform(.6,2.4); r=(2.7-z)*.4; q=ball(.07,(x+r*math.cos(a),y+r*math.sin(a),z),'#FFFFFF')
        q.data.materials[0]=mat(('#FF5A4A','#FFD24A','#6FC3FF','#FFFFFF')[k%4],.4,6)
def carta(x,y,z,parent=None,rot=(0,0,0)):
    e=empty((x,y,z),parent); e.rotation_euler=rot; box((.3,.4,.01),(0,0,0),'#FFFDF4',0,e)
    for q in range(4): box((.2,.012,.012),(0,.12-q*.07,.01),'#3A6FB0',0,e)
    return e
def sala(n,noche=True):
    casa(n,noche,'#EAD7B8'); arbol(-2.4,1.9); luz((-2.4,.8,2.2),50,(1,.75,.4))
def lapiz(c): return box((.03,.03,.28),(0,-.08,-.62),'#F5C518',.01,c.arms[1])
def nacimiento(x,y):
    e=empty((x,y,0)); box((2.4,1.4,.3),(0,0,.15),'#8A6A4A',.05,e)
    for sx in(-1,1): box((.12,.12,1.6),(sx*1.0,-.5,1.0),'#6B4020',.02,e); box((.12,.12,1.6),(sx*1.0,.5,1.0),'#6B4020',.02,e)
    box((2.5,1.6,.12),(0,0,1.85),'#B5803A',.04,e,(0,R(6),0))
    box((.5,.3,.2),(0,-.1,.4),'#C9975A',.02,e); ball(.11,(0,-.1,.55),'#F2D3B0',e,(1,.8,1)); ball(.17,(0,-.08,.5),'#FFFFFF',e,(1.3,.7,.5))
    for sx,col in ((-1,'#3D6FB0'),(1,'#8A5528')): cone(.2,.12,.6,(sx*.55,0,.6),col,e); ball(.11,(sx*.55,0,1.0),'#E0AC82',e)
    s=ball(.16,(0,-.2,2.35),'#FFD24A',e); s.data.materials[0]=mat('#FFD24A',.3,9)
    return e
def iglesia(n):
    setup(n,'int'); room('#F3E6CC','#8A6A4A'); cruz(0,2.85,3.6,2.0); nacimiento(0,1.6)
    for x in (-1.6,1.6): vela(x,.8,.3,None,40); box((.4,.4,.3),(x,.8,.15),'#6B4020',.02)
    luz((0,-1.5,3.4),120,(1,.85,.6))
def escoba(c):
    e=empty((0,-.05,-.55),c.arms[1]); tube([(0,0,.5),(0,0,-1.1)],.025,'#8A5528',e); cone(.06,.2,.35,(0,0,-1.25),'#D9B860',e); return e
def vecino(x,y,r,k):
    cs=('#E08A3C','#3D8AA8','#5DBB46','#C8302A','#8C4FD0','#F26FA0'); st=('fleco','largo','gorra','chongo')
    c=Char((x,y,0),r,skin=('#D9A074','#C98B5E','#E0AC82')[k%3],shirt=cs[k%6],pants='#3A4660',hair='#22161A',style=st[k%4],face='feliz',scale=.62 if k%4==3 else 1)
    c.pose(1,armR=(-60,-20,0)); e=empty((0,-.05,-.62),c.arms[1]); cone(.035,.035,.22,(0,0,.1),'#FFF6DC',e); fl=ball(.035,(0,0,.26),'#FFC050',e,(.7,.7,1.6)); fl.data.materials[0]=mat('#FFC050',.5,12)
    return c
def pinata(x,y,z):
    e=empty((x,y,z)); ball(.32,(0,0,0),'#F2C230',e)
    for q,col in enumerate(('#E5202A','#3D8AA8','#5DBB46','#F26FA0','#8C4FD0','#E08A3C','#F5C518')):
        a=q*6.283/7; cone(.14,.02,.6,(.45*math.cos(a),0,.45*math.sin(a)),col,e,(0,R(90)-a,0))
    tube([(0,0,.3),(0,0,3)],.01,'#E8E2D4',e); mecer(e,600,8,.05,.12); return e
def sc(i,n):
    if i==0:
        sala(n); mesa(plato2=False); silla(0,.95,0); m=mateo_((0,.9,.02),0,'triste'); sentado(m); lapiz(m)
        carta(0,.42,.87); m.pose(1,head=(14,0,0))
        for f in range(1,n,6): m.pose(f,armR=(-62,-10,0)); m.pose(f+3,armR=(-58,-4,0))
        camera([(1,(.6,-1.6,1.3),(0,.5,.95)),(n,(1.0,-2.8,1.7),(0,.5,1.0))],30)
    elif i==1:
        sala(n); m=mateo_((-1.0,.6,0),30,'triste'); m.idle(n); a=ana((2.4,-.6,0),-90,'triste'); a.walk(n,(2.6,-.4,0),(.6,-.2,0))
        b=box((.35,.2,.4),(0,-.05,-.72),'#55504E',.05,a.arms[0]); a.pose(1,body=(12,0,0),head=(14,0,0))
        camera([(1,(.4,-5.2,1.7),(.6,0,1.2)),(n,(.2,-4.4,1.6),(.2,0,1.2))],30)
    elif i==2:
        iglesia(n); m=mateo_((0,-1.6,0),180,'feliz'); m.walk(min(n,45),(0,-2.6,0),(0,.2,0)); q=en(2,'nacimiento')
        c=carta(0,.85,.32,None,(R(-80),0,0)); aparece(c,max(46,q),1,8)
        camera([(1,(1.4,-4.6,1.6),(0,1,1.0)),(n,(.8,-3.2,1.4),(0,1.2,.9))],30)
    elif i==3:
        iglesia(n); ch=chela((.3,-.6,0),-10,'feliz'); ch.idle(n); escoba(ch); q=en(3,'leyó')
        ch.pose(1,armL=(-20,14,0)); ch.pose(q,armL=(-85,30,0),head=(14,0,0)); c=carta(0,-.1,-.55,ch.arms[0],(R(-90),0,0)); mostrar(c,q)
        ch.face('llanto',en(3,'dormir')); brillo(ch,70)
        camera([(1,(-.6,-4.2,1.6),(.3,-.6,1.4)),(n,(-.3,-3.0,1.6),(.3,-.6,1.5))],30)
    elif i==4:
        sala(n); puerta(2.2,2.95); a=ana((0,.2,0),0,'triste'); a.idle(n); q=en(4,'tocó')
        a.pose(q,head=(0,0,0)); a.pose(q+8,head=(0,0,60)); a.face('susto',q+4)
        m=mateo_((-1.0,.6,0),-20,'susto'); m.idle(n,ph=1); m.pose(q+6,head=(0,0,50))
        camera([(1,(-.4,-4.4,1.7),(.6,.8,1.4)),(n,(-.2,-3.4,1.6),(1.0,1.2,1.5))],30)
    elif i==5:
        calle(n,'noche'); foquitos(-8,3.8); foquitos(-11,3.8); luz((0,-9,3.4),260,(1,.8,.55)); luz((0,-6,2.5),120,(1,.7,.45))
        pts=[(-1.6,-9.0,10),(-.5,-9.4,0),(.6,-9.3,-5),(1.7,-8.9,-12),(-1.1,-10.2,6),(.1,-10.4,0),(1.2,-10.2,-6),(-2.3,-10.0,14),(2.4,-9.9,-16)]
        for k,(x,y,r) in enumerate(pts): c=vecino(x,y,r+180,k); c.idle(n,ph=k)
        pinata(0,-10.8,3.0); cone(.3,.3,.4,(1.0,-8.2,.2),'#8A5528'); ball(.28,(1.0,-8.2,.42),'#C8643A',sc=(1,1,.3))
        a=ana((0,-6,0),0,'susto'); a.idle(n)
        camera([(1,(.4,-3.6,2.0),(0,-9.5,1.4)),(n,(.4,-4.6,2.4),(0,-9.8,1.8))],30)
    elif i==6:
        calle(n,'noche'); foquitos(-8,3.8); luz((0,-7,2.6),180,(1,.8,.55)); a=ana((0,-6,0),0,'feliz'); a.idle(n)
        q=en(6,'reír'); a.pose(1,armL=(-150,60,0),armR=(-150,-60,0)); a.pose(q,armL=(-150,60,0),armR=(-150,-60,0)); a.pose(q+8,armL=(-20,14,0),armR=(-20,-14,0)); risa(a,q+8,n)
        m=mateo_((.7,-6.2,0),-30,'feliz'); m.idle(n); m.pose(1,armL=(-80,40,0)); brillo(a,80)
        camera([(1,(.2,-7.9,1.75),(0,-6,1.6)),(n,(.2,-8.6,1.7),(.2,-6,1.4))],30)
    else:
        calle(n,'noche'); foquitos(-4,3.8); foquitos(-7,3.8); luz((0,-6,3.4),260,(1,.8,.55))
        a=ana((-.4,-6,0),10,'feliz'); m=mateo_((.4,-6.1,0),-10,'feliz'); ch=chela((1.3,-6.4,0),-25,'feliz')
        for k,c in enumerate((a,m,ch)): c.idle(n,ph=k)
        for k,(x,y) in enumerate(((-2,-4.6),(-1,-4.0),(0,-3.8),(1,-4.0),(2.2,-4.6))): c=vecino(x,y,0,k); c.idle(n,ph=k)
        pinata(0,-3.4,3.0); brillo(a,70)
        camera([(1,(.2,-9.6,1.6),(0,-5.6,1.4)),(n,(.2,-11.6,3.4),(0,-5.0,1.6))],30)
correr(sc)
