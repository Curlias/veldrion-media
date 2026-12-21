import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *
def carmen(loc=(0,0,0),rot=0,face='triste',k=1):
    c=vestir(Char(loc,rot,skin='#E0AC82',hair='#C9C4C2',style='chongo',face=face,scale=k,glasses=True),'#8E5AA8','#F4EDE4')
    ball(.34,(0,.02,.4),'#E8A0B4',c.body,(1.12,.95,.5)); box((.36,.04,.5),(0,-.36,-.2),'#F4EDE4',.02,c.body,(R(-10),0,0)); return c
def luis(loc=(0,0,0),rot=0,face='triste'):
    return Char(loc,rot,skin='#E0AC82',shirt='#4F7F6A',pants='#3A4660',hair='#2A1A12',style='fleco',face=face,scale=1.12)
def vecina(loc,rot,t,h,st):
    return vestir(Char(loc,rot,skin='#C98B5E',hair=h,style=st,face='malo'),t,'#F4EDE4')
def luz(loc,e,c=(1,.72,.42),r=.5):
    l=bpy.data.lights.new("p",'POINT'); l.color=c; l.energy=e; l.shadow_soft_size=r; o=bpy.data.objects.new("p",l); o.location=loc; bpy.context.scene.collection.objects.link(o); return l
def cruz(x,y,z,s=1):
    box((.09*s,.06,.6*s),(x,y,z),'#7B4A2B',.02); box((.36*s,.06,.09*s),(x,y,z+.1*s),'#7B4A2B',.02)
def reloj(x,y,z,s=.42):
    cone(s,s,.1,(x,y,z),'#7B4A2B',rot=(R(90),0,0),seg=48); cone(s*.86,s*.86,.12,(x,y,z),'#FFF8EA',rot=(R(90),0,0),seg=48)
    for q in range(12): a=q*math.pi/6; box((.03,.02,.07),(x+s*.72*math.sin(a),y-.07,z+s*.72*math.cos(a)),'#2A2230',0,None,(0,a,0))
    box((.05*s*2,.02,s*.45),(x,y-.08,z-s*.2),'#2A2230',.005); box((.035*s*2,.02,s*.65),(x,y-.09,z+s*.3),'#C8302A',.005)
def plato(x,y,z=.86,lleno=True,parent=None):
    cone(.17,.27,.05,(x,y,z),'#FFFFFF',parent,seg=40)
    if lleno: ball(.17,(x,y,z+.03),'#C8643A',parent,(1,1,.35)); ball(.07,(x+.06,y-.05,z+.08),'#E8C25A',parent); ball(.05,(x-.07,y,z+.08),'#5DA84F',parent)
def mesa(n=None,plato2=True):
    cone(1.05,1.05,.08,(0,0,.8),'#A86B3C',seg=48); cone(.12,.2,.78,(0,0,.4),'#7B4A2B'); cone(1.07,1.07,.02,(0,0,.845),'#F3E3E8',seg=48)
    plato(-.55,-.25); 
    if plato2: plato(.55,-.25,lleno=False)
    cone(.05,.05,.28,(0,.15,1.0),'#FFF6DC'); v=ball(.06,(0,.15,1.2),'#FFD070',sc=(.7,.7,1.5)); v.data.materials[0]=mat('#FFC050',.5,8); luz((0,.1,1.45),28)
def silla(x,y,rot=0):
    e=empty((x,y,0)); e.rotation_euler=(0,0,R(rot)); box((.55,.55,.08),(0,0,.5),'#8A5528',.03,e); box((.55,.07,.75),(0,.26,.9),'#8A5528',.03,e)
    for a in(-.22,.22):
        for b in(-.22,.22): box((.06,.06,.5),(a,b,.25),'#8A5528',.01,e)
def casa(n,noche=True,pared='#E9C9A0'):
    setup(n,'noche' if noche else 'int'); room(pared,'#A9714A')
    if noche: luz((0,-1.2,4),240); luz((2.6,-3,2.2),70,(.5,.6,1))
    cruz(-1.35,2.86,3.1,1.3)
    box((1.3,.06,.95),(0,2.88,2.3),'#8A5528',.03); box((1.12,.08,.78),(0,2.86,2.3),'#BFD8E8',.02); ball(.16,(-.16,2.8,2.35),'#C9C4C2',None,(1,.3,1)); ball(.15,(.2,2.8,2.3),'#2A1A12',None,(1,.3,1)); ball(.13,(-.16,2.76,2.31),'#E0AC82',None,(1,.3,1)); ball(.12,(.2,2.76,2.26),'#E0AC82',None,(1,.3,1))
