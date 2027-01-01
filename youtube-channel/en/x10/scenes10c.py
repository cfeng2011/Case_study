"""x10, part 3c: the thirteen, people and friends, the table, round 5, and the law: on a ball nobody survives round six, on a donut everybody can"""
from scenes10b import *
import donut,balls
from globe9 import Globe
NET=json.load(open(H10+"/net.json")); W10=donut.W10; BIG13=[c_ for c_ in neigh.C if KR[c_]==5]; assert len(BIG13)==13
V["core"]=Glide([(st("core")[0]-.3,40,25,520),(W("i1","And these"),64,43,860),(Z_("i2"),64,42,900)],.35); V["r5"]=Glide([(st("r5")[0]-.3,80,44,760),(AT["j2"],80,46,780),(W("j3","Russia"),75,50,800),(Z_("j3"),70,44,900),(AT["j4"],82,40,820),(st("zero")[0]+.2,80,38,800),(AT["j7"],80,30,640),(st("zero")[1]+.4,120,20,560)],.35)
class BallG(Globe):
    """the globe painter with the map of a planet that does not exist"""
    LV=4
    def __init__(s,name,light=(-.46,.52,.72)):
        s.rgb=[np.load(f"{W10}{name}_rgb{k}.npy",mmap_mode="r") for k in range(s.LV)]; s.id=[np.load(f"{W10}{name}_id{k}.npy",mmap_mode="r") for k in range(s.LV)]; s.w=np.array([a.shape[1] for a in s.id],np.int32); P_=ctypes.c_void_p; s.pr=(P_*s.LV)(*[a.ctypes.data for a in s.rgb]); s.pi=(P_*s.LV)(*[a.ctypes.data for a in s.id]); s.L=ctypes.CDLL(W9+"globe.so"); s.light=unit(np.array(light)); s.L.globe.restype=None
def disc(p,r):
    """points around p, r radians away"""
    e=unit(np.cross(p,[.3,.5,.81])); n=np.cross(p,e); w=np.linspace(0,2*PI,25)[:,None]; return p*math.cos(r)+(e*np.cos(w)+n*np.sin(w))*math.sin(r)
def ballworld(name,c_,E,rin,rout): E=np.array(E); return World(BallG(name),c_,rin,E[:,0],E[:,1],lambda i: [disc(c_[i],rout if np.isscalar(rout) else rout[i])])
SC,SD=balls.soccer(); SE=balls.pairs(SC,SD); SW=balls.waves(32,SE,6)[0]; HZ=np.load(H10+"/hundred.npz"); HC,HE=HZ["c"],[tuple(e) for e in HZ["E"].tolist()]
DS6=np.full(32,1e9); _t=W("k4","kills",-.05); [DS6.__setitem__(i,_t+.055*n) for n,i in enumerate(sorted(SW[0],key=lambda i:-SC[i][2]))]; _u=_t+.055*12+.55; [DS6.__setitem__(i,_u+.045*n) for n,i in enumerate(sorted(SW[1],key=lambda i:-SC[i][2]))]
def collapse(n,E,c_,start):
    """one country after the other, always the nearest one with five or fewer neighbors left: the hole grows"""
    nb=[set() for _ in range(n)]; [(nb[a].add(b),nb[b].add(a)) for a,b in E]; al=set(range(n)); o=[]; p=np.array(start,float)
    while al:
        q=[i for i in al if len(nb[i]&al)<6]; assert q; i=max(q,key=lambda i: float(c_[i]@p)+.02*(6-len(nb[i]&al))); o.append(i); al.discard(i)
    return o
