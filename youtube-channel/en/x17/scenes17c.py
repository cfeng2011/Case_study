"""x17, pictures 3: the last ten, the missing letter, rule 7 (ends with an A), rule 8 (Route 66), rule 9 (the ocean of milk), Colorado against Utah, all orders of the rules, the table, the end"""
from scenes17b import *
from fabric import cardf
TEN=sorted((q for q in G17 if WHEN[q]>6),key=lambda q:NM17[q]); AA=sorted(RU.SETS["aaah"],key=lambda q:NM17[q]); R66=np.array(O17["r66"]); _r=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(R66,axis=0).T))]); _r/=_r[-1]; FOURC=(264.64,327.96); NOTCH=[(247.17,209.57),(280.1,215.24),(277.1,237.16),(243.54,232.23)]
def road(p): return float(np.interp(p,_r,R66[:,0])),float(np.interp(p,_r,R66[:,1]))
def roadpath(p0,p1,n=90): z=skia.Path(); [(z.lineTo if i else z.moveTo)(*road(p0+(p1-p0)*i/n)) for i in range(n+1)]; return z
def car(c,x,y,h,t,sg=-1,say=0.):
    """a red convertible with Gut at the wheel, wheels at y; drives to the left when sg=-1"""
    c.save(); c.translate(x,y-abs(math.sin(t*22))*.02*h); c.scale(h*-sg,h); gut(c,-.18,-.30,.78,t,say=say,mood=1.,arms=.9); z=skia.Path().moveTo(-1.05,-.16).lineTo(-1.08,-.46).quadTo(-.70,-.56,-.52,-.50).lineTo(.34,-.50).quadTo(.98,-.48,1.06,-.28).lineTo(1.04,-.14).close(); c.drawPath(z,P("#E8303F")); c.drawPath(z,P("#7A0E1C",.8,.03)); c.drawLine(-1.0,-.28,1.02,-.28,P("#FFFFFF",1,.05)); c.drawLine(.34,-.50,.20,-.86,P("#BFE8FF",.9,.05)); c.drawCircle(.98,-.34,.06,P("#FFE58A"))
    for X in(-.62,.62): c.drawCircle(X,-.14,.19,P("#15101A")); c.drawCircle(X,-.14,.10,P("#E9E2D2")); [c.drawLine(X,-.14,X+.09*math.cos(t*20+k*2.09),-.14+.09*math.sin(t*20+k*2.09),P("#8A7F6C",1,.025)) for k in range(3)]
    c.restore()
