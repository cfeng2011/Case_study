"""One side of the pencil tip stays wood. A sharpener cuts a cone around the middle of the pencil; here the lead is off centre, so the cone meets it late on one side. Seen from above the lead is a circle beside the middle; the blunt end of the pencil shows the same thing before you buy it."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from pencil import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
TWO=math.tau; H=5.2; AH=.86; TN=.345; RL=.27; EC=.165; CH=AH/math.cos(math.pi/6); HA=1.0/TN      # length, half the flat-to-flat size, slope of the cone, lead, how far it is off centre, depth of the hole in the sharpener
def endcap(y,ec,w,g):
    """the blunt end: wood with the dot, and a white cross through the middle"""
    w=mat("capw","#F2C993",.8,spec=.15); o=[mesh("cap",[(rho(k*TWO/6+1e-9,AH)*math.cos(k*TWO/6),y+.002,rho(k*TWO/6+1e-9,AH)*math.sin(k*TWO/6)) for k in range(6)],[tuple(range(5,-1,-1))],w,smooth=False),mesh("dot",[(ec+RL*math.cos(a),y+.010,RL*math.sin(a)) for a in np.arange(40)/40*TWO],[tuple(range(39,-1,-1))],g,smooth=False)]; return o
def cross(y,k=1.): m=mat("crs","#FF2F45",.5,emit=1.1); return [box("c1",(0,y,0),(1.5*k,.012,.035),m,0),box("c2",(0,y,0),(.035,.012,1.5*k),m,0)]
def sharpener():
    """a see-through block with a hole like a cone (point up), a blade on the sloping front, a screw; the origin is the middle of the hole's bottom"""
    b=mat("acr","#FF5A4F",.08,alpha=.34,spec=.7,coat=.8); d=mat("acr2","#E0392F",.25,coat=.6); st=mat("steel","#DCE2EA",.22,metal=.8,spec=.6); w=1.22; P=[(-1.06,0),(1.02,0),(1.02,3.12),(.02,3.12)]; V=[(x,y,z) for x in(-w,w) for y,z in P]; F=[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]; bl=mesh("bdy",V,F,b,smooth=False)
    ed=[mesh("edg",*tube([V[i],V[j]],.035,8),d) for i,j in((0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7))]; cn=mesh("cav",[(0,0,HA)]+[(math.cos(a),math.sin(a),0) for a in np.arange(64)/64*TWO],[(0,1+k,1+(k+1)%64) for k in range(64)],mat("cavm","#FFE9E0",.15,alpha=.20,spec=.5)); rg=ring("rim",1.0,.045,d,64,10)
    a=math.atan(1.0/HA); pl=box("bld",(0,0,0),(1.25,.05,2.75),st,.012); M=Matrix.Translation((.18,-.53-.045,1.46))@Matrix.Rotation(-a,4,"X"); pl.matrix_basis=M; sc=lathe("scr",[(0,0),(.20,0),(.20,.10),(.15,.13),(0,.13)],mat("brs","#F2B233",.3,metal=.7),32); sc.matrix_basis=M@Matrix.Translation((.05,-.03,.1))@Matrix.Rotation(math.pi/2,4,"X"); sl=box("sls",(0,0,0),(.30,.03,.05),mat("dk","#20242E",.5),0); sl.matrix_basis=M@Matrix.Translation((.05,-.155,.1))@Matrix.Rotation(.5,4,"Y"); return group("shp",[bl,cn,rg,pl,sc,sl]+ed)
