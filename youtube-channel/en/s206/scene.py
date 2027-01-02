"""A perfectly round loaf in slices of the same thickness: every slice has the same amount of crust (Archimedes). Loaf around the x axis, radius R; each crust can be pushed straight out to a ring of the can around the loaf, which keeps its area."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
R=2.0; NP=72; NX=14
def xs(k,n):
    """places along the axis of slice k of n, closer together at the ends of the loaf"""
    a,b=-R+2*R*k/n,-R+2*R*(k+1)/n; u=np.linspace(0,1,NX); u=u**2 if k==0 else 1-(1-u)**2 if k==n-1 else u; return a+(b-a)*u,(a+b)/2
def shell(k,n,m,d=0.):
    """crust points around the slice's own middle; m 0 = on the loaf, 1 = on the can"""
    x,c=xs(k,n); q=np.sqrt(np.maximum(0,R*R-x*x)); q=np.maximum(q*(1-m)+R*m-d,.002); a=np.arange(NP)/NP*math.tau; return np.stack([np.repeat(x-c,NP),(q[:,None]*np.cos(a)).ravel(),(q[:,None]*np.sin(a)).ravel()],1)
class Slices:
    def __init__(s,n):
        s.n=n; F=[(i*NP+j,i*NP+(j+1)%NP,(i+1)*NP+(j+1)%NP,(i+1)*NP+j) for i in range(NX-1) for j in range(NP)]; cr=mat("crust",rough=.55,tex="loaf",spec=.35,bump=.25); cb=mat("crumb","#FFF0C8",rough=.9,tex="bread",rep=(1.,1.),spec=.15,emit=.10); s.sh=[];s.cr=[];s.q=[]
        for k in range(n):
            x,c=xs(k,n); uv=[(j_/NP*2,.5+x[i_]/R*.5) for i in range(NX-1) for j in range(NP) for i_,j_ in((i,j),(i,j+1),(i+1,j+1),(i+1,j))]; o=mesh("sh",shell(k,n,0),F,cr,uv); z=o.modifiers.new("s","SOLIDIFY"); z.thickness=.06; z.offset=-1. if True else 0; s.sh.append(o)
            V=shell(k,n,0,.05); FF=list(F)+[tuple(range(NP))[::-1],tuple((NX-1)*NP+j for j in range(NP))]; uv2=[(V[v][0]*.4+V[v][1]*.3,V[v][2]*.3) for f in F for v in f]+[(V[v][1]*.3,V[v][2]*.3) for f in FF[-2:] for v in f]; b=mesh("cb",V,FF,cb,uv2); bm=bmesh.new(); bm.from_mesh(b.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); bm.to_mesh(b.data); bm.free(); b.data.shade_auto_smooth(use_auto_smooth=True,angle=math.radians(30)) if hasattr(b.data,"shade_auto_smooth") else None; s.cr.append(b); s.q.append(float(np.sqrt(max(0,R*R-min(abs(x[0]),abs(x[-1]))**2))) if x[0]*x[-1]>0 else R)
        s.g=[group("sl",[a,b]) for a,b in zip(s.sh,s.cr)]
    def place(s,k,at,rot=(0,0,0),m=0.,crumb=1.,on=True,z=1.):
        g=s.g[k]; g.location=at; g.rotation_euler=rot; g.scale=(z,z,z); show(s.sh[k],on and z>.01); show(s.cr[k],on and crumb>.02 and z>.01); s.cr[k].scale=(1,max(crumb,.01),max(crumb,.01))
        if on: move(s.sh[k],shell(k,s.n,m))
def build():
    global S5,S10,kn,fr,tomb,loaf
    room(wall=8.6); lights(2600,760,size=5); board(10.6,7.6); S5,S10=Slices(5),Slices(10); n=48; A_=np.arange(97)/96; loaf=mesh("loaf",np.concatenate([np.stack([0*A_-R*math.cos(q),R*math.sin(q)*np.cos(A_*math.tau),R*math.sin(q)*np.sin(A_*math.tau)],1) for q in np.linspace(.001,math.pi-.001,n+1)]),[(i*97+j,i*97+j+1,(i+1)*97+j+1,(i+1)*97+j) for i in range(n) for j in range(96)],mat("crust"),[(A_[j_]*2,.5-math.cos(math.pi*i_/n)*.5) for i in range(n) for j in range(96) for i_,j_ in((i,j),(i,j+1),(i+1,j+1),(i+1,j))]); kn=Knife(4.9,.60)
    fr=[Friend("mint",-3.0,4.9,.2,1.1,lean=-.28),Friend("yellow",0,5.4,.2,1.1),Friend("pink",3.0,4.9,.2,1.1)]
    st=mat("stone","#AEB6C4",.85); n=24; top=[(1.55*math.cos(a),3.15+1.55*math.sin(a)) for a in np.linspace(0,math.pi,n)]; sl=crisp(slab("tomb",[(1.55,.3)]+top+[(-1.55,.3)],.62,st)); sl.location=(0,1.25,0); V=[(x*.93,.93,.40+(z-.40)*.965) for x,z in [(1.55,.45)]+top+[(-1.55,.45)]]; pl=mesh("pl",V,[tuple(range(len(V)))[::-1]],mat("tombt",rough=.85,tex="tomb",emit=.05),[((v[0]+1.55)/3.1,(v[2])/4.75) for v in V[::-1]],smooth=False)
    bs=box("bs",(0,.55,.17),(4.2,2.9,.34),st,.07); gl=glass("can",lathe("cn",[(1.02,0),(1.02,2.04)],mat("x"),64),"#DDF3FF",.35) if False else None; ca=[ring("cr",1.0,.035,mat("brassr","#FFC93C",.3,metal=.6,emit=.25),64,10) for _ in(0,1)]; ca[0].location=(0,-.05,.40); ca[1].location=(0,-.05,2.40)
    body=lathe("cn",[(1.0,0),(1.0,2.0)],mat("canm","#CFEBFF",.08,spec=.8,coat=1.,alpha=.28),72); body.location=(0,-.05,.40); bl=ball("tb",(0,-.05,1.40),.985,mat("tball","#F4EEE2",.35,coat=.4),64); tomb=group("tomb",[sl,pl,bs,body,bl]+ca)
