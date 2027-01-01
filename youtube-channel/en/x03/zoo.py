"""all racers in a row, to look at them"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from racers import *
def build():
    global R,C_,Ct
    reset("#9CD2FF",.85,expo=.12); sun("sun",(.35,.75,-.95),3.4,5,"#FFF1D8"); area("fill",(-6,-10,6),(0,0,1),8,500,"#DCEBFF"); mesh("g",[(-60,-20,0),(60,-20,0),(60,60,0),(-60,60,0)],[(0,1,2,3)],mat("g","#8CCB6B",.95)); R=[(k,c()) for k,c in ALL.items()]; C_=Couch(); Ct=Cat()
def pose(t):
    run=1. if t>=1 else 0.
    for i,(k,r) in enumerate(R): x=(i%5)*2.9-5.1; y=(i//5)*2.6; r.pose(t,x,y,0,run)
    C_.pose(t,6.6+2.0,4.9,0,fly=.9); Ct.pose(t,(8.6,2.6,0),.5)
    shoot((.9,-24,9.5),(.9,3.6,.9),17.5,.1,300)
if __name__=="__main__": build(); run(pose)
