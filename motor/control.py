import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
TONO='#2F8F5B'; BOT=('#E5202A','#3FD06A','#3D8AA8','#F2C230','#FFFFFF','#B07FE0')
def tono(loc=(0,0,0),rot=0,face='malo'): return Char(loc,rot,skin='#C98B5E',shirt=TONO,pants='#3A3A44',hair='#22161A',style='fleco',face=face,scale=1.05)
def sobrina(loc=(0,0,0),rot=0,face='feliz'): return nino(loc,rot,face,'#F26FA0',.62,'largo')
def abue(loc=(0,0,0),rot=0,face='feliz'): return abuela(loc,rot,face,'#3D8AA8',.92)
def texto(txt,loc,size=.3,col='#FFFFFF',parent=None,emit=1.5):
    cu=bpy.data.curves.new("t",'FONT'); cu.body=txt; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.size=size; cu.extrude=.03
    o=bpy.data.objects.new("t",cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(mat(col,.4,emit)); o.parent=parent; o.location=loc; o.rotation_euler=(R(90),0,0); return o
def puf(x,y,z,f):
    random.seed(f)
    for q in range(9):
        o=ball(random.uniform(.16,.3),(x+random.uniform(-.5,.5),y-.25,z+random.uniform(-.3,.4)),'#FFFFFF',rough=.9)
        o.scale=(0,0,0); o.keyframe_insert("scale",frame=max(1,f-1)); o.scale=(1.3,)*3; o.keyframe_insert("scale",frame=f+5); o.scale=(0,0,0); o.keyframe_insert("scale",frame=f+16)
def sala(n):
    setup(n,'int'); room('#F2D7A6','#9A6A44'); luz((0,-2.5,3.6),160,(1,.88,.7)); luz((-2.5,-1,2.4),60,(1,.75,.5))
    ventana(-2.2,2.86,2.1,1.2,1.0,'#9FD3F0'); box((1.4,.06,.9),(1.6,2.88,2.2),'#8A5528',.03); box((1.2,.08,.72),(1.6,2.86,2.2),'#E8C5A0',.02)
def sofa(x=0,y=1.6):
    e=sillon_suelo(x,y,180,'#B5303A'); return e
def cojin(x,y,z,col='#F2C230'): return box((.55,.4,.18),(x,y,z),col,.08)
def controlito(loc,parent=None,s=1):
    e=empty(loc,parent); e.scale=(s,)*3; box((.12,.05,.34),(0,0,0),'#22222A',.03,e)
    for q in range(4): ball(.022,(-.025+.05*(q%2),-.03,.1-.06*(q//2)),BOT[q],e,(1,.5,1))
    return e
def manocontrol(c,f=None):
    e=empty((0,-.05,-.62),c.arms[1]); box((.42,.22,1.05),(0,0,-.2),'#22222A',.08,e)
    bs=[]
    for q in range(9):
        b=ball(.06,(-.12+.12*(q%3),-.12,.12-.13*(q//3)),BOT[q%6],e,(1,.5,1)); b.data.materials[0]=mat(BOT[q%6],.3,2.5); bs.append(b)
    ball(.07,(0,-.12,-.55),'#E5202A',e,(1,.5,1)).data.materials[0]=mat('#E5202A',.3,4)
    if f: aparece(e,f,1,10)
    return e
def sc(i,n):
    if i==0:
        sala(n); sofa(); t=tono((0,0,0),0,'malo'); t.idle(n); cr=controlito((0,-.12,-.5),t.arms[1]); t.pose(1,armR=(-70,-15,0))
        e=en(0,'escondes'); t.pose(e,armR=(-70,-15,0)); t.pose(e+8,armR=(35,-10,0)); t.face('nervioso',e)
        f=en(0,'vuelve'); puf(.35,-.3,1.0,f); ocultar(cr,f); manocontrol(t,f+2); t.pose(f,armR=(35,-10,0)); t.pose(f+6,armR=(-80,-10,0)); t.face('susto',f)
        camera([(1,(.7,-5.0,1.7),(0,0,1.3)),(n,(.3,-3.9,1.6),(0,0,1.25))],30)
    elif i==1:
        sala(n); sofa(); cj=cojin(.45,1.45,.75)
        s=sobrina((-1.4,.4,0),25,'triste'); s.idle(n,ph=1); a=abue((-2.1,.9,0),30,'triste'); a.idle(n,ph=2)
        t=tono((.5,.4,0),180,'malo'); t.idle(n)
        cr=controlito((.5,-.05,1.2)); m=en(1,'metió')
        cr.keyframe_insert("location",frame=max(1,m-10)); cr.location=(.45,1.45,.6); cr.keyframe_insert("location",frame=m+6); ocultar(cr,m+7)
        cj.keyframe_insert("location",frame=max(1,m-2)); cj.location=(.45,1.45,.95); cj.keyframe_insert("location",frame=m+4); cj.location=(.45,1.45,.75); cj.keyframe_insert("location",frame=m+12)
        mi=texto('¡MÍO!',(.5,.1,2.75),.34,'#E5202A'); aparece(mi,max(1,m-6),1,8)
        camera([(1,(-2.4,-4.6,2.2),(-.4,.8,1.1)),(n,(-1.6,-4.2,2.0),(-.2,.8,1.0))],30)
    elif i==2:
        sala(n); sofa(); t=tono((0,0,0),0,'susto'); t.idle(n); t.pose(1,armR=(-80,-10,0)); mc=manocontrol(t)
        p=en(2,'pum'); puf(.3,-.6,1.2,p)
        for o in mc.children:
            if o.type=='MESH' and o.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value>0: pass
        b=en(2,'botones'); l=luz((.3,-1.2,1.3),0,(1,.9,.6),.3); l.keyframe_insert("energy",frame=max(1,b-3)); l.energy=180; l.keyframe_insert("energy",frame=b+6)
        camera([(1,(.9,-3.0,1.4),(.25,-.3,1.15)),(n,(.6,-2.5,1.35),(.2,-.3,1.2))],30)
    elif i==3:
        sala(n); sofa(); t=tono((.3,0,0),0,'susto'); t.pose(1,armR=(-80,-10,0)); manocontrol(t)
        s=sobrina((-.8,-.4,0),-60,'feliz'); s.idle(n,ph=1)
        v=en(3,'volumen'); s.pose(max(1,v-8),armR=(-30,0,0)); s.pose(v,armR=(-95,-5,0)); s.pose(v+10,armR=(-30,0,0))
        t.size(v,1.0,1.35,12); g=en(3,'grit')
        for f in range(g,n,8): t.pose(f,armL=(0,140,0),body=(-6,0,0)); t.pose(f+4,armL=(0,110,0),body=(4,0,0))
        go=texto('¡GOOOL!',(.3,-.6,3.0),.5,'#F2C230'); aparece(go,g,1,8)
        camera([(1,(-.6,-5.2,1.6),(0,0,1.3)),(v,(-.4,-5.4,1.7),(0,0,1.4)),(v+3,(-.3,-5.5,1.8),(0,0,1.5)),(n,(0,-6.2,2.0),(0,0,1.6))],30)
    elif i==4:
        sala(n); sofa(); t=tono((0,0,0),0,'nervioso'); t.root.scale=(1.35,)*3; t.idle(n); t.pose(1,armR=(-80,-10,0)); manocontrol(t)
        s=sobrina((-1.2,-.5,0),-30,'feliz'); s.idle(n,ph=1); a=abue((1.3,-.4,0),35,'feliz'); a.idle(n,ph=2)
        q=texto('¿CUÁL LE PICAS?',(0,-1.2,3.4),.32,'#FFFFFF'); aparece(q,6,1,8)
        camera([(1,(0,-6.4,2.0),(0,0,1.7)),(n,(0,-5.8,1.9),(0,0,1.7))],30)
    else:
        sala(n); sofa(1.9,1.7); tele(-1.2,2.6,1.4,False); box((1.0,.5,.8),(-1.2,2.6,.4),'#7B4A2B',.03)
        t=tono((1.0,-.2,0),-15,'susto'); t.root.scale=(1.35,)*3; t.pose(1,armR=(-80,-10,0),armL=(0,110,0)); manocontrol(t)
        a=abue((-.2,-.9,0),-50,'feliz'); a.idle(n,ph=2)
        p=en(5,'pausa'); a.pose(max(1,p-8),armR=(-30,0,0)); a.pose(p,armR=(-95,-5,0)); a.pose(p+12,armR=(-20,0,0))
        for f in range(1,p,8): t.pose(f,armL=(0,140,0)); t.pose(f+4,armL=(0,110,0))
        t.pose(p+1,armL=(0,125,0))
        ps=empty((1.0,-.7,3.4)); box((.12,.06,.42),(-.12,0,0),'#FFFFFF',.02,ps); box((.12,.06,.42),(.12,0,0),'#FFFFFF',.02,ps); aparece(ps,p+2,1,8)
        nv=min(en(5,'congelado')+15,n-40)
        a.root.keyframe_insert("location",frame=nv); a.root.keyframe_insert("rotation_euler",frame=nv)
        a.root.location=(-1.0,1.3,0); a.root.keyframe_insert("location",frame=nv+20); a.root.rotation_euler=(0,0,R(160)); a.root.keyframe_insert("rotation_euler",frame=nv+20)
        sc_=box((1.5,.06,.86),(-1.2,2.48,1.4),'#F26FA0',.01); sc_.data.materials[0]=mat('#F26FA0',.4,1.2); mostrar(sc_,nv)
        hz=texto('♥',(-1.2,2.4,1.45),.5,'#E5202A'); mostrar(hz,nv)
        cp=max(en(5,'cuarenta'),nv+10); k=texto('CAP. 40',(-1.2,2.35,2.15),.26,'#FFFFFF'); aparece(k,cp,1,8)
        camera([(1,(.3,-4.6,1.9),(.3,0,1.6)),(nv,(.4,-5.2,2.1),(0,.5,1.5)),(n,(.3,-5.9,2.3),(-.2,.9,1.5))],30)
correr(sc)