HO=collapse(100,HE,HC,ll(-20,20)); H0,H1=W("k5","Bob eats",.05),W("k5","Until",.75); DH6=np.full(100,1e9)
for n,i in enumerate(HO): DH6[i]=H0+(H1-H0)*(.55*(n/99)+.45*(n/99)**.6) if n else H0
BT=[(Z_("l2")+.10,.64),(Z_("l2")+.62,.65),(Z_("l2")+1.12,.66),(W("l3","Tastes",-.55),.68),(Z_("l3")+.05,.70),(Z_("l3")+.40,.74)]      # second and size of every bite
DTILT=lambda t: 40+5*math.sin(t*.7); DYAW=lambda t: (t-AT["k8"])*46.
def dcam(t): return donut.cam(DTILT(t),DYAW(t),-8+3*math.sin(t*.9))
def bites(t):
    """bites on the right side of the donut, where Bob is"""
    o=[]
    for T,r in BT:
        if t<T: break
        M=dcam(T); v=M.T@np.array([1.,0,0]); a=math.atan2(v[1],v[0]); o.append((math.cos(a),math.sin(a),0.,r)); o.append((math.cos(a+.50),math.sin(a+.50),0.,r*.95)); o.append((math.cos(a-.50),math.sin(a-.50),0.,r*.95))
    return o
