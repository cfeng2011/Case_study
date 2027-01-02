"""A sharpener with two holes of the same size (two steps, long point): hole 1 cuts only the wood, the lead slips through a gap until it hits a stop; hole 2 cuts only the lead. Two holes of different sizes are for thick and thin pencils. Seen from above, the block is see-through."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.66
from pencil import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["both","sowh","cd","a_","two_","look","slip","shav","stay","stop","swit","inh2","need","diff","thic","thin"]
both,sowh,cd,a_,two_,look,slip,shav,stay,stop,swit,inh2,need,diff,thic,thin=[Q(k,1e6) for k in E_]
TAU=math.tau; RH,TN,RG,RL,AP=.82,.215,.205,.17,.60      # hole at the front, slope of the cone, gap for the lead, lead, half the flat-to-flat size of the pencil
YG=(RH-RG)/TN; YA=RH/TN; EX=1.45; YS=YA+EX-RL/TN; T2=RL/EX; Y2=YG+EX-.05; X1,X2=-1.24,1.24; ZA=1.0; BD=YS+.42; XF=40.; C1=diff-.16
class Two:
    """a pencil, tip towards +y (object turned by 180 degrees), .set(ya,d): ya as in Sharp, d how far the lead's end is from the apex of the second cone"""
    def __init__(s,name,a,r,L,paint,w,N=96,K=8):
        s.a,s.r,s.L,s.N,s.K=a,r,L,N,K; s.A=[TAU*i/N for i in range(N+1)]; s.R=[rho(f+1e-9,a) for f in s.A]; P_,W,Ld=s.verts(-9.,9.); m=len(Ld)//(N+1); g=lambda k:[(j*k+i,j*k+i+1,(j+1)*k+i+1,(j+1)*k+i) for j in range(N) for i in range(k-1)]
        s.p=crisp(mesh(name+"p",P_,g(2),paint),25); s.w=mesh(name+"w",W,g(K+1),w); s.l=mesh(name+"l",Ld,g(m),graphite()); s.o=group(name,[s.p,s.w,s.l,mesh(name+"k",[(rho(k*TAU/6+1e-9,a)*math.cos(k*TAU/6),L-.001,rho(k*TAU/6+1e-9,a)*math.sin(k*TAU/6)) for k in range(6)],[tuple(range(5,-1,-1))],paint,smooth=False),lathe_y(name+"e",[(0,L),(a*.98,L),(a*.98,L+.28),(a*.9,L+.34),(0,L+.34)],mat("gold","#E8C15A",.25,metal=.85),40),lathe_y(name+"r",[(0,L+.3),(a*.88,L+.3),(a*.9,L+.9),(a*.7,L+1.04),(0,L+1.06)],mat("rub","#FF8AA0",.8),40)])
    def verts(s,ya,d):
        h=lambda q:max(0.,ya+q/TN); hr=max(h(s.r),.02); R=lambda q:min(s.r,max(0.,(d+q)*T2)); sk=min(hr,max(0.,s.r/T2-d)); S=[0.]+list(np.linspace(0,sk,7))+list(np.linspace(sk,hr+.03,4)); P_=[];W=[];Ld=[]
        for f,q in zip(s.A,s.R):
            c,e=math.cos(f),math.sin(f); P_+=[(q*c,h(q),q*e),(q*c,s.L,q*e)]; W+=[((q+(s.r-q)*i/s.K)*c,h(q+(s.r-q)*i/s.K),(q+(s.r-q)*i/s.K)*e) for i in range(s.K+1)]; Ld+=[((0. if i==0 else R(u))*c,u,(0. if i==0 else R(u))*e) for i,u in enumerate(S)]
        return P_,W,Ld
    def set(s,ya,d): P_,W,Ld=s.verts(ya,d); move(s.p,P_); move(s.w,W); move(s.l,Ld)
    def put(s,x,y,z,spin): s.o.matrix_basis=Matrix.Translation((x,y,z))@Matrix.Rotation(math.pi,4,"Z")@Matrix.Rotation(spin,4,"Y")
