"""x12, round two to four: continents, the map, the copy machine, China and its partner"""
from scenes12a import *
_w=np.load(D12+"/world12.npz"); W12P=_w["p"]; W12O=_w["off"]; W12W=_w["who"]; W12G=_w["grp"]; CODE=[f["c"] for f in json.load(open(D12+"/../x07/facts.json"))]
def _paths():
    d={}
    for j in range(len(W12W)): d.setdefault(int(W12W[j]),{}).setdefault(int(W12G[j]),[]).append(j)
    o={}
    for k,G_ in d.items():
        p=skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd); [p.addPoly([skia.Point(float(x),float(y)) for x,y in W12P[W12O[j]:W12O[j+1]]],True) for L in G_.values() for j in L]; o[CODE[k] if k>=0 else ""]=p
    return o
LAND=_paths(); MID={}
for k,p in LAND.items():      # the middle of the biggest piece
    if k: j=max((q for q in range(len(W12W)) if W12W[q]==CODE.index(k)),key=lambda q:np.prod(np.ptp(W12P[W12O[q]:W12O[q+1]],0))); e=W12P[W12O[j]:W12O[j+1]]; MID[k]=tuple(e.min(0)*.5+e.max(0)*.5)+(float(max(np.ptp(e,0))),)
from flat12 import proj
for k,lo,la in(("va",12.45,41.9),("mc",7.42,43.74),("nr",166.93,-.53),("tv",179.2,-8.5),("sm",12.46,43.94),("li",9.55,47.16)): x,y=proj(lo,la); MID.setdefault(k,(float(x),float(y),.001))
def worldmap(c,cx,cy,g,col,a=1.,dots=(),rest="#2A2F5E",edge="#0A0F2C",only=None):
    """the flat map; col(code) gives the color of a country"""
    c.save(); c.translate(cx,cy); c.scale(g,g); e=P(edge,a,1.3/g)
    for k,p in LAND.items():
        if only and k not in only: continue
        q=rest if not k else col(k)
        if q: c.drawPath(p,P(q,a)); c.drawPath(p,e)
    for k in dots:
        q=col(k)
        if q and k in MID and MID[k][2]<.030: x,y,_=MID[k]; c.drawCircle(x,y,6.5/g,P("#FFFFFF",a)); c.drawCircle(x,y,5./g,P(q,a))
    c.restore()
def landed(q,t,side=1,d=FALL):
    """how many countries of a side lie in the jar, and how many people"""
    b=q.spec; L=[x for x in b if x[1]==side and x[2]+d<=t and (len(x)<9 or t<x[8])]; return len(L),sum(x[5] for x in L)

