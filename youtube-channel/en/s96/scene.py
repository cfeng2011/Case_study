"""A drill for square holes (Reuleaux triangle, Watts 1914): the swept area is computed, the block of wood shows exactly what the bit has reached."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
import party; party.RX=-.50
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
A=2.30; TH=1.15; XL,XR=-1.78,1.78; Y0=-.35; M=240; H3=1/math.sqrt(3); TA=np.arange(M)*math.tau/M; DIR=np.stack([np.cos(TA),np.sin(TA)],1)
cr=lambda a,b: a[0]*b[1]-a[1]*b[0]
def tri(a): return np.array([(H3*math.cos(a+k*math.tau/3),H3*math.sin(a+k*math.tau/3)) for k in range(3)])
def reach(a,d):
    """point of the three-sided shape (width 1, middle at 0) that is farthest in direction d"""
    V=tri(a); P_=[v for v in V]
    for i in range(3):
        u,v=V[(i+1)%3]-V[i],V[(i+2)%3]-V[i]
        if cr(u,d)>=-1e-9 and cr(d,v)>=-1e-9: P_.append(V[i]+d)
    return max(P_,key=lambda p: p@d)
SIDE=[np.array(v,float) for v in((1,0),(0,1),(-1,0),(0,-1))]
def middle(a): return np.array([.5-reach(a,SIDE[0])[0],.5-reach(a,SIDE[1])[1]])
def outline(a):
    V=tri(a)+middle(a); s=V@DIR.T; return np.min(s+np.sqrt(np.maximum(0,s*s-(V*V).sum(1)[:,None]+1)),0)      # from the middle of the square to the edge of the bit, in M directions
ST=[outline(math.radians(k)) for k in range(0,121,2)]; CUM=np.maximum.accumulate(np.array(ST),0)      # what has been cut after k steps of 2 degrees
def cut(a): k=min(len(CUM)-1,max(0,a/math.radians(2))); i=int(k); return CUM[i] if i+1>=len(CUM) else CUM[i]*(1-k+i)+CUM[i+1]*(k-i)
class Hole:
    """a tile of the block's top with an opening whose edge and depth change"""
    def __init__(s,cx,w,top,inner,deep):
        s.cx=cx; s.b=np.stack([DIR[:,0],DIR[:,1]],1)/np.maximum(np.abs(DIR[:,0])/w,np.abs(DIR[:,1])/(1.95))[:,None]; n=M; F=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
        s.t=mesh("ht",np.zeros((2*n,3))+DIR.repeat(2,0)[:,[0,1,0]],F,top,np.zeros((4*n,2)),smooth=False); s.w=mesh("hw",np.zeros((2*n,3))+DIR.repeat(2,0)[:,[0,1,0]],F,inner,np.array([((i+p)/n*6,q*.6) for i in range(n) for p,q in((0,0),(1,0),(1,1),(0,1))])); s.f=mesh("hf",np.concatenate([np.zeros((n,3))+DIR[:,[0,1,0]],[(0,0,0)]]),[(i,(i+1)%n,n) for i in range(n)],deep,np.zeros((3*n,2)),smooth=False); s.F=np.array(F).ravel()
    def pose(s,rad,depth):
        q=np.array([s.cx,Y0]); I=DIR*np.maximum(rad,1e-3)[:,None]+q; O=s.b+q; n=M; z=TH; V=np.zeros((2*n,3)); V[:n,:2]=I; V[n:,:2]=O; V[:,2]=z; move(s.t,V); uv=V[s.F][:,:2]*.28+.13; s.t.data.uv_layers[0].data.foreach_set("uv",uv.astype(np.float32).ravel()); W=np.zeros((2*n,3)); W[:n,:2]=I; W[:n,2]=z; W[n:,:2]=I; W[n:,2]=z-max(depth,.002); move(s.w,W[np.r_[n:2*n,0:n]]); G=np.zeros((n+1,3)); G[:n]=W[n:]; G[n]=(*q,z-max(depth,.002)); move(s.f,G); s.f.data.uv_layers[0].data.foreach_set("uv",(G[np.array([(i,(i+1)%n,n) for i in range(n)]).ravel()][:,:2]*.28+.13).astype(np.float32).ravel())
