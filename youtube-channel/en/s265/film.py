"""The film that runs on the cinema screen: a friend talks (three pictures: mouth shut, mouth open, eyes shut). still.sh s265/film.py OUT 1200 700 12 0|30|60 -> s265/film_0.jpg …"""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.10
from places import *
from faces import Face
def build():
    global f
    desert(); m=mat("actor","#FF8FC0",.42,spec=.35,coat=.2,emit=.10); ball("act",(0,-4,3.1),1.95,m,72); f=Face(1.)
    global mi; mi=ball("mi",(0,0,-50),1.,mat("mouthin","#3A0E1C",.6),32)
    hm=mat("hat","#C9793A",.7,sheen=.2); o=[lathe("brim",[(0,0),(2.0,0),(2.55,.16),(2.7,.34),(2.62,.38),(2.45,.26),(1.9,.12),(0,.12)],hm,64),lathe("crown",[(1.25,.08),(1.22,.9),(1.02,1.42),(.72,1.62),(.3,1.50),(0,1.44)],hm,56),lathe("band",[(1.27,.12),(1.29,.16),(1.27,.44),(1.24,.46)],mat("band","#5A2C1A",.6),56)]; g=group("hat",o); g.location=(0,-3.9,4.72); g.rotation_euler=(-.10,.05,0)
def pose(t):
    k=int(round(t)); f.pose((0,-4,3.1),1.92,(.25,.05),1.,1. if k==2 else 0.,True,-.10,oh=k==1)
    if k==1: p=f.o.location; mi.location=(p[0],p[1]-.06,p[2]); mi.scale=(.36,.12,.44); f.o.scale=[q*1.75 for q in f.o.scale]
    else: mi.location=(0,0,-50)
    el=math.radians(3); c=np.array([0,-4,3.05]); camera(tuple(c+np.array([0,-28*math.cos(el),28*math.sin(el)])),tuple(c),9.6)
if __name__=="__main__": build(); run(pose)