class SceneB(SceneA):
    def do_quizc(s,c,t,a,b,al_):
        s.hall(c,t,dim=.5)
        def pic(c,t,j,f):
            L=(EU,AF,AM)[j]; g,x,y=((250.,-.28,.98),(165.,-.26,-.02),(118.,1.33,.10))[j]; s.layer_(c,("cp",j),(-172,-112,344,250),lambda h: worldmap(h,g*x,8+g*y,g,lambda k:("#FFFFFF","#FFE9B8","#FFE9B8")[0],1.,L,edge="#26305F",only=set(L)),f)
        s.quiz(c,t,a,b,"b2",[("WHICH ONE CAN BEAT","Only one"),("INDIA ALONE?","beat India")],("EUROPE","AFRICA","AMERICA"),("A: all","B: all","Or C"),1,"cont","b6",pic=pic,box=(70,80,1310,960)); big(c,"ROUND 2",725,300,210,t,AT["b1"]-.05,AT["b2"]-.1,GOLD,out=36); big(c,"CONTINENTS!",725,520,140,t,W("b1","I'm sending",-.05),AT["b2"]-.1,out=28); s.pair(c,t,1520.,1765.,1066.,270.,ag=.9*(lips(t,"G")>0)); s.bobb(c,t,1640.,300.,92.,look=(-.6,.3))
    def layer_(s,c,key,box,f,a=1.):
        """a small drawing that is made once: box = left, top, width, height"""
        x,y,w,h=box; M_=c.getTotalMatrix(); m=round(math.hypot(M_.getScaleX(),M_.getSkewY())*4)/4+.25; k=(key,m)
        if k not in s._ar: q=surf(int(w*m),int(h*m)); g=q.getCanvas(); g.clear(skia.ColorTRANSPARENT); g.scale(m,m); g.translate(-x,-y); f(g); s._ar[k]=q.makeImageSnapshot().withDefaultMipmaps()
        c.drawImageRect(s._ar[k],skia.Rect.MakeXYWH(x,y,w,h),SP,skia.Paint(Alphaf=a))
    def contin(s,c,t,a,b,nm,key,N_,tip=None,last=None):
        q=SIM[nm]; n,v=landed(q,t); win=tip is not None and t>tip; z,x,y=keys(t,[(a,1.06,1000,560),(a+1.2,1.,960,540)]); c.save(); s.see(c,z,x,y); s.hall(c,t,l1=1.+.8*win); pos,th,J=s.rig(c,t,q,over=lambda p: s.champ(c,t,p)); s.pair(c,t,ag=1. if win else .25,cg=1.*win,cm=.5*win,jump=abs(math.sin(t*6))*.5*win,mg=1. if win else .2,lookg=(.85,-.5),lookm=(.8,-.5))
        L=[(next(i for i,k in enumerate(q.c) if k==cc and i>0),t0) for cc,t0 in N_]; s.names_(c,t,q,pos,L,50); c.restore(); s.board(c,t,"INDIA",f"{key}: {n} COUNTRIES",IND,v)
    def do_europe(s,c,t,a,b,al_): s.contin(c,t,a,b,"europe","EUROPE",[("ru",W("b3","Russia",-.05))]); big(c,"ONLY HALF!",960,430,150,t,W("b3","only half",-.05),b,RED,out=30)
    def do_america(s,c,t,a,b,al_): s.contin(c,t,a,b,"america","AMERICA",[("ca",W("b4","Canada",-.05)),("cl",W("b4","Chile",-.05))]); big(c,"NOT ENOUGH!",960,430,150,t,W("b4","Not enough",-.05),b,RED,out=30)
    def do_africa(s,c,t,a,b,al_): tip=W("b5","Africa wins",.0); s.contin(c,t,a,b,"africa","AFRICA",[],tip); big(c,"AFRICA WINS!",960,430,160,t,tip,b,GREEN,out=32); t>tip and confetti(c,t,tip); s.bubb(c,t,"G",690.,770.,36,17)
    def do_map(s,c,t,a,b,al_):
        c.drawRect(skia.Rect.MakeWH(1920,1080),lin(0,0,0,1080,(("#0B1440",0),("#16246C",.6),("#0B1238",1)))); s.layer(c,"sea",lambda g: (g.drawOval(skia.Rect.MakeXYWH(60,214,1800,870),P("#3F6BE0",.14)),0)); T={}; k="b7"
        for L,w0,d in((EU,"Europe",.9),(NA,"North America",.9),([x for x in OC if x not in("au","nz")],"all the islands",1.0)):
            t0=W(k,w0,-.05); M=sorted(L,key=lambda q:MID.get(q,(0,0,0))[0]); [T.__setitem__(q,t0+d*j/len(M)) for j,q in enumerate(M)]
        T["au"]=W(k,"Australia",-.05); T["nz"]=W(k,"New Zealand",-.05); names={"cl":"Chile","bo":"Bolivia","ec":"Ecuador","py":"Paraguay","uy":"Uruguay","gy":"Guyana","sr":"Suriname"}; [T.__setitem__(q,W(k,n,-.05)) for q,n in names.items()]; cx,cy,g=960.,640.,338.; pu=.5+.5*math.sin(t*5)
        def col(q):
            if q=="in": return mix_("#FF8A1E","#FFC27A",pu)
            if q not in T or t<T[q]: return "#46509A"
            u=min(1.,(t-T[q])/.35); return mix_("#FFFFFF",BLU,ease(u))
        worldmap(c,cx,cy,g,col,1.,T); x,y,_=MID["in"]; X,Y=cx+g*x,cy+g*y; ringmark(c,X,Y,62,t,ORA,1.,6); f=min(1.,(t-a)/.3); text(c,"INDIA",X+6,Y+112,50,ORA,f,900,out=13)
        for q,n in names.items():
            t0=T[q]
            if t0<=t<t0+1.1: x,y,_=MID[q]; u=pop(t,t0,.18,.2)*min(1.,(t0+1.1-t)/.15); text(c,n.upper(),cx+g*x+(0 if q in("uy","gy","sr") else 0),cy+g*y+14,40*u,"#FFFFFF",1,900,out=11)
        n=sum(1 for q,t0 in T.items() if t>=t0+.2); v=sum(POP[q] for q,t0 in T.items() if t>=t0+.2); s.board(c,t,"INDIA",f"{n} COUNTRIES",IND,v); w_=W("b9","India still",-.05); big(c,"89 COUNTRIES",960,930,120,t,W(k,"eighty-nine",-.05),w_,BLU,out=24); big(c,"INDIA STILL WINS!",960,900,130,t,w_,b,ORA,out=28); big(c,f"BY {IND-sum(POP[q] for q in T):,} PEOPLE",960,1010,64,t,W("b9","By one",-.05),b,out=18); gut(c,120,1070,190,t,say=lips(t,"G"),mood=.9 if t<w_ else -.8,look=(.8,-.5),arms=.5*(lips(t,"G")>0)); mth(c,305,1070,170,t,say=lips(t,"M"),look=(.8,-.6)); s.bubb(c,t,"G",300,810,38,22)
    def copier(s,c,t,on,x=1560.,cc="us"):
        """the copy machine above the right jar"""
        sh=3*math.sin(t*60)*on; c.save(); c.translate(x+sh,0); c.scale(.92,.92); rr(c,-190,-30,380,206,26,"#0A0820"); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-180,-30,360,196),20,20),lin(0,-20,0,166,(("#F4F7FF",0),("#B9C6E8",.6),("#8390BC",1)))); rr(c,-150,22,212,62,14,"#101A3C"); text(c,"COPY",-44,68,46,GREEN if on else "#9FB0FF",1,900); c.drawCircle(112,52,38,P("#101A3C")); s.orb(c,cc,112,52,33,t,f=0); rr(c,-160,112,300,40,12,"#0A0820"); q=(t*9)%1; on and rr(c,-152+250*q,118,34,28,8,"#9BFFC4",.9); c.restore()
    def do_copyus(s,c,t,a,b,al_):
        q=SIM["copyus"]; TS_=[q.spec[j][2] for j in range(1,6)]; n=sum(t>=x+.55 for x in TS_); on=any(-.25<t-x<.25 for x in TS_); win=n==5 and t>TS_[4]+.8; z,x,y=keys(t,[(a,1.,960,540)]); c.save(); s.see(c,z,x,y); s.hall(c,t,l1=1.+.8*win); pos,th,J=s.rig(c,t,q,over=lambda p: s.champ(c,t,p)); s.copier(c,t,on); s.pair(c,t,ag=1. if win or lips(t,"G")>0 else .2,cg=1.*win,lookg=(.85,-.6),lookm=(.8,-.5),mg=1.); c.restore(); s.board(c,t,"INDIA",f"{n} x USA",IND,n*POP["us"]); big(c,"ROUND 3",960,430,190,t,AT["k1"]-.05,W("k1","I've",-.05),GOLD,out=34); big(c,"THE COPY MACHINE",960,430,96,t,W("k1","I've",-.05),AT["k2"]-.1,out=22)
        for j,x_ in enumerate(TS_): big(c,str(j+1),960,620,230,t,x_+.5,x_+1.05 if j<4 else b,GOLD if j<4 else GREEN,out=36)
        big(c,"5 USAs BEAT 1 INDIA",960,290,70,t,W("k2","You need",-.05),b,out=18)
    def do_copymore(s,c,t,a,b,al_):
        s.hall(c,t,dim=.35); g=.72
        for j,(cc,n,t0) in enumerate(JC):
            q=SIM["jar_"+cc]; X=250+473.3*j; c.save(); c.translate(X-g*1480,640-g*(PY+DROP)); c.scale(g,g); _,_,_,_,_,Q=q.at(t); [chain(c,1480+z*(BB+4),-500,1480+z*(BB+4),PY+DROP-HH) for z in(-1,1)]; jar(c,1480,PY+DROP,BLU,0); m=sum(t>=v[2]+FALL for v in q.spec)
            for i in range(n):
                x,y,an=Q[i]
                if x==x: s.orb(c,cc,float(x),float(y),float(q.r[i]),t,float(an),look=(.2,-.4))
            jar(c,1480,PY+DROP,BLU,1); c.restore(); u=pop(t,t0,.25,.2); s.orb(c,cc,X,256,52*u,t,rim="#FFFFFF",look=(0,.5)) if u>0 else None; big(c,U12(cc),X,350,50,t,t0,1e9,out=14); m>0 and text(c,str(m),X,930,120*(1+.12*math.exp(-6*max(0,t-t0-1.15))*(m==n)),GOLD if m<n else GREEN,1,900,out=26)
        rr(c,400,18,1120,118,30,"#0A0820",.82); text(c,"HOW MANY TO BEAT INDIA?",960,104,76,"#FFFFFF",1,900)
    def do_copyice(s,c,t,a,b,al_):
        q=SIM["copyice"]; th,wl,wr,_,_,Q=q.at(t); J=jars(th); on=any(x[1]==1 and -.1<t-x[2]<.1 for x in q.spec[1::40]); win=t>s.t_ice; z,x,y=keys(t,[(a,1.,960,540)]); c.save(); s.see(c,z,x,y); s.hall(c,t,l1=1.+.8*win); ice=Q[1:]; ok=~np.isnan(ice[:,0]); hid=set(range(1,len(q.c)))
        def over(p):
            s.champ(c,t,p); r=rI; m=_icy(s.m0); XF=[skia.RSXform(float(math.cos(a_))*m[1],float(math.sin(a_))*m[1],float(x_-m[1]*m[2]*(math.cos(a_)-math.sin(a_))),float(y_-m[1]*m[2]*(math.sin(a_)+math.cos(a_)))) for x_,y_,a_ in ice[ok]]
            XF and c.drawAtlas(m[0],XF,[skia.Rect.MakeWH(2*m[2],2*m[2])]*len(XF),[0xFFFFFFFF]*len(XF),skia.BlendMode.kModulate,SP)
        pos,th,J=s.rig(c,t,q,hide=hid,over=over); s.copier(c,t,on,cc="is"); k5=AT["k5"]-.2; s.pair(c,t,ag=1. if lips(t,"G")>0 else .2,lookg=(.85,-.6) if t<k5 else (.9,-.9),lookm=(.8,-.5),mg=.9 if t<k5 else -.5,bg=0. if t<k5 else -.6); u=ease((t-k5)/.4); u>0 and s.bobb(c,t,1770+320*(1-u),300,84,look=(-.7,-.5)); c.restore(); n=int((ok&(ice[:,1]>J[1][1]-HH)).sum()); s.board(c,t,"INDIA",f"{n:,} x ICELAND",IND,n*POP["is"]); big(c,f"{NI:,} ICELANDS!",960,430,130,t,W("k4","three thousand",-.05),k5,GREEN if win else GOLD,out=28); s.bubb(c,t,"B",1560,330,52,16,-1); big(c,"NO!",960,430,170,t,AT["k6"]-.03,b,RED,out=32)
    t_ice=1e9
    def do_old(s,c,t,a,b,al_):
        q=SIM["old"]; L_=W("c2","India took",-.1); z,x,y=keys(t,[(a,1.,960,540),(AT["c2"]+.1,1.12,1030,570),(L_,1.,960,540)]); dx_,dy_=shake(t,[(q.spec[1][2]+.62,15)]); c.save(); s.see(c,z,x+dx_,y+dy_); u=ease((t-L_)/.8); c2=AT["c2"]; s.hall(c,t,l0=1.+1.*(u>=1),l1=1.+1.*(c2<t<L_))
        def over(p):
            if 1 in p and c2-.1<t and u<1: x0,y0,r0=p[1]; x1,y1,r1=p[0]; X=x0+(x1-x0)*u; Y=y0+r0*.64+(y1-y0)*u-430*u*(1-u); g=pop(t,c2-.1,.3,.3); belt(c,X,Y,rad1("cn")/172*g,1.,-360*u)
            elif t<=c2-.1 or u>=1: s.champ(c,t,p,1.)
        pos,th,J=s.rig(c,t,q,over=over,fear=lambda i,k: .5*(k=="cn" and u>=1)); u>0 and u<1 and over(pos); s.pair(c,t,ag=1. if lips(t,"G")>0 else .2,lookg=(.85,-.5),lookm=(.8,-.5)); c.restore(); n,v=(1,POP["cn"]) if t>q.spec[1][2]+.6 else (0,0); h_=H0<t<H1+.25; s.board(c,t,"INDIA","CHINA" if n else "CHALLENGER",None if h_ else IND,None if h_ else v,bar=not h_); h_ and (text(c,"CHALLENGER",741,140,46,"#DCE4FF",1,900),text(c,"CHAMPION",1179,140,52,GOLD,1,900)); big(c,"ROUND 4",960,430,190,t,AT["c1"]-.05,W("c1","I need",-.05),GOLD,out=34); big(c,"CHINA!",960,430,190,t,W("c1","China",-.03),c2-.1,RED,out=34)
        if t>c2+.1: y_=int(1950+73*ease((t-W("c2","For a very",-.1))/(L_-W("c2","For a very",-.1)))); big(c,str(y_),960,430,190,t,c2+.1,b,GOLD if y_<2023 else GREEN,out=34); big(c,"THE OLD CHAMPION",960,560,62,t,c2+.1,L_,out=16); big(c,"INDIA TAKES THE BELT",960,560,62,t,L_,b,ORA,out=16)
    def do_quizk(s,c,t,a,b,al_):
        s.hall(c,t,dim=.5)
        def pic(c,t,j,f): s.orb(c,("ke","kr","co")[j],0,2,96,t,look=(0,0),rim="#FFFFFF",a=f,mood=.9)
        s.quiz(c,t,a,b,"c3",[("CHINA + 57,000,000 = INDIA","Today"),("WHO IS JUST BIG ENOUGH?","Who's")],("KENYA","SOUTH KOREA","COLOMBIA"),("A: Kenya","B: South","Or C"),0,"china","c7",pic=pic,box=(70,80,1310,960)); s.pair(c,t,1520.,1765.,1066.,270.); s.bobb(c,t,1640.,300.,92.,look=(-.6,.3))
    def do_kenya(s,c,t,a,b,al_):
        q=SIM["kenya"]; T0=tKE+.25; win=t>T0; z,x,y=keys(t,[(a,1.10,1060,560),(W("c4","And Kenya",.1),1.35,1230,560,.8),(T0+.1,1.,960,540,.7)]); dx_,dy_=shake(t,[(T0,12)]); c.save(); s.see(c,z,x+dx_,y+dy_); s.hall(c,t,l1=1.+.8*win); pos,th,J=s.rig(c,t,q,over=lambda p: s.champ(c,t,p),fear=lambda i,k: (1.*win if k=="in" else 0.)); idx={k:i for i,k in enumerate(q.c)}
        for k in("kr","co"):      # jumps out again
            u=(t-KT[k][1])/.8
            if 0<=u<1: x0,y0=s.places(("out",k),lambda: q.at(KT[k][1]-.03)[5][idx[k]][:2]); X=x0+460*u; Y=y0-980*u+760*u*u; s.orb(c,k,X,Y,rad1(k),t,6*u,mood=-.8)
        s.names_(c,t,q,pos,[(idx[k],KT[k][0]+.30) for k in("kr","co","ke")],54,life=1.45,z=z); s.pair(c,t,ag=1. if win else .2,cg=1.*win,cm=.5*win,jump=abs(math.sin(t*6))*.5*win,lookg=(.85,-.5),lookm=(.8,-.5),mg=1. if win else .2); c.restore()
        k=next((k for k in("kr","co","ke") if KT[k][0]+.55<=t<KT[k][1]),None); s.board(c,t,"INDIA","CHINA"+(" + "+{"kr":"S. KOREA","co":"COLOMBIA","ke":"KENYA"}[k] if k else ""),IND,POP["cn"]+(POP[k] if k else 0)); big(c,"NOT ENOUGH",960,430,110,t,W("c4","Not enough",-.05),W("c4","Colombia",-.1),RED,out=26); big(c,"NOT ENOUGH",960,430,110,t,W("c4","Still not",-.05),W("c4","And Kenya",-.1),RED,out=26); win and confetti(c,t,T0); big(c,"YES!",960,420,190,t,AT["c5"]-.05,W("c5","By two",-.05),GREEN,out=34); big(c,f"+{POP['cn']+POP['ke']-IND:,} PEOPLE",960,420,100,t,W("c5","By two",-.05),AT["c6"]-.1,GREEN,out=24); big(c,"KENYA BEATS INDIA!",960,420,110,t,AT["c6"]-.05,b,GREEN,out=26); big(c,"(WITH A LITTLE HELP)",960,530,56,t,AT["c7"]-.05,b,out=16)
_IC={}
def _icy(m):
    k=round(m,3)
    if k not in _IC: n=max(5,int(math.ceil(rI*m*2))); q=surf(4*n,4*n); g=q.getCanvas(); g.clear(skia.ColorTRANSPARENT); flag(g,fl9(CCI["is"]),2*n,2*n,1.96*n,0.,0.,.14,1.,.8); _IC[k]=(q.makeImageSnapshot().withDefaultMipmaps(),rI/(2*n),2*n)
    return _IC[k]
_q=SIM["copyice"]; SceneB.t_ice=next((_q.t0+i/60 for i in range(_q.n) if _q.a[i][1]>0 and _q.a[i][2]>_q.a[i][1]),1e9)
