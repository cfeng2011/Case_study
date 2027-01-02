"""The rule; then two turns, two and a half, three and a half, and ten and a half."""
from stage import *
def build():
    global RW,T2,S5,S7,S21
    kitchen(2); RW=[Act(.5,name="h",big=1.75),Act(1.,name="l",big=1.75),Act(1.5,name="k",big=1.75)]; T2=Act(2.,name="t",big=2.75); S5=Act(2.5,name="v",big=2.75); S7=Act(3.5,name="w",big=2.62); S21=Act(10.5,name="p",big=2.52)
def pose(t):
    rule,whole_,halfm,two2,hold2,tah,five,thh,seven,sohow,tw1,still=[Q(k) for k in("rule","whole_","halfm","two2","hold2","tah","five","thh","seven","sohow","tw1","still")]; t0=SHOT["sE"][0]; w=sway(t)
    for i,a in enumerate(RW):      # the three results so far
        a.knives(0,0,0); b=pop_((t-t0-.05-.14*i)/.34); gone=sm(t,two2-.55+.06*i,.45)
        if b<=0 or gone>=1: a.C.pose(False); continue
        hot=sm(t,whole_,.25)*(1-sm(t,halfm-.1,.25)) if i==1 else sm(t,halfm,.25); dim=sm(t,whole_,.25)*(1-hot); at=np.array(scr((-4.2,0.,4.2)[i],.0,2.))+(.06*math.sin(t*1.7+i)-7*gone*gone)*UP; a.place(t,1.,at,max(.001,b*(1+.13*hot-.10*dim)),wob=(w[0],w[1],w[2]+.5*math.sin(t*.6+i)),lw=.05+.05*hot); anchor(f"r{i}",tuple(at-np.array(2.0*UP)))
    ST=((T2,two2-.25,two2-.15,two2+.72,two2+.75,tah-.35),(S5,tah-.20,tah-.05,five-.10,five-.02,thh-.35),(S7,thh-.20,thh-.05,seven-.10,seven-.02,sohow-.25),(S21,sohow-.10,sohow+.35,GU[3]+1.6,tw1-.05,1e9)); cur=max((i for i,q in enumerate(ST) if t>=q[1]),default=-1)
    if cur<0: [show(o,False) for o in K_["whole"]+K_["ln"]]
    for i,(a,tin,k0,k1,op,out) in enumerate(ST):
        if i==cur: uncut(t,a,tin,k0,k1,op,fall=i==3,ready=.12 if i<3 else .9)
        elif cur<0 or i!=cur: a.knives(0,0,0)
        if op<=t<out+.45:
            o=a.o(t,op,(.95,.95,.95,1.5)[i]); gone=sm(t,out,.42); tug=sum(math.sin(math.pi*min(1,max(0,(t-T)/.5))) for T in(hold2+.3,hold2+.9)) if i==0 else 0.
            a.place(t,o*(1+.10*tug),STG+(.05*math.sin(t*1.7)+7*gone*gone+(.24*min(1.,o) if i==3 else 0.))*UP,1.,tilt=(.16,.22,.22,.24)[i],wob=(w[0],w[1],w[2]+(.0,.05,.05,.18)[i]*(t-op)),lw=(.05,.055,.055,.045)[i])
        elif not(i==cur and t<op): a.C.pose(False)
        elif t<op: a.C.pose(False)
    for a,n,p,op in((S5,5,"v",five-.02),(S7,7,"w",seven-.02),(S21,21,"p",tw1-.05)):
        if t>=op-.5:
            mx=a.C.g.matrix_basis; o=min(1.,max(0.,a.o(t,op)))
            for j,q in enumerate(a.C.tips(o)[:n]): anchor(f"{p}{j}",tuple(mx@Vector(tuple(q))))
    gaze(t,None,((t0+.4,.4),(two2+1.,.4),(five+.3,.5),(seven+.3,.5),(tw1+.2,.7),(tw1+.9,.5),(still+.9,.5)),think=((sohow,tw1),)); view(t)
if __name__=="__main__": build(); run(pose)
