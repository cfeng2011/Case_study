"""A roll of paper cut at an angle and unrolled: the edge is a row of waves, height = r tan(tilt) cos(way round). The paper is a real spiral, so the waves get a little longer from the inside out."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
RC,RO,TURNS=.62,1.05,5; LEN=4.6; TAN=.62; NS=TURNS*56; NW=10      # core, outside, turns, length of the roll along x, tilt of the cut
ph=np.linspace(0,TURNS*math.tau,NS+1); rr_=RC+(RO-RC)*ph/ph[-1]; sl=np.concatenate([[0],np.cumsum((rr_[1:]+rr_[:-1])/2*np.diff(ph))]); TOT=sl[-1]
def edge(p,r): return r*np.sin(p)*TAN      # how far the cut edge reaches along the axis, seen from the middle of the cut
def build():
    global A_,B2,kn,fr,key,fill,ln,wave,UVL
    room(wall=10.4); key,fill=lights(3000,820,size=5); board(10.4,26.)
    for o in bpy.data.objects:
        if o.name.split('.')[0] in('top','leg'): o.location.y-=6.8
    pa=mat("wrap",rough=.55,tex="wrap",spec=.3,sheen=.1); pb=mat("back","#FFF6E4",.7); F=[]; M=NW+1
    for i in range(NS):
        for j in range(NW): F.append((i*M+j,(i+1)*M+j,(i+1)*M+j+1,i*M+j+1))
    E0=edge(ph,rr_); uv=lambda sg:np.array([(sl[a]/2.4,(E0[a]*(1-b/NW)+sg*LEN/2*b/NW)/2.4) for i in range(NS) for j in range(NW) for a,b in((i,j),(i+1,j),(i+1,j+1),(i,j+1))])
    A_=mesh("left",np.zeros(((NS+1)*M,3)),F,pa,uv(-1)); B2=mesh("right",np.zeros(((NS+1)*M,3)),F,pa,uv(1))
    for o in(A_,B2): k=o.modifiers.new("s","SOLIDIFY"); k.thickness=.022; k.offset=0; k.material_offset=0
    kn=Knife(4.4,.62); g=mat("glow","#FFE14A",emit=8.); ln=mesh("ln",*tube(np.zeros((60,3))+np.linspace(0,1,60)[:,None],.045,8),g); wave=mesh("wave",*tube(np.zeros((400,3))+np.linspace(0,1,400)[:,None],.05,8),mat("glowr","#FF4B45",emit=4.))
    fr=[Friend("yellow",-3.0,5.7,.2,1.1),Friend("purple",0,6.2,.2,1.1),Friend("mint",3.0,5.7,.2,1.1,lean=-.28)]
def sheet(side,un,c,yaw,lift):
    """one half of the roll; un: length already unrolled (from the outside), lies on the table towards the camera (-y)"""
    s0=TOT-un; i=np.searchsorted(sl,s0); p0=np.interp(s0,sl,ph); r0=np.interp(p0,ph,rr_); M=NW+1; e_=edge(ph,rr_); y=np.zeros(NS+1); z=np.zeros(NS+1)
    # rolled part: turned so that the point where the paper leaves the roll touches the table at the bottom
    a=ph-p0-math.pi/2; y=np.where(ph<=p0,rr_*np.cos(a)*1.,0.); z=np.where(ph<=p0,rr_*np.sin(a)+r0,0.); flat=ph>p0; y=np.where(flat,(sl-s0),y); y=-y if False else y; z=np.where(flat,.012,z+.012)
    ax=np.linspace(0,1,M); outer=LEN/2; X=(e_[:,None]*(1-ax)[None]-outer*ax[None]) if side<0 else (e_[:,None]*(1-ax)[None]+outer*ax[None])      # side -1: from the cut edge to the far left end
    V=np.stack([X,np.repeat((-y)[:,None],M,1),np.repeat(z[:,None],M,1)],-1); return V,e_,y,z,flat
def pose(t):
    cut,angle,now,edge_,what,wave_,perf,knife_,round_,up=[Q(k) for k in("cut","angle","now","edge_","what","wave_","perf","knife_","round_","up")]; end=Q("total",24.); K0=cut+.55; KD=.65; sep=sm(t,K0+KD,.5); u=sm(t,wave_-.35,2.3)-sm(t,knife_-.05,1.7)+sm(t,up-.15,2.3); un=u*(TOT-.0)*.93; C=np.array([0.,1.6-.9*u]); yy=C[1]
    for o,sd in((A_,-1),(B2,1)):
        q=.5*sep if sd<0 else 0; go=sm(t,wave_-.75,.8) if sd>0 else 0; V,e_,y,z,flat=sheet(sd,un if sd<0 else 0,None,0,0); V=V.copy(); mid=u*1.15
        V[...,0]+=(-q+mid) if sd<0 else (.5*sep+9.*go); V[...,1]+=yy if sd<0 else 1.6; move(o,V.reshape(-1,3)); show(o,sd<0 or go<.99)
        if sd<0: E_=np.stack([V[:,0,0]+.02,V[:,0,1],V[:,0,2]+.04],1)
    # knife along the slanted plane
    x=(t-K0)/KD; an=math.atan(TAN)
    if -.6<x<1.6: y=max(0,min(1,x)); h=3.2*(1-sm(t,K0-.4,.38))+lerp(2*RO+.35,.02,y)+3.6*sm(t,K0+KD+.05,.35); kn.pose((-(2*RO*0)+(h-RO)*TAN*0+0,1.6+2.2,h),(0,0,-math.pi/2),True); kn.g.rotation_euler=(an*0,0,-math.pi/2); kn.g.location=((h-RO)*TAN,1.6+2.2,h); kn.g.rotation_euler=Euler((0,0,-math.pi/2)); kn.g.rotation_euler=(Matrix.Rotation(an,3,"Y")@Matrix.Rotation(-math.pi/2,3,"Z")).to_euler()
    else: kn.pose((0,0,-60),on=False)
    v=sm(t,angle+.0,.4); on=v>.02 and t<K0+.1; show(ln,on); H=RO+.75; on and move(ln,tube(np.stack([np.linspace(-H,H,60)*TAN*v,np.full(60,1.6-RO-.12),RO+np.linspace(-H,H,60)*v],1),.045,8)[0])
    w=sm(t,perf-.1,1.0); on=w>.02 and t>perf-.1; show(wave,on)
    if on: i=np.linspace(0,w,400); s=np.interp(i,np.linspace(0,1,NS+1),np.arange(NS+1)[::-1]); q=np.stack([np.interp(s,np.arange(NS+1),E_[:,k]) for k in range(3)],1); move(wave,tube(q,.055,8)[0])
    b_=(1.5,4.2,7.4,10.6,13.8,17.1,20.6); 
    for i,f in enumerate(fr): jy=hop(t,wave_+.5+.1*i,.42,.6)+hop(t,perf+.6+.1*i,.42,.6); f.pose(t,None,f.see((0,yy,1.) if t<wave_ else (0,-3,0)),1.,jy,[b+.4*i for b in b_],turn=(.15,0,-.15)[i])
    if WIDE>1:      # the film: the camera swings to the side, so that the paper unrolls across the wide picture
        v=sm(t,wave_-.45,1.4); a=-math.pi/2*v; to=np.array([.25*v,1.1-4.3*v,0.]); d=np.array([.3*math.sin(t*.25),-13.7+1.5*v]); camera((to[0]+d[0]*math.cos(a)-d[1]*math.sin(a),to[1]+d[0]*math.sin(a)+d[1]*math.cos(a),20.8),tuple(to),lerp(7.6-.3*sm(t,0,4),7.9,v))
    else: camera((.3*math.sin(t*.25),-12.6,20.8),(0,1.1-.5*u,0.),lerp(7.6-.3*sm(t,0,4),9.6,sm(t,wave_-.4,1.2)-.55*sm(t,knife_,1.4)+.55*sm(t,up-.1,1.4)))
    anchor("roll",(0,1.6,2*RO+.5)); anchor("e0",tuple(E_[-1])); anchor("em",(E_[NS//2][0]+1.4,E_[NS//2][1],.2))
if __name__=="__main__": build(); run(pose)
