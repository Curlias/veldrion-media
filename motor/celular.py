import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klib import *
GR='#9A9A9A'
L=dict(skin='#D9A075',shirt='#F08A25',pants='#3A4661',hair='#3A2419')
def blanco(c,h):
    for g in c.legs:
        for o in g.children:
            if o.data.materials[0].name.startswith('#FFFFFF'): o.data.materials[0]=mat(h)
def lalo(loc=(0,0,0),rot=0,face='feliz'):
    c=Char(loc,rot,style='fleco',face=face,scale=.95,**L); blanco(c,'#FFFFFE'); return c
def fono(c,glow=True):
    p=box((.17,.03,.28),(0,-.06,-.5),'#22222A',.02,c.arms[1]); 
    if glow: box((.14,.01,.24),(0,-.08,-.5),'#8FD0FF',.005,c.arms[1]).data.materials[0]=mat('#8FD0FF',.3,2.5)
    return p
def mirando(c,f=1): c.pose(f,armL=(-70,20,0),armR=(-72,-12,0),head=(28,0,0))
def gris(hexes,f0,f1,inv=False):
    for h in hexes:
        b=mat(h).node_tree.nodes["Principled BSDF"].inputs["Base Color"]; c0=(*lin(h),1); c1=(*lin(GR),1)
        a,z=(c1,c0) if inv else (c0,c1); b.default_value=a; b.keyframe_insert("default_value",frame=f0); b.default_value=z; b.keyframe_insert("default_value",frame=f1)
def yagris(hexes):
    for h in hexes: mat(h).node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(*lin(GR),1)
TODO=['#FFFFFE',L['pants'],L['shirt'],L['skin'],L['hair']]
def estatua(x,y,rot=0,seed=0,base=True,k=1):
    random.seed(seed); c=Char((x,y,.3 if base else 0),rot,skin=GR,shirt='#8E8E8E',pants='#848484',hair='#7A7A7A',style=random.choice(('fleco','largo','chongo')),face=random.choice(('feliz','nervioso','susto')),scale=k*random.uniform(.9,1.1))
    fono(c,False); mirando(c)
    if base: box((1.0,1.0,.3),(x,y,.15),'#B5B0A8',.03)
    return c
def plaza(n,cielo='dia'):
    setup(n,cielo); town()
