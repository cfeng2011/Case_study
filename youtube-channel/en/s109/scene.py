"""A car with big windows: a balloon on a string, a ball on a string, a passenger. All angles come from ride.py."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from party import *
import party; party.RX=-.12
from ride import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
ZF,ZR=1.20,4.02; WR=.56; XW=2.15; BX,HX,FX=.45,-.55,-1.95      # floor, roof; wheels; balloon, ball, friend
ND=150; GAP=9.
def world():
    reset("#8FCBFF",.80,expo=.10); sun("sun",(.45,.80,-.85),4.1,5,"#FFF1D8"); rg=np.random.default_rng(8); mesh("land",[(-90,-60,-.06),(160,-60,-.06),(160,120,-.06),(-90,120,-.06)],[(0,1,2,3)],mat("grassf",tex="grass",rep=(1,1),rough=.95,spec=.1),[(0,0),(48,0),(48,34),(0,34)]); mesh("road",[(-90,-2.3,-.02),(160,-2.3,-.02),(160,2.5,-.02),(-90,2.5,-.02)],[(0,1,2,3)],mat("asph","#4A5266",.85)); [mesh("edge",[(-90,y,-.012),(160,y,-.012),(160,y+.10,-.012),(-90,y+.10,-.012)],[(0,1,2,3)],mat("edge","#F4F6FA",.7)) for y in(-2.18,2.28)]
    for i in range(70): x=-24+i*1.9; box("dash",(x,-1.72,-.008),(.95,.11,.01),mat("dash","#FFF3C4",.6,emit=.2),0)
    for i in range(30): r=rg.uniform(6,12); ball("hill",(-44+i*5.2+rg.uniform(-1,1),rg.uniform(36,56),-r*.52),r,mat("hill"+str(i%3),("#7CC25E","#69B352","#8CCB6B")[i%3],.95),36,(1.5,1,.9))
    leaf=[mat("lf%d"%i,c,.85) for i,c in enumerate(("#3F9B4F","#55AE55","#2F8750"))]; trunk=mat("trunk","#7A5236",.85)
    for i in range(40): x=-20+i*2.3+rg.uniform(-.7,.7); y=rg.uniform(5.5,13); s=rg.uniform(1.,1.55); t=group("tree",[lathe("tr",[(0,0),(.20,0),(.15,1.5),(0,1.5)],trunk,10)]+[ball("lv",(dx,dy,dz),r,leaf[(i+j)%3],20) for j,(dx,dy,dz,r) in enumerate(((0,0,2.2,1.05),(.6,.1,1.8,.75),(-.6,-.1,1.85,.78)))]); t.location=(x,y,-.05); t.scale=(s,s,s)
    for i in range(14): x,y,z=-40+i*9+rg.uniform(-2,2),70,rg.uniform(17,30); [ball("cl",(x+dx,y,z+dz),r,mat("cloud","#FFFFFF",1.,emit=.45),22,(1.25,.6,.8)) for dx,dz,r in((0,0,2.),(2.1,-.2,1.5),(-2.1,-.3,1.4),(.8,.9,1.4))]
def build():
    global car,wheels,bal,hang,s1,s2,dr,dots,DU,film,seat,brk
    film=Film(Q("go",9.),Q("when",13.),Q("brake",22.),Q("total",27.)); world(); red=mat("paint","#F2404F",.24,spec=.5,coat=.9); dark=mat("dark","#1D2436",.6); chrome=mat("chrome","#E8EEF6",.18,metal=.9); cream=mat("seatm","#FFE9C4",.7); gl=mat("win","#DDF1FF",.03,alpha=.05,spec=.4)
    o=[box("body",(0,0,.86),(6.5,2.35,.84),red,.34,7),box("floor",(0,0,1.22),(5.5,2.0,.06),cream,.02,2),box("roof",(0,0,ZR+.10),(5.75,2.25,.20),red,.09,5),box("strp",(0,-1.18,.90),(5.6,.03,.13),mat("white","#FFFFFF",.4,emit=.1),.01)]+[box("post",(x,y,(ZF+ZR)/2),(.13,.13,ZR-ZF+.1),red,.05,3) for x in(-2.72,2.72) for y in(-1.03,1.03)]
    o+=[mesh("pane",V,[(0,1,2,3)],gl,smooth=False) for V in([(-2.7,-1.06,ZF),(2.7,-1.06,ZF),(2.7,-1.06,ZR),(-2.7,-1.06,ZR)],[(2.74,-1,ZF),(2.74,1,ZF),(2.74,1,ZR),(2.74,-1,ZR)],[(-2.74,-1,ZF),(-2.74,1,ZF),(-2.74,1,ZR),(-2.74,-1,ZR)])]
    o+=[box("bp",(d*3.27,0,.60),(.20,2.1,.24),chrome,.10,5) for d in(-1,1)]+[ball("lamp",(3.18,y,.98),.20,mat("lamp","#FFF6C9",.2,emit=1.4),24,(.6,1,1)) for y in(-.85,.85)]+[box("seat",(FX+.12,0,1.36),(1.05,1.3,.24),mat("st2","#3D8BFF",.6),.10,4),box("sb",(FX-.52,0,1.95),(.24,1.3,1.35),mat("st2"),.11,4)]
    q=ring("sw",.30,.05,dark,36,12); q.rotation_euler=(0,-1.05,0); q.location=(FX+1.02,0,1.93); o+=[q,mesh("col",*tube([(FX+1.02,0,1.93),(FX+1.28,0,1.25)],.05,10),dark)]; brk=[ball("bl",(-3.20,y,.98),.15,mat("brk","#FF2A2A",.2,emit=.4),20,(.6,1,1)) for y in(-.85,.85)]; car=group("car",o+brk); wheels=[]
    for sx in(-1,1):
        for y in(-1.08,1.08):
            f=-1 if y<0 else 1; w=[lathe("ty",[(WR*.62,-.17),(WR*.93,-.17),(WR,-.09),(WR,.09),(WR*.93,.17),(WR*.62,.17)],dark,44),lathe("rim",[(0,.10),(WR*.20,.12),(WR*.60,.10),(WR*.66,.15),(WR*.66,-.1)],chrome,40)]+[(lambda b:(setattr(b,"rotation_euler",(0,0,a)),b)[1])(box("spk",(WR*.36*math.cos(a),WR*.36*math.sin(a),.125),(WR*.50,.07,.05),red,.01,2)) for a in np.arange(5)*math.tau/5]
            g=group("wh",w); g.rotation_euler=(math.pi/2*(-f),0,0); g.rotation_mode="XYZ"; wheels.append((sx,y,f,g))
    st_=mat("string","#FFFFFF",.6,emit=.15); rb=mat("rubber","#FFC21F",.16,spec=.7,coat=1.,emit=.10); bal=group("balloon",[lathe("bl",[(0,-.66),(.05,-.64),(.10,-.60),(.24,-.46),(.42,-.20),(.52,.08),(.50,.30),(.38,.49),(.20,.59),(0,.62)],rb,56),lathe("kn",[(0,-.60),(.10,-.73),(.085,-.75),(0,-.68)],rb,24)]); hang=ball("hb",(0,0,0),.25,mat("hbm","#7C5CFF",.3,coat=.7,emit=.08),32); s1=mesh("s1",*tube(np.zeros((13,3))+np.arange(13)[:,None]*.01,.018,8),st_); s2=mesh("s2",*tube([(0,0,0),(0,0,1)],.018,8),st_)
    dr=Friend("pink",0,0,1.9,.66,lean=.10); rg=np.random.default_rng(2); DU=rg.uniform(0,1,(ND,5)); dots=[ball("dot",(0,0,0),.052,mat("air","#37B6FF",.3,emit=.55),12) for _ in range(ND)]
def pose(t):
    q=film(t); X=q["x"]; w,pr,end=Q("when"),Q("pressed"),Q("total",27.); rest=q["v"]<.01; sh=.012*math.sin(t*41)*(t<Q("go") or t>film.stop)+.018*math.sin(q["x"]*3.1)*(not rest); sq=-.030*q["man"]; car.location=(X,0,sh); car.rotation_euler=(0,sq,0); G=Matrix.Translation((X,0,sh+.6))@Matrix.Rotation(sq,4,"Y")@Matrix.Translation((0,0,-.6)); car.matrix_world=G; W=lambda *p: np.array(G@Vector(p))
    for sx,y,f,g in wheels: g.matrix_world=Matrix.Translation((X+sx*XW,y,WR))@Matrix.Rotation(X/WR,4,"Y")@Matrix.Rotation(-f*math.pi/2,4,"X")
    for b in brk: b.scale=(.6,1,1)
    a=q["bal"]; foot=np.array([BX,-.12,ZF+.05]); u=np.array([math.sin(a),0,math.cos(a)]); ez=1-.80*math.exp(-6.2*t)*math.cos(8.5*t) if t<1.8 else 1.; c=foot+u*(LB*ez); c[2]+=.02*math.sin(t*1.3); bal.matrix_world=G@Matrix.Translation(tuple(c+u*.12))@Matrix.Rotation(a,4,"Y"); k=c-u*.60; bend=.10*math.sin(a)-.05*q["man"]+.9*max(0.,1-ez); s_=np.linspace(0,1,13)[:,None]; L=foot+(k-foot)*s_+np.array([1,0,0])*bend*np.sin(math.pi*s_); move(s1,np.array([W(*p) for p in tube(L,.018,8)[0]]))
    global GAP; b=q["ball"]; top=np.array([HX,.72,ZR]); e_=top+np.array([math.sin(b),0,-math.cos(b)])*LP; hang.location=W(*e_); GAP=min(GAP,float(np.linalg.norm((e_-(c+u*.12))*np.array([1,1,.9])))-.25-.55); move(s2,np.array([W(*p) for p in tube([top,e_],.018,8)[0]]))
    m=q["man"]; fp=W(FX+.10-.17*m,0,ZF+.28+.66); bl=(1.3,4.8,8.3,12.1,15.8,19.6,23.4,26.); dr.pose(t,tuple(fp),((.55-.1*m) if t<Q("go") or q["v"]>0 else .3,.18+.25*(abs(a)>.2)),1. if t>Q("forward_")+.3 or t<Q("which") else .2,hop(t,end-1.0,.40,.16),bl,turn=.34)
    g=sm(t,w+.15,.4)*(1-sm(t,end-1.2,.6)); K=3.2*sm(t,pr-.5,1.5)*(1-sm(t,Q("brake")-.05,.25))-2.6*sm(t,Q("brake")+.15,.6)*(1-sm(t,film.stop-.1,.5))
    for i,o in enumerate(dots):
        show(o,g>.02)
        if g<=.02: continue
        u0,u1,u2,p1,p2=DU[i]; ux=(u0+.018*math.sin(q["tau"]*9+p1*6.3)); ux=min(1,max(0,ux)); x=ux if abs(K)<1e-3 else (1-math.log(1+(1-ux)*(math.exp(K)-1))/K); p=np.array([-2.62+5.24*x,-.85+1.7*u1+.03*math.sin(q["tau"]*8+p2*6.3),ZF+.10+(ZR-ZF-.2)*u2+.03*math.sin(q["tau"]*7+p1*5)]); d=p-(c+u*.1); r=np.linalg.norm(d*np.array([1,.7,1])); 
        if r<.66: p=p+d/(np.linalg.norm(d)+1e-9)*(.66-r)
        o.location=W(*p); o.scale=(max(.01,g),)*3
    z=sm(t,w-.1,.9); camera((X+1.1-.5*z,-15.5,5.0),(X+.02,0,2.30-.02*z),7.55-.30*sm(t,0,4)-.20*z); anchor("bal",W(*(c+u*.1))); anchor("foot",W(*foot)); anchor("man",tuple(fp))
if __name__=="__main__":
    build()
    if "GAPS" in os.environ: [pose(i/30) for i in range(int(Q("total",27.)*30))]; print("smallest gap between ball and balloon",round(GAP,2))
    else: run(pose)
