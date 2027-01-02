"""A rotating boat lift (like the Falkirk Wheel in Scotland): one tank with a boat, one with water only. A floating boat pushes away exactly its own weight in water, so both tanks always weigh the same, and little power is enough to turn the wheel."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.06
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
TWO=math.tau; H,R,RR=4.75,2.08,1.74; GX,GY,FLO,LEV=1.18,1.85,-.86,.20; KB=(1.38,1.38,1.38); KG=(1.80,1.42,1.46); YF=2.06; BL,BW,BD=1.18,.60,.46      # hub, distance of the tanks, ring; tank: half width, half length, floor, water level; boat: half length, half width, draft
def sec(s): a=max(0,-s); return BW*max(.0,1-a**2.4)**.7*(1-.10*max(0,s)**2),BD*(1-.40*a**2)*(1-.10*max(0,s)**2),.22+.20*a**2      # bow at s=-1
def depth(x,y,k=KB):
    """how deep the hull reaches at (x,y), measured from the boat's middle"""
    s=y/BL/k[1]
    if abs(s)>=1: return 0.
    w,d,_=sec(s); w*=k[0]; d*=k[2]; q=abs(x)/max(w,1e-6); return d*(1-q**2.4)**.6 if q<1 else 0.
def boat(name,hue,trim,k=KB):
    """a small steamer; water line at z=0, bow to -y"""
    m,n=34,21; V=[];F=[];MI=[]; S=np.linspace(-.999,1,m); QQ=np.sin(np.linspace(-1,1,n)*math.pi/2)
    for s in S:
        w,d,f=sec(s); V.append((-w*1.10,s*BL,f)); V.append((-w*1.02,s*BL,.05)); V+=[(w*q,s*BL,-d*max(0,1-abs(q)**2.4)**.6) for q in QQ]; V.append((w*1.02,s*BL,.05)); V.append((w*1.10,s*BL,f))
    N=n+4
    for i in range(m-1):
        for j in range(N-1): F.append((i*N+j,i*N+j+1,(i+1)*N+j+1,(i+1)*N+j)); MI.append(1 if j in(0,N-2) else 0)
        F.append((i*N+N-1,i*N,(i+1)*N,(i+1)*N+N-1)); MI.append(2)
    F.append(tuple((m-1)*N+j for j in range(N))); MI.append(0); F+=[(N-1-j,N-2-j,j+1,j) for j in range(N//2)]; MI+=[1 if j==0 else 0 for j in range(N//2)]; rd=mat("hred",hue,.35,coat=.6); nv=mat("hnavy"+trim,trim,.35,coat=.6); wd=mat("deck",rough=.55,tex="oak",rep=(.5,1.),coat=.2); wt=mat("bwht","#F7F4EC",.4,coat=.4); gl=mat("bwin","#23406F",.12,spec=.8,coat=.8); ye=mat("bye","#FFC21F",.35,coat=.5); o=[mesh("hull",V,F,[rd,nv,wd],mi=MI)]
    for c in(0,N-1): o.append(mesh("rail",*tube([tuple(np.array(V[i*N+c])+np.array([0,0,.02])) for i in range(m)],.035,8),wt))
    o+=[box("cab",(0,.38,.50),(.66,.70,.56),wt,.06),box("roof",(0,.36,.80),(.80,.86,.07),ye,.03),box("wf",(0,.02,.56),(.46,.03,.22),gl,.02)]+[box("ws",(sx*.335,.22+.32*j,.56),(.03,.20,.20),gl,.02) for sx in(-1,1) for j in(0,1)]; fu=lathe("fun",[(0,0),(.13,0),(.15,.17),(.11,.17),(0,.13)],[ye,rd][0],28); fu.location=(0,.50,.82); r=ring("fr",.146,.03,rd,28,8); r.location=(0,.50,.98); o+=[fu,r]
    for sx in(-1,1):
        for y in(-.25,.25,.75): t=ring("ty",.10,.045,mat("tyre","#20262F",.8),20,8); t.rotation_euler=(0,math.pi/2,0); t.location=(sx*(sec(y/BL)[0]*1.08+.02),y,.10); o.append(t)
    g=group(name,o); g.scale=k; return g
def twin(name,k=KB):
    """the water that the boat pushes away: the part of the hull below the water line"""
    m,n=34,21; S=np.linspace(-.999,1,m); QQ=np.sin(np.linspace(-1,1,n)*math.pi/2); V=[]; 
    for s in S: w,d,f=sec(s); V+=[(w*q,s*BL,-d*max(0,1-abs(q)**2.4)**.6) for q in QQ]
    F=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(m-1) for j in range(n-1)]+[(i*n+n-1,i*n,(i+1)*n,(i+1)*n+n-1) for i in range(m-1)]+[tuple((m-1)*n+j for j in range(n))]; o=mesh(name,V,F,mat("twin","#58C7FF",.08,spec=.9,coat=.8,emit=.22)); o.scale=k; return o
NX,NY=41,65; XS=np.linspace(-GX,GX,NX); YS=np.linspace(-GY,GY,NY)
def waterv(t,holes,seed=0):
    """tank water with a flat bottom; holes: (x,y,size of the boat, how deep 0..1)"""
    Z=np.zeros((NY,NX))+LEV
    for i,y in enumerate(YS):
        for j,x in enumerate(XS):
            d=0.
            for bx,by,k,a in holes:
                if a>0: d=max(d,depth(x-bx,y-by,k)*a)
            Z[i,j]-=d if d>0 else -.012*math.sin(x*6+t*2.3+seed)*math.cos(y*4-t*1.7)
    top=[(x,y,Z[i,j]) for i,y in enumerate(YS) for j,x in enumerate(XS)]; return top+[(x,y,FLO) for y in(YS[0],YS[-1]) for x in XS]+[(x,y,FLO) for x in(XS[0],XS[-1]) for y in YS]
def waterf():
    n=NX; F=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(NY-1) for j in range(n-1)]; b=NX*NY; F+=[(b+j,b+j+1,j+1,j) for j in range(n-1)]+[(b+n+j+1,b+n+j,(NY-1)*n+j,(NY-1)*n+j+1) for j in range(n-1)]; c=b+2*n; F+=[(c+i+1,c+i,i*n,(i+1)*n) for i in range(NY-1)]+[(c+NY+i,c+NY+i+1,(i+1)*n+n-1,i*n+n-1) for i in range(NY-1)]; return F
