"""How many holes has a straw? The straw shrinks to a ring (one), a T-shirt is spread out flat (three), and the pants are left for the viewers."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e9
GO=Q("go",5.); SH=Q("short",GO+1.2)-.15; RG=Q("ring",GO+3.); ONE=Q("one",GO+4.); TS=Q("tshirt",GO+5.)-.55; PU=Q("pull",18.)-.10; FL=Q("flat",20.); DSK=Q("disk",21.5); PA=Q("and_",25.)-.25
Zc=np.load(D_+"/cloth.npz"); C0=np.array([0,-.3,2.95]); HB=1.42; XB=2.50
NK,NT=44,80; fk=np.arange(NK)/NK*math.tau; ft=np.arange(NT)/NT*math.tau
def pipe(l,w,R,p):
    """tube around the x axis: half length l, half thickness w, middle radius R; p small = sharp edges, 1 = round like a donut"""
    f=lambda v: np.sign(v)*np.abs(v)**p; x=l*f(np.cos(fk)); r=R+w*f(np.sin(fk)); return np.stack([np.repeat(x[:,None],NT,1),r[:,None]*np.cos(ft)[None],r[:,None]*np.sin(ft)[None]],-1).reshape(-1,3)
def strawstate(t):
    u=sm(t,SH,RG-SH+.12); u=u*.72+.28*sm(t,RG-.35,.5); l=lerp(2.05,.34,u**.8); w=lerp(.085,.34,u**2.2); R=lerp(.50,1.18,u**1.6); return l,w,R,lerp(.22,1.,u**2)
def build():
    global pp,sh,pa,rs,rp,fr,bx,conf
    room(wall=9.6,bg="#8A93C0",wtex="wall2",frames=False); box("wl",(0,9.3,8),(70,.1,40),mat("wl","#C9B6C6",.95,"wall2",spec=.05),0,uvs=.14); box("skirt",(0,9.15,-2.85),(60,.3,1.1),mat("white","#F4EEE2",.5),.05); lights(2500,900,size=5); board(13.,8.0)
    F=[(k*NT+j,((k+1)%NK)*NT+j,((k+1)%NK)*NT+(j+1)%NT,k*NT+(j+1)%NT) for k in range(NK) for j in range(NT)]; s_=np.cos(fk); g=lambda v: np.sign(v)*np.abs(v)**.22; uv=[]
    for k in range(NK):
        k2=(k+1)%NK; a,b=g(s_[k])*1.5,g(s_[k2])*1.5
        for j in range(NT): u,v=j/NT*2,(j+1)/NT*2; uv+=[(a+u,.5),(b+u,.5),(b+v,.5),(a+v,.5)]
    pp=mesh("straw",pipe(*strawstate(0)),F,mat("candy",tex="candy",rough=.25,spec=.5,coat=.5),np.array(uv))
    def cloth(n,X,T,uv,side,tf,tb): q=uv[T.ravel()]; q=np.c_[(q[:,0]+2.8)/5.6,1-(2.2-q[:,1])/4.7]; return mesh(n,X,T,[mat(n+"f",tex=tf,rough=.85,sheen=.25,spec=.2),mat(n+"b",tex=tb,rough=.85,sheen=.25,spec=.2)],q,side)
    sh=cloth("shirt",Zc["X"],Zc["T"],Zc["uv"],Zc["side"],"shirt_f","shirt_b"); pa=cloth("pants",Zc["X2"],Zc["T2"],Zc["uv2"],Zc["side2"],"pants","pants"); rs={}; rp={}
    for d,K,P in((rs,(("l_hem","#F0303F",.060),("l_neck","#FFFFFF",.055),("l_L","#FFFFFF",.05),("l_R","#FFFFFF",.05)),"X"),(rp,(("p_waist","#274C9E",.055),("p_L","#274C9E",.05),("p_R","#274C9E",.05)),"X2")):
        for k,c,r in K: V,f=tube(Zc[P][Zc[k]],r,8,True); d[k]=(mesh("rim"+k,V,f,mat("rim"+c,c,.6,sheen=.2)),r)
    bx=[box("bx",(-XB,1.0,HB/2),(1.5,1.5,HB),mat("bx0","#2D7FF0",.4,coat=.3),.10),box("bx",(XB,1.0,HB/2),(1.5,1.5,HB),mat("bx1","#FFC22E",.4,coat=.3),.10)]
    conf=[ball("cf%d"%i,(0,0,-9),.15,mat("cf%d"%(i%5),("#FFC22E","#1F8BFF","#35C46A","#FF5C8A","#FFFFFF")[i%5],.35,coat=.3),20) for i in range(14)]
    fr=[Friend("yellow",-XB,1.0,HB+.66,.66,lean=-.12),Friend("mint",0,3.2,.66,.66),Friend("pink",XB,1.0,HB+.66,.66,lean=.12)]
HOLES=((-1.52,0.),(0.,0.),(1.52,0.))
def setcloth(o,rims,X,keys,on):
    show(o,on); [show(r,on) for r,_ in rims.values()]
    if not on: return
    move(o,X)
    for k,(r,w) in rims.items(): V,_=tube(X[keys[k]],w,8,True); move(r,V)
def rx(P,a): c,s=math.cos(a),math.sin(a); return np.stack([P[:,0],P[:,1]*c-P[:,2]*s,P[:,1]*s+P[:,2]*c],1)
def rz(P,a): c,s=math.cos(a),math.sin(a); return np.stack([P[:,0]*c-P[:,1]*s,P[:,0]*s+P[:,1]*c,P[:,2]],1)
TILT=math.radians(13)
def shirt(t):
    """from a hanging shirt over a shirt seen from above to the flat disk"""
    dr=9.*(1-sm(t,TS,.55)) if t<TS+.6 else 0.; dr+=.16*math.sin(13*(t-TS-.5))*math.exp(-4*(t-TS-.5)) if t>TS+.5 else 0.; X=Zc["X"]; w=.030*np.sin(3.1*t+2.2*X[:,2])*np.clip((1.2-X[:,2])/3,0,1); S=X+np.stack([0*w,w,0*w],1)
    u1=sm(t,PU,.85); yaw=.30*math.sin(1.15*(t-TS))*(1-u1); S=rx(rz(S,yaw),math.radians(16)*(1-u1)+(math.pi/2-TILT)*u1)*1.02
    F=Zc["F"]; n=np.array([0,-math.cos(TILT),math.sin(TILT)]); e2=np.array([0,math.sin(TILT),math.cos(TILT)]); G=F[:,0:1]*np.array([1.,0,0])+F[:,1:2]*e2; wv=.07*np.sin(2.3*F[:,0]+2.6*t)*np.cos(1.9*F[:,1]-1.7*t); G=G+wv[:,None]*n
    a,d=PU+.55,max(.9,FL-PU-.45); k=sm(t,a,d); k=k+.10*math.sin(9*(t-a-d))*math.exp(-4*(t-a-d)) if t>a+d else k; X=S*(1-k)+G*k; out=10.*sm(t,PA-.10,.55)**2; return X+C0+np.array([0,0,dr+out])
def pants(t):
    dr=9.*(1-sm(t,PA+.25,.55)); dr+=.18*math.sin(13*(t-PA-.75))*math.exp(-4*(t-PA-.75)) if t>PA+.75 else 0.; X=Zc["X2"]; k=np.clip((.6-X[:,2])/2.9,0,1); ph=5.2*t; sgn=np.sign(X[:,0]); S=X+np.stack([.10*math.sin(ph)*k,-.55*k*k*np.maximum(0,sgn*math.sin(ph)),.16*k*np.maximum(0,sgn*math.sin(ph))],1); return rx(rz(S,.38*math.sin(1.5*(t-PA))),math.radians(15))*1.06+C0+np.array([0,0,dr+.1+.06*abs(math.sin(ph))])
def pose(t):
    l,w,R,p=strawstate(t); st=t<TS+.35; show(pp,st); up=10*sm(t,TS-.25,.55)**2; yw=lerp(-.50+.10*math.sin(.9*t),math.pi/2-.22+.16*math.sin(1.4*t),sm(t,SH,RG-SH)); pp.rotation_euler=(1.1*t*0+.35*t,0,0); M=Matrix.Translation((0,-.3+.1,2.25+.55*sm(t,SH,RG-SH)+.05*math.sin(1.7*t)+up))@Matrix.Rotation(yw,4,"Z")@Matrix.Rotation(.9*t*(1-sm(t,SH,2.)),4,"X"); pp.matrix_world=M
    if st: move(pp,pipe(l,w,R,p))
    a,b=t>=TS and t<PA+.55,t>=PA+.20; dr_=np.array([math.cos(-.49),math.sin(-.49),0.])
    for i,o in enumerate(conf):
        u=t-(-.10+.075*i); on=0<u<1.6; show(o,on)
        if on: z0=2.30+.05*math.sin(5.1*i); vz=3.1+1.1*math.sin(2.7*i+1); p0=np.array([0,-.2,0])+dr_*1.75; z=z0+vz*u-5.5*u*u; o.location=(p0[0]+dr_[0]*(2.3+.5*math.sin(1.9*i))*u,p0[1]+dr_[1]*1.5*u+.3*math.sin(3.3*i)*u,max(.15,z)); o.scale=(min(1,u/.10),)*3
    setcloth(sh,rs,shirt(t) if a else None,{k:Zc[k] for k in rs},a); setcloth(pa,rp,pants(t) if b else None,{k:Zc[k] for k in rp},b)
    n=np.array([0,-math.cos(TILT),math.sin(TILT)]); PO=DSK+.05; bl=[1.25,3.7,6.4,9.1,12.3,15.0,18.2,21.0,24.1,26.9]
    for i,f in enumerate(fr):
        sx=(-1,0,1)[i]; home=np.array([sx*XB,1.0,HB+.66]) if sx else np.array([0,3.6,.66]); q=home.copy(); h=0.; on=True; look=(0,-.3,2.3); md=1.; cl=0.
        if sx==0:      # mint: behind the ring, then through it
            k=sm(t,ONE-.30,.35)*(1-sm(t,TS-.30,.30)); q=np.array([0,lerp(3.4,-.75,k),lerp(1.4,2.80,k)]); on=k>.02; look=(0,-16,4)
        if PU+1.2<t<PA+.62:      # everybody behind the disk, then out of the holes
            hx,hy=HOLES[i]; c=C0+np.array([hx,0,0]); k=sm(t,PO+.13*i,.26); k=k+.22*math.sin(11*(t-PO-.13*i-.26))*math.exp(-5*(t-PO-.13*i-.26)) if t>PO+.13*i+.26 else k; gone=sm(t,PA-.22,.22); q=c+n*(lerp(-1.5,.34,k)-2.2*gone)+np.array([0,0,-.06]); on=k>.05 and gone<.98; look=(0,-16,4)
        elif PA+.62<=t and sx==0: on=False
        elif sx:
            h=hop(t,.10+.18*(sx>0),.32,.30)+hop(t,.62+.1*(sx>0),.32,.24)+hop(t,GO+.12+.1*(sx>0),.36,.35)+hop(t,ONE+.05+.1*(sx>0),.38,.4)+hop(t,ONE+.55+.1*(sx>0),.36,.3)+hop(t,TS+.55,.34,.25)
            if t<SH: look=(sx*1.0,-.3,2.25); md=.1 if t>Q("how",0)+.3 else .6
            elif t<TS: look=(0,-.3,2.6)
            elif t<PU+1.3: look=(0,-.3,3.0); md=.15 if t<Q("four",15) else .9
            else: look=(0,-.3,2.6); md=.8
            if t>=PA+.62: k=min(1,(t-PA-.62)/.34); q=home+np.array([0,0,4.5*(1-k*k)]); h=.10*abs(math.sin(5.2*t)) if k>=1 else 0
        f.r_=.66; f.pose(t,tuple(q),f.see(look),md,h,[b+.31*i for b in bl],turn=-sx*.25 if t<PU+1.2 or t>PA+.62 else 0,on=on)
    vis=not(PU+1.15<t<PA+.45); [show(o,vis) for o in bx]
    camera((.35*math.sin(t*.27),-17.,5.6),(0,0,2.72),6.75-.10*sm(t,0,4)+.10*sm(t,PU,1.))
    a_=M@Vector((l,0,0)); b_=M@Vector((-l,0,0)); anchor("e1",tuple(b_)); anchor("e2",tuple(a_)); anchor("mid",tuple(M@Vector((0,0,0))))
    if a: X=np.array(sh.data.vertices[0].co); 
    if a: XX=shirt(t); [anchor(k,tuple(XX[Zc[k]].mean(0))) for k in rs]
    if b: XX=pants(t); [anchor(k,tuple(XX[Zc[k]].mean(0))) for k in rp]
    for i,(hx,hy) in enumerate(HOLES): anchor("h%d"%i,tuple(C0+np.array([hx,0,0])+n*.4))
if __name__=="__main__": build(); run(pose)
