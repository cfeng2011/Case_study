"""The end: one bagel, one cut, one full turn. And everything that came out of a bagel, all together."""
from stage import *
def build():
    global A,OPT
    kitchen(4); A=Act(1.,name="l",big=2.7); OPT=[Act(.5,name="h",big=1.28),Act(1.5,name="k",big=1.28),Act(2.5,name="v",big=1.34),Act(3.5,name="w",big=1.34),Act(1.,4,name="x",big=1.28),Act(2/3,3,name="y",big=1.28)]
def pose(t):
    so1,onecut,onefull,rings2,howm,tell,there=[Q(k) for k in("so1","onecut","onefull","rings2","howm","tell","there")]; t0=SHOT["sK"][0]; op=rings2-.05; w=sway(t)
    uncut(t,A,t0+.05,onecut-.15,rings2-.20,op,ready=.6); m=sm(t,howm-.25,.55); J=lambda i: .38*max(0,math.sin(math.pi*min(1,max(0,((t-howm-1.2-.16*i)%2.6)/.5))))*(t>howm+1.2)
    if t>=op: A.place(t,A.o(t,op),mix(STG,np.array(scr(0,-.45,2.)),m)+(.05*math.sin(t*1.7)+J(6))*UP,1-.50*m,wob=(w[0],w[1],w[2]+.10*(t-op)),lw=.055)
    elif t>t0: A.C.pose(False)
    for i,a in enumerate(OPT):
        a.knives(0,0,0); b=pop_((t-howm-.05-.13*i)/.34)
        if b<=.01: a.C.pose(False); continue
        x,y=((-4.95,1.75),(-1.72,1.95),(1.72,1.95),(4.95,1.75),(-3.45,-.55),(3.45,-.55))[i]; a.place(t,1.,np.array(scr(x,y,2.))+(.05*math.sin(t*1.7+i)+J(i))*UP,b,wob=(w[0],w[1],w[2]+.35*math.sin(t*.6+i)),lw=.05)
    gaze(t,None,((op+.35,.65),(op+1.,.4),(howm+.9,.4),(tell+.3,.5),(there+.3,.6),(there+1.5,.4),(there+2.7,.5),(there+3.9,.4))); view(t)
if __name__=="__main__": build(); run(pose)
