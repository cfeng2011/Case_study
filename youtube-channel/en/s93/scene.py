"""A donut, three straight cuts: six pieces, nine pieces, and thirteen with tilted cuts that cross in one point inside the dough."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
R,r=2.05,1.23; nrm=lambda L:[(np.array(n,float)/np.linalg.norm(n),d*R/np.linalg.norm(n)) for n,d in L]
P13=nrm([((-.0661,-.7078,.7033),-.1095),((.1534,-.9842,.0880),-.3724),((-.1215,-.6230,-.7727),-.0217)])      # found by donut.cpp: 13 pieces, the smallest as big as possible
P6=[(np.array((math.cos(a),math.sin(a),0.)),0.) for a in(.2,.2+math.pi/3,.2+2*math.pi/3)]; P9=[(np.array((math.cos(a),math.sin(a),0.)),.70) for a in(math.pi/2,math.pi/2+2*math.pi/3,math.pi/2+4*math.pi/3)]
PP=np.linalg.solve(np.array([n for n,_ in P13]),np.array([d for _,d in P13])); COL=("#FF5A5F","#FFD23F","#4FA8FF"); SC=.70; Z0=r+.06
SPP0={}
def cut(o,PL,cap,arcs=None):
    out=[]
    for k in range(8):
        pl=[((n*d).tolist(),tuple(n*(1 if k>>i&1 else -1))) for i,(n,d) in enumerate(PL)]
        for side in((None,) if arcs is None or k in arcs else ((1,0,0),(-1,0,0))):      # left and right cut faces one by one: a fill over both can glue two pieces
            h=halve(o,pl+([((0,0,0),side)] if side else []),"p%d"%k,cap,uvs=.35)
            if len(h.data.vertices): out+=[(v,p,k) for v,p in parts(h) if v>1e-4]
            else: bpy.data.objects.remove(h,do_unlink=True)
    return sorted(out,key=lambda q:-q[0])
def build():
    global dn,A6,A9,A13,kn,gl,pt,fr,key,fill,LAY,gh
    room(wall=10.4); key,fill=lights(3000,820,size=5); board(10.4,12.6); box("paper",(0,-.75,.012),(8.9,10.6,.024),mat("pap","#F3EBDC",.85),.01)
    o,sp=donut(R,r); cap=mat("crumb",rough=.9,tex="sponge",spec=.2); sm_=[mat("s%d"%i,c,.35,coat=.4) for i,c in enumerate(("#FFFFFF","#FFD23F","#4FA8FF","#4FD1B5","#8C5BE8"))]
    def spr(name,L): V,F,mi=[],[],[]; [(F.extend([tuple(a+len(V) for a in f) for f in F_]),mi.extend([c]*len(F_)),V.extend(map(tuple,W_))) for W_,F_,c,_ in L]; return mesh(name,np.array(V),F,sm_,mi=mi) if V else None
    def sets(PL,arcs=None,want=0):
        L=cut(o,PL,cap,arcs); assert len(L)==want,(len(L),want,[round(v,3) for v,_,_ in L]); left=list(sp); R_=[]
        from mathutils.bvhtree import BVHTree
        for v,p,k in L:
            V=np.array([w.co for w in p.data.vertices]); c=(V.min(0)+V.max(0))/2; mine=[]
            for q in left:
                n_=q[3]/1.; ok=all(((n@q[3])-d)*(1 if k>>i&1 else -1)<-.07 for i,(n,d) in enumerate(PL)) and np.linalg.norm(V-q[3],axis=1).min()<.16
                if ok: mine.append(q)
            s_=spr("sp",mine); s_ is not None and setattr(s_,"parent",p); R_.append((v,p,k,c,V,s_))
        return R_
    sa=spr("spr",sp); dn=group("whole",[o,sa]); A6=sets(P6,None,6); A9=sets(P9,None,9)
    top=lambda p:sum(((n@np.array(p))-d<0)*(1<<i) for i,(n,d) in enumerate(P13)); A13=sets(P13,(top((0,R,0)),top((0,-R,0))),13); T=sum(a[0] for a in A13); A13[:2]=sorted(A13[:2],key=lambda a:-a[3][1]); print("13 pieces, percent:",[round(100*a[0]/T,2) for a in A13])
    kn=Knife(7.8,.8); gl=[]
    for (n,d),c in zip(P13,COL):      # the cut faces themselves: two per cut, left and right
        V,F=[],[]
        for side in((1,0,0),(-1,0,0)):
            h=halve(o,[((n*d).tolist(),tuple(n)),((0,0,0),side)],"sec",cap); M_=len(h.data.materials)-1; W_=np.array([w.co for w in h.data.vertices]); k0=len(V); V+=W_.tolist(); F+=[tuple(k0+i for i in f.vertices) for f in h.data.polygons if f.material_index==M_ and abs(np.array(f.normal)@n)>.99]; bpy.data.objects.remove(h,do_unlink=True)
        gl.append(mesh("sec",np.array(V),F,mat("sec"+c,c,.5,emit=.55,alpha=.86),smooth=False))
    gh=bpy.data.objects.new("ghost",o.data.copy()); put(gh); gh.data.materials.clear(); gh.data.materials.append(mat("ghost","#FF9CC4",.25,alpha=.20,spec=.8,emit=.05))
    pt=ball("pt",(0,0,0),.15,mat("pt","#FFFFFF",emit=14.),24); fr=[Friend("yellow",-3.1,6.0,.2,1.05,lean=-.28),Friend("mint",0,6.5,.2,1.05),Friend("purple",3.1,6.0,.2,1.05)]
    # the line-up: two big arcs, seven medium pieces, four crumbs
    LAY=[]; rows=[[(0,3.35)],[(0,1.15)],[(-3.0+2.0*i,-.75) for i in range(4)],[(-2.1+2.1*i,-2.25) for i in range(3)],[(-1.8+1.2*i,-3.55) for i in range(4)]]; pos=[p for q in rows for p in q]
    for (v,p,k,c,V,s_),(x,y) in zip(A13,pos): LAY.append(np.array([x-c[0]*SC,y-c[1]*SC,.03-V[:,2].min()*SC]))
def put_(L,f): [setattr(a[1],"location",tuple(f(i,a)[0])) or setattr(a[1],"scale",(f(i,a)[1],)*3) for i,a in enumerate(L)]
def vis(L,on):
    for a in L: show(a[1],on); a[5] is not None and show(a[5],on)
def knife(n,d,C,q):
    """the blade in the cutting plane, q from 0 (above) to 1 (below)"""
    u=np.array([1,0,0])-n*n[0]; u/=np.linalg.norm(u); w=np.cross(n,u); w=w if w[2]>0 else -w; c0=n*d; e=lerp(3.3,-2.6,q); p=C+c0+w*e-u*4.4; M=Matrix((u,np.cross(w,u),w)).transposed(); kn.pose(tuple(p),M.to_euler(),True)
def pose(t):
    most,three,six,nine,no,th,trick,tilt,cross,fourth,most4=[Q(k) for k in("most","three","six","nine","no","thirteen","trick","tilt","cross","fourth","most4")]
    lift=sm(t,trick-.35,.6); C=np.array([0,-.35-.35*lift,Z0+.9*lift]); st=0 if t<six else 6 if t<nine else 9 if t<no+.05 else 0 if t<th-.05 else 13; k1=[tilt+.02+.50*i for i in range(3)]
    ghost=cross+.55<t<fourth-.05; cy=bpy.context.scene.cycles; SPP0.setdefault(0,cy.samples); cy.samples=14 if ghost else SPP0[0]
    if t>=fourth-.05: st=0
    for q in dn.children: show(q,st==0)
    dn.location=tuple(C+np.array([0,0,drop(t,-.05,2.6,.40)])); dn.rotation_euler=(0,0,-.55*(1-sm(t,0,six-.4)))
    for L,n in((A6,6),(A9,9),(A13,13)): vis(L,st==n)
    x6=.16*pop_(t,six)*(1-sm(t,nine-.15,.15)); x9=.17*pop_(t,nine)*(1-sm(t,no-.12,.15)); put_(A6,lambda i,a:(C+a[3]*x6*[1,1,.2],1.)); put_(A9,lambda i,a:(C+a[3]*x9*[1,1,.2],1.))
    if st==13:
        ex=0.; g=[.045*sm(t,k+.30,.12) for k in k1]; back=sm(t,trick-.45,.62)
        def f(i,a):
            s=sm(t,th+.02+.035*i,.55); u=s*(1-back); hop_=1.3*math.sin(math.pi*s)*(s<1)*(1-back)+1.2*math.sin(math.pi*back)*(0<back<1); p0=C+(a[3]-PP)*ex*1.0+sum(np.asarray(P13[j][0])*g[j]*(-1 if a[2]>>j&1 else 1) for j in range(3)); return p0*(1-u)+LAY[i]*u+np.array([0,0,hop_]),1-(1-SC)*u
        put_(A13,f); g1=ghost; vis(A13,not g1)
    [show(o,bool(ghost)) for o in gl+[pt,gh]]; [setattr(o,"location",tuple(C)) for o in gl+[gh]]; pt.location=tuple(C+PP); q=pop_(t,cross+.95); pt.scale=(max(.01,q)*(1+.16*math.sin(t*9)),)*3
    on=False
    for k,(n,d) in zip(k1,P13):
        q=(t-k)/.46
        if 0<=q<1: knife(n,d,C,q*q*(3-2*q)); on=True
    q=(t-most4-.15)/.5
    if 0<=q<1.6: a=.9; h=2.4*(1-min(1,q))**1.5; kn.pose((-4.3*math.cos(a),C[1]-4.3*math.sin(a),C[2]+r+.10+h),(0,0,a),True); on=True
    for i in range(3):      # three swings above the donut, no cut yet
        q=(t-three-.05-.40*i)/.40
        if 0<=q<1: a=(0,math.pi/3,-math.pi/3)[i]; kn.pose((-4.3*math.cos(a),-.35-4.3*math.sin(a),2*r+.35+1.3*abs(1-2*q)),(0,0,a),True); on=True
    if not on: kn.pose((0,0,-60),on=False)
    b_=(1.3,3.3,5.4,8.1,11.3,15.2,19.0,21.2)
    for i,f in enumerate(fr): jy=hop(t,.36+.03*i,.40,.42)+hop(t,th+.9+.12*i,.42,.6)+hop(t,most4+.7+.1*i,.42,.6); f.pose(t,None,f.see((0,-.3,1.2)),1. if not no-.1<t<th else .1,jy,[b+.4*i for b in b_],turn=(.15,0,-.15)[i])
    z=sm(t,th-.05,.8)*(1-sm(t,trick-.4,.7)); zz=sm(t,cross+.5,1.2)*(1-sm(t,fourth-.2,.6)); camera((.3*math.sin(t*.25)-1.2*zz,-12.6,20.8),(-.45*zz,lerp(.75,.60,z),0.),lerp(8.3-.3*sm(t,0,4),9.4,z)-1.1*zz)
    for i,a in enumerate(A13): p=(np.array([0,(R*1. if i==0 else -R),r*.95]) if i<2 else np.array([a[3][0],a[3][1],a[4][:,2].max()*.9]))*SC+LAY[i]; anchor("n%d"%(i+1),tuple(p))
    anchor("top",(0,-.3,3.)); anchor("pt",tuple(C+PP))
def pop_(t,t0,d=.32): x=(t-t0)/d; return 0. if x<=0 else 1. if x>=1 else 1-(1-x)**3*math.cos(x*6.)
if __name__=="__main__": build(); run(pose)
