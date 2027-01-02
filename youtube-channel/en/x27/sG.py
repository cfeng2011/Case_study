"""A knife with three blades, two thirds of a turn: a piece that goes around three times, and it is the trefoil again."""
from stage import *
PHI=3.665
def build():
    global A,big,D,bead
    kitchen(2); A=Act(2/3,3,AS=math.pi,side=0.,name="y",big=2.75); big=YBlade(); D=Dough("rope",[K_["mats"][0]],K_["sd"],seeds_=190); bead=ball("bead",(0,0,0),.28,mat("bead","#F2343F",.2,coat=.8,emit=.5),32)
def pose(t):
    blades,ylet,thirds,out3,times3,newl,watch,again,diff,same=[Q(k) for k in("blades","ylet","thirds","out3","times3","newl","watch","again","diff","same")]; t0=SHOT["sG"][0]; w=sway(t); op=out3-.05; sw=watch-.05
    uncut(t,A,t0+.05,thirds+.10,out3-.15,op,ready=.45)
    # the knife itself, big, in front of the camera
    g=pop_((t-blades+.10)/.4)*(1-sm(t,thirds-.35,.35))
    if g>0: M=Matrix((Vector((1,0,0)),Vector(tuple(UP)),Vector(tuple(CAM)))).transposed()@Matrix.Rotation(-math.pi/2+.25*math.sin(t*1.6),3,"Z"); c=np.array(scr(0,.10,7.)); big.g.scale=(1.15*g,)*3; big.pose(tuple(c-np.array(M@Vector((1.32*1.15*g,0,0)))),M.to_euler(),True)
    else: big.pose((0,0,-60),on=False)
    if op<=t<sw+.16:
        k=1-sm(t,sw,.16); A.place(t,A.o(t,op),STG+.05*math.sin(t*1.7)*UP,max(.02,.6+.4*k),wob=(w[0],w[1],w[2]+.10*(t-op)),lw=.055); v=max(0.,min(1.,(t-out3-.9)/(newl-out3-1.0))); on=out3+.7<t<newl+.2; show(bead,on)
        if on: c=A.C.line(0,A.o(t,op),max(v,.0005),.16,3)[-1]; bead.location=tuple(A.C.g.matrix_basis@Vector(tuple(c))); bead.scale=(pop_((t-out3-.7)/.3)*(1-sm(t,newl,.2))+.001,)*3
    else: A.C.pose(False); show(bead,False)
    on=t>=sw+.12; D.on(on)
    if on:
        u=sm(t,watch+.75,again-.35-watch-.75); P=even(s3knot(3,2,u,420,PHI))*np.array([1,1,-1]); rad=np.interp(u,[0,.25,.5,.75,1],[.150,.125,.092,.125,.185]); z=2.75*(.72+.28*pop_((t-sw-.12)/.35))*(1+.07*math.exp(-max(0,t-again)*4)*math.sin(max(0,t-again)*14)*(t>again)); D.shape(P,rad,1/z); D.g.scale=(z,)*3; D.g.location=tuple(STG+.05*math.sin(t*1.7)*UP); tl=.78+.16*sm(t,again-1.2,1.); D.g.rotation_euler=(tl+w[0],w[1],w[2]+2.2*u+.10*(t-sw))
    gaze(t,None,((blades+.2,.4),(op+.35,.5),(again+.1,.7),(again+.7,.45),(same+.5,.4)),think=((newl,again),)); view(t)
if __name__=="__main__": build(); run(pose)
