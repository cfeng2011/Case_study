"""One and a half turns: one piece, tied in a knot."""
from stage import *
def build():
    global A
    kitchen(2); A=Act(1.5,name="k",big=2.72)
def pose(t):
    oneh,isit,one2,look2,knot2,pull,never=[Q(k) for k in("oneh","isit","one2","look2","knot2","pull","never")]; t0=SHOT["sD"][0]; op=one2-.05
    uncut(t,A,t0+.05,oneh+.3,GU[2]+.8,op)
    if t>=op:
        o=A.o(t,op); w=sway(t); tug=sum(math.sin(math.pi*min(1,max(0,(t-T)/.55))) for T in(pull+.1,pull+.75,pull+1.4)); v=max(.0,min(1.,(t-look2+.05)/1.7)) if t>look2-.05 else 0.
        A.place(t,o*(1+.13*tug),STG+.05*math.sin(t*1.7)*UP,1.,wob=(w[0],w[1],w[2]+.8*sm(t,knot2+.5,6.)),v=v,lw=.055)
    elif t>t0: A.C.pose(False)
    gaze(t,None,((op+.35,.4),(knot2+.1,.65),(knot2+.7,.45),(pull+.2,.35),(pull+.85,.35),(never+.5,.5)),think=((isit,op),)); view(t)
if __name__=="__main__": build(); run(pose)
