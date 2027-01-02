"""Thumbnail picture: the corner of a windshield with its black dots, a puzzled face behind it (scene of s256, other camera)"""
import sys,os,importlib.util as iu; D=os.path.dirname(os.path.abspath(__file__)); os.environ.setdefault("BEATS",os.environ["WORK"]+"/x29/p02/beats.json"); q=iu.spec_from_file_location("sc",D+"/../s256/scene.py"); m=iu.module_from_spec(q); q.loader.exec_module(m)
from b3 import *
import b3
def pose(t):
    m.pose(4.9); i=min((0,1),key=lambda j:m.fr[j].p[0]); f=m.fr[i]; f.pose(4.9,(f.p[0]+.02,f.p[1],f.p[2]+.16),(-.75,.95),-.85,0,[])
    for n,a in b3._m.items():
        if n in("glass","gls","pane"): a.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value=.02
    el=math.radians(20); C=m.P3(-2.05,2.62,0); A=np.array(C); camera(tuple(A+30.*np.array([.0,-math.cos(el),math.sin(el)])),tuple(A),5.4)
if __name__=="__main__": m.build(); box("bgp",(-.2,3.0,1.9),(7.5,.06,7.0),mat("bgpm","#9ADCF7",.9,emit=.75),0); run(pose)
