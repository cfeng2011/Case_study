"""A piece of paper folded in half 42 times would be 440,000 km thick and go past the Moon. Four places: the blanket on the lawn (the folding), the Moon (the answer), the zoom (every fold the tower doubles and the world around it shrinks: everything has its true size against the tower, only plane, satellite, Earth and Moon at the end are drawn bigger), the galaxy (so long is the strip one would need)."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
import party; party.RX=-.42
from party import *
from onebox import globe
from space import station
from fold import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["half","times","howt","cd","go","a_","pas","dbl","sev","fin","fou","you","twe","mil","thi","spa","fort","moo","prob","strp","gal","total"]
half,times,howt,cd,go,a_,pas,dbl,sev,fin,fou,you,twe,mil,thi,spa,fort,moo,prob,strp,gal,total=[Q(k,1e6) for k in E_]
TAU=math.tau; XL,XM,XG=400.,700.,1000.; RE=6.371e6; BB=dict(sev=sev,fou=fou,twe=twe,thi=thi,fort=fort,moo=moo)
T1=[-.05,.66,1.20,1.68,2.08,2.42,2.72,2.98,3.22,3.44,3.64,3.82,3.99,4.15,4.30]; T2=[dbl-.02,dbl+.40,dbl+.76]; CM,CT,CL,CG=a_-.08,dbl-.14,sev-.50,prob-.14
H0=.035; A0,B0=7.0,4.6
def world(col,st): b=bpy.context.scene.world.node_tree.nodes["Background"]; b.inputs[0].default_value=lin(col) if isinstance(col,str) else (*col,1); b.inputs[1].default_value=st
def mixc(c,d,u): a,b=lin(c),lin(d); return tuple(a[i]*(1-u)+b[i]*u for i in range(3))
def paper(k): return mat("pap%d"%(k%2),"#FFFFFF" if k%2 else "#FFD95E",.85,"plines",spec=.15,emit=.10)
def ubox(name,m): return box(name,(0,0,0),(1,1,1),m,0,uvs=1.,smooth=False)
def put3(o,M,on=True): o.matrix_basis=M; show(o,on)
Z0=.055      # the blanket
S3=lambda x,y,z: Matrix.Diagonal((x,y,z,1.)); Tr=lambda x,y,z: Matrix.Translation((x,y,z))
class Sheet:
    """a sheet lying on the ground that is folded in half again and again: first the half really turns over, after five folds the pile only gets twice as high"""
    def __init__(s): w=mat("papw","#FFFFFF",.85,"plines",spec=.15,emit=.22); s.o=[ubox("fa%d"%i,w) for i in range(2)]; s.b=[ubox("fb%d"%i,paper(i)) for i in range(16)]
    def pose(s,t,T,on=True):
        """returns the height of the pile and how wide it is"""
        a,b,h=A0,B0,H0; [show(o,False) for o in s.o+s.b]; k=sum(x<=t for x in T); top=h
        if not on: return 0,0
        for i in range(k):
            d=(.42,.38,.34,.30,.28)[min(i,4)]; u=min(1.,(t-T[i])/d); v=sm(u,0,1); last=i==k-1
            if i<5:
                x=i%2==0
                if last and u<1:
                    ph=-math.pi*v
                    if x: sh=a/4*v; put3(s.o[0],Tr(-a/4+sh,0,Z0+h/2)@S3(a/2,b,h)); put3(s.o[1],Tr(sh,0,Z0+h)@Matrix.Rotation(ph,4,"Y")@Tr(a/4,0,-h/2)@S3(a/2,b,h))
                    else: sh=-b/4*v; put3(s.o[0],Tr(0,b/4+sh,Z0+h/2)@S3(a,b/2,h)); put3(s.o[1],Tr(0,sh,Z0+h)@Matrix.Rotation(ph,4,"X")@Tr(0,-b/4,-h/2)@S3(a,b/2,h))
                    return Z0+h*(1+v),a
                a,b,h=(a/2,b,2*h) if x else (a,b/2,2*h); top=h
            else:
                g=min(1.,u); g=1+2.2*(g-1)**3+1.2*(g-1)**2; z=h*(1+g) if last else 2*h; put3(s.b[i],Tr(0,0,Z0+(h+z)/2)@S3(a,b,z-h)); h*=2; top=z
        if k<=5: put3(s.o[0],Tr(0,0,Z0+h/2)@S3(a,b,h))
        else: h5=H0*32; put3(s.b[0],Tr(0,0,Z0+h5/2)@S3(a,b,h5))
        return Z0+top,a
def gingham(name,n=12,m=10,q=.75,h=.05):
    V=[(i*q-n*q/2,j*q-m*q/2,h) for i in range(n+1) for j in range(m+1)]; F=[]; mi=[]
    for i in range(n):
        for j in range(m): F.append((i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1)); mi.append(i%2+j%2)
    return mesh(name,V,F,[mat("gi0","#F2404F",.9,sheen=.2),mat("gi1","#FF98A4",.9,sheen=.2),mat("gi2","#FFF4F0",.9,sheen=.2)],None,mi,smooth=False)
def cloud(k=1.): m=mat("cloudw","#FFFFFF",1.,emit=.35); return group("cloud",[ball("cl",(dx*k,dy*k,dz*k),r*k,m,26,(1.2,.8,.8)) for dx,dy,dz,r in((0,0,0,1.),(1.0,.1,-.12,.75),(-1.0,-.1,-.15,.72),(.45,-.2,.42,.68),(-.45,.1,.35,.6))])
def tree(c="#3F9B4F"): l=mat("tl"+c,c,.85); return group("tree",[lathe("tr",[(0,0),(.20,0),(.15,1.5),(0,1.5)],mat("trunk","#7A5236",.85),12)]+[ball("lv",(x,y,z),r,l,24) for x,y,z,r in((0,0,2.2,1.05),(.6,.1,1.8,.75),(-.6,-.1,1.85,.78))])      # 3.25 high
def house():
    c=mat("hw","#FFF1D6",.7); f=mat("hr","#F2404F",.5,coat=.3); w,d,h=1.5,1.2,.95; x,y=w/2+.12,d/2+.12; V=[(-x,-y,h-.03),(x,-y,h-.03),(x,y,h-.03),(-x,y,h-.03),(-x+.12,0,h+.75),(x-.12,0,h+.75)]
    return group("house",[box("bd",(0,0,h/2),(w,d,h),c,.02,2),mesh("rf",V,[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(3,2,1,0)],f,smooth=False),box("dr",(0,-d/2-.01,.28),(.28,.04,.56),mat("door","#8A4B2D",.5),.01,2),box("ch",(.42,.2,h+.60),(.18,.18,.50),mat("chm","#C9826B",.8),.01,2)]+[box("wn",(x_,-d/2-.01,.55),(.28,.04,.30),mat("winb","#8FD8FF",.15,coat=.8,emit=.25),.01,2) for x_ in(-.48,.48)])      # 1.8 high
def block(): w=mat("bw","#F0B45A",.7); g=mat("winb"); return group("block",[box("bb",(0,0,1.5),(1.3,1.,3.),w,.02,2),box("bt",(0,0,3.05),(1.4,1.1,.10),mat("bt","#C77F2E",.7),.01,2)]+[box("bwn",(-.42+.42*i,-.505,.45+.5*j),(.24,.03,.28),g,0) for i in range(3) for j in range(5)])      # 3.1 high
def skyscraper():
    """the tallest building of the world, height 1"""
    m=mat("sky1","#B9C7DC",.25,metal=.55,spec=.6,coat=.3); d=mat("sky2","#6F86AD",.3,metal=.5); o=[]; z=0
    for i,(r,h) in enumerate(((.085,.16),(.075,.13),(.065,.12),(.055,.11),(.045,.10),(.036,.09),(.026,.08),(.017,.08),(.008,.13))):
        o.append(lathe("sk",[(0,z),(r,z),(r,z+h),(0,z+h)],m,24)); o+=[lathe("sb",[(r*.5,z+h*q),(r*1.03,z+h*q),(r*1.03,z+h*q+.006),(r*.5,z+h*q+.006)],d,24) for q in(.25,.5,.75,.97)] if i<7 else []; z+=h
        if i<4: o+=[lathe("sw",[(0,z-h-.0001),(r*.62,z-h-.0001),(r*.62,z-h*.25),(0,z-h*.25)],m,18) for _ in(0,)]; o[-1].location=(r*.9*(1 if i%2 else -1),-.02,0)
    return group("skyscr",[crisp(q,40) for q in o])
def mountain(seed=1):
    rg=np.random.default_rng(seed); n=9; R=[1.25,.92,.60,.30,0.]; Z=[0,.24,.50,.76,1.]; V=[(r*(1+rg.uniform(-.16,.16))*math.cos(TAU*(i+.5*(k%2))/n),r*(1+rg.uniform(-.16,.16))*math.sin(TAU*(i+.5*(k%2))/n),z+rg.uniform(-.04,.04)*(0<k<4)) for k,(r,z) in enumerate(zip(R,Z)) for i in range(n)]; F=[]; mi=[]
    for k in range(4):
        for i in range(n): a,b,c,d=k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i; F+=[(a,b,d),(b,c,d)]; mi+=[int(k>=2),int(k>=2)]
    return group("mount",[mesh("mo",V,F,[mat("rock","#7B8AA8",.9),mat("snow","#FFFFFF",.8)],None,mi,smooth=False)])
def plane():
    w=mat("plw","#FFFFFF",.35,coat=.4); r=mat("plr","#F2404F",.4,coat=.4); b=lathe("fus",[(0,-1.5),(.10,-1.46),(.19,-1.2),(.21,-.8),(.21,.7),(.14,1.2),(.05,1.5),(0,1.52)],w,24); b.rotation_euler=(0,math.pi/2,0)
    o=[b,prism("wing",[(-.35,0),(.30,0),(.75,-1.5),(.50,-1.5)],-.03,.03,w,w,bev=.01),prism("wing2",[(-.35,0),(.50,1.5),(.75,1.5),(.30,0)],-.03,.03,w,w,bev=.01),slab("fin",[(1.0,.1),(1.5,.1),(1.62,.72),(1.38,.72)],.05,r,0)]; return group("plane",o)
def prop(g,hm,hn,side,gap,y=0.,n0=-9,n1=99,low=0.): return dict(g=g,ni=NI(hm),hn=hn,side=side,gap=gap,y=y,n0=n0,n1=n1,low=low)
def build():
    global W,sheet,pk,mint,yel,blu,bands,glove,props,cap,capm,capf,capc,earth,atmo,mo2,starsL,moon,towM,earthM,gala,ribbon,roll,helm,clT
    lo=lambda: set(bpy.context.scene.objects); W={}; k=lo(); z0=garden(lambda x,y:0.,11.,40); [show(o,True) for o in bpy.data.objects]; [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.split(".")[0] in("pl","pm") and abs(o.location.x)<5.2 and abs(o.location.y)<4.3]
    gingham("blanket"); clT=[cloud(1.9) for _ in range(5)]; W["T"]={o for o in lo()-k if o.type!="LIGHT"}; sheet=Sheet()
    # the friends are everywhere
    pk=Friend("pink",3.1,2.9,.60,.62,hat=None); yel=Friend("yellow",-3.2,3.1,.60,.62,hat=None); mint=Friend("mint",0,0,0,.5,hat=None); blu=Friend("blue",0,0,0,1.,hat=None); helm=ball("helm",(0,0,0),1.,mat("helm","#CFE6FF",.04,spec=.6,coat=1.,alpha=.10),48)
    # the zoom
    k=lo(); bands=[ubox("ba%d"%i,paper(i)) for i in range(44)]; glove=Glove("#3D8BFF",long=.12); props=[prop(glove.g,.0128,.37,1,.0,-.1,n1=10.6)]; bl=gingham("bl2",h=.0004); props.append(prop(group("blg",[bl]),2.6,7.5,0,0))
    props+=[prop(blu.h,1.63,2.,1,.0)]; GC=("#3F9B4F","#55AE55","#2F8750")
    props+=[prop(tree(GC[i%3]),h,3.25,s_,g,y) for i,(h,s_,g,y) in enumerate(((6.,-1,2.2,3.),(7.5,-1,5.0,7.),(5.,1,4.6,5.),(8.,1,7.5,9.),(6.,-1,7.,4.)))]+[prop(house(),7.5,1.8,1,.9,1.2),prop(block(),42.,3.1,-1,.9,.8),prop(block(),30.,3.1,-1,2.9,1.8),prop(block(),55.,3.1,1,1.5,1.6),prop(skyscraper(),828.,1.,-1,.06),prop(block(),120.,3.1,1,2.2,3.),prop(block(),150.,3.1,1,4.4,4.)]
    props+=[prop(mountain(i),h,1.,s_,g,y) for i,(h,s_,g,y) in enumerate(((8849.,-1,1.45,1.9),(5200.,1,1.55,1.6),(6400.,1,3.2,3.0),(4300.,-1,4.0,2.6),(3800.,1,5.6,2.4)))]+[prop(cloud(),600.,1.5,s_,g,y,low=z) for s_,g,y,z in((-1,1.5,2.4,1250.),(1,1.3,2.8,1750.),(1,3.9,3.,1050.),(-1,4.3,3.4,1900.),(1,5.6,4.,2300.))]
    props+=[prop(plane(),1500.,1.2,1,1.3,-.5,low=10500.,n1=31),prop(station(1.),130e3,2.4,1,1.0,-.3,low=400e3,n1=37),prop(station(1.),3.2e6,2.4,-1,1.1,-.3,low=20.2e6,n1=42)]
    capm=mat("earthcap","#FFFFFF",.75,"earth",spec=.15); T_=capm.node_tree; im=[n for n in T_.nodes if n.type=="TEX_IMAGE"][0]; bs=T_.nodes["Principled BSDF"]; capc=T_.nodes.new("ShaderNodeMix"); capc.data_type="RGBA"; capc.inputs[7].default_value=lin("#6DB556"); T_.links.new(im.outputs[0],capc.inputs[6]); T_.links.new(capc.outputs[2],bs.inputs["Base Color"])
    V=np.zeros((1+NR*NA,3)); F=[(0,1+i,1+(i+1)%NA) for i in range(NA)]+[(1+j*NA+i,1+(j+1)*NA+i,1+(j+1)*NA+(i+1)%NA,1+j*NA+(i+1)%NA) for j in range(NR-1) for i in range(NA)]; capf=np.concatenate([np.array(f) for f in F]); cap=mesh("cap",V,F,capm,np.zeros((len(capf),2))); em=mat("earthm","#FFFFFF",.55,"earth",spec=.3,coat=.2,emit=.06); earth=globe(1.,em,144); atmo=ball("atmo",(0,0,0),1.,mat("atmo","#4FA8FF",.9,emit=.8,alpha=.15),96); mo2=globe(1.,mat("moonm","#FFFFFF",.9,"w_moon",spec=.1,emit=.05)); rg=np.random.default_rng(4); st=mat("star","#FFFFFF",.5,emit=3.); starsL=[ball("star",(XL+rg.uniform(-13,13),45,rg.uniform(-12,26)),float(rg.choice([.04,.06,.09])),st,8) for _ in range(170)]; fl=area("flL",(XL+9,-15,7),(XL,0,3),9,900,"#DDE6FF"); W["L"]=lo()-k-set(body_(blu))
    # the Moon
    k=lo(); moon=globe(2.,mat("moonm"),128); moon.location=(XM-1.95,0,-.75); towM=box("towM",(0,0,.5),(1,1,1),mat("papl","#FFFFFF",.85,"plines",(1,1),spec=.15),0,uvs=1.,smooth=False); towM.data.transform(Matrix.Translation((0,0,0))); [setattr(u,"uv",(u.uv[0],u.uv[1]*30)) for u in towM.data.uv_layers[0].data]; earthM=globe(2.1,em,72); earthM.location=(XM+3.,60,-19.6); earthM.rotation_euler=(.9,0,-.6); [ball("star",(XM+rg.uniform(-30,30),70,rg.uniform(-44,44)),float(rg.choice([.10,.15,.22])),st,8) for _ in range(190)]; area("flM",(XM+7,-12,-2),(XM,0,0),8,420,"#9DB8FF"); W["M"]=lo()-k
    # the galaxy
    k=lo(); gm=mat("gala","#000000",1.,"galaxy",spec=0.); T_=gm.node_tree; im=[n for n in T_.nodes if n.type=="TEX_IMAGE"][0]; bs=T_.nodes["Principled BSDF"]; [T_.links.remove(l) for l in list(bs.inputs["Base Color"].links)]; bs.inputs["Base Color"].default_value=(0,0,0,1); T_.links.new(im.outputs[0],bs.inputs["Emission Color"]); bs.inputs["Emission Strength"].default_value=1.; a=np.arange(96)/96*TAU; RG=4.55
    gala=mesh("gal",[(RG*math.cos(q),RG*math.sin(q),0) for q in a],[tuple(range(96))],gm,[(.5+.5*math.cos(q),.5+.5*math.sin(q)) for q in a],smooth=False); gala.location=(XG,0,0); tw=mat("tp","#FFFFFF",.9,emit=.42); ribbon=box("rib",(0,0,0),(1,.62,.03),tw,0); roll=group("roll",[lathe("ro",[(.30,-.33),(1.,-.33),(1.,.33),(.30,.33)],tw,48),lathe("rc",[(.30,-.335),(.30,.335),(.24,.335),(.24,-.335)],mat("karton","#B98A5A",.9),32)]+[box("rl",(.62*math.cos(q),.62*math.sin(q),.332),(.5,.03,.01),mat("rln","#C9CEDA",.9),0) for q in(0.,2.1,4.2)]); [setattr(o,"rotation_euler",(0,0,q)) for o,q in zip(roll.children[2:],(0.,2.1,4.2))]
    [ball("star",(XG+rg.uniform(-9,9),rg.uniform(4,26),rg.uniform(-9,-1)),float(rg.choice([.03,.045,.06])),st,8) for _ in range(150)]; area("keyG",(XG-6,-12,13),(XG,-2,0),7,900,"#FFF1DE"); W["G"]=lo()-k
    bpy.context.view_layer.update()
NA,NR=96,46
def body_(f): return [f.h,f.m]+[e for g in f.eyes for e in g[:3]]
def size1(f): [setattr(o,"scale",(1,1,1)) for o in body_(f)]
def rotE():
    """turns the globe so that the place LA, LO is on top and south looks at the camera"""
    la,lo_=math.radians(39.),math.radians(-97.); up=Vector((math.cos(la)*math.cos(lo_),math.cos(la)*math.sin(lo_),math.sin(la))); ea=Vector((-math.sin(lo_),math.cos(lo_),0)); no=up.cross(ea); return Matrix((ea,no,up))
RO=rotE()
def ground(n,R):
    """the surface around the foot of the tower as a cap of the globe with radius R (in picture units), colors from the map of the Earth"""
    rm=min(.985*R,3*math.sqrt(8.4*R)); r=np.r_[0,np.repeat(rm*(np.arange(1,NR+1)/NR)**1.6,NA)]; a=np.r_[0,np.tile(np.arange(NA)/NA*TAU,NR)]; x,y=r*np.cos(a),r*np.sin(a); z=-(r*r)/(R+np.sqrt(np.maximum(R*R-r*r,0))); move(cap,np.stack([x,y,z],1)); g=np.stack([x/R,y/R,1+z/R],1)@np.array(RO); uv=np.stack([(np.arctan2(g[:,1],g[:,0])/TAU+.5),np.arcsin(np.clip(g[:,2],-1,1))/math.pi+.5],1); cap.data.uv_layers[0].data.foreach_set("uv",uv[capf].astype(np.float32).ravel()); capc.inputs[0].default_value=1-sm(n,20.,6.); cap.location=(XL+XT(n),0,0)
SKY=((20,"#8ED2FF"),(24,"#58ADF2"),(26.3,"#2B6FD0"),(28.3,"#12347C"),(30,"#070B22"),(99,"#070B22"))
def skyc(n):
    if n<=20: return lin(SKY[0][1])[:3]
    for (a,c),(b,d) in zip(SKY,SKY[1:]):
        if n<=b: return mixc(c,d,(n-a)/(b-a))
def pose(t):
    w="T" if t<CM or CT<=t<CL else "M" if t<CT else "L" if t<CG else "G"; bl=[1.5,4.9,8.1,11.9,15.3,18.9,21.5,24.8]
    for q,S_ in W.items(): [show(o,q==w) for o in S_ if o.type!="EMPTY"]
    [size1(f) for f in(pk,blu)]; sec=w=="T" and t>=CT; top,wd=sheet.pose(t,T2 if sec else T1,w=="T"); [f.pose(t,f.p,on=False) for f in(pk,yel,mint,blu)]; show(helm,False); cam=bpy.context.scene.camera; joy=lambda T_,d=.36,h=.5: hop(t,T_,d,h)
    if w=="T":
        world("#9CD2FF",.80); party.RX=-.42; J=T1[4]+.30      # pink jumps onto the pile
        if sec: pk.pose(t,pk.p,(-.5,-.8),1.,sum(joy(x+.05,.30,.45) for x in T2),bl)
        elif t<J+.34: u=sm(t,J-.04,.38); p=np.array(pk.p)*(1-u)+np.array([0,0,top+.60])*u; p[2]+=1.9*math.sin(math.pi*u); pk.pose(t,tuple(p),(-.5,-.8),1.,sum(joy(x+.06,.30,.35) for x in T1[:4]),bl)
        else: pk.pose(t,(0,0,top+.60),(.3*math.sin(t*9),-1.),-.4,.16*abs(math.sin(t*16)),bl)
        yel.pose(t,yel.p,(.5,-.8) if t<2.4 or sec else (.5,1.),1. if t<2.5 or sec else -.1,sum(joy(x+.10,.30,.35) for x in(T2 if sec else T1[:4])),[x+.4 for x in bl])
        for o,p in zip(clT,((-3.6,6,25),(3.9,3,29),(-1.4,-1.5,34),(4.4,9,20),(-6.,10,19))): o.location=(p[0]+.25*t,p[1],p[2])
        if sec or t<2.5: q=0.
        else: q=sm(t,2.5,1.45)
        el=math.radians(31); A=np.array([0,.25,.55]); p0=A+20*np.array([0,-math.cos(el),math.sin(el)]); p1=np.array([.6*math.sin(t*.7)*q,-11.,1.1]); P_=p0*(1-q)+p1*q; A1=np.array([0,0,1.1+11*math.tan(math.radians(39+1.5*(t-4)))]); Z=A*(1-q)+A1*q; f_=(8.7-.25*sm(t,0,1.3))/20*(1-q)+.80*q; camera(tuple(P_),tuple(Z),f_*float(np.linalg.norm(Z-P_))); bpy.context.scene.camera.data.clip_end=3000
        anchor("pile",(0,-wd*0-.0,top)); anchor("sheet",(0,-2.3,0)); [anchor("h%d"%i,(0,0,z)) for i,z in enumerate((6,11,17,24))]
    elif w=="M":
        world("#070A1B",.9); party.RX=-.10; E=Vector((XM+3.,60,-17.6)); P_=Vector((XM+.98,-5,1.62)); u=(t-a_+.02)/.62; u=max(.02,1-(1-min(u,1))**3)+(.012*math.sin((u-1)*9)*math.exp(-3*(u-1)) if u>1 else 0); d=(P_-E); L_=d.length*u; d.normalize(); M=Matrix.Translation(E)@d.to_track_quat("Z","X").to_matrix().to_4x4()@Matrix.Translation((0,0,L_/2))@S3(.62,.62,L_); towM.matrix_basis=M; tp=E+d*L_; H=tp+d*.50; pk.pose(t,tuple(H),(-.6,-.9) if t>a_+.6 else (0,1.),1.,0,bl,on=u>.3); mp=Vector(moon.location)+Vector((-.25,-.55,2.35)); mint.pose(t,tuple(mp),(1.,.5) if t>pas+.1 else (.9,-.6),-.6 if t<pas+1. else 1.,joy(pas+.14,.42,.55)+joy(pas+1.25,.34,.3),bl); moon.rotation_euler=(.10,0,-1.9+.06*t); sm_=1+.02*t
        show(helm,u>.3); helm.location=pk.at; helm.scale=(.80,)*3; earthM.rotation_euler=(.9,0,-.6+.05*t); camera((XM,-13.,0),(XM,0,0),9.2-.18*(t-a_)); bpy.context.scene.camera.data.clip_end=400; anchor("moon",tuple(moon.location)); anchor("pk",tuple(H)); anchor("earth",tuple(earthM.location)); anchor("mint",tuple(mp))
    elif w=="L":
        n=nf(t,BB); H_=HP(n); wt=WT(n); xt=XL+XT(n); k=H_/(1e-4*2**n); R=RE*k; party.RX=-.05; world(skyc(n),.80); dark=sm(n,27,3.)
        for j,o in enumerate(bands):
            z0=H_*2**(j-1-n) if j else 0.; z1=min(H_,H_*2.**(j-n)); on=z1-z0>.010 and z0<H_; put3(o,Tr(xt,0,(z0+z1)/2)@S3(wt,wt,max(1e-4,z1-z0)),on)
        for p in props:
            s_=H_*2**(p["ni"]-n)/p["hn"]; on=p["n0"]<=n<=p["n1"] and .012<s_*p["hn"]<4000 and R>60*(p["low"]==0 or p["hn"]!=1.5); G=p["g"]; lw=p["low"]*k; on=on and lw<14
            if G is glove.g:
                show_=on; [show(o,on) for o in G.children]; G.rotation_mode="XYZ"; slide=.9*(1-sm(t,sev-.1,.45)); G.matrix_basis=Tr(xt+wt/2+.04+slide*3+0*s_,-.1*s_,.185*s_+.02)@Matrix.Rotation(math.pi/2,4,"Y")@Matrix.Rotation(math.pi,4,"Z")@Matrix.Scale(s_,4)@Tr(0,0,glove.long); anchor("finger",(xt+wt/2+1.6,-.5,.37*s_)); continue
            if G is blu.h:
                r_=s_*1.; on=on and 11.8<n<17.5; f=blu; [show(o,on) for o in body_(f)]
                if on and r_<9:
                    f.pose(t,(xt+wt/2+r_*1.15,-.1,r_),(-.9,.75),1.,0.,bl); K_=Tr(*f.at)@Matrix.Scale(r_/f.r,4)@Tr(*(-np.array(f.at))); [setattr(o,"matrix_basis",K_@o.matrix_basis) for o in body_(f)]; anchor("blue",(xt+wt/2+r_*1.15,-.1,2.1*r_))
                else: [show(o,False) for o in body_(f)]
                continue
            G.scale=(s_,)*3; x=xt+p["side"]*(wt/2+p["gap"]*s_+(.11 if p["ni"]>22.9 and p["hn"]==1. and p["ni"]<23 else 0)*s_); y=p["y"]*s_; G.location=(x,y,max(lw,0)+(-(x-xt)**2/(2*R) if R<1e6 else 0)+(.02 if p["hn"]==7.5 else 0)); [show(o,on) for o in G.children]
            if p["hn"]==1. and 22.9<p["ni"]<23: anchor("sky",(x,0,s_))
            if p["low"]==400e3: G.rotation_euler=(.25,.2,.35)
            if p["low"]==20.2e6: G.rotation_euler=(.25,-.3,-.35)
            if p["low"]==10500.: G.rotation_euler=(.1,0,math.radians(-12))
        big=n>=33.; show(cap,not big); show(earth,big); show(atmo,n>28.5)
        if not big: ground(n,R)
        Rp=max(R,.62) if big else R; c=(xt,0,-Rp); earth.matrix_basis=Tr(*c)@RO.to_4x4()@Matrix.Scale(Rp,4); atmo.location=c; atmo.scale=(Rp*(1+min(.02,.9/Rp) if Rp>2 else Rp*1.05/Rp),)*3
        mz=H_*(384.4e6/439.8046e6)*2.**(42-n); mr=.40; on=mz<16; show(mo2,on); mo2.matrix_basis=Tr(xt-1.35,0,mz)@Matrix.Rotation(-1.9,4,"Z")@Matrix.Scale(mr,4); anchor("moon2",(xt-1.35,0,mz)); [show(o,n>27.5) for o in starsL]; show([o for o in W["L"] if o.name.startswith("flL")][0],n>26)
        r=.50+.0*n; nod=sum(.10*math.sin(math.pi*min(1,max(0,(t-T_)/.3))) for T_ in(sev+.12,fou+.42,twe+.5,thi+.42,moo+.05)); pk.pose(t,(xt,-.02,H_+r+.02+nod),(.35*math.sin(t*1.3),-1.) if n<41 else (-.9,-.6),1. if n<13 or n>41.5 else -.25,0.,bl); K_=Tr(*pk.at)@Matrix.Scale(r/pk.r,4)@Tr(*(-np.array(pk.at))); [setattr(o,"matrix_basis",K_@o.matrix_basis) for o in body_(pk)]; hs=sm(n,28.3,1.); show(helm,hs>.02); helm.location=pk.at; helm.scale=(r*1.34*max(.02,hs),)*3
        anchor("top",(xt,0,H_)); anchor("topr",(xt+wt/2,0,H_)); anchor("topl",(xt-wt/2,0,H_)); anchor("foot",(xt,0,0)); anchor("half",(xt+wt/2,0,H_/2)); anchor("line",(xt,0,H_*100e3/107374.)); q=sm(n,7.3,4.5); wide=7.3*(1-q)+9.2*q-.10*sm(t,CL,1.); Z=np.array([XL,0,1.55*(1-q)+(3.45-.42*sm(n,33,5.))*q]); el=math.radians(5.5*(1-q)+1.6*q); camera(tuple(Z+26*np.array([0,-math.cos(el),math.sin(el)])),tuple(Z),wide); bpy.context.scene.camera.data.clip_end=20000
    else:
        world("#070A1B",.9); party.RX=-.62; gala.rotation_euler=(0,0,.05*(t-prob)); t0,t1=strp+.10,gal+.95; u=sm(t,t0,t1-t0); x0,x1=-4.45,4.45; x=x0+(x1-x0)*u; rr=.80-.42*u; on=t>t0-.30; z=drop(t,t0-.55,4.,.30); z=0 if z>50 else z; show(ribbon,t>t0); ribbon.matrix_basis=Tr(XG+(x0+x)/2,-.15,.06)@S3(max(.01,x-x0),1,1); [show(o,t>t0-.55) for o in roll.children]; roll.matrix_basis=Tr(XG+x,-.15,.07+rr+z)@Matrix.Rotation(math.pi/2,4,"X")@Matrix.Rotation(-(x-x0)/.6,4,"Z")@S3(rr,rr,1.); pk.pose(t,(XG-1.5,-5.1,.55),((x+1.5)/5,.9),-.5 if t<t1+.2 else -.9,0,bl); yel.pose(t,(XG+1.5,-5.1,.55),((x-1.5)/5,.9),-.2,joy(t1+.1,.34,.4),bl); el=math.radians(40); Z=np.array([XG,-1.65,.5]); camera(tuple(Z+26*np.array([.02*math.sin(t*.5),-math.cos(el),math.sin(el)])),tuple(Z),10.0-.15*sm(t,CG,1.)); bpy.context.scene.camera.data.clip_end=400
        anchor("s0",(XG+x0,-.15,.1)); anchor("s1",(XG+x1,-.15,.1)); anchor("gal",(XG,0,0)); anchor("rol",(XG+x,-.15,.1+2*rr))
if __name__=="__main__": build(); run(pose)
