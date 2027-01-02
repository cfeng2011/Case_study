"""Two cars with the same brakes start to brake at the same line, one at 70 and one at 100 miles an hour. The first stops just in front of the boxes, the second still does 71 there (v*v = 100*100 - 70*70). Then the same with 20 and 30: 22."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.70
from places import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["one","hun","brk","stp","fst","cd","go","a_","eny","sqr","twi","whe","hlf","sty","twe","thi","hit","total"]
one,hun,brk,stp,fst,cd,go,a_,eny,sqr,twi,whe,hlf,sty,twe,thi,hit,total=[Q(k,1e6) for k in E_]
TAU=math.tau; KC=1.22; NOSE=1.56*KC; LX=1.85; DW=9.2; DS=DW-.28; V7=9.0; V10=V7*100/70; AC=V7*V7/(2*DS); VW=math.sqrt(V10**2-2*AC*DW); TW=(V10-VW)/AC
X2=300.; D2=7.; S2=D2-.25; U2=6.4; U3=9.6; A2=U2*U2/(2*S2); UW=math.sqrt(U3**2-2*A2*D2); TW2=(U3-UW)/A2
TB=brk+.66; TR=a_-.04; H1=TR+TW; CUT1=eny-.40; R0=whe+.05; H2=hlf+.30; CUT2=sty-.34; T20=twe+.10; T30=hit+.02-TW2; H3=T30+TW2
def brake(t,T,v,a,stop):
    """distance behind the line, speed; on after the wall slower because of the boxes"""
    q=t-T
    if q<0: return v*q,v
    tt=v/a
    if stop: q=min(q,tt); return v*q-.5*a*q*q,v-a*q
    return v*q-.5*a*q*q,v-a*q
def crash(t,T,d,v):
    """the car after the crash"""
    q=max(0.,t-T); k=3.4; return d+.55*v*(1-math.exp(-k*q))/k*1.6
def rep_(t):
    """the slow replay: both cars side by side, so that the distance is the same"""
    q=max(0.,min(1.,(t-R0)/(H2-R0))); k=.12; return (q*q/(2*k) if q<k else q-k/2)/(1-k/2)
def yellow(t):
    if t<CUT1: return brake(t,TB,V7,AC,True)
    if t<CUT2: u=rep_(t); return DS*u,0.
    return (-.35*(1-math.exp((t-T20)*U2/.35)),0.) if t<T20 else brake(t,T20,U2,A2,True)
def red(t):
    if t<TB: q=t-TB; return V7*q+(-1.62)*(TB-t)-.0,V10
    if t<TR: return 0.,0.
    if t<CUT1: return (brake(t,TR,V10,AC,False) if t<H1 else (crash(t,H1,DW,VW),0.))
    if t<CUT2: return (DW*rep_(t) if t<H2 else crash(t,H2,DW,VW),0.)
    return (-.35*(1-math.exp((t-T30)*U3/.35)),0.) if t<T30 else brake(t,T30,U3,A2,False) if t<H3 else (crash(t,H3,D2,UW),0.)
def boxes(x0,y0,seed,s=.80):
    """a pile of boxes: home places and a flight for each of them"""
    rg=np.random.default_rng(seed); B=[]
    for i in range(3):
        for j in range(2):
            for k in range(3): B.append(dict(p=np.array([x0+(i-1)*(s+.03)+rg.uniform(-.02,.02),y0-s/2-.02-j*(s+.02),s/2+k*(s+.005)+.02]),r=rg.uniform(-.06,.06),v=np.array([rg.uniform(-3.4,3.4)+(i-1)*1.6,-rg.uniform(2.,8.5)-1.2*(1-j),rg.uniform(2.5,7.5)+k*1.1]),n=(int(rg.integers(-3,4)),int(rg.integers(-3,4)),rg.uniform(-2,2)),s=s))
    for b in B:
        p=b["p"].copy(); v=b["v"].copy(); P=[p.copy()]; h=b["s"]/2+.02; land=0; nb=0
        for n in range(240):
            v[2]-=15/60; p=p+v/60
            if p[2]<h:
                p[2]=h; nb+=1
                if nb==2: land=n/60
                v[2]=-v[2]*.34 if abs(v[2])>1.2 else 0.; v[:2]*=.62
            if nb>1 and v[2]==0: v[:2]*=.90
            P.append(p.copy())
        b["P"]=np.array(P); b["land"]=max(.5,land or 1.)
    return B
def boxat(b,q):
    if q<=0: return tuple(b["p"]),(0,0,b["r"])
    i=min(q*60,239.9); a=int(i); p=b["P"][a]*(1-(i-a))+b["P"][min(240,a+1)]*(i-a); u=min(1.,q/b["land"]); u=u*(2-u) if u<1 else 1.; return tuple(p),(b["n"][0]*math.pi/2*u,b["n"][1]*math.pi/2*u,b["r"]+b["n"][2]*u)
def build():
    global yc,rc,fr,piles,marks,puffs,line2
    reset("#A9DBFF",.78,expo=.10); sun("sun",(.45,.60,-.95),3.7,5,"#FFF1D8"); asp=mat("asp","#59627A",.95); gr=mat("grass2","#74BE5A",.95); wl=mat("wline","#FFFFFF",.7); leaf=[mat("lf%d"%i,c,.85) for i,c in enumerate(("#3F9B4F","#55AE55","#2F8750"))]; trunk=mat("trunk","#7A5236",.85); rg=np.random.default_rng(5)
    for X in(0.,X2):
        mesh("gr",[(X-60,-60,-.02),(X+60,-60,-.02),(X+60,110,-.02),(X-60,110,-.02)],[(0,1,2,3)],gr,smooth=False); mesh("rd",[(X-3.75,-60,0),(X+3.75,-60,0),(X+3.75,110,0),(X-3.75,110,0)],[(0,1,2,3)],asp,smooth=False)
        [box("dash",(X,-30+2.6*i,.008),(.14,1.3,.012),wl,0) for i in range(48)]; [box("edge",(X+s*3.55,20,.008),(.13,150,.012),wl,0) for s in(-1,1)]; box("line",(X,-.14,.012),(7.0,.34,.014),mat("bline","#FFD23F",.5,emit=.2),0)
    for i in range(34):
        for s in(-1,1):
            y=-13+1.9*i; h=s*rg.uniform(5.2,6.6)
            if i%2==0: box("post",(s*4.15,y,.42),(.13,.13,.84),wl,.02); box("pr",(s*4.15,y-.07,.66),(.15,.03,.17),mat("prd","#F2404F",.5),0)
            k=rg.uniform(.45,.85); [ball("bush",(h+dx*k,y+rg.uniform(-.3,.3),.25*k+z*k),r*k,leaf[(i+j)%3],18) for j,(dx,z,r) in enumerate(((0,.35,1.),(.8,.15,.75),(-.8,.1,.7)))]
    hc=("#FFB36B","#F7D774","#9AD0F5","#F29CA8","#B7E08A"); rf=mat("roof","#C2453A",.7); wn=mat("winb","#8FD8FF",.15,coat=.8,emit=.20)
    for i in range(6):
        for s in(-1,1):
            y=-4.5+8.6*i+(4.2 if s>0 else 0); x=X2+s*6.55; w,d,h=3.0,2.2,2.3; c=mat("hs%d"%((i*2+(s>0))%5),hc[(i*2+(s>0))%5],.8); box("hb",(x,y,h/2),(w,d,h),c,.04,2); V=[(x-s*(w/2+.2),y-d/2-.2,h-.05),(x-s*(w/2+.2),y+d/2+.2,h-.05),(x+s*(w/2+.2),y+d/2+.2,h-.05),(x+s*(w/2+.2),y-d/2-.2,h-.05),(x,y-d/2-.2,h+1.25),(x,y+d/2+.2,h+1.25)]; o=mesh("rf",V,[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(3,2,1,0)],rf,smooth=False); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); box("dr",(x,y-d/2-.02,.62),(.6,.06,1.24),mat("door","#8A4B2D",.5),.02,2); [box("wn",(x+q,y-d/2-.02,1.35),(.55,.06,.6),wn,.02,2) for q in(-.95,.95)]; [box("sw",(X2+s*4.35,y+q,.05),(1.1,2.08,.12),mat("walk","#C3CAD9",.9),.02) for q in(-6.45,-4.3,-2.15,0.)]; [ball("bush",(X2+s*(5.6+.5*j),y+4.4+.3*j,.35),.55-.1*j,leaf[(i+j)%3],18) for j in range(3)]
    yc,rc=car("#FFC21F"),car("#F2404F"); [setattr(o,"scale",(KC,)*3) for o in(yc,rc)]; [bpy.data.objects.remove(o) for g in(yc,rc) for o in list(g.children) if o.name.startswith("ring")]; fr=[Friend("mint",0,0,0,.62,hat=None),Friend("yellow",0,0,0,.62,hat=None),Friend("pink",-4.25,-8.4,.55,.55,hat=None),Friend("pink",X2+4.2,-5.6,.66,.55,hat=None)]
    cb=mat("card","#D9A066",.85); tp=mat("tape","#F3E3C3",.5); piles=[]
    for x0,y0,sd in((-LX,-DW,1),(LX,-DW,2),(X2-LX,-D2,3),(X2+LX,-D2,4)):
        L=boxes(x0,y0,sd); G=[]
        for b in L: s_=b["s"]; a=box("bx",(0,0,0),(s_,)*3,cb,.03,2); q=box("tp",(0,0,0),(s_*1.012,s_*.16,s_*1.012),tp,.0); G.append(group("bxg",[a,q]))
        piles.append((L,G))
    dk=mat("mark","#2B303D",.95); marks=[[box("mk",(0,0,.016),(.26,1,.006),dk,0) for _ in range(2)] for _ in range(2)]; sk=mat("smoke","#FFFFFF",1.,alpha=.55,emit=.5); puffs=[[ball("pf",(0,0,0),.30,sk,14) for _ in range(18)] for _ in range(2)]
def pose(t):
    two=t>=CUT2; X=X2 if two else 0.; D=D2 if two else DW; bl=[1.9,4.4,7.3,9.9,12.9,16.,19.,22.,25.,28.6,31.,34.]; ys,yv=yellow(t); rs,rv=red(t); w1=CUT1<=t<CUT2
    joy=0.; res=[]
    for i,(c,s_,v,g,x) in enumerate(((yc,ys,yv,fr[0],-LX),(rc,rs,rv,fr[1],LX))):
        bk=0<s_<D and v>.3 and not w1; pit=.045*bk+(.05 if w1 and R0<t<H2 else 0.); y=-s_+NOSE; c.location=(X+x,y,.02+.010*math.sin(t*61+i)*(v>3)); c.rotation_euler=(0,pit,-math.pi/2); sx=1. if i else -1.
        hitt=(H1 if t<CUT1 else H2 if t<CUT2 else H3); bang=i==1 and t>hitt; sh=.10*math.exp(-6*(t-hitt))*math.sin(40*(t-hitt)) if bang else 0.; worry=(1. if i==1 and ((TB<t<TR) or (TR<=t<CUT1) or (H2-1.0<t<CUT2) or t>T30) else 0.)+(1. if i==0 and ((TB<t<TB+2.0) or (two and T20<t<T20+1.9)) else 0.)
        g.pose(t,(X+x,y+.10+sh,1.52*KC+.26+abs(sh)),((.5,-.5) if i==0 else (-.5,-.5)),1.-1.9*min(1,worry),hop(t,TB+2.45,.34,.35)*(i==0)+hop(t,TB+2.85,.34,.35)*(i==0),[b+.5*i for b in bl])
        for j,m in enumerate(marks[i]):
            L=min(s_,D+1.2); on=s_>.05 and not (w1 and t<R0); show(m,on); m.scale=(1,max(.01,L),1); m.location=(X+x+(-.76,.76)[j],-L/2+NOSE*1.55,.016)
        T0=(TB if i==0 else TR) if t<CUT1 else (R0 if w1 else (T20 if i==0 else T30)); T1=T0+(2.0 if i==0 else .9) if not w1 else H2
        for k,o in enumerate(puffs[i]):
            T=T0+(T1-T0)*(k/18); q=(t-T)/.75; on=0<q<1; show(o,on)
            if on: sp=(yellow if i==0 else red)(T)[0]; o.location=(X+x+(.85 if k%2 else -.85)+.25*math.sin(k*2.1),-sp+NOSE*1.7+.5*q,.18+.8*q); o.scale=(max(.02,(.45+1.1*math.sin(math.pi*min(1,q*.9+.08))**.8)),)*3
    for p,(L,G) in enumerate(piles):
        T=(H1 if t<CUT1 else H2) if p==1 else H3 if p==3 else 1e9
        for b,g in zip(L,G): at,ro=boxat(b,t-T+.02); g.location=at; g.rotation_euler=ro
    for i in(2,3): f=fr[i]; T=(H1 if t<CUT1 else H2) if i==2 else H3; f.pose(t,f.p,((.8,.35),(-.8,.35))[i-2],1.-1.5*sm(t,T-.5,.3)*(t<T+2.5),hop(t,T+.05,.40,.9)+hop(t,T+.5,.3,.3),[b+.3*i for b in bl])
    # the camera
    sk=sum(.13*math.exp(-6*(t-T))*math.sin(52*(t-T)) for T in(H1,H2,H3) if T<t<T+1.2); el=math.radians(44); zb=sm(t,TB-.35,1.1)
    if not two:
        Z=np.array([0,(-ys+NOSE*.9-1.6)*(1-zb)-3.5*zb if t<CUT1 else -3.5,.35]); wide=8.6*(1-zb)+11.4*zb if t<CUT1 else 11.4; zc=sm(t,TR-.1,.7)*(1-sm(t,CUT1-.01,.01)) if t<CUT1 else 0.; Z[1]-=2.6*zc; wide-=1.9*zc; Z[0]+=.55*zc
        if w1: zd=sm(t,R0+.2,H2-R0); Z=np.array([0,-3.3-.5*zd,.35]); wide=11.5
    else: Z=np.array([X,-2.6,.5]); wide=11.2
    if t>1e5: Z=np.array([0.,0.,0.])
    Z=Z+np.array([sk,0,sk]); camera(tuple(Z+34*np.array([.02*math.sin(t*.5),-math.cos(el),math.sin(el)])),tuple(Z),wide)
    for n_,i,s_ in(("y",0,ys),("r",1,rs)): x=(-LX,LX)[i]; anchor(n_,(X+x,-s_+NOSE+.1,1.52*KC+.95)); anchor(n_+"f",(X+x,-s_-.05,.3))
    anchor("ln",(X,-.14,0)); anchor("wl",(X+LX,-D,1.3)); anchor("wy",(X-LX,-D,1.3)); anchor("lr",(X+3.5,-.14,0))
if __name__=="__main__": build(); run(pose)
