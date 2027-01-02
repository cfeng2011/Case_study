"""Two knives like an X: four rings. Three knives: six."""
from stage import *
def build():
    global X,S6
    kitchen(2); X=Act(1.,4,ph=math.pi/4,AS=math.pi,name="x",big=2.75); S6=Act(1.,6,name="y",big=2.85)
def pose(t):
    knives2,cross,fgo,manyr,four,chain,every,three,six,five5=[Q(k) for k in("knives2","cross","fgo","manyr","four","chain","every","three","six","five5")]; t0=SHOT["sF"][0]; w=sway(t); op=four-.05; op6=six-.05; out=three-.25
    if t<out+.4: uncut(t,X,t0+.05,fgo-.05,GU[4]+.7,op,ready=fgo-knives2+.1); S6.knives(0,0,0)
    else: uncut(t,S6,out+.35,three+.25,six-.15,op6,fall=False,ready=.15); X.knives(0,0,0)
    if op<=t<out+.42:
        o=X.o(t,op); gone=sm(t,out,.42); T=[every+.05+.48*i for i in range(4)]; bp=[math.sin(math.pi*min(1,max(0,(t-a)/.48))) for a in T]; X.place(t,o,STG+(.05*math.sin(t*1.7)+7*gone*gone)*UP,1.,wob=(w[0],w[1],w[2]+.10*(t-op)),lw=[.05+.05*b for b in bp],pull=[.40*b for b in bp]); mx=X.C.g.matrix_basis
        for i in range(4): d,f=X.C.far(i,.05); anchor(f"n{i}",tuple(mx@Vector(tuple(f+d*.40*bp[i]))))
    else: X.C.pose(False)
    if t>=op6: S6.place(t,S6.o(t,op6),STG+.05*math.sin(t*1.7)*UP,1.,wob=(w[0],w[1],w[2]+.14*(t-op6)),lw=.045)
    else: S6.C.pose(False)
    gaze(t,None,((op+.35,.65),(op+.95,.4),(every+.2,.35),(op6+.3,.65),(five5+.5,.5)),think=((manyr,op),)); view(t)
if __name__=="__main__": build(); run(pose)
