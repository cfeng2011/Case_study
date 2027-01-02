"""The hole in a needle: nobody drills it. A fat pipe is pulled through smaller and smaller rings; the hole shrinks with it and the steel gets longer: 1 yard of 1-inch pipe makes 3.8 miles of 30-gauge needle (81.6 times thinner, 81.6 squared = 6,660 times longer).
Places: x=0 the giant needle and the yard of pipe on a table, x=60 the drawing tower cut open at y=0, x=400 Kilimanjaro (1 unit = 1,282 m)."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party
from giants import *
from bike import Fist
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q_=lambda k,d=0.: B_.get(k,d); E_=["hai","how","oa","ob","oc","cd","go","a_","str_","pul","rng","thi","hol","sm2","sm3","but_","som","lon","lo2","yar","thu","bec","fou","sta","tal","kil","total"]
hai,how,oa,ob_,oc,cd,go,a_,str_,pul,rng,thi,hol,sm2,sm3,but_,som,lon,lo2,yar,thu,bec,fou,sta,tal,kil,total=[Q_(k,1e6+i) for i,k in enumerate(E_)]
FR=.51; XB,XD=60.,400.      # hole : pipe; places
# ---------- the needle
RN,KN,ZN=.86,1.55,4.1       # radius, slope of the tip, height of the middle of the opening
def needle():
    n=96; a=np.arange(n)/n*math.tau; c,s=np.cos(a),np.sin(a); r=RN*FR; rows=[(RN,0*s+1.2),(RN,ZN+KN*RN*s-.05),(RN-.03,ZN+KN*(RN-.03)*s),(r+.03,ZN+KN*(r+.03)*s),(r,ZN+KN*r*s-.05),(r,0*s+1.2)]; V=[(q*c[i],q*s[i],z[i]) for q,z in rows for i in range(n)]; F=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(5) for i in range(n)]
    st=mat("steel","#C9D3E2",.24,metal=.85,coat=.4,emit=.05); o=mesh("needle",V,F,[st,mat("bevel","#F2F6FC",.18,metal=.6,coat=.6,emit=.12),mat("inside","#39445C",.5,metal=.5)],None,[0]*n+[1]*n+[1]*n+[1]*n+[2]*n); crisp(o,30); h=mat("hub","#3E7BFA",.35,coat=.6); return group("needle",[o,lathe("hubl",[(0,0),(1.52,0),(1.56,.06),(1.50,.55),(1.34,.60),(1.30,1.15),(1.12,1.46),(.86,1.50),(0,1.50)],h,72)]+[box("rib",(1.38*math.cos(q),1.38*math.sin(q),.30),(.10,.10,.42),h,.02,2) for q in np.arange(24)/24*math.tau])
def drill_():
    """points down, tip at the origin"""
    n,m=56,90; V=[]; F=[(i*n+q,i*n+(q+1)%n,(i+1)*n+(q+1)%n,(i+1)*n+q) for i in range(m) for q in range(n)]
    for i in range(m+1):
        z=3.2*i/m; R=min(.56,.04+z*1.05)
        for q in range(n): a=q/n*math.tau; k=1-.34*max(0.,math.cos(2*(a-z*2.3)))**3; V.append((R*k*math.cos(a),R*k*math.sin(a),z))
    d=mat("bit","#AEB9CC",.25,metal=.9,coat=.3); y=mat("dry","#FFC21F",.35,coat=.6); k=mat("drk","#2B3550",.4,coat=.5); return group("drill",[mesh("bit",V,F,d),lathe("chk",[(0,3.0),(.62,3.0),(.80,3.35),(.82,3.9),(0,3.9)],k,40),lathe("mot",[(0,3.9),(.98,3.9),(1.10,4.05),(1.10,6.3),(.9,6.6),(0,6.6)],y,48)])
def laser_():
    """shines down along -z, the lamp starts at the origin"""
    w=mat("lsw","#F4F7FF",.35,coat=.6); return group("laser",[lathe("lsb",[(0,.0),(.16,.0),(.20,.05),(.34,.42),(.36,.5),(.36,1.9),(.30,2.0),(0,2.0)],w,36),lathe("lsr",[(.37,.9),(.39,.92),(.39,1.18),(.37,1.2)],mat("lsc","#F2404F",.3,coat=.6),36)])
# ---------- the tower
RS=np.array([1.30,.86,.57,.375,.25]); ZD=np.array([3.6,1.2,-1.2,-3.6]); CO=.42; ZT=12.; ZB=-15.
def R_(z):
    z=np.asarray(z,float); r=np.full(z.shape,RS[0])
    for i,zd in enumerate(ZD): u=np.clip((zd+CO-z)/CO,0,1); r=r+(RS[i+1]-RS[i])*u*u*(3-2*u)
    return r
ZG=np.linspace(ZB,ZT,5401); AG=math.pi*(1-FR*FR)*R_(ZG)**2; PH=np.concatenate([[0],np.cumsum((AG[1:]+AG[:-1])/2*np.diff(ZG))]); Z1=ZD[0]+CO; PH=np.interp(Z1,ZG,PH)-PH      # volume between a height and the entrance of the first ring
phi=lambda z: float(np.interp(z,ZG,PH)); front=lambda w: float(np.interp(-w,-PH,ZG)); A0=math.pi*(1-FR*FR)*RS[0]**2
KT=[a_-.30,str_+.10,pul+.15,sm2+.15,sm3+.15,but_-.05]; KW=[-A0*5.2,-A0*1.1,-.05,phi(ZD[1]+CO),phi(ZD[2]+CO),phi(ZD[3]+CO)]; RATE=2.7
def flow(t): return float(np.interp(t,KT,KW)) if t<KT[-1] else KW[-1]+RATE*(t-KT[-1])
V1=flow(but_+.55); V2=V1+2.5; DV=1.18
def volmat(name,col,dark,rough,metal):
    """steel with thin lines after equal amounts of steel and one orange piece (attribute vol)"""
    m=mat(name,col,rough,metal=metal,coat=.3,emit=.05); T=m.node_tree; b=T.nodes["Principled BSDF"]; at=T.nodes.new("ShaderNodeAttribute"); at.attribute_name="vol"
    def M(op,*x):
        n=T.nodes.new("ShaderNodeMath"); n.operation=op
        for i,v in enumerate(x): T.links.new(v,n.inputs[i]) if hasattr(v,"links") else setattr(n.inputs[i],"default_value",v)
        return n.outputs[0]
    def X(f,a,c):
        n=T.nodes.new("ShaderNodeMix"); n.data_type="RGBA"; T.links.new(f,n.inputs[0])
        for i,v in((6,a),(7,c)): T.links.new(v,n.inputs[i]) if hasattr(v,"links") else setattr(n.inputs[i],"default_value",lin(v))
        return n.outputs[2]
    v=at.outputs["Fac"]; l=M("LESS_THAN",M("FRACT",M("DIVIDE",v,DV)),.13); ch=M("MULTIPLY",M("GREATER_THAN",v,V1),M("LESS_THAN",v,V2)); T.links.new(X(ch,X(l,col,dark),"#FF8A1F"),b.inputs["Base Color"]); return m
class Pipe:
    """the steel cut in half, from its front end up"""
    def __init__(s,N=24,k=190):
        s.N,s.k=N,k; c=s.c=2*N+4; F=[];mi=[]
        for i in range(k-1):
            q=lambda j:(i*c+j,i*c+j+1,(i+1)*c+j+1,(i+1)*c+j)
            for j in range(N-1): F+=[q(j),q(N+j)]; mi+=[0,1]
            F+=[q(2*N),q(2*N+2)]; mi+=[2,2]
        a=np.linspace(0,math.pi,N); s.ca,s.sa=np.cos(a),np.sin(a); s.o=mesh("pipe",np.zeros((k*c,3)).tolist(),F,[volmat("pst","#B9C6DA","#5F6F8C",.28,.75),volmat("pin","#7C8AA6","#46546F",.4,.5),volmat("pcu","#F1F5FC","#8C9AB4",.45,.05)],None,mi); s.o.data.attributes.new("vol","FLOAT","POINT"); crisp(s.o,40)
    def pose(s,w):
        zf=max(ZB+.5,front(w)); z=np.sort(np.concatenate([np.linspace(zf,ZT-.5,s.k-88)]+[np.clip(np.linspace(d-.05,d+CO+.05,22),zf,ZT-.5) for d in ZD]))+np.arange(s.k)*1e-5; R=R_(z); r=R*FR; V=np.zeros((s.k,s.c,3)); N=s.N; V[:,:N,0]=R[:,None]*s.ca; V[:,:N,1]=R[:,None]*s.sa; V[:,N:2*N,0]=r[:,None]*s.ca; V[:,N:2*N,1]=r[:,None]*s.sa; V[:,2*N,0],V[:,2*N+1,0],V[:,2*N+2,0],V[:,2*N+3,0]=-R,-r,r,R; V[:,:,2]=z[:,None]; V[:,:,0]+=XB
        move(s.o,V.reshape(-1,3)); s.o.data.attributes["vol"].data.foreach_set("value",np.repeat(w-np.interp(z,ZG,PH),s.c).astype(np.float32)); s.o.data.update(); return zf
def die(i,col,col2):
    """ring i, cut in half, with an eye on each side of the hole"""
    z=ZD[i]; W=(2.62,2.30,2.02,1.80)[i]; a,b=RS[i],RS[i+1]; p=[(a*1.10+.10,z+.68),(a+.012,z+CO),(a+.012,z+CO)]+[(float(R_(z+CO-q*CO))+.012,z+CO-q*CO) for q in np.linspace(.1,1,10)]+[(b+.012,z-.10),(b+.09,z-.36),(W-.10,z-.36),(W,z-.26),(W,z+.58),(W-.10,z+.68)]
    m=mat("die"+col,col,.42,coat=.5); k=len(p); q=np.linspace(0,math.pi,40); V=[(XB+r*math.cos(w),r*math.sin(w),h) for w in q for r,h in p]; F=[(u*k+j,u*k+(j+1)%k,(u+1)*k+(j+1)%k,(u+1)*k+j) for u in range(39) for j in range(k)]; o=[crisp(mesh("dr",V,F,m),35)]; f=mat("dief"+col2,col2,.5,coat=.35)
    for g in(1,-1): o.append(mesh("dc",[(XB+g*r,-.004,h) for r,h in p],[tuple(range(k))],f,smooth=False))
    G=group("die",o); g=((a+W)/2+.10); e=Eyes(G,Matrix.Translation((XB,-.02,z+.17))@Matrix.Scale(.80,4),gap=g/.80,wide=.001); return G,e
# ---------- Kilimanjaro
HK,HT=5895/1282.,6092/1282.; KX,KY,TX=1.35,4.,-3.05
def kili():
    rg=np.random.default_rng(5); n,m=84,26; V=[]; F=[]; ph=rg.uniform(0,6.28,6)
    for i in range(m):
        u=i/(m-1); r=.50+3.55*u**1.12; h=HK*(1-u)**.86
        for q in range(n): a=q/n*math.tau; w=1+u*(.10*math.sin(3*a+ph[0])+.06*math.sin(7*a+ph[1])+.035*math.sin(13*a+ph[2])); V.append((KX+r*w*math.cos(a),KY+r*w*math.sin(a),h*(1+.0*u)+(.10*rg.uniform(-1,1)*min(1,3*u)*(1-u) if i else -.03*abs(math.sin(2*a+1)))))
    V.append((KX,KY,HK-.10)); k=len(V)-1; F=[(k,q,(q+1)%n) for q in range(n)]; sn=[.66+.07*math.sin(5*a+1)+.06*math.sin(9*a+2)+.05*math.sin(17*a) for a in np.arange(n)/n*math.tau]; mi=[0]*n
    for i in range(m-1):
        for q in range(n): z=(V[i*n+q][2]+V[(i+1)*n+q][2])/2/HK; F.append((i*n+q,(i+1)*n+q,(i+1)*n+(q+1)%n,i*n+(q+1)%n)); mi.append(0 if z>sn[q] else (1 if z>.30+.06*math.sin(6*q/n*math.tau) else 2))
    return mesh("kili",V,F,[mat("ksn","#FFFFFF",.7,emit=.10),mat("kro","#7E5F78",.9),mat("kgr","#57A046",.9)],None,mi)
def acacia(x,y,h):
    t=mat("act","#7A5236",.85); l=mat("acl","#3F8F35",.9); return [mesh("at",*tube([(x,y,0),(x+.03*h,y,.45*h),(x-.02*h,y,.80*h)],.035*h,8),t),mesh("ab",*tube([(x+.03*h,y,.45*h),(x+.22*h,y,.80*h)],.025*h,8),t),ball("al",(x+.02*h,y,.88*h),.42*h,l,26,(1.15,.9,.26)),ball("al",(x+.26*h,y-.05*h,.80*h),.26*h,l,22,(1.15,.9,.26))]
def cloud_(): m=mat("cloudw","#FFFFFF",1.,emit=.45); return group("cloud",[ball("cl",(dx*.3,dy*.3,dz*.3),r*.3,m,26,(1.2,.8,.8)) for dx,dy,dz,r in((0,0,0,1.),(1.0,.1,-.12,.75),(-1.0,-.1,-.15,.72),(.45,-.2,.42,.68),(-.45,.1,.35,.6))])
def build():
    global sky,nd,ne,hrs,dr_,lz,beam,spot,fp,mi_,og,pipe,dies,rope,nose,yd,hand,top_,ntube,cls,yel,gre
    party.RX=-.22; room(z=-3.4,wall=9.,frames=False); board(11.5,8.6); sky=Sky(); lights(1850,640)
    nd=needle(); ne=Eyes(nd,Matrix.Translation((0,-RN-.02,2.30))@Matrix.Scale(.92,4),gap=.42,mouth=-.60,wide=.28); hm=mat("hair","#F0B23E",.45,coat=.35,emit=.10); hrs=[]
    for g in(-1,1): u=np.linspace(0,1,40); hrs.append(mesh("hair",*tube(np.stack([g*.205+g*.95*np.clip(u-.35,0,1)**2*1.6+.06*np.sin(u*9+g),-.10-.5*np.clip(u-.3,0,1)**2,ZN-1.0+5.6*u],1),.195,16),hm))
    dr_=drill_(); lz=laser_(); beam=lathe("beam",[(0,0),(.055,0),(.055,1),(0,1)],mat("beamm","#FF2B3A",.5,emit=5.),12); spot=ball("spot",(0,0,0),.20,mat("spotm","#FFD0C8",.5,emit=6.),20); o=mat("ste2","#DCE6F4",.22,metal=.70,coat=.5,emit=.10); r=.44; fp=lathe("fat",[(r*FR,-1),(r,-1),(r,1),(r*FR,1),(r*FR,-1)],o,48); crisp(fp,40)
    box("wallT",(0,9.18,18),(48,.4,17),mat("wall"),0,uvs=.14); mi_=Friend("mint",-2.6,-2.1,.84,.84,hat=None); og=Friend("orange",2.6,-2.1,.84,.84,hat=None)
    # the tower
    box("wallB",(XB,6.2,0),(44,.4,60),mat("wall"),0,uvs=.14); area("bk",(XB-7,-11,9),(XB,0,1.5),6,1700,"#FFF0DA"); area("bf",(XB+9,-11,2),(XB,0,-1),8,760,"#CFE0FF"); area("bl",(XB-5,-10,-7),(XB,0,-4),6,620,"#FFE9D0"); cols=[("#2F7BFF","#7DB2FF"),("#E9A800","#FFD76A"),("#2FA84F","#8EE29A"),("#D9437E","#FF9CC4")]; dies=[die(i,*c) for i,c in enumerate(cols)]; pl=mat("pole","#AEB9CC",.3,metal=.8,coat=.3); [mesh("pole",*tube([(XB+g*1.50,.75,-16),(XB+g*1.50,.75,12)],.13,14),pl) for g in(-1,1)]
    pipe=Pipe(); rope=lathe("rope",[(0,-30),(.055,-30),(.055,0),(0,0)],mat("rope","#F2404F",.8),12); nose=lathe("nose",[(0,-1.0),(.16,-.92),(.55,-.42),(1.0,0.),(1.0,.05),(0,.05)],mat("nosem","#F2404F",.35,coat=.6),48)
    # one yard of pipe
    yd=lathe("yard",[(.135*FR,0),(.135,0),(.135,9.72),(.135*FR,9.72),(.135*FR,0)],mat("ste3","#FF8A1F",.28,metal=.35,coat=.5,emit=.10),40); crisp(yd,40); hand=Fist("#FF5FA2"); w=mat("glove"); q=[mesh("th",*tube([(.62,-.10,1.62),(1.15,-.16,1.50),(1.98,-.10,1.42)],[.30,.28,.27],20),w),ball("tk",(1.98,-.10,1.42),.27,w,24)]; [setattr(x,"parent",hand.g) for x in q]
    # Kilimanjaro
    area("dk",(XD-15,-20,24),(XD,3,2),8,9800,"#FFE9C8"); area("df",(XD+20,-18,8),(XD,3,1),12,2300,"#BFD8FF"); area("du",(XD+2,-14,-9),(XD,3,-1),8,900,"#FFD9B0"); rg=np.random.default_rng(9); pr=[(5.45,0),(5.60,-.10),(5.55,-.30),(5.0,-.62),(4.1,-1.05),(3.1,-1.60),(2.0,-2.2),(.9,-2.75),(0,-3.0)]; n=72; V=[(0,0,0)]; F=[]
    for k,(q,z) in enumerate(pr): V+=[((q*(1+(.10*rg.uniform(-1,1) if 1<k<8 else .018*math.sin(5*a)+.012*math.sin(11*a))))*math.cos(a),q*.86*math.sin(a),z+(.10*rg.uniform(-1,1) if 2<k<8 else 0)) for a in np.arange(n)/n*math.tau]
    F=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+k*n+i,1+(k+1)*n+i,1+(k+1)*n+(i+1)%n,1+k*n+(i+1)%n) for k in range(8) for i in range(n)]; isl=mesh("island",V,F,[mat("savm","#E2B04A",.95),mat("soil","#9A5B38",.95),mat("soil2","#7A452C",.95)],None,[0]*n+[0]*n+[1 if k<3 else 2 for k in range(1,8) for _ in range(n)]); crisp(isl,30); isl.location=(XD+.45,2.9,0); k=kili(); k.location=(XD,0,0)
    for x,y,h in((-3.9,1.4,1.05),(-1.7,-.6,.85),(4.3,.4,1.15),(.9,-1.1,.75),(2.6,-.7,.62),(-2.5,.5,.55),(-4.4,3.9,.8)):
        for o_ in acacia(x,y,h): o_.location.x+=XD
    ntube=lathe("ntube",[(0,0),(.075,0),(.075,1),(0,1)],mat("ntm","#FF7A12",.3,coat=.5,emit=.35),16); cls=[cloud_() for _ in range(4)]; yel=Friend("yellow",XD+KX-1.02,KY-.98,3.62,.37); gre=Friend("green",XD-3.05,.9,.30,.30)
def key_(t,K):
    """smooth way through (time, values)"""
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<=b: u=min(1,max(0,(t-a)/max(1e-6,b-a))); u=u*u*(3-2*u); return [lerp(p,q,u) for p,q in zip(x,y)]
    return K[-1][1]
def at_(p,d,roll=0.):
    """frame at p whose z axis points along d"""
    return Matrix.Translation(Vector(p))@Vector(d).to_track_quat("Z","Y").to_matrix().to_4x4()@Matrix.Rotation(roll,4,"Z")
def tip(t): return HT*sm(t,bec-.02,1.75)**1.15
def pose(t):
    A,B,C,D=t<a_-.08,a_-.08<=t<yar-.06,yar-.06<=t<bec-.08,t>=bec-.08; J=.04*math.sin(t*55)
    if A or C: sky.pose(lin("#5A6E9C")[:3],lin("#5A6E9C")[:3],1.,0.,.5,("#5A6E9C",.80))
    elif B: sky.pose(lin("#5A6E9C")[:3],lin("#5A6E9C")[:3],1.,0.,.5,("#5A6E9C",.95))
    else: sky.pose(lin("#7CC4FF")[:3],lin("#1C6FDD")[:3],1.,-.12,.34,("#BBD8FF",.62))
    # the question
    vis(nd,A); wb=oa+.32<t<ob_-.05
    if A:
        nd.matrix_world=Matrix.Translation((J*.5*wb,0,0)); ne.pose((.55*math.sin(t*1.7),.9) if t<oa else ((.7,.9) if t<ob_ else ((-.8,.9) if t<oc else (.0,-.9))),oh=(t<.9) or (oa<t<oc),closed=(1.9<t<2.0) or (6.6<t<6.7),on=True,sad=oa+.5<t<ob_)
    for i,h in enumerate(hrs): show(h,A and t<oa+.25); u=1-sm(t,-.9+.12*i,hai+1.15); v=sm(t,oa-.35,.5); h.matrix_world=Matrix.Translation((.10*u*(1 if i else -1),0,4.3*u+7.5*v))@Matrix.Rotation(.05*math.sin(t*3+i),4,"Z")
    p1=Vector((.0,-.30,ZN-.10)); d=Vector((.60,-.42,.74)).normalized(); g=sm(t,oa-.10,.38)*(1-sm(t,ob_-.12,.3)); vis(dr_,A and g>.01); dr_.matrix_world=at_(p1+d*(.62+4.6*(1-g)+.07*abs(math.sin(t*21))*(g>.97)),d,-t*26)
    d=Vector((-.62,-.42,.76)).normalized(); g=sm(t,ob_-.10,.32)*(1-sm(t,oc+.02,.3)); L=2.5+2.8*(1-g); on=A and ob_+.20<t<oc+.05; vis(lz,A and g>.01); lz.matrix_world=at_(p1+d*L,d); show(beam,on); beam.matrix_world=at_(p1,d)@Matrix.Diagonal((1,1,L,1)); show(spot,on); spot.location=p1; spot.scale=[1.+.22*math.sin(t*47)]*3
    k=sm(t,oc+.50,.45)*(1-sm(t,a_+5,.1)); pu=(.10*max(0,math.sin((t-oc)*7.5))) if t>oc+.5 else 0.; ln=1.72+.62*k+pu; th=math.sqrt(1.72/ln); show(fp,A); fp.matrix_world=Matrix.Translation((0,-2.75,.43))@Matrix.Rotation(-.30,4,"Z")@Matrix.Rotation(math.pi/2,4,"Y")@Matrix.Diagonal((th,th,ln*1.18,1)); X=ln+.28; up=lambda f:.16*abs(math.sin(t*3.3+f))*(t<oc); bl=(1.3,4.1,7.2)
    lk=(0,.9) if t<oc else (0,-.2); mi_.pose(t,(-X,-1.45,.84),look=(.75,lk[1]) if t<oc else (.9,-.1),mood=.9 if t<oa else .3,up=up(0),blinks=bl,turn=.25,on=A); og.pose(t,(X,-1.85,.84),look=(-.75,lk[1]) if t<oc else (-.9,-.1),mood=.9 if t<oa else .3,up=up(1.4),blinks=tuple(b+.5 for b in bl),turn=-.25,on=A)
    # the tower
    w=flow(t); zf=pipe.pose(w) if B else 0.; show(pipe.o,B); R=float(R_(zf)) if B else 1.; show(nose,B and zf>ZB+1); show(rope,B and zf>ZB+1); nose.matrix_world=Matrix.Translation((XB,-.0,zf))@Matrix.Diagonal((R*.99,R*.99,.75*R+.1,1)); rope.matrix_world=Matrix.Translation((XB,-.0,zf-.70*R))
    for i,(G,e) in enumerate(dies):
        vis(G,B)
        if B: z=ZD[i]; sq=zf<z+CO+.02; G.matrix_world=Matrix.Translation((.018*math.sin(t*38+i*2)*sq*(t<yar),0,0)); e.pose((0,1.) if zf>z+1.0 else (0,-.5+.3*math.sin(t*2+i)),closed=((t+i*.37)%2.4)<.11,on=True); show(e.s,False); show(e.f,False); show(e.o,False)
    # one yard
    show(yd,C); hand.pose((0,0,0),0.,C and t>thu-.55,1); g=sm(t,thu-.50,.4); hand.g.matrix_world=Matrix.Translation((-.42-3.*(1-g),-.05,2.35))@Matrix.Scale(.5,4)@Matrix.Rotation(-math.pi/2,4,"Y")@Matrix.Translation((-1.0,.10,-1.48)); [show(x,C and t>thu-.55) for x in hand.g.children]
    if C: mi_.pose(t,(-2.35,-.9,.84),look=(.7,.8),mood=1.,up=.2*abs(math.sin(t*4)),turn=.2,on=True); og.pose(t,(2.1,-.6,.84),look=(-.7,.8),mood=1.,up=.2*abs(math.sin(t*4+1)),turn=-.2,on=True)
    # Kilimanjaro
    h=tip(t) if D else 0.; show(ntube,D and h>.01); ntube.matrix_world=Matrix.Translation((XD+TX,KY,0))@Matrix.Diagonal((1,1,max(.01,h),1)); hp=hop(t,fou+.35,.3,.4)+hop(t,kil-.1,.28,.4)+hop(t,kil+.5,.2,.35)
    for i,c in enumerate(cls): vis(c,D); x,y,z,s_=((-4.4,8.5,2.9,1.0),(4.5,1.5,2.6,.9),(-.6,-3.5,-3.6,1.2),(4.4,-1.,-2.3,.8))[i]; c.matrix_world=Matrix.Translation((XD+x+.13*(t-bec)*(1 if i%2 else -1),y,z))@Matrix.Scale(s_,4)
    tp=Vector((XD+TX,KY,h)); yel.pose(t,look=yel.see(tp) if D else (0,0),mood=1. if h<HK*.97 else .2,up=hp,blinks=(bec+.9,sta+1.3),turn=-.45,on=D); gre.pose(t,look=(.45,min(1.,h*.5)),mood=1.,up=hop(t,bec+.25,.18,.35),on=D)
    # camera
    if A: el,az=math.radians(17),.10-.05*sm(t,0,7); W=7.7-.35*sm(t,0,1.3)+.25*sm(t,oa-.1,.6); to=Vector((0,0,2.02)); D0=24
    elif B: tz,W=key_(t,[(a_-.08,(4.9,7.8)),(pul+.3,(4.0,6.5)),(thi+.2,(3.75,5.9)),(sm2-.1,(3.7,5.9)),(sm2+.75,(1.6,6.1)),(sm3+.1,(1.2,6.1)),(sm3+.9,(-1.9,6.3)),(but_-.05,(-2.0,6.3)),(but_+.9,(.9,9.9)),(yar,(.5,10.1))]); el,az=math.radians(7),.16; to=Vector((XB,0,tz)); D0=26
    elif C: u=sm(t,thu-.45,.60); el,az=math.radians(7),.0; to=Vector((lerp(0.,-.05,u),0,lerp(5.15,2.85,u))); W=lerp(9.5,3.5,u); D0=24
    else: u=sm(t,bec,1.7); el,az=math.radians(9),.0; to=Vector((XD-lerp(1.5,-.10,u),KY,lerp(1.3,2.15,u))); W=lerp(6.6,10.3,u)+.25*sm(t,sta,2.5); D0=46
    dv=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el))); camera(tuple(to+dv*D0),tuple(to),W); bpy.context.scene.camera.data.clip_end=900
    if A: anchor("hole",(0,-.2,ZN)); anchor("fat",(0,-2.1,.43))
    if B:
        for n,z in(("u",ZD[0]+1.55),("v",ZD[0]-1.05)): r=float(R_(z)); anchor(n+"l",(XB-r,0,z)); anchor(n+"r",(XB+r,0,z)); anchor(n+"hl",(XB-r*FR,0,z)); anchor(n+"hr",(XB+r*FR,0,z))
        anchor("nose",(XB,0,zf))
    if C: anchor("y0",(-.75,0,0)); anchor("y1",(-.75,0,9.72)); anchor("th",(-.42,0,2.9)); anchor("pi",(0,0,2.9))
    if D: anchor("tip",tuple(tp)); anchor("sum",(XD+KX,KY,HK))
if __name__=="__main__": build(); run(pose)
