"""A bagel cut into a knot with one cut: the blade turns one and a half times on its way around, so the one piece goes around twice and through the hole three times (a trefoil). At the end one turn (two linked rings) beside it, and a whole bagel for the question."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import importlib.util as iu
q_=iu.spec_from_file_location("s76scene",D_+"/../s76/scene.py"); m_=iu.module_from_spec(q_); q_.loader.exec_module(m_); pt,nrm,strand,seeds=m_.pt,m_.nrm,m_.strand,m_.seeds
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
R,r=2.0,.95; A0=-math.pi/2; TW=1.5; th=lambda q:TW*(q-A0)+A0; T2=Q("tworings",1e9)      # tube angle of the cut line at ring angle q
EL=math.radians(35); T0=np.array([0,.2,1.75]); UP=np.array([0,math.sin(EL),math.cos(EL)]); CAM=np.array([0,-math.cos(EL),math.sin(EL)])
def scr(x,y,d=0.): return tuple(T0+np.array([x,0,0])+y*UP+d*CAM)      # a place in the picture: right, up, towards the camera
def bagel(name,cr,N=144):
    W=ring(name,R,r,cr,N,48); d=W.data; uv=d.uv_layers.new()
    for p in d.polygons:      # same crust as the pieces
        c=[d.vertices[d.loops[i].vertex_index].co for i in p.loop_indices]; u=[math.atan2(v.y,v.x)%math.tau for v in c]; w=[math.atan2(v.z,math.hypot(v.x,v.y)-R)%math.tau for v in c]; u=[x+math.tau if max(u)-x>math.pi else x for x in u]; w=[x+math.tau if max(w)-x>math.pi else x for x in w]
        for i,x,y in zip(p.loop_indices,u,w): uv.data[i].uv=(x/math.pi,y/math.tau)
    return W
def build():
    global whole,sW,knot,KV,KN,KA,sK,SV,SN,SA,G,GK,GL,GW,kn,ln,ln2,bead,fr,key,fill
    room(wall=9.6); key,fill=lights(2700,700,size=5); board(9.8,8.6); prism("bd",[(x*3.3,y*2.3) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))],0,.14,mat("walb",rough=.45,tex="walnut",rep=(.5,1.),coat=.2),None,.18,.06)
    cr=mat("bagel",rough=.38,tex="bagel",spec=.45,coat=.12); cb=mat("crumb","#FFF0C8",rough=.9,tex="bread",rep=(1.,1.),spec=.15,emit=.10); sd=mat("seed","#F6E6BE",.6); g=mat("glow","#FFE14A",emit=8.)
    rg=np.random.default_rng(4); S=[(x,y,z) for x,y,z in zip(rg.random(190)*math.tau,math.pi/2+(rg.random(190)-.5)*2.3,rg.random(190)*3.2)]
    whole=bagel("whole",cr); sW=seeds("sw",S,sd)
    b=np.linspace(A0,A0+2*math.tau,321); NP,NS=26,8; knot,KV,KN=strand("K",b,th(b),[cr,cb],NP,NS); KA=np.r_[np.repeat(b,NP+1),np.repeat(b,NS+1)]
    L=[]      # every seed: which of the two rounds it sits on
    for a,p,w in S:
        a0=(a-A0)%math.tau+A0
        for l in(0,1):
            u=(p-th(a0+math.tau*l))%math.tau
            if .09<u<math.pi-.09: L.append((a0+math.tau*l,p,w))
    sK=seeds("sk",L,sd); SV=np.array([v.co[:] for v in sK.data.vertices]); SA=np.repeat([x[0] for x in L],len(SV)//len(L)); SN=nrm(SA,th(SA))
    a=np.linspace(0,math.tau,145); HA,_,_=strand("A",a,a,[cr,cb]); HB,_,_=strand("B",a,a+math.pi,[cr,cb]); frm=lambda x,y:(y-x)%math.tau; far=lambda q:min(q%math.pi,math.pi-q%math.pi)>.09; sA=seeds("sa",[s for s in S if frm(*s[:2])<math.pi and far(frm(*s[:2]))],sd); sB=seeds("sb",[s for s in S if frm(*s[:2])>math.pi and far(frm(*s[:2]))],sd)
    ln=[mesh(f"l{i}",*tube(pt(np.linspace(0,1,160),np.zeros(160)),.032,8),g) for i in range(2)]; ln2=mesh("l3",*tube(pt(np.linspace(0,1,260),np.zeros(260)),.050,8),g); bead=ball("bead",(0,0,0),.30,mat("bead","#F2545B",.2,coat=.8,emit=.4),32)
    G=group("G",[whole,sW]+ln); GK=group("GK",[knot,sK,ln2,bead]); GK.rotation_mode="ZYX"; GA=group("GA",[HA,sA]); GL=group("GL",[GA,HB,sB]); GA.parent=GL; GA.location=(0,-1.60,0); GA.rotation_euler=(0,-math.pi/2,0)
    w2=bagel("whole2",cr); GW=group("GW",[w2,seeds("s2",S,sd)])
    if T2<1e8:      # only in the long film: two full turns, two rings that are linked twice
        global two; two=[]; a=np.linspace(A0,A0+math.tau,161)
        for i,col in enumerate(("#FFE14A","#FF4FA3")):
            f=lambda q,i=i:2*(q-A0)+A0+i*math.pi; o,V,N=strand("PQ"[i],a,f(a),[cr,cb]); L=[((x-A0)%math.tau+A0,p,w) for x,p,w in S if .09<(p-f((x-A0)%math.tau+A0))%math.tau<math.pi-.09]; z=seeds(f"s{i}t",L,sd); X=np.array([v.co[:] for v in z.data.vertices]); Z=np.repeat([x[0] for x in L],len(X)//len(L))
            two.append((f,o,V,N,np.r_[np.repeat(a,27),np.repeat(a,9)],z,X,nrm(Z,f(Z)),Z,mesh(f"lt{i}",*tube(pt(np.linspace(0,1,200),np.zeros(200)),.05,8),mat(f"glow{i}",col,emit=(8.,2.6)[i]))))
        two.append(group("GT",[o for q in two for o in(q[1],q[5],q[9])])); two[2].rotation_mode="ZYX"
    kn=Knife(2.95,.42); kn.g.scale=(.8,)*3; kn.g.parent=G
    fr=[Friend("yellow",-2.9,5.9,.35,1.2),Friend("pink",2.9,5.9,.35,1.2,lean=-.28)]
def warp(V,N_,A,op,s,Rn):
    """every slice of the piece moves away from the cut by op, gets s times as thick, and the ring gets the radius Rn"""
    e=np.stack([np.cos(A),np.sin(A),0*A],-1); return e*Rn+(V-e*R)*s+N_*op
def pose(t):
    push,around,blade,openit,still,tied,three,undo,full,rings_,onehalf,what=[Q(k) for k in("push","around","blade","openit","still","tied","three","undo","full","rings_","onehalf","what")]; end=Q("total",30.)
    K0=around-.10; KD=max(2.,openit-K0-.40); u=max(0.,min(1.,(t-K0)/KD)); u=u*u*(3-2*u)*.35+u*.65; ak=A0+math.tau*u; cutd=t>=K0+KD+.05
    pl=sm(t,openit-.02,1.35); tug=sum(math.sin(math.pi*max(0,min(1,(t-undo-.15-.48*i)/.42)))for i in range(3)); op=.74*pl+.13*tug; s=1-.12*pl; Rn=R+.06*pl+.10*tug; away=sm(t,full-.25,.75)
    rise=sm(t,push-.75,.8); z=1.09+1.45*rise+.05*math.sin(t*1.7)*rise; G.location=(0,-.2,z+drop(t,-.05,2.6,.40)); G.rotation_euler=(.18*rise,0,.12*math.sin(t*.6)*rise)
    for o in(whole,sW): show(o,not cutd)
    for o in(knot,sK): show(o,cutd)
    for i,o in enumerate(ln):
        on=u>.002 and not cutd; show(o,on)
        if on: q=np.linspace(A0,max(ak,A0+.02),160); move(o,tube(pt(q,th(q)+i*math.pi,r+.012),.032,8)[0])
    if cutd:
        move(knot,warp(KV,KN,KA,op,s,Rn)); move(sK,warp(SV,SN,SA,op,s,Rn)); k=(1-.09*pl)*(1-.43*away); hero=np.array([0,-.2,z])*(1-pl)+np.array(scr(0,.42,2.0))*pl; at=hero*(1-away)+np.array(scr(1.98,2.02,1.2))*away
        GK.location=tuple(at); GK.scale=(k,)*3; GK.rotation_euler=(.18*rise+.66*pl+.10*math.sin(t*1.3)*pl,.14*math.sin(t*.9)*pl,.12*math.sin(t*.6)*rise*(1-pl)+pl*(.30+.26*(t-openit)))
    else: GK.scale=(1,1,1)
    # a bright line and a ball run along the whole piece: twice around, then back at the start
    v=max(0.,min(1.,(t-still-.05)/max(1.,tied+.95-still))); on=cutd and t>still+.05; f2=sm(t,three-.10,.25); show(ln2,on and f2<.98); show(bead,on and v<1)
    c=lambda q,h:warp(pt(q,th(q)+math.pi/2,r+h),nrm(q,th(q)),q,op,s,Rn)
    if on: q=np.linspace(A0,A0+2*math.tau*max(v,.004),260); move(ln2,tube(c(q,.02),.050*(1-f2)+.001,8)[0]); bead.location=tuple(c(np.array([A0+2*math.tau*v]),.16)[0])
    # the knife: handle side at the tube angle th+180 degrees, edge leading
    ink=sm(t,push-.45,.5); out=sm(t,K0+KD,.4)
    if ink>0 and out<1:
        er=Vector((math.cos(ak),math.sin(ak),0)); et=Vector((-math.sin(ak),math.cos(ak),0)); p=th(ak)+math.pi; d=er*math.cos(p)+Vector((0,0,math.sin(p))); X=-d; Z_=-et; Y=Z_.cross(X); M=Matrix((X,Y,Z_)).transposed(); w=er*R+d*(r+.10+3.6*(1-ink)+4.5*out); kn.pose(tuple(w),M.to_euler(),True)
    else: kn.pose((0,0,-60),on=False)
    # at the end: one turn on the left, a whole bagel below
    a=sm(t,full-.10,.6); l=1.-a; GL.location=scr(-1.98-5*l*l,2.02,1.2); GL.scale=(.52,)*3; GL.rotation_euler=(.34+.08*math.sin(t*1.2),.0,.50+.20*(t-full)); [show(o,t>full-.12) for g_ in GL.children for o in([g_] if g_.type=="MESH" else g_.children)]
    b=(t-what+.05)/.40; h=pop_(b); GW.location=scr(-.25,-1.60,1.6); GW.scale=(max(.001,.56*h),)*3; GW.rotation_euler=(.55,0,.5*(t-what)); [show(o,b>0) for o in GW.children]
    if T2<1e8:
        m=sm(t,T2-.15,.55); up=sm(t,T2-.20,.60); dn=np.array(scr(-.25,-1.60,1.6)); ce=np.array(scr(0,-.20,2.2)); at=dn*(1-m)+ce*m; k=max(.001,.56*h)*(1-m)+.92*m; cut2=t>T2+.52; p2=sm(t,T2+.50,1.05); tg2=sum(math.sin(math.pi*max(0,min(1,(t-Q("twice")-.20-.50*i)/.44))) for i in range(3))
        GW.location=tuple(at); GW.scale=(k,)*3; GW.rotation_euler=(.55+.29*p2,0,.5*(t-what)); [show(o,b>0 and not cut2) for o in GW.children]; GT=two[2]; GT.location=tuple(at); GT.scale=(k,)*3; GT.rotation_euler=(.55+.35*p2+.08*math.sin(t*1.3)*p2,.10*math.sin(t*.9)*p2,.5*(t-what)); GL.location=(Vector(GL.location)+Vector(tuple(7.5*up*up*UP))); GK.location=(Vector(GK.location)+Vector(tuple(7.5*up*up*UP)))
        for f,o,V,N_,A_,z_,X_,M_,Z_,l_ in two[:2]:
            show(o,cut2); show(z_,cut2); o2=.66*p2+.12*tg2; n=max(0.,min(1.,(t-T2-.12)/.42)); show(l_,n>0 and (cut2 or f is two[0][0] or True))
            if cut2: move(o,warp(V,N_,A_,o2,1-.10*p2,R+.06*p2+.08*tg2)); move(z_,warp(X_,M_,Z_,o2,1-.10*p2,R+.06*p2+.08*tg2))
            if n>0: q=np.linspace(A0,A0+math.tau*max(n,.01),200); move(l_,tube(warp(pt(q,f(q)+math.pi/2,r+.02),nrm(q,f(q)),q,o2 if cut2 else 0.,1-.10*p2 if cut2 else 1.,R+(.06*p2+.08*tg2 if cut2 else 0.)),.050,8)[0])
    b_=(1.5,3.9,6.8,10.1,13.7,17.4,20.8,24.6,28.1,31.7,34.9); tg=(0,-.2,2.2)
    if K0<t<K0+KD: tg=tuple(G.matrix_world@Vector((R*1.4*math.cos(ak),R*1.4*math.sin(ak),0)))
    jy=lambda i:hop(t,.36+.05*i,.40,.42)+hop(t,tied+.25+.12*i,.42,.55)+hop(t,rings_+.1+.1*i,.42,.45)
    for i,f in enumerate(fr): f.at=np.array([*f.p]); f.pose(t,None,f.see(tg),1.-.8*sm(t,undo+.1,.25)*(1-sm(t,undo+1.5,.3)),jy(i),[x+.4*i for x in b_],turn=(.22,-.22)[i])
    Rr=21.; camera(tuple(T0+Rr*np.array([.02*math.sin(t*.3)*(1-away),-math.cos(EL),math.sin(EL)])),tuple(T0),7.9-.45*sm(t,0,4.)+1.15*pl)
    if os.environ.get("THUMB"):      # picture for the long film: a whole bagel with the knife, and beside it the knot
        place=lambda x,y,d=0.: tuple(T0+np.array([x,0,0])+y*UP+d*CAM)
        for o in GL.children: [show(z_,False) for z_ in([o] if o.type=="MESH" else o.children)]
        [show(o,True) for o in GW.children]; show(whole,False); show(sW,False); GW.location=place(-4.60,-.50,1.0); GW.scale=(.71,)*3; GW.rotation_euler=(.50,0,.35)
        move(knot,warp(KV,KN,KA,.74,.88,R+.06)); move(sK,warp(SV,SN,SA,.74,.88,R+.06)); show(knot,True); show(sK,True); show(ln2,False); show(bead,False); GK.location=place(1.95,-.02,1.6); GK.scale=(.74,)*3; GK.rotation_euler=(.82,0,.62)
        f=fr[0]; H=f.pose(0,(-1.02,3.5,1.98),(.70,-.35),1.,0.,(),turn=.12); show(f.m,False); fr[1].pose(0,(0,30,-9),on=False); v=Matrix.Rotation(.12,3,"Z")@Matrix.Rotation(RX,3,"X")@Vector((0,-.90,-.44)); o=ball("omo",tuple(H+v*1.17),.27,mat("mouth"),32); o.scale=(1.,.35,1.25); o.rotation_euler=(RX+.45,0,.12)
        for ew,pu,ld,d in f.eyes: w=(Vector(ew.location)-Vector(H)).normalized(); ew.scale=(1.22,)*3; pu.scale=(1.15,)*3; pu.location=Vector(pu.location)+w*.085*f.k
        camera(tuple(T0+21.*np.array([0,-math.cos(EL),math.sin(EL)])),tuple(T0),6.05)
    mx=GK.matrix_basis
    for j,a_ in enumerate(cross()): anchor(f"x{j}",tuple(mx@Vector(tuple(c(np.array([a_]),.05)[0]))))
    anchor("L",scr(-1.98,.30,1.2)); anchor("K",scr(1.98,.30,1.2)); anchor("W",scr(-.25,-1.60,2.6)); anchor("cen",scr(0,.42)); anchor("bead",tuple(mx@bead.location))
def cross():
    """where the piece passes over itself, seen from above: the middle of the slice is right on top of the ring (tube angle 90 degrees)"""
    o=[]
    for m in range(-2,12):
        q=A0+(math.pi/2+math.tau*m-math.pi/2-A0)/TW
        if A0-1e-6<=q<A0+2*math.tau-1e-3: o.append(q)
    return o
def pop_(x): return 0. if x<=0 else 1. if x>=1 else 1-(1-x)**3*math.cos(x*6.)
if __name__=="__main__": build(); run(pose)
