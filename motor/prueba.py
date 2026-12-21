import sys, os; sys.path.insert(0, os.path.expanduser("~/Documents/PausPlay/videos/blender"))
import bpy; from toon import *
OUT=sys.argv[-1]
def shot(name):
    bpy.context.scene.render.filepath=f"{OUT}/{name}.png"; bpy.ops.render.render(write_still=True)
setup(30,res=45); town(); camera([(1,(2,-30,11),(0,-4,0))],32); shot("a")
setup(30,res=45); town()
a=Char((-.55,0,0),8,face='nervioso'); a.pose(1,armR=(-120,-20,0))
Char((.75,.5,0),-18,shirt='#FFC62E',pants='#5B3A8C',hair='#22161A',style='largo',skin='#C98B5E',face='malo')
camera([(1,(.3,-5.2,1.7),(.1,0,1.15))],38); shot("b")
setup(30,'tarde',res=45); town(); Char((0,0,0),0,face='llanto',scale=.3)
Char((.75,.3,0),-25,shirt='#2BB3A3',pants='#3B3B4A',hair='#B9B4B0',style='chongo',glasses=True,face='susto')
camera([(1,(-.2,-3.3,.5),(.2,0,.75))],30); shot("c")
