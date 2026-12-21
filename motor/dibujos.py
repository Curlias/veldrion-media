import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klib import *
def sofi(loc=(0,0,0),rot=0,face='feliz'): return nino(loc,rot,face,'#E85A9A',.62,'largo')
def tono(loc=(0,0,0),rot=0,face='feliz'): return nino(loc,rot,face,'#3D8AA8',.64,'fleco')
def pop(e,f,k=1):
    for ff,s in ((1,0),(f,.001),(f+5,k*1.25),(f+9,k*.9),(f+12,k)): e.scale=(max(s,.001),)*3; e.keyframe_insert("scale",frame=ff)
def cuarto(n,noche=False):
    setup(n,'noche' if noche else 'int'); room('#CDE8F5','#C98B5E')
    box((1.4,.12,1.3),(1.9,2.9,2.4),'#FFFFFF',.05); box((1.2,.14,1.1),(1.9,2.88,2.4),'#1B2A5A' if noche else '#9ED8FF',.03)
    box((1.0,.06,.7),(-1.6,2.9,2.3),'#FFFFFF',.02); tube([(-1.9,2.86,2.2),(-1.75,2.86,2.45),(-1.55,2.86,2.15),(-1.35,2.86,2.4)],.025,'#E5202A',None); ball(.12,(-1.8,2.86,2.45),'#FFC62E',None,(1,.3,1))
    if noche: luz((0,-1.5,3.2),90,(.55,.62,1)); luz((.9,.2,1.6),45)
def mesita(x=0,y=0):
    box((1.5,.8,.07),(x,y,.6),'#E8A33C',.03)
    for a in (-.65,.65):
        for b in (-.32,.32): box((.07,.07,.58),(x+a,y+b,.29),'#C47A22',.01)