class SceneC(SceneB):
    def wd(s,k):
        """the planets of the last part, loaded when they are needed"""
        r=np.array([.30]*12+[.37]*20); return s.places(("wd",k),lambda: ballworld("land",SC,SE,r,np.array([.40]*12+[.45]*20)) if k=="land" else ballworld("socc",SC,SE,r,.45) if k=="socc" else ballworld(k,HC,HE,np.full(100,.155),.33))
    # --- the thirteen ------------------------------------------------------------------------------------------
    def do_core(s,c,t,a,b,al_):
        q=AT["i3"]-.10; cam=V["core"]
        if t<q:
            M,R=cam.M(t),cam.R(t); cn=count(t); g=s.ground(t,None); s.world(c,t,M,GX,GY,R,g); t0=W("i1","And these",-.05); t1=Z_("i1"); L=sorted((IX9[c_] for c_ in BIG13),key=lambda i:LP_[i][0]*.3+lola(LP_[i])[0]); T={i:t0+(t1-t0)*n/13 for n,i in enumerate(L)}; on=[i for i in L if t>=T[i]]; s.badges(c,t,M,GX,GY,R,4,None,cn,rmax=30.,only=set(on),floor={c_:19. for c_ in BIG13})
            big(c,"85 GONE IN ONE CHAIN REACTION",690,300 if 0 else 275,56,t,W("i1","Eighty",-.05),t0,RED,out=10)
            if on:
                panel(c,LX0,LY0,LX1-LX0,LY1-LY0,ease((t-t0)/.2),26,ba=.88); text(c,"STILL HERE",LX0+28,LY0+62,50,"#FFFFFF",1,900,"l"); text(c,str(len(on)),LX1-30,LY0+64,62,GOLD,1,900,"r"); c.drawLine(LX0+24,LY0+80,LX1-24,LY0+80,P("#8FA2FF",.35,2))
                for n,i in enumerate(L): x,y=LX0+52+(n//7)*300,LY0+130+84*(n%7); z=pop(t,T[i],.2,.4); z>0 and (chip(c,i,x,y,25*z),text(c,UP9[i],x+38,y+12,fit(UP9[i],33,800,170),"#FFFFFF",min(1.,z),800,"l"),badge(c,x+236,y,23*z,int(cn[0][i]),4))
            u=W("i2","Uzbek",-.05)
            if t>u: x,y,_=spot(M,GX,GY,R,LP_[IX9["uz"]]); ringmark(c,x,y,60,t); text(c,"UZBEKISTAN",x-20,y+104,52,GOLD,1,900,out=11)
            s.bob_(c,t); s.duo(c,t); s.says(c,t); s.hud(c,t); return
        z=AT["i4"]-.1; s.card(c,t,"fr",90,120,820,690,W("i3","France",-.05),b+.2,k=4,sub="10 NEIGHBORS AT THE START"); s.card(c,t,"kg",1010,120,820,690,W("i3","Kyrgyz",-.05),b+.2,k=4,sub="4 NEIGHBORS AT THE START"); t>W("i3","But all",-.05) and check(c,1740,740,44,pop(t,W("i3","But all",-.05),.2,0),16.)
        big(c,"NOT HOW MANY YOU HAVE…",960,890,80,t,W("i4","So it",-.05),b,"#FFFFFF",out=12); big(c,"HOW MANY STAY!",960,995,104,t,W("i4","It's about",-.05),b,GOLD,out=14)
    # --- people and friends ---------------------------------------------------------------------------------------
    def do_people(s,c,t,a,b,al_):
        k="i5"; P2=np.array(NET["P"]); X=960+P2[:,0]*760; Y=560+P2[:,1]*800; hub=NET["hub"]; core=set(NET["core"]); pl=NET["peel"]; t0=W(k,"They take",-.05); t1=W(k,"again",.55); ta=W(k,"can spread",-.1); DT={}
        for n,(kk,q) in enumerate(pl): [DT.__setitem__(i,t0+.35+(t1-t0)*n/max(1,len(pl)-1)) for i in q]
        back=ease((t-ta)/.35); rc={int(x):v for x,v in NET["rc"].items()}; rh={int(x):v for x,v in NET["rh"].items()}; vis=lambda i: 1. if i in core else max(back,1-ease((t-DT[i])/.25)); u=pop(t,a+.02,.3,.1); th=W(k,"better",.05); hot=lambda i: (ease((t-ta-.35-.28*rc[i])/.2) if i in rc else 0.) if t>=ta else 0.
        for p,q in NET["E"]: v=min(vis(p),vis(q)); h=min(hot(p),hot(q)); v>.02 and c.drawLine(X[p],Y[p],X[q],Y[q],P(GOLD if h>.5 else "#8FA2FF",(.9 if h>.5 else .45)*v*u,5 if h>.5 else 3))
        for i in range(len(X)):
            v=vis(i); r=(30 if i==hub else 25 if i in core else 18)*u; h=hot(i)
            if v<=.02: continue
            col="#FF7AB8" if i==hub else GOLD if (i in core and t>t1) or h>.5 else ("#4D94FF","#39D98A","#FF8A3C","#A57BFF")[i%4]; c.drawCircle(X[i],Y[i]+3,r*1.06,P("#050818",.5*v)); c.drawCircle(X[i],Y[i],r,P(col,v)); face(c,X[i],Y[i],r,look=(0,0),mood=.8 if h<.5 else 1.,say=.7*h,blink=1. if (t+i*.7)%3.7<.1 else 0.,al=v)
        big(c,"THE SAME TRICK WITH PEOPLE",960,80,84,t,a+.05,ta,GOLD,out=12); big(c,"TOO FEW FRIENDS? OUT!",960,1010,72,t,t0,t1+.3,RED,out=12); big(c,"THE CORE",960,1010,84,t,W(k,"And the ones",-.05),ta,GOLD,out=12)
        if t>=ta:
            big(c,"NEWS FROM THE CORE:",1470,80,58,t,ta,b,GOLD,out=10); big(c,f"{NET['m'][1]:.0f} PEOPLE HEAR IT",1470,150,66,t,W(k,"better",-.05),b,"#FFFFFF",out=10); z=W(k,"than the",-.05); big(c,"FROM THE MOST POPULAR:",430,80,58,t,z,b,"#FF7AB8",out=10); big(c,f"ONLY {NET['m'][0]:.0f}",430,150,66,t,W(k,"the most",-.05,0) if 1 else z,b,"#FFFFFF",out=10); text(c,"small example, average of 20,000 runs, 1 in 3 friends pass it on",960,1050,28,"#C9D4FF",.9,600)
        t<ta and None
    # --- the table ---------------------------------------------------------------------------------------------------
    def do_table(s,c,t,a,b,al_):
        c.drawRect(skia.Rect.MakeWH(1920,1080),P("#060A24",.55)); big(c,"IN WHICH ROUND DID YOUR COUNTRY GO?",960,52,62,t,a+.02,col=GOLD,out=8); cols=("#7FE3FF","#39D98A","#FFC83D","#FF8A3C","#FF5A8C"); rows_=[]
        for k in range(1,6): rows_+=[("h",k),("h2",k)]+[("c",IX9[c_]) for c_ in sorted([q for q in neigh.C if KR[q]==k],key=lambda q:SN9[IX9[q]])]
        n=23; C_=[]; col=[]
        for r in rows_:
            if r[0]=="h" and len(col)>n-4: C_.append(col); col=[]
            if r[0]=="h2": continue
            col.append(r); 
            if len(col)>=n: C_.append(col); col=[]
        col and C_.append(col); m=len(C_); w=1880/m; h=(1066-100)/n
        for i,cl in enumerate(C_):
            for j,(kd,v) in enumerate(cl):
                x,y=22+w*i,100+h*(j+.5); z=min(1.,max(0.,(t-a-.02*i-.01*j)/.15))
                if z<=0: continue
                if kd=="h": rr(c,x,y-h*.46,w-12,h*.92,9,cols[v-1],z); q=sum(KR[c_]==v for c_ in neigh.C); text(c,f"ROUND {v}: {q}",x+(w-12)/2,y+9,fit(f"ROUND {v}: {q}",27,900,w-26),INK,z,900)
                else: k=KR[CC9[v]]; chip(c,v,x+15,y,13,z); text(c,UP9[v],x+35,y+8,fit(UP9[v],23,800,w-52),cols[k-1],z,800,"l")
    # --- round 5 -----------------------------------------------------------------------------------------------------
    def do_r5(s,c,t,a,b,al_):
        q0=W("j4","China",-.05); f=t>=q0; O=s.order("r5",wave(5,1)+wave(5,2)); s.fall(c,t,V["r5"],O,"ROUND 5",("ru","am","ge","kg","tj","tr","tm"),board=not f,floor={"cn":44.,"ru":44.,"uz":24.,"kz":24.,"ir":24.,"af":20.}); f and s.card(c,t,"cn",1290,360,600,700,q0,b+.2,k=5)
        if t<AT["j2"]-.1: s.card(c,t,"cn",1290,360,600,700,W("j1","Fourteen",-.05),AT["j2"]-.1,k=5)
        for w,c_,n in(("One","kz","1"),("Two","af","2")):
            T=W("j6",w,-.05)
            if t>T: x,y,_=spot(V["r5"].M(t),GX,GY,V["r5"].R(t),LP_[IX9[c_]]); ringmark(c,x,y,50,t); z=pop(t,T,.2,.5); c.save(); c.translate(x-76,y-60); c.scale(z,z); text(c,n,0,30,92,GOLD,1,900,out=14); c.restore()
        t>W("j5","So is",-.05) and t<AT["j6"] and ringmark(c,*spot(V["r5"].M(t),GX,GY,V["r5"].R(t),LP_[IX9["uz"]])[:2],48,t,CYAN); s.callout(c,t,"j2",5)
    def do_zero(s,c,t,a,b,al_):
        cam=V["r5"]; M,R=cam.M(t),cam.R(t); cn=count(t); cx=GX+270*ease((t-AT["j7"])/.6); s.world(c,t,M,cx,GY,R,s.ground(t,None,5,1.,cn)); s.badges(c,t,M,cx,GY,R,5,None,cn); s.eat(c,t,cam,GX,GY); s.tags(c,t,s.order("r52",wave(5,2)),cam,loud=("cn","uz"),tofly=False); s.bob_(c,t); big(c,"0",960,470,420,t,AT["j7"]-.05,AT["j8"]-.1,GOLD,out=30); big(c,"NOBODY SURVIVES",1060,820,130,t,W("j7","Nobody",-.05),AT["j8"]-.1,RED,out=16); s.hud(c,t,a=1. if t<AT["j7"] else max(0.,1-(t-AT["j7"])/.2))
        if t>=AT["j8"]-.25: big(c,"IT'S A TIE!",960,420,210,t,W("j8","it's a tie",-.05),b,GOLD,out=22,rot=-3); s.duo(c,t,720.,1180.,1060.,430.,False,dict(look=(.8,0)),dict(look=(-.8,0)))
        else: s.duo(c,t); s.says(c,t)
    # --- the law -----------------------------------------------------------------------------------------------------
    def do_bad(s,c,t,a,b,al_): M=turn(ll(20+10*(t-a),15)); s.world(c,t,M,1260,520,400,s.ground(t,None)); s.duo(c,t,420.,1e4,1060.,560.,False,dict(mood=-1.,brow=-1.,arms=.8,look=(.8,.3))); s.says(c,t,590.,500.,58,16); big(c,"0 LEFT",1260,1000,84,t,a+.05,col=RED,out=12)
    def ballcam(s,t,w=24.,lat=16.,lon=0.): return turn(ll(lon+w*t,lat+8*math.sin(t*.6)))
    def do_soccer(s,c,t,a,b,al_):
        k="k2"; t0=W(k,"A soccer",-.10); t1=W(k,"Thirty",-.05); t2=AT["k4"]-.1; t3=W("k4","And not",-.1); t4=W("k4","or a billion",-.1); cx,cy=760.,560.; cm=type("C",(),dict(M=lambda q,t: s.ballcam(t),R=lambda q,t: 395.))()
        if t<t3:
            u=ease((t-t0)/.55); R=395.; M=cm.M(t)
            if t<t0: s.fog(c,t,cx,cy,300); s.duo(c,t,112.,306.,1070.,206.,False); big(c,"YOU'VE SEEN IT MANY TIMES",960,90,84,t,W(k,"You've",-.05),t0,GOLD,out=12); return
            y=cy+(1-u)*(-700)*(1 if u<1 else 0); mixk=ease((t-t1)/.4); D=DS6; cn=s.wd("land").count(t,D); wl=s.wd("land"); g=s.ground(t,D,6 if t>=t2 else 5,1.,cn,wl)
            if mixk<1: s.world(c,t,M,cx,y,R,Ground(),s.wd("socc"),rim=.3,glow=0.)
            if mixk>0: s.world(c,t,M,cx,y,R,g,wl,a=mixk); tb=W(k,"every one",-.05); z=ease((t-tb)/.25); z>0 and s.badges(c,t,M,cx,y,R,6 if t>=AT["k3"]-.1 else 5,D,cn,rmax=44.*z,a=z,wd=wl)
            s.eat(c,t,cm,cx,cy,D,key="six",end=36.,wd=wl); s.bob_(c,t,D); s.duo(c,t,cards=False); s.says(c,t)
            big(c,"32 COUNTRIES",960,80,92,t,t1,W(k,"This planet",-.05),"#FFFFFF",out=12); big(c,"5 OR 6 NEIGHBORS EACH",1535,470,52,t,W(k,"five or",-.05),AT["k3"]-.1,GOLD,out=10); z=W(k,"This planet",-.05); big(c,"SURVIVES ROUND 5!",960,80,96,t,z,AT["k3"]-.05,GREEN,out=14); big(c,"ROUND 6: YOU NEED 6",960,80,92,t,W("k3","round six",-.05),t3,GOLD,out=12)
            if t>=t2: L=int((D>t).sum()); big(c,f"{L} LEFT",1560,480,92,t,t2+.05,t3,GOLD if L else RED,out=12)
            return
        many=t>=t4; big(c,"EVERY MAP ON A BALL" if not many else "1,000,000,000 COUNTRIES",960 if not many else 880,80,92 if not many else 82,t,t4 if many else t3+.05,b,RED if not many else GOLD,out=12); z=pop(t,t4 if many else t3,.25,.15); wd=s.wd("hund") if not many else s.places("many",lambda: World(BallG("many"),HC,np.full(100,.1),np.zeros(0,int),np.zeros(0,int),None)); s.world(c,t,s.ballcam(t,20.),cx,cy+20,(395.+(130*ease((t-t4)/1.2) if many else 0.))*z,Ground(),wd); s.bob_(c,t,say=0.); s.duo(c,t,cards=False); big(c,"100 COUNTRIES",1560,480,64,t,W("k4","With",-.05),t4,"#FFFFFF",out=10); big(c,"ROUND 6 KILLS IT",1540,600,62,t,W("k4","It kills",-.05),b,RED,out=10)
    def do_why(s,c,t,a,b,al_):
        k="k5"; wd=s.wd("hund"); cx,cy,R=590.,590.,400.; cm=type("C",(),dict(M=lambda q,t: s.ballcam(t,14.,14.),R=lambda q,t: R))(); M=cm.M(t); D=DH6; cn=wd.count(t,D); hot=ease((t-W(k,"So some",-.05))/.25); g=s.ground(t,D,6 if hot>0 else None,hot,cn,wd); s.world(c,t,M,cx,cy,R,g,wd); s.badges(c,t,M,cx,cy,R,6,D,cn,rmax=33.,wd=wd,a=ease((t-a-.1)/.3)); s.eat(c,t,cm,cx,cy,D,key="hun",to=(1230.,226.),end=30.,wd=wd); s.bob_(c,t,D,x=1230.,y=216.,R=78.); L=int((D>t).sum()); t>=H0-.1 and big(c,f"{L} LEFT",1230,410,84,t,H0-.1,b,GOLD if L else RED,out=12)
        t0=W(k,"the average",-.05); big(c,"AVERAGE NUMBER OF NEIGHBORS",830,70,70,t,t0,b,GOLD,out=10); x0=1090; T=[t0+.25+.42*j for j in range(4)]; R_=(("32","5.625"),("100","5.88"),("1,000,000","5.999988"),("1,000,000,000","5.999999988"))
        if t>t0+.1:
            z=ease((t-t0-.1)/.2); panel(c,x0,490,800,480,z,28,ba=.9); text(c,"COUNTRIES",x0+372,546,34,"#C9D4FF",z,800,"r"); text(c,"AVERAGE",x0+412,546,34,"#C9D4FF",z,800,"l"); c.drawLine(x0+24,566,x0+776,566,P("#8FA2FF",.4*z,2))
            for j,(p,q) in enumerate(R_): zz=pop(t,T[j],.2,.15); zz>0 and (text(c,p,x0+372,630+74*j,46,"#FFFFFF",min(1,zz),900,"r"),text(c,q,x0+412,630+74*j,54,GOLD,min(1,zz),900,"l"))
            big(c,"NEVER 6!",x0+400,922,66,t,W(k,"always less",-.05),b,RED,out=8)
        big(c,"SOMEBODY HAS 5 OR FEWER",830,150,56,t,W(k,"So some",-.05),H0,RED,out=10); s.duo(c,t,1e4,1810.,1072.,190.,False)
    def quiz_law(s,c,t,a,b):
        def pic(c,t,j,f):
            M=s.ballcam(t,30.)
            if j==0: s.world(c,t,M,0,20,128,Ground(),s.wd("land"),glow=.5,a=f)
            elif j==1: s.world(c,t,M,0,10,112,Ground(),s.places("many",lambda: World(BallG("many"),HC,np.full(100,.1),np.zeros(0,int),np.zeros(0,int),None)),glow=.5,a=f)
            else: donut.paint(c,0,8,84,dcam(t),a=f,halo=.5)
        s.quiz(c,t,a,b,"k6",[("WHICH PLANET","So which"),("SURVIVES ROUND 6?","survives")],("A BIGGER ONE","MORE COUNTRIES","A DONUT"),("A: a big","B: one","Or C"),2,"law","k7",pic=pic); s.duo(c,t,1510.,1750.,1060.,260.,False); s.bob_(c,t,x=1640.,y=250.,R=100.)
    def flower(s,c,x,y,r,k,t,T):
        """one country of the donut and the six around it, rolled out flat"""
        q=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]; H=lambda X,Y,z: skia.Path().addPoly([skia.Point(X+z*math.sin(PI/3*n),Y-z*math.cos(PI/3*n)) for n in range(6)],True); col=lambda n: "#%02x%02x%02x"%tuple(int(v) for v in donut.COL7[n])
        for n,(i,j) in enumerate(q): m=(k+i+3*j)%7; X,Y=x+r*3**.5*(i+.5*j),y-r*1.5*j; z=pop(t,T+.05+.045*n,.14,.2); z>0 and (c.drawPath(H(X,Y,r*.96*min(1,z)),P(col(m),1)),c.drawPath(H(X,Y,r*.96*min(1,z)),P("#FFFFFF",.9,5)),text(c,str(m+1),X,Y+r*.27,r*.78,"#FFFFFF",1,900,out=r*.11))
        c.drawPath(H(x,y,r*.96),P(col(k),1)); c.drawPath(H(x,y,r*.96),P("#FFFFFF",1,9)); text(c,str(k+1),x,y+r*.36,r*1.05,"#FFFFFF",1,900,out=r*.13)
    def do_donut(s,c,t,a,b,al_):
        k="k8"; z=pop(t,a,.35,.12); M=dcam(t); cx,cy,R=620.,500.,300.; donut.paint(c,cx,cy,R*min(1.05,z),M); t0=W(k,"Seven",-.05); tn=W(k,"Round six",-.05); ok=t>=tn; 
        for n,(u,v) in enumerate(donut.UV):
            p,nn=donut.place(u,v); q=M@p; zz=(M@nn)[2]
            if zz>.18 and t>t0+.1*n: badge(c,cx+R*q[0],cy-R*q[1],(40 if not ok else 46)*min(1.,(zz-.18)/.2),6 if ok else n+1,6,1.,9.,BCOL["ok"] if ok else ("#FFFFFF",INK))
        big(c,"7 COUNTRIES",620,80,96,t,t0,tn,"#FFFFFF",out=12); t1=W(k,"And every",-.05); w=(tn-t1-.25)/7
        if t1<=t<AT["k9"]-.1:
            j=min(6,int((t-t1)/w)); panel(c,1180,110,680,760,ease((t-t1)/.2),34,ba=.86); s.flower(c,1520,470,112,j,t,t1+j*w if t<t1+7*w else t1+6*w); text(c,"ROLLED OUT FLAT",1520,172,40,"#C9D4FF",1,800); text(c,f"{min(7,j+1)} OF 7 TOUCH ALL THE OTHERS",1520,836,40,GOLD,1,900)
        big(c,"ROUND 6? NOBODY HAS TO GO!",1020,980,84,t,tn,AT["k9"]-.1,GREEN,out=14)
        if t>=AT["k9"]-.2:
            u=ease((t-AT["k9"]+.2)/.55); X,Y=1500+(700-1500)*u,1060+(330-1060)*u-320*math.sin(PI*u); h=430+(260-430)*u; gut(c,X,Y,h,t,say=lips(t,"G"),mood=1.,cheer=1.,arms=1.); u>.9 and s.says(c,t,880.,236.,52,16)
        else: s.duo(c,t,1e4,160.,1070.,210.,False)
    def do_gag(s,c,t,a,b,al_):
        cx,cy,R=620.,540.,300.; M=dcam(t); ic=ease((t-AT["l1"])/.5); B=bites(t); T=[q[0] for q in BT]; gone=t>=T[-1]; n=sum(t>=q for q in T); g=max([bump(t-q,.22,.12) for q in T]+[0.]); ch=.35*abs(math.sin(t*17))*(T[0]<t<T[-1]+.6)*(g<.1); sh=.0 if not n else 7*math.exp(-(t-T[n-1])*9)
        if not gone: donut.paint(c,cx+sh*math.sin(t*90),cy,R,M,bites=B,spr=ic,ice=ic)
        for q in T:
            u=t-q
            if 0<u<.8:
                rg=np.random.default_rng(int(q*100))
                for _ in range(26): w=rg.uniform(-PI,PI); v=rg.uniform(160,620); r=rg.uniform(4,15)*(1-u/.8); X,Y=cx+R+v*u*math.cos(w),cy+v*u*math.sin(w)*.8+700*u*u; c.drawCircle(X,Y,r,P(("#F2C078","#FFE3B0","#FF7AB8","#55D6F5","#FFC83D")[int(rg.integers(5))],1.))
        x=2250+(1330-2250)*ease((t-a-.1)/.7); x+=-150*g+175*ease((t-W("l4","Subscribe",-.25))/.45); bob(c,x,cy-40,185,t,look=(-.9,-.1),say=max(lips(t,"B"),ch),gulp=1.15*g,brow=.7,lid=.05,big=1.06)
        y=1070; t<T[-1]+.3 and s.duo(c,t,190.,1e4,y,300.,False,dict(shock=1. if t>a+.5 else 0.,mood=-1.,brow=1.,look=(.9,.5),arms=1.)); s.says(c,t,300.,720.,50,16); big(c,"7 COUNTRIES, 1 SNACK",700,90,84,t,W("l3","Tastes",-.05),AT["l4"]-.1,GOLD,out=12); u=W("l4","Subscribe",-.05)
        big(c,"SUBSCRIBE",640,440,170,t,u,col=RED,out=22,rot=-3); big(c,"GUESS FIRST. THEN CHECK.",640,640,70,t,u+.35,col="#FFFFFF",out=10)
