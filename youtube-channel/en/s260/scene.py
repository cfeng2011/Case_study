"""A gift and a square sheet of paper that is too short to go around it. Turned by 45 degrees, its four corners meet exactly in the middle of the gift (side of the sheet = square root of 2 times (side + height of the gift); straight it would have to be 2 times as long as side + height). Then the same sheet from above: side to side 24 inches, corner to corner 34. The sheet for the normal way has exactly twice the area."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.70
from faces import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["rea","can","cd","go","a_","trn","cor","one_","two_","thr","fou","mee","mid","sam","frm","sqa","fort","sid","nrm","big","total"]
rea,can,cd,go,a_,trn,cor,one_,two_,thr,fou,mee,mid,sam,frm,sqa,fort,sid,nrm,big,total=[Q(k,1e6) for k in E_]
rad=math.radians; U_=.24; S_,H_=10*U_,7*U_; HD=S_+H_; A_=math.sqrt(2)*HD; X2=400.; C2=sam-.14; YG=5.45      # one inch; side and height of the gift; half the diagonal and side of the sheet
DIR=[np.array(v,float) for v in((-1,0,0),(0,1,0),(1,0,0),(0,-1,0))]; ZV=np.array([0,0,1.])      # left, back, right, front
def gus(P0,u1,u2,w):
    """the middle of a corner fold: as far from P0 as from the two ends, on the side w"""
    b=u1+u2; n_=np.linalg.norm(b); b=b/n_; a=1./n_; c=math.sqrt(max(0.,.5-a*a)); k=np.cross(u1,u2); L=np.linalg.norm(k); n=k/L if L>1e-3 else w-(w@b)*b; n=n/(np.linalg.norm(n)+1e-9); n=-n if n@w<0 else n; return P0+H_*(a*b+c*n)
def wrap(al,be,rank):
    """corners of all faces of the turned sheet; al: how far the sides are up, be: how far the tips are folded over the gift, rank: in which order"""
    h=S_/2; c=[DIR[i]*h+DIR[(i+1)%4]*h for i in range(4)]; u=[math.cos(a)*DIR[i]+math.sin(a)*ZV for i,a in enumerate(al)]; V=[(-h,-h,0),(h,-h,0),(h,h,0),(-h,h,0)]
    for i in range(4): a,b=c[i-1],c[i]; q=al[i]+be[i]; tip=DIR[i]*h+H_*u[i]+h*(math.cos(q)*DIR[i]+math.sin(q)*ZV); V+=[a,b,b+H_*u[i],a+H_*u[i],a+H_*u[i],b+H_*u[i],tip]
    for i in range(4): j=(i+1)%4; f,l=(i,j) if rank[i]<rank[j] else (j,i); M=gus(c[i],u[i],u[j],-DIR[f])-DIR[l]*.02*math.sin(al[l]); V+=[c[i],M,c[i]+H_*u[i],c[i],c[i]+H_*u[j],M]
    return np.array(V)
WF=[(0,1,2,3)]+[q for i in range(4) for q in((4+7*i,5+7*i,6+7*i,7+7*i),(8+7*i,9+7*i,10+7*i))]+[(32+3*i,33+3*i,34+3*i) for i in range(8)]
def uv45(V): x,y=V[:,0],V[:,1]; r=math.sqrt(.5); return np.stack([(x+y)*r/A_+.5,(y-x)*r/A_+.5],1)
def sheet(name,m): V=wrap([0]*4,[0]*4,[0,1,2,3]); W=uv45(V); return mesh(name,V,WF,m,[tuple(W[i]) for f in WF for i in f],smooth=False)
def two(name,front,back,rough=.55):
    """plain colors: front where the normal points to"""
    m=mat(name,front,rough,spec=.3); T=m.node_tree; b=T.nodes["Principled BSDF"]; g=T.nodes.new("ShaderNodeNewGeometry"); q=T.nodes.new("ShaderNodeMix"); q.data_type="RGBA"; q.inputs[6].default_value=lin(front); q.inputs[7].default_value=lin(back); T.links.new(g.outputs["Backfacing"],q.inputs[0]); T.links.new(q.outputs[2],b.inputs["Base Color"]); return m
def bow():
    y=mat("bowy","#FFD23F",.42,sheen=.4,coat=.25); k=S_/2+.03; o=[box("rb",(0,0,H_+.035),(S_+.08,.36,.03),y,.008),*[box("rs",(s*k,0,H_/2+.02),(.03,.36,H_+.04),y,.008) for s in(-1,1)]]
    for s in(-1,1):
        l=ring("loop",.33,.125,y,44,16); l.scale=(1.35,.92,.85); l.rotation_euler=(rad(38),s*rad(-24),s*rad(12)); l.location=(s*.50,-.02,H_+.36); t=rslab_("tail",[(0,0),(.20,-.03),(.66,-.24),(.60,-.40),(.72,-.56),(.44,-.50),(.08,-.16)],.05,y); t.scale=(s,1,1); t.rotation_euler=(rad(-62),0,0); t.location=(s*.05,-.16,H_+.12); o+=[l,t]
    o.append(ball("knot",(0,-.06,H_+.27),.20,y,28,(1.1,1,.9))); r=group("ribbon",o[:3]); g=group("bow",o[3:]); [setattr(q,"location",q.location-Vector((0,0,H_))) for q in o[3:]]; return r,g
def rslab_(name,prof,th,m): o=slab(name,prof,th,m,.012); return o
def phat(f,c1,c2,lean):
    """a party hat"""
    k=f.k; a=lathe("ph",[(0,0),(.50,0),(.50,.03),(.035,1.12),(0,1.12)],mat("ph"+c1,c1,.5,coat=.3),40); g=group("phg",[a,ball("pom",(0,0,1.16),.17,mat("pm"+c2,c2,.9,sheen=.4),20)]+[ball("dt",((.50-.465*z/1.12+.012)*math.cos(q),(.50-.465*z/1.12+.012)*math.sin(q),z),.065,mat("pm"+c2),12) for z,n,o in((.20,7,0),(.48,5,.4),(.74,3,.1)) for q in np.arange(n)/n*math.tau+o]); g.parent=f.h; g.location=(.10*lean*k,.28*k,.98*k); g.rotation_euler=(-.42,lean,0); g.scale=(k,)*3
def build():
    global st,tu,bx,fc,bw,fr,pk,bl,wg,bw2,fc2,fr2,star
    room("#8FA6E8",.72,.36,wall=9.6,wtex="wallpaper",frames=False); lights(2500,800,size=6); board(11.4,10.6)
    pm=twoside("giftp","giftin","gift",.5); tu=sheet("turned",pm); a=A_/2; st=mesh("straight",flat3(0.),[(0,1,2,3),(4,5,6,7),(8,9,10,11)],pm,[((x+a)/A_,(y+a)/A_) for x,y,_ in flat3(0.)],smooth=False)
    tq=mat("gbox","#27C8BE",.5,coat=.25); bx=group("gift",[box("gb",(0,0,H_/2+.01),(S_-.08,S_-.08,H_-.05),tq,.07,4),box("tpe",(0,0,H_-.005),(S_-.3,.34,.012),mat("tpe","#7BE8DF",.4,coat=.5),0)]); fc=Face(1.); bw=bow()
    fr=[Friend("yellow",-3.30,4.15,.86,.86,hat=None),Friend("purple",3.30,4.15,.86,.86,hat=None)]; phat(fr[0],"#F2404F","#FFFFFF",-.16); phat(fr[1],"#FF9A3D","#FFFFFF",.16)
    star=ball("stk",(0,0,-60),.17,mat("stk","#FFD23F",.4,coat=.5),28,(1,1,.2))
    # the same sheet from above, and the one for the normal way
    area("key2",(X2-8,-9,17),(X2,0,0),6,2300,"#FFF0DA"); area("fill2",(X2+10,-9,13),(X2,1,0),9,800,"#D5E2FF"); box("top2",(X2,0,-.18),(30,26,.36),mat("oak",rough=.42,tex="oak",rep=(.45,1.),spec=.4,coat=.2),0,uvs=.16)
    pk=mesh("pink",[(-a,-a,0),(-a,a,0),(a,a,0),(a,-a,0)],[(0,1,2,3)],pm,[(0,0),(0,1),(1,1),(1,0)],smooth=False); bl=mesh("blue",blue([0]*4),[(0,1,2,3)]+[(4+3*i,5+3*i,6+3*i) for i in range(4)],two("bluep","#3B82F6","#BFE3FF"),smooth=False)
    wg=sheet("gift2",pm); move(wg,wrap([math.pi/2]*4,[math.pi/2]*4,[0,2,1,3])); bw2=bow(); fc2=Face(1.); fr2=[Friend("yellow",X2-3.55,6.0,.9,.9,hat=None),Friend("purple",X2+3.55,6.0,.9,.9,hat=None)]; phat(fr2[0],"#F2404F","#FFFFFF",-.16); phat(fr2[1],"#FF9A3D","#FFFFFF",.16)
def flat3(al):
    """the straight sheet: middle and the two sides, al: how far they are up"""
    h=S_/2; b=A_/2; L=b-h; x,z=h+L*math.cos(al),L*math.sin(al); return [(-h,-b,0),(h,-b,0),(h,b,0),(-h,b,0),(h,-b,0),(x,-b,z),(x,b,z),(h,b,0),(-x,-b,z),(-h,-b,0),(-h,b,0),(-x,b,z)]
def blue(g):
    """the big sheet: a diamond in the middle and four corners, g: how far each one is folded in"""
    M=[np.array(v,float)*HD for v in((1,0,0),(0,1,0),(-1,0,0),(0,-1,0))]; V=list(M)
    for i in range(4): p,q=M[i],M[(i+1)%4]; K=(p+q)/2; n=K/np.linalg.norm(K); L=np.linalg.norm(K); C=K+L*(math.cos(g[i])*n+math.sin(g[i])*ZV); z_=ZV*.022*g[i]/math.pi; V+=[p+z_,C+z_,q+z_]
    return V
def out(t,T,d): u=max(0.,min(1.,(t-T)/d)); return 1-(1-u)**3
def pop_(t,T,d=.26): u=max(0.,min(1.,(t-T)/d)); return 1+1.2*(1-u)**2*(u>0) if u>0 else .01
def pose(t):
    pl=1 if t<C2 else 2; bk=[2.5,4.4,7.0,9.6,12.9,15.8,18.7,21.6,24.3]; R90=math.pi/2
    # ---- the straight try: both sides go up, slap against the gift, and the top stays open
    T=[one_-.08,thr-.08,two_-.08,fou-.08]; rank=[0,2,1,3]      # left, back, right, front
    if t<can-.1: u=rad(28)+rad(62)*out(t,0,.30); al=u-rad(26)*hmp(t,.52,.34)-rad(20)*hmp(t,.98,.30)-rad(7)*abs(math.sin(9*(t-rea)))*(rea+.25<t)*(1-sm(t,can-.35,.2))
    else: v=t-can+.1; al=R90*(1-min(1.,v/.30)**2) if v<.30 else rad(10)*hmp(v,.30,.24)
    s_=t<trn-.05 and pl==1; show(st,s_); move(st,flat3(al)); st.location.z=.012
    # ---- turned: the gift jumps, the sheet turns under it, and the corners come up one after the other
    w_=[sum(rad(k)*hmp(t,x+.11*i,.40) for x,k in((cor+.05,16),)) for i in(0,2,1,3)]; A=[R90*out(t,T[i],.30)+w_[i]*(t<T[i]) for i in range(4)]; B=[R90*sm(t,T[i]+.13,.24)+rad(9)*hmp(t,T[i]+.37,.22)*-1 for i in range(4)]; show(tu,pl==1 and not s_); move(tu,wrap(A,B,rank)); g=out(t,trn-.05,.55); tu.rotation_euler=(0,0,-rad(45)*(1-g)+rad(5)*hmp(t,trn+.42,.3)); tu.location.z=.012
    jb=hop(t,trn-.08,.60,1.15)+hop(t,a_+.05,.30,.30); sq=1-.10*hmp(t,trn+.50,.24)-.06*hmp(t,.30,.2)-.05*hmp(t,.84,.2); bx.location=(0,0,jb); bx.scale=(1+.5*(1-sq),1+.5*(1-sq),sq); [show(o,pl==1) for o in bx.children]
    cov=T[3]+.06; rb=mid+.42; fy=-S_/2+.04; md=-.85+1.9*sm(t,a_,.25) if t<cov else 1.; lk=(0.,2.6) if t<can else (0.,1.2) if t<trn else (1.6*(t>two_-.2)*(t<thr-.1)-1.6*(one_-.2<t<two_-.2),1.9); cl=1. if any(abs(t-x)<.07 for x in bk) or cov-.16<t<cov else 0.
    on=pl==1 and(t<cov or t>rb); k=min(1.12,pop_(t,rb)) if t>rb else 1.; fc.pose((0,(fy if t<cov else -S_/2-.01)+.78*k,.93*sq+jb),.95*k,lk,md,cl,on,-.20,oh=.30<t<1.2 and t<can)
    bows(bw,(0,0,0),pl==1 and t>mid+.16,min(1.,out(t,mid+.16,.18)+.02),pop_(t,mid+.30,.30)); show(star,pl==1 and mee+.02<t<mid+.34); star.location=(0,0,H_+.05); k=min(1.,pop_(t,mee+.02)); star.scale=(k,k,.2*k)
    jy=lambda i,L:sum(hop(t,x+.09*i,.38,h) for x,h in L)+0; J1=((a_+.05,.5),(mid+.35,.6),(mid+.78,.45)); sad=sm(t,rea-.1,.3)*(1-sm(t,a_,.2))
    for i,f in enumerate(fr): f.pose(t,None,f.see((0,0,1.2)) if not(can+.2<t<go) else (.35*(1-2*i),-.35),.9-1.5*sad,jy(i,J1),[x+.35*i for x in bk],turn=(.30,-.30)[i],on=pl==1)
    for i,(d,n) in enumerate(((0,1),(2,2),(1,3),(3,4))): h=S_/2+H_*math.cos(A[d])+S_/2*.55*math.cos(A[d]+B[d]); anchor("c%d"%n,tuple(DIR[d]*h+ZV*(H_*math.sin(A[d])+.06)))
    anchor("g0",(-S_/2+.06,-.5,H_+.06)); anchor("g1",(S_/2-.06,-.5,H_+.06)); anchor("gm",(0,0,H_+.10)); anchor("top",(0,0,H_))
    # ---- from above
    r=45*(1-out(t,C2+.02,.50))+45*sm(t,nrm-.02,.50); pk.rotation_euler=(0,0,rad(r)); pk.location=(X2,0,.026); show(pk,pl==2); u=out(t,nrm-.08,.50); G=[math.pi*.997*sm(t,big+.02+.15*i,.34) for i in range(4)]; move(bl,blue(G)); bl.location=(X2,-16.*(1-u),.02); show(bl,pl==2 and t>nrm-.1)
    ph=rad(45)*sm(t,frm+.05,.80); L=A_/2/math.cos(ph); e=np.array([math.cos(ph),math.sin(ph),0]); anchor("e0",tuple(np.array([X2,0,.12])-e*L)); anchor("e1",tuple(np.array([X2,0,.12])+e*L)); anchor("m",(X2,0,.12)); anchor("lb",(X2-2.78,3.42,.1)); anchor("rt",(X2+A_/2,A_/2,.1))
    gz=drop(t,nrm+.30,7.,.34); ong=pl==2 and gz<50; gz=0 if gz>50 else gz; gz+=hop(t,big+.75,.40,.6); wg.location=(X2,YG,gz+.01); show(wg,ong); bows(bw2,(X2,YG,gz),ong,1.,1.); fc2.pose((X2,YG-S_/2-.01+.78,.93+gz),.95,(0,2.0),1.,1. if any(abs(t-x)<.07 for x in bk) else 0.,ong,-.30)
    J2=((sam+.1,.4),(nrm+.62,.5),(big+.70,.6),(big+1.12,.5),(big+1.54,.4))
    y2=4.75+.85*sm(t,nrm-.12,.45)
    for i,f in enumerate(fr2): f.pose(t,(X2+(-3.35,3.35)[i],y2,.9),(.5*(1-2*i),-.9) if t<big+.5 else (.3*(1-2*i),.3),1.,jy(i,J2),[x+.35*i for x in bk],turn=(.20,-.20)[i],on=pl==2)
    # ---- the camera
    if pl==1: z=sm(t,can-.2,.6)*.55+.45*sm(t,trn-.15,.5); w=7.9+1.95*z-3.1*sm(t,mee-.1,.7)+.25*sm(t,mid+.3,.8); el=rad(43+2*z); c=np.array([0,.45-.25*z-.10*sm(t,mee-.1,.7),.70-.35*z+.70*sm(t,mee-.1,.7)]); yw=.045*math.sin(t*.5)
    else: w=9.0+1.15*sm(t,nrm-.15,.55); el=rad(64); c=np.array([X2,.85+.50*sm(t,nrm-.15,.55),0]); yw=.02*math.sin(t*.5)
    camera(tuple(c+26*np.array([math.sin(yw)*math.cos(el),-math.cos(yw)*math.cos(el),math.sin(el)])),tuple(c),w)
def bows(b,at,on,w,k):
    """ribbon (w: how wide already) and bow (k: size) of a gift"""
    r,g=b; r.location=at; r.scale=(1,max(.02,w),1); g.location=Vector(at)+Vector((0,0,H_)); g.scale=(max(.01,k),)*3; [show(o,on) for o in (*r.children,*g.children)]
def hmp(t,a,d): u=(t-a)/d; return math.sin(math.pi*u) if 0<u<1 else 0.
if __name__=="__main__": build(); run(pose)
