"""x17, pictures 1: Bob eats Florida, the rules, pick your state, rule 1 (no neighbors), rule 2 (cows), rule 3 (one lake)"""
from map17 import *
CARD={1:(("NO NEIGHBORS?","no neigh"),("I EAT IT!","I eat")),2:(("MORE COWS","more cows"),("THAN PEOPLE!","than people")),3:(("ONE LAKE IS BIGGER","one lake"),("THAN YOUR STATE!","than your")),4:(("MY CHOCOLATE","my choc"),("TOUCHES YOU!","touches")),5:(("ONE TOWER IS TALLER","one building"),("THAN ALL YOUR MOUNTAINS!","than all")),6:(("THE FIRST","the first"),("THIRTEEN!","thirteen")),7:(("OPEN WIDE","open wide"),("AND SAY: AAAH!","say")),8:(("ROAD TRIP!","Road"),(None,None)),9:(("COOKIES","Cookies"),("NEED MILK!","need"))}
RKEY={1:"a1",2:"b1",3:"c1",4:"e1",5:"f1",6:"g1",7:"i1",8:"j1",9:"k1"}; RSC={1:"one",2:"two",3:"three",4:"four",5:"five",6:"six",7:"seven",8:"eight",9:"nine"}
BT=(430.,282.,150.); BP=(1690.,268.,104.); BC=(960.,262.,156.); Z_ME=(893.,112.,4.3,0.,752.,600.); Z_TX=(420.,474.,2.3,0.,395.,640.); Z_SD=(421.,186.,3.7,0.,395.,600.)
def lake17(c,a=1.,fill=0.,col="#5FD08C"):
    """Lake Superior as blue jelly, in map units; fill: share that is covered with another color"""
    z=skia.Path(); [z.addPoly([skia.Point(*p) for p in r],True) for r in O17["superior"]]; z.setFillType(skia.PathFillType.kEvenOdd); x0,y0,x1,y1=558.6,65.2,678.9,122.8; c.save(); c.translate(1.2,2.0); c.drawPath(z,P("#06164A",.35*a)); c.restore(); c.drawPath(z,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(x0,y0),(x1,y1)],[C4("#5CC9FF",.95*a),C4("#1E7BE8",.97*a),C4("#0E4FC0",.98*a)],[0,.5,1])))
    if fill>0:
        xs=s_lake()[1]; x=xs[min(len(xs)-1,int(fill*(len(xs)-1)))]; c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeLTRB(x0-2,y0-2,x,y1+2),P(col,.93*a)); c.restore()
    c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True); c.translate(.9,1.1); c.drawPath(z,P("#FFFFFF",.55*a,1.0)); c.translate(-2.2,-2.6); c.drawPath(z,P("#04266E",.45*a,1.3)); c.restore()
_L=[]
def s_lake():
    """x up to which the lake must be filled for every share of its area"""
    if not _L:
        k=8; q=surf(130*k,70*k); g=q.getCanvas(); g.clear(0); g.scale(k,k); g.translate(-555,-60); z=skia.Path(); [z.addPoly([skia.Point(*p) for p in r],True) for r in O17["superior"]]; z.setFillType(skia.PathFillType.kEvenOdd); g.drawPath(z,P("#FFFFFF")); m=q.toarray()[...,3].sum(0).astype(float); u=np.cumsum(m)/m.sum(); _L.extend([z,[float(np.interp(f,u,np.arange(len(u))/k+555)) for f in np.linspace(0,1,201)]])
    return _L
def sign17(c,x,y,r,k,col="#FFFFFF"):
    """greater / smaller, drawn with two lines; k=-1: smaller"""
    c.drawPath(skia.Path().moveTo(x-k*r*.7,y-r).lineTo(x+k*r*.7,y).lineTo(x-k*r*.7,y+r),P(NAVY,1,r*.62)); c.drawPath(skia.Path().moveTo(x-k*r*.7,y-r).lineTo(x+k*r*.7,y).lineTo(x-k*r*.7,y+r),P(col,1,r*.36))
