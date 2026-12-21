import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klib import *
RO,AZ,AM,VE='#E0302A','#2F5FD0','#F5C518','#3DB84A'
def tinte(h,keys):
    b=mat(h).node_tree.nodes["Principled BSDF"].inputs["Base Color"]
    for f,c in keys: b.default_value=(*lin(c),1); b.keyframe_insert("default_value",frame=f)
def pablo(loc=(0,0,0),rot=0,face='triste',sh='#2F5FD1'): return Char(loc,rot,skin='#D9A074',shirt=sh,pants='#3A3A48',hair='#22161A',style='fleco',face=face,scale=.62)
def banca(x,y): box((2.6,.6,.1),(x,y,.45),'#8A5528',.03); box((2.6,.08,.5),(x,y+.3,.75),'#8A5528',.03)
def sent(c,z=.02): sentado(c); c.root.location.z=z
def calle(n,c='dia'): setup(n,c); town()
def sc(i,n):
    if i==0:
        calle(n); a=Char((0,-6,0),0,shirt='#F5C519',face='feliz',style='fleco'); a.idle(n); p=en(0,'cambia'); q=en(0,'sientes')
        tinte('#F5C519',[(1,AM),(p,AM),(p+12,RO),(q,RO),(q+12,AZ),(n,AZ)]); a.face('malo',p); 
        camera([(1,(.3,-10,1.8),(0,-6,1.4)),(n,(.3,-9.2,1.7),(0,-6,1.4))],30)
    elif i==1:
        calle(n); a=Char((-1.6,-6,0),15,shirt=RO,face='malo',style='fleco'); b=Char((0,-6.2,0),0,shirt=AZ,face='triste',style='largo'); d=Char((1.6,-6,0),-15,shirt=AM,face='feliz',style='chongo')
        for k,c in enumerate((a,b,d)): c.idle(n,ph=k)
        a.pose(1,armL=(-60,40,0),armR=(-60,-40,0)); d.pose(1,armL=(-160,20,0),armR=(-160,-20,0))
        p,q,r=en(1,'rojo'),en(1,'azul'),en(1,'amarillo')
        camera([(1,(-1.6,-9,1.6),(-1.6,-6,1.4)),(q-4,(-1.6,-9,1.6),(-1.6,-6,1.4)),(q+6,(0,-9,1.6),(0,-6,1.4)),(r-4,(0,-9,1.6),(0,-6,1.4)),(r+6,(1.6,-9,1.6),(1.6,-6,1.4)),(n,(.3,-12,1.8),(0,-6,1.3))],30)
    elif i==2:
        calle(n); a=Char((0,-6,0),0,shirt='#F5C51A',face='feliz',style='fleco'); a.idle(n); a.pose(1,armR=(-150,-20,0)); p=en(2,'fingir')
        tinte('#F5C51A',[(1,AM),(p,AM),(p+15,AZ)])
        camera([(1,(.3,-9.6,1.9),(0,-6,1.7)),(n,(.3,-8.8,1.9),(0,-6,1.8))],30)
    elif i==3:
        calle(n); box((7,1,3.5),(0,0,1.75),'#F3E3C3',.05); box((1.6,.2,2.2),(0,-.5,1.1),'#7B4A2B',.04); box((3,.12,.5),(0,-.52,3.0),'#C8443A',.03)
        c=pablo((0,-3,0),180,'triste'); c.walk(n,(.6,-6.5,0),(0,-1.2,0)); c.pose(1,head=(25,0,0))
        camera([(1,(1.2,-10.5,1.3),(0,-3,1.0)),(n,(.8,-9.8,1.3),(0,-1.8,1.0))],30)
    elif i==4:
        calle(n); banca(0,-5); c=pablo((0,-5,0),0,'triste'); sent(c); c.pose(1,head=(25,0,0)); c.idle(n)
        a=pablo((-3.2,-5.4,0),0,'feliz','#5DBB46'); b=pablo((3.2,-5.4,0),0,'feliz','#F26FA0'); p=en(4,'sentaron')
        a.walk(p,(-3.2,-5.4,0),(-.8,-5.1,0)); b.walk(p,(3.2,-5.4,0),(.8,-5.1,0))
        for k,o in enumerate((a,b)): o.root.location.z=0; o.root.keyframe_insert("location",frame=p); o.root.location.z=.02; o.root.keyframe_insert("location",frame=p+8); [h.keyframe_insert("rotation_euler",frame=p) for h in o.legs]; [setattr(h,'rotation_euler',(R(-85),0,0)) for h in o.legs]; [h.keyframe_insert("rotation_euler",frame=p+8) for h in o.legs]
        a.root.location=(-.8,-5.1,.02); b.root.location=(.8,-5.1,.02)
        camera([(1,(.3,-9.4,1.3),(0,-5,.8)),(n,(.3,-8.6,1.1),(0,-5,.8))],30)
    elif i==5:
        calle(n); banca(0,-5); c=pablo((0,-5,0),0,'triste'); sent(c); c.idle(n)
        a=pablo((-.8,-5.1,0),10,'feliz','#5DBB46'); sent(a); b=pablo((.8,-5.1,0),-10,'feliz','#F26FA0'); sent(b)
        tt=box((.3,.2,.12),(0,-.1,-.5),'#D9A35A',.05,a.arms[1]); p=en(5,'torta'); q=en(5,'balón'); a.pose(1,armR=(-20,-14,0)); a.pose(p,armR=(-80,-50,0))
        bb=ball(.2,(0,-.05,-.6),'#FFFFFF',b.arms[0]); ball(.08,(0,-.24,-.6),'#22222A',b.arms[0]); b.pose(1,armL=(-20,14,0)); b.pose(q,armL=(-80,50,0))
        camera([(1,(.3,-8.6,1.1),(0,-5,.8)),(n,(.3,-8.0,1.0),(0,-5,.8))],30)
    elif i==6:
        calle(n,'tarde'); banca(0,-5); c=pablo((0,-5,0),0,'triste'); sent(c); c.idle(n); p=en(6,'verde'); c.face('feliz',p)
        a=pablo((-.8,-5.1,0),10,'feliz','#5DBB46'); sent(a); b=pablo((.8,-5.1,0),-10,'feliz','#F26FA0'); sent(b)
        tinte('#2F5FD1',[(1,AZ),(int(n*.3),AZ),(p+10,VE)])
        camera([(1,(.2,-7.4,1.0),(0,-5,.95)),(n,(.2,-6.9,1.0),(0,-5,.95))],32)
    elif i==7:
        calle(n,'tarde'); banca(0,-5); c=pablo((0,-5,.02),0,'feliz'); p=en(7,'amarilla')
        a=pablo((-.8,-5.1,0),10,'feliz','#5DBB46'); sent(a); b=pablo((.8,-5.1,0),-10,'feliz','#F26FA0'); sent(b)
        for h in c.legs: h.rotation_euler=(R(-85),0,0); h.keyframe_insert("rotation_euler",frame=p); h.rotation_euler=(0,0,0); h.keyframe_insert("rotation_euler",frame=p+8)
        c.root.location=(0,-5,.02); c.root.keyframe_insert("location",frame=p); c.root.location=(0,-5.6,0); c.root.keyframe_insert("location",frame=p+8)
        c.pose(p+8,armL=(-20,14,0),armR=(-20,-14,0)); c.pose(p+16,armL=(-165,20,0),armR=(-165,-20,0))
        tinte('#2F5FD1',[(1,VE),(p,VE),(p+14,AM)])
        camera([(1,(.3,-8.6,1.1),(0,-5,.9)),(n,(.3,-9.2,1.3),(0,-5.3,.9))],30)
    else:
        calle(n,'tarde'); c=pablo((0,-5.6,0),0,'feliz','#F5C51B'); c.idle(n); a=pablo((-.9,-5.4,0),10,'feliz','#5DBB46'); a.idle(n,ph=1); b=pablo((.9,-5.4,0),-10,'feliz','#F26FA0'); b.idle(n,ph=2)
        for o in (c,a,b): o.pose(1,armL=(-160,20,0),armR=(-160,-20,0))
        camera([(1,(.3,-8.4,1.1),(0,-5.5,.8)),(n,(.4,-10.2,1.7),(0,-5.5,.9))],30)
correr(sc)
