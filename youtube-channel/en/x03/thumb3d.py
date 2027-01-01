"""The picture of the thumbnail: thumb3d.py OUT.png W H SAMPLES – everybody races towards us, the couch is in front"""
import sys,os; out,W,H,N=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
from track import *
class Rocket(Racer):
    nose=1.55; fly=1.05
    def make(s):
        w=mat("rw","#F7FAFF",.28,coat=.6); r=mat("rr","#F2303F",.3,coat=.6); g=mat("rg","#3A4660",.4); O=[along(lathe("k1",[(0,-1.25),(.30,-1.25),(.44,-.8),(.50,-.1),(.47,.55),(.36,1.05)],w,48)),along(lathe("k2",[(.362,1.045),(.26,1.33),(.12,1.52),(0,1.56)],r,48)),along(lathe("k3",[(.505,-.34),(.515,-.34),(.515,-.20),(.503,-.20)],r,48)),along(lathe("k4",[(0,-1.50),(.33,-1.50),(.25,-1.22),(0,-1.22)],g,32))]
        for a in(PI/2,PI/2+2.1,PI/2-2.1): f=side("k5",[(-.35,.40),(-1.05,.40),(-1.62,.98),(-1.22,1.02)],.09,r,.03); f.rotation_euler=(PI/2+(a-PI/2),0,0); O.append(f)
        s.fl=[along(lathe("k6",[(0,-1.9),(.20,-.9),(.30,-.25),(.20,0),(0,.02)],mat("fireA","#FF8A1F",.5,emit=5.),24),-1.50),along(lathe("k7",[(0,-1.15),(.11,-.55),(.18,-.15),(0,.05)],mat("fireB","#FFE27A",.5,emit=8.),20),-1.50,-.10,.0)]; s.f=eyes((.42,-.47,.14),.20); return O+s.fl
sky("#58B8FF","#7FD05A",clouds=True,key=(-.45,.80,-.75),power=4.2); road("#50617E","#FFFFFF",5,x0=-70,x1=20,front=-2.4)
CO=Couch(); R=Rocket(); CH=new("cheetah")
CO.v[:,0]=np.abs(CO.v[:,0])*.9+.1; CO.pose(1.,.35,-.35,.32,1.42,look=(.12,-.02),mood=1.,turn=.40,fly=.74,eat=False)
R.pose(1.,-1.75,.55,.25,1,k=1.45,look=(1.,-.10),mood=-1.,rot=-.05); CH.pose(1.12,1.15,4.1,0,1,k=1.75,look=(-.8,-.2),mood=-.9)
az,el,w=math.radians(36),math.radians(7.5),8.3; to=(-.70,.9,1.84); d=w*1.15; shoot((to[0]+d*math.cos(el)*math.sin(az),to[1]-d*math.cos(el)*math.cos(az),to[2]+d*math.sin(el)),to,w,.05,900)
s=bpy.context.scene; q=s.render; q.image_settings.file_format="PNG"; q.resolution_x,q.resolution_y=W,H; s.cycles.samples=N; q.threads_mode="FIXED"; q.threads=4; q.filepath=out; bpy.context.view_layer.update(); rg=np.random.default_rng(4); L=[]
for x,y,z,l in [(-.9+rg.uniform(-.3,.2),rg.uniform(-.9,1.0),rg.uniform(.15,2.3),rg.uniform(2.,5.)) for _ in range(16)]+[(rg.uniform(-6,4),rg.choice([rg.uniform(-2.2,-1.3),rg.uniform(1.6,7)]),rg.uniform(.1,4.2),rg.uniform(1.5,4.5)) for _ in range(34)]: L.append([[v.x*1280,(1-v.y)*720] for v in(world_to_camera_view(s,s.camera,Vector((x,y,z))),world_to_camera_view(s,s.camera,Vector((x-l,y,z))))])
json.dump(L,open(out.replace(".png",".json"),"w")); bpy.ops.render.render(write_still=True); print("DONE")
