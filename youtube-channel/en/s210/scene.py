"""An orange peeled in one long strip and rolled out flat: a double spiral (close to the Euler spiral). The strip is only bent, never stretched: b3/peel.py. Everything in the group G is in units of the radius of the orange."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
from mathutils import Quaternion
import peel,places
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
NT=6.5; RR=.86; TH=.075; q=peel.spiral(NT,.055); q["kg"]=-q["kg"]; S=q["s"]; MI=len(S)//2; LH=S[-1]; ONE=np.ones(len(S)); LO,HI=q["hi"],q["lo"]      # mirrored: the strip runs clockwise from the top, so that it curls to the left first
PB=np.stack([np.sin(q["th"])*np.cos(-q["ph"]),np.sin(q["th"])*np.sin(-q["ph"]),np.cos(q["th"])],1)      # middle line on the upright orange, middle of the orange in the origin
P1,F1=peel.frames(q,ONE); C1=np.array([0,0,1.]); u_,_,v_=np.linalg.svd((P1-C1).T@PB); QB=Matrix((v_.T@u_.T).tolist())      # turns the rolled peel into the upright orange
P0,F0=peel.frames(q,ONE*0); GA=min((np.ptp(P0[:,:2]@np.array([math.cos(a),math.sin(a)])),a) for a in np.linspace(0,math.pi,181))[1]; MID=(P0.max(0)+P0.min(0))/2
def rot2(a,x,y): return x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a)
CX,CY=rot2(-GA,(lambda A:(A.max()+A.min())/2)(P0[:,:2]@np.array([math.cos(GA),math.sin(GA)])),0)[0],0
def skin(kn,gap):
    """the strip as a closed band: outside (towards N) and pith"""
    P,F=peel.frames(q,kn); W=np.linspace(-1,1,5); V=[]
    for off in(0,-TH):
        for w in(W if off==0 else W[::-1]): d=np.where(w<0,w*LO,w*HI)*gap; k=np.maximum(kn,1e-6); V.append(P+F[:,1]*(np.sin(d*k)/k)[:,None]-F[:,2]*((1-np.cos(d*k))/k)[:,None]+off*(F[:,2]*np.cos(d*k)[:,None]+F[:,1]*np.sin(d*k)[:,None]))
    return np.stack(V,1).reshape(-1,3),P,F
def build():
    global G,BODY,whole,line,strip,flesh,stem,tipst,kn_,fr,glow,ref,rg_,car,new
    room(wall=11.5); lights(2700,760,size=5); board(9.6,15.2); box("cloth",(0,0,.012),(8.6,14.0,.024),mat("cloth","#2D67B4",.95,sheen=.3),.01)
    op=mat("orpeel",rough=.36,tex="orpeel",spec=.5,coat=.25,bump=.35); pi=mat("pith","#FFD596",.85,emit=.16); gr=mat("leafg","#3E9B3A",.5); br=mat("stemb","#6B4A26",.8)
    V,_,_=skin(ONE,1.); n=len(S); F=[(i*10+j,i*10+(j+1)%10,(i+1)*10+(j+1)%10,(i+1)*10+j) for i in range(n-1) for j in range(10)]+[tuple(range(10))[::-1],tuple((n-1)*10+j for j in range(10))]; mi=[0 if j<5 or j==9 else 1 for i in range(n-1) for j in range(10)]+[1,1]
    uv=[]
    for i in range(n-1):
        for j in range(10): uv+=[((S[i+a]+LH)*.40,(j+b)*.05) for a,b in((0,0),(0,1),(1,1),(1,0))]
    uv+=[(0,0)]*20; strip=mesh("strip",V,F,[op,pi],uv,mi)
    def sph(r,m): nn=96; VV=[(r*math.sin(a)*math.cos(b),r*math.sin(a)*math.sin(b),r*math.cos(a)) for a in np.linspace(.0005,math.pi-.0005,nn//2+1) for b in np.linspace(0,math.tau,nn+1)]; FF=[(i*(nn+1)+j,(i+1)*(nn+1)+j,(i+1)*(nn+1)+j+1,i*(nn+1)+j+1) for i in range(nn//2) for j in range(nn)]; return mesh("sph",VV,FF,m,[((j+b)/nn*3,(i+a)/(nn//2)*1.5) for i in range(nn//2) for j in range(nn) for a,b in((0,0),(1,0),(1,1),(0,1))])
    def star_(): L=[mesh("lf",[(0,0,.02),(.11*math.cos(a-.5),.11*math.sin(a-.5),.03),(.24*math.cos(a),.24*math.sin(a),.0),(.11*math.cos(a+.5),.11*math.sin(a+.5),.03)],[(0,1,2,3)],gr) for a in np.arange(5)*math.tau/5]+[lathe("st",[(0,.0),(.055,.0),(.045,.09),(0,.10)],br,16)]; return group("star",L)
    whole=sph(1.,op); line=mesh("line",*tube(np.zeros((420,3))+np.linspace(0,1,420)[:,None],.016,6),mat("cutl","#FFF3D0",.6,emit=.5)); stem=star_(); stem.location=(0,0,1.0); tipst=star_(); tipst.rotation_mode="QUATERNION"; BODY=group("body",[whole,line,stem])
    nn=80; VV=[];
    for a in np.linspace(.001,math.pi-.001,nn//2+1):
        for b in np.arange(nn)/nn*math.tau: d=abs((b/math.tau*10+.5)%1-.5)/10*math.tau*math.sin(a); r=.90*(1-.055*math.exp(-(d/.055)**2)-.02*(1-math.sin(a))); VV.append((r*math.sin(a)*math.cos(b),r*math.sin(a)*math.sin(b),r*math.cos(a)))
    flesh=mesh("flesh",VV,[(i*nn+j,(i+1)*nn+j,(i+1)*nn+(j+1)%nn,i*nn+(j+1)%nn) for i in range(nn//2) for j in range(nn)],mat("flesh","#FF9A2B",.45,spec=.4,coat=.2,emit=.08))
    COL=("#FF2E83","#FFE04A","#22C55E"); z=np.zeros((90,3))+np.linspace(0,1,90)[:,None]; glow=[mesh("gl%d"%i,*tube(z,.060,8),mat("gm%d"%i,c,.35,emit=1.1)) for i,c in enumerate(COL)]; G=group("G",[strip,flesh,BODY,tipst]+glow)
    rs=sph(1.,op); r2=star_(); r2.location=(0,0,1.0); rg_=[mesh("rg%d"%i,*tube(z,.075,8),mat("gm%d"%i)) for i in range(3)]; ref=group("ref",[rs,r2]+rg_)
    for i,o in enumerate(rg_): a,b=int((len(S)-1)*(0,.36,.64)[i]),int((len(S)-1)*(.36,.64,1.)[i]); k=np.linspace(a,b,90); move(o,tube(np.stack([np.interp(k,np.arange(len(S)),PB[:,c]) for c in range(3)],1)*1.03,.075,8)[0])
    car=places.car("#F2404F"); kn_=Knife(3.0,.50); ns=sph(1.,op); n2=star_(); n2.location=(0,0,1.0); new=group("new",[ns,n2])
    fr=[Friend("mint",-3.0,1.35,.05,.86,lean=.20),Friend("pink",3.0,-1.15,.05,.86,lean=-.20)]
def vis(g,on): [show(o,on) for o in g.children_recursive if o.type!="EMPTY"]
def pose(t):
    strip_,round_,lay,which,isb,dbl,top_,left_,mid_,bot_,eng,roads,tryit=[Q(k) for k in("strip_","round_","lay","which","isb","dbl","top_","left_","mid_","bot_","eng","roads","tryit")]
    go=isb-.30; c0,c1=.95,lay-.15; u=sm(t,c0,c1-c0) if False else max(0.,min(1.,(t-c0)/(c1-c0))); u=u*u*(3-2*u)*.5+u*.5; psi=math.tau*NT*u; th=math.pi*u; peeled=t>=c1+.04; gap=1-.07*sm(t,c1-.02,.35)
    f=-.55+(LH+.9)*sm(t,go,1.55); x=(np.abs(S)-f)/.55; kn=np.clip(x,0,1); kn=kn*kn*(3-2*kn); roll=t>go
    tip=sm(t,go-.62,.52); up=.55*math.sin(math.pi*min(1,max(0,(t-go+.62)/.52)))+drop(t,-.06,3.2,.36)
    sg=psi-1.5*math.pi; L0=(Matrix.Rotation(GA+sg,3,"Z")@QB).to_quaternion(); L=L0.slerp(Quaternion(),tip).to_matrix()      # G itself is turned by -GA
    G.scale=(RR,)*3; G.rotation_euler=(0,0,-GA); z0=.03+up; mv=sm(t,go+.1,1.3); gx,gy=rot2(-GA,-MID[0]*mv,-MID[1]*mv); G.location=(gx*RR,gy*RR-.15*mv,z0)
    vis(BODY,not peeled); BODY.location=(0,0,1); BODY.rotation_euler=(Matrix.Rotation(GA+sg,3,"Z")).to_euler()
    if not peeled: m=np.linspace(0,max(psi,.05),420); a=-(m-math.pi); h=m/NT/2; move(line,tube(np.stack([np.sin(h)*np.cos(a),np.sin(h)*np.sin(a),np.cos(h)],1)*1.002,.020,6)[0]); show(line,u>.003)
    show(strip,peeled); vis(tipst,peeled and kn[0]>.6); show(flesh,peeled and t<go+1.45)
    if peeled:
        V,P,F=skin(kn if roll else ONE,gap); strip.location=(0,0,0); M=np.array(L); V=(V-C1)@M.T+C1; move(strip,V); nz=np.array(QB.transposed())[:,2]; po=P[0]+F[0].T@(F1[0]@(C1+nz-P1[0])); nn_=F[0].T@(F1[0]@nz); po=M@(po-C1)+C1; nn_=M@nn_; tipst.location=tuple(po+nn_*.01); tipst.rotation_quaternion=Vector(tuple(nn_)).to_track_quat("Z","Y")
    h=sm(t,go+.55,.75); flesh.location=tuple(np.array([0,0,1.])*(1-h)+h*np.array([*rot2(GA,-3.0/RR-gx*0,1.35/RR-.2),1.15])+np.array([0,0,1.9*math.sin(math.pi*h)])); flesh.scale=(max(.02,1-.97*sm(t,go+1.05,.25)),)*3; flesh.rotation_euler=(1.2*h,0,GA)
    # knife, its tip on the cut in front
    k_=sm(t,.55,.35)*(1-sm(t,c1-.02,.3)); p=np.array([0,-math.sin(th),math.cos(th)+1.])*RR+[0,0,z0]; kn_.g.scale=(.42,)*3; kn_.pose(tuple(p+np.array([3.0*.42*.93+3.2*(1-k_),-.04,-.02])),(0,math.radians(-14),math.pi),.5<t<c1+.3)
    # coloured lines along the middle: top, middle, bottom
    P_,F_=(P,F) if peeled else (P1,F1)
    for i,(o,b) in enumerate(zip(glow,(top_,mid_,bot_))):
        a=sm(t,b-.05,.9); on=peeled and a>.01 and t<eng+.2; show(o,on)
        if on: A,B=(len(S)-1)*(0,.36,.64)[i],(len(S)-1)*(.36,.64,1.)[i]; w=np.linspace(A,A+(B-A)*a,90); move(o,tube(np.stack([np.interp(w,np.arange(len(S)),P[:,c]) for c in range(3)],1)+[0,0,TH+.03],.060,8)[0])
    a=sm(t,top_-.45,.4)*(1-sm(t,eng-.1,.3)); vis(ref,a>.02); ref.scale=(.74*max(a,.01),)*3; ref.location=(2.85,2.55,.05+.76); ref.rotation_euler=(.35,0,t*1.1)
    for i,o in enumerate(rg_): show(o,a>.02 and t>(top_,mid_,bot_)[i]-.05)
    # a toy car on the curve, later a new orange
    a=min(1,max(0,(t-eng-.05)/max(.1,tryit+.9-eng))); on=peeled and t>eng-.05 and a<.995; vis(car,on)
    if on:
        w=.02+.96*(a*.6+.4*a*a*(3-2*a)); k=w*(len(S)-1); j=int(k); e_=k-j; p=(P[j]*(1-e_)+P[min(j+1,len(S)-1)]*e_)*RR; d=F[j][0]; X,Y=rot2(-GA,p[0],p[1]); car.location=(X+G.location.x,Y+G.location.y,TH*RR+.035); dx,dy=rot2(-GA,d[0],d[1]); car.rotation_euler=(0,0,math.atan2(dy,dx)); car.scale=(.235*sm(t,eng-.05,.25),)*3; look=(car.location.x,car.location.y,.3)
    else: look=(0,0,.9) if t<go+.3 else (0,-.5,.2)
    vis(new,t>tryit-.1); new.scale=(RR*.80,)*3; new.location=(-2.75,-2.6,RR*.80+.03+drop(t,tryit-.05,2.6,.34)); new.rotation_euler=(.25,.1,.6)
    bl=(1.4,4.6,8.0,12.2,15.7,19.4,23.0,26.5)
    for i,f_ in enumerate(fr): f_.pose(t,None,f_.see(look),1. if t<which or t>isb else .2,hop(t,go+1.3,.42,.55)*(i==0)+hop(t,dbl+.1+.12*i,.42,.5)+hop(t,tryit+.3+.1*i,.42,.45),[b+.4*i for b in bl],turn=(.5,-.5)[i])
    m=sm(t,go+.05,1.35); el=math.radians(lerp(25,46,m)); T=np.array([0,lerp(0,-.95,m),lerp(.28,.1,m)]); D=26.; camera(tuple(T+D*np.array([.02*math.sin(t*.5),-math.cos(el),math.sin(el)])),tuple(T),lerp(4.6-.25*sm(t,0,3.),8.3,m))
if __name__=="__main__": build(); run(pose)