def tank(name):
    ye=mat("tky","#FFC21F",.38,coat=.5); st=mat("steel","#DCE2EA",.25,metal=.75,spec=.6); gl=mat("glass","#E8FAFF",.05,emit=.05,alpha=.16,spec=.9); o=[box("fl",(0,0,FLO-.06),(2*GX+.18,2*GY+.18,.12),ye,.03)]+[box("sw",(s*(GX+.05),0,(FLO+.50)/2-.03),(.09,2*GY+.18,.50-FLO+.06),ye,.03) for s in(-1,1)]+[box("gr",(0,s*(GY+.05),.47),(2*GX+.18,.10,.08),ye,.02) for s in(-1,1)]
    for s in(-1,1):       # the curved cradle that rolls in the ring
        A=np.linspace(math.radians(214),math.radians(326),30); P=[((RR-.17)*math.cos(a),(RR-.17)*math.sin(a)) for a in A]; V=[(x,s*(GY+.03)+d,z) for d in(-.05,.05) for x,z in P]; n=len(P); F=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]; o.append(mesh("cr",V,F,ye,smooth=False))
    return group(name,o)
def kettle(i=0):
    wt=mat("kw%d"%(i%4),("#F2404F","#FFC21F","#2FB8A6","#7C5CE0")[i%4],.28,coat=.7); rd=mat("kr","#20304F",.35,coat=.5); b=lathe("kb",[(0,0),(.25,0),(.27,.04),(.21,.46),(.17,.52),(0,.54)],wt,36); k=ball("kk",(0,0,.57),.045,rd,16); bs=lathe("ks",[(0,-.03),(.29,-.03),(.29,.02),(0,.02)],rd,36); h=mesh("kh",*tube([(.19,0,.45),(.38,0,.44),(.40,0,.28),(.25,0,.08)],.032,10),rd); s=mesh("kp",*tube([(-.18,0,.34),(-.30,0,.46),(-.33,0,.48)],[.06,.045,.04],12),wt); return group("ket",[b,k,bs,h,s])
