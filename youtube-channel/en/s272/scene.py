"""Water stuck in the ear: a friend's head, cut open at the side, so that you see the ear canal. A small drop sticks to the walls in every position (surface tension); with more water it becomes too heavy, and with the ear down everything runs out.
Everything that belongs to the head lies in one frame: x to the ear, z up, the cut in front of the canal is the plane y=YC. u = place in the canal (0 at the ear, 1 at the eardrum)."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party
from giants import *
from onebox import tilt,body
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q_=lambda k,d=0.: B_.get(k,d); E_=["stu","gets","oa","ob","oc","cd","go","a_","mor","sma","stk","shk","ten","mot","jet","add","hvy","hld","tip_","run_","stl","doc","nev","swa","total"]
stu,gets,oa,ob_,oc,cd,go,a_,mor,sma,stk,shk,ten,mot,jet,add,hvy,hld,tip_,run_,stl,doc,nev,swa,total=[Q_(k,1e6+i) for i,k in enumerate(E_)]
RH=2.3; YC=-.62; RC=.42; ZC=-.10; FL=-3.4; X0,X1=2.22,.86      # head, cut, canal, height of the middle of the head, floor; the canal goes from X0 to X1
def cx(u):
    """centre of the canal"""
    return np.array([X0+(X1-X0)*u,YC,.13*math.sin(math.tau*max(0.,min(1.,u)))])
def carve(o,tool,name):
    k=o.modifiers.new("b","BOOLEAN"); k.operation="DIFFERENCE"; k.object=tool; k.solver="MANIFOLD"; bpy.context.view_layer.update(); g=bpy.context.evaluated_depsgraph_get(); e=bpy.data.meshes.new_from_object(o.evaluated_get(g)); bpy.data.objects.remove(tool); bpy.data.objects.remove(o); return put(bpy.data.objects.new(name,e))
UE=-.34; V0,G0=3.0,15.       # place of the edge of the ear, speed there, gravity of the scene
def way(u,M):
    """place u of the water's way in the world: in the canal, outside the ear a falling curve"""
    L=abs(X0-X1)
    if u>=UE: return np.array(M@Vector(cx(u)))
    k=(UE-u)*L/V0; a=(M.to_3x3()@Vector((1,0,0))).normalized(); return np.array(M@Vector(cx(UE)))+np.array(a)*V0*k+np.array([0,0,-G0/2*k*k])
def plug(u0,u1,M=Matrix.Identity(4),r=RC*.985,n=34,m=28,cap=.72,pw=2.6):
    """the water: a body with round ends from u0 to u1"""
    L=abs(X0-X1); s0,s1=u0*L,u1*L; S=s0+(s1-s0)*(1-np.cos(np.linspace(0,math.pi,n)))/2; V=[]; h_=min(r*cap,(s1-s0)*.49)
    for s in S:
        d=min(s-s0,s1-s); q=r*max(0.,1-(max(0.,h_-d)/h_)**pw)**(1/pw); c=way(s/L,M); e=way(s/L+.01,M)-way(s/L-.01,M); e/=np.linalg.norm(e); N=np.array([-e[2],0,e[0]]); V+=[tuple(c+q*(math.cos(a)*N+math.sin(a)*np.array([0,1.,0]))) for a in np.arange(m)/m*math.tau]
    return V
EAR=[(2.22,RC),(2.36,.50),(2.43,.74),(2.50,1.00),(2.64,1.16),(2.82,1.20),(2.93,1.13),(2.96,1.02),(3.05,1.00),(3.11,1.10),(3.11,1.28),(3.02,1.42),(2.84,1.48),(2.64,1.42),(2.44,1.24),(2.26,1.06),(2.08,.98),(1.74,1.02)]
def smoothed(p,n=5):
    """the same outline with round corners (Catmull-Rom)"""
    p=[np.array(q,float) for q in p]; q=[2*p[0]-p[1]]+p+[2*p[-1]-p[-2]]; o=[]
    for i in range(1,len(q)-2):
        for k in np.arange(n)/n: a,b,c,d=q[i-1:i+3]; o.append(.5*((2*b)+(c-a)*k+(2*a-5*b+4*c-d)*k*k+(3*b-a-3*c+d)*k**3))
    return [tuple(x) for x in o]+[tuple(p[-1])]
