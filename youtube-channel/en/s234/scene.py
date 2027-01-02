"""Gas and brake at the same time: the brake wins. A car on a country road, steered by two friends on giant pedals on a board that flies along. Then the test of Car and Driver: from 70 mph with the throttle wide open only 16 feet more, one car length."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.42
from places import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["brk","whic","a_","stop","thnk","engi","brks","ridd","test","flor","sixt","lent","soif","hard","neut"]
brk,whic,a_,stop,thnk,engi,brks,ridd,test,flor,sixt,lent,soif,hard,neut=[Q(k,1e6) for k in E_]; KC=1.5; VM=11.; X0=-46.; CT=test-.20; CB=soif-.22
def speed(t):
    k=min(1.,2.51/(brk+.30))      # a longer question (film): slower, so the road is long enough
    if t<brk+.30: return k*(3.5+(VM-3.5)*sm(t,.10,1.3))
    if t<a_: return k*VM*(1-.90*sm(t,brk+.30,.25))
    if t<engi-.1: return k*VM*max(0.,1-(t-a_)/.95)**1. if t<a_+.95 else 0.
    if t<brks+.15: return VM*min(1.,(t-engi+.1)/(brks+.05-engi+.1))
    if t<CT: return VM*max(0.,1-(t-brks-.15)/(ridd+.55-brks-.15))
    if t<CB: return 0.
    if t<hard+.20: return 7.+3.*sm(t,CB,1.5)
    return 10.*max(0.,1-(t-hard-.20)/1.0)
DT=1/240; TG=np.arange(0,60,DT); XG=X0+np.concatenate([[0],np.cumsum([speed(t)*DT for t in TG])])[:-1]; xat=lambda t: float(np.interp(t,TG,XG))
def spokes(g,k=1.):
    """a white cross on every wheel, so you see it turn"""
    w=mat("spk","#FFFFFF",.4); o=[]
    for x in(-.88,.90): a=box("s1",(0,0,0),(.34,.03,.07),w,.01); b=box("s2",(0,0,0),(.07,.03,.34),w,.01); q=group("wh",[a,b]); q.parent=g; q.location=(x,-.70,.36); o.append(q)
    return o
def pedal(w,l,col):
    """a plate that turns around its near edge; three rubber ribs"""
    p=mat("pd"+col,col,.3,coat=.6); d=mat("rib","#20242E",.8); return group("pedal",[box("pl",(0,l/2,0),(w,l,.15),p,.06)]+[box("rb",(0,l*(.22+.28*i),.09),(w*.78,l*.11,.06),d,.02) for i in range(3)])
def build():
    global cr,wh,plat,pB,pG,fr,puffs,marks,rc,bc,yc,bw,rw2,gy,pfl
    garden(lambda x,y:0.,size=60.,n=90,trees=False); rg=np.random.default_rng(5); asp=mat("asp","#4A5060",.95); wl=mat("wline","#FFFFFF",.7); leaf=[mat("lf%d"%i,c,.85) for i,c in enumerate(("#3F9B4F","#55AE55","#2F8750"))]; trunk=mat("trunk","#7A5236",.85)
    box("road",(5,4.75,.0),(150,5.0,.06),asp,.01); [box("dash",(-62+2.4*i,4.95,.035),(1.15,.13,.012),wl,0) for i in range(56)]; [box("edge",(5,y,.035),(150,.10,.012),wl,0) for y in(2.42,7.08)]
    for i in range(46):
        x=-62+2.9*i; p=box("post",(x,7.8,.40),(.13,.10,.85),wl,.02); q=box("pr",(x,7.74,.62),(.14,.05,.16),mat("prd","#F2404F",.5),0)
        if i%2==0: y=rg.uniform(11,18); s=rg.uniform(1.1,1.8); P_=[lathe("tr",[(0,0),(.20,0),(.15,1.5),(0,1.5)],trunk,10)]+[ball("lv",(dx,dy,dz),r,leaf[(i+j)%3],20) for j,(dx,dy,dz,r) in enumerate(((0,0,2.2,1.05),(.6,.1,1.8,.75),(-.6,-.1,1.85,.78)))]; t=group("tree",P_); t.location=(x+rg.uniform(-.8,.8),y,-.05); t.scale=(s,s,s)
    cr=car("#F2404F"); cr.scale=(KC,)*3; [bpy.data.objects.remove(o) for o in list(cr.children) if o.name.startswith("ring")]; wh=spokes(cr); dk=mat("mark","#23262F",.9); marks=[box("mk",(0,0,.045),(1,.20,.008),dk,0) for _ in range(2)]; sk=mat("smoke","#FFFFFF",1.,alpha=.62,emit=.55); puffs=[ball("pf",(0,0,0),.30,sk,18) for _ in range(30)]
    nv=mat("plat","#24365E",.45,coat=.4); ed=mat("plate2","#FFC93C",.4); plat=group("plat",[box("pa",(0,0,0),(6.9,2.5,.24),nv,.11),box("pb",(0,0,-.10),(7.0,2.6,.10),ed,.05)]); pB=pedal(1.95,1.35,"#F2404F"); pG=pedal(1.15,1.55,"#2FBF6B"); pB.parent=plat; pG.parent=plat; pB.location=(-1.75,-.85,.20); pG.location=(1.75,-.95,.20)
    fr=[Friend("pink",0,0,0,.70),Friend("green",0,0,0,.70,lean=-.25)]
    # the test track, far away
    X=300.; box("trk",(X,2,-.05),(7.6,44,.10),asp,0); [box("grs",(X+s*23.8,2,-.10),(40,44,.10),mat("grass2"),0) for s in(-1,1)]; [box("td",(X,-18+2.2*i,.006),(.13,1.1,.012),wl,0) for i in range(20)]; [box("te",(X+s*3.45,2,.006),(.12,44,.012),wl,0) for s in(-1,1)]
    rc,bc,yc=car("#F2404F"),car("#2F7BEA"),car("#FFC93C"); [setattr(o,"rotation_euler",(0,0,math.pi/2)) for o in(rc,bc,yc)]; [setattr(o,"scale",(.95,)*3) for o in(rc,bc,yc)]; [bpy.data.objects.remove(o) for g in(rc,bc,yc) for o in list(g.children) if o.name.startswith("ring")]
    gy=[box("ln",(X+s*1.75,0,.012),(3.1,.11,.012),mat("lny"+c,c,.5,emit=.5),0) for s,c in((-1,"#7FC4FF"),(1,"#FF8A93"))]
def pose(t):
    main=not(CT<=t<CB); xc=xat(t); v=speed(t); bl=[1.6,4.2,6.9,9.6,12.7,15.9,19.2,22.3,25.6,28.7]
    acc=(speed(t+.05)-speed(t-.05))/.1; slow=brk+.30<t<a_; pit=.0 if slow else float(np.clip(-acc*.0062,-.03,.085)); shake=.012*math.sin(t*60)*(v>6)
    cr.location=(xc,3.75,.05+shake); cr.rotation_euler=(0,pit,0); [show(o,main) for o in cr.children]; [(setattr(w,"rotation_euler",(0,(xc-X0)/(.36*KC),0)),[show(o,main) for o in w.children]) for w in wh]
    # braking: marks on the road and smoke
    for i,m in enumerate(marks):
        s0=a_ if a_<=t<engi+1.5 else brks+.15 if brks+.15<=t<CT else hard+.20 if t>=hard+.20 else None; show(m,main and s0 is not None)
        if s0 is not None: xa=xat(s0)-1.0; L=max(.05,xc-1.35-xa); m.scale=(L,1,1); m.location=(xa+L/2,3.75+(-.90,.90)[i],.045)
    for i,o in enumerate(puffs):
        bs=next((b for b in(a_,brks+.15,hard+.20) if b<=t<b+1.9 and main),None); u=-1 if bs is None else (t-bs-.030*i)/.75; on=0<u<1; show(o,on)
        if on: xs=xat(bs+.030*i)-1.25; o.location=(xs-.55*u+.30*math.sin(i*2.4),3.75+(-1.15 if i%2 else .7)-.30*u+.15*math.cos(i*1.7),.20+.75*u+.12*math.sin(i*3.1)); o.scale=(max(.02,(.35+.9*math.sin(math.pi*min(1.,u*.9+.08))**.8)*(.75+.35*math.sin(i*5.3)**2)),)*3
    # the two pedals
    gp=sm(t,.04,.16)*(1-sm(t,a_+1.2,.3)) if t<engi-.3 else sm(t,engi-.15,.16)*(1-sm(t,brks-.2,.2)) if t<CT else 1.
    bp=sm(t,brk+.20,.14)*(1-sm(t,a_+1.2,.3)) if t<engi-.3 else sm(t,brks+.05,.14)*(1-sm(t,ridd+.9,.3)) if t<CT else sm(t,hard+.08,.14)
    px,pz=xc+.0,.78+.06*math.sin(t*2.6); plat.location=(px,-1.85,pz); plat.rotation_euler=(.10,0,0); [show(o,main) for o in plat.children if o.type=="MESH"]; tb,tg=math.radians(38-27*bp),math.radians(40-29*gp); pB.rotation_euler=(tb,0,0); pG.rotation_euler=(tg,0,0); [show(o,main) for g in(pB,pG) for o in g.children]
    J=lambda T_: hop(t,T_-.34,.36,1.15); hb=sum(J(T_+.16) for T_ in(brk+.10,brks-.05,hard-.02)); hg=sum(J(T_+.12) for T_ in(engi-.15,)); off=t>CB      # the friend jumps just before the pedal goes down
    def on_(x,y0,l,a,r): return np.array([px+x,-1.85+y0+.52*l*math.cos(a+.10)-.02,pz+.22+.52*l*math.sin(a+.10)+r*.97+.05])
    PB,PG=on_(-1.75,-.85,1.35,tb,.70),on_(1.75,-.95,1.55,tg,.70); g2=np.array([px+.15,-1.55,pz+.87]) if off else PG; joy=sum(hop(t,T_,.36,.5) for T_ in(a_+.75,a_+1.15,neut+.6,neut+1.0))
    fear=sm(t,whic,.3)*(1-sm(t,a_,.2)) if t<CT else 1-sm(t,hard+.5,.3)
    fr[0].pose(t,tuple(PB),(.5,.1) if t<brk or not main else (.55,.45),1.-1.5*fear,hb+joy,[b+.3 for b in bl],on=main); fr[1].pose(t,tuple(g2 if off else PG),(-.5,.45) if not off else (.95,-.45),1.-1.5*fear if t>a_ or t>whic else 1.,hg+(joy if t<engi or t>hard else 0),bl,on=main)
    # the test: both brake at the same line; the red one has its gas pedal on the floor
    LC=2.85*.95/.95; YB=-.3; tb_,tr_=flor+.75,flor+1.25
    for o,x,ye,te in((bc,-1.75,YB,tb_),(rc,1.75,YB+2.85,tr_)):
        u=max(0.,te-t); y=ye-5.6*u*u*(1 if u<2 else 1)-1.45; o.location=(300+x,y,0); o.rotation_euler=(0,0,math.pi/2); [show(c,not main) for c in o.children]
    d=drop(t,lent-.10,3.2,.30); k=d<50; yc.location=(300-1.75,YB+2.85-1.45+.02,(d if k else 0)); [show(c,not main and k) for c in yc.children]
    for o,y,T_ in((gy[0],YB,tb_),(gy[1],YB+2.85,tr_)): show(o,not main and t>T_+.02); o.location.y=y+.06
    # cameras
    if main:
        zc=.35*(1-sm(t,0,.8)); el=math.radians(24+1.5*math.sin(t*.5)); az=math.radians(-7+2.*math.sin(t*.4)); A=np.array([xc+.25*sm(t,.1,.8),1.05,1.55]); w=8.5-.5*zc+.25*(v/VM)
        camera(tuple(A+26.*np.array([-math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)])),tuple(A),w)
    else:
        el=math.radians(54); k=sm(t,sixt-.3,.8); A=np.array([300,-.75+.55*k,0]); camera(tuple(A+26.*np.array([.02*math.sin(t*.5),-math.cos(el),math.sin(el)])),tuple(A),8.9-1.1*k)
    anchor("pg",(px+1.75,-1.9,pz+1.05)); anchor("brk",(px-1.75,-3.15,pz-.05)); anchor("gas",(px+1.75,-3.15,pz-.05)); anchor("car",(xc-2.3,2.9,1.0)); anchor("lb",(300-1.75,YB+.06,.02)); anchor("lr",(300+1.75,YB+2.85+.06,.02)); anchor("mid",(300.0,YB+1.45,.02)); anchor("m0",(300-.02,YB+.06,.02)); anchor("m1",(300-.02,YB+2.91,.02)); anchor("v",(v/VM,0,0))
if __name__=="__main__": build(); run(pose)
