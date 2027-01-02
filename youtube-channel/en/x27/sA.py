"""Three bagels that were cut just once: two linked rings, a knot, a star."""
from stage import *
def build():
    global L
    kitchen(); L=[Act(1.,name="l"),Act(1.5,name="k"),Act(2.5,name="s",big=2.78)]
def pose(t):
    cut1,too,knot,this,star,nog,turns,how,guess=[Q(k) for k in("cut1","too","knot","this","star","nog","turns","how","guess")]
    OP=(.55,knot-.10,star+.30); IN=(-9.,too-.25,this-.10); AW=(too-.35,this-.20,1e9); ROW=sm(t,nog-.25,.8); P3=[np.array(scr(x,-.10,2.)) for x in(-4.0,0.,4.0)]; uncut(t,L[0],-9,-9,-9,-9)
    for i,a in enumerate(L):
        if t<IN[i]: a.off(); continue
        o=a.o(t,OP[i]); b=pop_((t-IN[i])/.34) if i else 1.; aw=sm(t,AW[i],.5) if i<2 else 0.
        side=np.array(scr((-4.9,4.9)[i],1.55,0.)) if i<2 else STG; at=mix(STG,side,aw) if i<2 else STG; at=mix(at,P3[i],ROW)+.06*math.sin(t*1.7+i)*UP; z=b*((1-.52*aw) if i<2 else 1.); z=z*(1-ROW)+(.62,.64,.68)[i]*ROW
        if i==1: at=at+np.array([0,0,0]); 
        w=sway(t+i); j=.34*hop(t,how+.1+.12*i,.42,1.)+.34*hop(t,guess+.1*i,.42,1.); a.place(t,o,at+np.array(j*UP),max(.001,z),wob=(w[0],w[1],w[2]+.25*math.sin((t-IN[i])*.5)),lw=.055); a.knives(0,0,0)
    gaze(t,None,((cut1+.1,.45),(knot+.2,.45),(star+.6,.55),(guess,.5)),think=()); view(t,13.6,t0=0.,push=.5,d=5.)
if __name__=="__main__": build(); run(pose)
