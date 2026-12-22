import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
CC=('#C8302A','#E8C25A','#3D8AA8','#5DBB46','#F2EFEA','#E8823A','#7A4E9B')
def lupita(loc=(0,0,0),rot=0,face='triste'): return mujer(loc,rot,face,'#3D8AA8','#2A1A12','chongo')
def hijos(n,pts,face='feliz'):
    out=[]
    for k,(x,y,r) in enumerate(pts):
        c=nino((x,y,0),r,face,('#F2C230','#F26FA0','#5DBB46')[k%3],.6 if k else .66,'largo' if k==1 else 'fleco'); c.idle(n,ph=k); out.append(c)
    return out
def corcholata(loc,col,parent=None,r=.032):
    e=empty(loc,parent); cone(r,r*.92,.012,(0,0,0),col,e,seg=21)
    cone(r*.75,r*.75,.013,(0,0,.001),'#D9D9D9',e,seg=16); return e
def figura(x,y,z,cols,cabeza='#E0AC82',parent=None,k=1.0):
    e=empty((x,y,z),parent); e.scale=(k,)*3
    for q,c in enumerate(cols): o=corcholata((0,0,.012+q*.026),c,e,.034-.003*q); o.rotation_euler=(R(90),0,0)
    ball(.022,(0,0,.012+len(cols)*.026+.01),cabeza,e); return e
def nacimiento(x,y,z=.91):
    e=empty((x,y,z)); box((.5,.3,.02),(0,.05,.01),'#C9975A',.005,e)
    box((.03,.25,.3),(-.25,.05,.15),'#B5895A',.005,e); box((.03,.25,.3),(.25,.05,.15),'#B5895A',.005,e); box((.56,.34,.03),(0,.06,.31),'#A0784A',.005,e,(R(-8),0,0))
    figura(-.12,0,0,('#3D8AA8','#3D8AA8','#3D8AA8'),parent=e)
    figura(.12,0,0,('#7B4A2B','#E8823A','#E8823A'),parent=e)
    cuna=empty((0,-.04,0),e); box((.1,.06,.03),(0,0,.015),'#E8C25A',.005,cuna); ball(.018,(0,0,.04),'#F2D2B0',cuna)
    st=ball(.03,(0,.05,.42),'#FFD23A',e,(1,.4,1)); st.data.materials[0]=mat('#FFD23A',.4,8)
    for q in range(5): o=corcholata((-.3+q*.15,-.2,.006),CC[q],e); 
    return e
