"""The pictures of the thumbnail: thumb3d.py OUT ant|ball W H"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ants import *
out,what,W,H=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
if what=="ant":
    reset("#8FD0FF",1.0,expo=.25); sun("sun",(.45,.70,-.75),3.6,6,"#FFF4E0"); area("fill",(-3,-6,3),(0,0,.5),4,260,"#DCEBFF")
    A=ant("anthony",1,"#2B6FD0"); A.scale=(1,1,1); A.rotation_euler=(.02,0,.42); shoot((0,-6.2,1.5),(0.02,0,.74),2.3,.05,100)
else:
    space(n=0,y=34,w=24,h=15); area("fill",(5,-9,2),(1.4,0,0),5,900,"#CFE0FF"); area("top",(-5,-6,9),(0,0,1),6,1100,"#FFF0DA"); AB=AntBall(1900,scale=9.); E_=Planet("earth"); C=Cat(); r=1.44; b=(.34,0,-.36); AB.pose(1.,b,r,.145)
    e=(2.16,-.75,-.86); E_.pose(1.,e,.72,-.35,.18,(-.85,.62),-1.,big=1.28); C.pose(1.,(b[0]+.02,b[1]-.16,b[2]+r*.985),.315,0,(.35,-.75)); shoot((0,-13,.27),(0,0,.17),5.9,.05,200)
s=bpy.context.scene; q=s.render; q.film_transparent=True; q.image_settings.file_format="PNG"; q.image_settings.color_mode="RGBA"; q.resolution_x,q.resolution_y=W,H; s.cycles.samples=20; q.threads_mode="FIXED"; q.threads=4; q.filepath=out; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("DONE")
