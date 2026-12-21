import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klib import *
def rosa(loc=(0,0,0),rot=0,face='triste'): return abuela(loc,rot,face,'#3D6FA8',1)
def hijo(loc=(0,0,0),rot=0,face='feliz'): return joven(loc,rot,face,'#C8643A')
def lucecitas(n,a,b,k=5,per=34,seed=0,r=.11,dur=70,f0=1):
    LM=mat('#FFC04A',.5,5)
    rnd=random.Random(seed)
    for j in range(k):
        st=f0+rnd.randint(0,per)
        while st<n:
            o=ball(r*rnd.uniform(.7,1.2),a,'#FFD27A',seg=12); o.data.materials[0]=LM; jx,jy=rnd.uniform(-.6,.6),rnd.uniform(-.6,.6)
            o.scale=(0,0,0); o.location=(a[0]+jx,a[1]+jy,a[2]); o.keyframe_insert("scale",frame=max(1,st-1)); o.keyframe_insert("location",frame=st)
            o.scale=(1,1,1); o.keyframe_insert("scale",frame=st+6); o.location=(b[0]+jx*2,b[1]+jy*2,b[2]); o.keyframe_insert("location",frame=st+dur)
            o.scale=(0,0,0); o.keyframe_insert("scale",frame=st+dur+4); st+=per*k//2+rnd.randint(0,10)
def pueblo(n,rosa_luz=False):
    setup(n,'noche'); town(); luz((0,-8,4),160,(1,.85,.6))
    for sx in(-1,1):
        for y in range(-24,31,6):
            if sx<0 and y==-6 and not rosa_luz: continue
            lucecitas(n,(sx*6.2,y,4.4),(sx*5.5,y,15),5,30,int(y*7+sx*3),.3,90)
def sc(i,n):
    if i==0:
        pueblo(n); camera([(1,(0,-14,2.2),(0,-2,4.5)),(n,(0,-20,8),(0,2,6))],30)
    elif i==1:
        pueblo(n); camera([(1,(-2,-13,1.8),(6,-6,4.5)),(n,(-2.4,-11,1.8),(6,0,5.5))],28)
    elif i==2:
        pueblo(n); camera([(1,(2.5,-14,2),(-6.5,-6,4)),(n,(2,-11.5,1.9),(-6.8,-6,3.2))],28)
    elif i==3:
        casa(n,pared='#B8C4D8'); mesa(plato2=False); r=rosa((-1.25,-.2,.1),45,'triste'); silla(-1.3,-.15,45); sentado(r); r.pose(1,head=(14,0,0))
        camera([(1,(.6,-4.2,1.6),(-1,0,1.2)),(n,(-.1,-3.1,1.45),(-1.1,0,1.2))],33)
    elif i==4:
        setup(n,'noche'); town(); vs=[]
        for j,(y,t) in enumerate(((-7.3,'#C8302A'),(-6.1,'#5DBB46'),(-4.9,'#8C4FD0'))):
            v=mujer((-4.6,y,-.33),-90,'triste',t,('#3A2418','#E4E0DC','#22161A')[j],('largo','chongo','largo')[j]); manos(v); vs.append(v)
        lucecitas(n,(-4.6,-6.1,1.6),(-6.6,-6.1,2.2),4,24,3,.1,40,int(n*.4)); luz((-4.6,-6,2.4),60,(1,.85,.5))
        camera([(1,(-.6,-10.5,1.8),(-5.2,-6,1.2)),(n,(-1.6,-8.4,1.5),(-5,-6.1,1.1))],32)
    elif i==5:
        casa(n,pared='#C8CDE0'); r=rosa((0,-.2,-.33),0,'triste'); p=en(5,"juntó"); r.face('llanto',p); r.pose(p,armL=(0,14,0),armR=(0,-14,0)); manos(r,p+12)
        lucecitas(n,(0,2.8,2.3),(0,-.3,1.3),5,20,5,.09,45); luz((0,1,2.6),40,(1,.85,.5)); l=luz((0,-.8,1.8),0,(1,.85,.5)); l.keyframe_insert("energy",frame=p); l.energy=90; l.keyframe_insert("energy",frame=p+20)
        camera([(1,(.3,-3.4,1.4),(0,0,1.15)),(n,(.1,-2.5,1.3),(0,-.1,1.15))],32)
    elif i==6:
        pueblo(n,True); p=en(6,"subió")
        o=ball(.6,(-6.8,-6,4.4),'#FFE9A8'); o.data.materials[0]=mat('#FFD070',.4,8); o.scale=(0,0,0); o.keyframe_insert("scale",frame=1); o.scale=(1,1,1); o.keyframe_insert("scale",frame=12); o.keyframe_insert("location",frame=12); o.location=(-6.8,-6,13); o.keyframe_insert("location",frame=p+60)
        camera([(1,(1,-17.5,1.8),(-6,-6,6)),(n,(1,-18.5,1.8),(-6,-6,8))],22)
    elif i==7:
        casa(n,False,'#F0D8B8'); puerta(1.6,2.75,True); h=hijo((1.6,2.2,0),180,'llanto'); h.idle(n); r=rosa((0,0,0),0,'llanto'); r.walk(int(n*.7),(-1.4,-.6,0),(.9,1.5,0)); r.root.rotation_euler[2]=R(150); r.pose(int(n*.7),armL=(-90,40,0),armR=(-90,-40,0))
        camera([(1,(-1.6,-3.6,1.6),(1.2,1.6,1.3)),(n,(-.6,-2.4,1.5),(1.3,1.8,1.4))],33)
    else:
        casa(n,False,'#F0D8B8'); r=rosa((-.45,-1,0),15,'feliz'); h=hijo((.5,-1.05,0),-15,'feliz'); r.idle(n); h.idle(n,ph=2); h.pose(1,armR=(-60,-30,0)); lucecitas(n,(0,-1,.5),(0,-1,3.5),4,30,9,.07,60)
        camera([(1,(.2,-3.8,1.5),(0,-1,1.2)),(n,(.3,-5.4,1.8),(0,-1,1.3))],34)
correr(sc)
