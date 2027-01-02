"""A rug of 9 by 16 feet in a room of 12 by 12 feet. It is unrolled, runs up the wall, then one cut like a staircase (steps of 3 by 4 feet); one piece moves over by one step and the square fits. The 3 x 4 fields of the rug are as big as one step, so the pattern goes on."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party,bedroom; party.RX=-.50
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
K=.6; RM=6*K; TH=.075; RB=.62; L1=12-RB; LW=1.6      # feet to units, half the room, rug thickness (feet), bend radius at the wall
PATH=[(0,12),(3,12),(3,8),(6,8),(6,4),(9,4)]; SEG=[np.array(b,float)-np.array(a,float) for a,b in zip(PATH,PATH[1:])]; LEN=[float(np.linalg.norm(s)) for s in SEG]; TOT=sum(LEN); CUM=np.concatenate([[0],np.cumsum(LEN)])
def frame(s):
    """a point of the way floor - bend - wall, its direction and its normal (feet)"""
    if s<=L1: return (s,0.),(1.,0.),(0.,1.)
    a=(s-L1)/RB
    if a<math.pi/2: return (L1+RB*math.sin(a),RB-RB*math.cos(a)),(math.cos(a),math.sin(a)),(-math.sin(a),math.cos(a))
    return (12.,RB+s-L1-RB*math.pi/2),(0.,1.),(-1.,0.)
def piece(name,cells):
    """a slab made of half-foot by quarter-foot cells; returns the object and the (u,v,h) of every vertex"""
    top,wv=mat("rugt",rough=.95,tex="rug9x16",spec=.1,sheen=.3,bump=.15),mat("rugb","#D9C29A",.95,spec=.1); V=[];F=[];M=[];UV=[]; idx={}; cs=set(cells)
    def vid(i,j,h,tag):
        k=(i,j,h,tag)
        if k not in idx: idx[k]=len(V); V.append((i*.5,j*.25,h*TH))
        return idx[k]
    uv=lambda i,j:(i*.5/9,j*.25/16)
    for i,j in cells:
        q=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)]; F.append(tuple(vid(a,b,1,"t") for a,b in q)); M.append(0); UV+=[uv(a,b) for a,b in q]; F.append(tuple(vid(a,b,0,"b") for a,b in q[::-1])); M.append(1); UV+=[uv(a,b) for a,b in q[::-1]]
        for (a,b),(c,d),n in(((i,j),(i+1,j),(i,j-1)),((i+1,j),(i+1,j+1),(i+1,j)),((i+1,j+1),(i,j+1),(i,j+1)),((i,j+1),(i,j),(i-1,j))):
            if n not in cs: g=(a!=c); F.append((vid(a,b,0,"r%d"%g),vid(c,d,0,"r%d"%g),vid(c,d,1,"r%d"%g),vid(a,b,1,"r%d"%g))); M.append(1); UV+=[uv(a,b),uv(c,d),uv(c,d),uv(a,b)]
    P=np.array(V,float); return mesh(name,P,F,[top,wv],UV,M),P
def onfloor(P,p):
    """the rug on the floor and up the wall, unrolled up to the length p (feet); the rest is a roll"""
    X=(P[:,0]-4.5)*K; Y=np.empty(len(P)); Z=np.empty(len(P)); D=.17; R0=math.sqrt(.11**2+D*max(0.,16-p)/math.pi); (cy,cz),T,N=frame(p); cy+=N[0]*R0; cz+=N[1]*R0
    for v in np.unique(P[:,1]):
        m=P[:,1]==v; h=P[m,2]
        if v<=p: (y,z),_,n=frame(v); Y[m]=y+n[0]*h; Z[m]=z+n[1]*h
        else: r=math.sqrt(max(.0121,R0*R0-D*(v-p)/math.pi)); f=math.tau/D*(R0-r); rr=r-h; Y[m]=cy+T[0]*rr*math.sin(f)-N[0]*rr*math.cos(f); Z[m]=cz+T[1]*rr*math.sin(f)-N[1]*rr*math.cos(f)
    return np.stack([X,(Y-6)*K,Z*K+.004],1)
def flat(P,bx,by,bz,cx,cy,z,wob=0.,t=0.): x=P[:,0]+bx-cx; y=P[:,1]+by-cy; return np.stack([x*K,y*K,P[:,2]*K+z+bz+.004+wob*(np.sin(x*.9+t*2.1)+np.sin(y*.8-t*1.7))],1)
def along(d):
    i=int(min(len(SEG)-1,np.searchsorted(CUM,d,side="right")-1)); f=min(1.,max(0.,(d-CUM[i])/LEN[i])); return np.array(PATH[i],float)+SEG[i]*f,math.atan2(SEG[i][1],SEG[i][0]),i
def sofa():
    a,b,w=mat("sofa","#FFB92E",.9,sheen=.3),mat("sofb","#FFCB5C",.9,sheen=.3),mat("leg","#6B4630",.5); return group("sofa",[box("s0",(0,0,.42),(3.3,1.05,.36),a,.12),box("s1",(0,.48,.86),(3.3,.34,1.05),a,.16)]+[box("s2",(s*1.62,0,.62),(.36,1.1,.66),a,.15) for s in(-1,1)]+[box("s3",(s*.72,-.08,.68),(1.38,.9,.26),b,.11) for s in(-1,1)]+[box("s4",(s*1.5,y,.12),(.12,.12,.26),w,.02) for s in(-1,1) for y in(-.4,.4)])
def lamp(): return group("lamp",[lathe("l0",[(0,0),(.34,0),(.34,.05),(.05,.09),(.05,2.1),(0,2.1)],mat("lb","#20304F",.4,metal=.4),32),lathe("l1",[(.42,1.85),(.24,2.45),(.22,2.45),(.40,1.85)],mat("ls","#FFF1C9",.7,emit=1.1),40)])
def plant():
    g=mat("lf","#2E9E57",.6,sheen=.2); o=[lathe("p0",[(0,0),(.25,0),(.34,.5),(.30,.5),(.28,.44),(0,.44)],mat("pot","#F4EEE2",.5),40)]
    for i in range(9): a=i*2.4; r=.16+.05*(i%3); b=ball("pf",(r*math.cos(a)*1.5,r*math.sin(a)*1.5,.70+.085*i),.2,g,20,(1.5,.55,.8)); b.rotation_euler=(.3,-.5,a); o.append(b)
    return group("plant",o)
def build():
    global A,B,PA,PB,fr,ed,sc,gaps,so,la,pl,dust,puffs
    room(wall=10.5,frames=False,wtex="wall2"); lights(2600,850,key=(-7,-11,16),size=5); wh=mat("trim","#FFFFFF",.5); wl=mat("rw","#8FD6CF",.9); cc=mat("base","#F4EEE2",.6)
    box("slab",(0,-.02,-.26),(2*RM+.74,2*RM+.60,.52),cc,.05); fl=mesh("fl",[(-RM,-RM-.3,0),(RM,-RM-.3,0),(RM,RM,0),(-RM,RM,0)],[(0,1,2,3)],mat("wood",rough=.45,tex="oak",rep=(.55,.55),spec=.4,coat=.25),[(0,0),(2.2,0),(2.2,2.3),(0,2.3)],smooth=False); fl.location.z=.003
    box("bw",(0,RM+.16,LW),(2*RM+.74,.3,2*LW),wl,.03); box("bt",(0,RM+.16,2*LW+.05),(2*RM+.80,.38,.12),wh,.03); box("sk",(0,RM-.02,.12),(2*RM,.07,.24),wh,.02); [box("sw",(s*(RM+.18),-.1,.28),(.34,2*RM+.42,.56),wl,.03) for s in(-1,1)]; [box("st",(s*(RM+.18),-.1,.58),(.40,2*RM+.46,.08),wh,.03) for s in(-1,1)]
    for x,c in((-2.9,"#FFD338"),(2.9,"#FF7FA8")): box("pf",(x,RM-.03,2.35),(.9,.08,.9),mat("wal",rough=.4,tex="walnut",rep=(.5,1.),coat=.4),.04); box("pp",(x,RM-.08,2.35),(.68,.03,.68),mat("pap"+c,c,.7),.01)
    low=[12,8,4]; ca=[(i,j) for i in range(18) for j in range(64) if (j+.5)*.25<low[int((i+.5)*.5//3)]]; sa=set(ca); cb=[(i,j) for i in range(18) for j in range(64) if (i,j) not in sa]; A,PA=piece("A",ca); B,PB=piece("B",cb)
    ed=[box("ed",(.5,0,0),(1,.075,.02),mat("edge","#FFD21F",.4,emit=.9),0) for _ in SEG]; sc=bedroom.Scissors(.92)
    gaps=[box("gap",(s*5.25*K,0,.02),(1.5*K-.06,2*RM-.1,.012),mat("warn","#FF1230",.5,alpha=.42,emit=.35),0) for s in(-1,1)]+[box("gu",(0,RM-.07-TH*K,2.35*.5+.15),(9*K,.012,2.0),mat("warn"),0)]
    so,la,pl=sofa(),lamp(),plant(); dust=mat("dust","#F6EAD0",.95,alpha=.75); puffs=[ball("pu",(0,0,0),.2,dust,16) for _ in range(28)]
    fr=[Friend("pink",-RM-.16,.9,.62+.50,.52),Friend("green",RM+.16,1.9,.62+.50,.52,lean=-.25)]
def pose(t):
    narr,just,can_,a_,stai,ever,four,slid,shor,wide_,perf,nine,twel,also=[Q(k) for k in("narr","just","can_","a_","stai","ever","four","slid","shor","wide_","perf","nine","twel","also")]; bl=[1.2,3.9,6.5,9.7,13.1,16.3,19.4,22.6,25.7,28.8]
    p=2.2+13.8*sm(t,-.25,1.55)*.999+.02; up=sm(t,a_-.06,.62); Zf=2.0; cs0=stai+.02; cd=(ever-cs0)*1.02; d=TOT*max(0.,min(1.,(t-cs0)/cd)); done=sm(t,cs0+cd,.3)
    sl=sm(t,slid+.55,1.15); dn=drop(t,perf-.10,Zf,.30); fall=t>=perf-.10; z=(Zf*up if not fall else dn); lift=.42*(sm(t,slid+.25,.3)-sm(t,slid+1.55,.35)); gap=.62*done*(1-sl); cx=4.5+1.5*sl; cy=8-2*sl; w=.012*up*(0 if fall else 1)
    for o,P,k in((A,PA,0),(B,PB,1)):
        V=flat(P,k*(3*sl+gap*.62),k*(-4*sl+gap),k*lift,cx,cy,z,w,t)
        if up<1: U=onfloor(P,min(16.,p)); V=U*(1-up)+V*up; V[:,2]+=.5*math.sin(math.pi*up)*0
        move(o,V)
    # the line of the cut
    for i,o in enumerate(ed):
        f=min(1.,max(0.,(d-CUM[i])/LEN[i])); on=f>0 and sl<=0 and up>=1; show(o,on)
        if on: a=math.atan2(SEG[i][1],SEG[i][0]); q=PATH[i]; L=LEN[i]*f*K; o.scale=(L,1,1); o.rotation_euler=(0,0,a); o.location=((q[0]-cx)*K+gap*.5*K*.62,(q[1]-cy)*K+gap*.5*K,z+TH*K+.018); M=Matrix.Translation(o.location)@Matrix.Rotation(a,4,"Z")@Matrix.Translation((.5*L,0,0))@Matrix.Diagonal((L,1+.9*done,1,1)); o.matrix_basis=M
    # scissors: appear at "one cut", follow the line, leave
    q,a,i=along(d); wa=sm(t,just-.05,.35)*(1-sm(t,a_-.1,.3)); at=np.array([(q[0]-cx)*K,(q[1]-cy)*K,z+.17]); cut=cs0-.35<t<cs0+cd+.3; pr=drop(t,just-.15,3.,.30)
    if t<a_: sc.pose((.1,-1.5,1.55+(pr if pr<50 else 0)+.05*math.sin(t*3)),math.pi/2+.25*math.sin(t*1.6),.16+.16*abs(math.sin(t*5)),0.,pr<50)
    else:
        a0=0.; bA=[math.atan2(s[1],s[0]) for s in SEG]; an_=bA[i]
        if i>0: an_=bA[i-1]+(bA[i]-bA[i-1])*sm(d,CUM[i]-.05,.7)
        if i<len(SEG)-1 and d>CUM[i+1]-.0: an_=bA[i+1]
        o_=.14+.17*abs(math.sin(t*17)); k1=sm(t,cs0-.55,.5); off=(1-k1)*3.2+4.*sm(t,cs0+cd,.55); sc.pose((at[0]-1.35*math.cos(an_)+(off if t>cs0+cd else -off),at[1]-1.35*math.sin(an_),at[2]+off*.3),an_,o_,0.,t>cs0-.55 and t<cs0+cd+.6)
    # red zones: too long (on the wall), too narrow (bare floor)
    bk=.55+.45*math.sin(t*11); g1=e_(t,1.25,just-.1,narr-.15); g2=e_(t,narr+.1,just+.1,just); show(gaps[2],t<narr-.1 and t>1.28); [show(o,narr+.05<t<just+.05) for o in gaps[:2]]; gaps[2].scale=(1,1,.9+.1*bk); [setattr(o,"scale",(.86+.14*bk,1,1)) for o in gaps[:2]]
    # furniture at the end
    for o,(x,y),T in((so,(0,2.55),nine-.35),(la,(2.85,2.75),nine+.05),(pl,(-2.95,2.75),nine+.30)): dd=drop(t,T,3.,.30); v=dd<50; o.location=(x,y,TH*K+(dd if v else 0)); [show(c,v) for c in o.children]
    u=(t-perf-.20)/.9
    for i,o in enumerate(puffs):
        a=i*math.tau/28; v=0<=u<1; show(o,v)
        if v: r=RM*.93+.9*u**.5; o.location=(np.clip(math.cos(a)*1.45,-1,1)*(RM-.1+.5*u),np.clip(math.sin(a)*1.45,-1,1)*(RM-.1+.5*u)-.1,.10+.35*u); o.scale=(.55+1.3*u*(1-u)*2,)*3
    T_=perf+.20; J=lambda e:sum(hop(t,x+e,.36,.5) for x in(a_+.15,a_+.55,T_+1.0,T_+1.4,also,also+.4)); fear=sm(t,can_,.3)*(1-sm(t,a_,.2)); fo=np.array([(q[0]-cx)*K,(q[1]-cy)*K,z]) if a_<t<slid else np.array([0,0,z if up else .2])
    for i,f in enumerate(fr):
        s_=-1 if i==0 else 1; j=sm(t,T_+.35+.15*i,.45); hp=1.2*4*j*(1-j); base=np.array([s_*(RM+.16),.9+i*1.0,1.12]); goal=np.array([s_*1.25,.35-.5*i,.52+TH*K]); P_=base*(1-j)+goal*j; f.pose(t,tuple(P_),f.see(fo) if j<.5 else (.3*s_,-.3),1.-1.5*fear,hp+J(.1*i),[b+.5*i for b in bl])
    # camera
    c=sm(t,a_-.1,.8); e=sm(t,perf-.35,.8); el=math.radians(47+17*c*(1-e)-1*e+.5*math.sin(t*.5)); az=math.radians(-5+5*c-6*e+1.5*math.sin(t*.35)); wd=9.35+.75*c*(1-e)-.15*e; A_=np.array([0,.35,.85])*(1-c*(1-e))+np.array([0,.35,Zf*.6])*c*(1-e)
    camera(tuple(A_+26.*np.array([-math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)])),tuple(A_),wd)
    F=lambda x,y,h=0.:((x-cx)*K,(y-cy)*K,z+h); anchor("s3",F(1.5+gap*.3,12+gap*.5,.05)); anchor("s4",F(3+gap*.3,10+gap*.5,.05)); anchor("wallp",(0,RM-.1,1.3)); anchor("gl",(-5.25*K,-.6,0)); anchor("gr",(5.25*K,-.6,0)); anchor("front",(0,-RM-.1,.05)); anchor("side",(-RM,-.4,.05)); anchor("ce",(0,0,.1))
e_=lambda t,a,b,c:0
if __name__=="__main__": build(); run(pose)
