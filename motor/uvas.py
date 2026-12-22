import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
PIEL='#C98B5D'; MORADO='#6A2E7A'
def tono(loc=(0,0,0),rot=0,face='feliz'):
    return Char(loc,rot,skin=PIEL,shirt='#F2C230',pants='#3A4660',hair='#22161A',style='fleco',face=face,scale=.8)
def morado(f):
    """la piel de Toño se vuelve morada en el cuadro f"""
    b=mat(PIEL).node_tree.nodes["Principled BSDF"].inputs["Base Color"]
    b.default_value=(*lin(PIEL),1); b.keyframe_insert("default_value",frame=1); b.keyframe_insert("default_value",frame=max(1,f))
    b.default_value=(*lin(MORADO),1); b.keyframe_insert("default_value",frame=f+4)
def arrugas(c,f=1):
    e=empty((0,0,0),c.head)
    for k,z in enumerate((.62,.7,.78)):
        tube([(-.3,-.36+k*.03,z),(-.15,-.41+k*.03,z+.03),(0,-.42+k*.03,z-.01),(.15,-.41+k*.03,z+.03),(.3,-.36+k*.03,z)],.018,'#3E1748',e)
    for sx in(-1,1):
        tube([(sx*.33,-.33,.5),(sx*.38,-.3,.42),(sx*.33,-.32,.34)],.016,'#3E1748',e)
    b=empty((0,0,0),c.body)
    for k,z in enumerate((.1,.3)):
        tube([(-.3,-.28,z),(-.1,-.33,z+.04),(.1,-.33,z-.02),(.3,-.28,z+.03)],.02,'#4A1F56',b)
    aparece(e,f,1,6); aparece(b,f,1,6); return e
def uvas(x,y,z,k=12,parent=None):
    e=empty((x,y,z),parent); cone(.3,.36,.04,(0,0,0),'#FFFFFF',e,seg=40)
    for q in range(k):
        a=q/k*6.283; r=.2 if q%2 else .12; ball(.055,(r*math.cos(a),r*math.sin(a),.06),'#8FCB4A',e,rough=.25)
    return e
def mesa_r():
    box((2.0,1.1,.08),(0,.6,.85),'#A86B3C',.03); box((2.02,1.12,.02),(0,.6,.9),'#E8F0E0',.01)
    for a in(-.9,.9):
        for b in(.15,1.05): box((.08,.08,.85),(a,b,.42),'#7B4A2B',.01)
def cocina(n):
    setup(n,'int'); room('#F2D3A0','#B9714A'); luz((0,-1.5,4),220,(1,.85,.65)); reloj(1.6,2.85,2.6,.45)
    ventana(-1.6,2.86,2.3,1.3,1.0,'#9CD8FF'); mesa_r()
def ponche(x,y):
    e=empty((x,y,0)); cone(.6,.5,.8,(0,0,.4),'#5A5F6E',e,seg=32); cone(.55,.55,.04,(0,0,.78),'#B5602A',e,seg=32)
    for q in range(7): a=q*.9; ball(.07,(.3*math.cos(a),.3*math.sin(a),.8),('#F2A23A','#E8C25A','#C8402A')[q%3],e)
    for q in range(3): tube([(-.2+q*.15,.1,.75),(-.25+q*.15,.15,1.15)],.025,'#C9A86A',e)
    return e
