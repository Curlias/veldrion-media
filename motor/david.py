import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *
def david(loc=(0,0,0),rot=0,face='feliz'):
    return vestir(Char(loc,rot,skin='#D9A074',hair='#7A3F1A',style='fleco',face=face,scale=.9),'#F0E2C4','#B5532E')
def goliat(loc=(0,0,0),rot=0,face='malo',k=1.95):
    c=vestir(Char(loc,rot,skin='#C98B5E',shirt='#8E6B2E',pants='#4A3A2A',hair='#22161A',face=face,scale=k),'#9A7A3A','#5A3A1E',barba='#22161A')
    H=c.head; ball(.51,(0,.07,.58),'#B98A2E',H,(1.04,.94,.85),rough=.25); cone(.04,.02,.4,(0,.05,1.05),'#B98A2E',H); ball(.16,(0,.1,1.2),'#C8302A',H,(.5,1.8,.8))
    ball(.36,(0,-.02,.22),'#B98A2E',c.body,(1.02,.86,1.1),rough=.25)
    a=c.arms[1]; cone(.035,.035,2.6,(0,-.1,-.1),'#6B4020',a); cone(.1,.005,.35,(0,-.1,1.35),'#C9CDD6',a)
    e=c.arms[0]; cone(.42,.42,.08,(-.08,-.22,-.35),'#8A2A22',e,(R(90),0,0),seg=36); ball(.12,(-.08,-.28,-.35),'#C9A24A',e)
    return c
def ejercito(n,y,face='susto',sd=3,sep=1.15,rot=0):
    random.seed(sd); o=[]
    for i in range(n):
        c=vestir(Char(((i-(n-1)/2)*sep,y+random.uniform(-.2,.2),0),rot+random.uniform(-8,8),skin=random.choice(('#D9A074','#C98B5E','#F2B98F')),hair='#22161A',face=face),random.choice(('#4A6FA5','#5B7F9A','#3F5F8A')),'#6B4020',barba=random.choice((None,'#3A2418','#22161A')))
        ball(.5,(0,.08,.6),'#9AA0AA',c.head,(1.04,.95,.8),rough=.3); o.append(c)
    return o
def rey(loc,rot,face='nervioso'):
    c=vestir(Char(loc,rot,skin='#D9A074',hair='#3A2418',face=face,scale=1.15),'#6A2C8C','#E0B23A',barba='#3A2418'); cone(.4,.46,.24,(0,.03,.86),'#F2C230',c.head,seg=8); return c
def oveja(x,y):
    e=empty((x,y,0)); ball(.35,(0,0,.45),'#FFFFFF',e,(.9,1.2,.9),rough=1); ball(.17,(0,-.45,.55),'#3A3038',e)
    for a in (-.15,.15):
        for b in (-.2,.2): cone(.05,.05,.3,(a,b,.15),'#3A3038',e)
def campo():
    desierto()
    for x,y,c in ((-7,9,'#C8744A'),(-11,13,'#E0D0B0'),(8,11,'#4A6FA5'),(12,16,'#C8744A')): tienda(x,y,c)
def giro(c,f0,f1,v=26):
    a=c.arms[1]; h=empty((0,0,-.42),a); tube([(0,0,0),(0,0,-.55)],.02,'#6B4020',h); ball(.09,(0,0,-.58),'#8C8A94',h)
    c.pose(f0,armR=(-170,-12,0)); c.pose(f1,armR=(-170,-12,0))
    for f in range(f0,f1+1,2): h.rotation_euler=(R(70),0,R(f*v)); h.keyframe_insert("rotation_euler",frame=f)
    h.scale=(1,1,1); h.keyframe_insert("scale",frame=f1-1); h.scale=(.001,)*3; h.keyframe_insert("scale",frame=f1); c.pose(f1+6,armR=(-60,-12,0)); return h