def sec(x,r,c,s_):
    """a point of the ear: x along the canal, r away from its axis, direction (c up, s_ to the back)"""
    w=min(1.,max(0.,(r-RC)/.45)); return (x+.10*c*w,YC+r*s_*(1-.38*w),r*c*(1+w*(.30 if c>0 else -.14)))
def ear():
    """half an ear (a shell around the canal's axis), the canal as half a pipe, the eardrum and the cut face in the plane y=YC"""
    p=smoothed(EAR); k=len(p); n=40; sk=mat("skinyellow"); fl=mat("flesh","#FF9C8C",.6,spec=.3,coat=.15); dk=mat("canal","#D9535F",.55,spec=.3,coat=.25); V=[]; F=[]
    for i in range(n+1): a=math.pi*i/n; V+=[sec(x,q,math.cos(a),math.sin(a)) for x,q in p]
    for i in range(n): F+=[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for j in range(k-1)]
    o=mesh("ear",V,F,sk); U=np.linspace(0,1,40); m=24; W=[(cx(u)[0],YC+RC*math.sin(a),cx(u)[2]+RC*math.cos(a)) for u in U for a in np.linspace(0,math.pi,m)]; kids=[mesh("pipe",W,[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(39) for j in range(m-1)],dk)]
    c=cx(1.); h=[(c[0]-.03,YC+RC*math.sin(a),c[2]+RC*math.cos(a)) for a in np.linspace(0,math.pi,24)]; h2=[(x+.06,y,z) for x,y,z in h]; kids.append(mesh("drum",h+h2,[tuple(range(24)),tuple(range(47,23,-1))]+[(i,i+1,25+i,24+i) for i in range(23)]+[(23,0,24,47)],mat("drumm","#FFF1E0",.35,coat=.4,emit=.12),smooth=False))
    for g in(1,-1):
        e=[(x,z) for x,_,z in(sec(x,q,g,0) for x,q in p)][::-1]; w=[(cx(u)[0],cx(u)[2]+g*RC) for u in U]; t=1.20 if g>0 else -1.0; P_=[(.38,t),(1.55,t)]+e+w[1:]+[(c[0]-.03,c[2]),(.38,c[2])]; kids.append(mesh("cut",[(x,YC,z) for x,z in P_],[tuple(range(len(P_)))],fl,smooth=False))
    A=np.linspace(.18,math.pi*.80,26); kids+=[mesh("helix",*tube([(2.60+.10*math.cos(a),YC+.04+.44*math.sin(a),.80*math.cos(a)*(1.30 if math.cos(a)>0 else .86)) for a in A],[.05+.07*math.sin(math.pi*min(1,max(0,(a-.18)/(A[-1]-.18)))) for a in A],12),sk)]
    for q in kids: q.parent=o
    return o
def jet_():
    g=mat("jetg","#8E9BB3",.35,coat=.5); d=mat("jetd","#5D6A84",.4,coat=.4); b=lathe("jb",[(0,-1.5),(.06,-1.40),(.15,-1.0),(.21,-.4),(.23,.5),(.19,1.1),(.15,1.25),(0,1.25)],g,24); b.rotation_euler=(0,-math.pi/2,0)
    w=mesh("jw",[(-.1,-.15,-.02),(.95,-1.15,-.02),(1.2,-1.15,-.02),(1.05,-.1,-.02),(1.05,.1,-.02),(1.2,1.15,-.02),(.95,1.15,-.02),(-.1,.15,-.02),(-.1,-.15,.03),(.95,-1.15,.03),(1.2,-1.15,.03),(1.05,-.1,.03),(1.05,.1,.03),(1.2,1.15,.03),(.95,1.15,.03),(-.1,.15,.03)],[(7,6,5,4,3,2,1,0),(8,9,10,11,12,13,14,15)]+[(i,(i+1)%8,8+(i+1)%8,8+i) for i in range(8)],d,smooth=False)
    t=[mesh("jt",[(.75,s*.1,.1),(1.25,s*.1,.1),(1.45,s*.22,.68),(1.2,s*.22,.68),(.75,s*.13,.1),(1.25,s*.13,.1),(1.45,s*.25,.68),(1.2,s*.25,.68)],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],d,smooth=False) for s in(-1,1)]
    k=ball("jc",(-.72,0,.14),.17,mat("jglass","#7FD4FA",.1,coat=1.,emit=.2),28,(1.9,.75,.8)); f=lathe("jf",[(0,0),(.11,.02),(.06,.35),(0,.62)],mat("jfire","#FFB02C",.5,emit=2.2),18); f.location=(1.25,0,0); f.rotation_euler=(0,math.pi/2,0); return group("jet",[b,w,k,f]+t)