def sc(i,n):
    if i==0:
        calle(n); t=tono((0,-6,0),0,'feliz'); t.idle(n)
        u=en(0,'uvas'); a=en(0,'arrugas'); t.pose(u,armR=(-110,-15,0)); ball(.07,(0,-.1,-.48),'#8FCB4A',t.arms[1])
        t.pose(a-6,armR=(-150,-30,0)); morado(a); arrugas(t,a); t.face('susto',a); t.size(a,.8,.62)
        g=[nino((-1.0,-7.2,0),30,'susto','#F26FA0',.6,'largo'),viejito((1.0,-7.3,0),-30,'susto',.9)]
        for k,c in enumerate(g): c.idle(n,ph=k); senala(c,a,1 if k==0 else -1)
        risa(g[1],a+8,n)
        camera([(1,(.3,-8.2,1.5),(0,-6,1.1)),(a,(.3,-8.8,1.5),(0,-6,1.0)),(n,(.3,-9.8,1.9),(0,-6.6,1.0))],30)
    elif i==1:
        cocina(n); uvas(0,.6,.92)
        t=tono((-.4,-1.6,0),0,'feliz'); t.walk(min(n,40),(-.9,-2.4,0),(-.2,-.25,0)); t.root.rotation_euler=(0,0,R(170)); t.idle(n)
        q=en(1,'aguantó'); t.pose(q,head=(-20,0,0),armR=(-80,-10,0)); t.face('malo',q)
        camera([(1,(.9,2.5,1.7),(-.5,-1.4,.9)),(n,(.6,2.3,1.5),(-.2,-.4,.9))],30)
    elif i==2:
        cocina(n); uvas(0,.6,.92,11); t=tono((-.2,-.3,0),-20,'malo'); t.idle(n)
        p=en(2,'pum'); t.pose(en(2,'comió'),armR=(-150,-20,0),head=(-10,0,0)); ball(.06,(0,-.1,-.48),'#8FCB4A',t.arms[1]).keyframe_insert("scale",frame=1)
        morado(p); arrugas(t,p); t.face('susto',p); t.size(p,.8,.62,10)
        camera([(1,(-1.6,-2.8,1.4),(-.2,-.3,1.0)),(p,(-1.2,-2.2,1.2),(-.2,-.3,.9)),(n,(-1.8,-3.2,1.5),(-.2,-.3,.9))],30)
    elif i==3:
        cocina(n); uvas(0,.6,.92,10); t=tono((-.2,-.3,0),-20,'nervioso'); morado(1); arrugas(t,1); t.root.scale=(.62,)*3; t.idle(n)
        t.pose(8,armR=(-150,-20,0)); t.size(n//2,.62,.4,10); t.face('susto',n//2)
        camera([(1,(-1.4,-2.4,1.2),(-.2,-.3,.7)),(n,(-1.0,-1.8,1.0),(-.2,-.3,.55))],30)
    elif i==4:
        cocina(n); ponche(.6,.2); m=mujer((-.6,.4,0),30,'feliz','#2E8B9B','#3A2418','chongo'); m.idle(n)
        t=tono((0,0,0),0,'susto'); morado(1); arrugas(t,1); t.root.scale=(.3,)*3
        ch=en(4,'echó'); m.pose(ch-10,armR=(-90,-30,0)); m.pose(ch+8,armR=(-60,-40,0))
        for g,p in ((1,(-.2,-.15,1.15)),(ch,(.2,.0,1.5)),(ch+12,(.55,.2,.9))): t.root.location=p; t.root.keyframe_insert("location",frame=g)
        ocultar(t.root,ch+13)
        sp=ball(.1,(.55,.2,.82),'#E8A050'); aparece(sp,ch+12,3,6)
        camera([(1,(-.1,-3.2,1.8),(-.05,.2,1.2)),(n,(.3,-2.2,1.9),(.5,.2,.9))],30)
    else:
        calle(n,'tarde'); ponche(0,-5.4)
        t=tono((0,0,0),0,'nervioso'); morado(1); arrugas(t,1); t.root.scale=(.3,)*3; t.root.location=(0,-5.4,.82)
        for f in range(1,n,10): t.root.location.z=.82+.05*math.sin(f); t.root.keyframe_insert("location",frame=f)
        g=[mujer((-1.0,-6.0,0),30,'feliz','#2E8B9B','#3A2418','chongo'),nino((.9,-6.3,0),-30,'feliz','#5DBB46'),viejito((1.3,-5.2,0),-60,'feliz',.9)]
        for k,c in enumerate(g): c.idle(n,ph=k); risa(c,4+k*3,n)
        camera([(1,(.0,-6.6,1.4),(0,-5.4,.9)),(n,(.0,-9.6,2.4),(0,-5.4,1.1))],30)
correr(sc)
