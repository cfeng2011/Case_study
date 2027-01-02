"""How a vending machine spots a fake coin: the coin rolls past a strong magnet, currents swirl in the metal and brake it. The speed decides how far it jumps. Brake ~ conductivity / density: plastic 0, a clad quarter 1, aluminum 3.1 (computed from 5.8e7 and 0.3e7 S/m, 8,920 and 2,700 kg/m3).
Places: x=0 the machine from outside, x=60 inside."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party
from giants import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q_=lambda k,d=0.: B_.get(k,d); E_=["wit","but","sti","sow","oa","ob","oc","cd","go","a_","slo","w0","cur","bra","rea","rig","jmp","slt","pla","tfa","alu","tmu","tsh","ste","stu","nev","jus","jum","total"]
wit,but,sti,sow,oa,ob_,oc,cd,go,a_,slo,w0,cur,bra,rea,rig,jmp,slt,pla,tfa,alu,tmu,tsh,ste,stu,nev,jus,jum,total=[Q_(k,1e6+i) for i,k in enumerate(E_)]
I=60.; TH=.13; CUT=wit-.06
# ---------- physics: a rail with a magnetic brake
XE,ZE,SL,XM,WM=-.70,1.30,.20,-1.70,.85; R0=.52; A0,V0,X0=3.,3.2,-5.9; KQ=1.5; FALL=3.6; T_=.5; GR_=2*FALL/T_**2
def roll(k):
    x,v,t,o=X0,V0,0.,[]; dt=5e-4
    while x<XE: o.append((t,x,v)); v+=(A0-(k*v if abs(x-XM)<WM else 0))*dt; x+=v*dt; t+=dt
    return np.array(o+[(t,XE,v)])
RUN=dict(plastic=roll(0.),quarter=roll(KQ),alu=roll(KQ*3.14)); VE={k:r[-1,2] for k,r in RUN.items()}; XL={k:XE+v*T_ for k,v in VE.items()}
rail=lambda x: ZE+SL*(XE-x)+R0*math.hypot(1,SL)
def path(k,tau):
    """tau = time since the jump (negative: on the rail) -> x,z,speed"""
    r=RUN[k]
    if tau<=0: u=r[-1,0]+tau; return (float(np.interp(u,r[:,0],r[:,1])) if u>=0 else X0+V0*u),None
    u=min(tau,T_); x=XE+VE[k]*u; z=ZE+R0-.5*GR_*u*u; b=tau-T_
    if b>0: z+=.34*abs(math.sin(min(b,.5)/.25*math.pi))*math.exp(-b*5)*(b<.5)
    return x,z
# ---------- things
def coin(name,R,col,metal,edge=None,emit=.06):
    """a coin that looks to -y, origin in its middle, with a face"""
    m=mat("cf"+name,col,.36,"coinq",metal=metal,coat=.35,emit=emit); e=mat("ce"+name,edge or col,.34,metal=metal,coat=.35,emit=emit); h=TH*R/R0/2; b=lathe("cb",[(0,-h),(R*.97,-h),(R,-h*.7),(R,h*.9),(R*.985,h*1.25),(R*.93,h*1.25),(R*.92,h)],e,72); b.matrix_basis=Matrix.Rotation(math.pi/2,4,"X"); crisp(b,40); n=72; q=[(.925*R*math.cos(a),-h,.925*R*math.sin(a)) for a in np.arange(n)/n*math.tau]
    d=mesh("cd",q,[tuple(range(n))],m,[(.5+.5*x/R,.5+.5*z/R) for x,_,z in q],smooth=False); g=group("coin",[b,d]); return g,Eyes(g,Matrix.Translation((0,-h-.03*R,.36*R))@Matrix.Scale(R*.84,4),gap=.40,mouth=-.40,wide=.22)
def can(col):
    w=mat("canw","#F7F9FF",.35,coat=.5); return group("can",[lathe("cn",[(0,-.46),(.24,-.46),(.30,-.38),(.30,.36),(.245,.45)],mat("can"+col,col,.28,coat=.6,emit=.10),30),lathe("cnb",[(.303,-.12),(.303,.14)],w,30),lathe("cnt",[(.245,.45),(.235,.48),(.21,.45),(0,.45)],mat("cantop","#D5DCE8",.25,metal=.8,coat=.3),30)])
CC=["#F2404F","#FFC21F","#2FA84F","#3E7BFA","#FF7FC0","#FF8A1F","#7C4DFF","#19C5C0"]
def machine():
    r=mat("mred","#E5383B",.34,coat=.5,emit=.04); rd=mat("mrd","#B8242E",.4,coat=.4); cr=mat("mcr","#F6F1E6",.4,coat=.4,emit=.04); dk=mat("mdk","#101B33",.5); si=mat("msi","#C6D0DE",.28,metal=.8,coat=.3)
    box("mb",(0,0,3.8),(4.7,2.6,7.2),r,.22); box("mback",(-.47,-1.32,4.05),(3.2,.06,3.95),mat("mbk","#27407A",.7,emit=.25),0); box("ml",(-2.20,-1.65,4.05),(.30,.72,3.95),r,.06); box("mr",(1.72,-1.65,4.05),(1.26,.72,3.95),cr,.08); box("mh",(0,-1.65,6.72),(4.7,.78,1.42),mat("mhd","#FFD23F",.36,coat=.5,emit=.05),.14); box("mu",(0,-1.65,1.15),(4.7,.72,1.86),rd,.10)
    for i in range(3): box("sh",(-.47,-1.66,2.10+1.30*i),(3.2,.66,.08),si,.02)
    k=0
    for i in range(3):
        for j in range(4): g=can(CC[(k*3+i)%8]); g.location=(-1.64+.78*j,-1.68,2.10+1.30*i+.51); k+=1
    for z in(5.96,): box("lamp",(-.47,-1.9,z),(3.0,.12,.07),mat("lampm","#FFF6DA",.5,emit=4.),.02)
    box("out",(-.35,-2.02,1.06),(2.5,.04,.86),dk,0); [box("fl",(-.35+g*1.30,-2.04,1.06),(.12,.12,1.06),si,.03) for g in(-1,1)]; [box("fl",(-.35,-2.04,1.06+g*.48),(2.72,.12,.12),si,.03) for g in(-1,1)]
    box("plate",(1.72,-2.03,4.62),(.66,.06,1.0),si,.05); box("slit",(1.72,-2.065,4.62),(.10,.02,.66),dk,0); box("disp",(1.72,-2.02,5.55),(.92,.04,.44),dk,.02); n=number("25¢",mat("led","#45F0A0",.5,emit=1.6),.62,.26); n.matrix_world=Matrix.Translation((1.72,-2.05,5.55))@Matrix.Rotation(math.pi/2,4,"X")
    for i in range(3):
        for j in range(3): box("key",(1.72+.30*(j-1),-2.05,3.62-.30*i),(.22,.10,.22),mat("key"+str((i+j)%3),("#3E7BFA","#FF8A1F","#2FA84F")[(i+j)%3],.4,coat=.4),.04)
    [box("foot",(g*1.9,0,.1),(.7,2.2,.24),dk,.04) for g in(-1,1)]; h=group("mhead",[]); return Eyes(h,Matrix.Translation((0,-2.06,6.90))@Matrix.Scale(1.05,4),gap=.62,mouth=-.34,wide=.42)
def magnet():
    """horseshoe with the poles down, origin in the middle of the bend"""
    a=np.linspace(0,math.pi,30); O,N=1.0,.46; z1=-.72; rd=[(O*math.cos(q),O*math.sin(q)) for q in a]+[(-O,z1),(-N,z1)]+[(N*math.cos(q),N*math.sin(q)) for q in a[::-1]]+[(N,z1),(O,z1)]
    n=len(rd); V=[(x,-.26,z) for x,z in rd]+[(x,.26,z) for x,z in rd]; F=[]; h=30        # front and back as strips, so that the concave shape stays clean
    out=list(range(0,30)); inn=[32+i for i in range(30)][::-1]
    for i in range(29): F+=[(out[i],out[i+1],inn[i+1],inn[i]),(n+out[i],n+inn[i],n+inn[i+1],n+out[i+1])]
    F+=[(29,30,31,32),(n+29,n+32,n+31,n+30),(0,61,62,63),(n,n+63,n+62,n+61)]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    o=crisp(mesh("mag",V,F,mat("magr","#E8283C",.30,coat=.6,emit=.06)),30); t=mat("magt","#DDE4EE",.25,metal=.7,coat=.4,emit=.06); g=group("magnet",[o]+[box("tip",(s*.73,0,z1-.20),(.54,.53,.42),t,.03) for s in(-1,1)]); return g,Eyes(g,Matrix.Translation((0,-.28,.80))@Matrix.Scale(.52,4),gap=.46,mouth=-.55,wide=.30)
def build():
    global me,mg,mE,CO,OU,dots,cn,sky,binl
    party.RX=-.16; room("#4A66A8",.85,z=0.,wall=4.2,frames=False,wtex="wall"); lights(2300,900,key=(-9,-12,19)); area("front",(3,-16,7),(0,0,3.5),8,900,"#FFF4E0"); me=machine(); sky=Sky()
    OU=dict(quarter=coin("quarter",.92,"#DCE4F0",.45,"#D98A4A"),plastic=coin("plastic",.92,"#FF4FA3",0.,"#D42A7E",.10)); cn=can("#2FA84F")
    # inside
    w=mat("inw","#2B1D52",.6,metal=.15,coat=.2); w2=mat("inw2","#3C2A70",.55,metal=.15,coat=.25); si=mat("msi"); box("pan",(I,1.3,0),(20,.3,24),w,0); [box("pa",(I+x,1.1,z),(a,.14,b),w2,.06) for x,z,a,b in((-1.9,2.6,3.8,3.9),(1.45,3.1,2.3,2.9),(1.3,-1.85,4.4,4.7),(-2.7,-2.3,2.6,4.2),(0,6.6,7.6,2.6),(0,-6.6,7.6,3.4))]
    for x,z,a,b in((-1.9,2.6,3.8,3.9),(1.45,3.1,2.3,2.9),(1.3,-1.85,4.4,4.7),(-2.7,-2.3,2.6,4.2)):
        for p in(-1,1):
            for q in(-1,1): ball("bolt",(I+x+p*(a/2-.20),1.0,z+q*(b/2-.20)),.09,si,16)
    for i,(c,x) in enumerate((("#FFC21F",3.14),("#3E7BFA",3.38),("#45F0A0",3.62))): u=np.linspace(0,1,40); mesh("wire",*tube(np.stack([I+x+.10*np.sin(u*9+i),.85+0*u,8-16*u],1),.07,8),mat("wr"+c,c,.5,coat=.4))
    area("ik",(I-6,-11,9),(I,0,.5),5,1500,"#FFF0DA"); area("if",(I+8,-10,1),(I,0,-.5),7,620,"#CFE0FF")
    L=5.6; x=XE-L/2+.02; z=ZE+SL*(XE-x); o=box("rail",(0,0,-.11),(L*math.hypot(1,SL),.62,.22),mat("railm","#FFC21F",.34,coat=.6,emit=.06),.05); o.matrix_world=Matrix.Translation((I+x,-.58,z))@Matrix.Rotation(math.atan(SL),4,"Y")@Matrix.Translation((0,0,-.11)); [box("arm",(I+q,.25,ZE+SL*(XE-q)-.20),(.20,1.5,.16),si,.04) for q in(-1.0,-2.6,-4.4)]
    zb=ZE-FALL; binl=[]
    for k,c,d in(("alu","#E5383B","#B8242E"),("quarter","#2FA84F","#1E7A38"),("plastic","#E5383B","#B8242E")):
        x=XL[k]-(.05 if k!="alu" else 0); W=1.10; m,n=mat("bn"+c,c,.38,coat=.5,emit=.05),mat("bd"+d,d,.5); box("bf",(I+x,-.58,zb-.08),(W,1.0,.16),n,.03); box("bb",(I+x,-.04,zb+.42),(W,.10,1.0),n,.03); [box("bs",(I+x+g*(W/2-.03),-.58,zb+.18),(.07,1.0,.52),m,.02) for g in(-1,1)]; box("bp",(I+x,-1.10,zb+.06),(W+.02,.10,.46),m,.04); binl.append(x)
    mg,mE=magnet(); CO=dict(quarter=coin("q2",R0,"#DCE4F0",.45,"#D98A4A"),plastic=coin("p2",R0,"#FF4FA3",0.,"#D42A7E",.10),alu=coin("a2",R0,"#BFE0FF",.35,"#9CC8EE"),steel=coin("s2",R0,"#5A657C",.55,"#465066")); dots={}
    for k,c in(("quarter","#45F0A0"),("plastic","#FF7FC0"),("alu","#BFE0FF")):
        m=mat("dot"+c,c,.5,emit=.7); dots[k]=[(ball("dot",(I+path(k,u)[0],-.58,path(k,u)[1]),.055,m,12),u) for u in np.arange(1,10)*.05]
def key_(t,K):
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<=b: u=min(1,max(0,(t-a)/max(1e-6,b-a))); u=u*u*(3-2*u); return [lerp(p,q,u) for p,q in zip(x,y)]
    return K[-1][1]
def where(t):
    """x,z (relative to the inside), turn of every coin"""
    o={}; jq,jp,ja=jmp+.22,tfa-.36,tsh-.34
    # the real quarter
    if t<sow: x=-1.70; h=max(hop(t,but+.10,.62,.55),hop(t,sti-.12,.62,.55)); o["quarter"]=(x,rail(x)+h,0.)
    elif t<jq:
        x=key_(t,[(sow,(-1.70,)),(sow+.75,(-2.95,)),(a_+.18,(-2.95,)),(a_+1.15,(-2.42,))])[0] if t<a_+1.15 else None
        if x is None:
            K=[(a_+1.15,-2.42),(w0+.2,-2.20),(bra+1.0,-1.62),(jq-.32,-1.28)]; x=float(np.interp(t,*zip(*K)))
            if t>jq-.32: q0=path("quarter",-.16)[0]; u=(t-jq+.32)/.32; x=path("quarter",-.16*(1-u*u) if u<1 else 0)[0]; x=lerp(-1.28,x,min(1,u*1.6)) if u<.625 else x
        if sow+.75<t<a_+.18: x+=.05*math.sin((t-sow)*4.2)
        o["quarter"]=(x,rail(x),(x+1.70)/R0)
    else: x,z=path("quarter",t-jq); e_=(x+1.70)/R0; f=math.tau*round(e_/math.tau+.15); u=sm(t,jq+.12,T_+.1); o["quarter"]=(x,z,lerp(e_,f,u))
    for k,j,w in(("plastic",jp,1.),("alu",ja,1.25)):
        u=t-j; u=u*w if u<0 else u
        if t>j-1.6: x,z=path(k,u); z=rail(x) if z is None else z; e_=(x-XE)/R0; f=math.tau*round(((XL[k]-XE)/R0)/math.tau); o[k]=(x,z,lerp(e_,f,sm(u,.05,T_+.05)) if u>0 else e_)
    if t>ste+.05:
        u=min(1,max(0,(t-ste-.05)/(stu-ste-.08))); x=lerp(-4.9,-1.70,u**1.5); g=sm(t,stu-.12,.10); o["steel"]=(x,rail(x)+.14*g,(x+1.70)/R0*(1-g)+.05*math.sin(t*46)*math.exp(-max(0,t-stu)*5)*g)
    return o
def pose(t):
    A=t<CUT or t>=nev-.06; E=t>=nev-.06; J=math.sin
    sky.pose(lin("#4A66A8")[:3],lin("#4A66A8")[:3],1.,0.,.5,("#4A66A8",.85 if A else .80))
    # outside
    jn=CUT-.46 if not E else jum-.20; u=sm(t,jn,.34); v=sm(t,jn+.30,.14); G,e=OU["quarter"]; p0,p1=Vector((2.82,-3.3,.93)),Vector((1.72,-2.75,4.62)); p=p0.lerp(p1,u)+Vector((0,-.5*math.sin(u*math.pi),1.1*math.sin(u*math.pi)+.55*abs(J(t*5.2))*(1-u)*(not E or t<jn))); p.y+=1.75*v; k=lerp(1.,.30,u); vis(G,A and v<.98); G.matrix_world=Matrix.Translation(p)@Matrix.Rotation(-math.pi/2*sm(t,jn+.18,.16)*1.,4,"Z")@Matrix.Rotation(.16*J(t*5.2)*(1-u),4,"Y")@Matrix.Scale(k,4); e.pose((-.8,.7),on=A and v<.98)
    G,e=OU["plastic"]; vis(G,A); G.matrix_world=Matrix.Translation((-2.82,-3.3,.93+.40*abs(J(t*5.2+1.3))*(not E)))@Matrix.Rotation(.16*J(t*5.2+1.3)*(1 if not E else .35),4,"Y"); e.pose((.8,.7),on=A,oh=(not E and t>1.25),sad=E)
    if not E: me.pose((.95*(1 if int(t/.62)%2 else -1),-.8),closed=False,oh=.95<t<1.5,on=A)
    else: me.pose((.5,-.8),closed=t<jum+.30,on=A)
    c0=jum+.50; vis(cn,E and t>c0); u=min(1,max(0,(t-c0)/.34)); b=max(0,t-c0-.34); y=lerp(-1.7,-3.25,u)-.75*(1-math.exp(-b*2.4)); z=lerp(1.02,.32,u*u)+.26*abs(math.sin(min(b,.3)/.3*math.pi))*(b<.3); cn.matrix_world=Matrix.Translation((-.35,y,z))@Matrix.Rotation(-(y+1.7)/.30,4,"X")@Matrix.Rotation(math.pi/2,4,"Y")
    # inside
    N=not A; W=where(t) if N else {}; dz=3.6*(1-sm(t,CUT-.04,.26)) ; bz=.10*abs(J((t-CUT-.22)*13))*math.exp(-max(0,t-CUT-.22)*6)*(t>CUT+.22); wb=.035*J(t*50)*math.exp(-max(0,t-stu)*4)*(t>stu); vis(mg,N); mg.matrix_world=Matrix.Translation((I+XM+wb,0,2.78+dz+bz))
    def see(k): x,z,_=W[k]; d=Vector((x-XM,z-3.45)); d=d/max(.6,d.length); return (d.x,d.y)
    f="steel" if t>ste else "alu" if t>alu-.2 else "plastic" if t>pla else "quarter"
    if N: mE.pose(see(f) if f in W else (0,-1),oh=(but+.3<t<but+.9) or stu<t<stu+.5,closed=any(abs(t-b)<.06 for b in (oa,cd+1,bra,slt+.4,tsh+.4)),on=True)
    else: mE.pose(on=False)
    for k,(G,e) in CO.items():
        on=k in W; vis(G,on)
        if not on: e.pose(on=False); continue
        x,z,q=W[k]; G.matrix_world=Matrix.Translation((I+x,-.58,z))@Matrix.Rotation(q,4,"Y"); ld={"quarter":jmp+.22+T_,"plastic":tfa-.36+T_,"alu":tsh-.34+T_,"steel":stu}[k]; e.pose((.5,.7) if k=="quarter" and t<sow else (.8,0) if t<ld else (0,.3),oh=(k=="quarter" and (but+.55<t<but+1.1 or bra+.2<t<rea)) or (k!="quarter" and ld-.5<t<ld+.15),closed=(k=="quarter" and any(abs(t-b)<.06 for b in(sow+1.4,cd+.6,rig,slt+1.2))),sad=k!="quarter" and t>ld+.15,on=True)
    for k,j in(("quarter",jmp+.22),("plastic",tfa-.36),("alu",tsh-.34)):
        for o,u in dots[k]: show(o,N and t>j+u)
    # camera
    if A:
        zt=3.55; el,az=math.radians(5),.0; u=sm(t,CUT-.42,.42) if not E else 0.; to=Vector((lerp(0,1.72,u),-1.5*u,lerp(zt,4.62,u))); wd=lerp(8.55-.25*sm(t,0,1.6),1.3,u) if not E else 8.6-.3*sm(t,nev,3); D0=26
    else:
        el=math.radians(5); x,z,_=W["quarter"]; cl=sm(t,a_+.55,.7)*(1-sm(t,rea-.10,.75)); mm=1-sm(t,but-.14+2.05,.6); az=.06; full=(-.10,.50,6.9); near=(x*.55-1.70*.45,2.42,3.15); mid=(-1.50,1.80,5.2)
        q=[lerp(a,b,mm) for a,b in zip(full,mid)]; q=[lerp(a,b,cl) for a,b in zip(q,near)]; to=Vector((I+q[0],-.3,q[1])); wd=q[2]; D0=26
    dv=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el))); camera(tuple(to+dv*D0),tuple(to),wd); bpy.context.scene.camera.data.clip_end=300
    if N:
        f="steel" if t>ste else "alu" if t>alu-.2 else "plastic" if t>pla else "quarter"
        if f in W: x,z,_=W[f]; anchor("c",(I+x,-.66,z)); anchor("ce",(I+x+R0,-.66,z))
        anchor("bq",(I+XL["quarter"],-1.15,ZE-FALL+.06)); anchor("bp",(I+XL["plastic"]-.05,-1.15,ZE-FALL+.06)); anchor("ba",(I+XL["alu"],-1.15,ZE-FALL+.06)); anchor("m",(I+XM,-.3,3.5))
    else: anchor("f",(-2.82,-3.3,1.9)); anchor("r",(2.82,-3.3,1.9))
if __name__=="__main__": build(); run(pose)