def puerta(x,y,abierta=False):
    box((1.7,.2,3.2),(x,y,1.6),'#6B4020',.04); box((1.45,.24,3),(x,y,1.5),'#20304E' if abierta else '#A8683A',.03)
    if not abierta: ball(.07,(x+.55,y-.16,1.4),'#FFD24A')
def asientos():
    box((6,12,.1),(0,0,-.05),'#5A6478',0); box((.2,14,5),(1.9,0,2),'#C9D2DC',.02); box((6,.2,6),(0,3.2,2.5),'#C9D2DC',0)
    for y in (-1.6,.2,2):
        box((.06,1.3,1.3),(1.78,y,2.0),'#FFB070',.1)
        if y<0: continue
        box((1.2,.75,.2),(1,y,.55),'#B5303A',.08); box((1.2,.2,1.3),(1,y+.42,1.15),'#B5303A',.1); box((1.2,.75,.2),(-1.6,y,.55),'#B5303A',.08); box((1.2,.2,1.3),(-1.6,y+.42,1.15),'#B5303A',.1)
def sentado(c):
    for h in c.legs: h.rotation_euler=(R(-85),0,0)

def mujer(loc=(0,0,0),rot=0,face='triste',t='#D9577A',h='#3A2418',st='largo',k=1):
    c=vestir(Char(loc,rot,skin='#D9A074',hair=h,style=st,face=face,scale=k),t,'#F4EDE4'); return c
def nino(loc,rot,face='triste',s='#5DBB46',k=.62,st='fleco'):
    return Char(loc,rot,skin='#D9A074',shirt=s,pants='#3A4660',hair='#3A2418',style=st,face=face,scale=k)
def viejito(loc=(0,0,0),rot=0,face='feliz',k=1):
    c=Char(loc,rot,skin='#E0AC82',shirt='#8A6A4A',pants='#5A4A3A',hair='#E4E0DC',style='fleco',face=face,scale=k)
    ball(.28,(0,-.2,.07),'#F2EFEA',c.head,(1.05,.7,.8)); cone(.62,.6,.04,(0,0,.78),'#C9A86A',c.head,seg=40); cone(.36,.3,.3,(0,.02,.93),'#C9A86A',c.head,seg=40); return c
def brillo(c,e=170):
    l=luz((0,0,0),e,(1,.9,.6),.6); o=[q for q in bpy.data.objects if q.data==l][0]; o.parent=c.root; o.location=(0,.9,1.9); o2=luz((0,0,0),e*.35,(1,.9,.6)); q=[x for x in bpy.data.objects if x.data==o2][0]; q.parent=c.root; q.location=(0,-1.2,1.6)
def caja(x,y,z=.3,s=.6): box((s,s,s*.8),(x,y,z),'#C9975A',.02); box((s*1.02,.1,s*.82),(x,y,z),'#E6C48A',.005)
def cama(x,y,c='#E8A0B4'):
    box((1.3,2.4,.4),(x,y,.35),'#7B4A2B',.05); box((1.2,2.2,.28),(x,y,.62),'#FFFFFF',.1); box((1.24,1.4,.3),(x,y-.42,.65),c,.1); box((.8,.45,.2),(x,y+.85,.84),'#FFFFFF',.09); box((1.4,.12,1.2),(x,y+1.2,.7),'#7B4A2B',.05)
def acostado(c,x,y,z=.95):
    c.root.location=(x,y,z); c.root.rotation_euler=(R(-82),0,0)
def hospital(n,noche=True):
    setup(n,'noche' if noche else 'int'); room('#CFE6EA','#B9C6CC'); box((1.4,2.5,.14),(.5,1.2,.55),'#FFFFFF',.05); box((1.3,2.2,.22),(.5,1.2,.7),'#F4FAFC',.08)
    for a in(-.15,1.15):
        for b in(.1,2.3): cone(.05,.05,.55,(a,b,.27),'#9AA6AE')
    cone(.03,.03,2.2,(1.5,1.9,1.1),'#9AA6AE'); box((.3,.12,.45),(1.5,1.9,2.2),'#BFE8F2',.05); box((.7,.4,.5),(-.75,2.5,1.7),'#3A4660',.05); box((.56,.05,.36),(-.75,2.28,1.7),'#0C2A20',.02)
    tube([(-1+q*.05,2.24,1.7+(.12 if q in(4,8) else -.06 if q in(5,9) else 0)) for q in range(11)],.012,'#4FE08A',None)
    if noche: luz((0,-1.5,4),150,(.75,.85,1)); luz((-1.6,1,2.4),60,(1,.8,.5)); luz((.2,-4,2.2),110,(1,.92,.85))
def mateo(sent=False,face='triste'):
    c=nino((0,0,0),0,face,'#8FC4E8',.72)
    if sent: c.root.location=(.5,1.5,.42); sentado(c)
    else: acostado(c,.5,.7,1.02); c.root.rotation_euler=(R(-84),0,0)
    if not sent: box((1.28,1.0,.3),(.5,.55,1.0),'#8FB8E0',.14)
    return c