def build():
    global P,shp,axis,fr,side,cr,crt,pcs
    room(wall=9.6,frames=False); lights(2500,640,size=5); board(10.4,8.6); box("matt",(0,0,.03),(9.0,6.8,.08),mat("matc","#1F7A5C",.75),.04); w=wood("cedar",sc=(5.,.4,5.)); g=graphite(); pc=lambda n,c:mat(n,c,.32,spec=.5,coat=.5)
    box("cb",(0,9.45,3.2),(10.2,.14,5.4),mat("chb",rough=.9,tex="chalk",rep=(.25,.25)),.02); [box("cf",(x,9.40,z),(ww,.22,hh),mat("wal",rough=.4,tex="walnut",rep=(.5,1.),coat=.4),.05) for x,z,ww,hh in((0,5.95,10.6,.24),(0,.45,10.6,.24),(-5.2,3.2,.24,5.6),(5.2,3.2,.24,5.6))]
    P=Sharp("pn",6,AH,RL,H,pc("pte","#14B8A6"),w,TN,ec=EC); cr=cross(H+.02); [setattr(o,"parent",P.o) for o in endcap(H,EC,w,g)+cr]; crt=cross(-.02,1.5); [setattr(o,"parent",P.o) for o in crt]
    shp=sharpener(); axis=mesh("ax",*tube([(0,0,-2.2),(0,0,1.75)],.028,10),mat("axm","#FFFFFF",.4,emit=2.)); pcs=[]
    for i,(x,c,ec,rt) in enumerate(((-2.35,"#FF7A1A",.20,2.5),(0,"#FFC21F",0.,.4),(2.35,"#3B82F6",.17,-.6))):
        V=[(rho(k*TWO/6+1e-9,AH)*math.cos(k*TWO/6),y,rho(k*TWO/6+1e-9,AH)*math.sin(k*TWO/6)) for k in range(6) for y in(0,-6)]; b=mesh("pb",V,[(2*k,2*((k+1)%6),2*((k+1)%6)+1,2*k+1) for k in range(6)],pc("pb%d"%i,c),smooth=False); pcs.append(group("pc%d"%i,[b]+endcap(0,ec,w,g)+cross(.02,.9)))
    fr=[Friend("pink",-2.85,6.0,.35,1.2),Friend("yellow",2.85,6.0,.35,1.2,lean=-.28)]
