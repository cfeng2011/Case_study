"""x14, part 1: the film class. The diner with everything that is there all the time (table, flags, order slips, Bob, Gut, Math, the count), the close-ups (a large flag, three flags with magnifying glasses, rings around a place)"""
from base14 import *
import bob as BOBM
FULL=(16,72,1904,1070); MK={k:W(*v[0]) for k,v in {}.items()}
# dish -> (the card comes, it says what it means, it leaves and the light runs over the table)
CARD=dict(meat=(W("a1","animal"),W("a2","So every"),W("a2","is gone")),salad=(W("b1","salad"),W("b2","Trees"),W("b2","branches",.1)),knife=(W("c1","knife"),W("c1","fork"),Z_("c1")+.02),moon=(W("d1","Croissants"),W("d3","moons",-.28),W("d3","Türkiye",-.32)),sun=(W("e1","fried"),W("e1","Sunny"),st("g_sun")[0]-.10),star=(W("f1","sprinkles"),W("f2","stars"),W("f2","This is",.25)),
 orange=(W("g1","An orange"),W("g1","An orange",.40),st("g_orange")[0]-.10),milk=(W("h1","milk"),W("h2","white"),st("g_milk")[0]+.02),blueberries=(W("i2","Blueberries"),W("i2","Blueberries",.42),W("i3","Ukraine",-.25)),ketchup=(W("j2","ketchup"),W("j3","Red"),W("j3","Seven",-.10)))
SCAN=[CARD[d][2] for d in ORDER]; EA=[a for _,a,_ in EAT]; EB=[b for _,_,b in EAT]; HID=who("mt","py"); SHRINK=W("o5","And watch",-.35); SWEEP=.80
RB=[80,87,91,94,98,102,112,114,126,130,134]      # how big Bob is after every course
SPOT=dict(mx=(308,212,62),lk=(415,228,128),bt=(446,126,92),ad=(345,259,36),fj=(480,147,104),lb=(320,236,140),cy=(318,362,172),gd=(118,238,56),ao=(345,272,126),ke=(320,228,166),om=(107,100,70),mz=(105,235,104),ar=(320,240,36))
def hidden(i): return i in HID
def order_last(M): return [x for q in("bj","cg","gn","ml","lt","be","de") for x in who(q) if x in M]
MAIN=Wall([(0.,LEFT[0],FULL,.17),(SHRINK,LEFT[0],BOX,0.)]+[(b+.12,LEFT[k+1],BOX,.17 if len(LEFT[k+1])<=75 else 0.) for k,(_,a,b) in enumerate(EAT)],[(GONE[k],a,b) for k,(_,a,b) in enumerate(EAT)])
for j_,i_ in enumerate(order_last(GONE[9])): MAIN.die[i_]=EA[9]+(EB[9]-EA[9]-FLY)*(j_/6)**.92      # the last seven go one by one
def course(t): return next((k for k in range(10) if t<EB[k]+.12),9)
def nleft(t): return MAIN.alive(t,LEFT[0])
def grow(t):
    R=RB[0]
    for k in range(10):
        u=(t-EB[k]+.25)/.7
        if u>0: v=min(1.,u); R=RB[k+1]+(RB[k]-RB[k+1])*(1-v)**2*math.cos(v*9)
    return R
def bub14(c,tx,xc,tipx,y,sz,a=1.,g=1.,col="#15204A",bg="#FFFFFF",x0=1352.,x1=1906.):
    """a speech bubble whose middle is near xc; the tip points down at tipx,y"""
    if g<=0 or a<=0: return
    L=tx.split("|"); w=max(tw(q,sz,800) for q in L)+sz*1.2; h=sz*1.20*len(L)+sz*.62; xc=min(max(xc,x0+w/2),x1-w/2); c.save(); c.translate(tipx,y); c.scale(g,g); X=xc-tipx-w/2; Y=-h-sz*.55; rr(c,X+4,Y+7,w,h,sz*.6,"#02040F",.35*a); c.drawPath(skia.Path().moveTo(-sz*.40,-sz*.62).lineTo(0,0).lineTo(sz*.40,-sz*.62).close(),P(bg,a)); rr(c,X,Y,w,h,sz*.6,bg,a); [text(c,q,X+w/2,Y+sz*1.12+i*sz*1.20,sz,col,a,800) for i,q in enumerate(L)]; c.restore()
