"""race 4: 1,100 meters. A desert road in the evening: rifle bullet, the fastest jet plane, the Moon; the couch runs, too"""
from track import *
from s3 import CouchRun,disc
DD=1100.
def build():
    global R_,CO,C
    sky("#FFD9A8","#EFD9AE",hills=False,clouds=False,amb=.90,key=(.65,.60,-.62),power=3.7,warm="#FFE6C4"); road("#5C5A68","#FFE9A8",4,edge="#FFF0CF"); rg=np.random.default_rng(6); m=[mat("mesa%d"%i,c,.9) for i,c in enumerate(("#D08A62","#BE7650","#DDA27A"))]
    for i,(x,y,w,h) in enumerate(((-34,70,11,13),(-12,92,15,20),(14,78,9,11),(33,96,16,23),(58,82,12,14),(-62,90,14,16),(84,96,15,18))):
        for j,(q,z0,z1) in enumerate(((1.25,0,.30),(1.0,.30,.62),(.84,.62,1.0))): P=[(x+w*q*math.cos(a)*(1+.10*math.sin(3*a+i)),y+w*.6*q*math.sin(a)) for a in np.arange(22)/22*math.tau]; prism("mesa",P,h*z0,h*z1+.01,m[(i+j)%3],bev=.25)
    ca=mat("cac","#4E9B58",.7)
    for x,y,h in((-5.6,7.6,2.2),(2.2,8.2,2.6),(7.6,7.4,2.0),(12.8,8.4,2.5),(-9.4,10,2.7),(17.5,9.6,2.6)): mesh("c1",*tube([(x,y,0),(x,y,h*.5),(x,y,h*.94),(x,y,h)],[.24,.25,.20,.05],12),ca); [mesh("c2",*tube([(x,y,h*z),(x+q*.42,y,h*z+.02),(x+q*.52,y,h*z+.15),(x+q*.52,y,h*z+.62)],[.13,.14,.14,.06],10),ca) for q,z in((-1,.38),(1,.52))]
    [ball("rock",(rg.uniform(-9,18),rg.choice([rg.uniform(6.4,9),rg.uniform(-5.5,-3.6)]),.02),rg.uniform(.10,.30),m[i%3],12,(1.4,1,.7)) for i in range(34)]; [ball("star",(rg.uniform(-120,140),200,rg.uniform(52,105)),rg.uniform(.22,.48),mat("star","#FFFFFF",1.,emit=2.2),8) for _ in range(60)]
    R_=[Run("moon",3,DD,AT["e1"]+5.0,k=1.15),Run("sr71",2,DD,AT["e1"]+2.3,k=1.0,cheer=.12),Run("bullet",1,DD,AT["e1"]+.9)]; by={q.key:q for q in R_}; GO["couch4"]=GO["moon"]; DIST["couch4"]=465.; CO=CouchRun("couch4",DD,AT["e1"]-5.,home=-.95); W=((3.60,1.7,1.25),15.9,21,5,.004)
    C=[(0,*W),(AT["e1"]+.85,(-.55,2.55,.75),7.4,22,14,.010),(GO["moon"]-2.0,*W),(GO["moon"]+1.3,(by["moon"].x1-.75,3.0,.62),6.8,14,20,.010),(AT["e2"]+5.4,*W),(AT["e3"]-.3,(CO.x1-.95,-1.9,.85),5.8,7,-6,.02)]
def pose(t):
    [r.pose(t) for r in R_]; i=max(j for j,c in enumerate(C) if c[0]<=t+1e-6); late=t>AT["e3"]-.3; CO.pose(t,on=C[i][2]>10 or late,look=(1,.2) if late else None,mood=-.5 if late else None); marks(DD); cam(t,C)
if __name__=="__main__": build(); run(pose)
