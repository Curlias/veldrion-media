import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
def memo(loc=(0,0,0),rot=0,face='feliz'):
    return Char(loc,rot,skin='#C98B5E',shirt='#C8302A',pants='#3A4660',hair='#22161A',style='fleco',face=face,scale=.9)
def chayo(loc=(0,0,0),rot=0,face='malo'): return abuela(loc,rot,face,'#7A4E9B',.9)
def cunada(loc=(0,0,0),rot=0,face='feliz'): return mujer(loc,rot,face,'#2E8B9B','#3A2418','largo',.95)
def texto(txt,parent,loc,size=.075,col='#C8302A'):
    cu=bpy.data.curves.new("t",'FONT'); cu.body=txt; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.size=size; cu.extrude=.004
    o=bpy.data.objects.new("t",cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(mat(col,.5)); o.parent=parent; o.location=loc; o.rotation_euler=(R(90),0,0); return o
def etiqueta(c,txt,f):
    """etiqueta de regalo pegada en la frente (el muñeco mira hacia -Y)"""
    e=empty((0,-.47,.66),c.head); e.rotation_euler=(R(-12),0,R(-4))
    box((.74,.03,.24),(0,0,0),'#FFF8E6',.02,e); cone(.03,.03,.04,(-.3,-.01,0),'#C9A23A',e,(R(90),0,0),seg=12)
    tube([(-.3,-.01,0),(-.4,-.02,.08),(-.46,0,.2)],.008,'#C8302A',e)
    texto(txt,e,(.04,-.025,-.01),.075)
    aparece(e,f,1,8); return e
def taza(x,y,z,parent=None,col='#F2EFEA'):
    e=empty((x,y,z),parent); cone(.09,.08,.2,(0,0,.1),col,e,seg=24); cone(.075,.075,.02,(0,0,.2),'#6B3A1E',e,seg=20)
    tube([(.08,0,.16),(.14,0,.15),(.15,0,.08),(.08,0,.05)],.018,col,e); ball(.04,(0,-.085,.11),'#F26FA0',e,(1,.2,1)); return e
def regalo(x,y,z,parent=None,s=1,col='#2F7A66',lis='#F2C230'):
    e=empty((x,y,z),parent); e.scale=(s,)*3; box((.5,.5,.4),(0,0,.2),col,.02,e)
    box((.52,.08,.42),(0,0,.2),lis,.01,e); box((.08,.52,.42),(0,0,.2),lis,.01,e)
    for sx in(-1,1): ball(.09,(sx*.08,0,.44),lis,e,(1,.5,.7))
    return e
def arbolito(x,y,s=1):
    e=empty((x,y,0)); e.scale=(s,)*3; cone(.08,.08,.4,(0,0,.2),'#7B4A2B',e)
    for k,(r,z) in enumerate(((.8,.75),(.62,1.25),(.42,1.7))): cone(r,.05,.75,(0,0,z),'#2F7A3D',e,seg=16)
    random.seed(9)
    for q in range(16):
        a=q*2.4; z=.55+q*.08; r=.75-(z-.5)*.42
        o=ball(.07,(r*math.cos(a),r*math.sin(a),z),'#C8302A',e); o.data.materials[0]=mat(random.choice(('#C8302A','#F2C230','#3D8AA8','#F2EFEA')),.3,2.5)
    st=ball(.13,(0,0,2.15),'#FFD23A',e,(1,.5,1)); st.data.materials[0]=mat('#FFD23A',.3,8)
    return e
def sala(n):
    setup(n,'int'); room('#F2D3A0','#9A6040'); luz((0,-1.5,4),200,(1,.85,.65)); luz((1.8,1.2,2.2),70,(1,.6,.3))
    ventana(-1.7,2.86,2.3,1.2,1.0,'#1A2350'); arbolito(1.8,1.9,1.0); regalo(1.4,1.3,0,s=.7,col='#C8302A'); regalo(2.2,1.2,0,s=.55)
    box((2.2,.9,.06),(-.6,1.6,.8),'#A86B3C',.02); box((2.25,.95,.02),(-.6,1.6,.84),'#E8F0E0',.01)
    for a in(-1.6,.4):
        for b in(1.25,1.95): box((.07,.07,.8),(a,b,.4),'#7B4A2B',.01)
def sc(i,n):
    if i==0:
        sala(n); m=memo((-.5,-.4,0),40,'feliz'); k=cunada((.6,-.2,0),-130,'feliz'); m.idle(n); k.idle(n,ph=1)
        m.pose(1,armL=(-70,30,0),armR=(-70,-30,0)); r=regalo(0,-.55,-.42,m.body,.6,'#3D8AA8')
        f=en(0,'frente'); etiqueta(m,'DE: TÍA CHAYO',f); m.face('susto',f); k.face('susto',f+4); k.pose(f+4,armR=(-90,-10,0))
        for g,s in ((1,.6),(f,.6),(f+6,0)): r.scale=(s,)*3; r.keyframe_insert("scale",frame=g)
        m.pose(f+2,armL=(-150,40,0),armR=(-150,-40,0))
        camera([(1,(.4,-4.6,1.6),(0,-.3,1.3)),(f,(.1,-3.4,1.55),(-.3,-.4,1.35)),(n,(-.1,-2.6,1.55),(-.4,-.4,1.4))],30)
    elif i==1:
        sala(n); m=memo((-2.15,1.45,0),90,'malo'); m.idle(n)
        t=taza(-1.3,1.45,.85); e=en(1,'envolvió'); r=regalo(-1.3,1.45,.85,s=.5,col='#3D8AA8'); aparece(r,e+6,.5,8); ocultar(t,e+8)
        m.pose(e,armL=(-100,20,0),armR=(-100,-20,0)); m.pose(e+10,armL=(-60,10,0),armR=(-60,-10,0))
        c=en(1,'cuñada'); m.face('feliz',c); m.pose(c,armR=(-150,-20,0))
        camera([(1,(-.4,-1.2,1.8),(-1.6,1.4,1.0)),(n,(-1.0,-.6,1.6),(-1.6,1.4,1.05))],30)
    elif i==2:
        sala(n); m=memo((0,0,0),0,'feliz'); m.idle(n); p=en(2,'pum'); etiqueta(m,'DE: TÍA CHAYO',p); m.face('susto',p)
        m.pose(p,armL=(-30,40,0),armR=(-30,-40,0)); m.pose(p+8,armL=(-160,30,0),armR=(-160,-30,0))
        camera([(1,(0,-3.0,1.4),(0,0,1.3)),(p,(0,-2.2,1.5),(0,0,1.45)),(n,(0,-1.9,1.55),(0,0,1.5))],30)
    elif i==3:
        sala(n); m=memo((-.8,-.3,0),20,'nervioso'); etiqueta(m,'DE: TÍA CHAYO',1); m.idle(n)
        ch=chayo((.9,-.1,0),-30,'malo'); ch.idle(n,ph=2); ch.pose(1,armL=(-70,-40,0),armR=(-70,40,0))
        q=en(3,'chayo'); m.root.rotation_euler=(0,0,R(20)); m.root.keyframe_insert("rotation_euler",frame=q); m.root.rotation_euler=(0,0,R(-50)); m.root.keyframe_insert("rotation_euler",frame=q+8)
        camera([(1,(-1.0,-3.0,1.5),(-.8,-.3,1.3)),(q,(.4,-3.4,1.5),(.5,-.2,1.2)),(n,(.8,-2.6,1.4),(.8,-.1,1.15))],30)
    elif i==4:
        sala(n); m=memo((-.7,-.3,0),-35,'nervioso'); etiqueta(m,'DE: TÍA CHAYO',1); m.idle(n)
        ch=chayo((.7,-.2,0),40,'malo'); ch.idle(n,ph=2); s=en(4,'salió'); etiqueta(ch,'DE: MEMO',s); ch.face('susto',s)
        ch.pose(s+3,armL=(-150,30,0),armR=(-150,-30,0))
        d=en(4,'dado'); m.face('susto',d); senala(m,d,1)
        camera([(1,(0,-3.6,1.5),(0,-.2,1.2)),(s,(.4,-2.5,1.35),(.6,-.2,1.25)),(d,(-.1,-3.0,1.4),(0,-.2,1.2)),(n,(0,-3.4,1.5),(0,-.2,1.2))],30)
    else:
        sala(n); m=memo((-.6,-.5,0),-15,'nervioso'); etiqueta(m,'DE: TÍA CHAYO',1)
        ch=chayo((.6,-.5,0),15,'nervioso'); etiqueta(ch,'DE: MEMO',1)
        g=[cunada((-1.5,.2,0),20,'feliz'),viejito((1.5,.2,0),-20,'feliz',.9),nino((0,.4,0),0,'feliz','#F2C230')]
        for k,c in enumerate([m,ch]+g): c.idle(n,ph=k)
        for k,c in enumerate(g): risa(c,4+k*3,n)
        t=taza(0,1.5,.85); 
        camera([(1,(0,-2.4,1.5),(0,-.4,1.3)),(n,(0,-5.0,2.2),(0,-.2,1.1))],30)
correr(sc)