def chop(t,t0,d=.24): u=(t-t0)/d; return 0 if u<-1 or u>1 else 1-abs(u)
def pose(t):
    cut,slices,which,none,all_,same,end_,smallb,flat_,mid_,big_,up_,even,ten,arch,ball_=[Q(k) for k in("cut","slices","which","none","all_","same","end_","smallb","flat_","mid_","big_","up_","even","ten","arch","ball_")]
    fall=drop(t,-.06,2.8,.36); CT=[cut-.05+.27*i for i in range(4)]; sp=[sm(t,CT[i]+.10,.35) for i in range(4)]; gap=.44
    # five slices: cut, rings, two of them in front, gone
    r1=sm(t,none+.30,.45); mo=sm(t,all_-.05,.75); back=sm(t,end_-.45,.45); out5=sm(t,even-.30,.30)
    off=[0.]; [off.append(off[-1]+gap*sp[i]) for i in range(4)]; ce=off[-1]/2; S5on=CT[0]<=t<even+.05; show(loaf,t<CT[0]); loaf.location=(0,0,R+fall)
    for k in range(5):
        x,c=xs(k,5); m=mo*(1-back); q=S5.q[k]; z=lerp(lerp(R,q,sm(t,CT[min(k,3)]+.12,.3)),R,mo*(1-back)); at=np.array([c+off[k]-ce,0,z+fall]); rot=np.array([0.,0.,0.]); w=1.; cb=1-.999*r1*(1-back)
        if k in(0,2): g=sm(t,end_-.10,.55); to=np.array([-1.98 if k==0 else 1.55,.15 if k==0 else -.05,.36]); at=at*(1-g)+to*g; rot=np.array([0,(math.pi/2 if k==0 else -math.pi/2)*g,0]) ; w=1-.14*g
        else: w=1-sm(t,end_-.30,.30)
        w*=1-out5; S5.place(k,tuple(at),tuple(rot),m,cb,S5on and w>.01,w)
        anchor(f"n{k}",(at[0],0,z+lerp(q,R,m)+.42)); 
    anchor("e1",(-1.98,.15,.9)); anchor("e3",(1.55,-.05,.9))
    # ten slices
    i10=sm(t,even-.05,.4); m10=sm(t,ten-.05,.7); o10=sm(t,arch-.28,.28); on=t>even-.05 and t<arch+.02
    for k in range(10): x,c=xs(k,10); q=S10.q[k]; S10.place(k,(c+(k-4.5)*.20*i10,0,lerp(q,R,m10)),(0,0,0),m10,1-.999*sm(t,ten-.20,.25),on,i10*(1-o10)); anchor(f"t{k}",(c+(k-4.5)*.20,0,2*R+.35))
    b=(t-arch+.02)/.45; on=b>0; k=0. if b<=0 else 1. if b>=1 else 1-(1-b)**3*math.cos(b*6.); [show(o,on) for o in tomb.children]; tomb.scale=(max(k,.001)*1.05,)*3; tomb.location=(0,-.3,0)
    # knife: four cuts from left to right
    c=max(range(4),key=lambda i:chop(t,CT[i])); h=max(chop(t,CT[i]) for i in range(4)); on=CT[0]-.24<t<CT[3]+.24
    if on: xk=-R+2*R*(c+1)/5+off[c+1]/2+off[c]/2-ce; kn.pose((xk,-2.9,.12+4.6*(1-h)),(0,0,math.pi/2),True)
    else: kn.pose((0,0,-60),on=False)
    look=(0,0,2.) if not(CT[0]<t<CT[3]) else (xk if on else 0,0,2.)
    jy=lambda i:hop(t,same+.25+.12*i,.42,.55)+hop(t,ball_+.3+.12*i,.42,.5); b_=(1.4,4.1,7.3,10.9,14.2,17.8,21.3,24.4)
    for i,f in enumerate(fr): f.pose(t,None,f.see(look),1. if t>none or t<which else .15,jy(i),[x+.4*i for x in b_],turn=(.18,0,-.18)[i])
    f=sm(t,end_-.45,.6)*(1-sm(t,even-.35,.5)); f2=sm(t,arch-.3,.5); az=math.radians(lerp(lerp(27,4,f),-8+5*math.sin(t*.5),f2)); el=math.radians(lerp(lerp(21,30,f),12,f2)); T=np.array([.10*(1-f),0,lerp(lerp(2.05,1.55,f),2.35,f2)]); D=25.; camera(tuple(T+D*np.array([math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)])),tuple(T),lerp(lerp(7.55-.3*sm(t,0,3.),7.3,f),7.2,f2))
if __name__=="__main__": build(); run(pose)
