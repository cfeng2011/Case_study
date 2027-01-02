"""Ten pounds on the left, ten pounds on the right of a spring scale. Then a wall in place of one weight: the needle doesn't move. And the horses of Magdeburg (1656)."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from pets import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e9
GO=Q("go",8.); W0=Q("wall",11.)-.25; PB=Q("but",14.); SW=Q("same",17.)-.15; X0=Q("horses",20.)-.28; EI=Q("eight",22.5)-.1; TR=Q("tree",23.5)-.1
ZR=5.35; PX=3.0; PR=.40; XW=PX+PR; HX=300.; WB=2.52      # height of the rope, pulleys, weights, meadow, left side of the wall
def weight():
    g=mat("iron","#3E4A66",.38,metal=.55,coat=.5); o=[lathe("wt",[(0,0),(.60,0),(.67,.07),(.56,1.12),(.48,1.22),(.16,1.26),(0,1.26)],g,48)]; r=ring("wr",.15,.045,mat("chrome"),28,10); r.location.z=1.40; r.rotation_euler=(math.pi/2,0,0); o.append(r)
    n=48; a=np.arange(n)/n*math.tau; d=mesh("lab",[(.43*math.cos(q),-.725,.58+.43*math.sin(q)) for q in a],[tuple(range(n))],mat("w10m",rough=.5,tex="w10",emit=.15,coat=.3),[(.5+.5*math.cos(q),.5+.5*math.sin(q)) for q in a],smooth=False); d.rotation_euler=(-.09,0,0); o.append(d); return group("weight",o)
def pulley(x):
    w=mat("walr",rough=.45,tex="walnut",rep=(.35,1.),coat=.3); y=mat("pul","#FFC928",.35,coat=.5); c=mat("chrome"); z=ZR-PR
    a=lathe("pw",[(0,-.11),(PR+.10,-.11),(PR+.10,-.06),(PR-.03,0),(PR+.10,.06),(PR+.10,.11),(0,.11)],y,48); a.rotation_euler=(math.pi/2,0,0); b=lathe("ax",[(0,-.16),(.11,-.16),(.11,.40),(0,.40)],c,24); b.rotation_euler=(-math.pi/2,0,0); s=[lathe("hl",[(0,-.115),(.07,-.115),(.07,.115),(0,.115)],mat("hol","#B8860B",.5),16) for _ in range(5)]
    for i,h in enumerate(s): h.rotation_euler=(math.pi/2,0,0); q=i/5*math.tau; h.location=(.25*math.cos(q),0,.25*math.sin(q))
    wh=group("pg",[a]+s); wh.location=(x,0,z); b.location=(x,0,z); p=box("post",(x,.44,z/2+.10),(.34,.24,z+.20),w,.05); f=box("pf",(x,.44,.08),(1.15,.95,.16),w,.05); return wh,[b,p,f]
def bricks(w,h,d=1.2):
    """a piece of brick wall, left lower corner at x=0, z=0"""
    c=[mat("br%d"%i,q,.85,spec=.2) for i,q in enumerate(("#C8553D","#D66A4C","#B84A36"))]; rg=np.random.default_rng(4); O=[box("mo",(w/2,0,h/2),(w-.11,d-.07,h-.06),mat("mortar","#EADFCB",.95),0)]; rh=.46; n=int(round(h/rh))
    for j in range(n):
        x=0. if j%2==0 else -.52
        while x<w-.02:
            a,b=max(0,x),min(w,x+1.0)
            if b-a>.12: O.append(box("b",((a+b)/2,0,(j+.5)*h/n),(b-a-.05,d,h/n-.05),c[int(rg.integers(3))],.035,2))
            x+=1.04
    return crisp(put(bpy.data.objects.new("bricks",weld("bricks",O))),40)
def build():
    global A,ropes,pu,wt,need,wl,we,wm,wg,fr,M,lampA,lampM,hl,hr,hf,tree,balls,bg,rp2,bars,tl2,rpt
    room(wall=7.2,bg="#BFEAD8",amb=.80,wtex="wallpaper",frames=False); box("walld",(0,7.12,8.),(60,.1,40),mat("walld","#4FC9A0",.9,"wallpaper",spec=.1),0,uvs=.12); box("rail",(0,7.0,-2.7),(60,.3,1.3),mat("white"),.06); mat("chrome","#DDE4EE",.20,metal=.95,spec=.7); mat("iron","#33405E",.38,metal=.45,coat=.5); wd=mat("walr",rough=.45,tex="walnut",rep=(.35,1.),coat=.3)
    lampA=list(lights(2500,800,size=5)); board(13.4,8.,wd)
    # the scale
    rd=mat("sbody","#F2404F",.32,coat=.7); R=1.30; b=lathe("bd",[(0,.02),(R+.16,.02),(R+.20,-.04),(R+.20,-.40),(R+.14,-.48),(R+.02,-.48),(R+.0,-.42),(0,-.42)],rd,72); b.rotation_euler=(-math.pi/2,0,0); b.location=(0,-.05,ZR); b.rotation_euler=(math.pi/2,0,0); n=72; a=np.arange(n)/n*math.tau
    d=mesh("dial",[(R*math.cos(q),-.46,ZR+R*math.sin(q)) for q in a],[tuple(range(n))],mat("dialm",rough=.5,tex="dial20",emit=.25),[(.5+.5*math.cos(q),.5+.5*math.sin(q)) for q in a],smooth=False); b.location=(0,0,ZR)
    need=group("need",[slab("nd",[(-.075,-.30),(.075,-.30),(.05,.50),(0,.80),(-.05,.50)],.05,mat("red","#FF2D3F",.35,emit=.15,coat=.4)),ball("nb",(0,-.02,0),.15,mat("iron"),24,(1,.6,1))]); need.location=(0,-.58,ZR); hk=[]
    for s in(-1,1): r=ring("hk",.15,.05,mat("chrome"),28,10); r.location=(s*(R+.34),0,ZR); r.rotation_euler=(math.pi/2,0,0); hk.append(r)
    pu=[]; st=[]
    for s in(-1,1): w_,o=pulley(s*PX); pu.append(w_); st.append(o)
    wt=[weight() for _ in range(2)]; rp=mat("rope",rough=.85,tex="twine",rep=(1,1)); ropes=[mesh("rope%d"%i,*tube([(0,0,i_*.1) for i_ in range(26)],.06,10),mat("ropc","#F7E7C2",.85)) for i in range(2)]
    # a wall that can pull, too
    wl=bricks(2.3,7.36); e=[ball("we",(.50+i*.78,-.66,6.35),.27,mat("eyew","#FFFFFF",.25,coat=.5),28,(1,.55,1.1)) for i in(0,1)]; p=[ball("wp",(.50+i*.78,-.80,6.35),.145,mat("pupil","#0B1020",.2,coat=.6),20,(1,.5,1)) for i in(0,1)]; we=(e,p); wm=mesh("wmo",*tube([(.65+.06*i,-.68,5.80) for i in range(9)],.05,8),mat("mouth","#5A1626",.4)); k=ring("bolt",.15,.05,mat("chrome"),28,10); k.location=(-.14,0,ZR); k.rotation_euler=(math.pi/2,0,0); wg=group("wallg",[wl]+e+p+[wm,k])
    fr=[Friend("yellow",-1.85,-.9,.84,.84),Friend("purple",.0,-1.15,.84,.84,lean=.12),Friend("pink",1.85,-.9,.84,.84,lean=-.25)]
    pu=[(pu[i],st[i]) for i in(0,1)]; A=[o for o in bpy.context.scene.objects if o.parent is None and o.type in("MESH",)]+lampA+[need]
    # Magdeburg, 1656
    gr=mesh("meadow",[(HX-40,-30,0),(HX+40,-30,0),(HX+40,46,0),(HX-40,46,0)],[(0,1,2,3)],mat("mead","#7CC75B",.95,spec=.1)); sk=mesh("sky",[(HX-60,46,-5),(HX+60,46,-5),(HX+60,46,50),(HX-60,46,50)],[(0,1,2,3)],mat("skym","#6DB8FF",1.,emit=.8)); M=[gr,sk]; rg=np.random.default_rng(7); tl2=[]
    for x,y,s in((-9,17,1.5),(-5.2,21,1.7),(-1,19,1.4),(3.6,22,1.8),(7.6,18,1.5),(11,22,1.9),(-13,22,1.9)): t=arbre(s); t.location=(HX+x,y,0); M.append(t)
    fc=[mat("flo"+q,q,.7,emit=.1) for q in("#FFFFFF","#FFE066","#FF9AC1")]
    for i in range(70):
        x,y=rg.uniform(-9,9),rg.uniform(-12,13); M.append(ball("fl",(HX+x,y,.05),.09,fc[i%3],8,(1,1,.5)))
    H=[horse(COAT[i%4],"#2F7BFF" if i<4 else "#F2404F",st_) for i,st_ in enumerate((.5,-.4,.3,-.6,.5,-.4,.3,-.6))]; mk=lambda i: put(bpy.data.objects.new("horse",H[i]))
    hl=[(mk(i%4),i) for i in range(8)]; hr=[(mk(4+(i+1)%4),i) for i in range(8)]; hf=[(mk((i+2)%4),i) for i in range(8)]; cu=mat("copper","#D9803F",.28,metal=.75,spec=.7,coat=.4,emit=.05); dk=mat("iron"); balls=[]
    for _ in(0,1):
        o=[]
        for s in(-1,1): h=lathe("hs",[(0,.72)]+[(.72*math.sin(q),.72*math.cos(q)) for q in np.linspace(.1,math.pi/2,14)]+[(.84,.0),(.84,.09),(.73,.09)][::1],cu,56); h.rotation_euler=(0,s*math.pi/2,0); h.location=(s*.005,0,0); k=ring("rk",.13,.045,dk,24,8); k.location=(s*.84,0,0); k.rotation_euler=(math.pi/2,0,0); o+=[h,k]
        st_=lathe("sd",[(0,-.98),(.45,-.98),(.40,-.80),(.16,-.72),(0,-.70)],mat("walr"),30); o.append(st_); balls.append(group("sphere",o))
    bars=[group("bar",[box("bb",(0,0,0),(.12,2.35,.14),mat("walr"),.03)]+[mesh("tr",*tube([(0,y,0),(s*3.35,y,.18)],.022,6),mat("ropc")) for y in YS]+[mesh("tr",*tube([(-s*.45,0,.05),(0,y,0)],.03,6),mat("ropc")) for y in(-.8,.8)]) for s in(-1,1,-1)]; tree=arbre(1.55); q=ring("rl",.27,.055,mat("ropc"),30,8); q.location=(1.80,0,0); rpt=group("rpt",[mesh("rt",*tube([(0,0,0),(1.53,0,0)],.05,8),mat("ropc")),q])
    lampM=[sun("sunm",(.45,.70,-.95),3.6,5,"#FFF1D8")]; bg=bpy.context.scene.world.node_tree.nodes["Background"]
YS=(-.96,-.32,.32,.96)
def arbre(s):
    """a round tree"""
    w=mat("trunk","#8A5A34",.85); g=mat("leaf","#3FA34D",.85,sheen=.2); g2=mat("leaf2","#56BC5E",.85,sheen=.2); O=[lathe("tk",[(0,-.05),(.36,-.05),(.25,.35),(.21,1.5),(.24,2.0),(0,2.0)],w,24)]+[ball("lf",(x,y,z),r,m,26) for x,y,z,r,m in((0,0,2.75,.95,g),(-.62,-.1,2.40,.66,g2),(.64,.0,2.45,.66,g),(.15,-.35,3.35,.66,g2),(-.35,.2,3.15,.62,g))]; t=group("tree",O); t.scale=(s,s,s); return t
def kids(L,on):
    for o in L:
        show(o,on)
        for c in o.children_recursive: show(c,on)
def value(t):
    """what the needle shows"""
    if t<GO+.05: return 0.
    u=t-GO-.05
    if t<W0: return 10*(1-math.exp(-3.2*u)*(math.cos(7.5*u)+.35*math.sin(7.5*u)))
    u=t-W0-.30
    if t<SW: return 10.+(0 if u<0 else -4.2*math.exp(-3.6*u)*math.sin(11*u))+(-1.2*sm(t,W0,.25)*(1-sm(t,W0+.3,.15)))
    return 10.+.28*math.exp(-5*max(0,t-SW))*math.sin(20*(t-SW))
def pose(t):
    inA=t<X0; kids(A+[wg]+wt+[p[0] for p in pu],inA); kids(M+[x[0] for x in hl+hr]+balls[:1]+bars[:2]+lampM,not inA); bg.inputs[0].default_value=lin("#BFEAD8" if inA else "#9CD2FF"); bg.inputs[1].default_value=.80 if inA else .75
    v=value(t); need.rotation_euler=(0,math.radians(270*(v-10)/20),0)
    # how far the right weight and the wall are in the picture
    k=sm(t,W0,.30)*(1-sm(t,SW+.05,.35)); off=4.2*k; wx=WB+4.0*(1-sm(t,W0+.06,.32))+4.0*sm(t,SW,.35)
    for i,s in enumerate((-1,1)):
        o=off if s>0 else 0.; fall=.10+.25*i; u=t-fall; zw=2.35; dz=6*max(0,1-u/.28)**2 if u<.28 else -.16*math.exp(-7*(u-.28))*math.sin(24*(u-.28)); dz=dz if t<2.5 else 0.; sw=.03*math.sin(1.7*t+i); g=wt[i]; x=s*XW+o; top=ZR-PR; L=top-(zw+1.50); g.location=(x+L*math.sin(sw),0,zw+dz*(1 if u>.28 else .25)); g.rotation_euler=(0,-sw,0)
        pu[i][0].location.x=s*PX+o; pu[i][0].rotation_euler=(0,.5*dz*(u>.28)+.25*(v-10)*.0,0)
        for q in pu[i][1]: q.location.x=s*PX+o if "orig" not in q else 0
        a0=(s*(1.30+.49),0,ZR); wall=s>0 and wx<WB+3.2 and k>.5; z1=g.location.z+1.54
        if wall: P=[a0,(wx-.29,0,ZR)]; P=[mix3(P[0],P[1],u_) for u_ in np.linspace(0,1,26)]
        else: P=[mix3(a0,(s*PX+o,0,ZR),u_) for u_ in np.linspace(0,1,12)]+[(s*PX+o+s*PR*math.sin(q),0,ZR-PR+PR*math.cos(q)) for q in np.linspace(.2,math.pi/2,8)]+[mix3((s*XW+o,0,top-.1),(g.location.x,0,z1),u_) for u_ in np.linspace(.1,1,6)]
        move(ropes[i],tube(P,.062,10)[0])
    wg.location=(wx,0,0); pull=sm(t,PB+.25,.25)*(1-sm(t,SW-.1,.1)); wg.rotation_euler=(0,.022*pull+.004*pull*math.sin(31*t),0); bl=any(abs(t-b)<.07 for b in(W0+1.6,PB+2.2)); [setattr(p,"location",(.50+i*.78-.09*(1-pull),-.80,6.35-.04+.03*pull)) for i,p in enumerate(we[1])]; [setattr(o,"scale",(1,.55 if o in we[0] else .5,(1.1 if o in we[0] else 1.)*(.06 if bl else 1-.45*pull))) for o in we[0]+we[1]]
    m=pull; move(wm,tube([(.61+.07*i,-.68,5.78+(.10 if m<.5 else -.02)*((i-4)/4)**2+(.035*math.sin(i*2.4) if m>=.5 else 0)) for i in range(9)],.05,8)[0])
    for i,f in enumerate(fr):
        look=(0,0,ZR+1.) if t<W0+.2 or t>SW+.5 else (3.6,0,6.5) if t<PB+1.5 else (1.5,0,ZR+1); f.pose(t,(f.p[0],f.p[1]),f.see(look,4.),.1 if GO-.9<t<GO+.5 else 1.,hop(t,.38+.03*i,.26,.16)+hop(t,GO+.95+.1*i,.42,.5)+hop(t,SW+.7+.08*i,.38,.4),[q+.37*i for q in(1.4,3.9,6.1,9.9,12.6,15.1,18.2)],turn=(.12,0,-.12)[i],on=inA)
    # the horses
    if not inA:
        yb,yf,SF=4.9,-4.1,1.2; sh=lambda q: .035*math.sin(21*t+q); a=pop_(t,EI); c=pop_(t,TR)
        for G,s,y,k_,dx in((hl,-1,yb,1.,0),(hr,1,yb,1.,0),(hf,-1,yf,a,SF)):
            for o,i in G:
                f_,r_=i%4,i//4; x=s*(2.42+2.02*r_)+s*(.05*math.sin(13*t+1.7*i)+.03); o.location=(HX+x+dx,y+YS[f_],.05*abs(math.sin(9*t+2.1*i))); o.scale=(.92*max(.01,k_),)*3; o.rotation_euler=(0,.035*math.sin(13*t+1.7*i),0 if s>0 else math.pi); show(o,k_>.02)
        for b,y,k_,dx in((balls[0],yb,1.,0),(balls[1],yf,a,SF)): b.location=(HX+sh(0)+dx,y,.98*max(.01,k_)); b.scale=(max(.01,k_),)*3; kids([b],k_>.02)
        for b,s,y,k_,dx in((bars[0],-1,yb,1.,0),(bars[1],1,yb,1.,0),(bars[2],-1,yf,a,SF)): b.location=(HX+s*1.32+sh(1)+dx,y,.92*max(.01,k_)); b.scale=(max(.01,k_),)*3; kids([b],k_>.02)
        tree.location=(HX+SF+2.75,yf,0); tree.scale=(.95*max(.01,c),)*3; kids([tree],c>.02); rpt.location=(HX+SF+.95,yf,.98); rpt.scale=(max(.01,c),)*3; kids([rpt],c>.02)
    else: kids([x[0] for x in hf]+balls[1:]+bars[2:]+[tree,rpt],False)
    if inA: camera((.35*math.sin(.35*t),-17.,5.2),(0,0,3.62),8.6)
    else: camera((HX+.4*math.sin(.4*(t-X0)),-17.,13.5),(HX,.35,.75),lerp(11.4,11.1,sm(t,X0,4.)))
    anchor("dial",(0,-.5,ZR)); anchor("l",(-2.25,0,ZR)); anchor("r",(2.1,0,ZR)); anchor("wl",(wt[0].location.x,-.6,wt[0].location.z)); anchor("wr",(wt[1].location.x,-.6,wt[1].location.z)); anchor("below",(0,-.5,ZR-1.5)); anchor("h1",(HX,4.6,2.6)); anchor("h2",(HX,-3.9,2.6))
def pop_(t,t0):
    u=(t-t0)/.35
    return 0. if u<=0 else 1. if u>=1 else 1+2.7*(u-1)**3+1.7*(u-1)**2
if __name__=="__main__": build(); run(pose)