def prism(name,h,m,cap):
    """the three-sided bit, width 1*A, bottom at z=0, three scooped flutes"""
    V=tri(0.); pts=[]
    for i in range(3):
        c=V[i]; a0=math.atan2(*(V[(i+1)%3]-c)[::-1]); a1=math.atan2(*(V[(i+2)%3]-c)[::-1]); a1=a0+(a1-a0+math.pi)%math.tau-math.pi; pts+=[c+np.array([math.cos(b),math.sin(b)]) for b in np.linspace(a0,a1,34)[:-1]]
    pts=np.array(pts)*A*.996; n=len(pts); return mesh(name,[(x,y,0) for x,y in pts]+[(x,y,h) for x,y in pts]+[(x*.97,y*.97,h+.05) for x,y in pts],[tuple(range(n-1,-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[(n+i,n+(i+1)%n,2*n+(i+1)%n,2*n+i) for i in range(n)]+[tuple(range(2*n,3*n))],[m,cap],None,[0]*(1+n)+[1]*(n+1),smooth=False)
def build():
    global hl,hr,bitR,bitS,chuck1,chuck2,cube,fr,chips,glow,dots,eyesc,path
    room(); lights(); board(13.5,8.6,mat("wal",rough=.4,tex="walnut",rep=(.5,1.),coat=.4)); oak=mat("oak",rough=.45,tex="oak",rep=(1,1),spec=.4,coat=.2); inn=mat("inner","#C88F55",.8,tex="oak",rep=(.5,2.)); dp=mat("deep","#8A5A34",.9)
    hl=Hole(XL,1.78,oak,inn,dp); hr=Hole(XR,1.78,oak,inn,dp); w=3.56; d=1.95
    mesh("sides",[(-w,Y0-d,0),(w,Y0-d,0),(w,Y0-d,TH),(-w,Y0-d,TH),(w,Y0+d,0),(w,Y0+d,TH),(-w,Y0+d,0),(-w,Y0+d,TH)],[(0,1,2,3),(1,4,5,2),(6,0,3,7),(4,6,7,5)],oak,np.array([(0,0),(2,0),(2,.3),(0,.3),(0,0),(1,0),(1,.3),(0,.3),(0,0),(1,0),(1,.3),(0,.3),(0,0),(2,0),(2,.3),(0,.3)]),smooth=False)
    st=mat("steel","#C9D2DE",.28,metal=.8,spec=.6); dk=mat("chuckm","#39445C",.35,metal=.6); red=mat("bred","#F2404F",.35,coat=.4,emit=.08)
    n=40; V=[];F=[]      # the usual twist drill
    for i in range(n+1):
        z=i/n*3.2; a=z*2.1; 
        for j in range(24): b=j*math.tau/24; rr=1.06*(1-.30*math.exp(-((math.sin((b-a)))**2)/.10)) if z<2.6 else .55; rr*=min(1,.12+z/.55) if z<.48 else 1; V.append((rr*math.cos(b),rr*math.sin(b),z))
        if i: F+=[((i-1)*24+j,(i-1)*24+(j+1)%24,i*24+(j+1)%24,i*24+j) for j in range(24)]
    bitR=group("bitR",[mesh("tw",V,F,st),lathe("ch",[(0,2.7),(.70,2.7),(.95,3.2),(.95,4.4),(.5,4.7),(.5,14),(0,14)],dk,40)])
    bitS=group("bitS",[prism("pz",1.5,st,red),lathe("sh",[(0,1.5),(.30,1.5),(.30,5.6),(0,5.6)],st,30)]); chuck2=lathe("ch2",[(0,5.3),(.50,5.3),(.72,5.7),(.72,6.8),(.42,7.1),(.42,16),(0,16)],dk,40); mk=[ball("mk",(A*H3*.80*math.cos(k*math.tau/3),A*H3*.80*math.sin(k*math.tau/3),1.56),.13,mat("white","#FFFFFF",.4,emit=.3),20,(1,1,.3)) for k in range(3)]; [setattr(o,"parent",bitS) for o in mk]
    s_=A*.975; cb=box("cube",(0,0,0),(s_,s_,s_),mat("cubem","#FFC21F",.35,coat=.4,emit=.05),.20,5); ey=[]
    cube=group("cubeg",[cb]); eyesc=[]
    for x in(-.42,.42): a=ball("cew",(x,-s_/2,.12),.28,mat("eyew","#FFFFFF",.25,coat=.5),28,(1,.5,1)); b=ball("cep",(x,-s_/2-.11,.12),.15,mat("pupil","#0B1020",.2,coat=.6),20,(1,.5,1)); a.parent=b.parent=cube; eyesc.append((a,b,x))
    fr=[Friend("pink",-2.75,3.75,1.0,1.10),Friend("mint",0.,4.25,1.05,1.10),Friend("green",2.75,3.75,1.0,1.10)]
    rg=np.random.default_rng(4); chips=[]; cm=[mat("chip%d"%i,c,.85) for i,c in enumerate(("#E2B47C","#C98F54","#F0CF9E"))]
    for i in range(150):
        o=box("chp",(0,0,0),(rg.uniform(.07,.20),rg.uniform(.05,.11),.03),cm[i%3],0); side=i%2; u=(i//2)/75; a=rg.uniform(0,math.tau); v=rg.uniform(1.2,3.4); chips.append((o,side,u,a,v,rg.uniform(3.2,5.6),rg.uniform(-9,9,3)))
    g=mat("glow","#FFE14A",emit=7.); h=A/2+.02; glow=[box("gl",(XR+x*h,Y0+y*h,TH+.03),(.055 if x else A+.1,.055 if y else A+.1,.05),g) for x,y in((1,0),(0,1),(-1,0),(0,-1))]; dots=[ball("tdot",(0,0,0),.15,mat("hot","#FF3D57",emit=6.),20) for _ in range(4)]; path=mesh("path",*tube(np.zeros((90,3))+np.linspace(0,1,90)[:,None],.03,8),g)
def turn(t):
    """angle of the three-sided bit: slow at first, one third of a turn opens the square"""
    b=Q("bit")+.55; slow=max(0,min(t,Q("fits")-1.35)-b); return .62*slow+2.3*max(0,min(1.6,t-Q("fits")+1.35))**2*.9 if t>b else 0.
def pose(t):
    circ,square,yes,bit,round_,wide,touch,fits,corners,loop,three=[Q(k) for k in("circ","square","yes","bit","round_","wid","touch","fits","corners","loop","three")]; end=Q("total",30.)
    d1=TH*max(0,min(1,(t-.15)/1.5)); z1=TH-d1+5.5*sm(t,1.75,.6); bitR.location=(XL,Y0,z1+(.5*(1-sm(t,0,.15)))); bitR.rotation_euler=(0,0,-9.*t); [show(o,t<2.5) for o in bitR.children]; hl.pose(np.full(M,1.06),d1)
    # cube: lands on the round hole, later drops into the square one
    s_=A*.975; zt=TH+s_/2; f0=square+.05; u=max(0,min(1,(t-f0)/.45)); z=lerp(zt+5.,zt,u*u); w=t-f0-.45; 
    if w>0: z+=.45*max(0,(w/.34)*(1-w/.34))*4*(w<.34)
    til=.16*math.exp(-3.2*max(0,w))*math.sin(13*max(0,w)) if w>0 else 0.; c=np.array([XL,Y0-.0,z]); jt=fits+.10
    if t>jt-.55:
        a=sm(t,jt-.55,.45); c=np.array([lerp(XL,XR,a),Y0,zt+1.9*4*a*(1-a)*.5+1.0*a]); 
        if t>jt: v=min(1,(t-jt)/.30); c=np.array([XR,Y0,lerp(zt+1.0,s_/2+.005,v*v)])
    cube.location=tuple(c); cube.rotation_euler=(0,til,0); [show(o,t>f0-.02) for o in cube.children]; bl=any(abs(t-b)<.07 for b in(3.4,6.2,9.5,13.,fits+1.1,fits+4.)); lk=(math.sin(t*1.1)*.5,-.2) if t<bit else (.9,.1) if t<jt-.5 else (0,-.3)
    for a_,b_,x in eyesc: a_.scale=(1,.5,.12 if bl else 1); b_.scale=(1,.5,.12 if bl else 1); b_.location=(x+.10*lk[0],-s_/2-.11,.12+.08*lk[1])
    # the three-sided bit
    an=turn(t); dep=0 if t<bit+.55 else min(TH,.30*min(1,(t-bit-.55)/.9)+ (TH-.30)*sm(t,fits-2.4,1.3)); up=sm(t,fits-.95,.55) if t<corners-.5 else 1-sm(t,corners+.9,.6)+ (sm(t,three+3.0,.6) if t>three+3 else 0); zb=lerp(TH+6.5,TH+.02,sm(t,bit-.25,.75))-dep+7*up; m=middle(an)*A; bitS.location=(XR+m[0],Y0+m[1],zb); bitS.rotation_euler=(0,0,an); chuck2.location=(XR+m[0],Y0+m[1],zb); on=bit-.3<t; [show(o,on) for o in list(bitS.children)+[chuck2]]
    r_=cut(an) if t>=bit+.55 else CUM[0]; hr.pose(r_*A if dep>0 else np.full(M,.004),dep if dep>0 else 0.)
    q=sm(t,wide-.05,.25)*(1-sm(t,fits-1.15,.2)); [show(o,q>.03) for o in glow]; tq=sm(t,touch-.05,.2)*(1-sm(t,fits-1.15,.2))
    for o,sd in zip(dots,SIDE): p=(reach(an,sd)+middle(an))*A; o.location=(XR+p[0],Y0+p[1],TH+.10); show(o,tq>.03); o.scale=(tq,)*3
    show(path,False)
    for o,side,u,a,v,vz,rot in chips:
        t0=(.2+1.45*u) if side==0 else (bit+.6+(fits-1.6-bit)*u); w=t-t0; x0=XL if side==0 else XR; show(o,w>0)
        if w>0:
            tl=(vz+math.sqrt(vz*vz+2*13*.02))/13; k=min(w,tl); rr=1.15+v*k; x,y=x0+rr*math.cos(a),Y0+rr*math.sin(a); z=TH+.02+vz*k-6.5*k*k; on_=abs(x)<3.5 and abs(y-Y0)<1.9
            if not on_ and w>=tl: z=.03; k2=min(w-tl,.3); x+=v*.3*k2; 
            inl=math.hypot(x-XR,y-Y0)<1.45 or math.hypot(x-XL,y-Y0)<1.25; o.location=(x,y,max(z,(TH+.02 if on_ else .03))); o.rotation_euler=(rot[0]*k,rot[1]*k,rot[2]*k); show(o,not(inl and w>=tl))
    for i,f in enumerate(fr):
        jy=hop(t,jt+.35+.1*i,.42,.6)+hop(t,jt+.85+.1*i,.42,.4); tg=(XL,Y0,1.5) if t<square+1 or (False) else (XR,Y0,1.5) if t>bit-.2 else tuple(c); f.pose(t,None,f.see(tg),1. if t>yes else .2,jy,[b+.5*i for b in(1.3,4.1,7.3,10.6,14.1,17.9,21.5,25.3)],turn=(.10,0,-.10)[i])
    k=sm(t,0,3.5); g=sm(t,round_-.4,.9)*(1-sm(t,fits-1.3,.8)); camera((lerp(.25*math.sin(t*.2),XR*.62,g),lerp(-12.6,-9.0,g),lerp(12.0,15.2,g)),(lerp(0,XR*.80,g),lerp(.55,.15,g),lerp(.8,.9,g)),lerp(8.15-.25*k,5.35,g))
    anchor("sq",(XR,Y0,TH)); anchor("cn",(XR+A/2,Y0+A/2,TH))
if __name__=="__main__": build(); run(pose)
