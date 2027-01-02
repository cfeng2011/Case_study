"""A moon made of cheese (the same all the way through) with a hole right through it. One friend starts at the top, one halfway down: both reach the middle at the same moment, because the pull grows with the distance from the middle. Then four friends from four heights. Motion: place = start · cos(90° · part of the time), exact for an even ball without air."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.30
from party import *
import onebox as ob, pets
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["hol_","top_","frd","who","cd","go","a_","hal","pul","way","hwa","btf","spd","wor","anw","fort","fei","total"]
hol_,top_,frd,who,cd,go,a_,hal,pul,way,hwa,btf,spd,wor,anw,fort,fei,total=[Q(k,1e6) for k in E_]
EL=math.radians(13); TWO=math.tau; RE=2.95; HW=.80; FR=.37; Z1,Z2=RE,RE/2; LX=.41; YF=-.40; WG=math.radians(63); A0,A1=-math.pi/2+WG,1.5*math.pi-WG      # moon, half the hole, friends, the two starts, lanes; the piece cut out in front is twice WG wide
J,E1=cd+.62,a_+.06; R0=hal-.50; F0,F1=hwa+.62,wor-.42; C4=wor-.14; G0,G1=anw+.05,fei+.30      # falls: start and arrival
FOUR=[(-.52,.50,0,"mint"),(-.173,1.,1,"blue"),(.173,.25,0,"orange"),(.52,.75,1,"pink")]; R4=.30      # lane, start, row in the heap at the end, who
def phase(t):
    """how much of the fall is over: 0 start, 1 in the middle"""
    if t<J: return 0.
    if t<E1: return (t-J)/(E1-J)
    if t<R0: return 1.
    if t<R0+.42: return 1-sm(t,R0,.42)
    if t<F0: return 0.
    if t<C4: return min(1.,(t-F0)/(F1-F0))
    if t<G0: return 0.
    return min(1.,(t-G0)/(G1-G0))
def spot(th,az,r=1.): th,az=math.radians(th),math.radians(az); return np.array([math.sin(th)*math.cos(az),math.sin(th)*math.sin(az),math.cos(th)])*RE*r
def carve(o,tool,name="carved"):
    """o without the closed solid tool; the new faces keep the colour of the tool"""
    k=o.modifiers.new("b","BOOLEAN"); k.operation="DIFFERENCE"; k.object=tool; k.solver="EXACT"; k.material_mode="TRANSFER"; bpy.context.view_layer.update(); g=bpy.context.evaluated_depsgraph_get(); e=bpy.data.meshes.new_from_object(o.evaluated_get(g)); bpy.data.objects.remove(tool); bpy.data.objects.remove(o); return put(bpy.data.objects.new(name,e))
def solid(name,bm,m): d=bpy.data.meshes.new(name); bm.to_mesh(d); bm.free(); d.materials.append(m); return put(bpy.data.objects.new(name,d))
def cheese():
    """the moon: a ball without the piece in front, without the hole, with round eyes"""
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=160,v_segments=96,radius=RE); o=solid("moon",bm,mat("rind","#F7A21F",.55,spec=.3,coat=.15,emit=.05))
    L=9.; o=carve(o,prism("wedge",[(0,0),(L*math.cos(A1),L*math.sin(A1)),(L*math.cos(A0),L*math.sin(A0))],-4,4,mat("paste","#FFD75E",.6,spec=.25,coat=.08,emit=.07),bev=0))
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=96,radius1=HW,radius2=HW,depth=9); o=carve(o,solid("borer",bm,mat("bore","#C66F14",.7,spec=.15,emit=.05)))
    rg=np.random.default_rng(12); H=[]
    def add(c,r):
        if all(np.linalg.norm(c-d)>r+q+.06 for d,q in H): H.append((c,r)); return 1
        return 0
    for s,A in((1,A0),(-1,A1)):
        u=np.array([math.cos(A),math.sin(A),0]); n=np.array([math.sin(A),-math.cos(A),0])*s; k=0
        for lo,hi,num in((.24,.34,5),(.14,.21,9),(.06,.11,16)):
            j=0; i=0
            while j<num and i<4000:
                i+=1; r=rg.uniform(lo,hi); a,z=rg.uniform(HW+.12+r,2.8),rg.uniform(-2.75,2.75)
                if math.hypot(a,z)<RE-.16-r: j+=add(u*a+np.array([0,0,z])+n*.30*r,r)
    for s in(1,-1):
        j=0
        for i in range(3000):
            if j>=15: break
            r=rg.uniform(.10,.27); th=rg.uniform(14,166); az=rg.uniform(7,40); az=math.degrees(A0)+az if s>0 else math.degrees(A1)-az; c=spot(th,az); 
            if math.hypot(c[0],c[1])>HW+r+.15: j+=add(c*(1+.35*r/RE),r)
    bm=bmesh.new(); [bmesh.ops.create_uvsphere(bm,u_segments=30,v_segments=18,radius=r,matrix=Matrix.Translation(c)) for c,r in H]; o=carve(o,solid("eyes",bm,mat("eyec","#E9921B",.6,spec=.2,emit=.05)),"cheese"); return crisp(o,32)
def build():
    global you,frn,four,pl,mou,band
    reset("#2B1763",.72,expo=.36); ob.stars(230,6,26,15,20); lights(1750,540,key=(-7,-12,10),size=7); area("low",(1,-13,-9),(0,0,-1),7,430,"#FFC79A"); cheese()
    z=math.sqrt(RE*RE-HW*HW); az=np.linspace(A0,A1,49); gl=mat("edgem","#FFF4C4",.4,emit=1.3)
    for a in(A0,A1): mesh("edge",*tube([((HW+.005)*math.cos(a),(HW+.005)*math.sin(a),z),((HW+.005)*math.cos(a),(HW+.005)*math.sin(a),-z)],.026,8),gl)
    for s in(1,-1): mesh("rimr",*tube([((HW+.01)*math.cos(a),(HW+.01)*math.sin(a),s*z) for a in az],.045,8),mat("rimm","#FFE9A3",.5,emit=.2))
    # the finish line on the wall of the hole, in the middle
    V=[((HW-.02)*math.cos(a),(HW-.02)*math.sin(a),q) for q in(-.17,0.,.17) for a in az[::2]]; n=len(az[::2]); band=mesh("band",V,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(2) for i in range(n-1)],[mat("bw","#FFFFFF",.5,emit=.35),mat("bb","#10142B",.5)],mi=[(i+j)%2 for j in range(2) for i in range(n-1)],smooth=False)
    you=Friend("blue",0,0,0,FR); frn=Friend("pink",0,0,0,FR,lean=-.28); four=[Friend(c,0,0,0,R4) for *_,c in FOUR]
    w=mat("plank","#FFFFFF",.5,coat=.3,emit=.08); pl=[group("plg",[box("pk",(s*.375,-.02,0),(.75,.66,.075),w,.02),box("hg",(s*.02,-.02,-.03),(.07,.5,.11),mat("hing","#DCE2EC",.3,metal=.8),.02)]) for s in(1,-1)]
    for g,x,zz in zip(pl,(-HW,HW),(Z1,Z2)): g.location=(x,YF,zz-FR-.045)
    mou=put(bpy.data.objects.new("mouse",pets.mouse("#B4BED0",False))); 
def up_friend(f,t,pos,look,mood,blinks,k=1.,on=True):
    f.h.scale=f.m.scale=(1,1,1); [setattr(e[2],"scale",(1,1,1)) for e in f.eyes]; f.pose(t,(0,0,0),look,mood,0.,blinks,on=on); ob.tilt(f,Matrix.Translation(tuple(pos))@Matrix.Scale(k,4))
def pose(t):
    p=phase(t); c=math.cos(p*math.pi/2); last=t>=C4; bl=[1.5,4.1,6.6,9.9,13.2,16.4,19.8,22.5,25.3,28.]; fall=0<p<1
    h1=hop(t,-.20,.46,.62)+hop(t,.42,.40,.34)+(hop(t,top_+.02,.44,.36)+hop(t,top_+.58,.36,.30) if t<cd else 0); h2=hop(t,.05,.42,.30)+(hop(t,frd+.02,.42,.45)+hop(t,frd+.55,.36,.28) if t<cd else 0); joy=sum(hop(t,a_+.30+.42*i,.36,.20) for i in range(3)) if t<R0 else 0
    op=sm(t,J-.03,.16)*(1-sm(t,R0+.30,.14)) if t<F0-.1 else sm(t,F0-.03,.16)
    for i,g in enumerate(pl): g.rotation_euler=(0,(1,-1)[i]*op*math.radians(84),0); [show(o,not last) for o in g.children]
    lk=lambda s: (0,-.9) if fall else (s*.7,.1) if p>=1 else (s*.25,-.9) if who-.1<t<J else (s*.55,-.75)
    up_friend(you,t,(-LX,YF,Z1*c+(h1 if p==0 else joy)),lk(1),-.55 if fall and t<E1 else 1. if not(cd<t<J) else .2,bl,1.,not last); up_friend(frn,t,(LX,YF,Z2*c+(h2 if p==0 else joy)),(.3,.9) if top_<t<frd else lk(-1),-.55 if fall and t<E1 else 1. if not(cd<t<J) else .2,[b+.4 for b in bl],1.,not last)
    for i,(f,(x,z0,row,_)) in enumerate(zip(four,FOUR)):
        r=max(.01,sm(t,C4+.02+.07*i,.22)); u=Z1*z0; z=u*c+row*.50*(1-c)-.25*(1-c); up_friend(f,t,(x,YF,z+(hop(t,C4+.24+.09*i,.36,.16) if p==0 else .025*math.sin(3*t+i)*(p>=1)+hop(t,G1+.25+.1*i,.4,.16))),(0,-.85) if p<1 else (0,-.1),1.,[b+.3*i for b in bl],r,last and r>.02); anchor(f"f{i}",(x,-.3,z))
    q=spot(35,math.degrees(A1)-13,1.0); ch=.06*abs(math.sin(t*9))*(math.sin(t*1.7)>-.2); k=1.85; uz=q/np.linalg.norm(q); uz=uz*.55+np.array([0,0,.45]); uz/=np.linalg.norm(uz); nose=np.array([.55,-1.,.10]); uy=-(nose-uz*(nose@uz)); uy/=np.linalg.norm(uy); ux=np.cross(uy,uz); M=Matrix.Translation(Vector(q*1.0))@Matrix(np.column_stack([ux,uy,uz]).tolist()).to_4x4()@Matrix.Diagonal((k,k*(1-ch),k*(1+ch),1)); mou.matrix_basis=M
    # camera: the whole moon, then its upper half with the start and the middle
    z_=sm(t,.30,1.75); w=7.5*(1-z_)+4.55*z_; az_=.55*(1-z_)+1.42*z_
    if last: w=4.75; az_=1.16-.56*sm(t,G0+.1,1.15)
    b=.05*math.sin(t*.45); A=np.array([0,0,az_]); camera(tuple(A+21.*np.array([math.sin(b)*math.cos(EL),-math.cos(b)*math.cos(EL),math.sin(EL)])),tuple(A),w)
    anchor("me",(-LX,-.3,Z1*c)); anchor("fr",(LX,-.3,Z2*c)); anchor("t1",(-HW,-.3,Z1)); anchor("t2",(HW,-.3,Z2)); anchor("m1",(-HW,-.3,0)); anchor("m2",(HW,-.3,0)); anchor("mid",(0,-.3,0))
if __name__=="__main__": build(); run(pose)
