"""A bagel cut into two linked rings with one cut that turns once on its way around; with half a turn it stays one piece. Ring angle a, tube angle p (0 outside, 90 degrees up)."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
R,r=2.0,.95; A0=-math.pi/2
def pt(a,p,q=r): c=R+q*np.cos(p); return np.stack([c*np.cos(a),c*np.sin(a),q*np.sin(p)],-1)
def nrm(a,p0): return np.stack([-np.sin(p0)*np.cos(a),-np.sin(p0)*np.sin(a),np.cos(p0)],-1)      # direction across the cut
def strand(name,a,p0,mats,NP=26,NS=8):
    """half of the tube along ring angles a, cut line at tube angle p0(a): crust and the flat cut face; returns object, vertices, cut normals per vertex"""
    n=len(a); ph=p0[:,None]+np.linspace(0,math.pi,NP+1)[None]; V1=pt(a[:,None]*np.ones_like(ph),ph); s=np.linspace(r,-r,NS+1)[None]; V2=pt(a[:,None]*np.ones((1,NS+1)),p0[:,None]*np.ones((1,NS+1)),s); V=np.concatenate([V1.reshape(-1,3),V2.reshape(-1,3)]); F=[];UV=[];MI=[]; o=n*(NP+1)
    for i in range(n-1):
        for j in range(NP): F.append((i*(NP+1)+j,(i+1)*(NP+1)+j,(i+1)*(NP+1)+j+1,i*(NP+1)+j+1)); UV+=[(a[x]/math.pi,ph[x,y]/math.tau) for x,y in((i,j),(i+1,j),(i+1,j+1),(i,j+1))]; MI.append(0)
        for j in range(NS): F.append((o+i*(NS+1)+j,o+i*(NS+1)+j+1,o+(i+1)*(NS+1)+j+1,o+(i+1)*(NS+1)+j)); UV+=[(a[x]*R*.45,s[0,y]*.45) for x,y in((i,j),(i,j+1),(i+1,j+1),(i+1,j))]; MI.append(1)
    M=nrm(a,p0); return mesh(name,V,F,mats,UV,MI),V,np.concatenate([np.repeat(M,NP+1,0),np.repeat(M,NS+1,0)])
def seeds(name,sel,m):
    """sesame: little ellipsoids on the upper crust"""
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1); X=np.array([v.co[:] for v in bm.verts]); T=[[v.index for v in f.verts] for f in bm.faces]; bm.free(); V=[];F=[]
    for a,p,w in sel:
        c=pt(np.array(a),np.array(p),r+.015); n=np.array([math.cos(p)*math.cos(a),math.cos(p)*math.sin(a),math.sin(p)]); u=np.array([-math.sin(a),math.cos(a),0]); v=np.cross(n,u); d=math.cos(w)*u+math.sin(w)*v; e_=np.cross(n,d); o=len(V)*len(X); V.append(c+X[:,:1]*d*.085+X[:,1:2]*e_*.048+X[:,2:]*n*.030); F+=[[o+k for k in f] for f in T]
    return mesh(name,np.concatenate(V),F,m)
def build():
    global whole,HA,HB,half,HV,HN,G,G2,kn,ln,fr,key,fill,sA,sB,sW,bead,ln2
    room(wall=9.6); key,fill=lights(2700,700,size=5); board(9.8,8.6); prism("bd",[(x*3.3,y*2.3) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))],0,.14,mat("walb",rough=.45,tex="walnut",rep=(.5,1.),coat=.2),None,.18,.06)
    cr=mat("bagel",rough=.38,tex="bagel",spec=.45,coat=.12); cb=mat("crumb","#FFF0C8",rough=.9,tex="bread",rep=(1.,1.),spec=.15,emit=.10); sd=mat("seed","#F6E6BE",.6); g=mat("glow","#FFE14A",emit=8.); N=145; a=np.linspace(0,math.tau,N)
    rg=np.random.default_rng(4); S=[(x,y,z) for x,y,z in zip(rg.random(190)*math.tau,math.pi/2+(rg.random(190)-.5)*2.3,rg.random(190)*3.2)]; frm=lambda x,y,k:(y-x*k)%math.tau
    W=ring("whole",R,r,cr,N-1,48); d=W.data; uv=d.uv_layers.new()
    for p in d.polygons:      # same crust as the halves
        c=[d.vertices[d.loops[i].vertex_index].co for i in p.loop_indices]; u=[math.atan2(v.y,v.x)%math.tau for v in c]; w=[math.atan2(v.z,math.hypot(v.x,v.y)-R)%math.tau for v in c]; u=[x+math.tau if max(u)-x>math.pi else x for x in u]; w=[x+math.tau if max(w)-x>math.pi else x for x in w]
        for i,x,y in zip(p.loop_indices,u,w): uv.data[i].uv=(x/math.pi,y/math.tau)
    whole=W; sW=seeds("sw",S,sd); HA,_,_=strand("A",a,a,[cr,cb]); HB,_,_=strand("B",a,a+math.pi,[cr,cb]); far=lambda q:min(q%math.pi,math.pi-q%math.pi)>.09; sA=seeds("sa",[s for s in S if frm(s[0],s[1],1)<math.pi and far(frm(s[0],s[1],1))],sd); sB=seeds("sb",[s for s in S if frm(s[0],s[1],1)>math.pi and far(frm(s[0],s[1],1))],sd)
    b=np.linspace(A0,A0+2*math.tau,2*N-1); half,HV,HN=strand("H",b,(b-A0)/2+math.pi/2,[cr,cb],22,6); GA=group("GA",[HA,sA]); G=group("G",[whole,sW,HB,sB]); GA.parent=G; G["A"]=1; G2=group("G2",[half]); build.GA=GA
    kn=Knife(2.95,.42); kn.g.scale=(.8,)*3; kn.g.parent=G; ln=[mesh(f"l{i}",*tube(pt(np.linspace(0,1,120),np.zeros(120)),.032,8),g) for i in range(2)]; [setattr(o,"parent",G) for o in ln]; ln2=mesh("l3",*tube(pt(np.linspace(0,1,160),np.zeros(160)),.032,8),g); ln2.parent=G2; bead=ball("bead",(0,0,0),.30,mat("bead","#F2545B",.2,coat=.8,emit=.4),32); bead.parent=G2
    fr=[Friend("yellow",-2.9,5.9,.35,1.2),Friend("pink",2.9,5.9,.35,1.2,lean=-.28)]
def pose(t):
    yes,push,around,keep,one,trip,pull,two,same,neither,hold,links,halfway,stays,twice=[Q(k) for k in("yes","push","around","keep","one","trip","pull","two","same","neither","hold","links","halfway","stays","twice")]; end=Q("total",36.); GA=build.GA
    K0=around-.10; KD=max(2.,pull-K0-.45); u=max(0.,min(1.,(t-K0)/KD)); u=u*u*(3-2*u)*.35+u*.65; ak=A0+math.tau*u; cutd=t>=K0+KD+.05
    pl=sm(t,pull-.02,1.25); g=-math.pi/2*pl; tug=(.42*abs(math.sin(math.pi*min(1,max(0,(t-neither)/.55))))+.42*abs(math.sin(math.pi*min(1,max(0,(t-neither-.75)/.55))))); sh=1.60*pl+tug; GA.location=(0,-sh,0); GA.rotation_euler=(0,g,0)
    gone=sm(t,halfway-.15,.55); rise=sm(t,push-.75,.8); z=1.09+1.45*rise+.05*math.sin(t*1.7)*rise+8*gone*gone; sp=.12*math.sin(t*.6)*rise+pl*.92+.35*sm(t,two,6.); E_=Euler((.18*rise+.12*pl,.0,sp)); mid=Matrix.Rotation(sp,3,'Z')@Vector((0,-(1.6*pl)/2,0)); mid=E_.to_matrix()@Vector((0,-(1.6*pl)/2,0)); G.location=(-mid.x,-.2+.25*pl-mid.y,z+.30*pl-mid.z); G.rotation_euler=E_
    first=t<halfway+.5; [show(o,first and not cutd) for o in(whole,sW)]; [show(o,first and cutd) for o in(HA,sA,HB,sB)]
    for i,o in enumerate(ln):
        on=u>.002 and pl<.02 and first; show(o,on)
        if on: q=np.linspace(A0,max(ak,A0+.02),120); move(o,tube(pt(q,q+i*math.pi,r+.012),.032,8)[0])
    # knife: handle side of the blade at tube angle ak+180 degrees, edge leading
    ink=sm(t,push-.45,.5); out=sm(t,K0+KD,.4)
    if ink>0 and out<1:
        er=Vector((math.cos(ak),math.sin(ak),0)); et=Vector((-math.sin(ak),math.cos(ak),0)); p=ak+math.pi; d=er*math.cos(p)+Vector((0,0,math.sin(p))); X=-d; Z_=-et; Y=Z_.cross(X); M=Matrix((X,Y,Z_)).transposed(); c=er*R+d*(r+.10+3.6*(1-ink)+4.5*out)+et*.0; kn.pose(tuple(c),M.to_euler(),True)
    else: kn.pose((0,0,-60),on=False)
    # second bagel: half a turn of the blade
    in2=sm(t,halfway+.25,.55); k0=halfway+.95; kd=max(.6,stays-k0-.05); w=sm(t,k0,kd); op=.40*sm(t,stays+.10,.9); on2=t>halfway+.2; show(half,on2)
    if on2:
        move(half,HV+HN*op); G2.location=(0,-.2,2.55+7*(1-in2)**2+.05*math.sin(t*1.7)); G2.rotation_euler=(.30,0,.25*sm(t,stays,5.)); q=np.linspace(A0,A0+2*math.tau*max(w,.005),160); show(ln2,.01<w and op<.02); move(ln2,tube(pt(q,(q-A0)/2+math.pi/2,r+.012),.032,8)[0])
        v=max(0,min(1,(t-stays-.9)/max(1.,end-.35-stays-.9))); q=A0+2*math.tau*v; p0=(q-A0)/2+math.pi/2; pm=p0+math.pi/2; c=pt(np.array(q),np.array(pm),r+.20)+nrm(np.array(q),np.array(p0))*op; bead.location=tuple(c); show(bead,0<v<1)
    else: show(ln2,False); show(bead,False)
    anchor("bead",tuple((G2.matrix_world@bead.location) if on2 else (0,0,0)))
    b_=(1.5,3.9,6.8,10.1,13.7,17.4,20.8,24.6,28.1,31.7,34.9); tg=(0,-.2,2.2)
    if K0<t<K0+KD: tg=tuple(G.matrix_world@Vector((R*1.4*math.cos(ak),R*1.4*math.sin(ak),0)))
    jy=lambda i:hop(t,pull+.95+.12*i,.42,.55)+hop(t,links+.2+.12*i,.42,.5)+hop(t,twice+.3+.1*i,.42,.5)
    for i,f in enumerate(fr): f.at=np.array([*f.p]); f.pose(t,None,f.see(tg),1.,jy(i),[b+.4*i for b in b_],turn=(.22,-.22)[i])
    el=math.radians(35); Rr=21.; T=np.array([0,.2,1.75]); camera(tuple(T+Rr*np.array([.02*math.sin(t*.3),-math.cos(el),math.sin(el)])),tuple(T),7.9-.45*sm(t,0,4.)+1.05*pl*(1-gone))
    anchor("cen",(0,-.2,2.5)); anchor("lap",(max(0.,min(1.,(t-stays-.9)/max(1.,end-.35-stays-.9))),0,0))
if __name__=="__main__": build(); run(pose)
