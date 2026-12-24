import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
PAP=('#E5202A','#2E9B4F','#F2C230','#3D8AA8','#F26FA0','#FF8A2A')
def lupe(loc=(0,0,0),rot=0,face='feliz'): return Char(loc,rot,skin='#D9A074',shirt='#B07FE0',pants='#3A3A50',hair='#7A2E2A',style='largo',face=face)
def mamalupe(loc=(0,0,0),rot=0,face='feliz'): return Char(loc,rot,skin='#E0AC82',shirt='#2E8B9B',pants='#4A4A5A',hair='#E4E0DC',style='chongo',face=face,glasses=True)
def sobrino(loc,rot,face='feliz',s='#F2C230'): return Char(loc,rot,skin='#C98B5E',shirt=s,pants='#3A4660',hair='#22161A',style='gorra',face=face,scale=.8)
def texto(txt,loc,size=.2,col='#FFFFFF',parent=None,emit=1.2):
    cu=bpy.data.curves.new("t",'FONT'); cu.body=txt; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.size=size; cu.extrude=.01
    o=bpy.data.objects.new("t",cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(mat(col,.4,emit)); o.parent=parent; o.location=loc; o.rotation_euler=(R(90),0,0); return o
def cel(c):
    e=empty((0,-.3,-.62),c.arms[1]); box((.16,.05,.28),(0,0,0),'#22222A',.03,e); box((.13,.02,.22),(0,-.03,0),'#3FD06A',.01,e).data.materials[0]=mat('#3FD06A',.3,2.5)
    c.pose(1,armR=(-75,-15,0)); return e
def burbuja(x,y,z,txt,f,s=1):
    e=empty((x,y,z)); box((1.5*s,.08,.62*s),(0,0,0),'#DCF8C6',.12,e); cone(.1*s,.02,.25*s,(-.55*s,0,-.36*s),'#DCF8C6',e,(0,R(160),0),seg=8)
    for k,l in enumerate(txt.split('|')): texto(l,(0,-.06,.12*s-k*.24*s),.17*s,'#1F3A1F',e,0)
    aparece(e,f,1,10); return e
def vuelta(c,z,f,k=26,r=.62,ph=0,dur=10):
    e=empty((0,0,z),c.root)
    for q in range(k):
        a=q/k*6.2832+ph; o=box((.2,.05,.12),(r*math.cos(a),r*math.sin(a),.06*math.sin(q*.8)),PAP[q%6],.02,e,(R(90*(q%2)),0,a+R(90)))
    aparece(e,f,1,dur); return e
def momia(c,f0,step,v=7,z0=.35,dz=.28):
    return [vuelta(c,z0+q*dz,f0+q*step,ph=q*.7) for q in range(v)]
def puf(x,y,z,f):
    random.seed(f)
    for q in range(8):
        o=ball(random.uniform(.15,.28),(x+random.uniform(-.6,.6),y-.3,z+random.uniform(-.5,.6)),'#FFFFFF',rough=.9)
        o.scale=(0,0,0); o.keyframe_insert("scale",frame=max(1,f-1)); o.scale=(1.3,)*3; o.keyframe_insert("scale",frame=f+5); o.scale=(0,0,0); o.keyframe_insert("scale",frame=f+16)
def gira(c,f0,f1,v=3):
    c.root.keyframe_insert("rotation_euler",frame=f0); r=c.root.rotation_euler.z; c.root.rotation_euler.z=r+6.2832*v; c.root.keyframe_insert("rotation_euler",frame=f1)
def sc(i,n):
    if i==0:
        calle(n,'dia'); l=lupe((0,-6,0),0,'feliz'); l.idle(n); cel(l)
        m=en(0,'mandas'); burbuja(.35,-6.4,2.7,'REENVÍA|A 10',m,.7)
        f=en(0,'enredas'); puf(0,-6,1.2,f); l.face('susto',f); momia(l,f,5,4)
        camera([(1,(1.2,-11.5,2.2),(0,-6,1.6)),(n,(.4,-9.2,1.9),(0,-6,1.5))],30)
    elif i==1:
        calle(n,'dia'); l=lupe((0,-6,0),0,'feliz'); l.idle(n); cel(l)
        for g in range(1,n,8): l.pose(g,armR=(-75,-15,0),armL=(-60,20,0)); l.pose(g+4,armR=(-80,-12,0),armL=(-64,18,0))
        burbuja(0,-6.6,2.95,'REENVÍA ESTO|A 10 PERSONAS',en(1,'reenvía'),.72); burbuja(0,-6.6,2.35,'O NO TE LLEGA|TU REGALO',en(1,'llegará'),.72)
        camera([(1,(.3,-10.4,2.3),(0,-6,2.1)),(n,(.2,-9.6,2.3),(.1,-6,2.2))],30)
    elif i==2:
        calle(n,'dia'); l=lupe((0,-6,0),0,'feliz'); l.idle(n); cel(l)
        f=en(2,'pum'); puf(0,-6,1.2,f); l.face('susto',f); vuelta(l,.95,f+1,dur=8); l.pose(f,armL=(0,40,0))
        camera([(1,(0,-8.6,1.9),(0,-6,1.5)),(f,(0,-8.9,1.8),(0,-6,1.3)),(n,(0,-9.4,1.7),(0,-6,1.2))],30)
    elif i==3:
        calle(n,'dia'); l=lupe((0,-6,0),0,'susto'); l.idle(n); cel(l)
        f0=6; st=max(6,(n-30)//8); momia(l,f0,st,8,.25,.25); gira(l,f0,f0+st*8,4)
        camera([(1,(0,-9.6,2.0),(0,-6,1.2)),(n,(0,-8.6,2.0),(0,-6,1.25))],30)
    elif i==4:
        calle(n,'dia'); l=lupe((0,-6,0),0,'nervioso'); momia(l,1,0,8,.25,.25)
        for g in range(1,n+10,10): l.root.location.z=0; l.root.keyframe_insert("location",frame=g); l.root.location.z=.35; l.root.keyframe_insert("location",frame=g+5)
        a=sobrino((-1.25,-6.7,0),30,'feliz'); b=sobrino((1.25,-6.6,0),-30,'feliz','#3FA34D'); risa(a,1,n); risa(b,4,n); senala(a,1,1)
        camera([(1,(0,-12.0,2.0),(0,-6,1.2)),(n,(0,-11.2,1.9),(0,-6,1.2))],30)
    else:
        calle(n,'dia'); l=lupe((-.8,-6,0),20,'nervioso'); momia(l,1,0,8,.25,.25)
        m=mamalupe((1.0,-6,0),-25,'feliz'); m.idle(n); cel(m)
        r=en(5,'regresó'); burbuja(-.3,-6.6,2.8,'REENVÍA|A 10',r,.8)
        f=en(5,'mamá'); puf(1.0,-6,1.2,f); m.face('susto',f); momia(m,f,3,6)
        camera([(1,(-.9,-9.2,2.0),(-.6,-6,1.6)),(r+8,(0,-10.4,2.0),(0,-6,1.4)),(n,(.5,-10.6,1.9),(.2,-6,1.3))],30)
correr(sc)