def donut(c,x,y,r,a=1.):
    z=skia.Path().addCircle(x,y,r).addCircle(x,y,r*.36); z.setFillType(skia.PathFillType.kEvenOdd); c.drawPath(z,P("#C98440",a)); z=skia.Path()
    for i in range(61): w=i*PI/30; q=r*(.86+.05*math.sin(i*1.9)); (z.lineTo if i else z.moveTo)(x+q*math.cos(w),y+q*math.sin(w))
    z.close(); z.addCircle(x,y,r*.46); z.setFillType(skia.PathFillType.kEvenOdd); c.drawPath(z,P("#FF8FB8",a)); rg=np.random.default_rng(5)
    for i in range(26): w,q,th=rg.uniform(0,6.28),r*rg.uniform(.53,.80),rg.uniform(0,3.1); X,Y=x+q*math.cos(w),y+q*math.sin(w); c.drawLine(X-r*.05*math.cos(th),Y-r*.05*math.sin(th),X+r*.05*math.cos(th),Y+r*.05*math.sin(th),P(("#FFFFFF","#7FE3FF","#FFD23D","#8DF0B5")[i%4],a,r*.045))
class SceneA(Map17):
    def setup(s):
        super().setup(); K=[(0.,TABV,0),(st("wall")[0]-.10,TOPV,.75)]; B=[(0.,BC,0),(st("wall")[0]-.10,BP,.75)]
        for n,sc in RSC.items(): a,b=st(f"r{n}"); K+=[(a-.30,TABV,.50),(b-.10,TOPV,.65)]; B+=[(a-.30,BT,.50),(b-.10,BP,.65)]
        K+=[(st("maine")[0]+.02,Z_ME,.75),(st("cows")[0]-.10,Z_TX,.70),(st("dakota")[0]-.05,Z_SD,.55),(W("b5","Moove",-.10),TOPV,.55)]; K=[k for k in K if k[:2]!=(st("r2")[1]-.10,TOPV)]; s.CAM=sorted(K,key=lambda k:k[0]); s.BOBS=sorted(B,key=lambda k:k[0]); s.cams2()
    def cams2(s): pass
    def stage(s,c,t,n=0,t0=None,lift={},hide=(),crew=True,count=True,menu=0,gk_={},mk_={},bk={},only=None,pin=True,**k):
        """the table, Bob, Gut and Math, the strip with the rule, the number of states that are left"""
        v=s.cam(t); up=1-v[3]/TABV[3]; zoomed=v[2]>1.36 or abs(v[0]-455)>2
        if v[3]<1 and zoomed: c.save(); c.clipRect(skia.Rect.MakeLTRB(0,0,1512,1080))
        s.table(c,t,v,hide=hide,lift=lift,only=only,**k); pin and (only is None or "TX" in only) and s.pin(c,t,v,hide,lift)
        if v[3]<1 and zoomed: c.restore(); s.side(c,1.)
        n and s.head(c,t,n,t0 if t0 is not None else 0.); menu and s.menu(c,t,menu); s.bobx(c,t,**bk); s.flying(c,t,v); count and up>.5 and s.count(c,t); crew and s.crew(c,t,gk_,mk_); return v
    def board(s,c,a=1.):
        """the plate without its map, for a picture of its own"""
        a>0 and c.drawRoundRect(skia.Rect.MakeLTRB(44,186,1460,1026),88,88,P(CREAM,a))
    def side(s,c,u):
        if u<=0: return
        c.drawRect(skia.Rect.MakeLTRB(1512,0,1920,1080),P("#15246A")); c.drawRect(skia.Rect.MakeLTRB(1512,0,1517,1080),P("#FFFFFF")); [star(c,1560+64*(i%6),40+62*(i//6)+31*(i%2),7,"#2C43A6") for i in range(102)]
    def pin(s,c,t,v,hide=(),lift={}):
        """the state that Gut has picked carries his little flag"""
        t0=W("o6","Texas",-.05)
        if t<t0 or t>=DEP["TX"][0] or "TX" in hide: return
        k=pop(t,t0,.25,.35); X,Y,z=see(v,490,548-lift.get("TX",0)); z*=.95 if v[2]<2 else .55; c.save(); c.translate(X,Y); c.scale(z*k,z*k); c.drawLine(0,0,0,-58,P("#6B3A1A",1,4)); c.drawCircle(0,-59,4,P(GOLD)); w=3*math.sin(t*5); c.drawPath(skia.Path().moveTo(1,-57).quadTo(24,-60+w,50,-52).lineTo(40,-42+w*.4).lineTo(50,-30).quadTo(24,-38+w,1,-34).close(),P("#FF7A2E")); text(c,"GUT",22,-39,13,"#FFFFFF",1,900); c.restore()
    def menu(s,c,t,n,x=48,y=880):
        """the names of the states that are eaten now"""
        z=sorted(OUT[n-1],key=lambda q:DEP[q][0]); z=[q for q in z if t>=DEP[q][0]]
        for i,q in enumerate(z): a,b=divmod(i,3); k=pop(t,DEP[q][0]+.05,.2,.25); X=x+a*212; Y=y+b*58; c.save(); c.translate(X,Y); c.scale(k,k); f=fit(NM17[q].upper(),25,900,172); rr(c,0,-22,205,46,16,K4[G17[q]["col"]],.95); text(c,NM17[q].upper(),103,f*.36,f,"#FFFFFF",1,900); c.restore()
    def call(s,c,t,a,b,n,**bk):
        """Bob calls out rule n"""
        s.stage(c,t,crew=True,count=False,bk=dict(dict(look=(.5,-.3),brow=.7),**bk)); k=RKEY[n]; (l1,w1),(l2,w2)=CARD[n]; e=b-.02; big(c,f"RULE {n}",1230,118,142,t,W(k,"Rule",-.05),e,GOLD,900,.20,out=20); u=pop(t,W(k,"Rule",-.05)+.1,.25,.3)*min(1.,max(0.,(e-t)/.12)); u>0 and badge(c,n,1230-tw(f"RULE {n}",142,900)/2-96,118,66*u,1.,t); big(c,l1,1230,262,fit(l1,104,900,1180),t,W(k,w1,-.05),e,"#FFFFFF",900,.18,out=17); l2 and big(c,l2,1230,384,fit(l2,104,900,1180),t,W(k,w2,-.05),e,"#FFFFFF",900,.18,out=17)
    # --- the first seconds ---------------------------------------------------------------------------------------------------
    def florida(s,c,t,v,e0,e1,s0,s1):
        """Florida flies into the mouth (e0…e1) and is spat out again (s0…s1)"""
        X,Y,z=see(v,*ctr("FL")); mx,my=s.mouth(t); R=s.bobat(t)[2]; tl=math.sin(v[3]*DEG)
        if t<e0: s.cookie(c,"FL",v,0.,None,tl)
        elif t<e1: s.fly(c,"FL",(t-e0)/(e1-e0),(X,Y,z),(mx,my),R)
        elif s0<=t<s1:
            u=(t-s0)/(s1-s0); q=u; x=mx+(X-mx)*q; y=my+(Y-my)*q-430*4*q*(1-q)*.55; s.sprite(c,"FL",x,y,z*(.25+.75*min(1.,q*1.6))*(1+.35*math.sin(q*PI)),900*(1-q))
        elif t>=s1: sq=max(0.,1-(t-s1)/.25); s.cookie(c,"FL",v,9*abs(math.sin((t-s1)*13))*sq,("#FFFFFF",.10*sq) if sq else None,tl)
        if e1<=t<e1+.75: s.crumbs(c,"FL",t-e1,mx,my,R,30)
        if s0<=t<s0+.7:      # drops
            rg=np.random.default_rng(3); u=t-s0
            for i in range(22): w,sp=rg.uniform(.2,2.4),rg.uniform(300,900); x,y=mx+sp*math.cos(w)*u,my+sp*.45*math.sin(w)*u+900*u*u*.5; c.drawCircle(x,y,rg.uniform(3,8),P("#BFE8FF",.8*(1-u/.7)))
    def do_hook(s,c,t,a,b):
        v=s.cam(t); e0,e1=-.10,.62; s0=W("o3","Florida",-.02); s1=s0+.62; g=1.15*ease((t+.25)/.3)*(1-ease((t-e1)/.12)) if t<1. else 1.1*math.sin(min(1.,max(0.,(t-s0+.16)/.34))*PI) if s0-.16<=t<s0+.18 else 0.
        gh=lambda c: (c.drawPath(pa("FL"),P("#E3DBC9",.75)),c.drawPath(pa("FL"),P("#CDBFA6",1,1.3))) if e0<=t<s1 else None
        s.table(c,t,v,hide=("FL",),under=gh); ang=AT["o3"]<=t<AT["o4"]+.2; fin=t>=AT["o4"]; x,y,R=s.bobat(t); bob(c,x,y+5*math.sin(t*1.7)+(8*math.sin(t*40) if s0-.16<=t<s0+.1 else 0),R,t,look=(.2,-.5) if not ang else (.9,-.3),say=max(lips(t,"B"),.34*abs(math.sin((t-e1)*17))*(1-(t-e1)/.9) if e1<=t<e1+.9 else 0.),gulp=max(0.,g),brow=.7 if not ang and not fin else -.9,smile=1. if not ang and not fin else -.5,lid=.42 if fin else .08,big=1.12 if t<1 else 1.,blink=0. if t<1 else None); s.florida(c,t,v,e0,e1,s0,s1)
        s.crew(c,t,dict(shock=1. if t<AT["o2"] or abs(t-s1)<.5 else 0.,arms=1. if t<AT["o2"]+.3 else .2,mood=-1. if t<AT["o3"] else .8,brow=.9 if t<AT["o3"] else 0.,look=(-.8,.5)),dict(shock=.7 if t<AT["o2"] else 0.,mood=-.4 if t<AT["o4"] else .8,point=1. if AT["o3"]<=t<AT["o4"] else 0.),keys=("o1",)); e=AT["o2"]-.05; w1,w2=tw("BOB IS EATING",96,900),tw("AMERICA!",112,900); x0=960-(w1+w2+36)/2; big(c,"BOB IS EATING",x0+w1/2,474,96,t,.12,e,"#FFFFFF",900,.16,out=19); big(c,"AMERICA!",x0+w1+36+w2/2,474,112,t,W("o1","America",-.05),e,GOLD,900,.16,out=19)
        u0=W("o2","The United",-.05); u1=W("o3","And put",-.05)
        if u0<=t<u1:
            no=t>=W("o3","States",-.05); big(c,"THE UNITED",960,566,78,t,u0,u1,"#FFFFFF",900,.18,out=15); big(c,"OF AMERICA",960,812,78,t,W("o2","of Amer",-.05),u1,"#FFFFFF",900,.18,out=15)
            if not no: big(c,"PLATES",960,690,158,t,W("o2","Plates",-.05),u1,GOLD,900,.18,out=22)
            else: big(c,"STATES",960,690,158,t,W("o3","States",-.05),u1,"#FF6B7C",900,.16,-4,out=22)
    def do_rule(s,c,t,a,b):
        v=s.cam(t); s.table(c,t,v); s.bobx(c,t,look=(0,-.2) if t<W("o5","If a") else (.1,-.7),brow=.6,lid=.12,gulp=.35*abs(math.sin(t*6)) if W("o5","it gets",-.1)<=t<E_("o5","eaten") else 0.); s.crew(c,t); x=960
        for tx,w,X,Y,col,sz in(("50 STATES","Fifty",370,210,"#FFFFFF",112),("9 RULES","Nine",1545,210,"#FFFFFF",112)): big(c,tx,X,Y,fit(tx,sz,900,640),t,W("o5",w,-.05),b,col,900,.2,out=18)
        for i in range(9):
            k=pop(t,W("o5","Nine",.05)+.07*i,.22,.35)*min(1.,max(0.,(b-t)/.14)); hop=max(0.,math.sin((t-W("o5","If a")-.10*i)*7))*(1 if W("o5","If a")+.1*i<=t<W("o5","If a")+.1*i+.45 else 0); k>0 and badge(c,i+1,960+(i-4)*142,566-22*hop,58*k*(1+.10*hop),1.,t)
        big(c,"ONLY 1 SURVIVES!",900,770,128,t,W("o5","only one",-.05),b,GOLD,900,.2,-2,out=22); q=pop(t,W("o5","only one",-.05)+.15,.25,.3)*min(1.,max(0.,(b-t)/.14)); q>0 and crown(c,900,684,150*q,1.,-6)
    def do_wall(s,c,t,a,b):
        u=t-W("o6","Pick",-.1); L={q:(13*max(0.,math.sin(t*6-pole(q)[0]*.0105-pole(q)[1]*.004))**3 if u>0 else 0.) for q in G17}; tx=W("o6","Texas",-.05)
        if t>=tx: L["TX"]=9+4*math.sin(t*5)
        s.stage(c,t,lift=L,count=False,gk_=dict(arms=1. if t>=tx else .5,jump=.10*abs(math.sin(t*8)) if t>=tx else 0.)); k=pop(t,W("o6","Pick",-.08),.24,.25); c.save(); c.translate(752,72); c.scale(k,k); rr(c,-500,-52,1000,104,52,"#02040F",.4); rr(c,-500,-56,1000,104,52,GOLD,1); text(c,"PICK YOUR STATE, SAY IT OUT LOUD!",0,16,48,INK,1,900); c.restore()
    # --- rule 1: no neighbors --------------------------------------------------------------------------------------------------
    def do_r1(s,c,t,a,b): s.call(c,t,a,b,1)
    do_r2=lambda s,c,t,a,b: s.call(c,t,a,b,2)
    do_r3=lambda s,c,t,a,b: s.call(c,t,a,b,3)
    def links(s,c,u,only=None,hot=None):
        """a line from every state to every neighbor; u 0…1: how many are drawn"""
        L=s.places("links",lambda: sorted({tuple(sorted((q,n))) for q in G17 for n in G17[q]["nb"]},key=lambda p:pole(p[0])[0]))
        for i,(p,q) in enumerate(L):
            if only and not(p in only or q in only): continue
            k=ease((u*(len(L)+14)-i)/14)
            if k<=0: continue
            x0,y0=pole(p); x1,y1=pole(q); x1,y1=x0+(x1-x0)*k,y0+(y1-y0)*k; c.drawLine(x0,y0,x1,y1,P("#1A1030",.55,5.6)); c.drawLine(x0,y0,x1,y1,P(hot or "#FFFFFF",1,3.2)); [c.drawCircle(x,y,4.2,P("#1A1030",.55)) or c.drawCircle(x,y,3.2,P(hot or "#FFFFFF")) for x,y in((x0,y0),(x1,y1))]
    def do_alone(s,c,t,a,b):
        u=min(1.,(t-a-.35)/1.5); red=t>=AT["a2"]+.9
        def ov(c):
            s.links(c,u)
            for q,w in(("AK","Alaska"),("HI","Hawaii")):
                t0=W("a2",w,-.05); x,y=ctr(q)
                if t>=t0: k=pop(t,t0,.25,.3); ringmark(c,x,y,(112 if q=="AK" else 66)*k*(.62 if q=="AK" else 1),t,RED,1.,5.); labf(c,NM17[q].upper(),x,y-(84 if q=="AK" else 82),26,"#FFFFFF",k)
            k=pop(t,W("a2","No other",-.05),.2,.3); k>0 and labf(c,"0 NEIGHBORS",150,630,30,"#FF8FA0",k)
        s.stage(c,t,1,a+.1,over=ov,lift={"AK":6*abs(math.sin(t*6)) if t>=AT["a3"] else 0.},gk_=dict(shock=.7 if t>=AT["a3"] else 0.))
    def do_bigak(s,c,t,a,b):
        v=s.cam(t); g=ease((t-a-.05)/.9); e0,d=DEP["AK"]; X0,Y0,z=see(v,*ctr("AK")); k=z*(1+1.857*g); X=X0+(752-X0)*g; Y=Y0+(560-Y0)*g-60*math.sin(g*PI); s.stage(c,t,1,a-9,hide=("AK",),gk_=dict(shock=1. if t<a+1.2 else 0.,look=(-.8,.6)),bk=dict(brow=1.,big=1.12) if t>=AT["a4"]-.2 and t<e0 else {})
        gh=min(1.,g*3)
        if t<e0:
            s.sprite(c,"AK",X,Y,k); q=pop(t,a+.95,.22,.25)*min(1.,max(0.,(e0-t)/.12)); q>0 and labf(c,"ALASKA, AT ITS REAL SIZE",752,232,56,"#FFFFFF",q); t1=W("a3b","Texas",-.05); q=min(1.,max(0.,(e0-t)/.12))
            if t>=t1-.05:
                w=1180; x0=752-w/2; f=w/665384.; c.save(); al_=q; rr(c,x0-36,838,w+72,196,30,"#0A1236",.93*al_); rr(c,x0-36,838,w+72,196,30,"#FFFFFF",.5*al_,3); rr(c,x0,858,w,70,14,K4[G17["AK"]["col"]],al_); text(c,"ALASKA  665,384 SQ MI",752,908,42,"#FFFFFF",al_,900); x=x0
                for n_,ar,wd in(("TX",268596,"Texas"),("CA",163695,"California"),("MT",147040,"Montana")):
                    W0=W("a3b",wd,-.05); kk=ease((t-W0)/.25)
                    if kk>0: rr(c,x,942,ar*f*kk-4,70,14,K4[(G17[n_]["col"]+(1 if n_=="TX" else 0))%4] if n_=="TX" else K4[G17[n_]["col"]],al_); kk>.8 and text(c,NM17[n_].upper(),x+ar*f/2,991,fit(NM17[n_].upper(),38,900,ar*f-24),"#FFFFFF",al_,900)
                    x+=ar*f
                c.restore()
        elif t<e0+d: s.eatbig(c,t,"AK",(X,Y),k)
    def eatbig(s,c,t,q,p0,k0,rot=0.,big=False):
        """a large cookie in several bites: it moves to the mouth, and every time the teeth close a part is missing"""
        a,d=DEP[q]; n=BITES[q]; mx,my=s.mouth(t); R=s.bobat(t)[2]; w,h=dim(q); u=min(.9999,(t-a)/d); i=min(n-1,int(u*n)); f=u*n-i; part=(i+(1 if f>.80 else 0))/n; k1=min(k0,3.1*R/max(w*.9,h)); g=ease(u*n/.72); k=k0+(k1-k0)*g; x=mx-(w/2-(i+.55)/n*w)*k-26*math.sin(min(1.,f/.8)*PI); x0=p0[0]+(x-p0[0])*g; y0=p0[1]+(my-p0[1])*g; s.sprite(c,q,x0,y0,k,rot+3*math.sin(t*9),big=big,clip=s.bite(q,part) if part>0 else None)
        for a_,q_,p in s.bites(t):
            if q_==q and 0<=t-a_<.75: s.crumbs(c,q,t-a_,mx,my,R,30)
    def do_maine(s,c,t,a,b):
        def ov(c):
            u=ease((t-W("a5","New Hamp",-.1))/.35); u>0 and s.links(c,1.5 if u>=1 else u,None,None) if False else None
            if u>0: x0,y0=pole("ME"); x1,y1=pole("NH"); x1,y1=x0+(x1-x0)*u,y0+(y1-y0)*u; c.drawLine(x0,y0,x1,y1,P("#1A1030",.5,4.2)); c.drawLine(x0,y0,x1,y1,P(GOLD,1,2.6)); c.drawCircle(x0,y0,3.4,P(GOLD)); c.drawCircle(x1,y1,3.4,P(GOLD))
        v=s.stage(c,t,1,a-9,over=ov,tags=False,menu=1); z=v[2]; f=ease((z-1.4)/2.6)
        if f>.4:
            x,y,_=see(v,934,52); labf(c,"MAINE",x-150,y-10 if y>210 else 210,64,"#FFFFFF",pop(t,AT["a5"]-.02,.2,.3)); x,y,_=see(v,886,128); labf(c,"NEW HAMPSHIRE",x-330,y+10,50,GOLD,pop(t,W("a5","New Hamp",-.05),.2,.3)); k=pop(t,W("a5","But one",-.05),.22,.35); k>0 and (labf(c,"1 NEIGHBOR = SAFE!",752,985,78,GREEN,k))
    # --- rule 2: cows -------------------------------------------------------------------------------------------------------------
    def herd(s,c,t,q,t1,t2,n1,n2,l1,l2,safe):
        v=s.stage(c,t,2,st("cows")[0]+.1,tags=False,only=[q],gk_=dict(arms=.8 if t<t2 else 0.),menu=0); u=min(1.,(t-t1)/.2)
        for i in range(n1[0]):
            k=pop(t,t1+.055*i,.22,.35); x=810+(i%6)*118 if n1[0]>6 else 872+i*166; y=330+(i//6)*112 if n1[0]>6 else 520; h=92 if n1[0]>6 else 130
            if k>0: c.save(); c.translate(x,y); c.scale(k,k); cut=n1[1] if i==n1[0]-1 else 1.; cut<1 and c.saveLayerAlpha(None,90); cow(c,0,0,h,t,1.,1,0.,i*1.3); cut<1 and c.restore(); cut<1 and (c.save(),c.clipRect(skia.Rect.MakeXYWH(-.60*h,-1.1*h,1.45*h*cut,1.2*h)),cow(c,0,0,h,t,1.,1,0.,i*1.3),c.restore()); c.restore()
        big(c,l1,1105,520 if n1[0]>6 else 612,fit(l1,58,900,720),t,t1,1e9,"#FFFFFF",900,.2,out=13)
        for i in range(n2):
            k=pop(t,t2+.022*i,.2,.3); x=795+(i%11)*64 if n2>5 else 1110; y=676+(i//11)*92 if n2>5 else 860; h=78 if n2>5 else 168
            if k>0: c.save(); c.translate(x,y); c.scale(k,k); folk(c,0,0,h,i,t); c.restore()
        big(c,l2,1105,930,fit(l2,58,900,720),t,t2,1e9,"#FFFFFF",900,.2,out=13); return v
    def do_cows(s,c,t,a,b):
        s.herd(c,t,"TX",W("b2","Twelve",-.05),W("b3","almost",-.05),(12,1.),32,"12 MILLION COWS","32 MILLION PEOPLE",1); k=pop(t,W("b3","Texas is",-.05),.22,.35)
        if k>0: c.save(); c.translate(395,900); c.rotate(-6); c.scale(k,k); rr(c,-170,-58,340,116,26,GREEN); rr(c,-170,-58,340,116,26,"#FFFFFF",1,7); text(c,"SAFE!",0,30,88,"#FFFFFF",1,900); c.restore()
    def do_dakota(s,c,t,a,b):
        m=W("b5","Nine",-.05)
        if t<m: s.herd(c,t,"SD",W("b4","almost four",-.05),W("b4","every person",-.05),(4,.8),1,"3.8 COWS","FOR EVERY PERSON",0); return
        v=s.cam(t); L={q:(9+3*math.sin(t*9+i))*ease((t-m-.25-.05*i)/.25) for i,q in enumerate(OUT[1])}; s.stage(c,t,2,a-9,lift=L,tags=v[2]<1.6,bk=dict(brow=1.)); s.herd9(c,t,v,m+.35,L)
    def herd9(s,c,t,v,t0,L):
        for i,q in enumerate(OUT[1]):
            k=pop(t,t0+.05*i,.2,.4)
            if k>0 and t<DEP[q][0]: x,y,z=see(v,pole(q)[0],pole(q)[1]-.5*L.get(q,0)); cow(c,x,y+38*z/1.34,102*k*z/1.34,t,1.,1 if i%2 else -1,abs(math.sin(t*7+i)) if W("b5","Moove",-.05)<=t<Z_("b5") else 0.,i)
    def do_eat2(s,c,t,a,b):
        L={q:9+3*math.sin(t*9+i) for i,q in enumerate(OUT[1])}; s.stage(c,t,2,a-9,lift=L,menu=2,gk_=dict(shock=.8 if t>=AT["b6"]-.1 else 0.,look=(-.9,.5))); s.herd9(c,t,s.cam(t),a-9,L); k=pop(t,W("b6","hole",-.1),.3,.3)
        if k>0: x,y,z=see(TOPV,400,196); ringmark(c,x,y,232*k,t,GOLD,1.,8.)
        k=pop(t,W("b7","donut",-.1),.25,.4); k>0 and donut(c,see(TOPV,400,196)[0],see(TOPV,400,196)[1],205*k)
    # --- rule 3: one lake -----------------------------------------------------------------------------------------------------------
    def do_lake(s,c,t,a,b):
        v=s.cam(t); m=ease((t-W("c2","Let's",-.1))/.7); t3=W("c3","Rhode",-.05); t4=W("c4","West",-.05); t5=W("c5","South",-.05); g=5.0; sx,sy=(618.8-v[0])*v[2]+v[4],(94.-v[1])*v[2]+v[5]; X=sx+(400-sx)*m; Y=sy+(560-sy)*m; k=v[2]*(1+(g/v[2]-1)*m); n=min(20,int(max(0.,t-t3-.15)/.075)) if t>=t3 else 0
        s.stage(c,t,3,a+.1,tags=m<.2,only=None if m<.02 else [], crew=True,ghosts=m<.02)
        if m>=.02: s.board(c,min(1.,m*1.6))
        if t>=AT["c2"]-.1:
            wb=1+.03*math.sin(t*7)*(1-m); c.save(); c.translate(X,Y); c.scale(k*wb,k/wb); c.translate(-618.8,-94.); lake17(c,1.,n/20.5 if t<t4-.05 else 0.,K4[G17["RI"]["col"]]); c.restore(); labf(c,"LAKE SUPERIOR",X,Y-(66 if m<.3 else 205),48 if m<.3 else 62,"#BFE8FF",pop(t,W("c2","Lake",-.05),.2,.3))
        q=min(1.,max(0.,(m-.6)/.4)); q>0 and labf(c,"31,700 SQ MI",400,780,60,"#FFFFFF",q)
        if t3-.1<=t<t4-.05:
            for i in range(20):
                t0=t3+.15+.075*i; u=(t-t0+.35)/.35
                if 0<u<1: s.sprite(c,"RI",1120-(1120-170-22*i)*u,520-240*math.sin(u*PI)+40*u,5.0,u*220)
            s.sprite(c,"RI",1120,530,11.5*pop(t,t3,.22,.3)); labf(c,"RHODE ISLAND",1120,742,56,"#FFFFFF",pop(t,t3,.2,.3)); labf(c,f"×{n}",1120,876,150,GOLD,1+.12*(1-min(1.,((t-t3-.15)%.075)/.075)) if n<20 and n>0 else 1.) if n else None
        for q_,tA,tB,ar in(("WV",t4,t5-.03,"24,230 SQ MI"),("SC",t5,1e9,"32,020 SQ MI")):
            if tA<=t<tB: k=pop(t,tA,.24,.3); s.sprite(c,q_,1090,560,5.0*k); labf(c,NM17[q_].upper(),1090,322 if q_=="WV" else 350,62,"#FFFFFF",k); labf(c,ar,1090,780,60,"#FFFFFF",k); sign17(c,756,560,44*k,1 if q_=="WV" else -1,RED if q_=="WV" else GREEN)
        k=pop(t,W("c5","by just",-.05),.22,.35); k>0 and labf(c,"SAFE, BY 1 %!",1090,905,84,GREEN,k); k=pop(t,AT["c5"]-.02,.2,.3)
    def do_eat3(s,c,t,a,b): s.stage(c,t,3,a-9,menu=3,lift={q:(8+3*math.sin(t*9+i)) for i,q in enumerate(OUT[2])})
