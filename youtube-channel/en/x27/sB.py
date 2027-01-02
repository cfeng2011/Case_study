"""Breakfast: the cut without a turn. Then half a turn: one piece that goes around twice."""
from stage import *
def build():
    global A,H,bead
    kitchen(2); A=Act(0.,ph=math.pi/2,side=0.,big=1.72,name="z"); H=Act(.5,name="h",big=2.7); bead=ball("bead",(0,0,0),.30,mat("bead","#F2343F",.2,coat=.8,emit=.5),32)
def pose(t):
    go0,half0,apart,boring,slow,halft,many,one,ball_,once,other,twice,home,all1=[Q(k) for k in("go0","half0","apart","boring","slow","halfturn","many","one","ball_","once","other","twice","home","all1")]; t0=SHOT["sB"][0]; g=GU[0]; out=AT["b2"]-.45
    if t<out+.5: uncut(t,A,t0+.05,go0+.15,half0-.25,half0-.10); H.off()
    else: uncut(t,H,out+.5,slow+.25,g+.6,one-.05); A.off()
    if half0-.10<=t<out+.5:
        o=A.o(t,half0-.10); s_=sm(t,apart,.7); gone=sm(t,out,.45); mx=A.big/A.C.size(); A.C.pose(True,o,tuple(STG+np.array(6.*gone*gone*UP)),.84*(1-min(1,o))+mx*min(1,o),(.62+.16*min(1,o)+sway(t)[0],sway(t)[1],sway(t)[2]*.4),1.,.05)
        for i,p in enumerate(A.C.P):      # the halves slide apart
            d=(np.array([-3.05,.0,-.55]),np.array([3.05,.0,.55]))[i]*s_; [setattr(q,"location",tuple(d)) for q in(p[1],p[4],p[7])]
    elif t<out+.5 or t<half0: A.C.pose(False)
    if t>=one-.05 and t>out+1:
        o=H.o(t,one-.05); f0=sm(t,ball_-.1,.5); w=sway(t); H.place(t,o,STG+.05*math.sin(t*1.7)*UP,1.,wob=(w[0],w[1],w[2]),v=1.,lw=.05)
        v=.5*max(0.,min(1.,(t-once)/(other+.9-once)))+.5*max(0.,min(1.,(t-twice)/(home+.7-twice))); on=t>ball_-.15 and t<all1+2.6; show(bead,on)
        if on: m=H.C.g.matrix_basis.copy(); c=H.C.line(0,o,max(v,.0005),.17,3)[-1]; bead.location=tuple(m@Vector(tuple(c))); z=pop_((t-ball_+.15)/.35)*(1-sm(t,all1+2.2,.3)); bead.scale=(max(.001,z),)*3; anchor("bead",tuple(bead.location))
    else: show(bead,False); (t<one-.05 and t>out+.5) and H.C.pose(False)
    gaze(t,tuple(bead.location) if ball_<t<all1 else None,((half0+.1,.35),(one+.25,.55),(home+.5,.5),(all1+.3,.35)),think=((boring-.2,out+.2),(many,one))); view(t,13.6,t0=t0,push=.0)
if __name__=="__main__": build(); run(pose)