def coneY(name,x,prof,m,n=56): o=lathe_y(name,prof,m,n); o.location=(x,0,ZA); return o
def build():
    global PA,PB,block,stopm,bl1,bl2,chips,dust,fr,PT,PN,KL
    reset("#DDEEFF",.62,expo=.12); area("key",(-9,-9,20),(0,1,0),6,3200,"#FFF1DE"); area("fill",(12,-6,15),(0,1,0),9,850,"#D6E2FF"); tb=mat("tbl","#5AA9F2",.8,spec=.2); box("floor",(0,0,-.1),(26,60,.2),tb,0); w=wood("cedar",sc=(5.,.4,5.)); pc=lambda n,c:mat(n,c,.32,spec=.5,coat=.5)
    global solid,hol,tops,acr; acr=mat("acr","#FF4F5E",.28,spec=.5,coat=.5); d=mat("acr2","#C92B3E",.3,coat=.6); st=mat("steel","#E6ECF4",.18,metal=.75,spec=.7,emit=.10); cav=mat("cav","#FFFFFF",.3,alpha=.085,spec=.1,emit=.10); inb=mat("inb","#5E6E86",.25,metal=.6,spec=.7); W=2.52; H2=2*ZA+.12; V=[(x,y,z) for x in(-W,W) for y in(0,BD) for z in(0,H2)]; E=[(0,1),(0,2),(1,3),(2,3),(4,5),(4,6),(5,7),(6,7),(0,4),(1,5),(2,6),(3,7)]; dk=mat("hole","#1A0F22",.8); solid=box("bd",(0,BD/2+.005,H2/2),(2*W,BD,H2),acr,.16,6); hol=[mesh("hl",[(x+RH*math.cos(q),-.006,ZA+RH*math.sin(q)) for q in np.arange(48)/48*TAU],[tuple(range(47,-1,-1))],dk,smooth=False) for x in(X1,X2)]; tops=[]; O=[mesh("ed",*tube([V[i],V[j]],.040,8),mat("edg","#FFFFFF",.4,emit=.35)) for i,j in E]
    for x in(X1,X2): b=box("tb",(x,BD*.45,H2+.03),(1.15,2.9,.06),st,.015); q=lathe("sc",[(0,0),(.27,0),(.27,.11),(.20,.16),(0,.16)],mat("brs","#F2B233",.3,metal=.7),36); q.location=(x,BD*.45,H2+.06); u=box("sl",(x,BD*.45,H2+.215),(.40,.06,.02),mat("dks","#5A3A10",.6),0); u.rotation_euler=(0,0,.6); tops+=[b,q,u]
    O+=[coneY("c1",X1,[(RH,0),(RG,YG),(RG,YS)],cav),coneY("c2",X2,[(RH,0),(RG,YG),(.0,Y2)],cav)]; 
    for x in(X1,X2): r=ring("rm",RH+.03,.055,d,56,10); r.rotation_euler=(math.pi/2,0,0); r.location=(x,-.01,ZA); tops.append(r)
    stopm=mat("stp","#FF3B4E",.4,coat=.5); O.append(box("st",(X1,YS+.07,ZA),(.62,.13,.62),stopm,.03))
    def blade(x0,y0,x1,y1,h): L=math.hypot(x1-x0,y1-y0); b=box("bl",(0,0,0),(.075,L,h),inb,.01); b.location=((x0+x1)/2,(y0+y1)/2,ZA); b.rotation_euler=(0,0,math.atan2(-(x1-x0),y1-y0)); return b
    bl1=blade(X1-RH-.02,.02,X1-RG-.035,YG-.02,1.2); bl2=blade(X2-RG-.02,YG+.02,X2-.035,Y2-.05,.7); O+=[bl1,bl2]; block=O
    PA=Two("pa",AP,RL,5.4,pc("py","#FFC21F"),w); PB=Two("pb",AP,RL,5.4,pc("pg","#FF4FA0"),w); cw=mat("chip","#E9B679",.8); cy=mat("chpy","#FFC21F",.5); ck=mat("chpk","#23262F",.6)
    def curl(i): a0=np.linspace(0,1.9,9); V=[(.16*math.cos(q),.16*math.sin(q),z) for q in a0 for z in(-.09,.09)]; return mesh("ch",V,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(8)],cy if i%3==0 else cw)
    chips=[curl(i) for i in range(26)]; dust=[ball("du",(0,0,0),.035,ck,8) for _ in range(30)]; fr=[Friend("blue",0,0,0,.56,lean=.2) if "blue" in SKIN else Friend("mint",0,0,0,.56,lean=.2),Friend("yellow",0,0,0,.56,lean=-.25)]
    # the simple kind: a thick and a thin hole
    area("key2",(XF-9,-9,20),(XF,1,0),6,3200,"#FFF1DE"); area("fill2",(XF+12,-6,15),(XF,1,0),9,850,"#D6E2FF"); m=mat("blk","#FFC021",.35,coat=.6); R1,R2=1.12,.62; box("f2",(XF,0,-.1),(26,60,.2),tb,0); hl=dk
    Zc=1.25; w2,d2,h2=2.75,2.3,2.5; n=48; fc=box("bx",(XF,d2/2+.02,h2/2),(2*w2,d2,h2),m,.10)
    for x,r in((-1.35,R1),(1.42,R2)): c=mesh("hl",[(XF+x+r*math.cos(q),.012,Zc+r*math.sin(q)) for q in np.arange(n)/n*TAU],[tuple(range(n-1,-1,-1))],hl,smooth=False); rr_=ring("hr",r+.03,.06,mat("blk2","#D98A00",.35,coat=.6),56,10); rr_.rotation_euler=(math.pi/2,0,0); rr_.location=(XF+x,0,Zc)
    for x,l,r in((-1.35,1.5,.0),(1.42,1.1,.0)): b=box("b2",(XF+x,d2*.52,h2+.03),(l,1.5,.05),st,.01); sc=lathe("sc",[(0,0),(.19,0),(.19,.09),(.14,.12),(0,.12)],mat("brs","#F2B233",.3,metal=.7),30); sc.location=(XF+x,d2*.5,h2+.05)
    PT=Two("pt",.84,.30,5.2,pc("pr","#F2404F"),w); PN=Two("pn",.43,.13,5.2,pc("pbl","#23B26A"),w)
