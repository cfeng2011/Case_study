"""The floor is lava: a 9 by 4 board closes a 6 by 6 hole after one cut like a staircase."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e9
U=.62; HC=np.array([0.,1.30]); HS=6*U; BC=np.array([0.,-2.62]); TH=.28; GO=Q("go",8.); C0,C1=GO-.05,GO+1.60; SL=Q("slide",10.)-.05; FIT=Q("fits",12.); WHY=Q("why",13.); SIX=Q("six",15.); X0=Q("screen",17.)-.25
b2=lambda P: [((x-4.5)*U,(y-2)*U) for x,y in P]
LA=[(0,0),(6,0),(6,2),(3,2),(3,4),(0,4)]; LB=[(6,0),(9,0),(9,4),(3,4),(3,2),(6,2)]; CUT=np.array(b2([(6,0),(6,2),(3,2),(3,4)]))
def lavamat():
    m=bpy.data.materials.new("lava"); m.use_nodes=True; T=m.node_tree; b=T.nodes["Principled BSDF"]; n=T.nodes.new("ShaderNodeTexNoise"); n.noise_dimensions="4D"; n.name="n"; I=n.inputs; I["Scale"].default_value=.85; I["Detail"].default_value=5; I["Roughness"].default_value=.55; I["Distortion"].default_value=1.3; g=T.nodes.new("ShaderNodeTexCoord"); T.links.new(g.outputs["Object"],n.inputs["Vector"]); r=T.nodes.new("ShaderNodeValToRGB"); e=r.color_ramp.elements; e[0].position=.36; e[0].color=lin("#260502"); e[1].position=.76; e[1].color=lin("#FFD21E"); q=e.new(.45); q.color=lin("#B42000"); q=e.new(.58); q.color=lin("#FF6E00"); T.links.new(n.outputs[0],r.inputs[0]); T.links.new(r.outputs[0],b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=1.12; b.inputs["Base Color"].default_value=lin("#200400"); b.inputs["Roughness"].default_value=.5; return m,n
def sofa(at):
    c=mat("sofa","#14A79B",.85,sheen=.5,spec=.2); d=mat("sofad","#0E857C",.85,sheen=.4,spec=.2); P_=[box("sb",(0,0,.38),(6.0,1.7,.55),d,.10),box("s1",(-1.44,-.06,.80),(2.86,1.66,.40),c,.17),box("s2",(1.44,-.06,.80),(2.86,1.66,.40),c,.17),box("b1",(-1.44,.92,1.55),(2.86,.52,1.5),c,.22),box("b2",(1.44,.92,1.55),(2.86,.52,1.5),c,.22),box("a1",(-3.14,.05,.78),(.62,1.95,1.30),c,.26),box("a2",(3.14,.05,.78),(.62,1.95,1.30),c,.26)]
    g=group("sofa",P_); g.location=at; return g
def build():
    global ba,spl,seam,A,B,whole,line,lava,nz,glow,bub,emb,ye,pk,saw,tiles,dust,tv,fr
    reset("#4A5A92",.86,expo=.42); a=HS/2+.02; hx,hy=HC; f=mat("fl","#FFFFFF",.42,"floor",(.55,1.1),spec=.4,coat=.15); rk=mat("rock","#3B1D14",.9)
    for k,P in enumerate(([(-16,-14),(-a,-14),(-a,8),(-16,8)],[(a,-14),(16,-14),(16,8),(a,8)],[(-a,-14),(a,-14),(a,hy-a),(-a,hy-a)],[(-a,hy+a),(a,hy+a),(a,8),(-a,8)])): prism("floor%d"%k,P,-.34,0,f,uvs=.20,bev=.012)
    for x,y,w,l in((-a-.3,hy,.6,HS+1.2),(a+.3,hy,.6,HS+1.2),(0,hy-a-.3,HS,.6),(0,hy+a+.3,HS,.6)): box("rk",(x,y,-1.24),(w,l,1.8),rk)
    m,nz=lavamat(); lava=mesh("lava",[(-a,hy-a,-.92),(a,hy-a,-.92),(a,hy+a,-.92),(-a,hy+a,-.92)],[(0,1,2,3)],m,smooth=False)
    glow=area("glow",(0,hy,-.84),(0,hy,5),HS*.9,620,"#FF7A1E"); glow.visible_camera=False
    box("wall",(0,7.3,6),(48,.4,13),mat("wall","#FFFFFF",.9,"wall",(1.1,1.1),spec=.1),0,uvs=.14); box("skirt",(0,7.05,.45),(48,.3,.9),mat("white","#F4EEE2",.5),.05); sofa((0,4.95,0)); lights(1500,480,key=(-7,-9,15),size=5)
    for i,(x,k,c) in enumerate(((-2.5,3,"#FFD338"),(2.5,4,"#FF7FA8"))):
        box("pf",(x,7.02,4.6),(2.0,.16,2.0),mat("wal",rough=.4,tex="walnut",rep=(.5,1.),coat=.4),.07); box("pp",(x,6.95,4.6),(1.66,.08,1.66),mat("paper","#FBF4E4",.8),.01); q=[(x+.56*math.cos(math.pi/2+math.pi/k*(k==4)+j*math.tau/k),6.89,4.6-.10*(k==3)+.56*math.sin(math.pi/2+math.pi/k*(k==4)+j*math.tau/k)) for j in range(k)]; mesh("ps",q,[tuple(range(k))],mat("pic"+c,c,.6),smooth=False)
    oak=mat("oakb","#FFFFFF",.45,"oak",(.9,1.5),spec=.4,coat=.2); sd=mat("oaks","#C99A5E",.6); whole=prism("whole",b2([(0,0),(9,0),(9,4),(0,4)]),0,TH,oak,sd,.16,.03); A=prism("A",b2(LA),0,TH,oak,sd,.16,.022); B=prism("B",b2(LB),0,TH,oak,sd,.16,.022)
    dk=mat("slit","#3A2110",.9); line=[]
    for p,q in zip(CUT[:-1],CUT[1:]): L=np.linalg.norm(q-p); o=box("slit",(0,0,0),(1,.05,.012),dk); line.append((o,p,q,L))
    bm_=mat("bub","#FF6A00",.35,emit=.95); bub=[ball("bub",(0,0,-9),1.,bm_,24) for _ in range(9)]; em_=mat("emb","#FFB52E",.5,emit=5.); emb=[ball("emb",(0,0,-9),1.,em_,10) for _ in range(30)]; spl=[ball("spl",(0,0,-9),1.,em_,12) for _ in range(16)]; ba=beachball("beach",.56)
    seam=[]
    for (p,q,w) in(((6,0),(6,2),0),((6,2),(3,2),2),((3,2),(3,4),2),((3,4),(0,4),1)):
        p,q=[np.array(b2([v])[0]) for v in(p,q)]; L=np.linalg.norm(q-p); m=(p+q)/2; o=box("seam",(m[0],m[1],TH),(L if abs(q-p)[0]>abs(q-p)[1] else .045,.045 if abs(q-p)[0]>abs(q-p)[1] else L,.014),dk); o.parent=A; seam.append((o,w))
    saw=Saw(2.3); ye=Friend("yellow",-1.35,4.6,1.00+.66,.66,lean=-.12); pk=Friend("pink",1.35,4.6,1.00+.66,.66,lean=.12)
    cA=mat("tA","#2F86FF",.35,coat=.3); cB=mat("tB","#FF5C93",.35,coat=.3); tiles=[]
    for j in range(4):
        for i in range(9): inA=(i<6 if j<2 else i<3); o=box("tile",(0,0,-9),(U*.84,U*.84,.07),cA if inA else cB,.03,2); tiles.append((o,i,j,inA))
    d_=mat("dust","#E6C594",.9); dust=[ball("dust",(0,0,-9),1.,d_,10) for _ in range(46)]
    V=.335; tv=group("tv",[box("tvb",(0,0,.10),(16*V+.18,9*V+.18,.16),mat("tvk","#10131C",.35,spec=.5),.06),mesh("tvs",[(-8*V,-4.5*V,.19),(8*V,-4.5*V,.19),(8*V,4.5*V,.19),(-8*V,4.5*V,.19)],[(0,1,2,3)],mat("tvp",tex="card104",emit=.55,rough=.25),[(.03,.045),(.685,.045),(.685,.60),(.03,.60)],smooth=False)])
    if WIDE>1:      # the film: the screen in two halves with steps 4 wide and 3 high
        global tH,tln; tH=[]; m2=bpy.data.materials["tvk"]; mp=bpy.data.materials["tvp"]; STP=[(12,0),(12,3),(8,3),(8,6),(4,6),(4,9)]; gl=mat("cutl","#FFD83A",.4,emit=3.)
        for nm,P in(("tL",[(0,0)]+STP+[(0,9)]),("tU",[(12,0),(16,0),(16,9),(4,9)]+STP[:0:-1])):
            q=[((x-8)*V,(y_-4.5)*V) for x,y_ in P]; ob=prism(nm,q,.02,.16,m2,None,.16,.03); pic=mesh(nm+"p",[(x,y_,.186) for x,y_ in q],[tuple(range(len(q)))],mp,[(.03+.655*(x/16),.045+.555*(y_/9)) for x,y_ in P],smooth=False); tH.append(group(nm+"g",[ob,pic]))
        tln=[]
        for (x0,y0),(x1,y1) in zip(STP[:-1],STP[1:]): L=math.hypot(x1-x0,y1-y0)*V; tln.append((box("tln",(0,0,0),(1,.07,.03),gl),np.array([(x0-8)*V,(y0-4.5)*V]),np.array([(x1-8)*V,(y1-4.5)*V]),L))
    s=6*V; w=.07; y=mat("fry","#FFC93C",.4,emit=.9); fr=group("fr",[box("f",(0,-s,0),(2*s+w,w,w),y,.02),box("f",(0,s,0),(2*s+w,w,w),y,.02),box("f",(-s,0,0),(w,2*s+w,w),y,.02),box("f",(s,0,0),(w,2*s+w,w),y,.02)])
RNG=np.random.default_rng(7); BP=np.c_[RNG.uniform(-.82,.82,(40,2))*HS/2,RNG.uniform(0,1,40),RNG.uniform(.16,.30,40)]; EP=np.c_[RNG.uniform(-.85,.85,(30,2))*HS/2,RNG.uniform(0,1,30),RNG.uniform(.6,1.2,30),RNG.uniform(-.4,.4,(30,2))]; DP=np.c_[RNG.uniform(0,1,46),RNG.uniform(-1,1,(46,2)),RNG.uniform(.5,1,46)]
def boards(t):
    """places of the two halves: (offset in the plane, height) for A and for B; B slides one step (3 left, 2 up)"""
    k=sm(t,SL,.55); st=np.array([-3.,2.])*U*k; lift=.34*math.sin(math.pi*min(1,max(0,(t-SL)/.55))); f0=FIT-.50; u=min(1,max(0,(t-f0)/.58)); m=u*u*(3-2*u); goal=HC-np.array([-1.5,1.])*U      # the middle of the square is (-1.5,+1) away from the middle of the board
    at=BC*(1-m)+goal*m; z=.02+1.5*math.sin(math.pi*u)**.8*(u<1)-(TH-.045)*(1 if u>=1 else sm(u,.86,.14)); return at,z,st,lift
def pose(t):
    nz.inputs["W"].default_value=.22*t+3; closed=t>=FIT+.06; fl=1+.10*math.sin(t*7.3)+.07*math.sin(t*12.1); glow.data.energy=620*fl*(0 if closed else 1)
    for i,o in enumerate(bub):
        T_=1.25+.1*i; n=int(t/T_+BP[i,2]); u=(t/T_+BP[i,2])%1; q=BP[(i+9*n)%40]; r=q[3]*(u/.85)**.5 if u<.85 else q[3]*(1+.5*(u-.85)/.15); o.location=(HC[0]+q[0],HC[1]+q[1],-.92); z=.8 if u<.85 else .8*(1-(u-.85)/.15)**2; o.scale=(r,r,max(.01,r*z)); show(o,not closed)
    for i,o in enumerate(emb): u=(t/1.9*EP[i,3]+EP[i,2])%1; o.location=(HC[0]+EP[i,0]+EP[i,4]*u+.10*math.sin(6*u+i),HC[1]+EP[i,1]+EP[i,5]*u,-.9+3.6*u); r=.035*(1-u)+.004; o.scale=(r,)*3; show(o,t<FIT-.15)
    hb=.60; zb=2.3-8.*t*t if t<hb-.03 else -.30-.55*(t-hb); ba.location=(HC[0]+.10,HC[1]-.05,zb); ba.rotation_euler=(.5+1.6*min(t,hb),.35+.6*min(t,hb)+.10*math.sin(9*(t-hb))*(t>hb),0); show(ba,t<1.9); sqb=.10*math.sin(16*(t-hb))*math.exp(-5*(t-hb)) if t>hb else 0; ba.scale=(1+sqb,1+sqb,1-sqb)
    for i,o in enumerate(spl): u=t-hb; on=0<u<.9; a_=2.4*i; v_=1.1+.5*math.sin(3.1*i); o.location=(HC[0]+.1+(.45+v_*u)*math.cos(a_),HC[1]+(.45+v_*u)*math.sin(a_),-.85+(4.2+1.1*math.sin(1.7*i))*u-7.5*u*u); o.scale=(.085*(1-u*.7) if on else .001,)*3; show(o,on and o.location.z>-.95)
    at,z,st,lift=boards(t); cut=t>=C1; show(whole,not cut); show(A,cut); show(B,cut); [show(o,cut and (w==2 or w==0 and t<SL+.1 or w==1 and t>SL+.45)) for o,w in seam]; whole.location=(*BC,.02); A.location=(*at,z); B.location=(*(at+st),z+lift)
    Ls=np.array([q[3] for q in line]); S_=Ls.sum(); p=min(1,max(0,(t-C0-.08)/(C1-C0-.16)))*S_; c=np.r_[0,np.cumsum(Ls)]; sp=None
    for (o,a,b,L),s0 in zip(line,c):
        v=min(L,max(0,p-s0)); show(o,t>C0 and not cut and v>0); d=(b-a)/L; o.scale=(max(v,1e-3),1,1); o.rotation_euler=(0,0,math.atan2(d[1],d[0])); m=a+d*v/2; o.location=(BC[0]+m[0],BC[1]+m[1],.02+TH)
        if v>0 or s0==0: sp=a+d*v
    AN=[math.pi/2,math.pi,math.pi/2]; w_=.16; an=AN[0]+(AN[1]-AN[0])*sm(p,c[1]-w_,2*w_)+(AN[2]-AN[1])*sm(p,c[2]-w_,2*w_); inn=1-sm(t,C0-.40,.40); out=sm(t,C1,.35); k=inn+out; d=np.array([math.cos(an),math.sin(an)]); o_=-1.0+.34*math.sin(t*21); q=sp+d*(o_-.2)+np.array([2.9,-2.2])*k; saw.pose((BC[0]+q[0],BC[1]+q[1],.02+TH*.25+1.7*k),(0,-.16,an),on=C0-.40<t<C1+.35)
    for i,o in enumerate(dust):
        u0=C0+.10+(C1-C0-.2)*DP[i,0]; u=(t-u0)/.55
        if 0<u<1:
            pp=(u0-C0-.08)/(C1-C0-.16)*S_; j=min(2,int(np.searchsorted(c,pp,"right"))-1); l_,a,b,L=line[j]; g=a+(b-a)*(pp-c[j])/L; o.location=(BC[0]+g[0]+DP[i,1]*.7*u,BC[1]+g[1]+DP[i,2]*.5*u,.02+TH+1.9*DP[i,3]*u*(1-u)*1.1); o.scale=(.032,)*3
        else: o.location=(0,0,-9)
        show(o,0<u<1)
    for n_,(o,i,j,inA) in enumerate(tiles):      # the 36 squares: first as 9 by 4 on the floor, then on the lid as 6 by 6
        t0=WHY+.022*(i+9*(3-j)); g=min(1,max(0,(t-t0)/.22)); g=g*(1+.35*math.sin(math.pi*g)); a=np.array([(i+.5-4.5)*U,(j+.5-2)*U])+BC; ij=np.array([i,j],float)+(0 if inA else np.array([-3,2])); b=np.array([(ij[0]+.5-3)*U,(ij[1]+.5-3)*U])+HC; h0=SIX-.12+.016*n_; u=min(1,max(0,(t-h0)/.42)); m=a*(1-u)+b*u; o.location=(m[0],m[1],lerp(.05,.085,u)+1.5*4*u*(1-u)*.5); o.rotation_euler=(math.pi*2*u*(1 if inA else -1)*0,0,0); k=g*(1-sm(t,X0-.15,.25)); o.scale=(max(k,1e-3),)*3; show(o,t>t0 and k>.01)
    for f,sx in((ye,-1),(pk,1)):
        s0=np.array([sx*1.35,4.6,1.66]); j1=FIT+.55+(.16 if sx>0 else 0); l0=np.array([sx*.75,HC[1]+.3,.10+.66]); j2=j1+1.0; l1=np.array([sx*2.62,-.35,.66]); scare=t<FIT; h=0.
        if t<j1: p_=s0; h=(hop(t,.25+.1*(sx>0),.36,.45)+hop(t,1.0+.1*(sx>0),.36,.3) if t<1.6 else 0)+hop(t,FIT+.05,.4,.4)
        elif t<j1+.5: u=(t-j1)/.5; p_=s0*(1-u)+l0*u+np.array([0,0,4*1.0*u*(1-u)])
        elif t<j2: p_=l0; h=hop(t,j1+.5,.34,.35)
        elif t<j2+.42: u=(t-j2)/.42; p_=l0*(1-u)+l1*u+np.array([0,0,4*.8*u*(1-u)])
        else: p_=l1
        tgt=(HC[0],HC[1],-.9) if t<2.6 else (BC[0],BC[1],.2) if t<FIT-.4 else (HC[0],HC[1],0) if t<WHY else (BC[0],BC[1],0) if t<SIX or t>X0 else (HC[0],HC[1],0)
        f.pose(t,tuple(p_),f.see(tgt),(-.55 if t<2.4 else .15) if scare else 1.,h,(1.35+.3*(sx>0),4.3,7.1,10.9,14.2,17.5,20.2),turn=-sx*(.10 if t<j1 else .55 if t>j2 else 0))
    x_=t>=X0; k=sm(t,X0,.5); tv.location=(BC[0],BC[1]+.10,.02+2.2*(1-k)); show(tv,x_); [show(o,x_) for o in tv.children]; fr.location=(HC[0],HC[1],.16); g=sm(t,Q("square",BIG)-.05,.4); fr.scale=(max(g,1e-3),)*3; [show(o,x_ and g>.01) for o in fr.children]
    if WIDE>1:
        V=.335; DO=Q("doit",1e9); GT=Q("get",1e9); cut2=t>=DO+.05; show(tv,x_ and not cut2); [show(o,x_ and not cut2) for o in tv.children]; k=sm(t,GT-.95,.5); u=min(1,max(0,(t-GT+.35)/.75)); m=u*u*(3-2*u); p_=(BC+np.array([0,.10]))*(1-m)+(HC+np.array([2.,-1.5])*V)*m; z=.02+1.3*math.sin(math.pi*u)**.8*(u<1)+.03*(u>=1)
        for g_,o_,l_ in((tH[0],np.zeros(2),0.),(tH[1],np.array([-4.,3.])*V*k,.30*math.sin(math.pi*k))): g_.location=(p_[0]+o_[0],p_[1]+o_[1],z+l_); show(g_,cut2); [show(o,cut2) for o in g_.children]
        S2=sum(q[3] for q in tln); pr=min(1,max(0,(t-DO-.15)/1.15))*S2; c2=0.
        for o,a_,b_,L in tln: v=min(L,max(0,pr-c2)); c2+=L; d_=(b_-a_)/L; on=cut2 and v>0 and t<GT-.90; show(o,on); o.scale=(max(v,1e-3),1,1); o.rotation_euler=(0,0,math.atan2(d_[1],d_[0])); q_=a_+d_*v/2; o.location=(BC[0]+q_[0],BC[1]+.10+q_[1],.225)
        v=sm(t,X0-.3,.9); camera((.25*math.sin(t*.3),-13.25-.45*v,14.6),(0,lerp(.37,-.10,v),.15),7.75-.12*sm(t,0,6)+.10*v)
    zo=sm(t,FIT-.4,.8)
    if WIDE<=1: camera((.25*math.sin(t*.3),-12.6,14.6),(0,lerp(1.02,1.10,zo),.15),7.15-.12*sm(t,0,6))
    a=HS/2; anchor("h6a",(HC[0],HC[1]-a,0)); anchor("h6b",(HC[0]-a,HC[1],0)); anchor("b9",(BC[0],BC[1]+2*U,TH)); anchor("b4",(BC[0]-4.5*U,BC[1],TH)); anchor("hole",(HC[0],HC[1],0)); anchor("brd",(BC[0],BC[1],TH)); V=.335; anchor("t16",(BC[0],BC[1]+.10-4.5*V,.2)); anchor("t9",(BC[0]-8*V,BC[1]+.10,.2)); anchor("f12",(HC[0],HC[1]+6*V,.16)); anchor("f12b",(HC[0]-6*V,HC[1],.16))
if __name__=="__main__": build(); run(pose)