def nota(x,y,z,parent=None,rot=-8):
    e=empty((x,y,z),parent); e.rotation_euler=(0,0,R(rot)); box((.42,.3,.004),(0,0,0),'#FBF8EE',.001,e)
    cu=bpy.data.curves.new("t",'FONT'); cu.body="MAMÁ, TÚ ERES\nNUESTRO REGALO"; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.size=.045; cu.space_line=1.1; cu.extrude=.0005
    o=bpy.data.objects.new("t",cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(mat('#2A4A9A',.6)); o.parent=e; o.location=(0,0,.004); o.rotation_euler=(0,0,R(3))
    ball(.03,(.14,-.1,.006),'#E8443A',e,(1,1,.2)); return e
def mesa_r(y=.3):
    box((1.6,1.0,.06),(0,y,.85),'#8A5528',.02)
    for a in(-.7,.7):
        for b in(-.4,.4): box((.06,.06,.85),(a,y+b,.42),'#6B4020',.01)
def casa_os(n,luzv=60):
    setup(n,'noche'); room('#B8A68C','#7A5A3A'); cruz(-1.4,2.86,2.6,1.1); ventana(1.6,2.86,2.2,1.1,1.0,'#1A2040')
    luz((1.6,1.5,2.4),25,(.5,.6,1))
def sc(i,n):
    if i==0:
        calle(n,'noche'); l=lupita((0,0,0),0,'triste'); l.walk(n,(0,-3.2,0),(0,-5.6,0))
        o=en(0,'oscuras'); l.face('susto',o); l.pose(o,head=(0,0,-35))
        camera([(1,(.7,-7.0,1.6),(0,-4.0,1.4)),(o,(.6,-7.2,1.6),(0,-5.0,1.4)),(n,(-.6,-7.6,1.7),(-1.5,-4.8,1.5))],30)
    elif i==1:
        calle(n,'tarde'); puesto(0,-4.4,'#C8302A',0); foquitos(-5.6,3.0)
        for q in range(4): caja(-.5+q*.33,-4.9,1.12,.24)
        l=lupita((.2,-6.0,0),180,'triste'); l.idle(n); l.pose(1,head=(12,0,0),armR=(-30,0,0))
        d=en(1,'dolía'); l.root.rotation_euler=(0,0,R(180)); l.root.keyframe_insert("rotation_euler",frame=d); l.root.rotation_euler=(0,0,R(20)); l.root.keyframe_insert("rotation_euler",frame=d+20); l.face('llanto',d+10)
        camera([(1,(1.6,-8.0,1.7),(0,-4.8,1.3)),(n,(.9,-8.0,1.6),(.2,-6.0,1.5))],30)
    elif i==2:
        setup(n,'noche'); asientos(); l=lupita((.95,.1,.28),0,'triste'); sentado(l); manos(l,1); l.pose(1,head=(16,0,0))
        r=en(2,'rezó'); l.face('triste',r)
        for k in range(0,n,30):
            lz=luz((1.7,-3+((k*7)%6),2.0),0,(1,.75,.4),.4); lz.keyframe_insert("energy",frame=max(1,k)); lz.energy=90; lz.keyframe_insert("energy",frame=k+10); lz.energy=0; lz.keyframe_insert("energy",frame=k+22)
        luz((-.5,-3,3),60,(.6,.7,1))
        camera([(1,(-.6,-4.4,1.9),(.5,0,1.6)),(n,(-.4,-3.4,1.8),(.6,.1,1.65))],31)
    elif i==3:
        casa_os(n); puerta(-1.6,2.95,True)
        l=lupita((0,0,0),0,'triste'); l.walk(n,(-1.6,2.3,0),(-1.0,.8,0)); l.root.rotation_euler=(0,0,R(-30))
        lz=luz((-1.6,2.3,1.9),0,(1,.85,.6),.3); lz.keyframe_insert("energy",frame=1); lz.energy=140; lz.keyframe_insert("energy",frame=12)
        camera([(1,(1.6,-2.4,1.5),(-1.4,2.0,1.4)),(n,(1.0,-1.8,1.5),(-1.0,1.0,1.4))],30)
    elif i==4:
        casa_os(n); l=lupita((0,.9,0),15,'susto'); l.idle(n); l.pose(1,armL=(-40,30,0),armR=(-60,-30,0))
        g=luz((0,-.2,1.2),0,(1,.7,.35),.2); g.keyframe_insert("energy",frame=1); g.energy=70; g.keyframe_insert("energy",frame=n)
        camera([(1,(0,-1.6,1.55),(0,.9,1.55)),(n,(0,-.9,1.6),(0,.9,1.6))],30)
    elif i==5:
        casa_os(n); mesa_r(.3); nacimiento(-.05,.4); vela(.3,.12,.88,None,30)
        p=en(5,'corcholatas')
        camera([(1,(.1,-1.1,1.4),(.05,.3,.98)),(p,(.0,-.8,1.3),(.05,.3,.98)),(n,(-.1,-.6,1.22),(0,.3,1.0))],30)
    elif i==6:
        casa_os(n); mesa_r(.3); nacimiento(0,.55); vela(.4,.45,.88,None,30); nota(-.1,.05,.89)
        camera([(1,(-.1,-.3,1.95),(-.1,.06,.89)),(n,(-.1,-.14,1.8),(-.1,.05,.89))],30)
    else:
        casa_os(n); mesa_r(.6); nacimiento(0,.65); vela(.4,.55,.88,None,40)
        l=lupita((0,-.3,0),180,'llanto'); l.idle(n); l.pose(1,armL=(-70,50,0),armR=(-70,-50,0))
        h=hijos(n,[(-.55,-.35,-25),(.55,-.4,25),(0,-.75,0)]); l.root.rotation_euler=(0,0,R(0))
        for k,c in enumerate(h): c.pose(1,armL=(-120,30,0),armR=(-120,-30,0))
        a=en(7,'amén'); l.face('feliz',a); brillo(l,40)
        camera([(1,(.2,-2.6,1.5),(0,-.5,1.1)),(n,(.4,-3.4,1.9),(0,-.4,1.1))],30)
correr(sc)
