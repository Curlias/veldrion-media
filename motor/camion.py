import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klib import *
P='#D8C0A0'
def guardia(x,y,r,face='nervioso'): return Char((x,y,0),r,skin='#C98B5E',shirt='#2A3A5A',pants='#22222A',hair='#22161A',style='gorra',face=face,scale=1.1)
def bolsa(c): box((.4,.25,.35),(0,-.05,-.6),'#C8643A',.08,c.arms[0])
def sc(i,n):
    if i==0:
        central(n); e=camion(1.2,2.4); p=en(0,"vida")
        for f,x in ((1,1.2),(n,9)): e.location.x=x; e.keyframe_insert("location",frame=f)
        b=joven((-.6,-.8,0),15,'triste'); v=rebozo((-1.5,-1,0),30); bolsa(v); b.idle(n); v.idle(n); b.face('susto',p)
        camera([(1,(-.2,-7,1.9),(0,0,1.5)),(n,(-.9,-4.2,1.6),(-.9,-.8,1.4))],33)
    elif i==1:
        casa(n,False,P); puerta(2.2,2.7); c=abuela((-.5,-.6,0),40,'llanto'); b=joven((.5,-.6,0),-40,'triste'); p=en(1,"bendijo")
        c.pose(1,armR=(0,-14,0)); c.pose(p,armR=(-150,-10,0)); c.pose(p+10,armR=(-130,-25,0)); c.pose(p+20,armR=(-150,5,0)); b.pose(1,head=(14,0,0)); luz((0,-3,2.6),90)
        camera([(1,(.4,-5,1.6),(0,-.6,1.3)),(n,(-.2,-3.3,1.5),(0,-.6,1.4))],33)
    elif i==2:
        casa(n,pared=P); c=abuela((0,.2,-.32),0,'llanto'); manos(c); c.idle(n,.01); cone(.05,.05,.28,(.55,.5,1.0),'#FFF6DC'); box((.5,.4,.9),(.55,.5,.45),'#7B4A2B',.04); v=ball(.06,(.55,.5,1.2),'#FFC050',sc=(.7,.7,1.5)); v.data.materials[0]=mat('#FFC050',.5,8); luz((.55,.3,1.5),30)
        p=en(2,"virgencita"); c.pose(p,head=(10,0,0)); c.pose(p+14,head=(-16,0,0)); camera([(1,(.6,-4.6,1.6),(0,0,1.2)),(n,(0,-2.8,1.1),(0,0,1.15))],33)
    elif i==3:
        central(n); camion(1.2,2.4); p=en(3,"agarró"); b=joven((.2,.4,0),160,'feliz'); v=rebozo((-.9,-.4,0),40); bolsa(v); b.walk(p-5,(-.6,-1,0),(.2,.5,0)); b.face('susto',p)
        b.root.rotation_euler[2]=R(160); b.root.keyframe_insert("rotation_euler",frame=p); b.root.rotation_euler[2]=R(-40); b.root.keyframe_insert("rotation_euler",frame=p+8)
        v.pose(1,armR=(0,-14,0)); v.pose(p-2,armR=(0,-14,0)); v.pose(p+4,armR=(-80,30,0)); camera([(1,(-1.6,-6,1.8),(-.2,0,1.3)),(n,(-.8,-4.2,1.6),(-.4,-.3,1.3))],33)
    elif i==4:
        central(n); e=camion(1.2,2.4); p=en(4,"regresó")
        for f,x in ((1,1.2),(p,1.2),(p+40,10)): e.location.x=x; e.keyframe_insert("location",frame=f)
        b=joven((-1.2,-1.5,0),0,'feliz'); b.walk(p,(-3.5,-1.5,0),(-.6,-1,0)); b.face('susto',p+10); camera([(1,(-1,-7.6,1.9),(0,0,1.4)),(n,(-.5,-5.4,1.7),(0,0,1.4))],33)
    elif i==5:
        central(n); b=joven((0,-.6,0),0,'malo')
        for f in range(1,n,16): b.pose(f,armL=(-140,30,0),armR=(-140,-30,0)); b.pose(f+8,armL=(-110,10,0),armR=(-110,-10,0))
        box((2.4,.6,.5),(0,.8,.25),'#2F5A8A',.06); camera([(1,(.6,-4.6,1.6),(0,-.6,1.4)),(n,(0,-3.2,1.6),(0,-.6,1.5))],33)
    elif i==6:
        central(n); tele(0,4.7,3.4); p=en(6,"volcado"); b=joven((.2,1.2,0),180,'triste'); b.pose(1,head=(-20,0,0)); b.face('susto',p); random.seed(2); gente([(-1.4,1.6,175),(1.5,1.4,190),(-.6,2.2,180),(1,2.4,170)])
        camera([(1,(2.4,-2,2.4),(0,3.4,2.4)),(p,(.4,2.6,3.2),(0,4.7,3.3)),(n,(0,3.2,3.35),(0,4.7,3.35))],33)
    elif i==7:
        central(n); b=joven((-.55,-.6,0),40,'nervioso'); g=guardia(.55,-.6,-40); p=en(7,"guardias")
        for f in range(p,n,10): g.pose(f,head=(0,0,-16)); g.pose(f+5,head=(0,0,16))
        b.pose(1,armR=(0,-14,0)); b.pose(12,armR=(-60,-30,0)); camera([(1,(-.2,-5,1.6),(0,-.6,1.4)),(n,(-.1,-3.6,1.6),(0,-.6,1.5))],33)
    elif i==8:
        casa(n,pared=P); c=abuela((0,-.5,0),0,'llanto'); tel(c); c.pose(1,armR=(-150,-60,0)); c.idle(n,.01); luz((0,-3,2.6),100); camera([(1,(.5,-4.4,1.6),(0,-.5,1.4)),(n,(.1,-2.6,1.6),(0,-.5,1.55))],32)
    elif i==9:
        central(n); b=joven((0,-.6,0),0,'llanto'); tel(b); b.pose(1,armR=(-150,-60,0)); b.idle(n,.01); camera([(1,(.5,-4.6,1.7),(0,-.6,1.5)),(n,(.1,-2.7,1.8),(0,-.6,1.7))],32)
    elif i==10:
        casa(n,pared=P); c=abuela((0,-.5,0),0,'susto'); tel(c); c.pose(1,armR=(-150,-60,0)); p=en(10,"exactamente"); c.face('feliz',p); c.pose(p,armL=(0,14,0)); c.pose(p+10,armL=(-100,-35,0)); l=luz((0,-1.5,3),0,(1,.9,.6)); l.keyframe_insert("energy",frame=p); l.energy=160; l.keyframe_insert("energy",frame=p+20)
        camera([(1,(-.3,-3.4,1.5),(0,-.5,1.45)),(n,(0,-2.4,1.5),(0,-.5,1.5))],32)
    else:
        casa(n,pared=P); c=abuela((-.35,-1.4,0),8,'feliz'); b=joven((.5,-1.1,0),-8,'feliz',mochila=False); b.idle(n,ph=2); c.idle(n); p=en(11,"comp"); manos(c); manos(c,p); c.pose(p+10,armL=(-95,-6,0)); luz((.4,-4,2.4),120)
        camera([(1,(.7,-5.6,1.5),(.1,-1.3,1.25)),(n,(.1,-4.6,1.4),(.1,-1.3,1.25))],34)
correr(sc)
