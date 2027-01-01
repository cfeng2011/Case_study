"""0 to 69 s: one ant on a table, until a million ants weigh as much as the cat. 1 unit = Yellow's radius (24.5 cm), a1 = 5 mm."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ants import *
a1=.005/.245; NM=12; GR=-3.06
def R_(n): return a1*(.85*2**(n/2) if n<=7 else 9.617*1.0602**(n-7) if n<=15 else 1.732*high(n)/.005)
def H_(n): r=R_(n)/a1; return a1*max(3*vol(n)/.005**3/(math.pi*r*r),.32*max(0,n-7) if n<14 else 0)
CAM=[(0,.100),(5,.112),(9,.16),(13,.23),(18,.40),(24,.80),(30,.90),(38,.90),(45,1.60),(51,1.95),(60,4.1),(66,6.0),(69,7.0)]
def outline(x,y,n=99.): an=np.arctan2(y,x); return 1+min(1,n/6)*(.075*np.sin(2*an+.6)+.055*np.sin(3*an+2.)+.035*np.sin(7*an+4.))
def build():
    global A,H,sw,X,yaw,ph,C,Y,P_,mug,mugs,nick,K
    garden(lambda x,y:GR,trees=True); mesh("top",[(-4.6,-3.2,0),(4.6,-3.2,0),(4.6,2.5,0),(-4.6,2.5,0)],[(0,1,2,3)],mat("tab",rough=.42,tex="oak",rep=(1.4,1.4),spec=.35,coat=.15),[(0,0),(3.2,0),(3.2,2),(0,2)]); box("edge",(0,-.35,-.12),(9.2,5.7,.235),mat("tabs","#B98750",.6),.04)
    A=ant("anthony",1,"#2B6FD0"); rg=np.random.default_rng(8); n=2**NM; H=Heap(8,scale=60.); [show(o,False) for o in H.sw.children]; v=np.zeros(len(H.o.data.vertices)*3,np.float32); H.o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); v[:,:2]*=outline(v[:,0],v[:,1])[:,None]; move(H.o,v); sw=swarm("sw",n,ant("an")); X=spiral(n,1.); yaw=rg.normal(0,.5,n); ph=rg.uniform(0,6.3,n); C=Cat(); Y=Friend("yellow",-.05,3.9,0,1.); P_=Friend("pink",2.9,4.3,.2,1.)
    # a cup of ants: 8 cm wide, 9.5 cm high
    w=mat("cup","#F4F7FB",.25,coat=.5); mug=group("mug",[lathe("cupb",[(0,.01),(.15,.0),(.165,.02),(.168,.37),(.160,.385),(.152,.37),(.150,.05),(0,.04)],w,48),mesh("cuph",*tube([(.165+.085*math.sin(a),0,.20+.10*math.cos(a)) for a in np.linspace(.15,math.pi-.15,16)],.020,10),w),lathe("cupa",[(.151,.33),(.10,.37),(0,.385)],antmat("cupm",70.),30)]+[mesh("cups",*tube([(.1695*math.cos(a),.1695*math.sin(a),.20) for a in np.linspace(0,math.tau,49)[:-1]],.012,8,True),mat("cupst","#F2404F",.4))])
    mugs=swarm("mugs",46,ant("am")); q=spiral(46,.0205); set_(mugs,np.stack([q[:,0],q[:,1],.385-1.6*(q**2).sum(1)],1),(0,-1,0),(0,-.15,1),a1); mugs.parent=mug
    nick=group("nick",[lathe("nb",[(0,0),(.0865,0),(.0865,.0159),(0,.0159)],mat("nis","#C9CFD8",.3,metal=.85),64),mesh("nf",[(.0850*math.cos(b),.0850*math.sin(b),.0163) for b in np.arange(64)/64*math.tau],[tuple(range(64))],mat("nif",rough=.35,tex="nickel",metal=.35,spec=.6),[(.5+.47*math.cos(b),.5+.47*math.sin(b)) for b in np.arange(64)/64*math.tau],smooth=False)])
def pose(t):
    n=NN(t); k=int(t/STEP+1e-6); R,Hh=R_(n),H_(n); m=2**min(k,NM); N0=2.**min(n,NM); rel=X/np.sqrt(N0)
    ed=outline(X[:,0],X[:,1],n); P,U=H.put(rel[:,0],rel[:,1],R,max(Hh,1e-4)); P[:,0]*=ed; P[:,1]*=ed; S=np.full(len(X),a1*(1+.11*max(0,n-12))*(1+.35*max(0,n-17))); S[m:]=1e-5; sc=S.copy()
    if 0<k<=NM:      # the new ones come out of the old ones
        u=min(1,(t-STEP*k)/.75); h=m//2; i=np.arange(h,m); e_=1-(1-u)**3; P[i]=P[i-h]*(1-e_)+P[i]*e_; P[i,2]+=4*u*(1-u)*a1*.9; sc[i]=a1*(.25+.75*min(1,u*1.6))
    P[:,2]+=a1*.05*np.abs(np.sin(jig(t)+ph))*(1. if t<22 else .7); yw=yaw+.3*np.sin(jig(t)*.229+ph*3); F=np.stack([np.sin(yw),-np.cos(yw),0*yw],1); sc[0]=1e-5; set_(sw,P,F,U*.6+np.array([0,-.10,.5]),sc); show(H.o,n>8.6); H.o.scale=(R*.985,R*.985,Hh); H.o.location=(0,0,-.02*a1)
    # Anthony stays in front
    f=sm(t,3.,.8); py=-f*max(R*1.10,a1*.9) if k<NM+1 else -R*1.04; j=hop(t,0.35,.5,a1*.5)+sum(hop(t,STEP*q,.45,a1*.55) for q in range(1,8)); A.location=(0,py,j); z=a1*max(1.15,1.3*(wide_(CAM,t)/.62)**.72); A.scale=(z,z,z*(1+.05*math.sin(t*5))); A.rotation_euler=(.04*math.sin(t*2.3),0,.28*math.sin(t*.9)+.1)
    w=wide_(CAM,t); u=sm(t,8,30); el=math.radians(lerp(3.2,23,u)+5*sm(t,40,25)); D=w*lerp(1.15,2.3,sm(t,7,20)); tz=lerp(a1*.75,0.,sm(t,5,10))+Hh*.45*sm(t,30,20)+.08*w*sm(t,50,10); ty=py*.45*(1-sm(t,20,25)); at=(0,ty-D*math.cos(el),tz+D*math.sin(el)); cx=.085*sm(t,22.3,1.)*(1-sm(t,37.5,1.5))-.27*sm(t,42.8,1.2)*(1-sm(t,50.4,1.5))+.24*sm(t,54.6,1.)*(1-sm(t,65,3)); camera((at[0]+cx,at[1],at[2]),(cx,ty,tz+.03*w),w); c=bpy.context.scene.camera.data; c.clip_start=.01; c.clip_end=3000
    yz=lerp(.02,.42,sm(t,8,16)); wo=sm(t,57,4); lk=(0,-.95); Y.p[2]=yz; Y.pose(t,(-.05,3.9,yz),lk,lerp(1.,-.5,wo),blinks=(2.2,5.1,9.4,13.3,19.2,26.4,33.3,41.2,48.8,55.1,63.2)); P_.pose(t,(2.9,4.1,.35),(-.7,-.6),lerp(.8,-.3,wo),blinks=(3.1,8.2,15.5,22.7,29.1,37.9,44.4,51.7,58.8,65.5))
    g=max(0,min(1,(t-43.6)/.4)); o=sm(t,50.2,.5); mx=-R_(15)-.34; mug.location=(mx-o*2.4,-.02,hop(t,43.6,.45,.35)+(1-g)*0); q=.001+.999*g*(1-o); mug.scale=(q,q,q); [show(x,g>0 and o<1) for x in mug.children if x.type=="MESH"]; show(mugs.children[0],g>0 and o<1)
    nx=R_(10)+.145; g=back((t-23.2)/.45) if t>23.2 else 0; ng=g*(1-sm(t,38.,.4)); nick.location=(nx,-.06,.086); nick.rotation_euler=(1.30,0,-.10); nick.scale=(max(.001,ng),)*3; [show(x,ng>.01) for x in nick.children]
    # the cat jumps on the table, later on the heap
    K=1.18/2.; cx=1.42; on=t>55.2; u=max(0,min(1,(t-55.2)/.7)); v=max(0,min(1,(t-66.6)/.7)); z=H.top(Hh)[2]; p=np.array([lerp(4.2,cx,u)*(1-v),lerp(.6,.10,u)*(1-v)-.02*v,lerp(-1.6,0,u)+4*u*(1-u)*1.3+4*v*(1-v)*.5+v*(z-.02)]); C.pose(t,tuple(p),K,-.10*(1-v),(-.5*(1-v),-.2) if t<62.4 else (0,0),closed=62.8<t<66.0,on=on)
    for nme,p in dict(ant=(0,py,a1*2.1),nickel=(nx,-.06,.20),cup=(mx,0,.50),cat=(p[0],p[1],p[2]+K*2.1),heap=(0,0,z),yellow=(-.05,3.9,yz+1.5)).items(): anchor(nme,p)
if __name__=="__main__": build(); run(pose)
