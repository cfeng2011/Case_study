"""A cinema: the screen is full of tiny holes, because the speakers stand behind it. The screen turns to glass and shows them; a wall with big holes as a close-up."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.16
from places import *
from faces import Face
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["ful","mil","wha","oa","ob","oc","cd","go","a_","hid","voi","lets","sma","nxt","big","total"]
ful,mil,wha,oa,ob,oc,cd,go,a_,hid,voi,lets,sma,nxt,big,total=[Q(k,1e6) for k in E_]
rad=math.radians; TAU=math.tau; X2=400.; ZA=ful-.06; M1,M2,H2,M3=ful+.26,wha-.14,lets-.14,sma-.14; MZ=4.50      # zoom in, close-up 1 from M1 to M2, close-up 2 from H2 to M3; MZ: height of the actor's mouth
bk=[.9,3.6,6.1,8.3,11.9,14.6,17.3,20.2,23.0,25.4]; cl=lambda t,d=0.: 1. if any(abs(t-x-d)<.07 for x in bk) else 0.
COL=("#FFD23C","#4FE0C0","#FF8FC8")
def hmp(t,a,d): u=(t-a)/d; return math.sin(math.pi*u) if 0<u<1 else 0.
def talk(t): return (int(t*6.5)%2==0 or int(t*3.1)%3==0)
def filmmat(i):
    """picture i of the film as light; AL: how solid the screen is"""
    m=bpy.data.materials.new("film%d"%i); m.use_nodes=True; T=m.node_tree; T.nodes.clear(); n=T.nodes.new("ShaderNodeTexImage"); n.image=bpy.data.images.load(D_+"/film_%d.jpg"%i); h=T.nodes.new("ShaderNodeHueSaturation"); h.inputs["Saturation"].default_value=1.35; h.inputs["Value"].default_value=1.12; e=T.nodes.new("ShaderNodeEmission"); e.inputs[1].default_value=1.15; tr=T.nodes.new("ShaderNodeBsdfTransparent"); x=T.nodes.new("ShaderNodeMixShader"); x.name="AL"; x.inputs[0].default_value=1.; o=T.nodes.new("ShaderNodeOutputMaterial")
    L=T.links.new; L(n.outputs[0],h.inputs["Color"]); L(h.outputs[0],e.inputs[0]); L(tr.outputs[0],x.inputs[1]); L(e.outputs[0],x.inputs[2]); L(x.outputs[0],o.inputs[0]); return m
class Speaker:
    """a loudspeaker with eyes; its big cone is the mouth; front at y0, cone at height z"""
    def __init__(s,x,y0,z,w,h,R,col,eyes=True,zc=None):
        zc=z if zc is None else zc; b=mat("sp"+col,col,.35,coat=.5,spec=.5); dk=mat("spd","#1C2352",.5); ye=mat("spy","#FFC928",.35,coat=.6); lg=mat("spc","#39407E",.45,coat=.3); s.y0=y0; s.x=x; s.z=z; s.R=R
        o=[box("bd",(x,y0+.75,zc),(w,1.5,h),b,.20,6),hoop("rm",R*1.04,R*.11,ye,64,12)]; o[1].location=(x,y0-.02,z); q=lathe("cn",[(R*.97,0),(R*.90,-.04),(R*.40,-.42),(R*.38,-.42),(R*.36,-.30),(0,-.22)],lg,56); q.rotation_euler=(math.pi/2,0,0); q.location=(x,y0-.03,z); s.cn=q; c=ball("dc",(x,y0+.05,z),R*.36,dk,32,(1,.6,1)); s.dc=c; bd=lathe("bk",[(0,-.45),(R,-.45)],dk,40); bd.rotation_euler=(math.pi/2,0,0); bd.location=(x,y0+.0,z); o+=[q,c,bd]; s.o=o; s.f=Face(1.) if eyes else None; s.er=min(1.45,w*.50); s.ez=zc+h*.5-s.er*.62
    def pose(s,t,on,loud=1.,look=(0,-.4),jump=0.):
        p=.07*loud*math.sin(t*38)*(1 if talk(t) else .3); [show(q,on) for q in s.o]; s.cn.location.y=s.y0-.03+p; s.dc.location.y=s.y0+.05+p
        if s.f: s.f.pose((s.x,s.y0+.66*s.er,s.ez),s.er,look,1.,cl(t,.15*abs(s.x)),on,-.06); show(s.f.m,False); show(s.f.o,False)
def holes(name,nx,nz,sp,r,d,mf,mw,n=32):
    """a wall with round holes; every second row moved by half a step; returns the object and the middles of the holes"""
    a=(np.arange(n)+.5)/n*TAU-math.pi; u=np.stack([np.cos(a),np.sin(a)],1); s_=u/np.abs(u).max(1)[:,None]*sp/2; V=[];F=[];mi=[];C=[]
    for j in range(-nz,nz+1):
        for i in range(-nx,nx+1):
            c=np.array([i*sp+(sp/2 if j%2 else 0),j*sp]); C.append(c); b=len(V)
            for ring_,y in((s_,0.),(u*r*1.07,0.),(u*r,.06),(u*r,d)): V+=[(c[0]+p[0],y,c[1]+p[1]) for p in ring_]
            for k in range(3): F+=[(b+k*n+q,b+k*n+(q+1)%n,b+(k+1)*n+(q+1)%n,b+(k+1)*n+q) for q in range(n)]; mi+=[0 if k==0 else 1]*n
    o=mesh(name,V,F,[mf,mw],mi=mi,smooth=False); return o,np.array(C)
def build():
    global scr,sp_,cur,fr,pop_,bkt,rings,plate_,CC,eyes2,notes,dark2,wal2,lamp
    reset("#4A3A8C",.60,expo=.20); area("key",(-7,-16,15),(0,-4,2),6,2300,"#FFE9D0"); area("fil",(9,-14,9),(0,-4,2),8,900,"#B9A8FF"); area("bck",(0,7,13),(0,1.5,4),5,900,"#FFD9A8")
    car=mat("carpet","#5B2E86",.95,sheen=.3); box("flo",(0,-10,-.45),(60,60,.5),car,0); wl=mat("hw","#3A2470",.9); box("hback",(0,6.5,8),(60,.4,40),mat("hb","#2A2F7C",.9),0); lm=mat("aisle","#FFD97A",.4,emit=2.2); [ball("al",(d*4.55,-7.2-1.5*i,-.12),.13,lm,14,(1,1,.5)) for d in(-1,1) for i in range(9)]
    st=mat("stage","#7B46B8",.55,coat=.2); box("stg",(0,-.9,.62),(40,2.6,1.75),st,.10); box("ste",(0,-2.24,1.42),(40,.10,.16),mat("gold","#FFC93C",.3,coat=.6),.03)
    F=[filmmat(i) for i in range(3)]; scr=[mesh("scr%d"%i,[(-4.2,0,2.7),(4.2,0,2.7),(4.2,0,7.6),(-4.2,0,7.6)],[(0,1,2,3)],F[i],[(0,0),(1,0),(1,1),(0,1)],smooth=False) for i in range(3)]; fm=mat("frm","#12102E",.6); [box("frb",(0,.02,z),(8.9,.16,.26),fm,.04) for z in(2.57,7.73)]; [box("frs",(x,.02,5.15),(.26,.16,5.4),fm,.04) for x in(-4.33,4.33)]
    # curtains
    cm=mat("curt","#E0293F",.7,sheen=.5); cur=[]; u=np.linspace(0,1,90); z=np.linspace(1.5,11.5,8); V=[(x*3.6,-.35+.22*math.sin(x*3.6*5.2),w) for w in z for x in u]; f_=[(j*90+i,j*90+i+1,(j+1)*90+i+1,(j+1)*90+i) for j in range(7) for i in range(89)]
    for d in(-1,1): o=mesh("cur",V,f_,cm); o.location=(4.28 if d>0 else -4.28,0,0); o.scale=(d,1,1); cur.append(o)
    # what hides behind it
    sp_=[Speaker(0,1.15,MZ,3.0,4.9,1.02,"#4B5FE0",True,5.15),Speaker(-2.95,1.35,4.2,2.2,3.9,.78,"#19A88C",True,4.95),Speaker(2.95,1.35,4.2,2.2,3.9,.78,"#F2703C",True,4.95)]; box("rack",(0,1.9,2.35),(8.8,1.8,.5),mat("rack","#565F9E",.5),.06)
    # the audience
    sm_=mat("seat","#C4203A",.75,sheen=.5); fr=[Friend(n,x,-6.2,1.75,.95,hat=None) for n,x in(("mint",-2.55),("yellow",0),("blue",2.55))]
    for x in(-2.55,0,2.55): box("sb",(x,-7.9,-.05),(2.15,.55,2.15),sm_,.26,6)
    for x in(-1.28,1.28): box("arm",(x,-7.5,.50),(.30,1.3,.22),mat("armm","#3B1530",.5,coat=.3),.08)
    r0,r1,h=.40,.56,1.0; k=24; V=[(r*math.cos(a*TAU/k),r*math.sin(a*TAU/k),z) for r,z in((r0,0),(r1,h)) for a in range(k)]; bkt=mesh("bkt",V,[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)],[mat("bw","#FFFFFF",.5),mat("br","#F0304A",.5)],mi=[(i//2)%2 for i in range(k)],smooth=False); bkt.location=(1.28,-7.62,.62); rg=np.random.default_rng(3); pm=[mat("pc%d"%i,q,.85,emit=.08) for i,q in enumerate(("#FFF6DC","#FFE49A","#FFFDF4"))]; pop_=[]
    for i in range(46): a=rg.uniform(0,TAU); r=.47*math.sqrt(rg.uniform(0,1)); p=(1.28+r*math.cos(a),-7.62+r*math.sin(a),.62+h+.02+.22*(1-(r/.5)**2)+rg.uniform(-.03,.05)); pop_.append((ball("pc",p,rg.uniform(.085,.125),pm[i%3],12,(1,1.1,.85)),p,rg.uniform(.5,1.2),rg.uniform(-.5,.5)))
    rm=[mat("rw%d"%i,c,.4,emit=.9) for i,c in enumerate(COL)]; rings=[mesh("rg%d"%i,*tube(circ(1.),.05,8,True),rm[i%3]) for i in range(9)]
    # the close-up: a wall with holes
    pk=mat("skinw","#F58FC6",.55,emit=.16,coat=.1); plate_,CC=holes("plate",6,8,1.9,.42,.5,pk,mat("skind","#B65A92",.7)); plate_.location=(X2,0,0); dark2=box("dk2",(X2,1.6,0),(60,.2,60),mat("dk2","#070816",1.,spec=.02),0); wal2=box("wal2",(X2,1.5,0),(60,.2,60),mat("wal2","#4B5FE0",.6,emit=.25),0); area("k2",(X2-7,-12,10),(X2,0,0),6,1900,"#FFF0DA"); area("f2",(X2+9,-10,-4),(X2,0,0),7,700,"#D5E2FF"); lamp=area("bl2",(X2,-2.,6),(X2,1.4,0),4,60,"#FFFFFF")
    ew=mat("eyew","#FFFFFF",.25,coat=.5); pu=mat("pupil","#0B1020",.2,coat=.6); eyes2=[(ball("e2",(0,0,-60),.50,ew,40),ball("p2",(0,0,-60),.27,pu,28)) for _ in(0,1)]; notes=[mesh("nt%d"%i,*tube(circ(1.,28),.12,8,True),rm[i%3]) for i in range(34)]
def circ(R,n=56): a=np.arange(n)/n*TAU; return np.stack([R*np.cos(a),0*a,R*np.sin(a)],1)
def pose(t):
    m1=M1<=t<M2; m2=H2<=t<M3; hall=not(m1 or m2); al=1.-.80*sm(t,a_-.02,.30)*(1-sm(t,voi-.1,.35)*.0) if t<H2 else 1.; al=al if t<voi-.1 or t>=H2 else lerp(.20,.62,sm(t,voi-.1,.35)); loud=sm(t,a_-.05,.2)*(1 if t<H2 else 0)
    k=2 if cl(t,.5) else 1 if talk(t) and not(cd-.2<t<a_-.1) else 0
    for i,o in enumerate(scr): show(o,hall and i==k); o.data.materials[0].node_tree.nodes["AL"].inputs[0].default_value=al
    op=sm(t,a_-.05,.4)*(1 if t<H2 else 0)
    for d,o in zip((-1,1),cur): o.location.x=d*(4.28+5.*op+.03*math.sin(t*1.3)); show(o,hall)
    bhd=hall and a_-.10<t<H2
    for i,s in enumerate(sp_): s.pose(t,bhd,loud,((.1*math.sin(t*2),-.5),(.9,-.3),(-.9,-.3))[i])
    # sound comes out of the speakers and goes through the screen
    for i,o in enumerate(rings):
        q=(t-a_-.10-i*.24)/1.9; n_=len(rings)*.24/1.9; c=q%(n_) if q>0 else -1; ok=bhd and 0<c<1; show(o,ok)
        if ok: src=sp_[0]; y=src.y0-.1-7.6*c; move(o,tube(circ(.62+1.75*c),.085*(1-c)**.6+.008,8,True)[0]); o.location=(0,y,MZ)
    # the audience
    tr=sm(t,wha-.05,.32)*(1-sm(t,a_-.05,.25)); tr2=sm(t,big-.10,.3)
    for i,f in enumerate(fr):
        d=(1,-1,-1)[i]; p=None; tn=math.pi*(1-tr)*d+(.18,0,-.18)[i]*tr; up=hop(t,a_+.05+.07*i,.40,.6)+hop(t,.05+.13*i,.40,.35)+hop(t,a_+.55+.07*i,.36,.35); look=((.3,1.),(0,1.),(-.3,1.))[i] if not(cd<t<go) else ((.6,.3),(-.5,.5),(-.7,.2))[i]
        if i==0 and t>nxt-.05:
            P=[(-2.55,-6.2,1.75),(-2.2,-4.3,1.2),(-1.3,-1.75,2.45),(-.55,-1.30,2.45)]; T_=[nxt-.02+.40*j for j in range(4)]; j=max(0,min(2,int((t-T_[0])/.40))); u=max(0.,min(1.,(t-T_[j])/.40)); p=tuple(np.array(P[j])*(1-u)+np.array(P[j+1])*u); up=4*u*(1-u)*(.9,1.1,.5)[j] if t<T_[3] else hop(t,big+.02,.4,.6)+hop(t,big+.9,.4,.45); tn=math.pi*(1-tr2); look=(0,.9) if t<big else (.1,.5)
        f.pose(t,p,look,1. if not(cd<t<go) else .1,up,[x+.3*i for x in bk],turn=tn,on=hall)
    show(bkt,hall)
    for o,p,v,w in pop_:
        u=t-a_-.06; h=max(0.,(2.6+2.4*v)*u-7.5*u*u) if 0<u<1. else 0.; o.location=(p[0]+w*.35*(h>0)*u,p[1],p[2]+h*.55); show(o,hall)
    anchor("scb",(0,-.1,2.7)); anchor("mou",(0,-.1,MZ)); anchor("spk",(0,1.0,7.55)); anchor("mint",tuple(fr[0].at)); anchor("scr",(2.3,-.1,5.9))
    # the close-up
    on=m1 or m2; show(plate_,on); show(dark2,m1); show(wal2,m2); jj=[c for c in CC]; E=[(-.95,1.9),(.95,1.9)]
    for i,(e,p_) in enumerate(eyes2):
        ok=m2 and cl(t)<.5; lx=.16*math.sin(1.9*(t-H2)+.4); x,z=X2+E[i][0],E[i][1]; e.location=(x,.62,z); p_.location=(x+lx,.20,z-.05+.05*math.sin(3*t)); show(e,ok); show(p_,ok)
    C=[c for c in CC if abs(c[0])<5 and abs(c[1])<9 and not(abs(c[1]-1.9)<.1 and abs(c[0])<1.)]
    for i,o in enumerate(notes):
        q=(t-H2+.5-((i*.618)%1)*1.2)/1.2; n_=int(q) if q>0 else 0; c_=q%1 if q>0 else -1; ok=m2 and c_>0; show(o,ok)
        if ok: h=C[(i*17+n_*29)%len(C)]; s_=.16+.52*c_; move(o,tube(circ(s_,28),.075*(1-c_)**.7+.004,8,True)[0]); o.location=(X2+h[0],.35-4.2*c_,h[1])
    # ---- the camera
    el,yw=rad(10),0.
    if hall:
        if t<ZA+.34:
            z_=max(0.,min(1.,(t-ZA)/.32))**2.2; w=9.6*(1-.02*t)*(.05)**z_; c=np.array([.9*z_*1.,0,2.85+(4.0-2.85)*min(1,z_*3)]); el=rad(10*(1-.6*z_))
        elif t<a_-.02: k=sm(t,M2,.45); w=10.4-.9*k-.15*sm(t,cd,2.); c=np.array([0,0,2.85])
        elif t<H2:
            k=sm(t,a_-.02,.4); k2=sm(t,hid-.15,.75)*(1-sm(t,voi-.45,.6)); k3=sm(t,voi-.3,.6); w=9.5-.9*k+.3*k2-.9*k3; c=np.array([.25*k2,lerp(0,-.6,k2),2.85+1.15*k+.35*k3-.35*k2]); yw=-rad(50)*k2; el=rad(10+10*k2)
        elif t<nxt-.1: w=9.6-.2*sm(t,M3,1.5); c=np.array([0,0,2.85])
        else: k=sm(t,nxt+.25,1.0); k2=sm(t,big-.05,.5); w=9.4-2.3*k-.5*k2; c=np.array([-.45*k,0,2.85+.85*k])
    else:
        el=0.
        if m1: u=t-M1; w=7.4+8.5*math.exp(-u/.13)*1.-.35*u; c=np.array([X2+.25*u,0,.25*math.sin(u)]); yw=.10*math.sin(1.1*u+.2)
        else: u=t-H2; w=7.3-.3*u; c=np.array([X2+.1*u,0,.55]); yw=-.16+.10*u
    camera(tuple(c+28*np.array([math.sin(yw)*math.cos(el),-math.cos(yw)*math.cos(el),math.sin(el)])),tuple(c),w)
if __name__=="__main__": build(); run(pose)
