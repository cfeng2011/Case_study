"""Gears, a crossed belt, a drum and Yellow on a rope over a tub of water. The turning comes from mech.py."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from party import *
import party; party.RX=-.10
import mech as K
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
YW,YG,YB,YD=1.30,.78,.40,.28; XT=K.CD[0]-K.RD; ZW,HT,RT=.66,.80,1.28; RY=.56; Z0=2.06; TH1=2.55      # wall, gears, belt, drum (towards the back); tub: where the rope hangs, water, height, radius; Yellow's start; how far the red wheel turns
def disc3(name,poly,y0,y1,m,holes=(),bev=.02):
    """flat shape in the x-z plane with a thickness along y"""
    o=prism(name,[(x,-z) for x,z in poly][::-1],y0,y1,m,None,.16,bev); o.rotation_euler=(-math.pi/2,0,0); return o
def build():
    global ge,bel,mk,dr,rope,yel,fr,hand,wt,drops,BP,BY,BL_,coil
    room(wall=8.4); box("wall",(0,8.6,17.6),(48,.4,14),mat("wall"),0,uvs=.14); lights(2300,900); board(13.5,10.5); box("panel",(0,YW+.12,4.35),(7.3,.24,6.1),mat("panel","#F6E7C6",.8),.10,4); [box("foot",(x,YW+.2,.7),(.34,.34,1.5),mat("foot","#B98A62",.7),.05,3) for x in(-2.9,2.9)]
    cols=("#F2404F","#3D8BFF","#22B58A"); wh=mat("gw","#FFFFFF",.4,coat=.4); dk=mat("axle","#39404F",.4,metal=.5); ge=[]
    for i in range(3):
        m=mat(f"gear{i}",cols[i],.42,coat=.45); r=K.RP[i]; o=[disc3("gear",K.gear_outline(K.N[i],K.M),-.16,.16,m)]; o+=[lathe("hubd",[(0,-.24),(.24,-.24),(.28,-.20),(.28,0),(0,0)],dk,32),lathe("rimw",[(r*.74,-.172),(r*.80,-.172)],wh,64)]; [setattr(q,"rotation_euler",(-math.pi/2,0,0)) or [setattr(v,"co",Vector((v.co.x,v.co.y,v.co.z))) for v in []] for q in o[1:]]
        mark=box("mark",(r*.52,-.172,0),(r*.42,.02,.13),wh,.008,2); o.append(mark); g=group("g%d"%i,o); g.location=(K.C[i][0],YG,K.C[i][1]); ge.append(g)
    kn=lathe("knob",[(0,0),(.11,0),(.11,-.34),(.15,-.36),(.15,-.52),(0,-.54)],mat("knob","#FFC93C",.3,coat=.6),28); kn.rotation_euler=(-math.pi/2,0,0); kn.location=(0,-.16,K.RP[0]*.66); kn.parent=ge[0]; ge[0].children[-1]
    pul=lathe("pul",[(0,-.11),(K.RB+.07,-.11),(K.RB+.07,-.075),(K.RB,-.05),(K.RB,.05),(K.RB+.07,.075),(K.RB+.07,.11),(0,.11)],mat("pul","#FFB11F",.4,coat=.4),56); pul.rotation_euler=(-math.pi/2,0,0); pul.location=(0,YB-YG,0); pul.parent=ge[2]; p2=lathe("pul2",[(0,-.11),(K.RB+.07,-.11),(K.RB+.07,-.075),(K.RB,-.05),(K.RB,.05),(K.RB+.07,.075),(K.RB+.07,.11),(0,.11)],mat("pul"),56); p2.rotation_euler=(-math.pi/2,0,0); p2.location=(0,YB,0)
    dm=lathe("drum",[(0,-.30),(K.RD+.17,-.30),(K.RD+.17,-.24),(K.RD-.03,-.24),(K.RD-.03,.16),(0,.16)],mat("drum","#7C5CFF",.45,coat=.4),56); dm.rotation_euler=(-math.pi/2,0,0); dm.location=(0,YD-.22,0); mk2=box("mk",(.30,YD-.53,0),(.30,.02,.13),wh,.008,2); mk3=box("mk3",(.30,YB-.125,0),(.36,.02,.12),wh,.008,2); ax=lathe("axl",[(0,-.34),(.13,-.34),(.13,1.1),(0,1.1)],dk,24); ax.rotation_euler=(-math.pi/2,0,0); ax.location=(0,YD-.22,0); dr=group("drumg",[p2,dm,mk2,ax]); dr.location=(K.CD[0],0,K.CD[1]); rm=mat("rope","#F3E3BE",.9); [setattr(q,"location",(K.CD[0],YD-.22+dy,K.CD[1])) or setattr(q,"rotation_euler",(math.pi/2,0,0)) for q,dy in((ring("coil",K.RD,.04,rm,48,10),d) for d in(-.19,-.115,-.04,.035,.11))]
    P,y,X=K.belt(); BP=np.stack([P[:,0],YB+y,P[:,1]],1); d=np.linalg.norm(np.roll(BP,-1,0)-BP,axis=1); BL_=np.concatenate([[0],np.cumsum(d)]); mesh("belt",*tube(BP,.065,10,True),mat("belt","#2A3145",.7)); mk=[ball("bm",(0,0,0),.085,mat("bmk","#FFE27A",.4,emit=.25),14,(1,1,1)) for _ in range(16)]
    lathe("tub",[(0,0),(RT-.14,0),(RT-.10,.03),(RT,HT),(RT+.05,HT+.02),(RT+.05,HT+.09),(RT-.05,HT+.09),(RT-.07,HT),(RT-.17,.10),(0,.10)],mat("tub","#F7F9FF",.35,coat=.6),72).location=(XT,YD-.22,0); bd=lathe("tband",[(RT-.075,.30),(RT-.030,.52)],mat("tbd","#3D8BFF",.4,coat=.4),72); bd.location=(XT,YD-.22,0); bd.scale=(1.006,1.006,1); wt=mesh("wat",np.zeros((24*72+1,3)),[(0,1+j,1+(j+1)%72) for j in range(72)]+[(1+i*72+j,1+(i+1)*72+j,1+(i+1)*72+(j+1)%72,1+i*72+(j+1)%72) for i in range(23) for j in range(72)],mat("wt","#49B6FF",.08,spec=.8,coat=.6,emit=.14,alpha=.86)); drops=[ball("dp",(0,0,0),.075,mat("dp","#9ADBFF",.1,spec=.8,emit=.25),12) for _ in range(26)]
    [crisp(q) for q in bpy.data.objects if q.type=="MESH" and q.name.split(".")[0] in("pul","pul2","drum","hubd","knob","axl","tub")]; rope=mesh("rope1",*tube([(0,0,0),(0,0,1)],.035,10),rm); yel=Friend("yellow",XT,YD-.22,Z0,RY,lean=0.); fr=[Friend("mint",-2.55,-.1,.60,.60),Friend("pink",2.75,-.1,.60,.60,lean=-.26)]; hand=Glove(sleeve="#3D8BFF")
def theta(t):
    """how far the red wheel has been turned at the film time t"""
    a,b=Q("turn")+.35,Q("turn")+3.0; w=Q("every"); r0,r1=w-.55,w-.05
    if t<r0: u=max(0,min(1,(t-a)/(b-a))); return TH1*(u*u*(3-2*u))
    if t<r1: return TH1*(1-sm(t,r0,r1-r0))
    T=[w+.25,Q("last"),Q("out")+.55]; V=[0.,1.15,TH1]; i=0 if t<T[1] else 1; u=max(0,min(1,(t-T[i])/(T[i+1]-T[i]))); return V[i]+(V[i+1]-V[i])*(u if i==0 else u*(.55+.45*u))
def wet():
    """film times at which Yellow touches the water"""
    if not hasattr(wet,"c"): f=lambda t: Z0-RY-K.RD*theta(t)<ZW-.02; T=np.arange(0,Q("total",28.),1/120); S_=[f(t) for t in T]; wet.c=[float(T[i]) for i in range(1,len(T)) if S_[i] and not S_[i-1]]
    return wet.c
def pose(t):
    th=theta(t); a,d=K.phases(th); end=Q("total",28.)
    for g,q in zip(ge,a): g.rotation_euler=(0,-q,0)
    dr.rotation_euler=(0,-d,0); L=BL_[-1]; s0=(-K.RB*a[2])%L      # the belt runs with the wheel of the green gear
    for i,o in enumerate(mk): q=(i*L/16+K.RB*(a[2]-K._a0)*1.)%L; k=min(int(np.searchsorted(BL_,q,"right"))-1,len(BP)-1); u=(q-BL_[k])/max(1e-9,BL_[k+1]-BL_[k]); o.location=BP[k]*(1-u)+BP[(k+1)%len(BP)]*u+np.array([0,-.02,0])
    zy=Z0-K.RD*d; W=wet(); spl=max([w for w in W if w<=t],default=None); sub=zy-RY<ZW; bob=.05*math.sin(t*3.1)*math.exp(-.5*max(0,t-(spl or 0)))*sub; zy+=bob; sw=.05*math.sin(t*1.7)*(1-.7*sub)+1.25*math.cos(4.4*t)*math.exp(-.95*t)*(t<6); c=(XT+sw*.6,YD-.22,zy)
    dn=t>Q("turn")+.6 and theta(t)>.5; mood=(.9 if sub and spl and t-spl>.9 else -1. if dn or sub else -.45 if t>Q("will")-.1 else .8); yel.pose(t,c,(0.,-.9) if t<(spl or 99) and t>Q("will") else (.2*math.sin(t*2),.1),mood,0.,(1.4,4.8,8.0,15.7,19.5),1. if spl and .0<t-spl<.5 else 0.,turn=.10*math.sin(t*1.3)); tip=np.array([c[0],c[1]-.02,zy+RY*1.18/1.18*1.96]); k=RY/1.18; H=Vector(yel.h.location); tip=np.array(yel.h.matrix_basis@Matrix.Translation((0,0,0))@(Matrix.Rotation(-.50,4,"X")@Vector((0,0,2.36*k)))); move(rope,tube([np.array([XT,YD-.22,K.CD[1]]),tip+np.array([0,0,.02])],.035,10)[0])
    r_=np.linspace(0,RT-.075,25)[1:]; an=np.arange(72)/72*math.tau; h=.012*math.sin(t*2.)
    rr_=np.repeat(r_,72); aa=np.tile(an,24); z=.010*np.sin(3*rr_*np.cos(aa)+2*t)+.008*np.sin(4*rr_*np.sin(aa)-2.3*t); lev=ZW+(.05 if sub else 0.)
    if spl: u=t-spl; wv=u-np.abs(rr_-RY*.8)/3.2; z=z+.13*np.where(wv>0,np.exp(-1.9*wv)*np.sin(11*wv)*np.clip(wv*6,0,1),0)
    z=np.minimum(z,.13); move(wt,np.concatenate([[(XT,YD-.22,lev)],np.stack([XT+rr_*np.cos(aa),YD-.22+rr_*np.sin(aa),lev+z],1)]))
    for i,o in enumerate(drops):
        on=spl is not None and 0<t-spl-.006*i<.85; show(o,on)
        if on: u=t-spl-.006*i; b=i*2.4; v=.55+.16*(i%5); o.location=(XT+(RY*.8+v*u*1.5)*math.cos(b),YD-.22+(RY*.8+v*u*1.5)*math.sin(b),max(ZW-.3,ZW+(3.6+.55*(i%4))*u-4.9*u*u))
    hp=np.array([K.C[0][0],YG-.60,K.C[0][1]])+K.RP[0]*.66*np.array([math.cos(math.pi/2+a[0]),0,math.sin(math.pi/2+a[0])]); show_h=1-sm(t,Q("turn")+3.05,.3)+(sm(t,Q("every")-.1,.3)); hand.pose((hp[0],hp[1]-.12+2.5*(1-min(1,show_h))*0,hp[2]+.05+5.*(1-min(1,show_h))),(0,.10,0))
    for i,q in enumerate(fr): q.pose(t,None,q.see(c) if t>.5 else (0,-.3),(.9 if spl and t-spl>.25 else -.5 if t>Q("will") else .7),(hop(t,(spl or 99)+.35+.1*i,.40,.45)+hop(t,(spl or 99)+.85+.1*i,.40,.35)),[b+.5*i for b in(1.9,5.2,8.8,12.3,16.1,19.9,23.5)],turn=(.25,-.25)[i])
    camera((.3*math.sin(t*.2),-19.,6.1),(0,.2,3.52),7.95-.30*sm(t,0,4)); [anchor(f"g{i}",(K.C[i][0],YG-.2,K.C[i][1])) for i in range(3)]; anchor("dr",(K.CD[0],YD-.5,K.CD[1])); anchor("bx",tuple(BP[0]*0+np.array([(K.C[2][0]+K.CD[0])/2,YB,(K.C[2][1]+K.CD[1])/2]))); anchor("ye",c); anchor("e0",(K.C[0][0]+K.RP[0],YG-.2,K.C[0][1])); anchor("e1",(K.C[1][0]+K.RP[1],YG-.2,K.C[1][1]))
if __name__=="__main__":
    build(); print("Yellow touches the water at",[round(w,2) for w in wet()]); run(pose)
