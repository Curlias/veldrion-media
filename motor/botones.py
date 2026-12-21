import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
BCOL=('#C8302A','#3D8AA8','#F2C230','#5DBB46','#F26FA0','#FFFFFF','#7A4E9B','#E8823A','#2A2A30')
def chela(loc=(0,0,0),rot=0,face='feliz'): return abuela(loc,rot,face,'#5A6E9B')
def mama(loc=(0,0,0),rot=0,face='triste'): return mujer(loc,rot,face,'#B04A6A','#2A1A12','largo')
def yo(loc,rot=0,face='triste'): return nino(loc,rot,face,'#F2C230',.62)
def vidrio():
    m=bpy.data.materials.new("vidrio"); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(*lin('#DDF2F7'),1); b.inputs["Roughness"].default_value=.05; b.inputs["Alpha"].default_value=.22
    try: m.surface_render_method='BLENDED'
    except Exception: pass
    return m
def boton(loc,col,parent=None,r=.045):
    o=cone(r,r,.014,loc,col,parent,(R(random.uniform(-40,40)),R(random.uniform(-40,40)),0),seg=16); return o
def frasco(loc=(0,0,0),parent=None,k=70,s=1.0,seed=3):
    random.seed(seed); e=empty(loc,parent); e.scale=(s,)*3
    g=cone(.2,.2,.42,(0,0,.21),'#DDF2F7',e,seg=32); g.data.materials[0]=vidrio()
    cone(.16,.16,.05,(0,0,.44),'#C9A23A',e,seg=32)
    for q in range(k):
        a=random.uniform(0,6.283); r=random.uniform(0,.15); boton((r*math.cos(a),r*math.sin(a),.03+q*.0045),BCOL[q%9],e)
    return e
def mesa_c(y=0,z=.85):
    box((2.4,1.3,.08),(0,y,z),'#A86B3C',.03); box((2.42,1.32,.02),(0,y,z+.05),'#F3E3E8',.01)
    for a in(-1.1,1.1):
        for b in(-.55,.55): box((.08,.08,z),(a,y+b,z/2),'#7B4A2B',.01)
def regados(n0,cx=0,cy=0,z=.91,k=40,seed=5,f=None,dt=1):
    random.seed(seed); out=[]
    for q in range(k):
        x=cx+random.uniform(-.7,.7); y=cy+random.uniform(-.35,.35); o=boton((x,y,z),BCOL[q%9]); o.rotation_euler=(0,0,R(random.uniform(0,90)))
        if f: aparece(o,f+q*dt,1,4)
        out.append(o)
    return out
def cocina(n,noche=True):
    casa(n,noche,'#EAD7B8'); box((2.2,.8,1.0),(1.6,2.4,.5),'#E8E2D4',.04); box((2.2,.8,.08),(1.6,2.4,1.02),'#5A6E9B',.02)
    luz((0,-1,3.2),120,(1,.82,.6))
