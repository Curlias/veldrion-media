import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klib import *
def lup(loc=(0,0,0),rot=0,face='triste'): return mujer(loc,rot,face,'#3D8AA8','#3A2418','largo')
def sc(i,n):
    if i==0:
        hospital(n); mateo(); e=enf((-.5,.2,0),-25); e.idle(n); brillo(e,70); c=lup((-1.5,-.6,0),-35,'nervioso'); c.idle(n); p=en(0,"existía")
        l=[o for o in [e.root]+list(e.root.children_recursive)]
        for o in l: o.hide_render=False; o.keyframe_insert("hide_render",frame=1); o.hide_render=True; o.keyframe_insert("hide_render",frame=p-4)
        camera([(1,(.8,-5.4,2),(-.5,.2,1.4)),(p-8,(-.2,-4.2,1.6),(-.5,.2,1.35)),(n,(-.3,-4.4,1.7),(-.5,.2,1.35))],33)
    elif i==1:
        hospital(n,False); mateo(); d=doctor((-.5,-.2,0),-35,'nervioso'); c=lup((-1.5,-.7,0),-60,'triste'); d.idle(n); c.idle(n); p=en(1,"esperar"); d.pose(p-14,head=(0,0,0)); d.pose(p,head=(16,0,-10)); camera([(1,(1.4,-5,2.6),(0,.5,1.2)),(n,(-.2,-4.4,1.7),(-.7,0,1.3))],33)
    elif i==2:
        hospital(n); mateo(); c=lup((-.6,.55,0),-55); c.idle(n,.01); c.pose(1,armR=(-75,10,0),armL=(-75,-10,0)); camera([(1,(-1.8,-3.4,2.1),(0,.8,1.2)),(n,(-.9,-2.7,1.8),(.05,.8,1.25))],33)
    elif i==3:
        hospital(n); mateo(); c=lup((-.6,-.4,-.35),-10,'llanto'); manos(c); p=en(3,"señor"); c.pose(p,head=(12,0,0)); c.pose(p+14,head=(-18,0,0)); camera([(1,(.4,-4.4,1.6),(-.4,0,1.1)),(n,(-.3,-2.8,1.1),(-.6,-.2,1.15))],33)
    elif i==4:
        hospital(n); mateo(); p=en(4,"sentó"); e=enf((-1.8,.9,0),-30); brillo(e,110)
        for f,x in ((1,-2.6),(p,-.55)): e.root.location=(x,.75,0); e.root.keyframe_insert("location",frame=f)
        for f in range(p,n,16): e.pose(f,head=(8,10,0)); e.pose(f+8,head=(8,-10,0))
        c=lup((-1.35,-.9,0),-120,'nervioso'); c.root.rotation_euler[2]=R(-25); camera([(1,(1.2,-4.6,2),(-.8,.6,1.4)),(n,(.1,-3.2,1.7),(-.2,.7,1.3))],33)
    elif i==5:
        hospital(n); mateo(); e=enf((-.55,.75,0),-30); brillo(e,110)
        for f in range(1,n,16): e.pose(f,head=(8,10,0)); e.pose(f+8,head=(8,-10,0))
        silla(-1.5,-.3,-20); c=lup((-1.5,-.35,.1),-15,'feliz'); sentado(c); c.pose(1,head=(0,0,0)); c.pose(n//2,head=(14,0,22)); p=n//2
        for sx in(-1,1):
            o=ball(.135,(sx*.17,-.39,.43),'#D9A074',c.head,(1,.55,1)); o.hide_render=True; o.keyframe_insert("hide_render",frame=1); o.hide_render=False; o.keyframe_insert("hide_render",frame=p)
        camera([(1,(.3,-4.2,1.8),(-.8,.2,1.2)),(n,(-.9,-3.2,1.5),(-1.2,0,1.15))],33)
    elif i==6:
        hospital(n,False); m=mateo(True,'feliz'); m.idle(n,.01); c=lup((-.75,.5,0),-50,'llanto'); p=en(6,"mateo"); c.face('susto',8); c.pose(p,armL=(0,14,0),armR=(0,-14,0)); c.pose(p+8,armL=(-110,0,0),armR=(-110,0,0)); camera([(1,(.5,-2,1.6),(.45,1.3,1.35)),(p-1,(.4,-1.8,1.6),(.45,1.3,1.4)),(p+6,(.2,-3.6,1.7),(0,.9,1.3)),(n,(.1,-3.3,1.7),(0,.9,1.3))],33)
    elif i==7:
        hospital(n,False); mateo(True,'feliz'); d=doctor((-.6,.4,0),-20); doctor((1.6,.2,0),40,'susto').idle(n); d.idle(n); c=lup((-1.5,-.8,0),-40,'feliz'); c.idle(n); camera([(1,(.9,-5.2,2),(0,.5,1.3)),(n,(-.4,-4.2,1.6),(-.7,0,1.3))],33)
    elif i==8:
        hospital(n,False); d=doctor((.4,-.5,0),-25,'nervioso'); c=lup((-.6,-.5,0),30,'feliz'); p=en(8,"ninguna"); c.face('susto',p); d.pose(p,head=(0,0,-14)); d.pose(p+6,head=(0,0,14)); d.pose(p+12,head=(0,0,-14)); camera([(1,(.5,-4.4,1.6),(0,-.5,1.35)),(n,(-.3,-3.2,1.5),(-.2,-.5,1.35))],33)
    elif i==9:
        hospital(n,False); m=mateo(True,'feliz'); m.idle(n,.01); c=lup((-.6,.6,0),-45,'nervioso'); m.pose(1,armL=(-70,14,0)); camera([(1,(.2,-2.9,1.7),(.1,1,1.4)),(n,(.4,-1.6,1.5),(.4,1.3,1.4))],33)
    elif i==10:
        setup(n,'noche'); box((20,20,.2),(0,0,-.1),'#2A3050',0); e=enf((.45,.9,0),-10); e.idle(n); brillo(e,240); c=lup((-.4,-.4,0),0,'llanto'); luz((-.4,-3,2),70); camera([(1,(-.6,-3.2,1.4),(-.4,-.4,1.35)),(n,(0,-4.6,1.5),(0,.2,1.35))],33)
    else:
        hospital(n,False); m=nino((.55,-1.3,0),8,'feliz','#8FC4E8',.72); c=lup((-.25,-1.4,0),0,'feliz'); c.idle(n); m.idle(n,ph=2); p=en(11,"comp"); manos(c); manos(c,p); c.pose(p+10,armL=(-95,-6,0)); camera([(1,(.7,-5.4,1.5),(0,-1.4,1.2)),(n,(.1,-4.4,1.4),(.1,-1.4,1.2))],34)
correr(sc)