def along(t,t0,t1,y0,y1): return y0+(y1-y0)*sm(t,t0,max(.05,t1-t0))
def pose(t):
    p1=t<C1; bl=[1.6,4.2,6.9,9.6,12.7,15.9,19.2,22.3,25.6,28.7]
    gl=sm(t,look-.12,.40); al=1-.915*gl; I=acr.node_tree.nodes["Principled BSDF"].inputs; I["Alpha"].default_value=al; I["Coat Weight"].default_value=.5*(1-gl); I["Specular IOR Level"].default_value=.5-.35*gl; I["Base Color"].default_value=tuple(np.array(lin("#FF4F5E"))*(1-gl)+np.array(lin("#EAF6FF"))*gl); show(solid,p1); [show(o,p1 and gl>.02) for o in block]; [show(o,p1 and gl<.5) for o in hol]
    for o in tops: show(o,p1 and (gl<.99 or o.name.startswith("rm"))); o.scale=(1,)*3 if o.name.startswith("rm") else (max(.01,1-gl),)*3
    Y0=-1.55; spin=0.; ya=-9.; dd=9.; x=0.; y=Y0; on1=on2=False; sp1=sp2=0.
    first=t<look-.10
    if first:
        # quick: both holes
        y=Y0-1.1*(1-sm(t,0,.01)); x=0.; w0,w1=a_-.15,two_-.38; v0,v1=two_+.05,look-.75
        x=X1*sm(t,a_-.45,.40)+(X2-X1)*sm(t,two_-.32,.34); y=Y0+.18*math.sin(t*2.)*(t<a_-.4)
        x+=.94*(X1*(sm(t,.0,.24)-sm(t,.50,.34))+X2*(sm(t,.50,.34)-sm(t,1.22,.38))+X2*(sm(t,sowh+.45,.40)-sm(t,cd+.25,.45))); y+=.42*(sm(t,.20,.14)-sm(t,.36,.16)+sm(t,.82,.14)-sm(t,.98,.18)+sm(t,sowh+.95,.16)-sm(t,sowh+1.12,.2))  # this hole or that one?
        if t>w0: y=along(t,w0,w1,Y0,YS) if t<w1 else along(t,w1,w1+.30,YS,Y0)
        if t>v0: y=along(t,v0,v1,Y0,Y2) if t<v1 else along(t,v1+.1,v1+.5,Y2,Y0)
        m1=min(YS,max(Y0,y if t<w1 else YS)) if t>w0 else Y0; ya=m1-YA if t>w0 else -9.; m2=(y if t<v1 else Y2) if t>v0 else -9.; dd=Y2-m2 if t>v0 else 9.; spin=9.*max(0,min(t,w1)-w0)+9.*max(0,min(t,v1)-v0); on1=w0+.25<t<w1; on2=v0+.45<t<v1; P=PA; sp1=w0+.3; sp2=v0+.5
    else:
        # slowly, with the block seen from close
        w0,w1=look+.1,stop+.10; v0,v1=inh2-.35,need+.35; x=X1+(X2-X1)*sm(t,swit-.05,.55); y0=.15
        y=along(t,w0,slip+.2,y0,1.75) if t<slip+.2 else 1.75+(YS-1.75)*min(1,max(0,(t-slip-.2)/(w1-slip-.2))) if t<w1+.15 else along(t,w1+.15,swit+.05,YS,Y0)
        if t>swit+.1: y=along(t,swit+.3,inh2+.3,Y0,Y2-EX) if t<inh2+.3 else Y2-EX+EX*min(1,(t-inh2-.3)/(v1-inh2-.3)) if t<v1+.3 else along(t,v1+.3,v1+.9,Y2,.55)
        m1=min(y,YS) if t<w1 else YS; ya=m1-YA; dd=Y2-(min(y,Y2) if t<v1 else Y2) if t>swit+.2 else 9.; spin=5.5*max(0,min(t,w1)-w0)+5.5*max(0,min(t,v1)-inh2); on1=slip-.3<t<w1; on2=inh2+.3<t<v1; P=PB; sp1=slip-.3; sp2=inh2+.35
    dn=ZA; PA.put(x,y,dn,spin) if first else PB.put(x,y,dn,spin); (PA if first else PB).set(ya,max(0.,dd)); [show(o,p1 and first) for o in PA.o.children]; [show(o,p1 and not first) for o in PB.o.children]
    hit=sm(t,(stop+.08),.08)*(1-sm(t,stop+.7,.3)); stopm.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value=(1,.05,.08,1); stopm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=.9*hit
    # shavings out of hole 1, dust out of hole 2
    for i,c in enumerate(chips):
        per=1.25; ph=(i/len(chips)); k=math.floor((t-sp1)/per-ph); u=(t-sp1)/per-ph-k; st_=sp1+(k+ph)*per; on=p1 and k>=0 and t>=sp1 and (st_<((two_-.38) if first else stop+.05)) and st_>=sp1; show(c,on)
        if on: a=2.6+.9*math.sin(i*2.3); yy=YG*(.25+.55*((i*.618)%1)); xx=X1-RG-(YG-yy)*TN; c.location=(xx-.1-1.9*u*abs(math.cos(a)),yy+.9*u*math.sin(a),ZA+.9+1.9*u-3.0*u*u+.1); c.rotation_euler=(i+5*u,i*2+4*u,i*.7+6*u); c.scale=(1.25*min(1,u*6)*(1-max(0,u-.8)*4),)*3
    for i,c in enumerate(dust):
        per=.95; ph=i/len(dust); k=math.floor((t-sp2)/per-ph); u=(t-sp2)/per-ph-k; st_=sp2+(k+ph)*per; on=p1 and k>=0 and t>=sp2 and st_<(look-.75 if first else need+.35); show(c,on)
        if on: a=2.5+1.1*math.sin(i*2.7); yy=YG+(Y2-YG)*(.1+.7*((i*.618)%1)); c.location=(X2-.12-1.3*u*abs(math.cos(a)),yy+.8*u*math.sin(a),(2.25 if first else ZA+.5)+1.3*u-2.*u*u)
    J=sum(hop(t,T_,.36,.5) for T_ in(a_+.1,two_+.1)); fr[0].pose(t,(-3.0,-1.5,.62),(.5,.55),1.,J,bl,on=p1 and first); fr[1].pose(t,(3.0,-1.5,.62),(-.5,.55),1.,J,[b+.3 for b in bl],on=p1 and first)
    # thick and thin
    yt=along(t,thic-.35,thic+.25,-2.7,.9); yn=along(t,thin-.35,thin+.25,-2.7,.8); g=lambda q,T_: 6.*max(0,q-T_-.25)
    for P_,x_,y_,T_,yaa in((PT,-1.35,yt,thic,.25),(PN,1.42,yn,thin,.2)): P_.put(XF+x_,y_+.06*math.sin(t*2+x_),1.25,g(t,T_)); P_.set(yaa-.2 if 1 else 0,0.0); [show(o,not p1) for o in P_.o.children]
    # cameras
    if p1:
        zo=sm(t,look-.15,.0001)*1.; k1=sm(t,look-.12,.6)*(1-sm(t,swit-.1,.5)) if not first else 0.; k2=sm(t,swit+.1,.7) if t>swit else 0.; km=max(k1,k2); el=math.radians(38+28*sm(t,look-.12,.7)); w=8.3-.35*sm(t,0,1.) if first else 7.95-2.45*km; A_=np.array([0,.95,.6]) if first else np.array([X1*k1*.95+X2*k2*.95,.95+1.95*km,.6+.3*km]); az=math.radians(1.5*math.sin(t*.5))
    else: el=math.radians(40); w=8.0; A_=np.array([XF,-.55,.9]); az=math.radians(2*math.sin(t*.5))
    camera(tuple(A_+26*np.array([-math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)])),tuple(A_),w)
    anchor("h1",(X1,-.02,ZA)); anchor("h2",(X2,-.02,ZA)); anchor("r1",(X1+RH,-.02,ZA)); anchor("t1",(X1,BD*.90,2.12)); anchor("t2",(X2,BD*.90,2.12)); anchor("gap",(X1,YG+.35,ZA)); anchor("bl1",(X1-RH*.62,YG*.45,ZA+.5)); anchor("bl2",(X2-RG*.6,(YG+Y2)/2-.1,ZA+.3)); anchor("stp",(X1+.3,YS+.07,ZA)); anchor("big",(XF-1.35,-.02,2.75)); anchor("sml",(XF+1.42,-.02,2.75)); anchor("tip",(x,y-.5,ZA))
if __name__=="__main__": build(); run(pose)
