"""The little arrow next to the pump sign of the fuel gauge shows on which side the gas cap is. The dashboard; a car at the pump; 1986: a designer at Ford on the wrong side, in the rain; his memo; cars all around the world."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.16
from places import *
from onebox import globe,stars,tilt
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["you","gas","lef","rgt","tel","whe","cd","go","a_","nex","poi","des","idea","wro","soa","mem","wor","total"]
you,gas,lef,rgt,tel,whe,cd,go,a_,nex,poi,des,idea,wro,soa,mem,wor,total=[Q(k,1e6) for k in E_]
TAU=math.tau; rad=math.radians; X2,X3,X4=400.,800.,1200.; C2=poi-.14; C3=des-.14; C4=mem-.14; C5=wor-.14; RF,RS_=1.30,1.45; XF_,XS_=1.62,-1.72; ZD=.0
Mz=lambda a: Matrix.Rotation(a,3,"Z")
def face(name,x,y,z,R,tex):
    n=72; V=[(x,y,z)]+[(x+R*math.cos(TAU*i/n),y,z+R*math.sin(TAU*i/n)) for i in range(n)]; F=[(0,1+i,1+(i+1)%n) for i in range(n)]; uv=[]
    for f in F: uv+=[(.5+.5*(V[i][0]-x)/R*.985,.5+.5*(V[i][2]-z)/R*.985) for i in f]
    return mesh(name,V,F,mat(name+"m",rough=.45,tex=tex,spec=.2,emit=.35),uv,smooth=False)
def arrowhead(name,k,m,th=.06):
    """a triangle that points to -x, about 1 k high"""
    return rslab(name,[(-.52*k,0),(.34*k,.50*k),(.34*k,-.50*k)],th,m,.035*k)
def toycar(col):
    """the toy car, seen from behind it looks away; the gas cap on its left side"""
    c=car(col); [bpy.data.objects.remove(o) for o in list(c.children) if o.name.startswith("ring")]; return c
def pumpbox(X):
    w=mat("pw","#FFFFFF",.35,coat=.6); r=mat("pr","#F2404F",.3,coat=.7); d=mat("pd","#232B3E",.5); g=[box("p1",(0,0,1.15),(1.10,.80,2.3),r,.12),box("p2",(0,-.02,1.62),(.84,.82,.62),w,.06),box("p3",(0,-.44,1.64),(.62,.03,.36),d,.02),box("p4",(0,0,2.42),(1.26,.94,.20),w,.06),box("p5",(0,0,.10),(1.36,1.02,.20),w,.05),ball("p6",(0,0,2.78),.30,mat("pg","#FFC93C",.3,coat=.7,emit=.25),28)]; return group("pump",g)
def build():
    global stg,need1,need2,arr,glow,halo,rc,bc,lid1,lid2,pmp,nz,hose,arr2,fr,rain,puddle,memo,arr3,pen,world,cars_,att,pmpA,wheel_,sta
    reset("#8CCBFF",.74,expo=.12); sun("sun",(.35,.75,-.95),3.0,6,"#FFF1D8"); area("dash",(-3,-9,5),(0,0,0),5,520,"#FFF0DA"); chrome=mat("chrome","#DDE4F2",.22,metal=.85); dk=mat("dashb","#2A3354",.75,sheen=.2); dk2=mat("dashb2","#39456E",.7,sheen=.2); wh=mat("whi","#FFFFFF",.5,emit=.25); ye=mat("yel","#FFD23F",.45,coat=.3)
    # ---- the dashboard, seen by the driver
    box("db",(0,.9,-4.6),(16,1.7,9.4),dk,.3,5); box("dt",(0,2.3,-.15),(16,4.6,.55),dk2,.25,5); hood=[(-3.75,-1.75),(-3.75,.55),(-3.35,1.35),(-2.5,1.80),(-1.6,1.92),(1.6,1.92),(2.5,1.80),(3.35,1.35),(3.75,.55),(3.75,-1.75),(3.2,-2.05),(-3.2,-2.05)]; o=rslab("hood",hood,1.5,dk2,.18,5); o.location=(0,.55,0); inn=rslab("hoodi",[(x*.93,(z+.05)*.90-.05) for x,z in hood],.10,mat("dface","#0E1530",.7),.03); inn.location=(0,-.22,0)
    for n,x,R,tx in(("sp",XS_,RS_,"dash_speed"),("fu",XF_,RF,"dash_fuel")): face(n,x,-.30,ZD,R,tx); r=hoop("rg",R+.03,.075,chrome,80,12); r.location=(x,-.30,ZD)
    red=mat("needle","#FF7A1F",.4,emit=.7); need1=group("n1",[slab("nd",[(-.20,-.045),(.98*RS_*.86,-.014),(.98*RS_*.86,.014),(-.20,.045)],.03,red,0)]); need1.location=(XS_,-.36,ZD); need2=group("n2",[slab("nd",[(-.20,-.045),(RF*.80,-.014),(RF*.80,.014),(-.20,.045)],.03,red,0)]); need2.location=(XF_,-.36,ZD); [(lambda q:(setattr(q,"rotation_euler",(math.pi/2,0,0)),setattr(q,"location",(x,-.38,ZD))))(lathe("cap",[(0,-.05),(.13,-.05),(.13,.05),(0,.05)],mat("ncap","#1B2444",.4,coat=.5),28)) for x in(XS_,XF_)]
    am=mat("arrm","#FFFFFF",.4,emit=.35); arr=arrowhead("arr",.24,am,.03); arr.location=(XF_-.46,-.335,ZD-.705); glow=am; halo=ring("halo",.235,.022,mat("halo","#FFD23F",.4,emit=1.6),48,10); halo.rotation_euler=(math.pi/2,0,0); halo.location=(XF_-.22,-.37,ZD-.705); halo.scale=(1.55,1,1)
    wheel_=group("wh",[mesh("wr",*tube([(3.5*math.cos(a),0,3.5*math.sin(a)) for a in np.linspace(0,TAU,90,endpoint=False)],.27,14,True),mat("wheelm","#1B2240",.6,sheen=.3)),box("wb",(0,.05,0),(6.6,.25,.95),mat("wheelm"),.12),ball("wc",(0,0,0),1.05,mat("wheelm"),36,(1.2,.35,.8))]); wheel_.location=(0,-2.3,-4.95); wheel_.rotation_euler=(rad(-18),0,0)
    for s in(-1,1): o=box("pil",(s*6.3,1.5,4.),(.9,.6,12),dk,.2); o.rotation_euler=(0,s*rad(-14),0)
    mesh("gA",[(-60,5,-1.3),(60,5,-1.3),(60,34,-1.3),(-60,34,-1.3)],[(0,1,2,3)],mat("grass2","#74BE5A",.95),smooth=False); mesh("rA",[(-7,5,-1.28),(7,5,-1.28),(7,34,-1.28),(-7,34,-1.28)],[(0,1,2,3)],mat("asp","#6A7289",.95),smooth=False); sta=[]
    for s in(-1,1): p=pumpbox(0); p.location=(s*3.5,13.5,-1.28); p.scale=(1.55,)*3; sta.append(p)
    cn=box("can",(0,14.5,5.6),(11.5,5,.7),mat("canw","#FFFFFF",.4,coat=.5),.12); box("cb",(0,11.96,5.6),(11.6,.08,.34),mat("canr","#F2404F",.4),0); [box("cp",(s*5.2,14.5,2.),(.36,.36,7.),mat("canw"),.05) for s in(-1,1)]; rg=np.random.default_rng(5); leaf=[mat("lf%d"%i,c,.85) for i,c in enumerate(("#3F9B4F","#55AE55","#2F8750"))]
    for i in range(16): x=-16+2.1*i+rg.uniform(-.5,.5); k=rg.uniform(1.2,2.0); [ball("bush",(x+dx*k,25+rg.uniform(0,4),-1.2+(.4+zz)*k),r*k,leaf[(i+j)%3],20) for j,(dx,zz,r) in enumerate(((0,.35,1.),(.8,.15,.75),(-.8,.1,.7)))]
    att=Friend("mint",.0,12.0,2.75,1.15,hat=None); box('kiosk',(0,13.6,.3),(4.2,1.6,3.2),mat('canw'),.12); box('kb',(0,12.78,1.75),(4.3,.1,.34),mat('canr'),0); stg=group('stg',sta+[o for o in bpy.data.objects if o.name.split('.')[0] in('can','cb','cp','kiosk','kb')])
    # ---- the gas station from behind the car
    X=X2; mesh("gB",[(X-60,-60,-.03),(X+60,-60,-.03),(X+60,16,-.03),(X-60,16,-.03)],[(0,1,2,3)],mat("grass2"),smooth=False); mesh("rB",[(X-5.,-60,0),(X+5.,-60,0),(X+5.,16,0),(X-5.,16,0)],[(0,1,2,3)],mat("asp"),smooth=False)
    for i in range(16): x=X-16+2.1*i+rg.uniform(-.5,.5); k=rg.uniform(1.2,2.0); [ball("bush",(x+dx*k,14+rg.uniform(0,3),(.4+zz)*k),r*k,leaf[(i+j)%3],20) for j,(dx,zz,r) in enumerate(((0,.35,1.),(.8,.15,.75),(-.8,.1,.7)))]
    rc=toycar("#F2404F"); bc=toycar("#3E8BFF"); lid1,lid2=[],[]
    for c,L in((rc,lid1),(bc,lid2)):
        h=ball("fh",(-.98,.655,.80),.135,mat("hole","#141826",.6),20,(1,.25,1)); h.parent=c; l=lathe("lid",[(0,-.02),(.15,-.02),(.15,.02),(0,.02)],chrome,28); g=group("lidg",[l]); l.rotation_euler=(math.pi/2,0,0); l.location=(-.15,0,0); g.location=(-.83,.69,.80); g.parent=c; L.append(g); c.location=(X,0,0); c.rotation_euler=(0,0,math.pi/2); c.scale=(1.35,)*3
    pmp=pumpbox(X); nz=group("nz",[box("n1",(0,0,0),(.52,.13,.13),mat("nzm","#39456E",.4,metal=.4),.04),box("n2",(-.24,0,-.16),(.13,.12,.36),mat("nzm"),.04),box("n3",(.34,0,-.02),(.24,.07,.07),chrome,.02)]); hose=mesh("hose",*tube([(0,0,i*.1) for i in range(41)],.055,10),mat("hosem","#1B2240",.6)); arr2=arrowhead("arr2",1.55,ye,.34); fr=[Friend("pink",X+2.,-1.,.72,.72,hat=None)]; puddle=mesh("pud",[(X+1.15*r*math.cos(a)*1.3,-2.3+.55*r*math.sin(a),.012) for r in(.0001,1.) for a in np.linspace(0,TAU,40,endpoint=False)],[(i,(i+1)%40,40+(i+1)%40,40+i) for i in range(40)],mat("pudm","#9ED8F5",.06,spec=.9,coat=.8),smooth=False)
    rm=mat("rainm","#DDF1FF",.3,emit=.55,alpha=.75); pmp.location=(X,0,-60); rain=[(mesh("rn",*tube([(0,0,0),(0,0,.5)],.014,5),rm),rg.uniform(0,1,4)) for _ in range(150)]; [setattr(o,"location",(X,0,-60)) for o,_ in rain]
    # ---- the memo
    X=X3; box("desk",(X,3.,-.3),(30,20,.6),mat("deskm",rough=.5,tex="oak",rep=(.35,.35),coat=.25),0); w,h=4.2,5.6; V=[(X-w/2,-h/2,0),(X+w/2,-h/2,0),(X+w/2,h/2,0),(X-w/2,h/2,0)]; memo=mesh("memo",V,[(0,1,2,3)],mat("memom",rough=.9,tex="dash_memo",spec=.1),[(0,0),(1,0),(1,1),(0,1)],smooth=False); memo.location=(0,0,.03); pmp.name="pump2"; arr3=rslab("arr3",[(-.50,0),(.36,.48),(.36,-.48)],.05,mat("inkr","#F2404F",.6),.01); arr3.rotation_euler=(-math.pi/2,0,0); arr3.location=(X-1.02,-.50,.06); pen=group("pen",[lathe("pb",[(.0,0),(.03,.03),(.17,.46),(.17,3.6),(0,3.6)],mat("penb","#FFC21F",.35,coat=.6),6),lathe("pt",[(0,0),(.055,.15),(.0,.151)],mat("pent","#22315F",.6),16),lathe("pc",[(.172,3.6),(.19,3.6),(.19,3.85),(.172,3.85)],chrome,20),lathe("pe",[(0,4.15),(.15,4.12),(.17,3.85),(0,3.85)],mat("rub","#FF8FB8",.7),20)]); pen.location=(X,0,-60)
    # ---- cars all around the world
    X=X4; world=globe(2.35,mat("earthm",rough=.75,tex="earth",spec=.15,emit=.06),128); world.location=(X,0,0); area("wk",(X-7,-12,8),(X,0,0),5,1500,"#FFF3E2"); box("wbk",(X,9,0),(60,.3,60),mat("spacew","#1A2450",.95),0); rs=np.random.default_rng(3); [ball("star",(X+rs.uniform(-6.5,6.5),8.6,rs.uniform(-11,11)),rs.uniform(.03,.075),mat("starm","#FFFFFF",.5,emit=2.2),8) for _ in range(70)]; cars_=[]
    for i,cl in enumerate(("#F2404F","#FFC21F","#3E8BFF","#35C2A0","#FF8A2B","#9C6BFF","#F2404F","#FFC21F","#35C2A0")): c=toycar(cl); c.scale=(.36,)*3; c.location=(X,0,-50); a=arrowhead("ca",.52,ye,.14); cars_.append((c,a))
def raining(t,c,sx,sz,on,part=1.,y=0.,v=12.):
    for i,(o,r) in enumerate(rain):
        q=on and i<part*len(rain); show(o,q)
        if q: z=((r[1]-t*v/sz)%1)*sz; o.location=(c[0]+(r[0]-.5)*sx,c[1]+y+(r[2]-.5)*6.,c[2]-sz/2+z); o.rotation_euler=(0,.06,0)
def hosepath(a,b,sag): u=np.linspace(0,1,41)[:,None]; a,b=np.array(a),np.array(b); P=a+(b-a)*u; P[:,2]-=sag*4*u[:,0]*(1-u[:,0]); P[:,2]=np.maximum(P[:,2],.06); return P
def pose(t):
    bl=[2.1,4.6,7.2,9.4,12.,14.3,17.2,20.9,23.1,25.6]; el=rad(7)
    show(hose,C2<=t<C4); [show(o,C2<=t<C4) for o in nz.children]
    if t<C2 or t>1e5:
        # the car rolls up to the station: it grows, the needle falls to zero
        kk=1-.42*(1-min(1.,t/1.05))**2.1; PV=Vector((0,25.,-1.2)); stg.scale=(kk,)*3; stg.location=PV*(1-kk)
        need1.rotation_euler=(0,-rad(225-270*(1.5*(1-min(1.,t/1.05))**1.4)/8),0); fl=.085+.012*math.sin(t*2.3); need2.rotation_euler=(0,-rad(205-230*fl),0); g=sm(t,a_-.02,.25) if t<1e5 else 0; b=glow.node_tree.nodes["Principled BSDF"]; c=(1,1-.34*g,1-.95*g); b.inputs["Base Color"].default_value=(*[x**2.2 for x in c],1); b.inputs["Emission Color"].default_value=(*[x**2.2 for x in c],1); b.inputs["Emission Strength"].default_value=.35+1.1*g*(1+.35*math.sin(t*8)); k=1+.55*g+.16*g*math.sin(t*8); arr.scale=(k,1,k); arr.location=(XF_-.46-.05*g,-.335-.02*g,ZD-.705); show(halo,False)
        att.h.scale=att.m.scale=(1,1,1); [setattr(e[2],"scale",(1,1,1)) for e in att.eyes]; att.pose(t,(0,12.0,2.75),(0,-.5) if t<a_ else (.3,-.7),1.,hop(t,you+.75,.4,.6)+hop(t,you+1.25,.4,.4)+hop(t,a_+.2,.4,.5),bl)
        if kk<1: tilt(att,Matrix.Translation(PV)@Matrix.Scale(kk,4)@Matrix.Translation(-PV))
        u=sm(t,tel-.1,2.0); w=sm(t,a_-.05,.55); Z=np.array([0,0,1.55])*(1-u)+np.array([.25,0,.55])*u; wide=9.4*(1-u)+7.3*u; Z=Z*(1-w)+np.array([XF_-.12,0,ZD-.42])*w; wide=wide*(1-w)+2.75*w; wide*=1-.10*sm(t,nex,2.2)
        anchor("fa",(XF_-.50,-.4,ZD-.70)); anchor("fp",(XF_,-.4,ZD-.70)); anchor("sb",(0,0,1.9))
    elif t<C4:
        X=X2; r=t>=C3; show(arr2,not r)
        for o in rc.children_recursive: show(o,not r)
        for o in bc.children_recursive: show(o,r)
        L=(lid2 if r else lid1)[0]; op=sm(t,poi+.75,.35) if not r else sm(t,des+1.3,.3); L.rotation_euler=(0,0,-rad(118)*op); sx=1.35; cap=np.array([X-.70*sx,-.98*sx,.80*sx]); R_=np.array(Matrix.Rotation(math.pi/2,3,"Z")@Vector((-.98*sx,.70*sx,.80*sx)))+np.array([X,0,0]); cap=R_
        if not r:
            pmp.location=(X-3.05,-1.35,0); pmp.scale=(1.25,)*3; q=sm(t,poi+1.05,.45); st=np.array([X-2.25,-1.95,1.75]); en=cap+np.array([-.42,0,.03]); p=st+(en-st)*q; nz.location=tuple(p); nz.rotation_euler=(0,0,0); move(hose,tube([tuple(x) for x in hosepath((X-2.45,-1.75,1.3),(p[0]-.28,p[1],p[2]-.25),.55)],.055,10)[0]); arr2.location=(X+.10+.16*math.sin(t*6),0,3.35+.05*math.sin(t*3)); arr2.rotation_euler=(rad(-16),0,0)
            k=min(1.,max(.02,(t-C2)/.25)); arr2.scale=(k,)*3; fr[0].pose(t,(X+2.35,-1.5,.76),(-.8,.3),1.,hop(t,poi+1.5,.34,.5),bl); show(puddle,False); raining(t,(X,0,2),9,14,False); Z=np.array([X-.45,-.5,1.75]); wide=6.9; el=rad(24)
        else:
            pmp.location=(X+3.0,-1.35,0); pmp.scale=(1.25,)*3; hv=sm(t,wro-.3,.8); wet=sm(t,des+.2,.6); go_=sm(t,wro+.15,.75); pr=np.array([X+1.60,-2.0,.76]); pl=np.array([X-1.95,-2.4,.76]); p=pr+(pl-pr)*go_; h=.55*math.sin(math.pi*min(1,go_*1.)) if 0<go_<1 else 0.; sad=t>wro-.1; sk=.05*math.sin(t*34)*(t>soa+.35); fr[0].pose(t,(p[0]+sk,p[1],p[2]+h),(-.8,.3) if t<wro+.9 else (.7,.4) if t<soa+.3 else (0,.9),1.-1.9*sad,0.,bl)
            st=np.array([X+2.2,-1.95,1.75]); e2=np.array([p[0]+.62,p[1]-.25,.95+h]); q=sm(t,des+.5,.5); n=st+(e2-st)*q; nz.location=tuple(n); nz.rotation_euler=(0,0,math.pi); move(hose,tube([tuple(x) for x in hosepath((X+2.4,-1.75,1.3),(n[0]+.28,n[1],n[2]-.2),.75)],.055,10)[0]); show(puddle,t>wro); puddle.scale=(1,1,1); k=sm(t,wro+.4,2.2); puddle.location=(X*(1-max(.05,k))-2.0,-2.3*(1-max(.05,k)) ,0); puddle.scale=(max(.05,k),)*2+(1,); raining(t,(X,-1.5,3.),9,15,True,.45+.55*hv,0.); Z=np.array([X+.05,-.6,1.75]); wide=7.1; el=rad(24)
        anchor("cap",tuple(cap)); anchor("pump",(pmp.location[0],-1.8,3.9)); anchor("top",(X,0,3.6)); anchor("fr",(float(fr[0].at[0]),-2.4,1.9))
    elif t<C5:
        X=X3; d=sm(t,mem+.30,.55); show(arr3,d>.02); arr3.scale=(max(.02,d),1,max(.02,d)); q=(t-C4)*9; px=X-1.02-.50*(1-2*min(1,d))+.05*math.sin(q*2); py=-.50+.36*math.sin(q*1.3)*(d<1); lift=1.2*sm(t,mem+.9,.35)+.9*(1-sm(t,C4,.35)); pen.location=(px+.9*lift,py-.1+.4*lift,.10+lift); pen.rotation_euler=(rad(-34),rad(30),0); Z=np.array([X+.02,.05,0]); wide=5.6-.3*sm(t,C4,1.4); el=rad(64); anchor("m",(X,-1.,0))
    else:
        X=X4; u=sm(t,C5,.6); world.rotation_euler=(rad(18),0,-1.2+(t-C5)*.35); a0=-(t-C5)*.55
        for i,(c,a) in enumerate(cars_):
            an=a0+TAU*i/len(cars_); k=min(1.,max(.01,(t-C5-.10*i)/.22)); k*=1+.3*math.sin(math.pi*k); R=2.36; n=np.array([math.cos(an),0,math.sin(an)]); hp=.10*abs(math.sin(t*7+i*1.3)); c.location=(X+n[0]*(R+hp),-.15,n[2]*(R+hp)); c.rotation_euler=(0,-an+math.pi/2,0); c.scale=(.40*k,)*3; h=R+1.10+hp; a.location=(X+n[0]*h,-.15,n[2]*h); a.scale=(k,)*3; a.rotation_euler=(0,-an+math.pi/2+(math.pi if i%3==1 else 0),0)
        Z=np.array([X,0,.10]); wide=8.2-.4*u; el=rad(4); anchor("w",(X,0,0))
    camera(tuple(Z+40*np.array([.012*math.sin(t*.5),-math.cos(el),math.sin(el)])),tuple(Z),wide)
if __name__=="__main__": build(); run(pose)