def put_(o,at,th,sp): o.matrix_basis=Matrix.Translation(tuple(at))@Matrix.Rotation(th,4,"X")@Matrix.Rotation(sp,4,"Y")
def pose(t):
    sh2,one_,whos,shpn,orpn,a_,dotx,itsp,cone,midl,here,othr,allw,befo,chek,andi,blam=[Q(k) for k in("sh2","one_","whos","shpn","orpn","a_","dotx","itsp","cone","midl","here","othr","allw","befo","chek","andi","blam")]; bl=[1.6,4.2,6.9,9.6,12.7,15.9,19.2,22.3,25.6,28.7]
    # two rounds of sharpening: the tip gets lower, the sharpener sits on it like a hat
    r1=max(0.,min(1.,(t-.20)/.50)); r2=max(0.,min(1.,(t-sh2-.12)/(one_-sh2-.42))); z0=H+.07-.38*r1-.42*r2; spin=.15+12.566*max(0.,min(1.,(t-.18)/.52)); w1=max(1-sm(t,-.06,.28),sm(t,.70,.20)*(1-sm(t,sh2+.02,.20))); s2=.15+12.566+10.*max(0.,min(t,one_-.28)-sh2-.12)
    fin=round((s2-math.pi)/TWO)*TWO+math.pi if False else None
    # afterwards the thin side looks to the left: the lead is off to the right
    e0=.15+12.566+10.*max(0.,one_-.28-sh2-.12); tgt=math.ceil(e0/TWO)*TWO; u=sm(t,one_-.28,.55); sp=(spin if t<sh2+.12 else s2) if t<one_-.28 else e0*(1-u)+tgt*u+.30*math.sin((t-one_-.27)*1.5)*(t>one_+.27)
    fl=sm(t,a_-.05,.60)*(1-sm(t,cone-.35,.55)); two=sm(t,whos-.2,.6)*(1-sm(t,a_-.1,.5)); xp=1.75*two; gone=sm(t,befo-.25,.5)
    if fl>0 or (a_<t<here): sp=tgt+.10*math.sin(t*1.3)*fl
    gr=sm(t,cone+.28,.25)*(1-sm(t,here-.35,.3)); sp+=8.*max(0.,min(t,here-.30)-cone-.35) if t>cone else 0
    if t>here-.3: e1=tgt+8.*(here-.30-cone-.35); t1=math.ceil(e1/TWO)*TWO; v=sm(t,here-.3,.5); sp=e1*(1-v)+t1*v+.34*math.sin((t-othr)*1.5)*(t>othr)
    th=-math.pi/2*(1+fl); at=np.array([xp,3.25*fl,z0*(1-fl)+(2.55)*fl+.9*math.sin(math.pi*fl)-9*gone]); put_(P.o,at,th,sp); P.cut(0.); show(P.g,False); [show(o,fl>.75 and t>a_+.35) for o in cr]; [show(o,here+.35<t<othr-.05) for o in crt]
    # the sharpener
    zs=z0-HA; away=sm(t,one_-.30,.40); pos=np.array([0,0,zs+(1.7 if t>.4 else 3.9)*w1]); side_=np.array([-2.0,-.3,.08]); 
    if t>one_-.3: pos=np.array([0,0,zs])*(1-away)+np.array([-.6,0,zs+5.5])*away
    if t>whos-.35: d=drop(t,shpn-.55,4.,.32); pos=side_+np.array([0,0,d if d<50 else 30.])
    if t>a_-.1: pos=side_+np.array([-4.5*sm(t,a_-.1,.45),0,0])
    if t>cone-.4: k=sm(t,cone-.30,.50); o2=sm(t,here-.42,.40); pos=np.array([-7.*o2,0,zs+4.2*(1-k)+1.5*o2])
    vis=True
    if t>befo-.3: d=drop(t,blam-.15,4.5,.32); vis=d<50; pos=np.array([.0,-3.5,.08+(d if vis else 0)])
    shp.location=tuple(pos); shp.rotation_euler=(0,0,.62 if whos-.35<t<a_+.5 else 1.12 if t<befo-.3 else .55+.25*math.sin((t-blam)*1.2)); shp.scale=(1,1,1) if t<befo-.3 else (.47,)*3; [show(o,vis and not(a_+.4<t<cone-.35) and pos[2]<14) for o in shp.children]
    axis.location=(0,0,z0); show(axis,midl-.1<t<here-.1); axis.scale=(1,1,max(.01,sm(t,midl-.1,.3)))
    # three ends to compare
    for i,o in enumerate(pcs):
        d=drop(t,befo-.05+.17*i,3.6,.32); v=d<50; up=.45*sm(t,andi-.05,.3) if i==1 else 0; o.matrix_basis=Matrix.Translation(((-2.35,0,2.35)[i],-.9-.5*up,AH*.87+.10+(d if v else 0)+up))@Matrix.Rotation(math.pi,4,"Z")@Matrix.Rotation((math.pi/6 if 0 else 0)+(0,math.pi/3,math.pi)[i],4,"Y"); [show(c,v) for c in o.children]; [show(c,v and t>chek+.1+.2*i) for c in o.children if c.name.startswith(("c1","c2"))]
    J=lambda e:sum(hop(t,T_+e,.36,.42) for T_ in(itsp+.1,itsp+.5,blam+.35,blam+.75)); fear=sm(t,one_+.1,.3)*(1-sm(t,itsp,.2)); lk=.2 if t<whos else (-.7 if t<orpn else .6) if t<a_ else 0.
    for i,f in enumerate(fr): s_=1-2*i; f.pose(t,f.p,(lk+.45*s_,-.30 if t<befo else -.6),1.-1.6*fear,J(.1*i),[b+.5*i for b in bl])
    # camera
    zt=sm(t,one_-.30,.6)*(1-sm(t,whos-.25,.6)); ze=sm(t,a_-.05,.65)*(1-sm(t,cone-.35,.6)); zc=sm(t,cone-.25,.6)*(1-sm(t,here-.35,.5)); za=sm(t,here-.35,.6)*(1-sm(t,othr-.30,.6)); zs_=sm(t,othr-.30,.6)*(1-sm(t,befo-.30,.5)); zx=sm(t,befo-.30,.5); z_=zt+ze+zc+za+zs_+zx; r=max(0.,1-z_); el=math.radians(27*r+20*zt+10*ze+24*zc+85*za+17*zs_+24*zx)
    w=math.exp(math.log(7.6-1.9*(1-sm(t,.9,.8))*(t<whos-.5))*r+math.log(3.5)*zt+math.log(4.3)*ze+math.log(6.0)*zc+math.log(3.6)*za+math.log(3.3)*zs_+math.log(8.3)*zx); A=np.array([0,0,2.55])*r+np.array([0,0,z0-.98])*zt+np.array([0,-1.9,2.55])*ze+np.array([0,0,z0-1.35])*zc+np.array([0,0,z0-.5])*za+np.array([0,0,z0-.95])*zs_+np.array([0,-.9,1.25])*zx
    camera(tuple(A+21.*np.array([.02*math.sin(t*.4),-math.cos(el),math.sin(el)])),tuple(A),w)
    M=P.o.matrix_basis; an=lambda n,p: anchor(n,tuple(M@Vector(p))); an("tip",(0,0,0)); anchor("wl",(-.30*TN-.02,-.12,z0-.42)); anchor("wood",(-.26,-.2,z0-.95)); anchor("leadr",(.24,-.2,z0-.80)); anchor("shp",(-2.0,-1.3,1.6)); anchor("pen",(1.75,-.8,2.2)); [anchor("e%d"%i,((-2.35,0,2.35)[i],-.95,AH*.87+.10)) for i in range(3)]; an("dot",(EC,H+.02,0)); anchor("shx",(0,-3.35,1.2))
if __name__=="__main__": build(); run(pose)
