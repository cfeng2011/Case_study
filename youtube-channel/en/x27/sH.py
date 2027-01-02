"""The figure eight knot: no cut through a bagel makes it, and it does not fit on the skin of a donut."""
from stage import *
RT,RR=2.05,1.02
import fig8
def skin(a,x,h=.035): return np.stack([(RT+(RR+h)*np.cos(x))*np.cos(a),(RT+(RR+h)*np.cos(x))*np.sin(a),(RR+h)*np.sin(x)],-1)
def build():
    global D,P8,OPT,DN,L3,bead,BG
    kitchen(2); D=Dough("rope",[K_["mats"][0]],K_["sd"],seeds_=170); P8=fig8.curve(420); OPT=[Act(.5,name="h",big=1.28),Act(1.5,name="k",big=1.28),Act(2.5,name="v",big=1.34),Act(3.5,name="w",big=1.34),Act(1.,4,name="x",big=1.28),Act(2/3,3,name="y",big=1.28),Act(1.,6,name="z",big=1.28),Act(10.5,name="p",big=1.32)]
    a=np.linspace(0,TAU,97); p=np.linspace(0,TAU,49); A,X=np.meshgrid(a,p,indexing="ij"); V=skin(A,X,0.).reshape(-1,3); F=[(i*49+j,(i+1)*49+j,(i+1)*49+j+1,i*49+j+1) for i in range(96) for j in range(48)]; DN=mesh("donut",V,F,mat("dskin","#FF8CC6",.25,coat=.8,alpha=.50)); DN.visible_shadow=False
    L3=mesh("l3",*tube(pt(np.linspace(0,1,300),np.zeros(300)),.085,10),mat("lskin","#FFE14A",emit=2.6))
    BG=group("BG",[DN,L3]); BG.rotation_mode="ZYX"; bead=ball("bead",(0,0,0),.20,mat("bead","#F2343F",.2,coat=.8,emit=.5),32); bead.parent=BG
def pose(t):
    everyk,sailors,fig,which,none_,many2,turn2,nev2,skin_,without,doesnt=[Q(k) for k in("everyk","sailors","fig8","which","none_","many2","turn2","nev2","skin","without","doesnt")]; t0=SHOT["sH"][0]; w=sway(t); C=STG+np.array([0,0,.05*math.sin(t*1.7)])
    [show(o,False) for o in K_["whole"]+K_["ln"]]
    # which knots come out: all the results in a wreath, first as a question, then against the figure eight
    for i,a in enumerate(OPT):
        a.knives(0,0,0); al=(i-3.5)*.62+(0. if i%2 else 0.); q=(-1,1)[i%2]; j=i//2; at1=np.array(scr(q*(2.1+2.35*j),(.55,.35)[0] if i<4 else .30,2.)); T=[many2+.10,many2+.34,many2+.58,many2+.82,turn2+.05,turn2+.30,turn2+.55,turn2+.80][i]; b0=pop_((t-t0-.15-.16*i)/.34)*(1-sm(t,sailors-.45+.03*i,.3)); b1=pop_((t-T)/.32)*(1-sm(t,skin_-.45+.03*i,.3)); b=max(b0,b1)
        if b<=.01: a.C.pose(False); continue
        k=i if b0>=b1 else i; x=(-5.1,5.1,-5.1,5.1,-5.25,5.25,-5.25,5.25)[i]*(1. if b1>b0 else 1.); y=(1.95,1.95,-1.95,-1.95,.0,.0,.0,.0)[i]
        if b0>=b1: x,y=(-4.5+3.*(i%4)),(1.55 if i<4 else -1.50)
        else: x,y=((-4.9,-2.5,2.5,4.9)[i%4],(2.15 if i<4 else -2.2)); 
        big=1. if b0>=b1 else .86; at=np.array(scr(x,y,2.))+.05*math.sin(t*1.7+i)*UP; a.place(t,1.,at,b*big,wob=(w[0],w[1],w[2]+.5*math.sin(t*.6+i)),lw=.05); anchor(f"o{i}",tuple(at+np.array(CAM)*1.2))
    # the knot itself
    gone=sm(t,skin_-.25,.35); back=pop_((t-doesnt+.05)/.35) if t>doesnt-.05 else 0.; k=pop_((t-sailors-.15)/.38)*(1-gone); D.on(k>.01 or back>.01)
    if k>.01 or back>.01:
        z=max(.01,(4.35-1.95*sm(t,many2-.1,.45))*k+2.25*back); tug=sum(math.sin(math.pi*min(1,max(0,(t-T)/.5))) for T in(none_+.1,nev2+.1,nev2+.65)); D.shape(P8*np.array([1+.07*tug,1-.05*tug,1]),.084-.006*tug,1/max(.4,z)); D.g.scale=(z,)*3; D.g.location=tuple(C if back<=.01 else np.array(scr(-3.85,.05,2.))+.05*math.sin(t*1.7)*UP); D.g.rotation_euler=(1.0+w[0],w[1],w[2]+.06*math.sin((t-sailors)*.9)); anchor("f8",tuple(D.g.location))
    # a donut with the trefoil drawn on its skin; then the figure eight has to go through the inside (red)
    g=pop_((t-skin_+.02)/.4); BG.location=tuple(C if t<doesnt-.05 else mix(C,np.array(scr(2.75,.05,2.)),sm(t,doesnt-.05,.4))); BG.scale=(max(.01,(1.02-.10*sm(t,doesnt-.05,.4))*g),)*3; BG.rotation_euler=(.74+w[0],w[1],w[2]+.22*(t-skin_)); show(DN,g>.01); v=max(0.,min(1.,(t-skin_-.45)/2.6)); on3=g>.01 and v>.01 and True; show(L3,on3)
    if on3: q=np.linspace(0,2*TAU*v,300); move(L3,tube(skin(q-1.6,1.5*q+.4),.085,10)[0])
    show(bead,on3 and v<1)
    if on3: bead.location=tuple(skin(np.array([2*TAU*v-1.6]),np.array([3*TAU*v+.4]),.06)[0])
    anchor("dn",tuple(BG.location)); anchor("f9",tuple(np.array(scr(-3.85,.05,2.))))
    gaze(t,None,((sailors+.3,.4),(none_+.1,.65),(none_+.75,.4),(without+.4,.4)),think=((which,none_),),sad=((doesnt+.1,SHOT["sH"][1]),)); view(t)
if __name__=="__main__": build(); run(pose)