def sc(i,n):
    if i==0:
        plaza(n); [estatua(x,y,r,s) for x,y,r,s in ((-1.6,-4,15,1),(1.7,-3,-20,2),(-1.2,1,10,3))]
        H=['#5DBB47','#2B3A68','#F2B98E','#4A2A19']; c=Char((0,0,0),0,skin=H[2],shirt=H[0],pants=H[1],hair=H[3],style='gorra'); blanco(c,'#FFFFFD'); fono(c); p=en(0,'estatua')
        c.walk(p-4,(0,-3,0),(0,-8,0)); mirando(c,1)
        for f in range(1,p-4,3): c.pose(f,armL=(-70,20,0),armR=(-72,-12,0))
        gris(H+['#FFFFFD'],p-4,p+8); c.face('susto',p-2)
        camera([(1,(.6,-12.5,1.6),(0,-4,1.3)),(p,(.4,-11.2,1.6),(0,-7.6,1.3)),(n,(.9,-10.6,1.5),(0,-8,1.3))],33)
    elif i==1:
        plaza(n); k=0
        for y in (-6,-3,0,3):
            for x in (-1.6,0,1.6): estatua(x+random.uniform(-.2,.2),y,random.uniform(-25,25),k); k+=1
        camera([(1,(3.5,-14,4.5),(0,-1,1)),(n,(1.4,-11,2.6),(0,-3,1.2))],30)
    elif i==2:
        plaza(n); m=estatua(0,-6,0,7); ball(.4,(0,.1,.15),'#E8E8E8',m.head,(1.1,.9,.4)); ball(.09,(-.1,.05,1.05),'#5A4A3A',m.head); ball(.05,(-.1,-.04,1.08),'#F08A24',m.head,(.6,1,.6))
        c=empty((0,0,0)); camera([(1,(.8,-10.5,1.8),(0,-6,1.6)),(n,(.3,-8.4,2.0),(0,-6,1.85))],34)
    elif i==3:
        plaza(n); c=lalo((0,-8,0),0,'malo'); c.idle(n); estatua(-1.8,-5,20,4)
        for f in range(10,n,14): c.pose(f,head=(0,0,18)); c.pose(f+7,head=(0,0,-18))
        c.pose(1,armL=(-80,60,0),armR=(-80,-60,0))
        camera([(1,(.6,-11.6,1.6),(0,-8,1.3)),(n,(.3,-10.6,1.5),(0,-8,1.3))],34)
    elif i==4:
        plaza(n,'tarde'); c=lalo((0,0,0),0,'feliz'); fono(c); c.walk(n,(0,-2,0),(0,-7,0)); 
        for f in range(1,n,3): mirando(c,f)
        estatua(-1.9,-6,15,5); estatua(1.9,-3,-15,6)
        camera([(1,(.4,-6.2,1.4),(0,-2,1.0)),(n,(.4,-10.4,1.4),(0,-7,1.0))],30)
    elif i==5:
        plaza(n,'tarde'); c=lalo((0,0,0),0,'feliz'); fono(c); a=en(5,'paso'); b=en(5,'dos'); q=en(5,'tenis')
        for f in range(1,n,4): mirando(c,f)
        for f0,y0,y1 in ((a,-5,-5.5),(b,-5.5,-6)):
            c.root.location=(0,y0,0); c.root.keyframe_insert("location",frame=f0); c.root.location=(0,y1,0); c.root.keyframe_insert("location",frame=f0+12)
            c.legs[0].rotation_euler=(R(30),0,0); c.legs[0].keyframe_insert("rotation_euler",frame=f0+6); c.legs[0].rotation_euler=(0,0,0); c.legs[0].keyframe_insert("rotation_euler",frame=f0+12)
        gris(['#FFFFFE'],q,q+20)
        camera([(1,(.6,-9.4,1.4),(0,-5.5,1.0)),(q-8,(.4,-8.4,.7),(0,-6,.35)),(n,(.4,-8.4,.55),(0,-6,.15))],32)
    elif i==6:
        plaza(n,'tarde'); c=lalo((0,-6,0),0,'susto'); fono(c); yagris(['#FFFFFE']); mirando(c,1); a=en(6,'rodillas'); b=en(6,'panza')
        gris([L['pants']],a,a+20); gris([L['shirt']],b,b+20); c.pose(b+10,armL=(-60,20,0)); c.pose(n,armL=(-64,20,0))
        camera([(1,(.3,-8,.6),(0,-6,.5)),(b,(.4,-8.6,1.0),(0,-6,.9)),(n,(.4,-9.4,1.5),(0,-6,1.2))],32)
    elif i==7:
        plaza(n,'tarde'); c=lalo((0,-6,0),0,'susto'); fono(c); yagris(['#FFFFFE',L['pants'],L['shirt']]); mirando(c,1)
        a=abuela((0,-9.4,0),180,'malo','#C8643A'); p=en(7,'lalo')
        for f in range(p-10,n,10): a.pose(f,armR=(-160,-20,0),armL=(-150,20,0)); a.pose(f+5,armR=(-130,-30,0),armL=(-120,30,0))
        a.pose(1,armR=(0,-14,0),armL=(0,14,0))
        camera([(1,(1.2,-3.2,1.9),(0,-8,1.3)),(n,(.9,-4.4,1.7),(0,-8.6,1.2))],30)
    elif i==8:
        plaza(n,'tarde'); c=lalo((0,-6,0),0,'susto'); f0=fono(c); yagris(['#FFFFFE',L['pants'],L['shirt']]); mirando(c,1)
        c.pose(11,head=(28,0,0),armL=(-70,20,0),armR=(-72,-12,0)); c.pose(24,head=(-6,0,0),armL=(-10,14,0),armR=(-15,-14,0)); c.face('feliz',30)
        g=en(8,'gris'); gris([L['shirt']],g,g+15,True); gris([L['pants']],g+15,g+32,True); gris(['#FFFFFE'],g+32,g+46,True)
        camera([(1,(.4,-8.6,1.4),(0,-6,1.25)),(n,(.6,-9.6,1.3),(0,-6,.9))],32)
    else:
        plaza(n); c=lalo((0,0,0),0,'feliz'); s=en(9,'detente'); c.walk(s,(0,-3,0),(0,-7,0))
        for f in range(s,n,12): c.pose(f,armR=(-160,-20,0)); c.pose(f+6,armR=(-130,-40,0))
        estatua(-1.7,-6.5,15,9); estatua(1.8,-5,-20,10)
        camera([(1,(.5,-11.6,1.5),(0,-5,1.2)),(n,(.6,-12.4,1.7),(0,-7,1.2))],32)
correr(sc)
