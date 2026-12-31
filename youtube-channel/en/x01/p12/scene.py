"""Circle into square. With a saw: 8, 16, 32 slices in a row, the edge stays bumpy; a cut along a curve makes one round and one hollow edge. Then as dust: 12,100 grains slide from the circle into the square."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
R=2.6; TH=.34; FZ=-.42; NS=32; DL=math.tau/NS; G=110; SD=R*math.sqrt(math.pi); H=SD/G; CX=3.75; PX=-1.75
def conf(N,i,y0=-.10):
    """place of small slice i when the disc is cut into N slices that stand side by side, one up, one down: point of the slice, turn"""
    k=i//(NS//N); al=math.pi/N; m=(k+.5)*2*al; up=k%2==0; c=R*math.cos(al); return np.array([(k-(N-1)/2)*R*math.sin(al)*1.012,y0+(-c/2 if up else c/2)]),(math.pi/2-m if up else -math.pi/2-m)
def near(a,b): return a+(b-a+math.pi)%math.tau-math.pi
def grains():
    """circle place and square place of every grain, both on one grid; five groups of grains that all slide by the same step, the others by short random ones"""
    rg=np.random.default_rng(7); g=(np.arange(-80,80)+.5); X,Y=np.meshgrid(g,g); P=np.stack([X.ravel(),Y.ravel()],1); D=P[np.argsort((P**2).sum(1),kind="stable")[:G*G]]; g=np.arange(G)-G/2+.5; X,Y=np.meshgrid(g,g); S_=np.stack([X.ravel(),Y.ravel()],1); key={tuple(q):i for i,q in enumerate(S_)}; T=-np.ones(len(D),int); used=np.zeros(len(S_),bool); C=np.zeros(len(D),int); st=[(24,20),(-26,14),(-18,-24),(28,-12),(6,30)]
    for c,v in enumerate(st,1):
        n=0
        for i in rg.permutation(len(D)):
            if T[i]>=0: continue
            j=key.get((D[i][0]+v[0],D[i][1]+v[1]))
            if j is not None and not used[j]: T[i]=j; used[j]=True; C[i]=c; n+=1
            if n==230: break
    a=np.where(T<0)[0]; b=np.where(~used)[0]; p=D[a].copy(); q=S_[b]       # the rest: sliced transport, then random swaps between neighbours
    for _ in range(260): th=rg.random()*math.pi; w=np.array([math.cos(th),math.sin(th)]); o1=np.argsort(p@w); o2=np.argsort(q@w); d=np.zeros(len(p)); d[o1]=(q@w)[o2]-(p@w)[o1]; p=p+d[:,None]*w*.8
    left=np.ones(len(b),bool); o=np.argsort(-np.linalg.norm(p,axis=1))
    from mathutils import kdtree
    kd=kdtree.KDTree(len(b)); [kd.insert((*x,0),i) for i,x in enumerate(q)]; kd.balance()
    for i in o:
        k=8
        while True:
            c=[j for _,j,_ in kd.find_n((*p[i],0),k) if left[j]]
            if c: break
            k*=3
        T[a[i]]=b[c[0]]; left[c[0]]=False
    r=a.copy()
    for _ in range(14):
        rg.shuffle(r); u,v=r[:len(r)//2],r[len(r)//2:2*(len(r)//2)]; du=np.linalg.norm(S_[T[v]]-D[u],axis=1); dv=np.linalg.norm(S_[T[u]]-D[v],axis=1); ok=np.maximum(du,dv)<26; x=T[u[ok]].copy(); T[u[ok]]=T[v[ok]]; T[v[ok]]=x
    assert len(set(T))==len(T)==G*G; return D*H,S_[T]*H,C
def build():
    global sec,arc,whole,rim,GD,GS,GC,dust,hh,ph,rh,cutl,box_,pk,saw,fr,key,fill,globe,rect,cv,amb
    room(z=FZ,wall=9.6); key,fill=lights(3000,820); rug=prism("rug",[(x*6.9,y*4.55) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))],FZ+.01,FZ+.05,mat("rug","#2C3F86",.95,sheen=.3),None,.2,.02); [box("rb",(0,s*4.2,FZ+.06),(13.2,.16,.02),mat("rugb","#8FA6F0",.95,sheen=.3)) for s in(-1,1)]; [box("rb",(s*6.55,0,FZ+.06),(.16,8.5,.02),mat("rugb")) for s in(-1,1)]
    oak=mat("oak",rough=.42,tex="oak",rep=(.45,1.),spec=.4,coat=.2); side=mat("side","#C79A62",.5); red=mat("redg","#FF4B4B",.4,emit=3.); yel=mat("glow","#FFE14A",emit=7.); blu=mat("blug","#4FC3F7",.4,emit=2.6)
    n=96; whole=prism("whole",[(R*math.cos(i*math.tau/n),R*math.sin(i*math.tau/n)) for i in range(n)],-TH,0,oak,side,.16,.03); rim=mesh("rim",*tube([(R*math.cos(i*math.tau/n),R*math.sin(i*math.tau/n),.02) for i in range(n)],.055,8,True),red); sec=[];arc=[]
    for i in range(NS): A=[(R*math.cos((i+j/4)*DL),R*math.sin((i+j/4)*DL)) for j in range(5)]; sec.append(prism(f"s{i}",[(0,0),*A],-TH,0,oak,side,.16,0)); arc.append(mesh(f"a{i}",*tube([(x,y,.02) for x,y in A],.030,6),red))
    cutl=[mesh(f"c{i}",*tube([(-R*math.cos(i*math.pi/4),-R*math.sin(i*math.pi/4),.02),(R*math.cos(i*math.pi/4),R*math.sin(i*math.pi/4),.02)],.045,8),yel) for i in range(4)]
    # plank for the curve
    AR=[(x,-2.30+math.sqrt(2.75**2-x*x)) for x in np.linspace(-2.3,2.3,41)]; wn=mat("wal",rough=.4,tex="walnut",rep=(.5,1.),coat=.4); lo=prism("lo",[(-2.3,-1.7),(2.3,-1.7),*AR[::-1]],-TH,0,wn,mat("wals","#7A4A28",.5),.2,.02); hi=prism("hi",[*AR,(2.3,1.55),(-2.3,1.55)],-TH,0,wn,mat("wals"),.2,.02); pk=(lo,hi); cv=(mesh("cl",*tube([(x,y,.02) for x,y in AR],.055,8),yel),mesh("ch",*tube([(x,y,.02) for x,y in AR],.055,8),blu),mesh("cc",*tube(np.array([(x,y,.04) for x,y in AR]),.045,8),yel))
    rect=mesh("rect",*tube([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],.04,8,True),yel)
    # dust
    GD,GS,GC=grains(); N=len(GD); rg=np.random.default_rng(11); hh=rg.random(N); ph=rg.random(N)*math.tau; rh=rg.random(N); h=H/2*.985; global CU; CU=np.array([(sx*h,sy*h,z) for z in(-TH,0) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]); V=np.zeros((N,8,3)); F=[];UV=[];MI=[]
    for i in range(N):
        o=8*i; F+=[(o+4,o+5,o+6,o+7),(o,o+1,o+5,o+4),(o+1,o+2,o+6,o+5),(o+2,o+3,o+7,o+6),(o+3,o,o+4,o+7)]; u=(GD[i][0]*.16,GD[i][1]*.16); UV+=[u]*20; MI+=[GC[i]]*5
    dust=mesh("dust",V.reshape(-1,3),F,[oak]+[mat("g"+c,c,.5,emit=.35) for c in("#FF4B5C","#FFC21A","#35C6F4","#6FE05A","#C77DFF")],UV,MI,smooth=False)
    saw=Saw(3.6); fr=[Friend("yellow",lean=.30,r=.98),Friend("pink",lean=-.28,r=.98),Friend("green",lean=.28,r=.98),Friend("orange",lean=-.25,r=.98)]
    m,k=64,32; V=[(1.05*math.sin(math.pi*j/k)*math.cos(math.tau*i/m),1.05*math.sin(math.pi*j/k)*math.sin(math.tau*i/m),1.05*math.cos(math.pi*j/k)) for j in range(k+1) for i in range(m)]; F=[]; UV=[]
    for j in range(k):
        for i in range(m): F.append((j*m+i,(j+1)*m+i,(j+1)*m+(i+1)%m,j*m+(i+1)%m)); UV+=[(i/m,1-j/k),(i/m,1-(j+1)/k),((i+1)/m,1-(j+1)/k),((i+1)/m,1-j/k)]
    e=mesh("earth",V,F,mat("earth",rough=.45,tex="earth",spec=.4,coat=.3),UV); s=ring("est",1.22,.05,mat("brass","#D9A441",.3,metal=.9)); s.rotation_euler=(math.pi/2,0,0); f=lathe("efo",[(0,0),(.62,0),(.55,.12),(.12,.2),(.10,.42),(0,.42)],mat("wal")); f.location.z=-1.62; globe=group("globe",[s,f,e]); globe["e"]=1; global EA; EA=e
def pose(t):
    cuts,put,almost,easy,look,bumpy,more,n16,n32,small,never,cant,curve,rnd,hollow,partner,y63,imp,tarski,any_,wild,years,y90,works,slide,turn,howmany,zeros,earth,so,imps,poss=[Q(k) for k in("cuts","put","almost","easy","look","bumpy","more","n16","n32","small","never","cant","curve","rnd","hollow","partner","y63","imp","tarski","anyp","wild","years","y90","works","slide","turn","howmany","zeros","earth","so","imps","poss")]; end=Q("total",80.)
    # --- slices
    solid=t<cuts+.75 or (t>=curve+.25 and t<any_-.05); grain=t>=any_-.05
    cx=CX*sm(t,cant-.05,1.0)*(1-sm(t,y63-.35,.9)); show(whole,solid); whole.location=(cx,0,0)
    for i,l in enumerate(cutl): show(l,cuts+.12*i<t<put+.15)
    R0=lambda i:(np.array([0.,0.]),0.); ST=[(put,1.05,8,.035),(n16-.25,.85,16,.012),(n32-.25,.85,32,.008)]
    for i in range(NS):
        o=sec[i]; on=not solid and not grain; show(o,on)
        p,a=np.array([0.,0.]),0.; hp=0
        for (t0,d,N,dl) in ST:
            u=sm(t,t0+dl*(i//(NS//N) if N==8 else i),d); q,b=conf(N,i); b=near(a,b); p=p*(1-u)+q*u; a=a+(b-a)*u; hp+=(.5 if N==8 else .22)*math.sin(math.pi*u)
        u=sm(t,cant-.05+.006*i,1.0); a=a+(near(a,0.)-a)*u; p=p*(1-u)+np.array([cx,0.])*u; hp+=.5*math.sin(math.pi*u); o.location=(p[0],p[1],hp); o.rotation_euler=(0,0,a)
        g=arc[i]; g.location=(p[0],p[1],hp); g.rotation_euler=(0,0,a); show(g,on and (look+.45<t<more+.1 or small-.1<t<cant))
    al=math.pi/8; w,h=8*R*math.sin(al)/2+.07,R*math.cos(al)/2+.0; show(rect,almost+.05<t<look+.1); move(rect,tube([(-w,-.10-h,.05),(w,-.10-h,.05),(w,-.10+h,.05),(-w,-.10+h,.05)],.04,8,True)[0])
    # --- curve: one round edge, one hollow edge
    c0=curve-.15; v=sm(t,c0,.55); out=sm(t,y63-.45,.55); gp=.42*sm(t,rnd-.35,.5); on=c0<t<y63+.12
    for o,s,g in((pk[0],-1,cv[0]),(pk[1],1,cv[1])): show(o,on); o.location=(PX,.1+s*gp-7*out*(1 if s<0 else 0)*0,6*(1-v)+7.5*out*out); show(g,on and t>(rnd if s<0 else hollow)-.02 and out<.4); g.location=o.location
    x=sm(t,curve+.45,.55); show(cv[2],on and x>.02 and t<rnd-.3); AR=np.array([(q,-2.30+math.sqrt(2.75**2-q*q),.04) for q in np.linspace(-2.3,-2.3+4.6*max(x,.02),41)]); on and move(cv[2],tube(AR,.045,8)[0]); cv[2].location=(PX,.1,0)
    show(rim,solid and partner+.05<t<tarski); rim.location=(cx,0,0)
    # --- saw: cuts at the beginning, gives up in 1963
    if cuts-.35<t<cuts+.95: a=min(3,max(0,int((t-cuts)/.13))); an=a*math.pi/4; u=sm(t,cuts-.35,.35); z=.06+4*(1-u)+5*sm(t,cuts+.60,.35); st=.35*math.sin(t*30); d=np.array([math.cos(an),math.sin(an)]); saw.pose((*(-d*(1.9+st)),z),(0,-.10,an))
    elif y63+.3<t<tarski+.6: u=sm(t,y63+.3,.6); f=sm(t,imp-.10,.28); g=sm(t,tarski+.1,.45); st=.22*math.sin(t*24)*(u>.9)*(1-f); saw.pose((3.0+4*(1-u)+st+4.5*g,-1.15-.55*f,.10+2.6*(1-u)*1.0-.40*f+3*g),(1.25*f,-.12*(1-f),math.pi*.86+.25*f))
    else: saw.pose((0,0,-50),(0,0,0),False)
    # --- dust
    show(dust,grain)
    if grain:
        a=sm(t,any_-.05,1.5); w=t*.9+ph; back=lambda t0,d,j:np.clip((t-t0-j)/d,0,1); e_=lambda u:u*u*(3-2*u)
        cl=GD+a*np.stack([np.cos(w)*(.15+.75*rh),np.sin(w)*(.15+.75*rh)],1); th=a*.55*np.sin(.5*(t-any_))*np.clip(1.6-np.linalg.norm(GD,axis=1)/R,0,1.6); c,s=np.cos(th),np.sin(th); cl=np.stack([cl[:,0]*c-cl[:,1]*s,cl[:,0]*s+cl[:,1]*c],1); zc=a*(.12+1.75*hh**1.3+.10*np.sin(2.1*t+ph))
        t1=works-1.75; u=e_(back(t1,1.25,.45*rh)); P=cl*(1-u[:,None])+GS*u[:,None]; z=zc*(1-u)+.25*np.sin(np.pi*u)
        s1=e_(back(slide+.10,1.25,.18*rh)); s2=e_(back(turn+.05,1.25,.18*rh)); m=s1-s2; 
        if t>slide: P=GS+(GD-GS)*m[:,None]; z=(.05+.20*(GC>0))*np.sin(np.pi*np.clip(m,0,1))
        V=CU[None]+np.stack([P[:,0],P[:,1],z],1)[:,None,:]; V[:,:4,2]=np.where(z[:,None]>.03,z[:,None]-H,V[:,:4,2]); move(dust,V.reshape(-1,3))
    show(rect,(almost+.05<t<look+.1) or works+.05<t<works+1.1)
    if t>works: q=SD/2+.05; move(rect,tube([(-q,-q,.05),(q,-q,.05),(q,q,.05),(-q,q,.05)],.04,8,True)[0])
    # --- light: night while nobody knows
    n=sm(t,tarski,1.0)*(1-sm(t,works-1.3,1.0)); key.data.energy=3000*(1-.62*n); fill.data.energy=820*(1+.5*n)
    g=sm(t,earth+.25,.45); b=1+.18*math.sin(math.pi*g); show(EA,g>.01); [show(o,g>.01) for o in globe.children]; globe.location=(3.98,.1,1.30); globe.scale=(max(.01,g*b),)*3; EA.rotation_euler=(.35,0,t*.7-1.2)
    # --- friends
    dg=lambda w,r:np.array([r*math.cos(math.radians(w)),r*math.sin(math.radians(w))]); A=[dg(150,4.2),dg(30,4.2),dg(110,4.2),dg(70,4.2)]; B=[np.array([-3.35,4.1]),np.array([3.35,4.1]),np.array([-1.15,4.7]),np.array([1.15,4.7])]; r=sm(t,cuts-.2,.8)*(1-sm(t,works+.2,.8)); F=[np.array([-3.1,3.45]),np.array([SD/2+1.6,.2]),np.array([-.95,SD/2+1.75]),np.array([1.25,SD/2+1.75])]; f1=sm(t,works+.2,.8)
    if t>earth-.2: F[1]=F[1]+(np.array([3.45,3.45])-F[1])*sm(t,earth-.2,.6)
    bl=(1.4,3.7,6.6,9.9,13.2,16.9,20.7,24.4,28.6,32.1,36.4,40.2,44.9,49.3,53.8,58.1,62.0,66.7,71.2,75.9); sad=max(sm(t,bumpy,.25)*(1-sm(t,more,.3)),sm(t,imp-.1,.3)*(1-sm(t,tarski+.5,.4)))*1.7; tg=(cx,0,0)
    if curve<t<partner: tg=(PX,0,0)
    elif t>=y63 and t<tarski: tg=(2.2,-1.2,0)
    elif t>earth: tg=(3.98,.1,1.3) if t<so else (0,-9,6)
    for i,f in enumerate(fr): p=(A[i]*(1-r)+B[i]*r)*(1-f1)+F[i]*f1; f.p=np.array([p[0],p[1],FZ+.98]); f.at=np.array([*p,FZ+.98]); jy=hop(t,works+.15+.08*i,.45,.8)+hop(t,poss+.10+.08*i,.45,.8)+hop(t,poss+.75+.08*i,.42,.5); f.pose(t,(p[0],p[1]),f.see(tg),1-sad,jy,[b+.35*i for b in bl],turn=(.25,-.25,.1,-.1)[i])
    # --- camera
    z1=sm(t,look-.05,.8)*(1-sm(t,more-.05,.7)); z2=sm(t,small-.1,.8)*(1-sm(t,cant-.1,.8)); z3=sm(t,works-.6,.9); hb=-.10+R*math.cos(math.pi/8)/2; k=max(z1,z2); xw=sm(t,curve-.3,.9)*(1-sm(t,y63-.3,.9)); ty=.25+(hb-.25)*k; camera((.35*math.sin(t*.22),-13.4+(1.0*k),20.4),(.55*xw,ty,0.),8.15-.25*sm(t,0,4)-4.7*z1-5.9*z2+.55*xw-.45*z3+.35*sm(t,earth-.2,.8))
    anchor("lo",(PX,-1.0-gp,.1)); anchor("hi",(PX,1.35+gp,.1)); anchor("tab",(cx,.0,.1)); anchor("top",(cx,R+.45,.1)); anchor("glo",(3.98,.1,2.75)); anchor("bump",(0,hb+.45,.1))
if __name__=="__main__": build(); run(pose)
