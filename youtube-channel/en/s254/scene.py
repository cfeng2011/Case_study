"""A tire with grooves and a smooth one. Dry road: on a ramp that gets steeper the grooved one slides first; painted tires leave a print with gaps and a full one. Wet road: the water leaves through the grooves, the smooth tire floats on it. A race car changes its tires when it rains."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.25
from places import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["dry","whi","gro","smo","cd","go","a_","gno","gap","tou","rac","why","rai","wat","wit","boa","stx","sho","total"]
dry,whi,gro,smo,cd,go,a_,gno,gap,tou,rac,why,rai,wat,wit,boa,stx,sho,total=[Q(k,1e6) for k in E_]
TAU=math.tau; rad=math.radians; X2,X3,X4=400.,800.,1200.; C2=gno-.14; C3=rac-.14; C4=why-.14; C5=stx-.14; Z1=.55
# ------------------------------------------------ tires: axle along y, radius R, half width H
def groove(w,a,n=22):
    """1 inside a groove; w -1..1 across, a the angle"""
    if min(abs(abs(w)-.42),9)<.062 or abs(w)<.055: return 1
    p=TAU/n; k=a+(.16 if abs(w)>.42 else 0)*1.0+(.20*abs(w) if abs(w)>.42 else -.34*w); return 1 if (k%p)<.20*p and abs(w)<.97 else 0
def tire(name,R,H,grooved,na=352,nw=66,dep=.105,n=22):
    tr=mat("tread","#4C5368",.72,coat=.05); gr=mat("grv","#10131C",.95); sm_=mat("slick","#4C5368",.38,coat=.35); sw=mat("sidew","#343A4D",.75); P=[]
    w=np.linspace(-1,1,nw+1); a=np.arange(na)/na*TAU; prof=R*(1-.10*np.abs(w)**7)
    if grooved:
        wc=(w[:-1]+w[1:])/2; ac=a+math.pi/na; G=np.array([[groove(x,y,n) for x in wc] for y in ac]); V=[];F=[];mi=[]; d=dep*R
        r0=np.array([R*(1-.10*abs(x)**7) for x in w]); I={}
        def vid(i,j,lv):
            k=(i%na,j,lv)
            if k not in I: r=r0[j]-d*lv; I[k]=len(V); V.append((r*math.cos(a[i%na]),w[j]*H,r*math.sin(a[i%na])))
            return I[k]
        for i in range(na):
            for j in range(nw):
                g=G[i,j]; F.append((vid(i,j,g),vid(i+1,j,g),vid(i+1,j+1,g),vid(i,j+1,g))); mi.append(int(g))
                if j+1<nw and G[i,j+1]!=g: F.append((vid(i,j+1,0),vid(i+1,j+1,0),vid(i+1,j+1,1),vid(i,j+1,1))); mi.append(1)
                if G[(i+1)%na,j]!=g: F.append((vid(i+1,j,0),vid(i+1,j+1,0),vid(i+1,j+1,1),vid(i+1,j,1))); mi.append(1)
        o=mesh(name,V,F,[tr,gr],None,mi,smooth=True); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); P.append(crisp(o,28))
    else: V=[(prof[j]*math.cos(x),w[j]*H,prof[j]*math.sin(x)) for x in a[::4] for j in range(nw+1)]; m=nw+1; k=len(a[::4]); P.append(mesh(name,V,[(i*m+j,((i+1)%k)*m+j,((i+1)%k)*m+j+1,i*m+j+1) for i in range(k) for j in range(nw)],sm_))
    rim=mat("rim","#E9EEF8",.25,metal=.55); hubm=mat("hubc","#FFC21F",.4,coat=.5)
    for s in(-1,1):
        o=lathe("sw",[(R*.60,s*H*.80),(R*.66,s*H*1.02),(R*.80,s*H*1.05),(R*.90,s*H*1.0),(R*.902,s*H*.97)],sw,72); o.rotation_euler=(-math.pi/2,0,0); P.append(o); o=lathe("rm",[(R*.61,s*H*.84),(R*.56,s*H*.90),(R*.50,s*H*.72),(R*.20,s*H*.62),(R*.15,s*H*.78),(0,s*H*.80)],rim,48); o.rotation_euler=(-math.pi/2,0,0); P.append(o)
        for k in range(5): x=TAU*k/5; q=ball("nut",(R*.34*math.cos(x),s*H*.66,R*.34*math.sin(x)),R*.05,mat("dkn","#3A425A",.5),12); P.append(q)
    return group(name+"g",P)
def racer():
    """a race car, nose to +x, 4.6 long; returns the group and the places of the wheels"""
    c=mat("rc","#F2404F",.25,coat=.9); w=mat("rw","#FFFFFF",.35,coat=.6); d=mat("rd","#232B3E",.5); o=[rslab("b1",[(-1.9,.30),(1.2,.30),(2.55,.34),(2.62,.44),(1.1,.78),(.35,.86),(-.1,.90),(-.75,1.28),(-1.15,1.20),(-1.95,.62)],.72,c,.10),rslab("b2",[(-1.55,.26),(.55,.26),(.75,.42),(.55,.64),(-1.35,.70),(-1.62,.50)],1.55,c,.12)]
    o+=[rslab("fw",[(2.28,.16),(2.92,.18),(2.92,.26),(2.28,.30)],2.15,w,.03),box("fe",(2.62,-1.08,.32),(.66,.07,.36),d,.02),box("fe",(2.62,1.08,.32),(.66,.07,.36),d,.02),rslab("rw",[(-2.45,1.30),(-1.85,1.18),(-1.85,1.27),(-2.45,1.42)],1.65,w,.03),box("re",(-2.15,-.84,1.12),(.72,.07,.72),d,.02),box("re",(-2.15,.84,1.12),(.72,.07,.72),d,.02),box("rs",(-2.05,0,.95),(.16,.10,.62),d,.02),box("st1",(.9,0,.62),(1.5,.20,.50),w,.08)]
    for s in(-1,1): o+=[box("ax",(1.62,s*.62,.50),(.09,.72,.07),d,.02),box("ax",(-1.30,s*.62,.56),(.09,.72,.07),d,.02)]
    return group("racer",o),[(1.62,-1.02,.50,.50),(1.62,1.02,.50,.50),(-1.30,-1.06,.58,.58),(-1.30,1.06,.58,.58)]
WY=[(.50,.24),(.58,.31)]
SE=4.3; SL=.5*5.6
def build():
    global plank,A_t,fr,prints,pt,rc,rcw,rcr,trk,rain,lanes,wsurf,drops,mech,bubble
    reset("#8CCBFF",.80,expo=.10); sun("sun",(.40,.70,-.95),3.6,6,"#FFF1D8"); rg=np.random.default_rng(4); asp=mat("asp","#6A7289",.95); wl=mat("wline","#FFFFFF",.7); gs=mat("grass2","#74BE5A",.95); leaf=[mat("lf%d"%i,c,.85) for i,c in enumerate(("#3F9B4F","#55AE55","#2F8750"))]; ye=mat("yel","#FFD23F",.5,coat=.3)
    def bushes(X,y0,z,n=14,k0=1.1,k1=1.9):
        for i in range(n): x=X-13+2*i+rg.uniform(-.5,.5); k=rg.uniform(k0,k1); y=y0+rg.uniform(0,4); [ball("bush",(x+dx*k,y,z+(.4+zz)*k),r*k,leaf[(i+j)%3],22) for j,(dx,zz,r) in enumerate(((0,.35,1.),(.8,.15,.75),(-.8,.1,.7)))]
    # ---- the ramp
    mesh("gr",[(-60,-40,-.62),(60,-40,-.62),(60,24,-.62),(-60,24,-.62)],[(0,1,2,3)],gs,smooth=False); bushes(0,11,-.6)
    for i in range(5): [ball("cl",((-22+11*i+dx)*.42,30,1.3+1.2*(i%2)+dz*.55),r*.55,mat("cloud","#FFFFFF",1.,emit=.45),24,(1.25,.6,.8)) for dx,dz,r in((0,0,2.),(2.1,-.2,1.5),(-2.1,-.3,1.4))]
    plank=group("plank",[box("pk",(0,4.4,-.25),(7.6,8.8,.5),asp,.06),box("pe",(0,-.03,-.25),(7.6,.06,.34),ye,0)]+[box("pd",(0,.7+1.5*i,.008),(.14,.85,.012),wl,0) for i in range(6)]+[box("pl",(s*3.6,4.4,.008),(.12,8.8,.012),wl,0) for s in(-1,1)]); plank.location=(0,-3.7,0); [box("leg",(s*3.2,-3.45,-.5),(.5,.5,.5),mat("legm","#39435F",.6),.05) for s in(-1,1)]
    R,H=1.42,.78; A_t=[tire("ta",R,H,True),tire("tb",R,H,False)]; fr=[Friend("mint",-1.85,0,0,.62,hat=None),Friend("yellow",1.85,0,0,.62,hat=None)]
    # ---- the prints
    X=X2; mesh("rb",[(X-30,-60,0),(X+30,-60,0),(X+30,60,0),(X-30,60,0)],[(0,1,2,3)],mat("aspl","#8E97AE",.95),smooth=False); pa=mat("paint","#FFD23F",.55,coat=.2,emit=.12); pt=[tire("tc",R,H,True),tire("td",R,H,False)]; [setattr(o,"location",(X,0,-50)) for o in pt]; prints=[]
    ds=.16; nW=44
    for k,(x0,gv) in enumerate(((-1.95,True),(1.95,False))):
        L=[]
        for i in range(58):
            s0=i*ds; V=[];F=[]; sub=4
            for q in range(sub):
                for j in range(nW):
                    w=-1+2*(j+.5)/nW; a=(s0+ds*(q+.5)/sub)/R
                    if abs(w)>.93 or (gv and groove(w,a)): continue
                    b=len(V); xa,xb=x0+H*(w-1/nW),x0+H*(w+1/nW); ya,yb=s0+ds*q/sub,s0+ds*(q+1)/sub; V+=[(X+xa,ya,.012),(X+xb,ya,.012),(X+xb,yb,.012),(X+xa,yb,.012)]; F.append((b,b+1,b+2,b+3))
            o=mesh("pr",V,F,pa,smooth=False); L.append(o)
        prints.append(L)
    fr+=[Friend("mint",X-1.95,0,0,.55,hat=None),Friend("yellow",X+1.95,0,0,.55,hat=None)]
    # ---- the race track
    X=X3; mesh("gr3",[(X-60,-60,-.03),(X+60,-60,-.03),(X+60,60,-.03),(X-60,60,-.03)],[(0,1,2,3)],gs,smooth=False); g,places=racer(); rc=g; rc.location=(X,0,0); rcw=[];rcr=[]
    for x,y,z,r in places: rcw.append(tire("rs",r,.26 if r<.55 else .33,False)); rcr.append(tire("rr",r,.26 if r<.55 else .33,True,176,44,.13,16))
    [setattr(o,'location',(X,0,-50)) for o in rcw+rcr]; fr.append(Friend("yellow",X,0,1.2,.42,hat=None)); red=mat("red","#F2404F",.5); T_=[box("tk",(0,0,-.02),(90,7.4,.05),asp,0)]; trk=[group("trk",T_),[],[],[]]; jk=[box('jk',(0,0,0),(.34,.34,1.),mat('jack','#FFC21F',.4,coat=.5),.03) for _ in range(2)]; trk.append(jk); trk[0].location=(X,0,0); [setattr(o,'location',(X,0,-50)) for o in jk]
    for i in range(26): x=-22+44*i/26; k=rg.uniform(.8,1.5); y=rg.uniform(6.2,15.5); o=group('bs',[ball('bush',(dx*k,rg.uniform(-.3,.3),(.4+zz)*k),r*k,leaf[(i+j)%3],20) for j,(dx,zz,r) in enumerate(((0,.35,1.),(.8,.15,.75),(-.8,.1,.7)))]); o.parent=trk[0]; o.location.y=y; trk[3].append((o,x))
    for s in(-1,1):
        for i in range(44): o=box("curb",(0,s*3.95,.03),(1.0,.55,.12),red if i%2 else wl,.02); o.parent=trk[0]; trk[1].append((o,-22+i))
    for i in range(22): o=box("dh",(0,0,.012),(1.0,.14,.012),wl,0); o.parent=trk[0]; trk[2].append((o,-22+2*i))
    mech=[Friend("pink",X,0,.6,.55,hat=None),Friend("mint",X,0,.6,.55,hat=None)]
    # ---- the wet road, two lanes one above the other, cut open
    X=X4; box("bk4",(X,5.,0),(40,.3,40),mat("rainsky","#8DA3D6",.95),0); box("soil",(X,1.2,-7.2),(30,4.0,8.0),mat("soil","#8B7262",.95),0); area("low4",(X-1,-9,-1.5),(X,2,-2.2),5,1100,"#FFFFFF"); lanes=[]; wm=mat("water","#7FD4FF",.12,spec=.8,coat=.5,alpha=.60); wf=mat("waterf","#4DB9FF",.3,coat=.3,alpha=.82,emit=.15); wsurf=[]
    for k,z in enumerate((1.9,-2.6)):
        box("ln",(X,1.2,z-.30),(30,4.0,.60),asp,0); D=[box("ld",(X,-.815,z-.30),(.9,.03,.10),ye,0) for _ in range(12)]; t_=tire("tw%d"%k,1.35,.74,k==0); f=Friend(("mint","yellow")[k],X,-1.0,z+1.35,.60,hat=None); t_.location=(X,0,-50); lanes.append((z,D,t_,f))
        n=91; V=[(X,0,0)]*(n*4); F=[(i,i+1,n+i+1,n+i) for i in range(n-1)]; F2=[(2*n+i,2*n+i+1,3*n+i+1,3*n+i) for i in range(n-1)]; wsurf.append(mesh("ws",V,F+F2,[wm,wf],None,[0]*(n-1)+[1]*(n-1)))
    dm=mat("dropb","#8FD8FF",.1,spec=.8,coat=.6,emit=.25); drops=[[ball("dp",(X,0,-90),.085,dm,10) for _ in range(46)] for _ in range(2)]
    rm=mat("rainm","#DDF1FF",.3,emit=.55,alpha=.75); rain=[(mesh("rn",*tube([(0,0,0),(0,0,.55)],.016,5),rm),rg.uniform(0,1,4)) for _ in range(90)]; [setattr(o,'location',(X,0,-90)) for o,_ in rain]
def put_(g,at,rot,on=True): g.location=at; g.rotation_mode="QUATERNION"; g.rotation_quaternion=rot; [show(o,on) for o in g.children]
qx=lambda a: Matrix.Rotation(a,4,"X").to_quaternion(); qy=lambda a: Matrix.Rotation(a,4,"Y").to_quaternion(); qz=lambda a: Matrix.Rotation(a,4,"Z").to_quaternion()
def raining(t,c,sx,sz,on,y=-2.2,v=13.):
    for o,r in rain:
        show(o,on)
        if on: z=((r[1]-t*v/sz)%1)*sz; o.location=(c[0]+(r[0]-.5)*sx,c[1]+y+(r[2]-.5)*2.,c[2]-sz/2+z); o.rotation_euler=(0,.05,0)
def landing(u,h=1.15,g=13.):
    """a rubber tire falls from h and bounces twice"""
    T=math.sqrt(2*h/g)
    if u<T: return h-.5*g*max(0.,u)**2
    u-=T
    for e in(.20,.045):
        v=math.sqrt(2*g*h*e); T=2*v/g
        if u<T: return v*u-.5*g*u*u
        u-=T
    return 0.
def pose(t):
    bl=[1.9,3.6,5.9,8.4,11.,13.5,16.2,18.8,21.3,24.,26.2]
    if t<C2 or t>1e5:
        an=rad(45)*sm(t,a_-.05,1.45); TS=a_+1.12; sl=0. if t<TS else .5*6.5*(t-TS)**2; wob=.0; plank.rotation_euler=(an,0,0); Rm=Matrix.Rotation(an,3,"X"); pv=np.array([0,-3.7,0]); en=.05*math.sin(t*2.)
        for i,(g,f) in enumerate(zip(A_t,fr)):
            x=(-1.85,1.85)[i]; zl=landing(t-.06-.13*i); s_=3.35-(sl if i==0 else .10*sm(t,TS,.8)); p=pv+np.array(Rm@Vector((x,s_,1.42+zl))); roll=-.55 if t<a_ else -.55; yaw=math.pi/2+(.10*math.sin(t*.9+i*1.5) if t<a_ else .10*math.sin(a_*.9+i*1.5)*(1-sm(t,a_,.5)))
            if i==0 and s_<-.6: p=pv+np.array(Rm@Vector((x,-.6,1.42)))+np.array([0,-(-.6-s_)*.8,-(-.6-s_)*1.1])
            put_(g,tuple(p),Rm.to_quaternion()@qz(yaw)@qy(roll+i*.3)); q=p+np.array(Rm@Vector((0,0,1.42+.50+.16*min(1,zl*3)))); sad=i==0 and t>TS-.25; f.pose(t,tuple(q),((.8,-.2) if i==0 else (-.8,-.2)) if t<go else ((0,-.7) if i==0 else (-.6,-.6)),-1. if sad else 1.,(hop(t,whi+.2+.25*i,.36,.25)+(hop(t,TS+.9,.34,.4)+hop(t,TS+1.3,.34,.35) if i else 0.)),[b+.4*i for b in bl])
        u=sm(t,a_,1.3); Z=np.array([0,-1.2+.9*u,1.55+.75*u]); wide=8.6+.5*u; el=rad(20); anchor("a",(-1.85,-1.9,.35)); anchor("b",(1.85,-1.9,.35)); anchor("bt",tuple(fr[1].at+np.array([0,0,.8])))
    elif t<C3:
        X=X2; v=2.55; s_=max(0.,(t-C2)*v+.5); s_=min(s_,8.9)
        for i,(g,f,L) in enumerate(zip(pt,fr[2:4],prints)):
            x=X+(-1.95,1.95)[i]; put_(g,(x,s_,1.42),qz(math.pi/2)@qy(s_/1.42)); f.pose(t,(x,s_+.1,2.84+.42),(0,-.9),1.,0.,[b+.4*i for b in bl]); [show(o,(j+1)*.16<s_+.05) for j,o in enumerate(L)]
        Z=np.array([X,s_*.68+.35,.3]); wide=8.2; el=rad(52); party.RX=-.80
        for i,n in enumerate("ab"): anchor(n,(X+(-1.95,1.95)[i],max(.2,s_-3.6),0)); anchor(n+"m",(X+(-1.95,1.95)[i],s_*.5-.1,0))
    elif t<C4 or t>=C5:
        X=X3; wet=t>=C5; yw=rad(-38) if not wet else rad(-32); M=Matrix.Rotation(yw,3,"Z"); dist=9.5*(t-C3) if not wet else 0.; dr=0.; lv=0.; T0=stx+.55; T1=sho+.15; T2=sho+1.30
        if wet: lv=.55*sm(t,T0,.35)*(1-sm(t,T2,.25)); q=t-T2-.45; dr=.5*5.*q*q if q>0 else 0.; dist=dr
        sway=.25*math.sin((t-C3)*2.2) if not wet else 0.; o0=np.array([X,0,0])+np.array(M@Vector((0,sway,lv+.012*math.sin(t*37)*(not wet)))); rc.location=tuple(o0); rc.rotation_euler=(0,0,yw+.05*math.cos((t-C3)*2.2)*(not wet)); trk[0].location=(X,0,0); trk[0].rotation_euler=(0,0,yw)
        for o,x in trk[1]: o.location.x=((x-dist+22)%44)-22
        for L_ in(trk[2],trk[3]):
            for o,x in L_: o.location.x=((x-dist+22)%44)-22
        for o,x in zip(trk[4],(.75,-.75)): show(o,lv>.06); q_=o0+np.array(M@Vector((x,-.35,0))); o.location=(q_[0],q_[1],(lv+.28)/2); o.scale=(1,1,max(.05,lv+.28)); o.rotation_euler=(0,0,yw)
        H_=[(1.62,-1.02,.50,.50),(1.62,1.02,.50,.50),(-1.30,-1.06,.58,.58),(-1.30,1.06,.58,.58)]
        for i,(x,y,z,r) in enumerate(H_):
            sd=-1 if y<0 else 1; off_=3.6*sm(t,T0+.30+.06*i,.55) if wet else 0.; on_=3.6*(1-sm(t,T1+.10+.06*i,.55)) if wet else 9.; spin=dist/r
            for g,d,vis in((rcw[i],off_,not wet or off_<3.55),(rcr[i],on_,wet and t>T1+.05)):
                p=o0+np.array(M@Vector((x+d*.25*(1 if i<2 else -1),y+sd*d,z-lv*min(1,d/.5)))); put_(g,tuple(p),qz(yw+(.18*math.sin((t-C3)*2.2) if i<2 and not wet else 0))@qy(spin+(0 if d<.01 else 0.))@Matrix.Identity(4).to_quaternion(),vis)
        f=fr[4]; f.pose(t,tuple(o0+np.array(M@Vector((.02,0,1.18)))),(-.5,0) if not wet else (-.4,.7),1. if not wet or t>T2 else -.3,0.,bl)
        for i,m in enumerate(mech):
            b=(( 1.9,-2.5),(-1.5,-2.7))[i]; p=np.array([X,0,.55])+np.array(M@Vector((b[0]-dr,b[1],0))); m.pose(t,tuple(p),(.3,.3),1.,(hop(t,T0+.15,.3,.5)+hop(t,T1+.55,.3,.5)+hop(t,T2+.3,.34,.7)+hop(t,T2+.7,.34,.7)),[b_+.3*i for b_ in bl],on=wet)
        Z=np.array([X,0,.75]); wide=6.0 if not wet else 7.2; el=rad(25); party.RX=-.38; raining(t,Z,11,18,wet and t>stx-.1); anchor("car",tuple(o0+np.array([0,0,1.7]))); anchor("w",tuple(o0+np.array(M@Vector((1.62,-1.3,.5))))); anchor("w2",tuple(o0+np.array(M@Vector((-1.3,-1.3,.58)))))
    else:
        X=X4; v=5.2; lift=.40*sm(t,wit-.05,.75); w_on=sm(t,rai-.1,.5); LV=.46
        for k,(z,D,g,f) in enumerate(lanes):
            up=(lift+.05*math.sin(t*5.1)*(lift>.05)) if k else 0.; rock=.05*math.sin(t*3.3)*(lift>.05) if k else 0.; sp=-(t*v/1.35)*(1 if k==0 else 1-.55*sm(t,wit,.8)); put_(g,(X,0,z+1.35+up),qy(sp)); [setattr(o.location,"x",X+((i*1.7+t*v)%20.4)-10.2) for i,o in enumerate(D)]
            f.pose(t,(X+rock*2,-1.02,z+1.35+up),(-.7,-.1) if k==0 else ((-.7,-.1) if t<wit else (.2,-.9)),1. if k==0 or t<wit else -.8,0.,[b+.4*k for b in bl])
            n=91; x=np.linspace(-5,5,n); L=LV*w_on; a=np.abs(x)/1.35; bot=np.where(a<1,1.35*(1-np.sqrt(np.maximum(0,1-np.minimum(a,1)**2))),9.)+up
            h=L*(1+.10*np.sin(3.1*x-t*9)+.07*np.sin(5.3*x-t*13+1))+.34*L/LV*np.exp(-((x+1.05)/.38)**2)*(1 if k==0 else 1.25)*(t>rai); h=np.where(x>.5,h*(.30 if k==0 else .95)+.05*np.sin(9*x-t*25)*w_on,h); h=np.maximum(.0,np.minimum(h,np.maximum(bot,0.))) if True else h; h=np.maximum(h,.004)
            V=np.zeros((4*n,3)); V[:n]=np.stack([X+x,np.full(n,-.80),z+h],1); V[n:2*n]=np.stack([X+x,np.full(n,3.2),z+h],1); V[2*n:3*n]=np.stack([X+x,np.full(n,-.805),z+h*0+.004],1); V[3*n:]=np.stack([X+x,np.full(n,-.805),z+h],1); move(wsurf[k],V); show(wsurf[k],w_on>.02)
            for i,o in enumerate(drops[k]):
                # through the grooves and out behind the tire, or thrown forward by the smooth one
                per=1.15; q=((t+i*per/46)%per)/per; r1,r2=((i*.618)%1),((i*.381)%1); on=w_on>.9 and (t>wat-.1 if k==0 else False); show(o,on)
                if on:
                    if q<.45: u=q/.45; x_=-1.6+2.1*u; zz=.13+.10*r1+(.16*(1-u) if u<.3 else 0)
                    else: u=(q-.45)/.55; x_=.5+3.6*u; zz=.15+.1*r1+(1.5+2.1*r2)*u-(2.6+1.6*r2)*u*u; zz=max(.05,zz)
                    o.location=(X+x_,-.86-.25*r2,z+zz); k_=.6+.9*r1; o.scale=(k_*1.3,k_,k_)
        Z=np.array([X,0,.78]); wide=8.0; el=rad(8); party.RX=-.14; raining(t,Z,10,18,t>rai-.2,-1.9); anchor("l0",(X+2.5,-1,lanes[0][0]+2.3)); anchor("l1",(X+2.4,-1,lanes[1][0]+2.3)); anchor("u0",(X+.55,-1,lanes[0][0]+.1)); anchor("u1",(X+.0,-1,lanes[1][0]+.2))
    if t<C2 or t>1e5: party.RX=-.28
    camera(tuple(Z+40*np.array([.015*math.sin(t*.5),-math.cos(el),math.sin(el)])),tuple(Z),wide)
if __name__=="__main__": build(); run(pose)