def enf(loc,rot,face='feliz'):
    c=vestir(Char(loc,rot,skin='#E0AC82',hair='#D9D4D0',style='chongo',face=face),'#FFFFFF','#CFE0F0'); box((.5,.3,.2),(0,-.2,.95),'#FFFFFF',.06,c.head); box((.06,.02,.14),(0,-.36,.96),'#E5202A',0,c.head); box((.14,.02,.06),(0,-.36,.96),'#E5202A',0,c.head); return c
def doctor(loc,rot,face='susto'):
    c=Char(loc,rot,skin='#C98B5E',shirt='#FFFFFF',pants='#3A4660',hair='#22161A',face=face,scale=1.15,glasses=True); return c
def moto(x,y,rot=0):
    e=empty((x,y,0)); e.rotation_euler=(0,0,R(rot))
    for q in(-.75,.75):
        o=cone(.42,.42,.2,(q,0,.42),'#1B1B24',e,(R(90),0,0),seg=40); cone(.24,.24,.22,(q,0,.42),'#C9CDD6',e,(R(90),0,0),seg=32)
    ball(.4,(.12,0,.95),'#C8302A',e,(1.2,.6,.6)); box((.8,.36,.16),(-.5,0,.95),'#22222A',.07,e); box((.6,.3,.4),(0,0,.55),'#77757F',.08,e); tube([(.75,0,.42),(.55,0,1.25)],.05,'#C9CDD6',e); tube([(.5,-.42,1.3),(.55,0,1.25),(.5,.42,1.3)],.04,'#22222A',e); ball(.15,(.68,0,1.1),'#FFF2C4',e); return e
def medalla(x,y,z,s=.1,parent=None):
    tube([(x-.12,y,z+.4),(x,y,z+.1),(x+.12,y,z+.4)],.012,'#E0B23A',parent); o=ball(s,(x,y,z),'#F2C230',parent,(1,.3,1),rough=.2); box((s*.25,.02,s*1.1),(x,y-s*.33,z),'#A87A1A',0,parent); box((s*.8,.02,s*.25),(x,y-s*.33,z+s*.15),'#A87A1A',0,parent); return o
def amigo(x,y,rot,c): return Char((x,y,0),rot,skin='#C98B5E',shirt=c,pants='#22222A',hair='#22161A',style='gorra',face='malo',scale=1.12)
def manos(c,f=1): c.pose(f,armL=(-80,-38,0),armR=(-80,38,0))
def abuela(loc=(0,0,0),rot=0,face='triste',t='#7A4E9B',k=.95): return vestir(Char(loc,rot,skin='#D9A074',hair='#E4E0DC',style='chongo',face=face,scale=k,glasses=True),t,'#F4EDE4')
def joven(loc=(0,0,0),rot=0,face='feliz',s='#3D8AA8',mochila=True):
    c=Char(loc,rot,skin='#D9A074',shirt=s,pants='#3A4660',hair='#22161A',style='fleco',face=face,scale=1.12)
    if mochila: box((.5,.26,.62),(0,.36,.42),'#55504E',.08,c.body)
    return c
def rebozo(loc,rot=0,face='feliz'): return vestir(Char(loc,rot,skin='#C98B5E',hair='#E4E0DC',style='chongo',face=face,scale=.85),'#3A4660','#2A3050',manto='#3D5A80')
def senora_azul(loc,rot=0,face='feliz',k=1): return vestir(Char(loc,rot,skin='#E0AC82',hair='#3A2418',style='largo',face=face,scale=k),'#F3D6DC','#E0B23A',manto='#2E8B9B')
def tel(c): return box((.12,.06,.26),(.52,-.05,-.02),'#22222A',.03,c.head)
def foto(x,y,z,quien,w=.7,h=.9):
    e=empty((x,y,z)); box((w,.05,h),(0,0,0),'#C9A23A',.02,e); box((w*.85,.06,h*.85),(0,-.01,0),'#BFD8E8',.01,e); quien.root.parent=e; quien.root.location=(0,-.04,-h*.36); quien.root.scale=(h*.34,.05,h*.34); return e
def camion(x,y,col='#E8E2D4'):
    e=empty((x,y,0)); box((7,2.3,2.6),(0,0,1.75),col,.25,e); box((7.02,2.32,.3),(0,0,1.0),'#C8302A',.05,e)
    for q in range(6): box((.85,.06,.75),(-2.7+q*1.05,-1.16,2.35),'#2A3A5A',.05,e)
    box((.6,.06,1.5),(2.9,-1.16,1.6),'#2A3A5A',.03,e)
    for q in(-2.3,2.2): cone(.5,.5,.3,(q,-1.1,.5),'#1B1B24',e,(R(90),0,0),seg=32); cone(.28,.28,.32,(q,-1.1,.5),'#C9CDD6',e,(R(90),0,0),seg=24)
    return e