def papel(x,y,z=.64): box((.42,.3,.006),(x,y,z),'#FFFFFF',0)
def crayon(c,col='#E5202A'): cone(.025,.025,.2,(0,-.08,-.5),col,c.arms[1])
def dibuja(c,f0,f1,s=8):
    for f in range(f0,f1,s): c.pose(f,armR=(-55,-10,0)); c.pose(f+s//2,armR=(-48,-28,0))
def pastel(x,y,z=.64):
    e=empty((x,y,z)); cone(.22,.22,.18,(0,0,.09),'#6B3A1E',e,seg=40); cone(.23,.23,.05,(0,0,.2),'#FFF0F5',e,seg=40); ball(.05,(0,0,.27),'#E5202A',e)
    for q in range(8): a=q*.785; ball(.035,(.18*math.cos(a),.18*math.sin(a),.22),'#FFF0F5',e)
    return e
def perro(loc,rot=0):
    e=empty(loc); e.rotation_euler=(0,0,R(rot)); ball(.2,(0,0,.3),'#D9A35A',e,(1,1.5,.9))
    h=empty((0,-.32,.48),e); ball(.17,(0,0,0),'#D9A35A',h); ball(.08,(0,-.15,-.03),'#F2D3A0',h,(1,.9,.8)); ball(.035,(0,-.22,0),'#22161A',h)
    for sx in (-1,1): ball(.07,(sx*.14,.02,.05),'#8A5528',h,(.6,.6,1.4)); ball(.03,(sx*.07,-.14,.07),'#1B1420',h)
    for a in (-.1,.1):
        for b in (-.18,.18): cone(.05,.045,.22,(a,b,.11),'#D9A35A',e)
    tube([(0,.28,.33),(0,.38,.45),(0,.42,.55)],.03,'#D9A35A',e); return e
def globo(x,y,z,c='#E5202A'):
    e=empty((x,y,z)); ball(.18,(0,0,.3),c,e,(1,1,1.2)); tube([(0,0,.08),(.02,0,-.1),(-.02,0,-.25)],.006,'#FFFFFF',e); return e
def garabato(x,y,z=.645,col='#3D8AA8',seed=1):
    random.seed(seed); pts=[(x+random.uniform(-.15,.15),y+random.uniform(-.1,.1),z) for _ in range(9)]; tube(pts,.008,col,None)
def espagueti(c):
    for a in c.arms: a.scale=(.5,.5,3.2)
def sc(i,n):
    if i==0:
        cuarto(n); mesita(0,-.1); papel(-.15,-.1); s=sofi((-.1,-.7,0),0,'feliz'); s.idle(n); crayon(s); dibuja(s,1,n)
        g=globo(.35,-.3,.64); pop(g,en(0,'todo')); g.location=(.35,-.3,.64); g.keyframe_insert("location",frame=en(0,'todo')+8); g.location=(.5,-.2,2.2); g.keyframe_insert("location",frame=n)
        st=empty((-.55,-.25,.64)); ball(.13,(0,0,.14),'#FFC62E',st,(1,.6,1)); pop(st,en(0,'realidad'))
        camera([(1,(.2,-2.6,1.05),(0,-.3,.8)),(n,(.5,-3.3,1.35),(.05,-.2,.95))],30)
    elif i==1:
        setup(n,'int'); room('#D8F0DA','#B9855A'); box((2.6,.7,1.0),(0,0,.5),'#F4EDE4',.04); box((2.7,.75,.06),(0,0,1.02),'#3FA34D',.02)
        cr=empty((0,-.05,1.05)); box((.5,.12,.32),(0,0,.16),'#FFC62E',.02,cr)
        for k,col in enumerate(('#E5202A','#3D7BE0','#3FA34D','#8C4FD0','#F26FA0','#F08A24')): cone(.025,.012,.12,(-.19+k*.075,0,.37),col,cr)
        box((.5,.08,.5),(1.2,2.85,3),'#3FA34D',.02); box((.15,.1,.4),(1.2,2.8,3),'#FFFFFF',0); box((.4,.1,.15),(1.2,2.8,3),'#FFFFFF',0)
        v=viejito((0,.9,0),0,'malo'); v.idle(n); v.pose(en(1,'receta'),armR=(-100,-10,0)); t=tono((-.4,-1.0,0),20,'nervioso'); t.idle(n,ph=1)
        camera([(1,(.9,-3.4,1.7),(0,0,1.2)),(n,(.4,-2.6,1.45),(0,0,1.15))],30)
    elif i==2:
        cuarto(n); mesita(0,-.1); papel(-.2,-.1); s=sofi((-.1,-.7,0),0,'feliz'); s.idle(n); crayon(s,'#6B3A1E'); p=en(2,'paf'); dibuja(s,1,p-6); s.face('susto',p+2)
        s.pose(p,armR=(-20,-14,0),armL=(-20,14,0)); s.pose(p+10,armR=(-120,-30,0),armL=(-120,30,0)); garabato(-.2,-.1,col='#6B3A1E',seed=2)
        c=pastel(.35,-.15); pop(c,p)
        camera([(1,(-.2,-2.2,1.25),(-.15,-.2,.75)),(p-4,(-.1,-2.0,1.2),(0,-.2,.8)),(p+6,(.3,-1.6,1.0),(.3,-.15,.75)),(n,(.8,-1.7,1.05),(.35,-.15,.75))],30)
    elif i==3:
        cuarto(n); mesita(1.2,.6); pastel(1.5,.55); p=en(3,'perrito'); s=sofi((-1.4,-.4,0),0,'feliz'); s.idle(n)
        d=perro((-.9,-.9,0),0); pop(d,p+4,.9); q=en(3,'desde')
        for f,x in ((q,-1.4),(n,1.4)): s.root.location=(x,-.4,0); s.root.keyframe_insert("location",frame=f); d.location=(x+.5,-.9,0); d.keyframe_insert("location",frame=f)
        for f in range(q,n,3):
            k=math.sin(f*.5)
            for j,sg in ((0,-1),(1,1)): s.legs[j].rotation_euler=(R(36*k*sg),0,0); s.legs[j].keyframe_insert("rotation_euler",frame=f)
            d.rotation_euler=(0,0,R(90)); d.keyframe_insert("rotation_euler",frame=f); d.location.z=.04*abs(k); d.keyframe_insert("location",index=2,frame=f)
        s.root.rotation_euler=(0,0,0); s.root.keyframe_insert("rotation_euler",frame=q-2); s.root.rotation_euler=(0,0,R(80)); s.root.keyframe_insert("rotation_euler",frame=q+4)
        camera([(1,(-1.0,-3.2,1.0),(-1.1,-.6,.55)),(q,(-.9,-3.0,1.0),(-1.0,-.6,.55)),(n,(1.2,-3.2,1.0),(1.3,-.6,.55))],30)
    elif i==4:
        cuarto(n,True); mesita(.4,.6); cr=box((.5,.12,.32),(.4,.5,.8),'#FFC62E',.02); t=tono((0,0,0),0,'malo'); p=en(4,'robó')
        t.walk(p,(-2.2,-.6,0),(.1,-.1,0)); t.pose(p,armR=(-10,-14,0)); t.pose(p+6,armR=(-80,-14,0))
        cr.keyframe_insert("location",frame=p+5); cr.parent=None; cr.location=(.4,.5,1.1); cr.keyframe_insert("location",frame=p+9); cr.location=(.25,-.2,1.25); cr.keyframe_insert("location",frame=n)
        t.root.keyframe_insert("location",frame=p+10); t.root.location=(-.6,-.5,0); t.root.keyframe_insert("location",frame=n)
        camera([(1,(-1.2,-4.0,1.4),(-1.2,0,.8)),(p,(-.2,-3.2,1.3),(.1,0,.8)),(n,(-.3,-2.8,1.2),(-.2,-.2,.8))],30)
    elif i==5:
        cuarto(n,True); mesita(0,-.1); papel(-.15,-.1); t=tono((-.1,-.7,0),0,'malo'); t.idle(n); crayon(t,'#3D8AA8'); dibuja(t,1,n,6); luz((-.2,-.6,1.2),35)
        p=en(5,'brazos'); t.face('feliz',p); t.pose(p+4,armL=(-30,60,0)); t.pose(p+20,armL=(-80,60,0))
        camera([(1,(.9,-2.6,1.3),(-.05,-.3,.8)),(n,(.4,-2.1,1.15),(-.05,-.3,.8))],30)
    elif i==6:
        cuarto(n,True); mesita(0,0); papel(0,0); C='#3D8AA8'
        ball(.03,(0,.06,.65),C,None,(1,1,.2)); tube([(0,.03,.646),(0,-.07,.646)],.006,C,None)
        tube([(0,.02,.646),(-.06,.05,.646),(-.1,0,.646),(-.15,.04,.646),(-.17,-.08,.646)],.005,C,None); tube([(0,.02,.646),(.07,.04,.646),(.1,-.02,.646),(.16,.03,.646),(.18,-.09,.646)],.005,C,None)
        tube([(0,-.07,.646),(-.04,-.12,.646)],.005,C,None); tube([(0,-.07,.646),(.05,-.12,.646)],.005,C,None); cone(.02,.02,.18,(.15,-.12,.66),C,rot=(R(90),0,R(30)))
        camera([(1,(0,-.55,1.15),(0,0,.64)),(n,(0,-.4,.98),(0,0,.64))],32)
    elif i==7:
        cuarto(n); t=tono((0,-.2,0),0,'susto'); espagueti(t); s=sofi((1.0,-.5,0),-25,'feliz'); s.idle(n,ph=2)
        for f in range(1,n,10): t.pose(f,armL=(20,30,0),armR=(-15,-30,0),body=(0,0,R(5))); t.pose(f+5,armL=(-15,10,0),armR=(20,-10,0),body=(0,0,R(-5)))
        p=en(7,'despertó'); camera([(1,(0,-2.4,.9),(0,-.2,.8)),(n,(.4,-3.4,1.1),(.3,-.2,.6))],30)
    elif i==8:
        cuarto(n); mesita(0,-.1); papel(-.15,-.1); s=sofi((-.1,-.7,0),0,'feliz'); crayon(s); t=tono((.9,-.3,0),-30,'llanto'); espagueti(t); t.idle(n)
        for f in range(1,n,24): s.pose(f,head=(0,R(12),0),armL=(-90,40,0)); s.pose(f+12,head=(0,R(-12),0))
        q=en(8,'guapo'); s.face('malo',q)
        camera([(1,(.2,-2.4,1.1),(.3,-.3,.8)),(n,(-.1,-1.8,1.0),(0,-.5,.85))],30)
    else:
        cuarto(n); mesita(0,.7); pastel(.3,.65); s=sofi((-.6,-.4,0),10,'feliz'); t=tono((.6,-.4,0),-10,'feliz'); espagueti(t); d=perro((0,-.9,0),0)
        s.idle(n); t.idle(n,ph=2)
        for f in range(1,n,12): s.pose(f,armR=(-160,-20,0)); s.pose(f+6,armR=(-140,-40,0)); t.pose(f,armL=(-150,30,0)); t.pose(f+6,armL=(-110,30,0))
        camera([(1,(0,-2.6,1.0),(0,-.4,.75)),(n,(0,-4.2,1.5),(0,-.2,.85))],30)
correr(sc)