class Show14(Kit):
    def setup(s): super().setup(); s._im={}; [tile14(q) for q in CC9]; [pic14(q) for q in("mx","ca","bb","mz","pw","np","jp","ar","jm","mt","py","pyB","vu","br","us","pl","lk","bt","ad","lb","cy","gd","ao","ke","om","mk","bd","ph","tr","fj")]; [reg14(n) for q in REG for n,_ in REG[q]]; BOBM._ring(0.,200.)
    def flat(s,key,w,h,f):
        """a picture that is drawn once for every size of the film"""
        k=(key,round(s.m0,3))
        if k not in s._im: q=surf(int(w*s.m0),int(h*s.m0)); g=q.getCanvas(); g.clear(skia.ColorTRANSPARENT); g.scale(s.m0,s.m0); f(g); s._im[k]=q.makeImageSnapshot()
        return s._im[k]
    def put(s,c,im,x=0.,y=0.,a=1.): c.save(); c.translate(x,y); c.scale(1/s.m0,1/s.m0); c.drawImage(im,0,0,skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(Alphaf=a)); c.restore()
    def hall14(s,c,t): s.sky(c,t); s.put(c,s.flat("table",1920,1080,lambda g:(rr(g,26,106,1328,972,38,"#02040F",.5),checks(g,20,96,1346,1068),rr(g,20,96,1326,972,34,"#5C74E8",.45,3.))))
    def slips(s,c,t,show=1.):
        """the rail with the orders so far"""
        rail(c,20,1346,24)
        for j,k in enumerate(ORDER):
            t1=CARD[k][2]+.45
            if t>=t1: u=t-t1; n=sum(1 for i in GONE[j] if t>=MAIN.die[i]+FLY*.92); ticket(c,k,*SLOT[j],112,"–"+str(n) if n else None,1.,3.*math.sin(u*9)*math.exp(-3*u),math.exp(-8*u)*.8)
    def hit(s,i,t):
        """how much flag i stands out now: the light has touched it"""
        k=course(t)
        if t<SCAN[k] or i not in s.GS[k]: return 0.
        t0=SCAN[k]+SWEEP*max(0.,min(1.,(MAIN.place(i,t)[0]-BOX[0])/(BOX[2]-BOX[0])))
        if k==0 and i in HID: t0=st("malta")[0]+.3 if i==HID[0] else W("a9","there's a lion")
        u=(t-t0)/.16; return 0. if u<=0 else min(1.,u)*(1+.55*math.exp(-5*max(0.,t-t0)))*(1+.03*math.sin(t*6+i))
    GS=[set(g) for g in GONE]
    def dimw(s,t): k=course(t); return .66*float(sm(t,SCAN[k],.6)) if t>=SCAN[k] else 0.
    def tab14(s,c,t,veil=0.,name=True,extra=None,still=False,skip=()):
        """the flags on the table; veil: how dark it is under a close-up. still: nothing moves, one picture is enough"""
        k=course(t); L=LEFT[k] if t<EB[k]+.12 else LEFT[k+1]; f=lambda g,T: MAIN.draw(g,T,L,(extra or s.hit),s.dimw(T),name=name,skip=skip)
        if still: s.put(c,s.flat(("still",k,st_(t)),1920,1080,lambda g:f(g,t)))
        else: f(c,t)
        u=(t-SCAN[k])/SWEEP
        if 0<=u<1.05 and not still:
            X=20+1326*u; c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(20,96,1346,1068),34,34),skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeLTRB(X-230,96,X+30,1068),skia.Paint(BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeLinear([(X-230,0),(X+30,0)],[C4("#FFD24A",0),C4("#FFE9A0",.42),C4("#FFFFFF",0)],[0,.86,1]))); c.restore()
        veil>0 and rr(c,20,96,1326,972,34,"#050A22",.80*veil)
    def orders(s,c,t):
        for j,k in enumerate(ORDER): t0,tm,t1=CARD[k]; order(c,t,k,t0,tm,t1,SLOT[j],qm=k=="moon")
    def count(s,c,t,n=None,x=1604.,y=990.,lab="FLAGS LEFT"):
        n=nleft(t) if n is None else n; m=max([0.]+[math.exp(-9*(t-d-FLY*.92)) for d in s._dl if 0<=t-d-FLY*.92<.5]) if n!=195 else 0.; rr(c,x-88,y-62,176,126,22,"#060B28",.90); rr(c,x-88,y-62,176,126,22,GOLD,.9,4.); f=86*(1+.10*m); text(c,str(n),x,y+.36*f-12,f,"#FFFFFF" if m<.3 else GOLD,1,900); text(c,"FLAG LEFT" if n==1 and lab=="FLAGS LEFT" else lab,x,y+47,21,GOLD,1,900)
    _dl=sorted(MAIN.die.values())
    def bob14(s,c,t,x=BOBX,y=BOBY,R=None,look=None,tools=None,sign=True,bb=True,**k):
        """Bob with his bib; his mouth opens when flags fly to him"""
        R=R or grow(t); e_=next((j for j in range(10) if EA[j]-.15<=t<EB[j]+.05),None); g=0.; B=lips(t,"B"); ch=0.
        if e_ is not None: g=min(1.,(t-EA[e_]+.15)/.22)*min(1.,(EB[e_]+.05-t)/.12)*(1.0+.10*math.sin(t*26))
        else:
            z=next((t-EB[j]-.05 for j in range(10) if 0<=t-EB[j]-.05<1.1),None)
            if z is not None: ch=.34*abs(math.sin(z*13))*(1-z/1.1)
        kw=dict(say=max(B,ch),gulp=g,look=look if look is not None else ((-1.,-.15) if e_ is not None or t>=SCAN[course(t)] else (-.55,-.55)),tools=(0. if g>0 else 1.) if tools is None else tools,brow=.55 if e_ is not None else .15,smile=1.); kw.update(k); bob(c,x,y,R,t,**kw); bb and (bib(c,x,y-.06*R,R,t),s.stains(c,x,y-.06*R,R,t))
    def stains(s,c,x,y,R,t):
        rg=np.random.default_rng(12); c.save(); c.translate(x,y); c.scale(R,R); c.rotate(1.8*math.sin(t*2.1))
        for j,k in enumerate(ORDER):
            px,py,r=rg.uniform(-.42,.42),rg.uniform(.98,1.48),rg.uniform(.05,.085)
            if t>=EB[j]: q=min(1.,(t-EB[j])/.2); [c.drawOval(skia.Rect.MakeXYWH(px+dx-r*z*q,py+dy-r*z*q*.85,2*r*z*q,1.7*r*z*q),P(mixk(COLR[k],"#3A1A08",.30),.88)) for dx,dy,z in((0,0,1.),(r*1.1,r*.5,.45),(-r*.9,r*.8,.35))]
        c.restore()
    def say14(s,c,t,who_,xc,tipx,y,sz=36,mx=20,keys=(),**k):
        """what Gut or Bob says, in a bubble"""
        q=talking(t,who_,.02,.30)
        if q is None or q in keys: return
        P2=s.places(("say",q),lambda: thoughts(q)); j=max(0,sum(t>=p[0]-.06 for p in P2)-1); t0,tx=P2[j]; t1=P2[j+1][0]-.06 if j+1<len(P2) else Z_(q)+.30; u=t-t0+(.06 if j else 0.); g=min(1.,max(0.,u/.14)); g*=1+.18*math.sin(g*PI); L=[""]; n=max(mx,len(tx)/3.2)
        for w in tx.split():
            if len(L[-1])+len(w)>n and L[-1]: L.append("")
            L[-1]=(L[-1]+" "+w).strip()
        bub14(c,"|".join(L),xc,tipx,y,sz,max(0.,min(1.,(t1-t)/.15)),g,**k)
    def staff(s,c,t,gx=1434.,mx=1770.,y=1072.,h=214.,g={},m={},quiet=()):
        """Gut and Math with what they need for their jobs"""
        G,M=lips(t,"G"),lips(t,"M"); gk,mk=talking(t,"G"),talking(t,"M"); kw=dict(say=G,mood=1.,brow=.3*(gk is not None),look=(.3,.6) if talking(t,"B") else (.6,.1) if mk else (-.6,.4),arms=.55*(G>.25)); kw.update(g)
        if g is not None and gx is not None: gut(c,gx,y,h*(1+.03*(G>.05)),t,**kw); cap14(c,gx,y-h*kw.get("jump",0.),h,t)
        pt=.75*(M>.2 and t%4<2.4); kw=dict(say=M,mood=.8,look=(-.3,.3) if mk else (-.5,.5),point=pt); kw.update(m); q=max(kw["point"],kw.get("arms",0.),kw.get("cheer",0.))
        if mx is not None: mth(c,mx,y,h*(1+.03*(M>.05)),t,**kw); hand14(c,mx,y-h*kw.get("jump",0.),h,t,q)
        gx is not None and s.say14(c,t,"G",gx+70,gx+14,y-h*1.16,34,18,quiet)
    def right(s,c,t,quiet=(),g={},m={},bob={},cnt=True):
        neon(c,"BLACK HOLE DINER",1634,66,48,"#FF4FA0",t); s.bob14(c,t,**bob); cnt and s.count(c,t); s.staff(c,t,g=g,m=m,quiet=quiet); R=grow(t); s.say14(c,t,"B",1634,1660,BOBY-R*1.20,38,20,quiet)
    def base(s,c,t,veil=0.,still=False,extra=None,skip=(),**k): s.hall14(c,t); s.tab14(c,t,veil,still=still,extra=extra,skip=skip); s.slips(c,t); s.right(c,t,**k)
    # --- close-ups ------------------------------------------------------------------------------------------------------
    def hero(s,c,t,q,t0,t1,w=960.,x=685.,y=588.,name=None,sub=None,ts=0.,col=GOLD,amp=.022,nsz=74,back=None,flip=None,subx=None,subw=None):
        """one large flag: it jumps in at t0, its name above, what matters below"""
        if not t0<=t<t1+.16: return None
        k=pop(t,t0,.24,.22)*(1-ease((t-t1)/.16)); W_=w*k
        if flip is not None: c.save(); c.translate(x,0); c.scale(max(.02,abs(flip)),1); c.translate(-x,0); cloth(c,(back if flip<0 else q),x,y,W_,t,amp); c.restore()
        else: cloth(c,q,x,y,W_,t,amp)
        name=UP9[IX9[q]] if name is None else name; n_=fit(name,nsz,900,w); name and k>.5 and s.lab(c,name,x,y-w*.375-nsz*.80,n_,"#FFFFFF",k)
        if sub and t>=ts: z=pop(t,ts,.2,.3)*(1-ease((t-t1)/.16)); s.lab(c,sub,x if subx is None else subx,y+w*.375+nsz*.80,fit(sub,nsz*.90,900,subw or w*1.05),col,z)
        return (x,y,W_)
    def lab(s,c,tx,x,y,sz,col="#FFFFFF",k=1.,w=900,out=0):
        if k<=.02: return
        c.save(); c.translate(x,y); c.scale(k,k); text(c,tx,0,sz*.36,sz,"#03061C",.9,w,out=max(7,sz*.17)); text(c,tx,0,sz*.36,sz,col,1,w); c.restore()
    def on(s,F,cx,cy): x,y,w=F; k=w/640; return x+(cx-320)*k,y+(cy-240)*k,k
    def mark(s,c,F,cx,cy,r,t,t0,t1=1e9,col=GOLD,w=8.):
        """a ring around a place on a large flag"""
        if F is None or not t0<=t<t1: return
        X,Y,k=s.on(F,cx,cy); ringmark(c,X,Y,r*k*(1+.8*(1-min(1.,(t-t0)/.18))),t,col,min(1.,(t-t0)/.10),w)
    def look14(s,c,t,F,q,t0,t1,X,Y,R,spot=None,rot=40.,zoom=1.):
        """a magnifying glass over a large flag: it comes from the place itself"""
        if F is None or not t0<=t<t1+.15: return
        cx,cy,h=spot or SPOT[q]; x,y,k=s.on(F,cx,cy); u=ease((t-t0)/.32); z=(1-ease((t-t1)/.15)); c.drawCircle(x,y,h*k*min(1.,u*3),P(GOLD,z,5.)); c.drawLine(x,y,x+(X-x)*u,y+(Y-y)*u,P(GOLD,.55*z,4.)); lens14(c,q,cx,cy,h*(1.25-.25*u),x+(X-x)*u,y+(Y-y)*u,R*(.25+.75*u),rot,z,zoom=zoom)
    def trio(s,c,t,I,t1,lens=True,w=384.,Y0=338.,Y1=762.,R=176.,rings={},y_name=-62.):
        """up to three flags side by side, under each what is on it: (flag, second, words, second of the words)"""
        n=len(I); XS={2:(390,980),3:(252,685,1118)}[n]
        for (q,t0,tx,t2),X in zip(I,XS):
            if not t0<=t<t1+.16: continue
            k=pop(t,t0,.22,.3)*(1-ease((t-t1)/.16)); cloth(c,q,X,Y0,w*k,t,.02); nm=UP9[IX9[q]]; s.lab(c,nm,X,Y0-w*.375+y_name+18,fit(nm,48,900,w*1.06),"#FFFFFF",k)
            if lens: u=ease((t-t0-.10)/.30); cx,cy,h=SPOT[q]; x=X+(cx-320)*w/640; y=Y0+(cy-240)*w/640; u>0 and (c.drawCircle(x,y,h*w/640,P(GOLD,1-ease((t-t1)/.16),4.)),c.drawLine(x,y+h*w/640,X,Y0+(Y1-Y0)*u-R*.9*u,P(GOLD,.5*(1-ease((t-t1)/.16)),4.)),lens14(c,q,cx,cy,h,X,Y0+(Y1-Y0)*u,R*(.3+.7*u),0. if False else 32.,1-ease((t-t1)/.16)))
            if q in rings: cx,cy,r=rings[q]; s.mark(c,(X,Y0,w*k),cx,cy,r,t,t0+.18,t1,w=6.)
            if tx and t>=t2: s.lab(c,tx,X,Y1+R+62,fit(tx,50,900,w*1.08),GOLD,pop(t,t2,.2,.3)*(1-ease((t-t1)/.16)))
    def banner(s,c,tx,t,t0,t1,x0=170.,x1=1346.,col=GOLD,sz=58.):
        """a question on the rail over the table"""
        if not t0<=t<t1: return
        k=pop(t,t0,.22,.25)*(1-ease((t-t1+.15)/.15)); X=(x0+x1)/2; c.save(); c.translate(X,54); c.scale(k,k); w=x1-x0; rr(c,-w/2,-42,w,84,26,"#0B1238",.97); rr(c,-w/2,-42,w,84,26,col,1.,4.); f=fit(tx,sz,900,w-150); text(c,tx,0,f*.36,f,"#FFFFFF",1,900); c.restore()
def st_(t): return next((n+s_ for n,s_,a,b in STG if a<=t<b),"")
