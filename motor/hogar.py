"""Utilerías de casa/fábrica para historias de Kairós (vale, vale2, plumas)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extras import *
def texto(txt,loc,size=.1,col='#C8302A',parent=None,emit=0,rot=(R(90),0,0)):
    cu=bpy.data.curves.new("t",'FONT'); cu.body=txt; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.size=size; cu.extrude=.004
    o=bpy.data.objects.new("t",cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(mat(col,.5,emit)); o.parent=parent; o.location=loc; o.rotation_euler=rot; return o
def mari(loc=(0,0,0),rot=0,face='triste',uniforme=True):
    return mujer(loc,rot,face,'#3D6FA8' if uniforme else '#D9577A','#3A2418','chongo')
def beto(loc=(0,0,0),rot=0,face='feliz'): return nino(loc,rot,face,'#F2C230',.62,'fleco')
def chela(loc=(0,0,0),rot=0,face='feliz'): return abuela(loc,rot,face,'#3D6FA8',.9)
def cocina(n,noche=True):
    casa(n,noche,'#E9C9A0'); box((1.6,.8,.07),(0,.6,.78),'#A86B3C',.02)
    for a in(-.7,.7):
        for b in(.3,.9): box((.06,.06,.78),(a,b,.39),'#7B4A2B',.01)
def tarjeta(loc,parent=None,rot=(R(-12),0,0),s=1,sello=None):
    e=empty(loc,parent); e.rotation_euler=rot; e.scale=(s,)*3
    box((.5,.012,.34),(0,0,0),'#FFF6DC',.004,e); box((.46,.014,.04),(0,-.002,.13),'#F26FA0',.002,e)
    texto('VALE POR',(0,-.012,.06),.06,'#2A3A8A',e); texto('UN DÍA CON',(0,-.012,-.01),.06,'#2A3A8A',e); texto('MI MAMÁ',(0,-.012,-.08),.06,'#C8302A',e)
    if sello:
        st=empty((.08,-.02,-.02),e); st.rotation_euler=(0,R(14),0); box((.4,.004,.13),(0,0,0),'#C8302A',.01,st); box((.37,.006,.1),(0,-.001,0),'#FFF6DC',.008,st)
        texto('CONCEDIDO',(0,-.006,0),.06,'#C8302A',st); aparece(st,sello,1,6)
    return e
def fabrica(n):
    setup(n,'int'); box((14,12,.2),(0,0,-.1),'#7A7D84',0,rough=.9); box((14,.2,7),(0,3,3.5),'#B8BCC4',0,rough=.9)
    for x in(-2.4,2.4): box((1.6,1.2,1.6),(x,1.8,.8),'#5A6E8A',.05); box((.5,.05,.3),(x,1.17,1.2),'#3FD06A',.02).data.materials[0]=mat('#3FD06A',.3,2)
    box((4.5,.9,.1),(0,1.0,.9),'#2A2A32',.02)
    for x in(-1.6,-.6,.4,1.4): box((.35,.35,.3),(x,1.0,1.1),'#C9975A',.02)
    for x in(-1,1): box((.1,.1,.9),(x*2,1.0,.45),'#2A2A32',.01)
    luz((0,-1.5,3.8),220,(.85,.95,1)); luz((0,2,3.5),80,(.9,.95,1))
    reloj(1.6,2.85,3.0,.4)
def platos(x,y,z=.82,k=2,llenos=True):
    for q in range(k): plato(x+(q-(k-1)/2)*.5,y,z,llenos)
def arbolito(x,y,s=.8):
    e=empty((x,y,0)); e.scale=(s,)*3; cone(.1,.1,.4,(0,0,.2),'#7B4A2B',e)
    for r,z in((.8,.8),(.6,1.3),(.4,1.75)): cone(r,.04,.75,(0,0,z),'#2F7A3D',e,seg=16)
    for k in range(12):
        a=k*2.4; z=.55+k*.11; r=.72-(z-.45)*.4; o=ball(.06,(r*math.cos(a),r*math.sin(a),z),'#FFD070',e); o.data.materials[0]=mat(('#FFD070','#FF7A5A','#8AD0FF','#FF8AC0')[k%4],.4,5)
    return e
def llorar(c,f0=1):
    c.pose(f0,armL=(-132,0,34),armR=(-132,0,-34),head=(18,0,0))
def rezar(c,f=1): c.pose(f,armL=(-80,-38,0),armR=(-80,38,0),head=(15,0,0))
