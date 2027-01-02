"""The story of the space pen: first pencils float through the capsule, their tips break off, one burns; then the pen of a pen company, and then a hundred of them."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.06
from onebox import *; from pencil import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["russ","true_","cd","a_","firs","tips","floa","burn","comp","paid","buys","two39","sovi","hund","total"]
russ,true_,cd,a_,firs,tips,floa,burn,comp,paid,buys,two39,sovi,hund,total=[Q(k,1e6) for k in E_]
TAU=math.tau; YW=4.6; WR=3.15; WZ=1.9; PR=(1.55,1.0)
def rnd(i,k): return float(np.sin(i*12.9898+k*78.233)*43758.5453%1)
def penbody(name,m1,m2,L=3.2):
    """a space pen: bullet shape, axis along y, writing tip at y=0"""
    return group(name,[lathe_y(name+"b",[(0,0),(.035,.02),(.05,.14),(.10,.22),(.20,.62),(.235,1.0),(.245,L*.52)],m1,28),lathe_y(name+"r",[(.262,L*.50),(.27,L*.515),(.27,L*.55),(.262,L*.565)],m2,28),lathe_y(name+"c",[(.245,L*.56),(.245,L*.90),(.215,L*.97),(.12,L),(0,L)],m1,28)])
def build():
    global yel,grn,gold,silver,pcs,tipo,flame,fl2,bills,pens,earth,glow
    S=reset("#0A1030",.62,expo=.40); lights(2100,760,size=6); area("win",(0,YW-.3,WZ),(0,-6,0),4,420,"#9CC8FF")
    wl=mat("hull","#E8EDF6",.55,coat=.2); dk=mat("seam","#8D9AB5",.6); pn=mat("panel","#C6D0E2",.5); n=96      # the wall with the round window
    V=[];F=[]
    for k in range(n+1):
        a=k*TAU/n; c,s=math.cos(a),math.sin(a); q=min(19./max(1e-6,abs(c)),13./max(1e-6,abs(s))); V+=[(WR*c,YW,WZ+WR*s),(q*c,YW,WZ+q*s)]
    F=[(2*k,2*k+1,2*k+3,2*k+2) for k in range(n)]; mesh("hullw",V,F,wl); V=[(WR*math.cos(k*TAU/n),y,WZ+WR*math.sin(k*TAU/n)) for y in(YW,YW+.7) for k in range(n)]; mesh("tun",V,[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)],pn)
    r=ring("wr",WR+.16,.20,mat("wrm","#F2A33A",.35,coat=.6),96,14); r.rotation_euler=(math.pi/2,0,0); r.location=(0,YW-.05,WZ); [ball("bolt",((WR+.16)*math.cos(a),YW-.26,WZ+(WR+.16)*math.sin(a)),.075,dk,14) for a in np.arange(12)/12*TAU+.13]
    [box("seamv",(x,YW-.02,-6),(.06,.06,9.5),dk,0) for x in(-11.6,-7.25,-2.9,2.9,7.25,11.6)]; [box("seamh",(0,YW-.02,z),(37,.06,.06),dk,0) for z in(-2.3,7.0)]
    con=mat("cons","#4B5A80",.5,coat=.2); box("desk",(0,YW-1.1,-5.6),(9.6,2.4,2.2),con,.18); cols=["#FF4D5E","#FFC93C","#38D39F","#4DA3FF","#FF7BC0","#FFFFFF"]; rg=np.random.default_rng(8)
    for i in range(44): c=cols[int(rg.integers(6))]; x=-4.2+(i%11)*.84; z=-4.95-.42*(i//11); box("btn",(x,YW-2.36,z),(.46,.16,.24),mat("btn"+c,c,.35,coat=.5,emit=.85 if rg.random()<.55 else .12),.05)
    earth=globe(6.2,mat("earthm","#FFFFFF",.5,"earth",spec=.3,coat=.3,emit=.16)); earth.location=(1.3,YW+15,-3.6); stars(150,y=YW+24,w=11,h=13)
    gm=mat("gold","#FFC23A",.18,metal=.85,spec=.8,emit=.05); sm_=mat("chrome","#F1F4F9",.14,metal=.9,spec=.8); gold=penbody("gp",gm,mat("gring","#FFFFFF",.2,metal=.8)); silver=penbody("sp",sm_,mat("bk","#20283C",.3,coat=.6)); w=wood("cedar",sc=(5.,.4,5.)); stl=mat("ferr","#C9D2E0",.25,metal=.85); er=mat("rub","#FF8FA8",.7); gr=graphite()
    pcs=[]
    for i,c in enumerate(("#FFC21F","#FFC21F","#F2404F","#35C48A")):
        L=3.0; h=[*half(f"u{i}",.25,.075,L,mat("pc"+c,c,.32,spec=.5,coat=.5),w,True,ta=.27),*half(f"d{i}",.25,.075,L,mat("pc"+c),w,False,ta=.27)]; ld=lead(f"l{i}",.075,L,gr,ta=.27); stub=lathe_y(f"s{i}",[(0,.17),(.050,.18),(.07,.27),(.074,.30)],gr,14); cap=[lathe_y(f"f{i}",[(0,L-.02),(.265,L-.02),(.265,L+.32),(0,L+.32)],stl,24),lathe_y(f"e{i}",[(0,L+.3),(.24,L+.3),(.24,L+.52),(.17,L+.60),(0,L+.61)],er,24)]; g=group(f"pz{i}",[*h,ld,stub,*cap]); pcs.append((g,ld,stub))
    tipo=[lathe_y(f"t{i}",[(0,0),(.055,.20),(.075,.27),(.05,.30),(0,.28)],gr,12) for i in range(16)]
    flame=ball("fla",(0,0,0),1,mat("flm","#FF6A13",.5,emit=1.5,alpha=.78),28); fl2=ball("flb",(0,0,0),1,mat("flm2","#FFC44D",.5,emit=2.2),24)
    gm2=mat("cash","#57C785",.8,emit=.05); cw=mat("cashw","#E9FFF1",.8); bills=[group(f"bl{i}",[box("b0",(0,0,0),(.92,.03,.46),gm2,.02),lathe_y("b1",[(0,-.022),(.14,-.022),(.14,.022),(0,.022)],cw,20)]) for i in range(16)]
    pens=[]
    for i in range(100):
        g=bpy.data.objects.new(f"q{i}",None); put(g); k=[]
        for o in silver.children: c=bpy.data.objects.new(o.name+str(i),o.data); put(c); c.parent=g; k.append(c)
        pens.append((g,k))
    yel=Friend("yellow",-2.0,0,-.9,1.08,hat=None); grn=Friend("green",2.0,0,-.9,1.08,hat=None)
def put_(g,at,d,roll=0.,sc=1.):
    """the y axis of an object along d"""
    y=Vector(d).normalized(); x=y.cross(Vector((0,1,0))); x=x.normalized() if x.length>1e-3 else Vector((1,0,0)); z=x.cross(y); g.matrix_basis=Matrix.Translation(Vector(at))@Matrix((x,y,z)).transposed().to_4x4()@Matrix.Rotation(roll,4,"Y")@Matrix.Diagonal((sc,sc,sc,1))
def vis(g,on): [show(o,on) for o in g.children]
def pose(t):
    bl=[1.5,4.9,8.0,11.4,14.7,18.3,21.5,24.8,27.7]; fl=lambda i,a=.16:(a*math.sin(t*(.62+.07*i)+i*1.7),0,a*math.sin(t*(.71+.06*i)+i*2.9)); earth.rotation_mode="ZYX"; earth.rotation_euler=(.35,0,-1.0+.05*t); BRK=tips+.30
    # two stories: the golden pen on the left, the pencil on the right; then pencils for both
    g0=1-sm(t,firs-.35,.5); up_=sm(t,0,.5); q=fl(1); put_(gold,(-2.05+q[0]-5.5*(1-g0),-1.2,1.62+q[2]+.8*(1-g0)),(math.cos(t*.5+2.2),.25,math.sin(t*.5+2.2)),t*1.2,1.0); vis(gold,g0>.01)
    ru=pop_(t,russ-.1); q=fl(2); dp=(-math.cos(.9+.28*math.sin(t*.5)),.15,-math.sin(.9+.28*math.sin(t*.5)))
    def pc(i,at,d,on,roll=0.,sc=1.): g,ld,st=pcs[i]; put_(g,at,d,roll,sc); b=t>BRK+.12*(i%3); vis(g,on); show(ld,on); show(st,False); broke=b and on; ld.scale=(1,1,1); return g.matrix_basis.copy(),b
    M=[]; c_=sm(t,comp-.3,.5); e0=sm(t,firs-.15,.45); M.append(pc(0,(2.05+q[0]+5.*c_,-1.2,2.1+q[2]),dp,ru>.01 and c_<1,t*.6,max(.01,ru)))
    q=fl(3); M.append(pc(1,(-2.0+q[0]-6*(1-e0)-5.*c_,-1.2,2.0+q[2]),(.62,.15,-.78),e0>.01 and c_<1,-t*.5)); more=[((3.72,-.9,2.95),(-.05,.1,-.95)),((-3.72,-.7,2.75),(.06,.1,-.95))]
    for i,(p,d) in enumerate(more): e_=sm(t,firs+.15+.14*i,.5); q=fl(4+i,.22); a=.20*math.sin(.6*t+2.1*i); M.append(pc(2+i,(p[0]+q[0]+(1-e_)*(6 if p[0]>0 else -6),p[1],p[2]+q[2]-7*c_),(d[0]*math.cos(a)-d[2]*math.sin(a),d[1],d[0]*math.sin(a)+d[2]*math.cos(a)),e_>.01 and c_<1))
    # the tips: five break off, more of them keep drifting around
    for i,o in enumerate(tipo):
        j=i%4; m,b=M[j]; T=BRK+.12*(j%3)+.45*(i//4); u=t-T; on=u>0 and c_<1; show(o,on)
        if not on: continue
        s0=m@Vector((0,0,0)); a=rnd(i,1)*TAU; v=.75+.75*rnd(i,2); k=(1-math.exp(-.55*u))/.55; x=s0.x*.9+v*math.cos(a)*k; z=s0.z*.8+.3+v*math.sin(a)*k; put_(o,(x+.1*math.sin(t+i),-1.9-.2*(i%3),z-8*c_),(math.cos(a+u*(1.6+rnd(i,3))),.2,math.sin(a+u*(1.6+rnd(i,3)))),u*2,1.9*min(1,u*8))
    # one pencil burns: in weightlessness a flame is a ball
    f=sm(t,burn-.1,.35)*(1-sm(t,comp-.35,.3)); p=M[0][0]@Vector((0,.35,0)); w_=1+.06*math.sin(t*23)+.04*math.sin(t*37); flame.location=tuple(p); flame.scale=(max(.001,.62*f*w_),)*3; fl2.location=tuple(p); fl2.scale=(max(.001,.27*f*w_),)*3; show(flame,f>.01); show(fl2,f>.01)
    # money flies around the golden pen; then it comes out of the pen company's own pocket
    for i,o in enumerate(bills):
        a=i*TAU/16+t*.5; on=g0 if t<firs+.3 else 0.; r=1.75+.35*rnd(i,5); q=sm(t,.1+.05*i,.4); put_(o,(-2.0+r*math.cos(a)*1.0-6*(1-g0),-.9-.7*math.sin(a),1.6+r*math.sin(a)*.95),(.25*math.sin(a*2),1,.3*math.cos(a+i)),t*.8+i,max(.01,.85*q)); vis(o,on>.01 and q>.01)
    # the space pen
    b=sm(t,comp-.1,.6); s_=sm(t,sovi-.2,.7); q=fl(5,.10); an_=-.62+.30*math.sin(t*.45); d_=np.array([math.cos(an_),.12,math.sin(an_)]); k_=1.35-.35*s_; put_(silver,tuple(np.array([q[0]-.1,-1.7,2.35+q[2]+9*(1-b)**2])-d_*1.6*k_),tuple(d_),t*1.1,k_); vis(silver,b>.001)
    for i,(g,k) in enumerate(pens):
        T=hund-.35+1.15*rnd(i,1); u=sm(t,T,.75); gx=(i%10-4.5)*.84+.5*(rnd(i,2)-.5); gz=(i//10-4.5)*.80+.5*(rnd(i,3)-.5); y=-.9+2.3*rnd(i,4); a=rnd(i,5)*TAU+(rnd(i,6)-.5)*1.3*t; put_(g,(gx+(1-u)*(8+3*rnd(i,7)),y,gz+.3+.14*math.sin(t*.8+i)),(math.cos(a),.35*math.sin(i),math.sin(a)),t+i,.50); [show(o,u>.001) for o in k]
    # the two
    wonder=sm(t,true_-.05,.3)*(1-sm(t,a_,.2)); oops=sm(t,BRK,.25)*(1-sm(t,comp-.1,.4)); sq=sm(t,sovi-.1,.5)
    for i,(fr,s1) in enumerate(((yel,-1),(grn,1))):
        q=fl(i,.14); turn=sum(k*sm(t,T,.9) for T,k in(((a_+.05,TAU*s1),) if i==0 else ((a_+.05,TAU*.5),(comp-.1,TAU*.5)))); at=(s1*2.0+q[0]+(.25*s1)*sq,.0,-1.15+q[2]-.5*sq); look=(.35*s1*-1,.9) if t<BRK or t>comp else (math.sin(t*2.1+i*2),.6*math.cos(t*1.7+i)); fr.pose(t,at,look,1.-1.2*wonder-1.9*oops,0,[b_+.5*i for b_ in bl]); th=s1*(.16*math.sin(t*.55+i)+.0)+turn; tilt(fr,Matrix.Translation(fr.h.location)@Matrix.Rotation(th,4,"Y")@Matrix.Translation(-Vector(fr.h.location)))
    az=math.radians(4*math.sin(t*.4)); z1=sm(t,comp-.2,.9)*(1-sm(t,sovi-.3,.7)); w=8.5-.25*sm(t,0,1.5)-1.1*z1; A=np.array([0,0,.15])+z1*np.array([0,0,.55]); el=math.radians(2); camera(tuple(A+27*np.array([math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)])),tuple(A),w)
    anchor("gold",(-2.05,-1.2,3.35)); anchor("pc",(2.05,-1.2,3.45)); anchor("pen",(0,-1.7,1.75)); anchor("price",(1.7,-1.7,3.0)); anchor("tip",tuple(M[1][0]@Vector((0,.1,0)))); anchor("fire",tuple(p))
def pop_(t,T,d=.3): u=min(1,max(0,(t-T)/d)); return 0 if u<=0 else 1+2.7*(u-1)**3+1.7*(u-1)**2
if __name__=="__main__": build(); run(pose)