def swab_():
    w=mat("cotton","#FFFFFF",1.,sheen=.6,emit=.08); o=[lathe("sb",[(0,-.9),(.055,-.9),(.055,3.1),(0,3.1)],mat("swst","#8FC7FF",.5,coat=.3),14)]+[ball("st",(0,0,z),.19,w,28,(1,1,1.9)) for z in(-.75,2.95)]; return group("swab",o)
def mirror(f):
    """a doctor's head mirror and a stethoscope for a friend (r=1, middle of the head at 0, looks to -y)"""
    w=mat("band","#F4EEE2",.6); m=mat("silver","#DCE6F2",.12,metal=.85,coat=.6,emit=.10); d=mat("steth","#2B3550",.4,coat=.5); a=np.linspace(0,math.tau,40); b=mesh("band",*tube([(1.02*math.sin(q)*.985,-1.02*math.cos(q)*.90,.42+.34*math.cos(q)) for q in a[:-1]],.07,10,True),w)
    k=lathe("mir",[(0,.05),(.10,.05),(.11,.0),(.30,.04),(.335,.10),(.32,.12),(.28,.08),(.13,.05)],m,40); k.location=(0,-1.00,.86); k.rotation_euler=(math.radians(68),0,0); h=ball("mirh",(0,-1.03,.885),.075,mat("pupil"),16)
    t=mesh("stet",*tube([(-.80,-.42,-.52),(-.62,-.84,-.72),(-.25,-1.02,-.86),(.15,-1.06,-.92),(.45,-.98,-.86),(.70,-.72,-.66),(.82,-.38,-.50)],.055,10),d); c=mesh("ste2",*tube([(.15,-1.06,-.92),(.17,-1.16,-1.0),(.15,-1.22,-1.02)],.05,10),d); e=ball("ste3",(.15,-1.24,-.96),.15,m,24,(1,.5,1)); g=group("dg",[b,k,h,t,c,e]); return g
