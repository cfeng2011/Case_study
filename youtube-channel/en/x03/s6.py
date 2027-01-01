"""race 6: 250 kilometers. A map from New York to Boston: the fastest thing humans have built against the couch on the Earth on the Sun"""
from track import *
from s5 import land,strip,Ride,houses,bushes,boat
import geo
DD=250000.
def build():
    global R_,CO,C,PT
    sky("#9CD2FF","#2E93DC",hills=False,clouds=False); m,PT,_=geo.boston(); [land(k,P,.05,mat("land","#7CC653",.95) if k=="main" else mat("land2","#8BCF5E",.95)) for k,P in m.items()]; r_=mat("pin","#F2404F",.35,coat=.5); w=mat("pinw","#FFFFFF",.4); nr=((-5,18),(-3,11)); far=lambda x,y: any(math.hypot(x-a,y-b)<.42 for a,b in PT)
    for i,(x,y) in enumerate(PT): lathe("pn",[(0,0),(.03,.0),(.03,.55),(0,.55)],w,10).location=(x,y,.05); ball("ph",(x,y,.68),.17 if i in(0,3) else .11,r_,20)
    houses(m["main"],900,*nr,at=[(x,y+.1,.26 if i in(0,3) else .16) for i,(x,y) in enumerate(PT)],seed=2,hi=(.05,.24)); houses(m["main"],900,*nr,seed=5); houses(m["island"],500,(-1,6),(-4,1),seed=6); bushes(m["main"],1900,*nr,seed=7,r=(.05,.13),skip=far); bushes(m["island"],260,(-1,6),(-4,1),seed=8); [boat(x,y,.22,a) for x,y,a in((2.4,-3.4,.3),(6.2,-3.1,2.8),(9.2,-2.9,.5),(12.6,-2.2,.2),(14.4,.6,1.2),(4.9,-4.6,.1),(-.6,-3.6,.6),(10.8,-4.5,2.9))]
    strip(-2.9,1.55,x1=10.4); R_=[Run("parker",.55,DD,AT["g1"]+1.2,k=1.15,floor=.25)]; CO=Ride("couch3",DD,(AT["g4"]+.10,Q("g_e",AT["g4"]+5.4)-.35,Q("g_c",AT["g4"]+7.2)-.35),-1.85,.50,.42,1.0); W=((4.95,-.3,1.45),17.8,28,4,.004); r=R_[0]
    C=[(0,(5.6,.3,.1),18.5,46,0,.03),(AT["g1"]+1.1,(-.25,.8,1.15),6.2,11,12,.014),(r.go-.45,*W),(r.go+1.3,(r.x1-.5,.8,.80),7.0,17,-8,.012),(AT["g2"]+3.6,*W),(AT["g4"]-.15,(-.6,-1.85,1.75),10.0,14,8,.004),(CO.go-.6,*W),(CO.go+1.3,(CO.x1-1.0,-1.85,1.45),10.4,12,-8,.012),(AT["g6"]-.2,(r.x1+.35,-.5,1.55),9.6,15,-4,.012)]
def pose(t):
    for r in R_: r.pose(t,**(dict(mood=-.9,look=(1,-.2)) if t>CO.go+.5 else {}))
    CO.pose(t); marks(DD); [anchor(k,(x,y,.95)) for k,(x,y) in zip(("ny","nh","pr","bo"),PT)]; cam(t,C)
if __name__=="__main__": build(); run(pose)
