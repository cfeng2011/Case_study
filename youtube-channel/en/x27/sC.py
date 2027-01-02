"""One full turn: two rings that hold on to each other."""
from stage import *
def build():
    global A
    kitchen(2); A=Act(1.,name="l",big=2.7)
def pose(t):
    full,now1,two1,leave,through,real_=[Q(k) for k in("full","now1","two1","leave","through","real_")]; t0=SHOT["sC"][0]; op=two1-.05
    uncut(t,A,t0+.05,full+.35,GU[1]+.7,op)
    if t>=op:
        o=A.o(t,op); w=sway(t); tug=sum(math.sin(math.pi*min(1,max(0,(t-T)/.55))) for T in(leave+.25,leave+.90)); hi=[.05+.05*(sm(t,through+.55*i,.2)*(1-sm(t,through+.55*i+.55,.25))+sm(t,through+1.1+.55*i,.2)*(1-sm(t,through+1.65+.55*i,.25))) for i in(0,1)]
        A.place(t,o,STG+.05*math.sin(t*1.7)*UP,1.,wob=(w[0],w[1],w[2]+.9*sm(t,through,5.)),lw=hi,pull=[.38*tug]*2)
    elif t>t0: A.C.pose(False)
    gaze(t,None,((op+.35,.55),(leave+.3,.4),(leave+.95,.4),(real_+.3,.5),(real_+.9,.4)),think=((now1,op),)); view(t)
if __name__=="__main__": build(); run(pose)
