"""The endless chocolate bar: 4 x 6 squares, a cut from (0,3) to (4,4), two pieces swapped, one square left over, and the bar a quarter of a square shorter."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
K=1.24; W=lambda x,y,z=0.:np.array([(x-2)*K,(y-3)*K-.55,z+.03]); LN=[((0,3),(4,4)),((1,3.25),(1,6)),((0,5),(1,5))]
def cell(name,x,y,m,cuts=(),h=1.):
    """one square of the bar with its sloped edges, cut by lines ((x0,y0),(x1,y1)) keeping the left side"""
    bm=bmesh.new(); L=[(.012,0.),(.012,.25),(.15,.50)]; V=[[bm.verts.new((a,b,z)) for a,b in((i,i),(1-i,i),(1-i,h-i),(i,h-i))] for i,z in L] if h>.32 else [[bm.verts.new((a,b,z)) for a,b in((.012,.012),(.988,.012),(.988,h-.012),(.012,h-.012))] for z in(0.,.25)]
    bm.faces.new(V[0][::-1]); bm.faces.new(V[-1]); [bm.faces.new((V[k][i],V[k][(i+1)%4],V[k+1][(i+1)%4],V[k+1][i])) for k in range(len(V)-1) for i in range(4)]; bmesh.ops.bevel(bm,geom=[e for e in bm.edges if e.verts[0].co.z>.1 or e.verts[1].co.z>.1],offset=.030,segments=2,profile=.6,affect="EDGES")
    for (x0,y0),(x1,y1) in cuts:
        n=Vector((y1-y0,-(x1-x0),0)).normalized(); r=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],dist=1e-6,plane_co=(x0-x,y0-y,0),plane_no=n,clear_outer=True,clear_inner=False); e=[g for g in r["geom_cut"] if isinstance(g,bmesh.types.BMEdge)]; e and bmesh.ops.triangle_fill(bm,use_beauty=True,use_dissolve=False,edges=e)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); d=bpy.data.meshes.new(name); bm.to_mesh(d); n=len(bm.faces); bm.free()
    if not n: return None
    d.materials.append(m); d.polygons.foreach_set("use_smooth",np.full(len(d.polygons),True)); d.shade_auto_smooth(use_auto_smooth=True,angle=math.radians(35)) if hasattr(d,"shade_auto_smooth") else None; q=np.zeros(len(d.vertices)*3,np.float32); d.vertices.foreach_get("co",q); q=q.reshape(-1,3); q[:,0]+=x; q[:,1]+=y; q[:,:2]*=K; o=put(bpy.data.objects.new(name,d)); move(o,q); return o
def build():
    global fr,key,fill,P,kn,ln,strip,edge,bars,bits
    room(wall=11.2); key,fill=lights(3000,820,size=5); board(9.8,12.4); box("mat",(0,-.3,.0),(7.9,10.6,.04),mat("mint","#A9DDD2",.95,sheen=.15),.012); ch=mat("choc","#6B3518",.30,spec=.5,coat=.35); li=LN[0]; rl=(li[1],li[0])
    low=[cell("lo",i,j,ch) for i in range(4) for j in range(3)]+[cell("lo3",i,3,ch,[rl]) for i in range(4)]
    u1=[cell("u1",0,3,ch,[li]),cell("u1",0,4,ch)]; fre=[cell("fr",0,5,ch)]; u2=[cell("u2",i,3,ch,[li]) for i in(1,2,3)]+[cell("u2",i,j,ch) for i in(1,2,3) for j in(4,5)]
    P={k:group("G"+k,[o for o in v if o]) for k,v in dict(low=low,u1=u1,free=fre,u2=u2).items()}
    bars=[[[cell("b",i,j,ch,h=q) for i in range(4)] for q in(1.,.75,.5,.25)] for j in range(6)]; bits=[cell("bit",0,0,ch) for _ in range(24)]
    [setattr(o,"location",tuple(W(0,0))) for r_ in bars for q_ in r_ for o in q_]
    for b in bits: q=np.zeros(len(b.data.vertices)*3,np.float32); b.data.vertices.foreach_get("co",q); q=q.reshape(-1,3); q[:,:2]-=K/2; move(b,q)
    kn=Knife(2.5,.42); g=mat("glow","#FFE14A",emit=8.); ln=[mesh(f"l{i}",*tube([(0,0,0),(1,0,0)],.04,8),g) for i in range(3)]; gl=mat("gold","#FFC93C",.4,alpha=.72,emit=.9); strip=[box("st",(0,0,0),(K-.05,K/4-.03,.46),gl,.03) for _ in range(4)]; edge=mesh("edge",*tube([W(-.35,6,.5),W(4.35,6,.5)],.05,8),mat("red","#FF4B3E",emit=3.))
    fr=[Friend("yellow",-2.7,7.6,.35,1.2),Friend("pink",2.7,7.6,.35,1.2,lean=-.28)]
def pose(t):
    cut,swap,free,same,where,edg,shorter,quarter,across,fourq,yours,forever,no,after,gone=[Q(k) for k in("cut","swap","free","same","where","edge","shorter","quarter","across","fourq","yours","forever","no","after","gone")]; end=Q("total",36.)
    T=[(cut+.28,.52),(cut+.92,.26),(cut+1.26,.14)]; END=forever+.55; bar=t<END
    # the four parts: gap after the cut, lift, swap, back down
    g=sm(t,cut+1.15,.25)*.0; a=sm(t,swap-.08,.62); f0=sm(t,cut+1.36,.35); d=sm(t,swap-.30,.25)*(1-sm(t,swap+.62,.30))
    O=W(0,0); P["low"].location=tuple(O); P["u2"].location=tuple(O+[-1*K*a,-.25*K*a,1.05*d*math.sin(math.pi*min(1,.5+a/2))]); P["u1"].location=tuple(O+[3*K*a,.75*K*a,1.75*d])
    # the free square first sits on top of the left column, then hops to the yellow friend and later comes back next to the bar
    c0=W(.5,5.5); c1=c0+np.array([3*K*a,.75*K*a,1.75*d]); u=sm(t,free+.05,.75); HOLD=np.array([-2.55,5.35,1.15]); p=c1*(1-u)+HOLD*u; p[2]+=1.6*math.sin(math.pi*u); v=sm(t,fourq+.35,.7); SIDE=W(4.0,6.95,.0)+np.array([.62,-.1,.2]); w=0; q=p; P["free"].location=tuple(O+q-c0+np.array([0,0,.05*math.sin(t*4)*u])); gb=sm(t,END-.05,.2)
    pre=t<swap-.27; [show(o,not pre and (bar if k!="free" else t<END)) for k in P for o in P[k].children]
    dq=[W(x,y,.52) for x,y in((0,3),(4,4),(1,3.25),(1,6),(0,5),(1,5))]
    for i,(ti,du) in enumerate(T):
        k=sm(t,ti,du); on=.01<k and t<swap+.05; show(ln[i],on); A_,B_2=dq[2*i],dq[2*i+1]
        if on: move(ln[i],tube([A_,A_+(B_2-A_)*max(k,.02)],.035,8)[0])
    if T[0][0]-.35<t<T[2][0]+.55:
        X=[(T[0][0],dq[0]),(T[0][0]+T[0][1],dq[1]),(T[1][0],dq[2]),(T[1][0]+T[1][1],dq[3]),(T[2][0],dq[4]),(T[2][0]+T[2][1],dq[5])]
        if t<X[0][0]: p=X[0][1]+np.array([-5,-3,4.])*(1-sm(t,X[0][0]-.35,.35)); k=0
        elif t>X[-1][0]: p=X[-1][1]+np.array([5.,-3,5.])*sm(t,X[-1][0]+.05,.45); k=5
        else: k=max(i for i in range(6) if X[i][0]<=t); k=min(k,4); u_=sm(t,X[k][0],X[k+1][0]-X[k][0]); p=X[k][1]*(1-u_)+X[k+1][1]*u_+np.array([0,0,.9*math.sin(math.pi*u_)*(k%2)])
        an=(math.atan2(1,4),math.pi/2,0.)[min(2,k//2)]; an2=(math.atan2(1,4),math.pi/2,0.)[min(2,(k+1)//2)]; un=sm(t,X[k][0],max(.01,X[min(k+1,5)][0]-X[k][0])) if k<5 else 0; an=an+(an2-an)*un; M=Matrix.Rotation(an,3,"Z")@Matrix.Rotation(.35,3,"Y"); off=M@Vector((2.45,0,.18)); kn.pose(tuple(Vector(p)-off+Vector((0,0,-.45))),M.to_euler(),True)
    else: kn.pose((0,0,-60),on=False)
    # the edge of the old bar and the missing quarter
    on=edg-.05<t<END; show(edge,on); k=sm(t,edg-.05,.35)
    if on: a0,b0=W(-.35,6,.5),W(4.35,6,.5); move(edge,tube([a0,a0+(b0-a0)*max(k,.02)],.045,8)[0])
    for i,o in enumerate(strip):
        k=sm(t,quarter+.05+.07*i,.25) if i==0 else sm(t,across+.15+.16*i,.25); v=sm(t,fourq+.10*i,.75); a0=W(i+.5,5.875,.25); b0=W(4.0,5.0,.25)+np.array([.0,0,0]); b0=np.array([.12,5.35-1.5*K/4+i*K/4,1.05+.05*math.sin(t*4)]); p=a0*(1-v)+b0*v; p[2]+=1.2*math.sin(math.pi*v); o.location=tuple(p); o.scale=(max(k,.02),)*3; show(o,k>.02 and t<END)
    # after 24 times
    n24=max(0.,min(24.,24*sm(t,after-.05,max(1.2,gone+.45-after)))) if t>END else 0; full=6-math.floor(n24)/4
    for j in range(6):
        h=max(0,min(1,full-j)); idx=None if h<.2 else min(3,round((1-h)*4))
        for qi in range(4): [show(o,(qi==0) if pre else (not bar) and qi==idx) for o in bars[j][qi]]
    for i,b in enumerate(bits):
        s0=None; on=False
        if t>END and n24>=i+.0 and i<24:
            tm=after-.05+max(1.2,gone+.45-after)*isin((i)/24); u=max(0,min(1,(t-tm)/.55)); on=0<u<1; y=6-i/4-.3; a0=W(.5+(i%4),y,.4); b0=np.array([(-2.55,2.55)[i%2],6.55,.45]); p=a0*(1-u)+b0*u; p[2]+=2.2*math.sin(math.pi*u); b.location=tuple(p); b.rotation_euler=(u*3,u*2.*(-1)**i,0); b.scale=(1-.55*u,)*3
        show(b,on)
    b_=(1.5,3.9,6.8,10.1,13.7,17.4,20.8,24.6,28.1,31.7); eat=lambda i:.10*abs(math.sin(t*17+i)) if after<t<gone+.9 else 0; tg=(0,-.5,.3)
    if free<t<where: tg=tuple(q)
    if edg<t<forever: tg=(1.,W(0,6)[1],.3)
    jy=lambda i:(hop(t,free+.75,.42,.55) if i==0 else 0)+hop(t,yours+.1+.1*i,.42,.5)+hop(t,gone+.5+.1*i,.42,.6)
    for i,f in enumerate(fr): f.at=np.array([*f.p]); f.pose(t,None,f.see(tg),(1.-.7*sm(t,where,.3)*(1-sm(t,shorter,.3)) if not (gone+.9<t) else 1.),jy(i)+eat(i),[b+.4*i for b in b_],turn=(.22,-.22)[i])
    z=sm(t,edg-.15,1.)*(1-sm(t,forever-.1,.8)); camera((.3*math.sin(t*.25),-13.4+1.6*z,20.6-1.*z),(0,lerp(.35,2.05,z),-.1),lerp(9.3-.25*sm(t,0,4),7.4,z))
    anchor("free",(HOLD[0],HOLD[1],HOLD[2]+.6)); anchor("gap",tuple(W(.5,5.875,.6))); [anchor(f"g{i}",tuple(W(i+.5,5.875,.6))) for i in range(4)]; anchor("sq",(.12,5.35,1.5)); anchor("edge",tuple(W(4.3,6,.5)))
def isin(v):
    """inverse of the smooth step"""
    a,b=0.,1.
    for _ in range(30): m=(a+b)/2; a,b=(m,b) if m*m*(3-2*m)<v else (a,m)
    return (a+b)/2
if __name__=="__main__": build(); run(pose)
