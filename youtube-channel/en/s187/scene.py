"""A tennis ball on a basketball, dropped together: the basketball hits the floor first and comes back up, and the tennis ball gets its energy. Real balls: more than 3 times the drop height; perfect ones: 9 times, a stack of three: 49 times."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e9
R,r,HD=.95,.31,2.0; Z0=2*R+r; GO=Q("go",8.); TC=GO+.06; DR=Q("drop",2.3); AP=3.3; G_=2*AP*HD/.81; V0=math.sqrt(2*G_*AP*HD); WHY=Q("why",11.5)-.35; FL=Q("floor",12.5); UP=Q("up",13.3); CR=Q("crash",16.)-.02; GV=Q("gives",17.); PF=Q("perfect",19.)-.30; T3=Q("three",21.5)-.50; NI=Q("nine",20.3)-.12; F9=Q("forty",22.6)-.06
def bounce(u,h,T=.5,n=3,q=.34):
    for i in range(n):
        if u<T: return 4*h*(u/T)*(1-u/T)
        u-=T; h*=q; T*=math.sqrt(q)
    return 0.
def basket(R=1.,name="bb",col="#F0782A"):
    o=[ball(name,(0,0,0),R,mat("bbm"+col,col,.62,spec=.25,bump=0),56)]; k=mat("seam","#1B1416",.6); n=90; a=np.arange(n)/n*math.tau; c,s,z=np.cos(a),np.sin(a),0*a; q=R*1.001
    for P in((c,s,z),(c,z,s),(z+.62,.785*c,.785*s),(z-.62,.785*c,.785*s)): o.append(mesh("sm",*tube(q*np.stack(P,1),.022*R/.95,8,True),k))
    return group(name+"g",o)
def tennis(r=1.,name="tb",col="#D6F03C"):
    a=np.linspace(0,math.tau,140,endpoint=False); P=np.stack([.75*np.cos(a)+.25*np.cos(3*a),.75*np.sin(a)-.25*np.sin(3*a),.866*np.sin(2*a)],1)*r*1.0; return group(name+"g",[ball(name,(0,0,0),r,mat("tbm"+col,col,.95,spec=.1,sheen=.8,emit=.10),40),mesh("sm2",*tube(P,.045*r/.31*.62,8,True),mat("seam2","#FFFFFF",.8))])
def perfect(r,name,col): return group(name+"g",[ball(name,(0,0,0),r,mat("pf"+col,col,.12,spec=.8,coat=1.,metal=.25,emit=.06),56)])
IN={}
def setg(g,p,rot=(0,0,0),sq=1.,on=True):
    """squashed upright, however the ball has turned: the ball turns in an inner group"""
    if g.name not in IN: q=g.children[:]; i=put(bpy.data.objects.new(g.name+"i",None)); i.parent=g; IN[g.name]=i; [setattr(o,"parent",i) for o in q]
    g.location=p; IN[g.name].rotation_euler=rot; w=1/math.sqrt(max(sq,.3)); g.scale=(w,w,sq); 
def build():
    global bb,tb,p1,p2,q1,q2,q3,fr,trail,star,lines
    room(wall=9.6,bg="#6EC2B6",wtex="wall",frames=False); box("walld",(0,9.3,14),(90,.1,60),mat("walld","#4FB3A2",.95,"wall",spec=.05),0,uvs=.14); box("skirt",(0,9.15,-2.85),(80,.3,1.1),mat("white"),.05); lights(2900,900,size=5); board(13.,8.6)
    bb=basket(R); tb=tennis(r); p1=perfect(R,"p1","#FF5A4D"); p2=perfect(r,"p2","#FFD92E"); q1=perfect(1.35,"q1","#7A5CFF"); q2=perfect(.72,"q2","#FF5A4D"); q3=perfect(.26,"q3","#FFD92E")
    trail=mesh("trail",*tube(np.linspace(0,1,24)[:,None]*np.array([0,0,1.]),np.linspace(.02,1.,24)*.2,10),mat("tr","#FFF2A8",emit=2.2)); star=mesh("star",*(lambda V:(V,[tuple(range(len(V)))]))([((1. if i%2 else .46)*math.cos(i*math.pi/9),0,(1. if i%2 else .46)*math.sin(i*math.pi/9)) for i in range(18)]),mat("starm","#FFF3B0",emit=4.),smooth=False)
    fr=[Friend("yellow",0,0,1.,1.,hat=""),Friend("pink",2.35,2.6,.95,.95,lean=.12)]
def streak(z0,z1,w,on):
    show(trail,on and z1>z0+.05)
    if on and z1>z0+.05: u=np.linspace(0,1,24); move(trail,tube(np.stack([0*u,0*u+.06,z0+(z1-z0)*u],1),np.maximum(.012,u**1.5*w),10)[0])
def pose(t):
    cam=(6.3,2.95); up9=0.
    vis=dict(bb=t<PF+.30,tb=t<PF+.30,p=PF+.05<t<T3+.25,q=t>T3+.05); trl=(0,0,0,False); sz=0.; sx=0.; spin=(.25*math.sin(1.3*t),.35*t,0)
    if t<DR:                # both on the head of a friend
        zb=HD+R+drop(t,-.24,3.4,.34)+.02*math.sin(5*t); zt=HD+2*R+r+(drop(t,.10,3.6,.36) if t>.10 else 30.)+.02*math.sin(5*t); sx=.05*math.sin(2.6*t)*sm(t,.7,.5); setg(bb,(sx,0,zb),spin); setg(tb,(sx*1.5,0,zt),(0,.4*t,.3))
    elif t<TC:              # they fall, the last bit in very slow motion
        u=t-DR-.06; b=HD if u<0 else HD*(1-.80*(u/.38)**2) if u<.38 else HD*(.045+.155*math.exp(-1.3*(u-.38))); b=min(b,HD*.2*max(0,(TC-t)/.08)) if t>TC-.08 else b; setg(bb,(0,0,b+R),(.25*math.sin(1.3*t),.35*t,0)); setg(tb,(0,0,b+2*R+r+.02),(0,.4*t,.3))
    elif t<WHY:
        u=t-TC; sq=1-.26*math.sin(math.pi*min(1,u/.13)) if u<.13 else 1+.05*math.sin(34*(u-.13))*math.exp(-9*(u-.13)); zb=R*sq if u<.10 else R*sq+bounce(u-.10,.62,.50); setg(bb,(0,0,zb),spin,sq); v=max(0,u-.07); ta=V0/G_; v=v if v<ta*.90 else ta*.90+(ta*.22)*(1-math.exp(-(v-ta*.90)/(ta*1.1))); z=Z0+V0*v-G_*v*v/2; setg(tb,(0,0,z),(0,7*v,.3)); trl=(Z0-.2,z-.1,r*.8*(1-sm(t,TC+1.3,.6)),u>.07)
    elif t<PF+.3:           # the same again in slow motion, seen from nearer
        z1=Z0+V0*V0/2/G_; back=sm(t,WHY,.42); b0=1.25
        if t<FL: q=sm(t,WHY+.10,max(.2,FL-WHY-.10)); b=b0*(1-q**1.35) if t>WHY+.1 else b0; gap=.10+.95*q
        elif t<CR: q=(t-FL)/(CR-FL); b=.0 if t<FL+.18 else .42*sm(t,FL+.18,UP-FL+.3); gap=1.05*(1-sm(t,FL+.15,CR-FL-.15)**1.2)-b+.0; gap=max(.0,1.05-(1.05+0)*min(1,(t-FL)/(CR-FL))**1.3)
        else: b=.42*max(0,1-((t-CR)/.35)**2)+(bounce(t-CR-.35,.07,.2) if t>CR+.35 else 0); gap=0.
        sq=1-.24*math.exp(-((t-FL-.10)/.10)**2)-(.20*math.exp(-((t-CR)/.07)**2)); zb=b+R*sq; zt=zb+R*sq+r+gap
        if t>=CR: v=t-CR; zt=zb*0+.42+Z0+15.*v; trl=(Z0+.2,zt-.1,r*.9*(1-sm(t,GV+.9,.5)),True)
        if back<1: zb=(bounce(WHY-TC-.10,.62,.50)+R)*(1-back)+zb*back; zt=(z1-.2)*(1-back)+zt*back
        setg(bb,(0,0,zb),(.25*math.sin(1.3*t),.35*t,0),sq); setg(tb,(0,0,zt),(0,2*t,.3),1-.25*math.exp(-((t-CR)/.06)**2)); cam=(5.2,2.35)
    if t>=PF:               # perfect balls: nine times; a stack of three: 49 times
        if t<T3+.25:
            tc=NI-.22; u=t-tc; en=sm(t,PF+.02,.34); b=HD+14*(1-en)**2 if t<tc-.36 else HD*max(0,1-((t-tc+.36)/.36)**2); setg(p1,(0,0,b+R if u<0 else R+bounce(u,.02,.1)),(0,0,0),1-.16*math.sin(math.pi*min(1,max(0,u/.12))) if u>0 else 1)
            g9=2*9*HD/1.1**2*1.5; v9=math.sqrt(2*g9*9*HD); v=max(0,u-.05); ta=v9/g9; v=v if v<ta*.9 else ta*.9+ta*.22*(1-math.exp(-(v-ta*.9)/(ta*1.1))); z=b+2*R+r if u<.05 else Z0+v9*v-g9*v*v/2; setg(p2,(0,0,z)); trl=(Z0,z-.1,.34,u>.05); up9=sm(t,tc-.15,.75)
        if t>T3+.05:
            tc=F9-.10; u=t-tc; en=sm(t,T3+.05,.36); A,B,C=1.35,.72,.26; b=HD+14*(1-en)**2 if t<tc-.36 else HD*max(0,1-((t-tc+.36)/.36)**2); k=max(0,u); setg(q1,(0,0,b+A if u<0 else A),(0,0,0),1-.14*math.sin(math.pi*min(1,k/.12))); z2=b+2*A+B if u<0 else 2*A+B+min(9*HD,26*k-13*k*k if k<1 else 13); z3=b+2*A+2*B+C if u<0 else 2*A+2*B+C+75*k; setg(q2,(0,0,z2)); setg(q3,(0,0,z3)); trl=(2*A+2*B,min(z3,60)-.1,.42,u>0); up9=1.
    for n,gs in((("bb",[bb]),("tb",[tb]),("p",[p1,p2]),("q",[q1,q2,q3]))):
        for g in gs: [show(o,vis[n]) for o in g.children_recursive if o.type=="MESH"]
    if PF<=t<PF+.3: k=(t-PF)/.3; bb.location.x=-9*k*k; tb.location.z+=0
    if T3<=t<T3+.25: k=(t-T3)/.25; p1.location.x=-16*k*k
    streak(*trl); cs=math.exp(-((t-CR-.05)/.10)**2) if t>CR-.03 else 0; show(star,cs>.05); star.location=(0,-1.1,.42+2*R+.05); star.scale=(1.5*cs+.2,)*3; star.rotation_euler=(0,.3+2*(t-CR),0)
    # the friend who carries the balls steps aside
    out=sm(t,DR-.10,.34); y=fr[0]; j=hop(t,DR-.10,.34,.35); x0=-2.12*out; 
    look=(0,0,3.6) if t<DR else (0,0,1.6) if t<TC else (0,0,min(9,tb.location.z)) if t<PF else (0,0,8.)
    y.pose(t,(x0,1.5*out,1.-.045*math.exp(-((t-.12)/.05)**2)-.03*math.exp(-((t-.48)/.05)**2)),y.see(look) if t>DR else (0,1.1),1. if t<DR+.3 or t>TC+.1 else .1,j+hop(t,TC+.5,.4,.5)+hop(t,TC+1.0,.4,.4)+hop(t,F9+.4,.4,.5),(1.6,4.4,7.0,9.8,12.6,15.1,18.2,21.0,23.9),turn=.25*out)
    for i,f in enumerate(fr[1:]): f.pose(t,(2.35,2.6,.95),f.see(look if t>.5 else (0,0,4)),1. if t<DR+.3 or t>TC+.1 else .1,hop(t,TC+.45+.12*i,.42,.6)+hop(t,TC+1.0+.12*i,.42,.45)+hop(t,CR+.25+.1*i,.4,.45)+hop(t,F9+.3+.12*i,.42,.6),[b+.5*i for b in(1.2,3.9,6.6,9.3,12.2,15.6,18.7,21.6,24.2)],turn=-.15)
    a=sm(t,TC+.02,.55)*(1-sm(t,WHY,.5)); w=lerp(6.3,9.0,a); tz=lerp(2.95,4.1,a); n_=sm(t,WHY,.5)*(1-sm(t,PF+.05,.5)); w=lerp(w,5.7,n_); tz=lerp(tz,2.55,n_); w=lerp(w,19.,up9); tz=lerp(tz,8.6,up9)
    camera((.5*math.sin(t*.25),-17.-9*a-18*up9,lerp(tz+2.6,tz+1.,max(a,up9))),(0,0,tz),w)
    anchor("b",tuple(bb.location)); anchor("t",tuple(tb.location)); anchor("z0",(0,0,Z0)); [anchor("m%d"%k,(0,0,Z0+k*HD)) for k in range(10)]; anchor("s",(0,0,Z0+HD)); anchor("rt",(R+.25,0,R))
if __name__=="__main__": build(); run(pose)
