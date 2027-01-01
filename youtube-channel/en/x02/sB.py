"""69 to 132 s in the garden: Yellow, the elephant, more ants than people, then the garden with glass walls: half full and full."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from yard import *
UN=.245; h_=lambda n: high(n)/UN; lev=lambda n: BRIM*2.**(n-40)
CAM=[(69,8.6),(73,10.2),(77,13.5),(81,19),(85,28),(88.5,41),(92,47),(97,61),(102.6,92),(105,176),(110,186),(119,190),(122.6,196),(126,330),(132,520)]
ELE=89.95
def build():
    global H,C,Y,P_,E_,walls,blk,top_,fr,sd,B2,rg
    yard(); H=Heap(2600,scale=30.); C=Cat(); Y=Friend("yellow",-4,-2,1,1.); P_=Friend("pink",4,1,1,1.); E_=Elephant(); rg=np.random.default_rng(11); gl=mat("glw","#BFE6FF",.05,alpha=.07,spec=.5,emit=.05); ed=mat("gle","#EAF7FF",.2,emit=.35); walls=[]
    for a in range(4):      # glass walls, hinged at the ground
        b=mesh("gw",[(-G2,0,0),(G2,0,0),(G2,0,BRIM),(-G2,0,BRIM)],[(0,1,2,3)],gl,smooth=False); r=[mesh("ge",*tube(q,.28,6),ed) for q in([(-G2,0,0),(-G2,0,BRIM)],[(G2,0,0),(G2,0,BRIM)],[(-G2,0,BRIM),(G2,0,BRIM)])]; h=group("hinge",[b]+r); h.location=(0,-G2,0); q=group("wall",[h]); q.rotation_euler=(0,0,a*math.pi/2); walls.append((q,h,[b]+r))
    n=46; a=np.linspace(-1,1,n); X,Y_=np.meshgrid(a,a,indexing="ij"); B2=(X*G2*.998,Y_*G2*.998); F=[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(n-1) for j in range(n-1)]; am=antmat("blkm",1.1); top_=mesh("top",np.zeros((n*n,3)),F,am); blk=box("blk",(0,0,.5),(2*G2*.998,2*G2*.998,1),antmat("blk2",.9))
    K=2100; fr=dict(o=swarm("tops",K,ant("ta")),x=rg.uniform(-.985,.985,K)*G2,y=rg.uniform(-.985,.985,K)*G2,yaw=rg.normal(0,.6,K),ph=rg.uniform(0,6.3,K),s=rg.uniform(.85,1.2,K)); K=1500; sd=dict(o=swarm("sides",K,ant("sa")),x=rg.uniform(-.985,.985,K)*G2,z=rg.uniform(.01,1.03,K)*BRIM,r=rg.uniform(0,6.3,K),ph=rg.uniform(0,6.3,K),s=rg.uniform(.85,1.2,K),side=rg.uniform(0,1,K))
def wave(x,y,t): return .55*np.sin(x*.11+t*.9)+.45*np.sin(y*.13-t*.7+1)+.3*np.sin((x+y)*.21+t*1.3)
def pose(t):
    n=NN(t); g=sm(t,103.75,.9)*(1-sm(t,123.0,.7)); h=h_(n); R=1.732*h; out=sm(t,123.0,.7)
    # the heap, flat while the garden is being filled
    fl=sm(t,103.75,.9)*(1-out); Hh=h*(1-fl); Rr=lerp(R,min(R*1.6,58),fl) if t<118 else R*(.55+.45*out); H.pose(t,Rr,max(Hh,.01),(0,0,0),max(.30,Rr*.062),on=fl<.995)
    L=lev(n)*g if t<123 else BRIM*(1-sm(t,123.0,.55)); on=L>.05; show(top_,on); show(blk,on); show(fr["o"].children[0],on); show(sd["o"].children[0],on)
    if on:
        zt=lambda x,y: L+np.minimum(.25*L,1.)*wave(x,y,t); move(top_,np.stack([B2[0],B2[1],zt(*B2)],-1).reshape(-1,3)); blk.location=(0,0,L*.49); blk.scale=(1,1,max(.01,L*.98)); z=3.1
        y=fr["yaw"]+.4*np.sin(t*1.0+fr["ph"]*3); x0=fr["x"]+.8*np.sin(t*.8+fr["ph"]); y0=fr["y"]+.8*np.cos(t*.7+fr["ph"]*2); set_(fr["o"],np.stack([x0,y0,zt(x0,y0)+z*.05*np.abs(np.sin(t*2.6+fr["ph"]))],1),np.stack([np.sin(y),-np.cos(y),0*y],1),(0,-.25,1),fr["s"]*z*min(1,L/1.2))
        b=sd["z"]<L-.4; s=np.where(b,sd["s"]*z*.95,1e-4); f=sd["side"]; r=sd["r"]+.3*np.sin(t*1.2+sd["ph"]); Pz=sd["z"]; fx=f<.62; X=np.where(fx,sd["x"],np.where(f<.81,-G2-.02,G2+.02)); Y0=np.where(fx,-G2-.02,sd["x"]); U=np.stack([np.where(fx,0,np.where(f<.81,-1.,1.)),np.where(fx,-1.,0),0*f],1); T=np.stack([np.where(fx,np.cos(r),0),np.where(fx,0,np.cos(r)),np.sin(r)],1); set_(sd["o"],np.stack([X,Y0,Pz],1),T,U,s)
    for i,(q,h_2,P) in enumerate(walls):
        a=103.55+.14*i; u=max(0,min(1,(t-a)/.38)); v=t-123.02; onw=t>a and v<1.1; [show(o,onw) for o in P]; h_2.location=(0,-G2,(1-u*u)*120 if v<0 else 0); h_2.rotation_euler=(0 if v<0 else min(1.57,1.9*v*v+.2*v),0,0)
    # the elephant falls from the sky
    ze,sq,one=land(t,ELE,55.); gone=sm(t,102.9,.45); ex=R*1.02+9.5; E_.pose(t,(ex+gone*60,2.,ze+gone*50),-.42,sq,one and gone<1,look=(-.8,-.5),mood=.6)
    # the friends move back whenever the heap grows
    k=int(t/STEP+1e-6); j=hop(t,STEP*k+.05,.5,1.3+.03*R) if 74<t<103 else 0; yb=sm(t,76.4,.5); xf=-(R+1.9+1.6*yb); dt=ELE; jj=hop(t,dt,.5,1.6)
    if t<103.2: Y.pose(t,(xf,-1.2-.25*R,1.+j+jj),(1,-.1 if t<88 else .5),lerp(.6,-.8,sm(t,71.9,.3)),blinks=(70.1,74.9,80.2,86.3,92.,97.5,101.),closed=0); P_.pose(t,(xf-2.7-.1*R,.6-.2*R,1.+hop(t,STEP*k+.17,.5,1.1+.03*R)*(t>74)+jj),(1,.1),lerp(.7,-.6,sm(t,78,.3)),blinks=(71.3,77.7,83.3,89.1,95.,100.4)); sc=1.
    w=wide_(CAM,t); el=math.radians(lerp(13,19,sm(t,80,24))+4*sm(t,103.6,2)); D=w*lerp(2.0,1.55,sm(t,80,25)); ty=-.0*w; cx=lerp(0,.20*w,sm(t,86,3.5)*(1-sm(t,102.4,1.4)))-lerp(.17,0.,sm(t,80,6))*w; tz=lerp(.155,.150,sm(t,80,20))*w; tz=lerp(tz,.115*w,sm(t,103.3,1.6)); tz=lerp(tz,.16*w,sm(t,122.8,3)); at=Vector((cx,ty-D*math.cos(el),tz+D*math.sin(el))); camera(at,(cx,ty,tz),w); c=bpy.context.scene.camera.data; c.clip_start=.5; c.clip_end=6000
    if t>=103.2:      # in the corner of the picture, close to the camera, their backs to us at first
        for f,x,tn in((Y,-.37,117.9),(P_,-.27,118.5)): q=D*.20; d=(Vector((cx,ty,tz))-at).normalized(); up=Vector((0,math.sin(el),math.cos(el))); p=at+d*q+Vector((1,0,0))*(x*w*.20)-up*(.208*w*.20); k_=.0115*w; b=sm(t,tn,.35); fl_=t>122.9; jx=hop(t,tn,.4,k_*.8)+hop(t,120.1,.4,k_*.9); tilt_=Matrix.Translation(p+Vector((0,0,jx)))@Matrix.Scale(k_,4); f.p[2]=0.; f.pose(t,(0,0,0),(.5*(1-b)+.25*b,.2*b-.3),lerp(.3,-1.,b),turn=(1-b)*math.pi*.86,blinks=(105,108.3,112.1,115.2,119.4,124.2,127.,130.5),on=t>103.9); place(f,tilt_)
    top=H.top(Hh)[2]; kc=.60 if t<84 else max(.60,.030*w); rf=(-31.,33.,32.9); za=(0,0,top-.02); m=sm(t,103.6,1.0); q=lerp(0,1,m); p=np.array(za)*(1-q)+np.array(rf)*q; p[2]+=4*q*(1-q)*22; 
    if 104.6<=t<123: p=np.array(rf); kc=.034*w; p[2]=max(p[2],L+.3) if on else p[2]
    if t>=123: v=sm(t,123,.9); p=np.array(rf)*(1-v)+np.array(za)*v; p[2]+=4*v*(1-v)*25
    kc=lerp(max(.60,.030*w),.034*w,m) if t>84 else kc; C.pose(t,tuple(p),kc,0,((-.5,-.3) if t<88 else (.7,-.1)) if t<103 else (0,-.5),closed=(80<t<86) or (112<t<115.6))
    for nme,p_ in dict(heap=(0,0,top),yellow=tuple(Y.at+np.array([0,0,1.9])),elephant=(ex,0,15.5),cat=(p[0],p[1],p[2]+kc*2.2),brim=(-G2,-G2,BRIM),brimr=(G2,-G2,BRIM),lev=(G2,-G2,L),half=(G2,-G2,BRIM/2)).items(): anchor(nme,p_)
if __name__=="__main__": build(); run(pose)
