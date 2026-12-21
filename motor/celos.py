import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
SK='#D9A075'; CL='#A8D88A'; AG='#4F7A28'; RJ='#E0503A'
def tinte(h,keys):
    b=mat(h).node_tree.nodes["Principled BSDF"].inputs["Base Color"]
    for f,c in keys: b.default_value=(*lin(c),1); b.keyframe_insert("default_value",frame=f)
def rodrigo(loc=(0,-6,0),rot=0,face='malo',sk=SK): return Char(loc,rot,skin=sk,shirt='#E8E2D4',pants='#3A4660',hair='#22161A',style='fleco',face=face,scale=1.05)
def novia(loc,rot,face='feliz'): return mujer(loc,rot,face,'#F26FA0','#5A2A18','largo')
def hermano(loc,rot,face='feliz'): return Char(loc,rot,skin='#C98B5E',shirt='#3D8AA8',pants='#22222A',hair='#5A2A18',style='gorra',face=face,scale=1.08)
def pajaro(parent,loc,f,col='#F5C518'):
    e=empty(loc,parent); ball(.12,(0,0,0),col,e,(1,1.3,.9)); ball(.08,(0,-.12,.1),col,e); cone(.03,0,.08,(0,-.21,.1),'#E8604A',e,(R(-90),0,0),8)
    ball(.018,(.04,-.18,.13),'#111111',e); ball(.018,(-.04,-.18,.13),'#111111',e); aparece(e,f); return e
def plaza(n,c='dia'):
    calle(n,c); cone(1.4,1.4,.5,(0,-1,.25),'#C9C4C2',seg=32); cone(1.2,1.2,.52,(0,-1,.27),'#6FB8E0',seg=32); cone(.2,.15,1.4,(0,-1,.7),'#C9C4C2')
def sc(i,n):
    if i==0:
        plaza(n); r=rodrigo((0,-6,0),0,'malo'); r.idle(n); r.pose(1,armL=(-85,70,0),armR=(-85,-70,0)); p=en(0,'celoso'); q=en(0,'verde')
        tinte(SK,[(1,CL),(p,CL),(q,AG)])
        a=Char((-1.4,-7.2,0),30,shirt='#F5C518',style='largo',hair='#3A2418',face='susto'); a.idle(n); senala(a,1,1)
        camera([(1,(.4,-10.4,2.0),(0,-6,1.9)),(n,(.3,-9.0,2.1),(0,-6,2.1))],30)
    elif i==1:
        plaza(n); p=en(1,'clarito'); q=en(1,'aguacate')
        a=Char((-.9,-6,0),10,skin=CL,shirt='#F5C518',style='largo',hair='#3A2418',face='nervioso'); a.idle(n)
        b=Char((.9,-6,0),-10,skin=AG,shirt='#C8302A',style='gorra',hair='#22161A',face='malo',scale=1.08); b.idle(n,ph=1)
        camera([(1,(-.9,-9,1.9),(-.9,-6,1.8)),(q-6,(-.9,-9,1.9),(-.9,-6,1.8)),(q+6,(.9,-9,1.9),(.9,-6,1.8)),(n,(.6,-9.8,2.0),(.6,-6,1.8))],30)
    elif i==2:
        plaza(n); r=rodrigo((-2.0,-7.0,0),200,'malo'); r.idle(n); tinte(SK,[(1,SK),(en(2,'platicando'),SK),(n,CL)])
        nv=novia((-.5,-1.6,0),20,'feliz'); nv.idle(n); h=hermano((.6,-1.8,0),-30,'feliz'); h.idle(n,ph=1); risa(nv,20,n)
        camera([(1,(-1.0,-11.4,2.3),(-.5,-3,1.5)),(n,(-.8,-10.6,2.3),(-.3,-2.4,1.6))],30)
    elif i==3:
        plaza(n); r=rodrigo((0,-6,0),0,'malo',AG); r.idle(n,.01); r.pose(1,armL=(-85,70,0),armR=(-85,-70,0))
        p=en(3,'pajaritos')
        for k,(x,c) in enumerate(((-.2,'#F5C518'),(.22,'#3D8AA8'),(0,'#E8604A'))): pajaro(r.head,(x,0,HT+.05),p+k*8,c)
        for k,(x,z) in enumerate(((-.36,.1),(.38,.0))): pajaro(r.arms[k],(0,0,-.1),p+20+k*8,'#8C4FD0')
        camera([(1,(.3,-9.6,2.2),(0,-6,2.1)),(n,(.3,-8.6,2.2),(0,-6,2.3))],30)
    elif i==4:
        plaza(n,'tarde'); r=rodrigo((0,-6,0),0,'malo',AG); r.idle(n); senala(r,1,1)
        for f in range(1,n,20): r.pose(f,armR=(-95,-5,0)); r.pose(f+10,armR=(-85,-5,0))
        pajaro(r.head,(0,0,HT+.05),1)
        camera([(1,(.5,-9.2,2.0),(0,-6,1.9)),(n,(.4,-8.6,2.0),(0,-6,2.0))],30)
    elif i==5:
        plaza(n,'tarde'); r=rodrigo((-1,-6,0),20,'malo'); r.idle(n); tinte(SK,[(1,AG)]); p=en(5,'hermano'); r.face('susto',p)
        nv=novia((.2,-6.3,0),-10,'feliz'); nv.idle(n,ph=1); senala(nv,p-6,1); h=hermano((1.3,-6,0),-25,'feliz'); h.idle(n,ph=2)
        for f in range(p,n,10): h.pose(f,armR=(-160,-20,0)); h.pose(f+5,armR=(-130,-20,0))
        camera([(1,(0,-10.6,2.0),(0,-6,1.7)),(n,(-.4,-9.6,2.0),(-.4,-6,1.8))],30)
    else:
        plaza(n,'tarde'); r=rodrigo((0,-6,0),0,'nervioso'); r.idle(n); p=en(6,'rojo'); tinte(SK,[(1,AG),(p,AG),(p+10,RJ)])
        r.pose(1,armR=(-20,-14,0)); r.pose(p+12,armR=(-150,-40,0))
        camera([(1,(.3,-9.6,2.0),(0,-6,2.0)),(n,(.3,-8.6,2.1),(0,-6,2.2))],30)
correr(sc)
