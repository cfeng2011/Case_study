"""All the cables of an elevator snap: it falls about one meter. The falling car pulls a thin rope, the rope turns a wheel (the governor), two weights swing out and lock the wheel, the rope stands still and pulls two wedges between the car and the rail. Without any power. At the end: the cables hold, but the brake fails: an almost empty car goes up, because the counterweight is heavier."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.12
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
EL=math.radians(7); M1=1.565; FP=5.6; CX=.10      # one meter; distance between floors; middle of the car
XL,XR_=-1.98,2.18; G=np.array([-3.06,-.35,7.6]); RG=.46; SH=np.array([1.50,.0,7.95]); RS=1.40; CWX=SH[0]+RS      # rails; governor and its rope wheel; the big wheel; counterweight
SN=(.35,.62,.86,1.08); DX=(-.30,-.10,.10,.30); ZB=(3.75,4.15,3.55,4.0); HZ=2.42      # when and where the four cables snap; where they are fixed on the car
rotx=lambda o:setattr(o,"rotation_euler",(math.pi/2,0,0)) or o
def num(txt,at,size,m,ext=.03):
    """letters standing on the wall"""
    c=bpy.data.curves.new("num","FONT"); c.body=txt; c.size=size; c.extrude=ext; c.align_x="CENTER"; c.align_y="CENTER"; f=FONT.get("f") or FONT.setdefault("f",bpy.data.fonts.load(os.path.dirname(os.environ["SC_FONT"])+"/pop/Poppins-ExtraBold.ttf")); c.font=f; c.materials.append(m); o=put(bpy.data.objects.new("num",c)); o.location=at; o.rotation_euler=(math.pi/2,0,0); return o
FONT={}
def rot2(P,a,c=(0,0)): ca,sa=math.cos(a),math.sin(a); return [(c[0]+(x-c[0])*ca-(y-c[1])*sa,c[1]+(x-c[0])*sa+(y-c[1])*ca) for x,y in P]
def banana(r0=.20,r1=.52,a0=0.,a1=150.,n=22):
    """a curved weight around the hub: thin at the pivot, thick at its free end"""
    A=np.radians(np.linspace(a0,a1,n)); o=[(r1*math.cos(a),r1*math.sin(a)) for a in A]; i=[((r1-(.10+.20*((a-A[0])/(A[-1]-A[0]))**.8))*math.cos(a),(r1-(.10+.20*((a-A[0])/(A[-1]-A[0]))**.8))*math.sin(a)) for a in A[::-1]]; return o+i
def build():
    global LM,car,fr,light,lowr,uppr,ropes,gov,wgt,beads,wedL,wedR,arm,cw,sheave,hats,armc,cwr
    reset("#4E66AC",.72,expo=.50); lights(2700,760,key=(-6,-14,8),size=7); area("low",(3,-12,-9),(0,0,-5),7,1300,"#FFE2C4"); area("top",(-5,-10,13),(-2,0,8),5,420,"#FFE9CF"); st=mat("steel","#DCE2EA",.28,metal=.72,spec=.6); dk=mat("dark","#232B40",.55); wal=mat("shaftw","#8EA6DE",.9); wa2=mat("shaftd","#6F88C6",.9); led=mat("ledge","#DCE5F8",.85); red=mat("cared","#DB2B2F",.45,coat=.3); rd2=mat("wgtm","#C2081C",.5,coat=.2); cre=mat("cream","#FFF0CF",.7); ye=mat("gyel","#FFC21F",.45,coat=.2); ora=mat("wedm","#FF8A1F",.42,coat=.3)
    # the shaft: back wall, doors, floors, cut side walls
    box("back",(0,2.3,-22),(9.4,.3,56.2),wal,0); dm=mat("doorm","#F0A24A",.55,coat=.2); df=mat("doorf","#EFF3FB",.6); nm=mat("numm","#FFFFFF",.5,emit=.5)
    for k in range(0,6):
        z=-1.80-FP*k; box("ledge",(0,2.02,z-.16),(7.5,.34,.32),led,.03); box("dfr",(CX,2.12,z+1.75),(2.9,.12,3.5),df,.03); [box("door",(CX+s*.66,2.05,z+1.68),(1.26,.10,3.3),dm,.03) for s in(-1,1)]; num(str(30-k),(CX,1.97,z+2.25),1.15,nm) if k else num("30",(2.92,2.12,1.15),1.25,mat("num3","#35508F",.6))
    for s in(-1,1):
        box("side",(s*6.25,.2,-21),(5.,4.4,54.4),wa2,0); [box("sl",(s*6.25,.15,-1.80-FP*k-.16),(5.04,4.5,.32),led,.0) for k in range(6)]
    box("roof",(0,.1,6.07),(17.,4.7,.34),led,.0); box("mback",(0,2.3,10.2),(17.,.3,8.2),mat("mroom","#7C6FB0",.9),0)
    for x in(XL,XR_): box("rail",(x,0,-18),(.13,.30,47.8),st,.02); [box("clip",(x,.85,z),(.34,1.5,.16),dk,.03) for z in np.arange(-26,5,2.8)]
    # the car
    c=[box("cf",(0,0,-1.91),(3.52,2.7,.22),red,.05),box("cfl",(0,0,-1.79),(3.30,2.5,.03),mat("carpet","#35508F",.95),0),box("cr",(0,0,1.91),(3.52,2.7,.22),red,.05),box("cb",(0,1.24,0),(3.4,.10,3.7),cre,0),box("csl",(-1.70,0,0),(.12,2.6,3.7),red,.04),box("csr",(1.70,0,0),(.12,2.6,3.7),red,.04),box("csli",(-1.63,.1,0),(.03,2.3,3.6),cre,0),box("csri",(1.63,.1,0),(.03,2.3,3.6),cre,0),box("hand",(0,1.10,-.55),(3.0,.10,.10),st,.04),box("lamp",(0,.1,1.77),(1.7,1.0,.06),mat("lampm","#FFFFFF",.5,emit=3.2),.02)]
    c+=[box("yoke",(0,0,2.15),(1.3,.5,.26),dk,.05),box("yok2",(0,0,2.34),(.9,.34,.16),st,.04),box("plank",(0,0,-2.20),(4.9,.42,.34),mat("plank","#4D64A0",.5,metal=.3),.04)]
    for s,xr in((-1,XL-CX),(1,XR_-CX)):      # the safety gear: a housing that gets narrower at the top, one wedge on each side of the rail
        for q in(-1,1): c.append(slab("hous",[(q*.56,-.50),(q*.345,-.50),(q*.155,.42),(q*.56,.42)][::q],.52,mat("housm","#4D64A0",.45,metal=.35),.02)); c[-1].location=(xr,0,-2.52)
        for z,w in((.47,1.12),): c.append(box("hcap",(xr-.33,0,-2.52+z),(.46,.52,.10),mat("housm"),.02)); c.append(box("hcap",(xr+.33,0,-2.52+z),(.46,.52,.10),mat("housm"),.02))
    LM=bpy.data.materials["lampm"].node_tree.nodes["Principled BSDF"]; car=group("car",c); light=area("cabin",(0,0,1.6),(0,0,-2),1.5,150,"#FFE9C4")
    wd=lambda q,n:slab(n,[(q*.02,-.40),(q*.205,-.40),(q*.075,.30),(q*.02,.30)][::q],.44,ora,.015); wedL=[wd(-1,"wedL"),wd(-1,"wedL2")]; wedR=[wd(1,"wedR"),wd(1,"wedR2")]
    arm=group("arm",[box("ar1",(-.30,-.36,0),(1.25,.10,.11),ye,.03),box("ar2",(-.12,-.20,.07),(.12,.34,.11),ye,.03),box("ar3",(.12,-.20,.07),(.12,.34,.11),ye,.03)]); armc=ball("armc",(0,0,0),.13,ye,24)
    # friends
    fr=[Friend("yellow",0,0,0,.53),Friend("green",0,0,0,.50),Friend("pink",0,0,0,.50,lean=-.28)]; hats=[next(o for o in f.h.children if o.name.startswith("capg")) for f in fr]
    # cables: a lower and an upper part each, redrawn in every picture
    cm=mat("cable","#C9D2E0",.35,metal=.6); z_=[(0,0,0)]*26; lowr=[mesh("low",*tube([(x,0,.1*i) for i in range(26)],.052,10),cm) for x in DX]; uppr=[mesh("upp",*tube([(x,0,.1*i) for i in range(26)],.052,10),cm) for x in DX]; cwr=[mesh("cwr",*tube([(0,0,0),(0,0,1.)],.052,10),cm) for x in DX]
    sheave=group("sheave",[rotx(lathe("sh",[(0,-.34),(RS*.94,-.34),(RS*1.06,-.40),(RS*1.06,-.30),(RS,-.26),(RS,.26),(RS*1.06,.30),(RS*1.06,.40),(RS*.94,.34),(0,.34)],mat("shm","#3D5FB8",.4,metal=.3,coat=.3),72)),rotx(lathe("sh2",[(0,-.46),(.30,-.46),(.34,-.40),(.34,.4),(0,.4)],st,40))]+[box("spoke",(0,-.37,0),(2.3,.06,.16),st,.02),box("spoke",(0,-.37,0),(.16,.06,2.3),st,.02)]); sheave.location=tuple(SH); box("motor",(SH[0]+.2,1.5,7.4),(2.4,1.0,2.2),mat("motm","#2F8F6B",.5,coat=.2),.12); box("mbase",(SH[0],0,6.33),(3.3,1.2,.26),dk,.04)
    # the governor: rope wheel, two weights, a fixed ring with teeth
    ring_=rotx(lathe("gr",[(.96,-.16),(1.10,-.16),(1.10,.16),(.96,.16),(.96,-.16)],mat("grm","#2B3553",.5,metal=.3),80)); ring_.location=tuple(G)
    for k in range(8): a=k*math.pi/4; q=slab("tooth",[(.985,-.17),(.985,.03),(.795,.03)],.30,mat("toothm","#F2F5FA",.35,metal=.5),.01); q.location=tuple(G); q.rotation_euler=(0,-a,0)
    box("gst",tuple(G+np.array([0,0,-1.22])),(1.1,.5,.34),dk,.04); box("gst2",tuple(G+np.array([0,.25,-.55])),(.34,.14,1.3),dk,.03)
    w=[rotx(lathe("gw",[(0,-.10),(.80,-.10),(.80,.0),(RG-.03,.03),(RG-.03,.13),(RG+.09,.17),(0,.17)],mat("gwm","#6F8FE0",.4,metal=.25,coat=.3),72)),rotx(lathe("gh",[(0,-.26),(.11,-.26),(.11,0),(0,0)],st,32))]; w+=[rotx(lathe("hole",[(0,-.112),(.055,-.112),(.055,-.09),(0,-.09)],dk,20)) for _ in range(4)]
    for i,o in enumerate(w[2:]): a=math.pi/4+i*math.pi/2; o.location=(.70*math.cos(a),0,.70*math.sin(a))
    gov=group("gov",w); gov.location=tuple(G); wgt=[]
    for i in(0,1):
        b=slab("wgt",banana(a1=-150.),.17,rd2,.02); p=rotx(lathe("piv",[(0,-.20),(.055,-.20),(.055,0),(0,0)],st,20)); p.location=(.47,0,0); b.location=(-.47,-.17,0); b2=group("wg",[b]); b2.location=(.47,0,0); b2.parent=None; h=group("wh",[b2,p]); h.parent=gov; h.rotation_euler=(0,-math.pi*i,0); wgt.append(b2)
    for x in(G[0]-RG,G[0]+RG): mesh("grope",*tube([(x,G[1],-46),(x,G[1],G[2])],.042,10),ye)
    mesh("gropa",*tube([(G[0]+RG*math.cos(a),G[1],G[2]+RG*math.sin(a)) for a in np.linspace(0,math.pi,30)],.042,10),ye); beads=[group("bd",[lathe("bead",[(0,-.11),(.052,-.11),(.052,.11),(0,.11)],dk,12) for _ in range(39)]) for _ in(0,1)]
    for g in beads:
        for i,o in enumerate(g.children): o.location=(0,0,.6*i)
    # the counterweight
    cw=group("cw",[box("cwb",(0,0,-1.12+.37*i),(1.0,1.1,.33),mat("cwm"+str(i%2),("#3A4668","#46547B")[i%2],.6,metal=.2),.03) for i in range(7)]+[box("cwf",(s*.54,0,0),(.10,.5,2.9),ye,.02) for s in(-1,1)]+[box("cwt",(0,0,1.45),(1.2,.5,.16),ye,.03),box("cwt",(0,0,-1.45),(1.2,.5,.16),ye,.03)])
def zcar(t):
    """height of the car (0: where it stood when the cables snapped), and how far the governor rope has moved"""
    go,fall,lock,wedg,brak,hold,up=[Q(k) for k in("go","fall","lock","wedg","brak","hold","up_")]
    if t<go: return 0.,0.
    if t<fall-.30: x=t-go; g=9.81; T1=.32; T2=.34; v=g*T1; d=.5*g*x*x if x<T1 else .5*g*T1*T1+v*(x-T1)-.5*v/T2*(x-T1)**2 if x<T1+T2 else .5*g*T1*T1+.5*v*T2; return -d*M1,min(d,.62)*M1
    if t<fall: u=sm(t,fall-.30,.30); return -1.03*M1*(1-u),0.
    L=Q("stop_")+.15; S0=.62*M1; S1=.94*M1
    if t<hold-.25: a=max(0,min(1,(t-fall)/(lock-fall))); b=max(0,min(1,(t-(wedg-.1))/1.0)); return -(S0*a*a+(S1-S0)*(1-(1-b)**2)),S0*a*a
    return -1.5+3.35*max(0,min(1,(t-up+.10)/2.6))**1.7,0.
def swing(t):
    """how far the weights are out (0..1) and the angle of the governor wheel"""
    spin,fast,swng,lock,fall=[Q(k) for k in("spin","fast","swng","lock","fall")]; LK=-math.radians(764.04)
    if t<fall: x=max(0,min(.62*M1,zcar(t)[1]))/RG; return sm(t,Q("go")+.2,.12)*(t<fall-.3),-x
    u=max(0,min(1,(t-fall)/(lock-fall))); return max(0,min(1,(t-fast-.15)/(lock-fast-.15)))**1.6,LK*u**2.2+.06*math.exp(-max(0,t-lock)*9)*math.sin(max(0,t-lock)*34)
def cable(x,z0,L,u,side,rng,n=26):
    """a loose end: L long, standing at (x,z0), bent over by u"""
    s=np.linspace(0,1,n); th=u*side*(2.6*s**1.5)+.25*u*np.sin(s*7+rng); d=L/(n-1); X=x+np.concatenate([[0],np.cumsum(np.sin(th[:-1])*d)]); Z=z0+np.concatenate([[0],np.cumsum(np.cos(th[:-1])*d)]); Y=.18*u*np.sin(s*3+rng*2); return [(a,b-.0,c) for a,b,c in zip(X,Y,Z)]
def pose(t):
    go,a_,powr,fall,spin,fast,swng,lock,stop_,wedg,brak,hold,up=[Q(k) for k in("go","a_","powr","fall","spin","fast","swng","lock","stop_","wedg","brak","hold","up_")]; z,sr=zcar(t); last=t>=hold-.25; bl=[1.9,4.3,6.4,9.9,13.1,16.,19.4,22.8,26.,29.3,32.]; frz=1.22
    car.location=(CX,0,z); light.location=(CX,-.2,z+1.6); stopT=go+.66
    off_=sm(t,powr+.28,.05)*(1-sm(t,fall-.35,.1)); off_=off_ if not powr+.40<t<powr+.52 else .25*off_; light.data.energy=150*(1-.96*off_); LM.inputs["Emission Strength"].default_value=3.2*(1-.97*off_)
    # cables: whole, then snapped one after the other; time stands still until `go`
    tc=t if t<frz else frz+.0*(t-frz) if t<go else frz+(t-go)*1.2
    for i,x in enumerate(DX):
        X=CX+x; whole=t<SN[i] or last
        if whole: move(lowr[i],tube([(X,0,z+HZ+(SH[2]-z-HZ)*k/25) for k in range(26)],.052,10)[0]); show(uppr[i],False); show(lowr[i],True)
        else:
            u=max(0,tc-SN[i]); k=1-math.exp(-u*2.6); L=ZB[i]-HZ; up_=sm(t,fall-.3,.3)*0; move(lowr[i],tube(cable(X,z+HZ,L,min(1.25,k*1.25),(-1,-1,1,1)[i],i*1.3),.052,10)[0]); e=ZB[i]+.55*k+max(0,t-go)*6.*(t>go); show(uppr[i],e<SH[2]-.3); P_=[(X+.22*k*math.sin(6*q+i)*(1-q)**1.5,0,e+(SH[2]-e)*q) for q in np.linspace(0,1,26)]; move(uppr[i],tube(P_,.052,10)[0])
        show(cwr[i],whole); cwr[i].location=(CWX+x*.8,0,0)
    # wheel, counterweight
    zw=3.35-(z+1.5) if last else -30.; cw.location=(CWX,0,zw); show(cw,last); [show(o,last) for o in cw.children]; [setattr(o,"scale",(1,1,max(.01,SH[2]-zw-1.45))) for o in cwr]; [setattr(o,"location",(o.location.x,0,zw+1.45)) for o in cwr]; [show(o,last or t<SN[i]) for i,o in enumerate(cwr)]
    if not last: [(setattr(o,"scale",(1,1,40.)),setattr(o,"location",(o.location.x,0,SH[2]-40))) for o in cwr]
    sheave.rotation_euler=(0,(z+1.5)/RS if last else 0,0)
    # the governor, its rope, the wedges
    w,an=swing(t); gov.rotation_euler=(0,-an,0); [setattr(o,"rotation_euler",(0,-.80*w,0)) for o in wgt]; s_=-an*RG if t>=fall else sr
    beads[0].location=(G[0]+RG,G[1],-16-(s_%.6)); beads[1].location=(G[0]-RG,G[1],-16+(s_%.6))
    if last: wu=0.
    else: wu=max(0,min(1,(-z-sr)/.30))
    for sgn,lst in((-1,wedL),(1,wedR)):
        for o,xr in zip(lst,(XL,XR_)): o.location=(xr+sgn*(.135-.072*wu),0,z-2.58+.30*wu)
    zc=z-2.58-.46+.30*wu; arm.location=(XL,0,zc); armc.location=(G[0]+RG,G[1],zc)
    # friends: frightened, weightless, caught, happy
    fl=sm(t,1.05,.16)*(1-sm(t,stopT-.14,.14)) if t<fall-.3 else sm(t,fall,.5)*(1-sm(t,wedg+.55,.2)); shk=math.exp(-max(0,t-stopT)*7)*math.sin((t-stopT)*40)*(t>stopT)*(t<fall-.3)
    for i,(f,x,y) in enumerate(zip(fr,(-1.02,1.0,.0),(-.15,-.10,.35))):
        on=not last or i==2; x=x if not last else .0; h_=f.r+.0; jy=sum(hop(t,T_+.07*i,.36,.34) for T_ in(a_+.50,a_+.95,brak+.5,brak+.95)); sq=-.9*math.exp(-max(0,t-stopT)*9)*(t>stopT)*(t<fall-.3)
        md=-.9 if .30<t<stopT else 1. if t<fall-.2 and t>stopT else .8 if t<.3 else -.6 if t<wedg+.7 else 1. if t<hold-.25 else .3-1.*sm(t,up,.3); lk=(.2*(1-i),1.1) if .3<t<1.5 else (.3*(1-i),-1.0) if t<go+.6 else (.1*(1-i),-.5) if t<hold-.25 else (.0,-.2) if t<up else (0,1.)
        f.pose(t,(CX+x,y,z-1.78+h_+.16*fl*(1+.5*math.sin(t*2+i))*(1 if t<go else .8)+jy),lk,md,sq if sq<-.02 else 0.,[b+.4*i for b in bl],on=on); hats[i].location=(0,0,(.30+.10*i)*fl+.04*jy); [show(o,on) for o in hats[i].children]
    # camera
    K=[(0.,0,.95,7.5,-.05),(1.0,0,.85,7.6,-.05),(1.9,.0,.25,7.9,-.20),(go-.15,.0,.25,7.9,.18),(go+.30,0,-.6,7.9,.02),(a_+.9,0,-1.25,7.2,0),(fall-.5,0,-1.1,7.0,0.03),(fall+.55,-.55,-.1,6.9,0),(spin+.25,G[0]+.22,G[2]+.10,3.35,0),(stop_+.05,G[0]+.22,G[2]+.10,3.2,0),(wedg+.05,XL+.28,z-2.10,3.05,-.10),(brak-.05,XL+.28,z-2.10,3.05,-.10),(brak+.75,0,-1.3,7.2,0),(hold-.3,0,-1.3,7.2,0),(hold+.35,.1,.55,7.95,0),(99,.1,.55,7.95,0)]
    for (t0,*a),(t1,*b) in zip(K,K[1:]):
        if t0<=t<t1: u=sm(t,t0,t1-t0); x,zt,wd,az=[p+(q-p)*u for p,q in zip(a[:2]+[math.log(a[2]),a[3]],b[:2]+[math.log(b[2]),b[3]])]; break
    q_=math.exp(-max(0,t-lock)*9)*math.sin((t-lock)*42)*(lock<t<lock+.8); A=np.array([x+.03*shk+.02*q_,0,zt+.10*shk+.03*q_]); camera(tuple(A+21.*np.array([math.sin(az)*math.cos(EL),-math.cos(az)*math.cos(EL),math.sin(EL)])),tuple(A),math.exp(wd))
    anchor("s0",(XL,-.3,z-2.5)); anchor("s1",(XR_,-.3,z-2.5)); anchor("f0",(CX+1.9,-1.3,-1.8)); anchor("f1",(CX+1.9,-1.3,z-1.8)); anchor("fl",(CX-1.9,-1.3,-1.8)); anchor("car",(CX,-1.3,z)); anchor("gov",tuple(G)); anchor("cw",(CWX,-.6,zw)); anchor("rp",(G[0]+RG,G[1],A[2]-.2)); a_t=math.radians(47); anchor("tip",(G[0]+.84*math.cos(a_t),G[1]-.2,G[2]+.84*math.sin(a_t))); anchor("tip2",(G[0]-.84*math.cos(a_t),G[1]-.2,G[2]-.84*math.sin(a_t))); anchor("wed",(XL,-.3,z-2.6)); [anchor(f"b{i}",(CX+x_,0,ZB[i])) for i,x_ in enumerate(DX)]
if __name__=="__main__": build(); run(pose)
