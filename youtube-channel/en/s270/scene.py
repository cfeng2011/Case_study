"""Dominoes that grow by half: number 1 is 5 mm tall, number 29 is as tall as the Empire State Building, number 43 reaches space.
The row is the same picture at every scale: domino k stands 1.468 of its heights away from the middle. The camera never moves; instead the world shrinks by v(t) steps of 1.5 (v = the number of the domino that is 3.2 units tall). Everything else (pea, mug, door, house, statue, tower) has its real size in metres.
How a domino leans on the next one is computed: its top edge touches the back of the next (gap .5, thickness .156 of its height)."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party
from giants import *
from space import Astro
from onebox import tilt,body
sys.path.insert(0,D_); from row import Row
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q_=lambda k,d=0.: B_.get(k,d); E_=["each","half","howm","tiny","toem","oa","ob","oc","cd","go","a_","nsx","door","ntw","hous","ntf","stat","lbty","ntn","empi","grow","just","mor","spac","total"]
each,half,howm,tiny,toem,oa,ob,oc,cd,go,a_,nsx,door,ntw,hous,ntf,stat,lbty,ntn,empi,grow,just,mor,spac,total=[Q_(k,1e6) for k in E_]
H0=3.2; TAU_,GAP=.156,.5; DD=GAP+1.5*TAU_; KP=DD/.5; PHI=math.radians(44); Rv=Vector((math.cos(PHI),math.sin(PHI),0)); Nv=Vector((-math.sin(PHI),math.cos(PHI),0)); O0=Vector((-2.75,-2.45,0)); POOL=24
COLS=["#F2404F","#FF8A2B","#FFC93C","#3CCB6C","#22C3C9","#3E7BFA","#8B5CF6","#FF6FB5"]
hh=lambda k:.005*1.5**(k-1)      # height of domino k in metres
R_=Row({k:Q_(k,1e6+i) for i,k in enumerate(E_)}); CH,CA,HIT,FL,v_of,n_of=R_.CH,R_.CA,R_.HIT,R_.FL,R_.v,R_.n
def kmax(t): return 29 if t<R_.POP else 43
def fl(u): return .42*u+.58*u*u
def build():
    global pool,nums,qm,gr,sky,pea,mug_,pen,bb,dor,mint,hs,trs,lib,libe,esb,esbe,bld,cl1,cl2,mt,ast,glv,stars,sunl,qs
    party.RX=-.24; reset("#DDEBFF",.8,expo=.12); sunl=sun("sun",(.42,.66,-.74),3.0,5,"#FFF1DC"); sky=Sky(); gr=Ground(O0.x,O0.y)
    pool=[]; white=mat("nw","#FFFFFF",.4,emit=.25); dark=mat("nd","#3A2A10",.5); L0=Matrix(((0,1,0,-TAU_),(-1,0,0,0),(0,0,1,.79),(0,0,0,1)))
    for j in range(POOL):
        c=COLS[j%8]; o=box("dom",(0,0,0),(TAU_,.5,1.),mat("dm"+c,c,.28,spec=.5,coat=.6,emit=.10),.030,4); o.data.transform(Matrix.Translation((-TAU_/2,0,.5))); ln=box("line",(-TAU_-.001,0,.455),(.006,.40,.014),dark if j%8==2 else white,0); ln.parent=o; e=Eyes(o,L0@Matrix.Scale(.245,4)); pool.append((o,ln,e))
    Ln=Matrix(((0,0,-1,-TAU_-.003),(-1,0,0,-.045),(0,1,0,.235),(0,0,0,1))); nums={}
    for k in range(1,44): q=number(str(k),dark if k%8==2 else white,.34,.23); q.parent=pool[k%POOL][0]; q.matrix_basis=Ln; nums[k]=q
    qm=number("?",white); qm.parent=pool[29%POOL][0]; qm.matrix_basis=Ln; qs=[]
    pea=Friend("green",0,0,0,1.,hat=None); mug_=mug("#22A6C9"); pen=pencil_(); bb=beachball("bb",.5); dor=doorframe(); mint=Friend("mint",0,0,0,1.,hat=None); trs=[tree_(c) for c in("#3F9B4F","#57B04A","#2F8F57","#63B84F")]; hs=house_(); lib,libe=statue(); esb,esbe=empire(); cl1=[cloud_() for _ in range(5)]; cl2=[cloud_() for _ in range(4)]; mt=mountain_()
    rg=np.random.default_rng(4); bld=[]; bc=["#F6C177","#F2998E","#9AD0EC","#C5B4F0","#A8DDB5","#F7E2A8"]
    for i in range(-9,10):
        for j in range(-1,15):
            x,y=84.*i,84.*j; q=Vector((x,y,0)); al,la=q.dot(Rv),q.dot(Nv); hw=.25*al/KP+52
            if abs(la)<hw+40 or (la<0 and y<420) or math.hypot(x,y)<150 or math.hypot(x,y)>960 or rg.random()>.50 or (-90<x<230 and y<600 and la>0): continue
            h=float(rg.uniform(45,210))*(1.15 if y>600 else .8); w=float(rg.uniform(40,58)); c=bc[int(rg.integers(6))]; b=box("bld",(0,0,.5),(w/84.,w/84.,h/84.),mat("bd"+c,c,.75,"esb",(1.,1.),spec=.2),0,uvs=1.6); b.location=(0,0,0); b.data.transform(Matrix.Translation((0,0,h/168.))); g=group("bl",[b]); bld.append((g,(x,y)))
    ast=Astro("yellow",-2.5,-6.2,6.0,.40,"#FF8A3C"); glv=Glove(); W_=[q for q in glv.g.children if q.data.materials[0].name.startswith('glove')]; fu=fused(W_,mat('glove')); [bpy.data.objects.remove(q) for q in W_]; fu.parent=glv.g; S_=[sph((float(150*math.sin(a)*math.cos(e)),float(150*math.cos(a)*math.cos(e)),float(150*math.sin(e))),float(rg.choice([.16,.24,.36])),n=6,m=4) for a,e in zip(rg.uniform(-.6,.6,260),rg.uniform(-.25,.75,260))]; stars=mesh("stars",*merge(S_),mat("star","#FFFFFF",.5,emit=4.))
def pencil_():
    y=mat("pcy","#FFC21F",.4,coat=.4); o=[lathe("pb",[(0,.10),(.018,.10),(.018,.92),(0,.92)],y,6),lathe("pt",[(0,0),(.0035,.018),(.0,.018)],mat("pupil"),12),lathe("pw",[(.0035,.018),(.018,.10)],mat("pcw","#F0CFA0",.7),24),lathe("pf",[(.0185,.915),(.0185,.955),(0,.955)],mat("chrome","#DDE4EE",.2,metal=.9),20),lathe("pe",[(.018,.955),(.018,.99),(.012,1.0),(0,1.0)],mat("era","#FF8FB0",.8),20)]; return group("pencil",[crisp(q,30) for q in o])
def tree_(c): l=mat("tl"+c,c,.85); return group("tree",[lathe("tr",[(0,0),(.062,0),(.046,.46),(0,.46)],mat("trunk","#7A5236",.85),12)]+[ball("lv",(x,y,z),r,l,24) for x,y,z,r in((0,0,.68,.32),(.18,.03,.55,.23),(-.18,-.03,.57,.24))])      # 1 high
def house_():
    """1 high, looks to -y"""
    c=mat("hw","#FFF1D6",.7); f=mat("hr","#F2404F",.5,coat=.3); g=mat("winb","#8FD8FF",.15,coat=.8,emit=.25); w,d,h=.90,.70,.56; x,y=w/2+.06,d/2+.06; V=[(-x,-y,h-.02),(x,-y,h-.02),(x,y,h-.02),(-x,y,h-.02),(-x+.07,0,1.),(x-.07,0,1.)]
    return group("house",[box("bd",(0,0,h/2),(w,d,h),c,.01,2),mesh("rf",V,[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(3,2,1,0)],f,smooth=False),box("dr",(0,-d/2-.005,.13),(.13,.02,.26),mat("door","#8A4B2D",.5),.005,2),box("ch",(.26,.12,.90),(.09,.09,.24),mat("chm","#C9826B",.8),.005,2)]+[box("wn",(x_,-d/2-.005,z),(.14,.02,.13),g,.005,2) for x_,z in((-.29,.42),(.29,.42),(-.29,.17),(.29,.17),(0,.42))])
def cloud_(): m=mat("cloudw","#FFFFFF",1.,emit=.45); return group("cloud",[ball("cl",(dx*.3,dy*.3,dz*.3),r*.3,m,26,(1.2,.8,.8)) for dx,dy,dz,r in((0,0,0,1.),(1.0,.1,-.12,.75),(-1.0,-.1,-.15,.72),(.45,-.2,.42,.68),(-.45,.1,.35,.6))])
def mountain_():
    rg=np.random.default_rng(3); n,m=40,13; V=[(0,0,1.)]; F=[]
    for i in range(1,m):
        r=(i/(m-1))**1.25*1.25
        for q in range(n): a=q/n*math.tau; k=1+.16*math.sin(5*a+1)+.10*math.sin(9*a+2.1); V.append((r*k*math.cos(a),r*k*math.sin(a),max(0,1-(i/(m-1))**.82)+.05*rg.uniform(-1,1)*(i<m-1)))
    F=[(0,1+q,1+(q+1)%n) for q in range(n)]+[(1+(i-1)*n+q,1+i*n+q,1+i*n+(q+1)%n,1+(i-1)*n+(q+1)%n) for i in range(1,m-1) for q in range(n)]; z=np.array(V)[:,2]; mi=[0 if np.mean([z[j] for j in f])>.52 else 1 for f in F]
    return group("mount",[mesh("mt",V,F,[mat("snow","#FFFFFF",.8,emit=.15),mat("rock","#8C97AE",.9)],None,mi,smooth=False)])
def fresh(f):
    for o in body(f): o.scale=(1,1,1)
def setg(g,M,on): vis(g,on); g.matrix_world=M
mixf=lambda a,b,u:tuple(x+(y-x)*u for x,y in zip(a,b))
LC=lambda h:lin(h)[:3]
def pose(t):
    v=v_of(t); n=n_of(t); mpu=hh(v)/H0; km=kmax(t); ans=t>=CA; K0=int(n); T=lambda p,s,r=0.: Matrix.Translation(p)@Matrix.Rotation(r,4,"Z")@Matrix.Scale(s,4)
    O=O0+Vector((1.75*(1-sm(v,2.2,4.5)),0,0)); gr.o.location=(O.x,O.y,0)
    # sky, light, ground
    sp=sm(v,35.5,5.5); hz=mixf(LC("#8FD4FF"),LC("#76BEFF"),sm(v,31,5)); hz=mixf(hz,LC("#4FB0FF"),sp); up_=mixf(LC("#0F7BF0"),LC("#1148B0"),sm(v,31,6)); up_=mixf(up_,LC("#030613"),sp); fogp=1.05+.2*sp
    dip=0. if v<33 else -math.sqrt(2*6.0*mpu/6.371e6); sky.pose(hz,up_,fogp,z0=-.01+dip,w=lerp(.55,.15,sp),light=("#DDEBFF",lerp(.82,.36,sp))); sunl.data.energy=lerp(3.0,3.9,sp)
    gr.pose(mpu,hz,fogp,34,150,clear=sm(v,33,4)); show(stars,sp>.45)
    # the row
    used=set(); lo=max(1,int(math.ceil(v))-14); hi=min(km,int(v)+9); th={}
    if n>0:
        lim=43 if t>=R_.POP else 29; k=min(K0,lim); th[k]=math.radians(30)*fl(n-K0) if K0<lim or n-K0<.999 else 0.
        if K0>=lim: dt=t-(spac+.12 if lim==43 else .98); th[k]=math.radians(4.5)*math.exp(-1.6*max(0,dt))*math.sin(9*max(0,dt))
        for q in range(k-1,0,-1): f=th[q+1]; th[q]=f+math.asin(max(-1,min(1,DD*math.cos(f)-1.5*TAU_)))
    for k in range(lo,hi+1):
        o,ln,e=pool[k%POOL]; used.add(k%POOL); h=H0*1.5**(k-v); p=O+Rv*(KP*h); z=0.; a=th.get(k,0.); gz=1.
        if km==43 and k>29 and t<just+1.2: q=R_.POP+.10*(k-30); gz=max(.001,min(1.,(t-q)/.28)); gz=gz*gz*(3-2*gz)*(1+.12*math.sin(gz*math.pi)); 
        if not ans and t>CH: z=h*(hop(t,tiny-.02,.30,.34)+hop(t,tiny+.30,.26,.22))*(k==1)+h*hop(t,half-.05+.24*(k-1),.24,.13)*(t<howm)+h*sum(hop(t,q+.075*(k-22),.30,.10) for q in (oa+.1,oc+.3,cd+.15,cd+1.1) if k>17)*(t>FL[1])
        if ans and t<HIT: z=0
        o.matrix_world=Matrix.Translation((p.x,p.y,z))@Matrix.Rotation(PHI,4,"Z")@Matrix.Rotation(a,4,"Y")@Matrix.Diagonal((h,h,h*gz,1)); on=h>.02 and gz>.01; show(o,on); show(ln,on and h>.15)
        for k_ in nums:
            if k_%POOL==k%POOL: show(nums[k_],on and ans and k_==k and h>.15)
        if k==29: show(qm,on and not ans and h>.3)
        near=0<k-n<2.3 and n>0; down=a>.10; bl=((t*.9+k*.37)%3.1)<.13
        if k==43 and n>=42.5: look,oh,cl=((-.5,.5) if t>spac+.5 else (-.3,-.9)),t<spac+.5,bl and t>spac+.6
        elif n>0: look,oh,cl=((-.8,-.55) if near else (-.3,-.6) if not down else (0,.3)),near or (down and a<.9),a>.95 or (bl and not near and not down)
        else: look,oh,cl=((.35*math.sin(t*1.7+k),-.15) if k>1 else (-.55,.75) if t<tiny else (0,.1)),False,bl
        e.pose(look,oh,cl,on and h>.10)
        top=Vector((p.x,p.y,z))+(Matrix.Rotation(PHI,3,"Z")@Matrix.Rotation(a,3,"Y")@Vector((-TAU_/2,0,1.)))*h; anchor("n%d"%k,tuple(top)); anchor("b%d"%k,tuple(Vector((p.x,p.y,z))+Rv*(-TAU_*h)))
    for j,(o,ln,e) in enumerate(pool):
        if j not in used: show(o,False); show(ln,False); e.pose(on=False); [show(nums[k_],False) for k_ in nums if k_%POOL==j]; (29%POOL==j) and show(qm,False)
    # what gives the scale, in metres
    def ctx(g,size,at,r=0.,v0=-9,v1=99,zz=0.): s=size/mpu; on=v0<v<v1 and .04<s<90; setg(g,T(O+Vector((at[0]/mpu,at[1]/mpu,zz/mpu)),max(s,1e-4),r),on); return s,on
    P=lambda k,a,b:tuple((Rv*a+Nv*b)*hh(k))[:2]
    s=.0039/mpu; q=P(1,1.00,1.28); c=O+Vector((q[0]/mpu,q[1]/mpu,0)); on=s>.06; fresh(pea); pea.pose(t,(0,0,0),(.75,-.55) if t<howm or ans else (.75,-.6),1.,0,blinks=(2.2,4.1,a_+.9),on=on); tilt(pea,T(c+Vector((0,0,s)),s)); anchor("pea",tuple(c+Vector((0,0,2*s))))
    ctx(mug_,.085,(-.070,.40),-.35,-9,16); ctx(bb,.24,(-.05,1.50),t*.0,-9,19,zz=.12)
    al=rad(118); s=.19/mpu; on=v<14 and s<140; vis(pen,on); pen.matrix_world=Matrix.Translation(O+Vector((-.020/mpu,.022/mpu,.0032/mpu)))@Matrix.Rotation(al,4,"Z")@Matrix.Rotation(math.pi/2,4,"Y")@Matrix.Scale(s,4)
    q=P(16,1.05,.92); ctx(dor,2.03,q,-.12,11,23); c=O+Vector((q[0]/mpu,q[1]/mpu,0)); s=.43/mpu; c2=c+Vector((-.78/mpu,-.62/mpu,s)); on=.05<s<9; look=(.8,.35); fresh(mint); mint.pose(t,(0,0,hop(t,door+.25,.3,.5)+hop(t,door+.62,.3,.35)),look,1.,0,blinks=(nsx+.5,ntw+.3),on=on); tilt(mint,T(c2,s)); anchor("door",tuple(c+Vector((0,0,2.1/mpu))))
    for g,(k,a,b,h_) in zip(trs,((18,.75,2.1,5.5),(20,2.5,1.5,8.),(20,.55,2.0,7.),(21,1.9,1.5,9.))): ctx(g,h_,P(k,a,b),.5*a,14,26)
    ctx(hs,9.4,P(20,1.30,1.05),-.10,14,27); q=P(20,1.30,1.05); anchor("house",tuple(O+Vector((q[0]/mpu,q[1]/mpu,9.6/mpu))))
    q=P(25,.98,.66); ctx(lib,93.,q,-.10,19,33); near=ans and n>24.2; libe.pose((.75,-.25) if near else (.5,-.3),near and n>24.9,((t*.7)%2.9)<.12,lib.children[0].hide_render==False); anchor("lib",tuple(O+Vector((q[0]/mpu,q[1]/mpu,94/mpu))))
    q=P(29,1.02,.60); ctx(esb,443.,q,-.12,18,38); ho=t<CH or (ans and n>28.2); esbe.pose((.85,-.3) if ho else (.6*math.sin(t*1.5),-.2),ho,n<27.2 and ans and t<just or ((t*.8+1)%3.3)<.12,esb.children[0].hide_render==False); anchor("esb",tuple(O+Vector((q[0]/mpu,q[1]/mpu,443/mpu)))); anchor("esbm",tuple(O+Vector((q[0]/mpu,q[1]/mpu,250/mpu))))
    for g,(x,y) in bld: ctx(g,84.,(x,y),0,20,33)
    for g,(x,y,z,w) in zip(cl2,((-420,900,1250,520),(420,1500,1500,700),(1500,1900,1400,800),(-1500,2300,1900,900))): ctx(g,w*1.5,(x,y),0,25.5,37,zz=z)
    for i,(g,(x,y,z,w)) in enumerate(zip(cl1,((-32,118,30,17),(26,140,40,22),(-64,150,46,24),(70,128,26,16),(0,150,58,20)))): on=v<31; setg(g,T((x+.5*math.sin(t*.3+i),y,z),w,0),on)
    ctx(mt,8849.,P(36,1.25,1.5),0,31,41)
    # space
    k=sm(t,spac-.35,.7); on=ans and t>spac-.5; ast.f.p[:]=(-1.85+1.2*(1-k),-6.0,4.65+3.0*(1-k)); ast.pose(t,(.75,-.25),1.,0,(spac+1.1,total-.6),on,(0.,1.))
    # the finger
    u=sm(t,a_-.05,.42); w=sm(t,HIT+.10,.35); h1=H0*1.5**(1-v); tip=O+Rv*(KP*h1-TAU_*h1)+Vector((0,0,.72*h1)); d=Vector((Rv.x*.62,Rv.y*.62,-.60)).normalized(); back=-d*(9*(1-u)+14*w)+Rv*(.16*h1*sm(t,HIT-.05,.12)*(1-w)); on=ans and t<HIT+.55; vis(glv.g,on); glv.g.matrix_world=Matrix.Translation(tip+back)@d.to_track_quat("-Z","Y").to_matrix().to_4x4()@Matrix.Rotation(1.1,4,"Z")@Matrix.Scale(3.9/1.5**(v-1.1),4)
    anchor("O",tuple(O)); anchor("ast",tuple(ast.g.location))
    wob=.025*math.sin(t*.6); c0=np.array([.15,1.2,2.55]); el=rad(13.5); yw=wob; D=15.5; camera(tuple(c0+D*np.array([math.sin(yw)*math.cos(el),-math.cos(yw)*math.cos(el),math.sin(el)])),tuple(c0),9.6); bpy.context.scene.camera.data.clip_end=4000.; bpy.context.scene.camera.data.clip_start=.05
rad=math.radians
if __name__=="__main__": build(); run(pose)