def sc(i,n):
    if i in(4,5): setup(n,'int')
    elif i in(11,12): setup(n,'tarde')
    else: setup(n)
    if i not in(4,5): campo()
    if i==0:
        g=goliat((0,1,0)); g.idle(n); vivos(ejercito(5,-3.2,rot=180,sd=2),n)
        camera([(1,(3,-14,6),(0,0,1.6)),(n,(.5,-8.6,1.1),(0,0,2.1))],32)
    elif i==1:
        g=goliat(); g.idle(n); s=ejercito(1,-.2)[0]; s.root.location.x=1.75; s.idle(n); p=en(1,"metros"); s.pose(p,head=(0,0,0)); s.pose(p+8,head=(-25,0,25))
        camera([(1,(-1.4,-5,.4),(.4,0,.8)),(p,(-.6,-7,.8),(.5,0,2.0)),(n,(-.3,-7.6,1.2),(.5,0,2.0))],32)
    elif i==2:
        g=goliat(); g.idle(n); g.pose(6,armR=(0,-14,0)); g.pose(18,armR=(-150,-20,0)); p=en(2,"cada"); p=max(p,int(n*.66))
        vivos(ejercito(4,-7,sd=6,face='susto'),n); camera([(1,(.6,-5.6,1),(0,0,2.5)),(p-1,(.4,-5.0,1),(0,0,2.6)),(p,(.5,-11.6,1.5),(0,-7,1.2)),(n,(-.5,-11.2,1.5),(0,-7,1.2))],32)
    elif i==3:
        d=david((0,0,0)); d.walk(n,(0,1.5,0),(0,-2.5,0)); ball(.3,(.0,-.05,-.5),'#C9A06A',d.arms[0]); 
        for x,y in ((-1.4,.4),(1.5,1),(-1.9,2.4),(1.2,-1.2)): oveja(x,y)
        camera([(1,(1.5,-5,1.6),(0,.8,1)),(n,(-.6,-6.8,1.4),(0,-2.2,1))],34)
    elif i==4:
        room('#C89A6A','#8A6A4A'); r=rey((.75,.4,0),-25); r.idle(n); d=david((-.65,0,0),28); d.idle(n); p=en(4,"contest"); d.pose(2,armL=(0,14,0)); d.pose(12,armL=(-110,14,0)); d.pose(p,armL=(0,14,0)); r.pose(p,armL=(0,14,0)); r.pose(p+8,armL=(-85,14,0))
        camera([(1,(-.7,-4.2,1.3),(-.5,0,1.05)),(p-1,(-.6,-3.9,1.3),(-.4,0,1.05)),(p,(.6,-4.4,1.6),(.6,.4,1.4)),(n,(.5,-4.1,1.6),(.6,.4,1.4))],34)
    elif i==5:
        room('#C89A6A','#8A6A4A'); d=david((0,0,0),0,'nervioso'); p=en(5,"así"); q=empty((0,0,0),d.body)
        ball(.5,(0,0,.1),'#9AA0AA',q,(1.05,.95,1.25),rough=.25); h=empty((0,0,.58),q); ball(.62,(0,.03,.62),'#9AA0AA',h,(1.05,1,.8),rough=.25); ball(.16,(0,0,1.2),'#C8302A',h,(.5,1.8,.8))
        for f in range(1,p,10): d.pose(f,body=(0,8,0)); d.pose(f+5,body=(0,-8,0))
        d.pose(p,body=(0,0,0)); q.keyframe_insert("location",frame=p); q.keyframe_insert("rotation_euler",frame=p); q.location=(2.2,0,-.1); q.rotation_euler=(0,1.6,0); q.keyframe_insert("location",frame=p+12); q.keyframe_insert("rotation_euler",frame=p+12); d.face('feliz',p+8)
        camera([(1,(.5,-5.2,1.5),(0,0,1.05)),(n,(0,-4.2,1.4),(0,0,1.05))],34)
    elif i==6:
        box((3.2,60,.06),(0,0,.0),'#4FB3E8',0,rough=.1); d=david((1.0,-.2,0),50); d.pose(1,body=(28,0,0),armL=(-60,0,0),armR=(-60,0,0)); d.pose(n,body=(40,0,0),armL=(-80,0,0),armR=(-75,0,0))
        for k in range(5): ball(.12,(-.35+k*.22,-1.2-.1*(k%2),.1),('#8C8A94','#A8A4A0','#77757F')[k%3],None,(1.2,1,.75))
        for k in range(14): roca((-1)**k*1.9,-5+k,.3,'#9A8A78')
        camera([(1,(-1.2,-5.2,2),(.5,-.4,.8)),(n,(-.9,-4.6,1.7),(.5,-.6,.5))],34)
    elif i==7:
        g=goliat((.6,2.2,0),-8,'feliz'); g.idle(n); d=david((-.6,-1.8,0),165,'nervioso'); d.idle(n)
        for f in range(2,n,12): g.pose(f,body=(-8,0,0)); g.pose(f+6,body=(4,0,0))
        camera([(1,(-1.8,-6.5,.8),(.1,0,1.9)),(n,(-1.2,-5.6,.6),(.2,0,2.1))],30)
    elif i==8:
        d=david((0,-2,0),0,'malo'); goliat((.3,6,0),180); p=en(8,"yo"); d.pose(p-4,armR=(0,-14,0)); d.pose(p+6,armR=(-172,-8,0)); d.idle(n)
        camera([(1,(.9,-5.2,1.2),(0,-2,1.1)),(p,(.4,-4.6,1),(0,-2,1.2)),(n,(.1,-4.3,.7),(0,-2,1.45))],32)
    elif i==9:
        p=en(9,"soltó"); d=david((0,0,0),180,'malo'); d.walk(n,(-.4,-6,0),(-.3,-1.5,0)); d.root.rotation_euler=(0,0,R(180)); giro(d,10,p); g=goliat((0,4,0)); st=ball(.12,(0,0,-5),'#77757F')
        for f,l in ((1,(0,0,-5)),(p-1,(0,0,-5)),(p,(-.6,-2.8,2.2)),(min(n,p+9),(0,3.1,3.5))): st.location=l; st.keyframe_insert("location",frame=f)
        camera([(1,(1.6,-10.5,2),(0,-2,1.6)),(n,(.8,-6.2,1.6),(0,2,1.9))],30)
    elif i==10:
        g=goliat((0,1,0),0,'susto'); p=en(10,"cayó"); g.root.keyframe_insert("rotation_euler",frame=max(2,p-10)); g.root.rotation_euler=(R(88),0,0); g.root.location.z=.5; g.root.rotation_euler=(R(-88),0,0); g.root.keyframe_insert("rotation_euler",frame=p+4)
        b=ball(.16,(0,-.44,.68),'#E0533A',g.head,(1,.4,1)); vivos(ejercito(5,7,sd=8,face='susto'),n); d=david((-1.6,-2.4,0),150); d.idle(n)
        camera([(1,(1,-8,1.6),(0,1,2.2)),(p,(1.2,-8.4,2),(0,2,1.8)),(n,(2.2,-8.4,3.2),(0,2.5,.9))],30)
    elif i==11:
        d=david((-.5,-2,0),170); d.idle(n); g=goliat((.4,5,0)); g.idle(n); camera([(1,(-2.4,-5.5,.5),(0,1,1.7)),(n,(-.6,-5.2,.8),(.1,1.5,1.9))],30)
    else:
        d=david((0,-2,0),0); d.idle(n); d.pose(4,armR=(0,-14,0)); d.pose(14,armR=(-95,6,0)); camera([(1,(.8,-6.4,1.5),(0,-2,1.1)),(n,(0,-5,1.3),(0,-2,1.1))],35)
correr(sc)
