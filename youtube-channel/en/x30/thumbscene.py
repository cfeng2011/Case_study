"""Thumbnail picture: the loose hook of a tape measure, two worried faces behind it (scene of s223, other camera)"""
import sys,os,importlib.util as iu; D=os.path.dirname(os.path.abspath(__file__)); os.environ.setdefault("BEATS",os.environ["WORK"]+"/x30/p01/beats.json"); q=iu.spec_from_file_location("sc",D+"/../s223/scene.py"); m=iu.module_from_spec(q); q.loader.exec_module(m)
from b3 import *
def pose(t):
    m.pose(.5)
    for f,x,lean in zip(m.fr,(-.42,2.60),(.10,-.20)): f.at=np.array([x,3.1,1.25]); f.pose(.5,(x,3.1,1.25),(-.9,-.95),-.9,0,[],turn=.1)
    el=math.radians(27); A=np.array([m.XZ+1.30,0,m.TP.location.z+.55]); camera(tuple(A+30.*np.array([.0,-math.cos(el),math.sin(el)])),tuple(A),4.9)
if __name__=="__main__": m.build(); box("bgp",(0,5.2,3.),(40,.06,16),mat("bgpm","#17B9C9",.9,emit=.62),0); run(pose)