def build():
    global dc,dg,hd,ea,you,cap_,wa,wf,we,st_,mug_,strm,drops,jet_g,sw,pud,pf,wm,zz
    party.RX=-.16; room(wtex="wall",frames=False,z=FL); lights(1750,620,key=(-7,-11,13)); area("front",(3,-13,1),(0,0,-.5),6,260,"#FFE2C8"); sk=mat("skinyellow","#FFD338",.42,spec=.35,coat=.2,emit=.06); fl=mat("flesh","#FF9C8C",.6,spec=.3,coat=.15); dk=mat("canal","#D9535F",.55,spec=.3,coat=.25)
    h=ball("head",(0,0,0),RH,sk,128); hd=carve(h,box("bx",(1.80,YC+.5-2.,0),(2.50,4.,1.66),fl,.16,5),"head1"); hd.data.materials.clear(); [hd.data.materials.append(q) for q in(sk,fl)]
    for p in hd.data.polygons: p.material_index=0 if p.center.length>RH-.03 else 1
    crisp(hd,32); ea=ear()
    a=np.linspace(0,math.radians(60),22); cap_=lathe("cap",[((RH+.05)*math.sin(q),(RH+.05)*math.cos(q)) for q in a]+[((RH+.02)*math.sin(a[-1]+.02),(RH+.02)*math.cos(a[-1]+.02))],mat("swcap","#F2404F",.3,coat=.7),72); s_=ring("capr",(RH+.05)*math.sin(a[-1]),.07,mat("white","#F4EEE2",.5),72); s_.location.z=(RH+.05)*math.cos(a[-1]); cap_=group("capg",[cap_,s_,lathe("caps",[((RH+.065)*math.sin(q),(RH+.065)*math.cos(q)) for q in np.linspace(math.radians(30),math.radians(40),8)],mat("white"),72)])
    you=Friend("yellow",0,0,0,RH,hat=None); wm=mat("water","#3FB2FF",.06,spec=.6,coat=1.,emit=.26); n,m=34,28; wa=mesh("water",plug(.4,.7),[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(n-1) for j in range(m)],wm); wf=group("wf",[]); we=Eyes(wf,Matrix.Identity(4),gap=.36,mouth=-.50,wide=.30)
    t_=mat("stool","#FFFFFF",.4,coat=.5); z=ZC-RH; lathe("stool",[(0,z-.02),(.80,z+.08),(1.02,z+.14),(1.06,z+.06),(1.05,z-.10),(.95,z-.16),(0,z-.16)],mat("cush","#3E7BFA",.7,sheen=.4),56); [mesh("sl",*tube([(.78*math.cos(q),.78*math.sin(q),z-.14),(.98*math.cos(q),.98*math.sin(q),FL)],.075,12),t_) for q in(.8,2.35,3.95,5.5)]
    mug_=mug("#22C3C9"); cof=mat("cof"); cof.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=lin("#3FB2FF"); strm=mesh("stream",*tube([(0,0,-i*.1) for i in range(14)],.08,12),wm); drops=[ball("dp",(0,0,0),.10,wm,16) for _ in range(12)]
    dc=Friend("mint",-1.62,-3.1,FL+.80,.80,hat=None); dg=mirror(dc); jet_g=jet_(); sw=swab_(); pud=lathe("puddle",[(0,.05),(.62,.055),(.88,.04),(1.,.0)],wm,56); pf=None
RX_=-.16
def rho(t):
    """how far the head is tipped: plus = ear up"""
    w=lambda f,a,t0,t1: a*math.sin((t-t0)*math.tau*f)*min(1,(t-t0)/.12)*min(1,max(0,(t1-t)/.15)) if t0<t<t1 else 0.
    if t<a_: return -.05+w(2.3,.17,-.6,gets-.05)+w(4.2,.26,oa-.05,ob_-.06)-.62*sm(t,ob_-.02,.16)*(1-sm(t,oc-.08,.2))+.62*sm(t,oc-.05,.35)*(1-sm(t,cd+.1,.5))+w(.6,.05,cd+.6,a_)
    if t<sma-.12: return lerp(0,.66,sm(t,a_-.05,.4))
    if t<shk-.1: return -.78
    if t<add-.1: return -.78*(1-sm(t,shk-.1,.3))+w(4.6,.42,shk+.15,mot-.1)
    r=.66*sm(t,add-.1,.4)*(1-sm(t,tip_+.05,.55))-.80*sm(t,tip_+.05,.55); return r*(1-sm(t,stl-.15,.6))+.03*math.sin(t*2.2)*sm(t,stl+.4,.4)
def hopz(t): return hop(t,ob_+.10,.34,.55)+hop(t,ob_+.46,.34,.45)+hop(t,run_+.9,.4,.35)
def fill(t):
    """ends of the water in the canal (u0, u1), None when it is gone"""
    a,b=.34,.80; A,B=-.16,1.0
    if t<a_: return a,b
    if t<sma-.12: g=sm(t,a_+.62,1.3); return lerp(a,A,g),lerp(b,B,g)
    if t<add: return a,b
    g=sm(t,add+.45,hvy-add+.1); u0,u1=lerp(a,A,g),lerp(b,B,g); q=max(0.,t-(tip_+.42)); d=2.6*q*q+.25*q; return (u0-d,u1-d) if u1-d>-1.45 else None
def pour(t):
    """(how far the mug is tilted, how much of the stream is there)"""
    for p0,p1 in((a_+.28,sma-.35),(add+.20,hvy+.15)):
        if p0<t<p1+.5: return sm(t,p0,.30)*(1-sm(t,p1,.35)),(sm(t,p0+.22,.10)*(1-sm(t,p1-.05,.12)))
    if oc-.1<t<cd+.55: return .25*sm(t,oc,.3)*(1-sm(t,cd+.15,.4)),0.
    return 0.,0.