def central(n,noche=True):
    setup(n,'noche' if noche else 'int'); box((30,30,.2),(0,0,-.1),'#8A8F98',0); box((30,.3,8),(0,5,4),'#D8CFC0',0); box((30,.2,.6),(0,4.8,6.2),'#2F5A8A',0)
    for q in(-6,0,6): box((.4,.4,8),(q,4.6,4),'#B8B0A2',0)
    luz((0,-3,4),260,(1,.9,.75)); luz((-4,1,4),120)
def tele(x,y,z,dibujo=True):
    box((1.7,.2,1.05),(x,y,z),'#22222A',.04); box((1.5,.06,.86),(x,y-.11,z),'#3A6FB0',.01)
    if dibujo:
        box((1.5,.07,.3),(x,y-.12,z-.3),'#6B8F4A',0); box((.6,.08,.25),(x+.05,y-.13,z-.08),'#E8E2D4',.04,None,(0,R(-35),0)); box((.62,.085,.05),(x+.05,y-.14,z-.08),'#C8302A',0,None,(0,R(-35),0))
        box((1.5,.08,.14),(x,y-.13,z+.36),'#C8302A',0)
def corazon(x,y,z,n,f0=1,s=.09):
    o=ball(s,(x,y,z),'#FF3048',sc=(1,.4,1)); o.data.materials[0]=mat('#FF3048',.4,4)
    o.scale=(0,0,0); o.keyframe_insert("scale",frame=max(1,f0-1))
    for f in range(f0,n+20,18):
        for g,k in ((f,1),(f+4,1.35),(f+8,1),(f+12,1.25)): o.scale=(k,.4*k,k); o.keyframe_insert("scale",frame=g)
    return o
def panza(c,col): ball(.36,(0,-.2,.22),col,c.body,(1,1,.95))
def bebe(c): e=empty((0,-.45,.62),c.body); ball(.2,(0,0,0),'#F7C6D4',e,(1.3,1,1)); ball(.12,(-.17,-.06,.05),'#E0AC82',e); return e
def puesto(x,y,c,r=0):
    e=empty((x,y,0)); e.rotation_euler=(0,0,R(r)); box((1.8,1,1),(0,0,.5),'#8A5528',.04,e)
    for a in(-.85,.85): box((.08,.08,2.3),(a,-.45,1.15),'#6B4020',0,e)
    box((2.1,1.4,.14),(0,0,2.35),c,.06,e,(R(-8),0,0))
    for q in range(5): ball(.13,(-.6+q*.3,-.1,1.1),random.choice(('#F2C230','#E8604A','#F7A8C8','#5DBB46')),e)
def foquitos(y,z=3.6):
    for q in range(13):
        x=-3+q*.5; o=ball(.08,(x,y,z-.35*math.sin(math.pi*q/12)),'#FFD070'); o.data.materials[0]=mat(random.choice(('#FFD070','#FF8A5A','#9AD7FF','#FF7FB0')),.5,10)
def feria(n):
    setup(n,'noche'); town(); random.seed(5)
    for y in range(-14,-1,3): puesto(-2.6,y,random.choice(('#C8302A','#3D8AA8','#E8A23A','#7A4E9B')),90); puesto(2.6,y+1.5,random.choice(('#C8302A','#3D8AA8','#E8A23A','#5DBB46')),-90)
    for y in (-11,-7,-3): foquitos(y)
    luz((0,-10,3.4),260,(1,.8,.55)); luz((0,-5,3.4),200,(1,.8,.55)); luz((-2,-13,2.5),120,(1,.6,.5))
def gente(pts):
    cs=('#E08A3C','#3D8AA8','#5DBB46','#C8302A','#8C4FD0','#F26FA0')
    for i,(x,y,r) in enumerate(pts): Char((x,y,0),r,skin=random.choice(('#D9A074','#C98B5E','#E0AC82')),shirt=cs[i%6],pants='#3A4660',hair='#22161A',style=('fleco','largo','gorra','chongo')[i%4],face='feliz').idle(400,ph=i)
def pepe(loc,rot=0,face='feliz'): return nino(loc,rot,face,'#F2C230',.6)
def algodon(c): ball(.2,(0,-.1,-.62),'#F7A8C8',c.arms[1],(1,1,1.1)); tube([(0,-.05,-.3),(0,-.08,-.5)],.02,'#F4EDE4',c.arms[1])
def lucha(loc=(0,0,0),rot=0,face='triste'): return abuela(loc,rot,face,'#C8643A')
