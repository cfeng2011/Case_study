"""Twenty rubber bands in a ring, every one folded through the two ends of the one before it. Cut one, and all come off, one after the other.
Then a steel chain (only one link is lost), the trick close up, and a run in a pair of tights: the same thing with the loops of a knitted fabric."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
from bands import path,slip,PITCH,R as RB,ZB
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e9
NB=20; RR=NB*PITCH/math.tau; M_=72; BP=path(M_); LEN=np.linalg.norm(np.diff(np.r_[BP,BP[:1]],axis=0),axis=1).sum(); R0=.62*LEN/math.tau; Z0=ZB+RB+.01; A0=math.radians(-86); CO=("#FF3B4E","#FF9A1F","#FFD92E","#22C98A","#2F9BFF")
GO=Q("go",7.); CUT=GO+.05; DT=.112; T1=lambda k: CUT+.06+DT*k; STEEL=Q("steel",11.)-.42; SN=Q("lose",12.2)-.02; BUT=Q("but",13.3)-.30; NO2=Q("no2",13.9); EACH=Q("each",15.5)-.25; LET=Q("let",18.4); LEG=Q("why",21.)-.40; HOLE=Q("hole",21.5)-.02; RUIN=Q("ruins",22.3)
rng=np.random.default_rng(4); SPIN=rng.uniform(-1.6,1.6,NB)
def spot(k):
    """where the k-th band comes to rest: every fourth one inside the ring, the others outside, so that all 20 can be counted"""
    if k%4==3: a=A0-math.radians(54+72*(k//4)); r=1.10
    else: a=A0-math.radians(24*(k-(k+1)//4)); r=3.14
    return np.array([r*math.cos(a),r*math.sin(a),RB+.01])
def onring(P,j): al=A0+(j*PITCH+P[:,0]-.1)/RR; r=RR+P[:,1]; return np.stack([r*np.cos(al),r*np.sin(al),P[:,2]+Z0],1)
I0=int(np.argmin(((BP-np.array([.36,.345,.13]))**2).sum(1)))      # the place of the cut: the outer strand of the upper end
def loose(k,v,cut=False):
    """points of the k-th band v seconds after it has let go, relative to its center: folded band -> round band (or an open arc); lies flat"""
    al=A0-k*PITCH/RR; T=np.array([-math.sin(al),math.cos(al),0]); U=np.array([math.cos(al),math.sin(al),0]); a=np.linspace(0,math.tau,M_,endpoint=False); wob=1+.34*math.sin(27*v)*math.exp(-5.5*v); th=SPIN[k]*sm(v,0,.5)
    if cut: s=np.linspace(-.5,.5,M_)*(3.9+.5*math.sin(20*v)*math.exp(-5*v)); ra=.76*LEN/3.9; x,y=ra*np.sin(s),ra*np.cos(s)-ra*.55
    else: x,y=R0*np.sin(a)*wob,R0*np.cos(a)/wob
    c,s_=math.cos(th),math.sin(th); return (c*x-s_*y)[:,None]*T+(s_*x+c*y)[:,None]*U
def bands(t):
    """(points, closed) of every band; the band in place k lets go k-th"""
    O=[]
    for k in range(NB):
        j=-k; P=onring(BP,j); v=t-T1(k); ti=-.75+.052*k      # it flies in from outside at the start
        if t<ti+.45:
            u=max(0.,min(1.,(t-ti)/.45)); al=A0-k*PITCH/RR; c0=P.mean(0); far=np.array([7.2*math.cos(al),7.2*math.sin(al),2.2]); m=sm(u,.45,.55); L=loose(k,.55-.5*u); p=far+(c0-far)*(1-(1-u)**2); p[2]+=1.5*4*u*(1-u); O.append(((P-c0)*m+L*(1-m)+p,True)); continue
        if t<1.6: w=max(0,1-((t-ti-.45)/.22-.5)**2*4) if 0<t-ti-.45<.22 else 0; P[:,2]+=.10*w
        if v<=-.10: O.append((P,True)); continue
        if k==0:
            P=np.roll(P,-I0-1,0); v=t-CUT
            if v<0: O.append((np.roll(P,I0+1,0),True)); continue
        elif v<.06: O.append((onring(slip(BP,(v+.10)/.16),j),True)); continue
        else: P=onring(slip(BP,1.),j); v-=.06
        c0=P.mean(0); g=spot(k); TT=.40; u=min(1,v/TT); m=sm(v,0,.17); p=c0*(1-u)+g*u; p[2]=c0[2]*(1-u)**2+2*(c0[2]+1.7)*u*(1-u)+g[2]*u*u
        if u>=1: w=(v-TT)/.24; p[2]+=.28*4*w*(1-w) if w<1 else 0
        if k==0: P=P[1:-1]; L=loose(k,v,True)[1:-1]
        else: L=loose(k,v)
        q=(P-c0)*(1-m)+L*m+p; aw=sm(t,STEEL-.05,.42)
        if aw>0: d=np.array([g[0],g[1],0])/max(.3,np.hypot(g[0],g[1])); q=q+d*9.*aw*aw+np.array([0,0,1.2*aw])
        O.append((q,k>0))
    return O
# ---- the steel chain
NL=16; PL=math.tau*RR/NL; wr=.088; AL=PL/2+wr; EL=.245; JL=12      # the link that is cut: in front
def link(m=40): a=np.linspace(0,math.tau,m,endpoint=False); x=EL*np.cos(a)+np.sign(np.cos(a))*(AL-EL); return tube(np.stack([x,EL*np.sin(a),0*a],1),wr,12,True)
def chain(t):
    y=7.*max(0,1-((t-STEEL-.08)/.34))**1. if t<STEEL+.42 else 0.; y=7.*(1-min(1,max(0,(t-STEEL-.08)/.34))**2); w=t-STEEL-.42; y+=.45*4*(w/.26)*(1-w/.26) if 0<w<.26 else 0; off=sm(t,BUT-.05,.40); O=[]
    for k in range(NL):
        al=-math.pi/2+(k-JL)*math.tau/NL; gap=0. if k==JL else .05*sm(t,SN+.02,.2)*math.copysign(1,((k-JL+NL//2)%NL)-NL//2)*math.exp(-.35*(min((k-JL)%NL,(JL-k)%NL)-1)); al+=gap; Mt=Matrix(((-math.sin(al),math.cos(al),0),(math.cos(al),math.sin(al),0),(0,0,1))).transposed(); rol=Matrix.Rotation(math.pi/2*(k%2),3,"X"); p=np.array([RR*math.cos(al),RR*math.sin(al),EL+wr+.01+y]); rx=Matrix.Identity(3)
        if k==JL and t>SN:
            v=t-SN; u=min(1,v/.46); g=np.array([.95,-4.05,wr+.02]); p=p*(1-u)+g*u; p[2]=(EL+wr)*(1-u)**2+2*2.8*u*(1-u)+g[2]*u*u; rx=Matrix.Rotation(u*(2*math.pi+.5),3,"Z")@Matrix.Rotation(u*2*math.pi,3,"X"); 
            if u>=1: w=(v-.46)/.24; p[2]+=.30*4*w*(1-w) if w<1 else 0
        if off>0: p=p+np.array([0,0,0])+np.array([math.cos(al),math.sin(al),.2])*10*off*off
        O.append(Matrix.Translation(Vector(p))@(rx@Mt@rol).to_4x4())
    return O
# ---- close up: a straight piece
S3=2.25; N3=4; X3=-(N3-1)*PITCH/2-.10; C3=np.array([0,-.3,2.35]); TS=lambda i: LET+.30+.26*(N3-1-i)
def row(t):
    """points of the four big bands; first only the two in the middle, one of them slips out of the other"""
    psi=math.radians(34)+.32*math.sin(.9*(t-BUT))+.10; cu=np.array([0,math.cos(psi),math.sin(psi)]); cv=np.array([0,-math.sin(psi),math.cos(psi)]); O=[]; f0=sm(t,BUT,.42)
    for i in range(N3):
        P=BP.copy(); off=np.zeros(3); v=t-TS(i); m=0.
        if i==2 and t<EACH+.1: u=sm(t,NO2-.05,.75)*(1-sm(t,EACH-.28,.36)); P=slip(BP,min(1,u/.72)); rd=sm(u,.66,.34); a=np.linspace(0,math.tau,M_,endpoint=False); P=P*(1-rd)+np.stack([1.02+.47*np.sin(a),.47*np.cos(a),0*a-.10],1)*rd
        if v>0: P=slip(BP,min(1,v/.34))
        pr=-.62*sm(t,NO2-.05,.75)*(1-sm(t,EACH-.28,.36))      # the pair moves to the left while one band leaves to the right
        Q_=(P[:,0]+i*PITCH+X3+pr)[:,None]*np.array([1.,0,0])+P[:,1][:,None]*cu+P[:,2][:,None]*cv; Q_=Q_*S3+C3+off*S3; out=0.
        if i in(0,3): a=sm(t,EACH-.22+.10*(i==3),.40); Q_=Q_+np.array([(-9. if i==0 else 9.)*(1-a),0,0])
        else: Q_=Q_+np.array([0,0,0])+np.array([0,1.5,8.])*(1-f0)**2
        if v>.26:      # it falls on the table and becomes round
            w=v-.26; c0=Q_.mean(0); g=np.array([(-2.6,-.9,.9,2.6)[i],(-1.75,.25,-1.75,.25)[i],RB*S3+.01]); u=min(1,w/.42); m=sm(w,0,.30); a=np.linspace(0,math.tau,M_,endpoint=False); wob=1+.25*math.sin(22*w)*math.exp(-5*w); Ro=.41*S3; L=np.stack([Ro*np.sin(a)*wob,Ro*np.cos(a)/wob,0*a],1); p=c0*(1-u)+g*u; p[2]=c0[2]*(1-u*u)+g[2]*u*u
            if u>=1: w2=(w-.42)/.26; p[2]+=.30*4*w2*(1-w2) if w2<1 else 0
            Q_=(Q_-c0)*(1-m)+L*m+p
        O.append(Q_)
    return O,cu,cv
# ---- the leg and the knitted tube around it: needle loops of one column come undone, the rungs of a ladder stay
LP=np.array([(1.62,.20,.05),(1.55,.22,.17),(1.38,.26,.27),(1.02,.33,.34),(.58,.46,.39),(.16,.66,.45),(-.06,1.05,.43),(-.10,1.55,.42),(-.14,2.2,.53),(-.20,2.95,.70),(-.14,3.7,.66),(.0,4.35,.63),(.02,4.95,.68),(-.04,5.8,.86),(-.10,6.8,1.0),(-.14,8.2,1.12)])
def spl(P,m=16):
    o=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for u in np.linspace(0,1,m,endpoint=False): o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return np.array(o+[P[-1]])
LC=spl(LP); LS=np.r_[0,np.cumsum(np.hypot(*np.diff(LC[:,:2],axis=0).T))]; NS,KR=20,.0265; YU=.0325; DR=4.55*YU; NROW=int((LS[-1]-.75)/DR); SR_=.62+DR*np.arange(NROW); PT=13
def leg(s): x,z,r=[np.interp(s,LS,LC[:,k]) for k in range(3)]; d=.05; tx=np.interp(s+d,LS,LC[:,0])-np.interp(s-d,LS,LC[:,0]); tz=np.interp(s+d,LS,LC[:,1])-np.interp(s-d,LS,LC[:,1]); n=np.hypot(tx,tz)+1e-9; return x,z,r,tx/n,tz/n
SK=float(np.interp(4.0,LC[:,1][40:],LS[40:]))      # the hole: just below the knee
u_=(np.arange(PT)+.5)/PT; th_=u_*math.tau-math.pi
def knit(t):
    """vertices of all rows"""
    i0=int(np.argmin(abs(SR_-SK))); V=[]; d=np.abs(np.arange(NROW)-i0); up=np.arange(NROW)>i0; T0=np.where(d<=1,HOLE,HOLE+.30+(d-1)*np.where(up,.030,.0235)); o=np.clip((t-T0)/.20,0,1); o=o*o*(3-2*o); wide=np.convolve(np.r_[[o[0]]*3,o,[o[-1]]*3],np.ones(7)/7,"valid"); X=2.3*np.maximum(wide,.45*o)
    for i in range(NROW):
        wk=np.full(NS,(NS-1-X[i])/(NS-1.)); wk[0]=1+X[i]; b0=np.r_[0,np.cumsum(wk)][:-1]-wk[0]/2; A=np.ones(NS); A[0]=1-o[i]; A=A[:,None]; x=(b0[:,None]+wk[:,None]*(u_+1.5/math.tau*np.sin(2*th_)*A)).ravel(); y=(-4+(4*np.cos(th_)+4)*A).ravel()*YU; z=(np.cos(2*th_)*(.25+.75*A)).ravel()*YU*.9; cx,cz,r,tx,tz=leg(SR_[i]+y); b=x/NS*math.tau; rr=r+KR*1.5+z; V.append(np.stack([cx-tz*rr*np.sin(b)*-1,-rr*np.cos(b),cz+tx*rr*np.sin(b)*-1],1))
    return V
def knitmesh(t):
    V=np.array(knit(t)); k=V.shape[1]; T=np.roll(V,-1,1)-np.roll(V,1,1); T/=np.linalg.norm(T,axis=2)[...,None]+1e-9; cx,cz,_,_,_=leg(SR_); O=V-np.stack([cx,0*cx,cz],1)[:,None]; O-=T*(O*T).sum(2)[...,None]; O/=np.linalg.norm(O,axis=2)[...,None]+1e-9; B=np.cross(T,O); n=6; a=np.arange(n)/n*math.tau; return (V[:,:,None]+KR*(np.cos(a)[None,None,:,None]*O[:,:,None]+np.sin(a)[None,None,:,None]*B[:,:,None])).reshape(-1,3),k,n
def build():
    global BN,bcut,LK,B3,peg,legm,km,sc,fr,stand
    room(wall=9.6,bg="#6E8FD6",wtex="wall",frames=False); box("walld",(0,9.3,8),(70,.1,40),mat("walld","#8A93C8",.95,"wall",spec=.05),0,uvs=.14); box("skirt",(0,9.15,-2.85),(60,.3,1.1),mat("white"),.05); lights(2700,860,size=5); board(13.,12.6)
    mm=[mat("bd%d"%j,c,.30,spec=.5,coat=.4,emit=.05) for j,c in enumerate(CO)]; BN=[mesh("band%d"%k,*tube(BP,RB,10,True),mm[(-k)%5]) for k in range(NB)]; bcut=mesh("bcut",*tube(BP[1:-1],RB,10),mm[0])
    st=mat("steel","#C4CEDB",.20,metal=.95,spec=.6); V,F=link(); LK=[mesh("link%d"%k,V,F,st) for k in range(NL)]
    B3=[mesh("big%d"%i,*tube(BP*S3,RB*S3,14,True),mm[(0,2,4,3)[i]]) for i in range(N3)]; peg=lathe("peg",[(0,-1.35),(.15,-1.33),(.18,-1.2),(.18,1.20),(.36,1.23),(.40,1.34),(.40,1.46),(.34,1.56),(0,1.60)],mat("pegw","#FF7A1A",.35,spec=.5,coat=.5))
    n=24; a=np.arange(n)/n*math.tau; x,z,r,tx,tz=leg(np.linspace(0,LS[-1],120)); V=np.stack([x[:,None]+tz[:,None]*r[:,None]*np.sin(a),-r[:,None]*np.cos(a),z[:,None]-tx[:,None]*r[:,None]*np.sin(a)],2).reshape(-1,3); F=[(i*n+q,i*n+(q+1)%n,(i+1)*n+(q+1)%n,(i+1)*n+q) for i in range(119) for q in range(n)]+[tuple(range(n))[::-1]]; legm=mesh("leg",V,F,mat("skinyellow",SKIN["yellow"],.42,spec=.35,coat=.2,emit=.06))
    V,k,n=knitmesh(0); F=[(i*k*n+p*n+q,i*k*n+p*n+(q+1)%n,i*k*n+((p+1)%k)*n+(q+1)%n,i*k*n+((p+1)%k)*n+q) for i in range(NROW) for p in range(k) for q in range(n)]; km=mesh("knit",V,F,mat("yarn","#4B2FB8",.75,spec=.25,sheen=.2))
    fr=[Friend(n,(-2.75,0.,2.75)[i],(5.15,5.35,5.15)[i],.2,1.0,lean=(-.2,0,.2)[i]) for i,n in enumerate(("mint","yellow","pink"))]; sc=Scissors(1.0)
def pose(t):
    s1=t<STEEL+.45; s2=STEEL<t<BUT+.42; s3=BUT<=t<LEG; s4=t>=LEG
    if s1: O=bands(t)
    for k in range(NB):
        on=s1 and not(k==0 and t>=CUT); show(BN[k],on); on and move(BN[k],tube(O[k][0],RB,10,True)[0])
    on=s1 and t>=CUT; show(bcut,on); on and move(bcut,tube(O[0][0],RB,10)[0])
    L=chain(t) if s2 else None
    for k,o in enumerate(LK): show(o,s2); s2 and setattr(o,"matrix_world",L[k])
    if s3: O3,cu,cv=row(t)
    for i,o in enumerate(B3): show(o,s3); s3 and move(o,tube(O3[i],RB*S3,14,True)[0])
    on=s3 and t>EACH-.3 and t<LET+.45; show(peg,on)
    if on: a=sm(t,EACH-.12,.40); p=C3+S3*np.array([X3+(N3-1)*PITCH+PITCH-.30,0,0])+cv*(7.*(1-a)+9*sm(t,LET+.02,.34)**2); Xp=np.array([1.,0,0]); peg.matrix_world=Matrix(((*[Xp[0],cu[0],cv[0]],p[0]),(*[Xp[1],cu[1],cv[1]],p[1]),(*[Xp[2],cu[2],cv[2]],p[2]),(0,0,0,1)))
    show(legm,s4); show(km,s4)
    if s4: dz=drop(t,LEG-.12,5.,.34); move(km,knitmesh(t)[0]); [setattr(o,"location",(0,-.2,min(dz,40))) for o in(legm,km)]
    # scissors: in front of the ring, handles towards us
    on=False
    for tc,t_in,y,x in((CUT,Q("cut1",2.4)-.45,-RR-.02,.0),(SN,SN-.55,-RR,.0)):
        if t_in<t<tc+.5: inn=1-sm(t,t_in,.45); out=sm(t,tc+.05,.40); wait=tc-.25; op=.62 if t>wait-.1 else .52+.26*math.sin(6.5*(t-t_in)); op*=1-sm(t,tc-.10,.10); hov=.55*sm(t,t_in,.3)*(1-sm(t,tc-.34,.24)); sc.pose((x+.05*math.sin(3*t),y-1.02-hov-6.5*(inn+out),Z0+.10+.25*hov+1.2*(inn+out)),(0,0,math.pi/2),op+.03,True); on=True
    if not on: sc.pose((0,0,-60),on=False)
    bl=(1.3,3.9,6.6,9.4,12.3,15.1,17.9,20.6,23.2)
    for i,f in enumerate(fr):
        if s4: at=((-2.05,0.,2.35)[i],(2.2,4.4,2.6)[i],.95); j=hop(t,LEG+.22+.1*i,.36,.3); f.pose(t,at,f.see((0,-.8,3.9 if t<HOLE+.3 else 2.4)),.9 if t<HOLE else lerp(.9,-.75,sm(t,HOLE,.3)),j,[b+.37*i for b in bl],turn=(.2,0,-.2)[i],on=i!=1); continue
        tg=(0,-.2,.5) if not s3 else (0,-.3,2.3); mood=1. if t<CUT or t>CUT+.9 else .1; j=sum(hop(t,T1(18)+.30+.48*q+.09*i,.40,.6) for q in range(2)); k=min(19,max(0,int((t-CUT)/DT))); tg=tuple(onring(BP,-k).mean(0)) if CUT<t<T1(19) else tg; f.pose(t,(f.p[0],f.p[1]),f.see(tg),mood,j,[b+.37*i for b in bl],turn=(.15,0,-.15)[i])
    z1=sm(t,CUT+.2,1.5)*(1-sm(t,STEEL-.1,.6)); z3=sm(t,BUT-.1,.6)
    if s4: camera((.5*math.sin(.3*(t-LEG))+.3,-16.5,5.2),(0,0,2.72-.15*sm(t,HOLE,1.4)),lerp(6.4,5.9,sm(t,LEG+.3,1.5)))
    else: camera((.3*math.sin(t*.25),-12.6,20.8),(0,lerp(lerp(.80,.45,z1),.60,z3),lerp(0.,1.4,z3)),lerp(lerp(6.8,8.4,z1),7.6,z3))
    anchor("mid",(0,0,.4)); anchor("link",(.95,-4.05,.2)); anchor("cut",(0,-RR,.4))
    if s3:
        f=lambda i,x,y,z: tuple(C3+S3*((x+i*PITCH+X3)*np.array([1.,0,0])+y*cu+z*cv)); anchor("b1",f(1,.05,0,.3)); anchor("b2",f(2,.1,0,.3)); anchor("b2o",tuple(O3[2].mean(0))); anchor("b1o",tuple(O3[1].mean(0)))
        for i in range(3): anchor("e%d"%i,f(i,PITCH-.10,0,.1)); anchor("h%d"%i,f(i+1,-.1,0,ZB))
    cx,cz,r,_,_=leg(np.array([SK])); anchor("hole",(float(cx[0]),-.2-float(r[0]),float(cz[0])))
if __name__=="__main__": build(); run(pose)
