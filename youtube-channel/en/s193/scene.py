"""A bottle with three holes, kept full by a tap: the jet from the middle lands farthest, the other two land on the same spot."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from water import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e9
GO=Q("go",7.5); W0=Q("fast",13.)-.35; W1=Q("time",17.)-.30; W2=Q("midd",20.)-.30; W3=Q("books",23.)-.35; SH=Q("shower",25.)
XB=-2.95; RB=.90; H=5.1; G_=14.; HZ=[H*3/4,H/2,H/4]; XH=XB+RB; CL=("#FF5A5F","#FFD23F","#2F7BFF"); V_=[math.sqrt(2*G_*(H-h)) for h in HZ]; LAND=[XH+2*math.sqrt(h*(H-h)) for h in HZ]
OPEN=[[(GO+.06,W0),(W1+.18,W2),(W3-.1,BIG)],[(GO+.06,W0+.06),(W2+.18,BIG)],[(GO+.06,W1),(W3-.1,BIG)]]      # when each hole is open: top, middle, bottom
PROF=[(0,.02),(.72,.02),(.85,.08),(.90,.24),(.90,5.15),(.86,5.42),(.72,5.68),(.52,5.85),(.43,5.97),(.41,6.05),(.41,6.25)]
def cork(name,c):
    a=lathe(name,[(0,-.10),(.13,-.10),(.17,.16),(.17,.30),(0,.30)],mat("cork","#D8A164",.85),24); b=lathe(name+"c",[(0,.30),(.20,.30),(.21,.34),(.21,.44),(.18,.48),(0,.48)],mat("ck"+c,c,.4,coat=.4),24); return group(name,[a,b])
def build():
    global jets,corks,fr,stream,pud,lid,flags,wat,tap
    room(wall=6.8,bg="#F6D2C0",amb=.85,wtex="wallpaper",frames=False); mat("wall"); box("walld",(0,6.74,6.),(60,.1,40),mat("walld","#FF9E7A",.9,"wallpaper",spec=.1),0,uvs=.12); box("wain",(0,6.60,-2.0),(60,.2,2.8),mat("wain",rough=.35,tex="tiles",coat=.4),0,uvs=.19); box("rail",(0,6.55,-.52),(60,.34,.22),mat("white","#F4EEE2",.5),.06); lights(2500,800,size=5)
    fl=-.14; box("bath",(0,0,fl-1.75),(14.,6.2,3.5),mat("tub",rough=.28,tex="tiles",coat=.6),.10,4,uvs=.17)      # a white step that everything stands on
    rl=mat("ruler",rough=.5,tex="oak",rep=(.3,1.),coat=.2); x0,x1=XH,XH+6.; box("ruler",((x0+x1)/2,0,fl/2-.01),(x1-x0,1.9,-fl),rl,.03,2,uvs=.15); dk=mat("tick","#3B2A1E",.8)
    for i in range(1,24): q=.25*i; L=.95 if i%4==0 else .42; box("tk",(x0+q,-.95+L/2+.02,.003),(.045 if i%4==0 else .028,L,.008),dk)
    gm=mat("bot","#DDF3FF",.04,spec=.9,coat=1.,alpha=.16); b=lathe("bottle",PROF,gm,72); b.location.x=XB; r=ring("lip",.42,.055,mat("lip","#EAF7FF",.08,coat=1.,alpha=.7),48); r.location=(XB,0,6.25); r=ring("foot",.80,.06,mat("lip"),60); r.location=(XB,0,.09)
    w=[(0,.07),(.70,.07),(.81,.13),(.84,.26),(.84,H),(0,H)]; wat=lathe("water",w,mat("water","#2AA4FF",.06,spec=.6,coat=.5,alpha=.46,emit=.10),72); wat.location.x=XB; lid=lathe("top",[(0,H+.005),(.835,H+.005)],mat("wtop","#BDE9FF",.05,spec=.9,coat=.6,alpha=.75,emit=.25),72); lid.location.x=XB
    for h,c in zip(HZ,CL): k=ring("col",.205,.055,mat("col"+c,c,.35,coat=.5),32,12); k.location=(XH+.01,0,h); k.rotation_euler=(0,math.pi/2,0); d=lathe("dk",[(0,0),(.17,0)],mat("hole","#0E2A4A",.5,emit=.05),24); d.location=(XH+.012,0,h); d.rotation_euler=(0,math.pi/2,0)
    corks=[cork("ck%d"%i,c) for i,c in enumerate(CL)]; jets=[Jet("j%d"%i) for i in range(3)]; ch=mat("chrome","#DDE4EE",.14,metal=.95,spec=.7)
    P=[(XB-4.,0,7.0),(XB-.45,0,7.0)]+[(XB-.45+.45*math.sin(a),0,6.55+.45*math.cos(a)) for a in np.linspace(.15,math.pi/2,10)]+[(XB,0,6.48)]; tap=[mesh("tap",*tube(P,.20,20),ch),lathe("nz",[(0,6.40),(.25,6.40),(.25,6.60),(.20,6.64)],ch,28)]; tap[1].location.x=XB
    stream=mesh("stream",*tube([(XB,0,6.7-.05*i) for i in range(30)],.09,12),mat("jet#6CCBFF"))
    pm=mat("pud","#6CCBFF",.04,spec=.9,coat=.8,alpha=.62,emit=.15); pud=[lathe("pd%d"%i,[(0,.05),(.72,.045),(.90,.02),(.94,0)],pm,48) for i in range(2)]; [setattr(p,"location",(x,0,.012)) for p,x in zip(pud,(LAND[0],LAND[1]))]
    flags=[]
    for i,(x,C) in enumerate(((LAND[1],[(0,CL[1])]),(LAND[0],[(-.13,CL[0]),(.13,CL[2])]))):
        g=[lathe("pin",[(0,0),(.05,.10),(.26,.88),(.20,1.0),(0,1.0)],mat("pin"+CL[1],CL[1],.3,coat=.7,emit=.06) if i==0 else mat("pinw","#F4EEE2",.3,coat=.7),30)]+[ball("pb",(d,0,1.10),.33,mat("pin"+c,c,.3,coat=.7,emit=.06),30) for d,c in C]; g=group("flag",g); g.location=(x,.95,0); flags.append(g)
    sx,sy,sz=3.05,6.0,3.05; wd=mat("walr",rough=.45,tex="walnut",rep=(.35,1.),coat=.3); box("shelf",(sx,sy,sz),(3.1,1.25,.20),wd,.05,3); [box("brk",(sx+d,sy+.1,sz-.32),(.16,.8,.5),wd,.04) for d in(-1.1,1.1)]
    for d,c,h in((1.18,"#9B6BFF",1.0),): b=lathe("sham",[(0,0),(.30,0),(.34,.06),(.34,h*.78),(.24,h*.92),(.13,h),(0,h)],mat("sh"+c,c,.25,coat=.6),30); b.location=(sx+d,sy,sz+.10); q=lathe("shc",[(0,h),(.15,h),(.15,h+.20),(0,h+.20)],mat("white"),24); q.location=(sx+d,sy,sz+.10)
    fr=[Friend("mint",1.9,1.55,.82,.86,lean=.15)]
def rod_(name,a,b,r,m): return mesh(name,*tube([a,mix3(a,b,.5),b],r,12),m)
def pose(t):
    go=t>GO
    for i,(h,j) in enumerate(zip(HZ,jets)):
        at=(XH+.02,0,h); cur=next(((a,b) for a,b in OPEN[i] if a<=t<b+1.1),None); solo=(W0+.3<t<W1 and i==2) or (W1+.3<t<W2 and i==0) or (W2+.3<t<W3-.1 and i==1)
        j.pose(t,at,V_[i],G_,*(cur or (BIG,BIG)),beads=1. if solo else 0.,thin=1.)
        c=corks[i]; a=next((a for a,b in OPEN[i] if a<=t<b),None); inn=[b for a_,b in OPEN[i] if t>=b]
        if a is not None:      # flies off
            u=t-a; c.location=(XH+6.5*u,-.9*u-.3*i*u,h+(1.6+.5*i)*u-7.*u*u); c.rotation_euler=(0,math.pi/2+9*u,2*u); vis=u<.9 and c.location.z>-.2
        else:
            b=max(inn) if inn else None; k=0. if b is None else 1.6*(1-sm(t,b-.02,.16)); wg=.05*math.sin(40*t)*sm(t,Q("pull",1.8)-.05,.1)*(1-sm(t,Q("pull",1.8)+.55,.2)) if t<GO else 0.; en=(1-sm(t,-.25+.1*i,.45))*2.2; c.location=(XH+.05+k+en+abs(wg)*1.2,0,h); c.rotation_euler=(0,math.pi/2+wg,0); vis=True
        [show(o,vis) for o in c.children]
    on=t>GO+.02; u=t-GO-.02; z1=max(H,6.42-14*.5*u*u) if on else 6.4; z=np.linspace(6.44,z1-.02,30); P=np.stack([XB+.012*np.sin(9*z+30*t),0*z,z],1); move(stream,tube(P,.10*(1+.10*np.sin(7*z+38*t))*(1-.25*(6.5-z)/2),12)[0]); show(stream,on)
    lid.location.z=.02*math.sin(13*t)*on
    for i,p in enumerate(pud): g=sm(t,GO+.55,2.2); show(p,g>.01); k=max(.05,g)*(1+.03*math.sin(17*t+i)); p.scale=(k*(1.0,.92)[i],k*(.9,.84)[i],1)
    for i,f in enumerate(flags): a=(Q("mid",8.3)+.05,Q("same",10.)-.25)[i]; z=drop(t,a-.28,3.5,.28); on_=z<50 and t<W0+.1 or t>W3; [show(o,on_) for o in f.children]; f.location.z=min(z,40.) if t<W0+.2 else 0.
    f=fr[0]; i=1 if t<W0 else 2 if t<W1 else 0 if t<W2 else 1; lk=(XH,0,HZ[1]) if t<GO else (LAND[i],0,0) if t<W0 or t>W2 else (XH+2.,0,HZ[i]*.6)
    k=sm(t,GO+.20,.55); p=(lerp(1.9,2.75,k),lerp(1.55,5.9,k),lerp(.82,3.98,k)+2.0*math.sin(math.pi*max(0,min(1,(t-GO-.20)/.55)))*.6); f.pose(t,p,f.see(lk),-.3 if GO+.05<t<Q("mid",8.3)+.25 else 1.,hop(t,Q("same",9.),.42,.5)+hop(t,SH,.42,.5)+hop(t,SH+.5,.34,.3),[1.2,3.9,6.3,9.8,12.4,15.,17.6,20.3,22.8,24.9],turn=-.10)
    camera((.35*math.sin(.35*t),-17.,5.3),(.02,0,3.12),lerp(8.0,7.8,sm(t,GO,1.)))
    for i,h in enumerate(HZ): anchor("h%d"%i,(XH+.25,0,h)); anchor("l%d"%i,(LAND[i],0,0)); T=math.sqrt(2*HZ[i]/G_); q=.45*T; anchor("m%d"%i,(XH+V_[i]*q,0,h-G_*q*q/2))
    anchor("b",(XB,0,H/2)); anchor("win",(LAND[1],.95,1.42)); anchor("tie",(LAND[0],.95,1.42))
if __name__=="__main__": build(); run(pose)