def build():
    global wheel,G,W,bt,big,tw,tw2,pins,fr,cap,ket,puff
    garden(lambda x,y:0.,size=14.,n=60,trees=True,y1=10.); st=mat("steel","#DCE2EA",.25,metal=.75,spec=.6); bl=mat("arm","#3E6FD9",.35,coat=.5); cc=mat("conc","#D9D4CA",.9); wm=mat("water","#0F86D6",.10,spec=.5,coat=.25,alpha=.74,emit=.0); dk=mat("dark","#2B3A55",.5)
    o=[]
    for y in(YF,):
        for s in(-1,1): r=ring("rg",RR,.13,bl,96,14); r.rotation_euler=(math.pi/2,0,0); r.location=(s*R,y,0); q=ring("ri",RR-.11,.045,st,96,8); q.rotation_euler=(math.pi/2,0,0); q.location=(s*R,y,0); o+=[r,q]
        V=[];n=28
        for d in(-.13,.13):
            for i in range(n+1): x=-.62+1.24*i/n; V+=[(x,y+d,.34+.42*abs(x/.62)**2),(x,y+d,-.34-.42*abs(x/.62)**2)]
        k=2*(n+1); F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]+[(k+2*i+1,k+2*i+3,k+2*i+2,k+2*i) for i in range(n)]+[(2*i,k+2*i,k+2*i+2,2*i+2) for i in range(n)]+[(2*i+1,2*i+3,k+2*i+3,k+2*i+1) for i in range(n)]; o.append(crisp(mesh("am",V,F,bl),40)); h=lathe("hb",[(0,-.34),(.46,-.34),(.52,-.28),(.52,.18),(0,.18)],st,56); h.rotation_euler=(math.pi/2,0,0); h.location=(0,y,0); o.append(h); o+=[ball("blt",(.36*math.cos(a),y-.34,.36*math.sin(a)),.055,dk,14) for a in np.arange(6)*TWO/6]
    ax=lathe("ax",[(0,2.0),(.24,2.0),(.24,3.1),(0,3.1)],st,32); ax.rotation_euler=(-math.pi/2,0,0); wheel=group("wheel",o+[ax]); wheel.location=(0,0,H)
    for s in(-1,1): mesh("leg",*tube([(s*.25,2.95,H+.1),(s*2.6,3.3,-.2)],.24,16),cc)
    lb=lathe("bear",[(0,-.3),(.62,-.3),(.62,.3),(0,.3)],cc,40); lb.rotation_euler=(math.pi/2,0,0); lb.location=(0,2.95,H)
    for zc in(H+R,H-R):       # upper and lower canal, both leading away from us
        y0,y1=2.34,26.; z0=zc+FLO-.12; [box("cw",(s*(GX+.07),(y0+y1)/2,(z0+zc+.48)/2),(.14,y1-y0,zc+.48-z0),cc,.02) for s in(-1,1)]; box("cf",(0,(y0+y1)/2,z0),(2*GX+.28,y1-y0,.14),cc,.02); box("cwt",(0,(y0+y1)/2,(zc+FLO+zc+LEV)/2),(2*GX,y1-y0-.04,LEV-FLO),mat("cwat","#1E9BE8",.08,spec=.9,coat=.7),0)
        for y in(7.,14.,21.): box("pi",(0,y,z0/2),(.9,.9,z0),cc,.05)
    G=[tank("ga"),tank("gb")]; W=[mesh("wa",waterv(0,[]),waterf(),wm),mesh("wb",waterv(0,[]),waterf(),wm)]; bt=boat("bt","#E5323F","#1F4FA8"); big=boat("big","#F28C28","#2F7D4F",KG); tw=twin("tw"); tw2=twin("tw2",KG)
    pins=[group("pin",[box("pb",(0,0,0),(.16,.5,.62),mat("lock","#F2303F",.35,coat=.6),.04),ball("pk",(0,-.2,.34),.15,mat("lock"),20)]) for _ in(-1,1)]
    fr=[Friend("pink",-2.85,-.9,.66,.66),Friend("yellow",2.85,-.9,.66,.66,lean=-.25)]; cap=[Friend("green",0,0,0,.34),Friend("orange" if "orange" in SKIN else "blue",0,0,0,.44)]; ket=[kettle(i) for i in range(8)]; puff=[ball("pf",(0,0,0),.10,mat("steam","#FFFFFF",1.,emit=.5,alpha=.75),14) for _ in range(24)]