def pose(t):
    r=rho(t); C_=Vector((0,0,ZC+hopz(t))); M=Matrix.Translation(C_)@Matrix.Rotation(-r,4,"Y"); big=t>=run_+.55 or (a_+1.2<t<sma-.12); bl=(a_+1.6,stk+.9,add+1.2,stl+1.1,nev+1.9)
    for o in(hd,ea): o.matrix_world=M
    cap_.matrix_world=M@Matrix.Rotation(-.14,4,"Y")@Matrix.Rotation(.10,4,"X")
    bad=t<a_ or (sma-.12<t<add) ; md=-.8 if bad else (1. if t>run_+.5 or t<sma else .25); ly=(.85,.25) if t<swa else (.9,.1)
    if t>nev-.1: md=-.6 if t<swa+1.6 else .9
    for o in body(you): o.scale=(1,1,1)
    you.pose(t,(0,0,0),look=ly if not(shk<t<mot) else (.2*math.sin(t*23),.1),mood=md,blinks=bl,closed=1. if (shk+.25<t<ten+.1) or run_+.95<t<run_+1.5 else 0.,turn=-.50); tilt(you,M); show(you.h,False)
    # the water
    u=fill(t); on=u is not None; show(wa,on); ta=np.linspace(tip_+.42,tip_+1.9,300); px,py=2.48,YC; FT=(M if t<tip_+.6 else Matrix.Translation(Vector((0,0,ZC)))@Matrix.Rotation(.80,4,"Y"))
    zs=[way(-.16-(2.6*q*q+.25*q),FT)[2] for q in ta-ta[0]]; th=float(ta[next(i for i,z in enumerate(zs) if z<FL+.05)]) if t>tip_+.42 else 1e9; zm=[way(.42-(2.6*q*q+.25*q),FT)[2] for q in ta-ta[0]]; tm=float(ta[next(i for i,z in enumerate(zm) if z<FL+.42)]) if t>tip_+.42 else 1e9
    if on:
        move(wa,plug(*u,M)); um=(u[0]+u[1])/2; p=Vector(way(um,M)); e=way(um+.02,M)-way(um-.02,M); ln=u[1]-u[0]; fs=.235+.075*min(1.,max(0,(ln-.46)/.6)); wf.matrix_world=Matrix.Translation(p+Vector((0,-RC*.95,.0)))@Matrix.Rotation(-r*.55,4,"Y")@Matrix.Scale(fs,4)
    g=sm(t,th,.55); show(pud,g>.01); pud.matrix_world=Matrix.Translation((px,py,FL+.01))@Matrix.Diagonal((1.25*max(g,.02),.95*max(g,.02),1.,1))
    if t>=tm: wf.matrix_world=Matrix.Translation((px,py-.55,FL+.34+.05*math.sin(t*4)))@Matrix.Scale(.34*max(.3,sm(t,tm,.2)),4)
    joy=t>tip_+.2 or (a_+.9<t<sma-.12) or t>hvy+.3; cl=(t%2.3)<.11; oh_=(t<gets) or (shk<t<mot+.1) or (tip_+.3<t<tm+.4) or (.0<t-oa<.7) or (0<t-ob_<.7); we.pose((.5*math.sin(t*2.6),.25),oh=oh_,closed=cl and not oh_,on=True,sad=not joy and not oh_)
    # splash
    for i,q in enumerate(drops):
        d=t-th; a=i/12*math.tau; on=0<d<.7
        if on: q.location=(px+math.cos(a)*(1.5+.5*(i%3))*d,py+math.sin(a)*1.2*d,FL+.15+(3.2+.5*(i%4))*d-6.5*d*d); on=q.location.z>FL
        show(q,on)
    # the mug and the stream
    k,s_=pour(t); E=M@Vector((2.62,YC,0)); lx,lz=E.x+.02,E.z+1.25; show(strm,s_>.02); vis(mug_,k>.02)
    if k>.02:
        a=math.radians(118)*min(1,k*1.05); S_=1.25; piv=Vector((-.41,0,1.0))*S_; R=Matrix.Rotation(-a,4,"Y"); off=Vector((1.9*(1-k),0,.7*(1-k))); mug_.matrix_world=Matrix.Translation(Vector((lx,YC,lz))+off)@R@Matrix.Translation(-piv)@Matrix.Scale(S_,4)
    if s_>.02:
        zt,zb=lz-.02,E.z-.25; n=14; move(strm,tube([(lx-.10*(1-math.exp(-i*.5))+.012*math.sin(i*1.3+t*30),YC,zt+(zb-zt)*i/(n-1)) for i in range(n)],[(.115-.045*i/(n-1))*s_ for i in range(n)],12)[0])
    # the jet
    u=(t-mot+.02)/1.45; on=0<u<1; vis(jet_g,on)
    if on: x=lerp(5.4,-5.0,u); z_=.75+.30*math.sin(u*3.1); jet_g.matrix_world=Matrix.Translation((x,-4.6,z_))@Matrix.Rotation(.10*math.cos(u*3.1),4,"Y")@Matrix.Rotation(-.85,4,"X")@Matrix.Scale(1.25,4); anchor("jet",(x,-4.6,z_))
    # the doctor
    g=sm(t,stl-.05,.45); on=g>.01; x_=lerp(-5.2,-.42,g); u_=hop(t,stl-.02,.25,.25)+hop(t,stl+.22,.25,.25)+hop(t,doc,.34,.30)+hop(t,swa+.14,.34,.42); tw_=.34*math.sin((t-nev)*13)*sm(t,nev+.1,.1)*(1-sm(t,swa+1.3,.3)); H=dc.pose(t,(x_,-3.1,FL+.80),look=(.75,.45),mood=1. if t<nev or t>swa+1.5 else -.7,up=u_,blinks=(stl+.9,swa+1.6),turn=.30+tw_,on=on); vis(dg,on); dg.matrix_world=Matrix.Translation(H)@Matrix.Rotation(.30+tw_,4,"Z")@Matrix.Rotation(RX_*.5,4,"X")@Matrix.Scale(.80,4)
    # the cotton swab
    g=sm(t,nev-.15,.5); on=g>.01; vis(sw,on); q=.45*(1-sm(t,swa+.25,.35))+2.6*sm(t,swa+1.45,.45)
    if on: sw.matrix_world=Matrix.Translation((2.95+q+3.2*(1-g)+.10*math.sin(t*9)*(t<swa+.3),YC-.1,.02+ZC+.32))@Matrix.Rotation(math.radians(80),4,"Y")@Matrix.Translation((0,0,.95))
    # camera
    az,el=.20,math.radians(7.5); z1=sm(t,sma-.16,.45)*(1-sm(t,shk-.1,.5)); z3=sm(t,add+.1,.6)*(1-sm(t,tip_-.1,.5)); W=6.75-.20*sm(t,0,1.2); W=lerp(W,4.2,z1); W=lerp(W,6.1,z3); W=lerp(W,7.5,sm(t,stl-.1,.6)*(1-.0)); tx=lerp(.42,1.25,z1); tx=lerp(tx,.80,z3); tx=lerp(tx,.72,sm(t,tip_+.2,.6)*(1-sm(t,stl-.1,.6))); tx=lerp(tx,1.16,sm(t,stl-.1,.6)); z0=sm(t,a_-.05,.45)*(1-sm(t,sma-.16,.45)); tz=lerp(-.55,.30,z0); tz=lerp(tz,-.45,z1); tz=lerp(tz,.72,z3); tz=lerp(tz,-.75,sm(t,tip_+.2,.6)*(1-sm(t,stl-.1,.6))); tz=lerp(tz,-.95,sm(t,stl-.1,.6))
    if sma-.16<t<sma-.12+.0: pass
    d=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el))); to=Vector((tx,0,tz)); camera(tuple(to+d*24),tuple(to),W)
    anchor("ear",tuple(M@Vector((3.0,YC,0)))); anchor("drop",tuple(wf.matrix_world.translation)); anchor("drum",tuple(M@Vector(cx(1.)))); anchor("head",(0,0,ZC)); anchor("pud",(px,py,FL)); anchor("swab",(3.35,YC,ZC+.35)); anchor("wall",tuple(M@Vector((1.45,YC,RC))))
if __name__=="__main__": build(); run(pose)
