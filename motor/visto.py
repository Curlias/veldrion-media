import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
def memo(loc=(0,-6,0),rot=0,face='nervioso'): return Char(loc,rot,skin='#D9A074',shirt='#2F9B8F',pants='#3A4660',hair='#22161A',style='fleco',face=face,scale=1)
def cel(c): c.pose(1,armR=(-70,-15,0)); return box((.14,.05,.26),(0,-.12,-.5),'#22222A',.03,c.arms[1])
def sc(i,n):
    if i==0:
        calle(n); m=memo(face='nervioso'); m.idle(n); visto(m,2,8)
        a=Char((-1.5,-7,0),25,shirt='#E8604A',style='largo',hair='#3A2418',face='feliz'); b=nino((1.4,-7.2,0),-25,'feliz','#F5C518')
        senala(a,1,1); risa(a,10,n); senala(b,1,-1); risa(b,13,n)
        camera([(1,(.3,-10.6,2.2),(0,-6,2.3)),(n,(.3,-9.0,2.2),(0,-6,2.4))],30)
    elif i==1:
        calle(n); m=memo(face='susto'); m.idle(n); cel(m); e=visto(m,4,2)
        q=en(1,'contestas'); m.face('feliz',q)
        for o in e: o.keyframe_insert("scale",frame=q); o.scale=(0,0,0); o.keyframe_insert("scale",frame=q+6)
        camera([(1,(.2,-9.6,2.0),(0,-6,2.0)),(n,(.2,-9.0,2.1),(0,-6,2.2))],30)
    elif i==2:
        calle(n); m=memo(face='nervioso'); m.idle(n); cel(m)
        for k,w in enumerate(('novia','mamá','familia')): visto(m,en(2,w),2,dz=k*.32)
        camera([(1,(.6,-9.6,1.9),(0,-6,2.1)),(n,(.4,-10.6,2.3),(0,-6,2.8))],30)
    elif i==3:
        calle(n); m=memo(face='triste'); m.idle(n); visto(m,1,14)
        g=[nino((-1.3,-7.4,0),25,'feliz','#F26FA0',.62,'largo'),nino((1.3,-7.3,0),-25,'feliz','#5DBB46')]
        for k,c in enumerate(g): c.idle(n,ph=k); senala(c,1,1 if k==0 else -1); risa(c,8+k*3,n)
        camera([(1,(.3,-10.5,2.4),(0,-6,2.8)),(n,(.3,-12.5,2.6),(0,-6,3.0))],30)
    elif i==4:
        calle(n); m=memo((.7,-6,0),-30,'susto'); m.idle(n); visto(m,1,10)
        ab=abuela((-.8,-6.4,0),40,'triste'); ab.idle(n,ph=1); ab.pose(1,armR=(-40,-20,0)); p=en(4,'abuelita')
        camera([(1,(-.6,-10.6,1.9),(0,-6.2,1.9)),(n,(-.4,-9.8,1.9),(0,-6.2,2.0))],30)
    elif i==5:
        calle(n); m=memo((.7,-6,0),-30,'susto'); m.idle(n); ph=cel(m); e=visto(m,1,10)
        for f in range(1,n,4): m.pose(f,armR=(-75,-15,0),armL=(-70,30,0)); m.pose(f+2,armR=(-68,-15,0),armL=(-64,30,0))
        q=en(5,'contestó')
        for k,o in enumerate(e): g=q+k*3; o.keyframe_insert("scale",frame=g); o.scale=(0,0,0); o.keyframe_insert("scale",frame=g+4)
        m.face('feliz',q+30)
        ab=abuela((-.8,-6.4,0),40,'triste'); ab.idle(n,ph=1); ab.face('feliz',q+30)
        camera([(1,(.6,-9.6,2.0),(.2,-6.1,2.0)),(n,(.2,-10.4,2.0),(0,-6.2,1.8))],30)
    else:
        calle(n,'tarde'); m=memo((.5,-6,0),-20,'feliz'); m.idle(n); ab=abuela((-.6,-6.2,0),25,'feliz'); ab.idle(n,ph=1)
        m.pose(1,armL=(-80,60,0)); ab.pose(1,armR=(-80,-60,0))
        a=Char((-2,-7,0),25,shirt='#E8604A',style='largo',hair='#3A2418',face='feliz'); a.idle(n); senala(a,1,1)
        camera([(1,(.2,-9.2,1.8),(0,-6,1.6)),(n,(.4,-11.5,2.2),(0,-6,1.5))],30)
correr(sc)
