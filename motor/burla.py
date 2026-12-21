import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klib import *
def kevin(loc=(0,0,0),rot=0,face='malo'): return Char(loc,rot,skin='#C98B5E',shirt='#2E2E3A',pants='#3A4660',hair='#22161A',style='gorra',face=face,scale=1.12)
def vieja(loc=(0,0,0),rot=0,face='feliz'): return rebozo(loc,rot,face)
def canasta(x,y,z=0,parent=None,llena=True):
    e=empty((x,y,z),parent); cone(.32,.24,.3,(0,0,.15),'#B07A3C',e,seg=28); cone(.33,.33,.04,(0,0,.3),'#8A5528',e,seg=28)
    if llena:
        for q in range(6): a=q*1.05; ball(.1,(.15*math.cos(a),.15*math.sin(a),.34),'#E8D27A',e,(1,1.6,.7))
    return e
def calle(n,cielo='dia'):
    setup(n,cielo); town()
    if cielo=='noche': luz((-2,-10.5,3),220); luz((1.5,-12.5,3.4),140)
def sc(i,n):
    if i==0:
        calle(n); v=vieja((-.55,-9,0),25); manos(v); v.idle(n,.01); canasta(-.55,-9.55); k=kevin((.75,-9.2,0),-35); k.idle(n,ph=1)
        k.pose(1,armR=(0,-14,0)); k.pose(10,armR=(-95,-25,0))
        for f in range(14,n,12): k.pose(f,body=(8,0,0)); k.pose(f+6,body=(-3,0,0))
        camera([(1,(2.2,-15.5,2.4),(0,-9,1.6)),(26,(.9,-12.8,1.6),(0,-9,1.6)),(n,(.4,-12,1.5),(.1,-9,1.6))],33)
    elif i==1:
        calle(n); v=vieja((0,-9,0),0); box((.9,.6,.7),(0,-9.8,.35),'#8A5528',.03); canasta(0,-9.8,.7); p=en(1,"persign")
        for f in range(max(2,p-6),n,16): v.pose(f,armR=(-150,-10,0)); v.pose(f+5,armR=(-120,-30,0)); v.pose(f+10,armR=(-80,38,0))
        camera([(1,(.6,-12.4,1.5),(0,-9,1.2)),(n,(.2,-11.3,1.35),(0,-9,1.15))],34)
    elif i==2:
        calle(n); v=vieja((-.5,-9,0),20,'feliz'); k=kevin((.6,-9.3,0),-40); p=en(2,"tiró"); c=canasta(-.1,-9.6); c.keyframe_insert("location",frame=p); c.keyframe_insert("rotation_euler",frame=p)
        c.location=(-.9,-10.4,.05); c.rotation_euler=(R(95),0,R(30)); c.keyframe_insert("location",frame=p+10); c.keyframe_insert("rotation_euler",frame=p+10)
        k.pose(p-6,body=(0,0,0)); k.pose(p,body=(-18,0,0),armR=(-60,-30,0)); k.pose(p+10,body=(0,0,0)); v.face('susto',p+2); q=en(2,"existe"); k.pose(q,armL=(-90,30,0))
        for f in range(q,n,10): k.pose(f,head=(10,0,0)); k.pose(f+5,head=(-6,0,0))
        camera([(1,(1.2,-13,1.7),(0,-9.3,1.1)),(n,(.5,-11.8,1.5),(0,-9.3,1.1))],33)
    elif i==3:
        calle(n); v=vieja((-.4,-9.2,-.3),15,'feliz'); k=kevin((.7,-9.0,0),-40,'nervioso'); k.idle(n); canasta(-.75,-9.75)
        v.pose(1,body=(25,0,0),armL=(-60,-10,0)); v.pose(n//2,body=(25,0,0)); v.pose(n//2+12,body=(0,0,0),armL=(0,14,0)); v.pose(n//2+12,head=(0,0,-25))
        camera([(1,(.8,-12.6,1.4),(0,-9.1,1.0)),(n,(.4,-11.6,1.35),(.1,-9.1,1.1))],34)
    elif i==4:
        calle(n,'noche'); k=kevin((0,0,0),0,'triste'); k.walk(n,(.3,-6,0),(.3,-10,0)); box((.6,.4,.5),(-1.5,-9,.25),'#C9975A',.02)
        camera([(1,(1.2,-12.5,1.8),(.3,-6,1.2)),(n,(.6,-13.4,1.6),(.3,-9.6,1.2))],33)
    elif i==5:
        setup(n,'noche'); box((12,8,.2),(0,0,-.1),'#4B4F5C',0); box((8,.3,4),(0,1,2),'#E9C9A0',.02); puerta(0,.85); box((.5,.2,.5),(1.4,.8,2.6),'#FFD070',.05); luz((1.4,.2,2.6),60); luz((0,-2,3),70,(.5,.6,1))
        k=kevin((0,-1.2,0),180,'triste'); k.idle(n,.012); p=en(5,"tocó")
        for f in range(p,min(n,p+40),8): k.pose(f,armR=(-110,-10,0)); k.pose(f+4,armR=(-95,-10,0))
        camera([(1,(1.6,-5,1.6),(0,-.6,1.4)),(n,(.8,-3.6,1.5),(0,-.6,1.4))],33)
    elif i==6:
        casa(n,pared='#F0D2A8'); mesa(plato2=False); v=vieja((1.2,-.4,0),-60,'feliz'); v.idle(n); k=kevin((0,0,0),0,'triste'); k.walk(int(n*.6),(2.4,1.2,0),(1.9,.4,0)); puerta(2.4,2.75,True)
        v.pose(int(n*.45),armL=(0,14,0)); v.pose(int(n*.6),armL=(-80,40,0)); luz((0,-2.6,2.6),90)
        camera([(1,(-.6,-4.6,1.7),(1.2,.2,1.2)),(n,(-.2,-3.6,1.5),(1.1,0,1.2))],33)
    elif i==7:
        casa(n,pared='#F0D2A8'); mesa(plato2=False); k=kevin((-1.2,-.3,.1),40,'llanto'); silla(-1.25,-.25,40); sentado(k); v=vieja((-.55,-.95,0),-10,'feliz'); v.pose(1,armR=(-60,-30,0)); v.idle(n); brillo(v,90); luz((0,-2.6,2.6),70)
        camera([(1,(-2.4,-3.4,1.5),(-.9,-.5,1.15)),(n,(-1.9,-2.7,1.4),(-.9,-.6,1.15))],33)
    else:
        casa(n,pared='#F0D2A8'); mesa(plato2=False); k=kevin((-.5,-1.2,0),10,'feliz'); v=vieja((.45,-1.25,0),-10,'feliz'); k.idle(n); v.idle(n,ph=2); manos(v); k.pose(1,armL=(-60,20,0)); luz((0,-4,2.4),110)
        camera([(1,(.2,-3.6,1.4),(0,-1.2,1.1)),(n,(.4,-5.2,1.7),(0,-1.2,1.2))],34)
correr(sc)