class SceneC(SceneB):
    def setup(s):
        super().setup(); a=EAT["ocean"][0]
        for i,q in enumerate(("OR","WA","ME")): DEP[q]=(a+.92*i,1.55); ARR[q]=a+.92*i+1.55
        s.lay.pop("bt",None); rg=np.random.default_rng(4); s.games=[[RU.ORDER[i] for i in rg.permutation(9)] for _ in range(240)]; s.masks=[]
        for g in s.games:
            left=set(G17); o=[set(left)]
            for r in g: left=left-set(RU.SETS[r]); o.append(set(left))
            s.masks.append(o)
    def cams2(s):
        super().cams2(); d=st("duel")[0]; K=[(d-.20,(300.,284.,3.15,0.,752.,640.),.7),(st("bite")[0]+.9,(252.,232.,6.4,0.,720.,600.),.7),(st("eat10")[0]-.10,(330.,290.,2.1,0.,620.,600.),.45),(st("win")[0]-.05,(226.,268.,4.6,0.,752.,620.),.6),(st("again")[0]-.3,TOPV,.5)]; s.CAM=sorted(s.CAM+K,key=lambda k:k[0])
    def bobat(s,t):
        x,y,R=super().bobat(t); e=ARR["TX"]; u=ease((t-e+.3)/.4)*(1-ease((t-st("r9")[0]+.3)/.6)); return x,y+12*u,R*(1+.20*u)
    # --- ten are left --------------------------------------------------------------------------------------------------------------
    def do_ten(s,c,t,a,b):
        u=ease((t-a-.05)/.7)*(1-ease((t-(b-.60))/.5)); s.stage(c,t,only=[] if u>0 else None,pin=u<=0,count=u<.05,tags=False,gk_=dict(arms=1.,jump=.12*abs(math.sin(t*8))) if t>=AT["h2"]-.1 else {},bk=dict(look=(-.8,.0),brow=.9)); q0,q1=ask("ten"); v=s.cam(t)
        if u<=0: return
        for i,q in enumerate(TEN):
            w,h=dim(q); k1=min(226/w,196/h); x1,y1=190+281*(i%5),392+392*(i//5); x0,y0,z=see(v,*ctr(q)); w_=i*.35; hop=(10*max(0.,math.sin(t*5-w_))**4) if q0-.2<t<q1 else 0; x,y,k=x0+(x1-x0)*u,y0+(y1-y0)*u-120*math.sin(u*PI)-hop,z+(k1-z)*u; s.sprite(c,q,x,y,k); g=max(0.,(u-.7)/.3); f=fit(NM17[q].upper(),36,900,250); labf(c,NM17[q].upper(),x1,y1+146,f,"#FFFFFF",g)
            if q=="TX" and g>.9: c.save(); c.translate(x1+78,y1+70); c.scale(1.5,1.5); c.drawLine(0,0,0,-58,P("#6B3A1A",1,4)); w2=3*math.sin(t*5); c.drawPath(skia.Path().moveTo(1,-57).quadTo(24,-60+w2,50,-52).lineTo(40,-42).lineTo(50,-30).quadTo(24,-38+w2,1,-34).close(),P("#FF7A2E")); text(c,"GUT",22,-39,13,"#FFFFFF",1,900); c.restore()
        k=pop(t,a+.1,.24,.25)*min(1.,max(0.,(b-.5-t)/.15)); labf(c,"ONLY 10 LEFT: WHICH ONE SURVIVES?",752,76,66,GOLD,k); ring(c,t,q0,q1,752,634,46)
    # --- the letter that is missing ---------------------------------------------------------------------------------------------------
    def quizq(s,c,t,a,b): s.quiz(c,t,a,b,"p1",[("WHICH LETTER IS IN","One letter"),("NO STATE'S NAME?","is in no")],("J","Q","Z"),("A: J","B: Q","Or C"),1,"letter","p2",None,(70,130,1310,920))
    def do_quiz2(s,c,t,a,b): s.stage(c,t); k=pop(t,AT["p1"]-.05,.24,.25); labf(c,"QUIZ TIME!",752,76,84,GOLD,k); s.quizq(c,t,a,b)
    def do_noq(s,c,t,a,b):
        m=W("p2","with",-.1); q=AT["p3"]-.05; s.stage(c,t,gk_=dict(arms=.9,shock=.3) if q<=t<AT["p4"] else dict(mood=-.3) if t>=AT["p4"] else {},bk=dict(brow=1.,look=(-.8,-.1),lid=.0) if t>=AT["p5"]-.1 else {})
        if t<m: s.quizq(c,t,a-60,b+9); return
        s.board(c,min(1.,(t-m)/.15)); N=s.places("abc",lambda: {l:[x for x in ALL if l in NM17[x].upper()] for l in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"})
        if t<AT["p4"]-.05:
            for i,l in enumerate(N):
                k=pop(t,m+.015*i,.2,.25); x,y=150+133*(i%10) if i<20 else 150+133*(i%10)+266,330+215*(i//10); n=len(N[l]); qq=l=="Q"
                if k<=0: continue
                c.save(); c.translate(x,y); z=k*(1+.10*qq*math.sin(t*9)); c.scale(z,z); rr(c,-58,-78,116,166,22,"#E8414F" if qq else "#1FA870" if n>1 else "#3A57C9"); text(c,l,0,10,80,"#FFFFFF",1,900); text(c,f"{n}",0,66,34,"#FFFFFF",.95,900); c.restore()
            k=pop(t,m+.3,.2,.25); labf(c,"STATE NAMES WITH THIS LETTER",752,222,44,"#FFFFFF",k); f=q<=t; f and labf(c,"Q = 0",1290,760,86,"#FF8FA0",pop(t,q,.2,.3))
        else:
            k=pop(t,AT["p4"]-.05,.25,.3); c.save(); c.translate(752,560); c.scale(k,k); cardf(c,"ca",0,0,640,1.,-3); c.restore(); labf(c,"QUEBEC",752,250,110,GOLD,k); labf(c,"IS IN CANADA!",752,905,92,"#FFFFFF",pop(t,W("p4","Canada",-.1),.22,.3))
    # --- rule 7: names with an A at the end -----------------------------------------------------------------------------------------------
    def do_r7(s,c,t,a,b):
        o=AT["i2"]-.06<=t<Z_("i2")+.10; s.call(c,t,a,b,7,gulp=1.15*ease((t-AT["i2"]+.06)/.12)*(1-ease((t-Z_("i2"))/.10)) if o else 0.,say=0. if o else lips(t,"B"))
    def aword(s,c,nm,x,y,sz,t,t0,col="#FFFFFF"):
        """a name whose last A is golden"""
        k=pop(t,t0,.2,.25)
        if k<=0: return
        nm=nm.upper(); w=tw(nm,sz,900); w1=tw(nm[:-1],sz,900); c.save(); c.translate(x,y); c.scale(k,k); text(c,nm[:-1],-w/2,sz*.36,sz,col,1,900,"l",out=max(6,sz*.14)); g=1+.22*max(0.,math.sin((t-t0)*9))*(t-t0<1.4); c.translate(-w/2+w1+(w-w1)/2,0); c.scale(g,g); text(c,"A",0,sz*.36,sz,GOLD,1,900,out=max(6,sz*.14)); c.restore()
    def do_aah(s,c,t,a,b):
        T=[("AZ",W("i4","Arizona",-.05)),("NV",W("i4","Nevada",-.05)),("CA",W("i4","California",-.05))]; m=W("i5","Twenty",-.05); L={q:(9+3*math.sin(t*9+i))*ease((t-t0+.1)/.2) for i,(q,t0) in enumerate(T)}; s.stage(c,t,7,a+.1,lift=L,menu=0)
        if t<T[0][1]: [s.aword(c,x,752,y,92,t,W("i3",w,-.05)) for x,y,w in(("ARIZONA",930,"ends with"),)]
        elif t<m:
            q,t0=[x for x in T if t>=x[1]][-1]; s.aword(c,NM17[q],752,940,150,t,t0)
        else:
            s.board(c,min(1.,(t-m)/.15)); labf(c,"21 STATES END WITH AN A",752,238,64,"#FFFFFF",pop(t,m,.2,.25)); e=W("i5","That's",-.05); mx,my=s.mouth(t)
            for i,q in enumerate(AA):
                x,y=285+467*(i//7),340+96*(i%7); s.aword(c,NM17[q],x,y,44 if len(NM17[q])<14 else 38,t,m+.1+.03*i); u=(t-e-.045*i)/.55
                if 0<u<1: g=u**1.5; X=x+150; text(c,"A",X+(mx-X)*g,y+(my-y)*g-90*math.sin(u*PI),80*(1-.6*g),GOLD,1,900,out=9)
    def gulp(s,t):
        g=super().gulp(t); e=W("i5","That's",-.05); return max(g,1.1*ease((t-e-.1)/.2)*(1-ease((t-e-1.55)/.15))) if e<t<e+1.8 else g
    # --- rule 8: Route 66 --------------------------------------------------------------------------------------------------------------------
    def do_r8(s,c,t,a,b): s.call(c,t,a,b,8)
    def rp(s,t): a,b=W("j2","It goes",-.1),E_("j2","states",.05); return min(1.,max(0.,(t-a)/(b-a)))
    def roadov(s,c,t,p):
        if p<=0: return
        z=roadpath(0,p); c.save(); c.translate(1,1.6); c.drawPath(z,P("#1A1030",.35,11)); c.restore(); c.drawPath(z,P("#FFFFFF",1,11.4)); c.drawPath(z,P("#3A3F55",1,9.6)); q=P("#FFD23D",1,1.5); q.setPathEffect(skia.DashPathEffect.Make([6,5],0)); c.drawPath(z,q)
    def do_road(s,c,t,a,b):
        p=s.rp(t); L={}; n,x=W("j3","New Mexico",-.05),W("j3","and",-.05); t>=n and L.update(NM=9+4*math.sin(t*8)); t>=x and L.update(TX=10+5*math.sin(t*9))
        def ov(c):
            for i,q in enumerate(("IL","MO","KS","OK","TX","NM","AZ","CA")):
                k=ease((p-(0,.17,.33,.36,.52,.60,.75,.91)[i])/.06); k>0 and c.drawPath(pa(q),P(GOLD,.9*k,4.))
            s.roadov(c,t,p)
        v=s.stage(c,t,8,a+.1,over=ov,lift=L,gk_=dict(shock=1.,mood=-1.,arms=1.) if t>=x else {},bk=dict(brow=1.,look=(-.9,-.3)) if t>=n else {}); k=pop(t,W("j2","one hundred",-.05),.25,.35)*(t<W("j2","It goes",-.1)); u=pop(t,AT["j2"]-.05,.25,.3)*min(1.,max(0.,(W("j2","It goes",-.05)-t)/.12)); u>0 and shield66(c,752,500,430*u,1.); k>0 and labf(c,"100 YEARS!",752,820,130,GOLD,k)
        if p>0:
            for nm,pp,dx,dy in(("CHICAGO",0.,0,-52),("LOS ANGELES",.99,120,64)): x0,y0,_=see(v,*road(pp)); labf(c,nm,x0+dx,y0+dy,38,"#FFFFFF",pop(t,W("j2","Chicago" if pp==0 else "Los",-.05),.2,.3))
            if p<1: x0,y0,_=see(v,*road(p)); car(c,x0,y0+6,92,t,-1)
            k=pop(t,W("j2","eight",-.05),.2,.3)*(t<AT["j3"]+.4); k>0 and labf(c,"8 STATES",300,960,84,GOLD,k)
    def do_eat8(s,c,t,a,b):
        e,d=DEP["TX"]; s.stage(c,t,8,a-9,over=lambda c: s.roadov(c,t,1.),lift={"TX":8+3*math.sin(t*9),"NM":8},gk_=dict(mood=-1.,shock=.8*(t<e+d),brow=.9),bk=dict(lid=.35,brow=-.3,smile=1.2,look=(-.3,.2)) if t>=AT["j5"]-.1 else {}); v=s.cam(t)
        if e<=t<e+d: X,Y,z=see(v,*ctr("TX")); s.eatbig(c,t,"TX",(X,Y),z)
        k=pop(t,W("j5","Everything",-.05),.22,.3); k>0 and (labf(c,"EVERYTHING IS BIGGER",752,905,80,"#FFFFFF",k),labf(c,"IN TEXAS",752,1000,80,GOLD,pop(t,W("j5","in Texas",-.05),.2,.3)))
    # --- rule 9: the ocean is milk ---------------------------------------------------------------------------------------------------------------
    def do_r9(s,c,t,a,b): s.call(c,t,a,b,9)
    GLASS=(752.,1034.,330.,440.)
    def do_milk(s,c,t,a,b): s.stage(c,t,9,a+.1,lift={q:(8+3*math.sin(t*9+i))*ease((t-W("k2","touches"))/.2) for i,q in enumerate(OUT[8])}); k=pop(t,W("k2","ocean",-.35),.28,.2); x,y,w,h=s.GLASS; k>0 and (c.save(),c.translate(0,(1-k)*560),glass(c,x,y,w,h,.74,t),glass(c,x,y,w,h,.74,t,True),c.restore()); k=pop(t,W("k2","dunked",-.05),.2,.3); k>0 and labf(c,"DUNKED!",752,560,110,"#FFFFFF",k)
    def do_eat9(s,c,t,a,b):
        v=s.stage(c,t,9,a-9,lift={q:8+3*math.sin(t*9+i) for i,q in enumerate(OUT[8])},menu=0); x,y,w,h=s.GLASS; out=ease((t-ARR["ME"]-.1)/.35); mx,my=s.mouth(t); R=s.bobat(t)[2]
        c.save(); c.translate(0,out*620); glass(c,x,y,w,h,.74,t); fr=True
        for q in("OR","WA","ME"):
            e,d=DEP[q]; u=(t-e)/d
            if not 0<=u<1: continue
            X,Y,z=see(v,*ctr(q)); w_,h_=dim(q); k1=min(z*1.15,210/max(w_,h_)); dip=y-h*.52
            if u<.36: g=ease(u/.36); s.sprite(c,q,X+(x-X)*g,Y+(dip-Y)*g-300*math.sin(g*PI),z+(k1-z)*g,360*g*(1 if X<x else -1))
            elif u<.62: s.sprite(c,q,x,dip+26*math.sin((u-.36)/.26*PI),k1,0)
        glass(c,x,y,w,h,.74,t,True); c.restore()
        for q in("OR","WA","ME"):
            e,d=DEP[q]; u=(t-e)/d; tt=t-(e+.36*d)
            if .62<=u<1: w_,h_=dim(q); s.fly(c,q,(u-.62)/.38,(x,y-h*.62,min(1.5,210/max(w_,h_))),(mx,my),R)
            if 0<=tt<.6:
                rg=np.random.default_rng(ord(q[0]))
                for i in range(26): th,sp=rg.uniform(-2.5,-.6),rg.uniform(350,900); c.drawCircle(x+sp*math.cos(th)*tt,y-h*.74+sp*math.sin(th)*tt+1500*tt*tt*.8,rg.uniform(4,13),P("#FFFFFF",1-tt/.6))
        k=pop(t,AT["k3"]-.05,.22,.3); k>0 and labf(c,"ONLY 2 ARE LEFT!",752,930,110,GOLD,k)
    def flying(s,c,t,v=None):
        """the ocean states take the way through the glass: they are drawn by do_eat9"""
        keep={q:DEP[q] for q in OUT[8]}
        for q in keep: DEP[q]=(1e8,1.) if False else DEP[q]
        v=v or s.cam(t); mx,my=s.mouth(t); R=s.bobat(t)[2]
        for q in s.order:
            if q not in DEP or q in BITES or q in keep: continue
            a,d=DEP[q]
            if a<=t<a+d: s.fly(c,q,(t-a)/d,see(v,*ctr(q)),(mx,my),R)
        for a,q,p in s.bites(t):
            if 0<=t-a<.75: s.crumbs(c,q,t-a,mx,my,R,18 if q not in BITES else 30)
    # --- the last two -----------------------------------------------------------------------------------------------------------------------------------
    def do_duel(s,c,t,a,b):
        f=W("l1","They meet",-.1); g=W("l1","four states",-.05)
        def ov(c):
            k=pop(t,f,.25,.35)
            if k>0: x,y=FOURC; ringmark(c,x,y,9*k,t,RED,1.,2.4); c.drawCircle(x,y,3.2*k,P(RED))
            if t>=g:
                k=ease((t-g)/.3)
                for q in("UT","CO","AZ","NM"): x,y=pole(q); q in("AZ","NM") and text(c,q,x,y+14,40,"#B8AB92",k,900)
        v=s.stage(c,t,only=["CO","UT"],over=ov,tags=False); labf(c,"COLORADO",1060,150,92,"#FFFFFF",pop(t,AT["l1"]-.02,.22,.3)); labf(c,"VS",700,150,64,GOLD,pop(t,W("l1","against",-.05),.2,.3)); labf(c,"UTAH",480,150,92,"#FFFFFF",pop(t,W("l1","Utah",-.05),.22,.3)); k=pop(t,f+.1,.2,.3); x,y,_=see(v,*FOURC); k>0 and labf(c,"FOUR CORNERS",x,y+74,52,"#FF8FA0",k)
    def do_norule(s,c,t,a,b):
        s.stage(c,t,only=["CO","UT"],tags=False,lift={"CO":4+4*math.sin(t*6),"UT":4+4*math.sin(t*6+PI)}); q0,q1=ask("last")
        for i in range(9): k=pop(t,a+.03*i,.2,.3); x=752+(i-4)*140; badge(c,i+1,x,80,54*max(.01,k),.55,t) if k>0 else None; z=pop(t,W("l1b","no more",-.05)+.03*i,.2,.3); z>0 and cross(c,x,80,36*z,1.,10.)
        k=pop(t,W("l1b","who",-.05),.22,.3); k>0 and labf(c,"WHO GETS EATEN?",752,1000,92,GOLD,k); k=pop(t,W("l1b","Look",-.05),.2,.3); k>0 and labf(c,"LOOK CLOSELY!",752,200,62,"#FFFFFF",k); ring(c,t,q0,q1,1400,930,54)
    def notch(s): return skia.Path().addPoly([skia.Point(*p) for p in NOTCH],True)
    def do_bite(s,c,t,a,b):
        w=W("l3","Wyoming",-.05); yk=AT["l4"]-.08
        def ov(c):
            k=ease((t-W("l2","bite",-.3))/.25)
            if k>0: q=P(RED,k,1.5); q.setPathEffect(skia.DashPathEffect.Make([3.4,2.6],(t*6)%6)); c.drawPath(s.notch(),P(RED,.14*k)); c.drawPath(s.notch(),q)
        def un(c):
            k=ease((t-w)/.4); k>0 and (c.drawPath(pa("WY"),P("#5B82FF",.60*k)),c.drawPath(pa("WY"),P("#2F4FB0",k,1.6)))
        v=s.stage(c,t,only=["CO","UT"],over=ov,under=un,tags=False,bk=dict(brow=-.9,smile=-.9,look=(-.5,.1),lid=.35) if t>=yk else dict(brow=.2,look=(-.9,-.4),big=1.15) if t<AT["l3"] else {},gk_=dict(shock=.6) if t>=W("l2","bite") else {}); k=pop(t,w,.22,.3); x,y,_=see(v,262.,174.); k>0 and t<yk and (labf(c,"WYOMING",min(1000,x+250),max(190,y-30),86,"#FFFFFF",k),labf(c,"1868",min(1000,x+250),max(190,y-30)+92,86,GOLD,pop(t,W("l3","eighteen",-.05),.2,.3))); k=pop(t,W("l2","Who",-.05),.22,.3)*(t<AT["l3"]-.05); k>0 and labf(c,"WHO TOOK A BITE?",752,120,104,"#FF8FA0",k); k=pop(t,W("l4","Yuck",-.05),.2,.35); k>0 and labf(c,"YUCK! LEFTOVERS!",752,120,112,"#9BE36A",k)
    def do_eat10(s,c,t,a,b):
        e,d=DEP["CO"]; v=s.cam(t); s.stage(c,t,only=["CO","UT"],hide=("CO",),tags=False,count=True)
        if t<e: X,Y,z=see(v,*ctr("CO")); s.sprite(c,"CO",X,Y,z)
        elif t<e+d: X,Y,z=see(v,*ctr("CO")); s.eatbig(c,t,"CO",(X,Y),z)
    def do_win(s,c,t,a,b):
        v=s.cam(t); s.stage(c,t,only=["UT"],hide=("UT",),tags=False,bk=dict(brow=-.2,smile=1.,look=(-.8,-.2)),gk_=dict(cheer=1.,jump=.14*abs(math.sin(t*7))),mk_=dict(cheer=1.,jump=.10*abs(math.sin(t*7+1))))
        for i in range(14): w=i*PI/7+t*.25; z=skia.Path().moveTo(752,600).lineTo(752+1500*math.cos(w),600+1500*math.sin(w)).lineTo(752+1500*math.cos(w+.22),600+1500*math.sin(w+.22)).close(); c.save(); c.clipRect(skia.Rect.MakeLTRB(0,0,1512,1080)); c.drawPath(z,P(GOLD,.16)); c.restore()
        X,Y,z=see(v,*ctr("UT")); hop=18*abs(math.sin((t-a)*6)); k=z*(1+.03*math.sin(t*5)); s.sprite(c,"UT",X,Y-hop,k,big=True); q=pop(t,AT["l5"]-.1,.3,.35); q>0 and crown(c,X-12,Y-hop-62*k+6,230*q,1.,-5); labf(c,"UTAH WINS!",752,958,150,GOLD,pop(t,W("l5","Utah",-.05),.25,.35)); k=pop(t,W("l6","somebody",-.05),.2,.3); k>0 and labf(c,"SAVED BY AN OLD BITE!",752,1040,54,"#FFFFFF",k); c.save(); c.clipRect(skia.Rect.MakeLTRB(0,0,1920,1080)); confetti(c,t,a+.1); c.restore()
    # --- every order ------------------------------------------------------------------------------------------------------------------------------------
    def mini(s,c,x,y,k,left,a=1.,hot=False):
        """the map, small; only what is still there has a color"""
        c.save(); c.translate(x,y); c.scale(k,k); c.translate(-455,-310); z=s.places("rest",lambda: {q:pa(q) for q in G17}); [c.drawPath(z[q],P(K4[G17[q]["col"]] if q in left else "#E3DBC9",a)) for q in G17]; hot and [c.drawPath(z[q],P("#1A1030",a,5)) for q in("CO","UT")]; c.restore()
    def do_again(s,c,t,a,b):
        s.stage(c,t,ghosts=True,only=["UT"],count=False,gk_=dict(mood=-.7,brow=.9,arms=.9) if t<W("q1","Texas",-.1) else dict(cheer=1.)); s.board(c,min(1.,(t-a+.16)/.2)); w=W("q1","change",-.05); rg=np.random.default_rng(6); n=int(max(0.,t-w)/.34); f=ease((max(0.,t-w)%.34)/.26); o0=np.arange(9); o1=o0
        for i in range(n+1): o0=o1; o1=rg.permutation(9)
        if t<w: o0=o1=np.arange(9); f=0.
        for i in range(9): x0,x1=(752+(float(np.flatnonzero(o==i)[0])-4)*148 for o in(o0,o1)); k=pop(t,a+.1+.03*i,.2,.3); k>0 and badge(c,i+1,x0+(x1-x0)*f,500-40*math.sin(f*PI)*(1 if x1>x0 else -1),66*k,1.,t)
        labf(c,"REMATCH!",752,290,130,GOLD,pop(t,W("q1","rematch",-.05),.25,.35)); k=pop(t,W("q1","Texas",-.05),.22,.3)*(t<AT["q2"]); k>0 and (s.sprite(c,"TX",752,790,1.25*k),crown(c,752,690,120*k)); k=pop(t,W("q2","three",-.05),.22,.3); k>0 and labf(c,"362,880 ORDERS",752,780,140,"#FFFFFF",k)
    def do_orders(s,c,t,a,b):
        s.stage(c,t,ghosts=False,only=[],count=False,gk_=dict(mood=-.8,shock=.9) if t>=AT["q3"] else dict(look=(-.9,.4))); s.board(c); fin=AT["q3"]-.05; u=min(1.,(t-a)/(fin-a)); n=int(362880*u**1.6)
        for i in range(12):
            j=i%4; x,y=226+351*j,318+232*(i//4); T=t-a+i*.11; g=int(T/.62); st_=min(9,int((T%.62)/.62*11)); m=s.masks[(g*12+i)%240]; left=m[st_] if t<fin else {"CO","UT"}; s.mini(c,x,y,.318,left,1.,t>=fin)
        labf(c,f"{n:,}",752,976 if t<fin else 976,92,"#FFFFFF" if t<fin else GOLD,1.) if t<W("q3","Every",-.05) else labf(c,"362,880 OF 362,880!",752,976,88,GOLD,pop(t,W("q3","Every",-.05),.22,.3))
    def do_why(s,c,t,a,b):
        s.stage(c,t,ghosts=False,only=[],count=False,gk_=dict(mood=-.2)); s.board(c)
        for j,(q,k0) in enumerate((("TX",a+.05),("CO",W("q5","no rule",-.1)),("UT",W("q5","no rule",.15)))):
            k=pop(t,k0,.25,.25); y=330+235*j
            if k<=0: continue
            w,h=dim(q); s.sprite(c,q,190,y,min(200/w,180/h)*k); labf(c,NM17[q].upper(),452,y,50,"#FFFFFF",k)
            for i in range(9):
                hit=RU.ORDER[i] in HITS[q]; z=pop(t,k0+.08+.025*i,.2,.3); x=668+i*94; z>0 and badge(c,i+1,x,y,38*z*(1.12+.06*math.sin(t*8) if hit else 1.),1. if hit else .22,t); hit and z>0 and c.drawCircle(x,y,50*z,P(RED,1,7))
        k=pop(t,W("q5","when",-.05),.22,.3); k>0 and labf(c,"THE ORDER ONLY CHANGES WHEN",752,972,60,GOLD,k)
    # --- the end --------------------------------------------------------------------------------------------------------------------------------------------
    def do_unlucky(s,c,t,a,b):
        s.stage(c,t,ghosts=False,only=[],count=False); s.board(c); labf(c,"THE UNLUCKIEST SIX",752,246,76,"#FF8FA0",pop(t,W("m1","unluckiest",-.05),.22,.3))
        for i,q in enumerate(sorted((q for q in G17 if len(HITS[q])==4),key=lambda q:NM17[q])):
            k=pop(t,W("m1","These",-.05)+.10*i,.24,.3); x,y=285+467*(i%3),440+330*(i//3)
            if k<=0: continue
            w,h=dim(q); s.sprite(c,q,x-120,y+6,min(130/w,150/h)*k); labf(c,NM17[q].upper(),x,y+118,fit(NM17[q].upper(),42,900,380),"#FFFFFF",k)
            for j,r in enumerate(HITS[q]): z=pop(t,W("m1","four",-.05)+.05*j+.04*i,.2,.35); z>0 and badge(c,RU.ORDER.index(r)+1,x+22+92*(j%2),y-46+92*(j//2),41*z,1.,t)
    def do_table(s,c,t,a,b):
        """the whole picture is the table: pause and look"""
        s.table(c,t,s.cam(t),only=[],ghosts=False,tags=False); u=ease((t-a+.10)/.25); X0,X1=44-20*u,1460+436*u; rr(c,X0+4,146,X1-X0,922,70,"#02040F",.35); rr(c,X0,138,X1-X0,922,70,"#FFFFFF"); c.drawRoundRect(skia.Rect.MakeLTRB(X0+12,150,X1-12,1048),58,58,P("#E8414F",1,4)); c.drawRoundRect(skia.Rect.MakeLTRB(X0+20,158,X1-20,1040),52,52,P(CREAM))
        for i,q in enumerate(ALL):
            x,y=58+365*(i//10),207+87.4*(i%10); k=pop(t,a+.10+.012*i,.2,.2)
            if k<=0: continue
            n=WHEN[q]; w,h=dim(q); win=q=="UT"; rr(c,x-8,y-39,352,78,24,"#FFE28A" if win else "#FFFFFF",.95); s.sprite(c,q,x+38,y,min(62/w,60/h)*k); text(c,NM17[q],x+77,y+11.5,fit(NM17[q],33,900,192),INK,1,900,"l")
            if win: crown(c,x+309,y+18,54*k)
            elif n==10: text(c,"2nd",x+309,y+11,30,"#C98A12",k,900)
            else: badge(c,n,x+309,y,30*k,1.,0.)
        labf(c,"WHEN WAS YOUR STATE EATEN?",700,72,76,GOLD,pop(t,a+.05,.22,.25)); k=pop(t,a+.5,.2,.3); k>0 and labf(c,"PAUSE!",1500,74,56,"#FFFFFF",k); bob(c,1776,70+4*math.sin(t*1.7),33,t,look=(-.9,.5),say=lips(t,"B"),brow=.3,lid=.1)
    def do_bye(s,c,t,a,b):
        v=s.cam(t); m=AT["n2"]-.1; s.stage(c,t,only=["UT"],hide=("UT",),tags=False,count=False,bk=dict(brow=.9,look=(-.8,-.2),lid=.05),gk_=dict(arms=.8) if t<m else {}); X,Y,z=see(v,*ctr("UT")); s.sprite(c,"UT",X,Y-8*abs(math.sin(t*4)),z); crown(c,X-4,Y-8*abs(math.sin(t*4))-80,92,1.,-5)
        labf(c,"HOW LONG DID",930,292,88,"#FFFFFF",pop(t,AT["n1"]-.05,.22,.25)); labf(c,"YOUR STATE SURVIVE?",930,398,88,"#FFFFFF",pop(t,W("n1","your",-.05),.22,.25)); k=pop(t,W("n1","comments",-.3),.25,.3)
        if k>0: c.save(); c.translate(930,580+6*math.sin(t*4)); c.scale(k,k); rr(c,-330,-70,660,140,44,"#E8303F"); rr(c,-330,-70,660,140,44,"#FFFFFF",1,7); text(c,"TELL US IN THE COMMENTS",0,16,46,"#FFFFFF",1,900); c.restore()
        if t>=m:
            k=pop(t,m,.25,.3); labf(c,"WHAT SHOULD BOB EAT NEXT?",760,800,82,GOLD,k)
            for i,(nm,t0) in enumerate((("EUROPE?",.5),("THE PLANETS?",.9),("YOUR IDEA?",1.3))): labf(c,nm,330+430*i,925+10*math.sin(t*4+i),56,("#8FC0FF","#FFB0C8","#9CF0C6")[i],pop(t,m+t0,.22,.35))