def pose(t):
    a_,floa,exac,sail,just,scot,lift,eigh,any_,fits=[Q(k) for k in("a_","floa","exac","sail","just","scot","lift","eigh","any_","fits")]; bl=[1.2,3.9,6.5,9.6,12.8,16.1,19.4,22.7,25.8,28.9,31.]; CUT1=sail-.16
    # angle of the wheel: level, then (after the cut) upright, then half a turn
    if t<CUT1: th=math.pi; th+=.012*math.sin((t-a_)*6)*math.exp(-(t-a_)*1.3) if t>a_ else 0
    else: th=math.pi/2-math.pi*sm(t,scot-.05,eigh+.15-scot)
    wheel.rotation_euler=(0,-(th-math.pi),0); C=[np.array([R*math.cos(th+k*math.pi),0,H+R*math.sin(th+k*math.pi)]) for k in(0,1)]; bob=.014*math.sin(t*2.1)
    for g,c in zip(G,C): g.location=tuple(c)
    # the boat: in the tank; lifted out, its hole stays; then it sails in from the canal
    up=0.; by=0.; on2=t>CUT1; u1=sm(t,floa+.15,.7); dn=sm(t,exac+1.35,.35)*0
    if t<CUT1: up=2.35*u1; by=0.
    else: by=6.2*(1-sm(t,sail-.05,1.55))
    P=C[0]+np.array([0,by,LEV+up+(bob if up<.01 else .02*math.sin(t*2.))]); bt.location=tuple(P); bt.rotation_euler=(.02*math.sin(t*1.7),.02*math.sin(t*1.3),0)
    # its water twin: falls into the hole; later it leaves as the boat comes
    f1=drop(t,exac-.25,2.6,.34) if t<CUT1 else 99
    if t<CUT1: v=exac-.25<t; z=min(f1,3.)+0.; tw.location=tuple(C[0]+np.array([0 if f1<.02 else 0,0,LEV+.012+z])); show(tw,v)
    else: k=sm(t,sail+.15,1.45); v=k<1 and t<sail+1.55; tw.location=tuple(C[0]+np.array([0,0,LEV+.012])+np.array([0,5.4*k,1.75*math.sin(math.pi*k)])); show(tw,v)
    filled=t<CUT1 and t>exac+.09
    # the big boat at the end
    cb=6.4*(1-sm(t,any_-.15,1.5)); PB=C[1]+np.array([0,cb,LEV-.005+bob]); on3=t>any_-.3; big.location=tuple(PB); [show(o,on3) for o in big.children]; k3=sm(t,any_-.05,1.45); tw2.location=tuple(C[1]+np.array([0,5.6*k3,LEV+.012+2.3*math.sin(math.pi*k3)])); show(tw2,on3 and k3<1)
    move(W[0],waterv(t,[(0,by,KB,0. if filled else 1.)] if abs(by)<3.6 or t<CUT1 else [])); move(W[1],waterv(t,[(0,cb,KG,1.)] if on3 and cb<4.2 else [],2.)); [setattr(w,"location",tuple(c)) for w,c in zip(W,C)]
    # locks at the hub
    q=sm(t,a_+.05,.3)
    for p,s in zip(pins,(-1,1)): p.location=(s*(.44+.9*q)*1.,1.55-.5*q,H-.1-2.2*q*q); [show(o,q<1) for o in p.children]
    # friends
    J=lambda d:sum(hop(t,T_+d,.40,.55) for T_ in(a_+.25,a_+.75,fits+.3,fits+.8)); fear=sm(t,Q("whic"),.3)*(1-sm(t,a_,.2))
    for i,f in enumerate(fr): s_=1-2*i; f.pose(t,f.p if t<CUT1 else (-3.0*s_,2.3,.72),(.55*s_,.75 if t>CUT1 else .5),1.-1.6*fear,J(.12*i),[b+.5*i for b in bl])
    cap[0].pose(t,tuple(P+np.array([0,-.44*KB[1],.27*KB[2]+.32])),(0,-.15),1.-.9*fear,0,bl); cap[1].pose(t,tuple(PB+np.array([0,-.44*KG[1],.27*KG[2]+.42])),(0,-.15),.3 if t<fits+.2 else 1.,0,[b+.8 for b in bl],on=on3)
    # eight kettles
    for i,k in enumerate(ket):
        T=eigh-.12+.10*i; d=drop(t,T,2.2,.22); v=d<50; k.location=(-3.08+.895*i,-1.6,d if v else 0); k.scale=(1.34,1.34,1.34); [show(o,v) for o in k.children]
        for j in range(3): o=puff[3*i+j]; s=((t*1.1+j/3+i*.13)%1.); show(o,v and t>T+.35); o.location=(-3.08+.895*i-.44-.10*s,-1.6,.72+.85*s); o.scale=(.6+1.5*s*(1.25-s),)*3
    # camera
    zz=sm(t,floa-.35,.6)*(1 if t<CUT1 else 0); z2=(1 if t>=CUT1 else 0)*(1-sm(t,scot-.30,.9)); z3=sm(t,any_-.35,.8); r=max(0,1-zz-z2-.0); ver=1 if t>=CUT1 else 0; az=math.radians((16-3*ver)*r+27*zz+27*z2); el=math.radians(9*r+27*zz+25*z2+4*z3); w=math.exp(math.log(8.1+.8*ver)*r+math.log(5.2)*zz+math.log(6.2)*z2); A=np.array([0,0,3.35+.37*ver])*r+(C[0]*np.array([1,0,0])+np.array([0,0,H+.75]))*zz+np.array([0,1.0,H+R+.30])*z2
    camera(tuple(A+24.*np.array([-math.sin(az)*math.cos(el)+.03*math.sin(t*.35),-math.cos(az)*math.cos(el),math.sin(el)])),tuple(A),w)
    anchor("hub",(0,1.70,H)); anchor("l",tuple(C[0]+np.array([0,-1.6,-1.0]))); anchor("r",tuple(C[1]+np.array([0,-1.6,-1.0]))); anchor("t0",tuple(C[0]+np.array([0,-1.5,.2]))); anchor("t1",tuple(C[1]+np.array([0,-1.5,.2]))); anchor("k",(0,-3.,.9)); anchor("top",(0,-1.6,H+R)); anchor("bt",tuple(P)); anchor("lt",tuple(C[0]+np.array([0,-1.5,LEV]))); anchor("tw",tuple(tw.location))
if __name__=="__main__": build(); run(pose)