def sc(i,n):
    if i==0:
        cocina(n); mesa_c(.2); fr=frasco((0,.2,.89),None,90,1.0)
        fr.rotation_euler=(0,0,0); fr.keyframe_insert("rotation_euler",frame=1); fr.rotation_euler=(0,R(-35),0); fr.keyframe_insert("rotation_euler",frame=12)
        regados(n,.35,.15,.91,30,6,f=4,dt=1)
        a=chela((-.9,.9,0),20,'feliz'); a.idle(n); a.pose(1,armR=(-70,-30,0))
        camera([(1,(.3,-1.0,1.25),(.1,.2,.98)),(n,(.6,-2.4,1.7),(0,.3,1.1))],30)
    elif i==1:
        cocina(n); m=mama((1.4,1.4,0),160,'llanto'); m.idle(n,amp=.01); m.pose(1,head=(25,0,0),armL=(-60,40,0),armR=(-60,-40,0))
        for f in range(1,n,24): m.pose(f,body=(R(12),0,0)); m.pose(f+12,body=(R(6),0,0))
        y=yo((-1.6,-.2,0),-60,'triste'); y.idle(n); q=en(1,'escondidas'); y.pose(q,head=(0,0,-20))
        puerta(-2.2,.9,True)
        camera([(1,(-2.6,-2.8,1.4),(-.2,.8,1.2)),(n,(-1.6,-2.2,1.3),(.9,1.2,1.3))],30)
    elif i==2:
        cocina(n); m=mama((.5,.6,0),-30,'llanto'); m.idle(n,amp=.01); a=chela((-.45,.3,0),40,'feliz'); a.idle(n)
        f=en(2,'frasco'); c=en(2,'cuéntalos')
        a.pose(1,armR=(-70,-30,0)); fr=frasco((0,0,0),None,70,.8)
        for g,p in ((1,(-.1,-.05,1.05)),(f,(.12,.1,1.05)),(f+20,(.22,.15,1.0))): fr.location=p; fr.keyframe_insert("location",frame=g)
        m.pose(f+10,armL=(-70,35,0),armR=(-70,-35,0)); m.face('triste',c)
        camera([(1,(-.4,-2.6,1.6),(0,.3,1.3)),(n,(-.1,-1.8,1.5),(.1,.3,1.3))],30)
    elif i==3:
        cocina(n); mesa_c(.2); fr=frasco((.45,.3,.89),None,70,1.0); regados(n,-.2,.15,.91,45,7,f=1,dt=2)
        a=chela((-.7,1.0,0),15,'feliz'); a.idle(n); a.pose(1,armR=(-75,-10,0),head=(15,0,0))
        camera([(1,(-.9,-1.2,1.35),(-.3,.15,.95)),(n,(.1,-1.0,1.5),(-.1,.3,1.05))],30)
    elif i==4:
        cocina(n); m=mama((.4,.5,0),-40,'triste'); m.idle(n); a=chela((-.45,.2,0),40,'feliz'); a.idle(n); brillo(a,60)
        mi=en(4,'mira'); dios=en(4,'dios')
        a.pose(mi,armL=(-80,35,0),armR=(-80,-35,0)); m.face('llanto',dios); m.pose(dios+8,armL=(-80,-35,0),armR=(-80,35,0))
        camera([(1,(.0,-2.6,1.7),(0,.3,1.4)),(n,(.0,-1.9,1.6),(0,.3,1.45))],30)
    elif i==5:
        cocina(n); mesa_c(.2); fr=frasco((-.1,.6,.89),None,40,.9); regados(n,0,.1,.91,55,8)
        for k,(c,x,y,r) in enumerate(((chela,-.7,1.05,10),(mama,.7,1.05,-10),(yo,-.55,-.45,160),(yo,.55,-.45,-160))):
            if c is yo: p=nino((x,y,0),r,'feliz',('#F2C230','#3D8AA8')[k%2],.6)
            else: p=c((x,y,0),r,'feliz')
            p.idle(n,ph=k); risa(p,10+k*5,n); p.pose(1,armR=(-70,-10,0))
        camera([(1,(0,-3.6,2.4),(0,.2,1.0)),(n,(0,-2.6,2.0),(0,.3,1.0))],30)
    elif i==6:
        cocina(n); mesa_c(.2); fr=frasco((0,.3,.89),None,90,1.0); m=mama((0,1.2,0),0,'feliz'); m.idle(n)
        p=en(6,'botón'); m.pose(1,armR=(-80,-5,0),head=(20,0,0))
        b=boton((0,0,0),'#E8C25A',None,.06)
        for g,q in ((1,(.05,.75,1.6)),(p,(0,.4,1.55)),(p+12,(0,.3,1.38))): b.location=q; b.keyframe_insert("location",frame=g)
        bl=luz((0,.1,1.7),0,(1,.9,.6),.3); bl.keyframe_insert("energy",frame=p+12); bl.energy=40; bl.keyframe_insert("energy",frame=p+20)
        camera([(1,(.2,-1.0,1.45),(0,.4,1.25)),(n,(.1,-.7,1.4),(0,.35,1.3))],30)
    else:
        cocina(n); mesa_c(.2); frasco((.8,-.1,.89),None,90,1.0)
        a=chela((-.6,1.1,0),-20,'feliz'); m=mama((.6,1.1,0),20,'feliz'); y=yo((0,1.3,0),0,'feliz')
        for k,c in enumerate((a,m,y)): c.idle(n,ph=k)
        a.pose(1,armR=(-60,-60,0)); m.pose(1,armL=(-60,60,0)); brillo(y,70)
        camera([(1,(0,-1.6,1.5),(0,.6,1.2)),(n,(0,-3.0,1.9),(0,.6,1.3))],30)
correr(sc)
