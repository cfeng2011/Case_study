"""x15, part 3 (124 to 268 s): handstand, lying down, did they copy (51 flags with three stripes, all 147 that exist), the limit goes down, Canada's relative, Ukraine, Haiti and Liechtenstein"""
from scenes15a import *
STR=json.load(open(H15+"/stripes.json")); KOL=("#FFFFFF","#15151C","#E4202F","#FF8A1F","#FFD22E","#14A05A","#2E6BFF")      # white black red orange yellow green blue, like N in dots.npz
WON=lambda t,a,b,u=.5: ease((t-a)/u)*(1-ease((t-b)/u))
_TRI={}
def tri15(k):
    """a flag with three stripes as a picture"""
    if k not in _TRI: q=surf(160,120); g=q.getCanvas(); [g.drawRect(skia.Rect.MakeXYWH(0,40*i,160,40),P(KOL[c])) for i,c in enumerate(k)]; _TRI[k]=q.makeImageSnapshot().withDefaultMipmaps()
    return _TRI[k]
def small15(c,im,x,y,w,a=1.,ring_=None,rw=3.,rot=0.,dim=0.):
    if w<2 or a<=0: return
    h=w*.75; c.save(); c.translate(x,y); rot and c.rotate(rot); ce=w*.06; rr(c,-w/2+w*.02,-h/2+w*.05,w,h,ce,"#02040F",.45*a); ring_ and rr(c,-w/2-rw,-h/2-rw,w+2*rw,h+2*rw,ce+rw,ring_,a); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),ce,ce),skia.ClipOp.kIntersect,True); p=skia.Paint(Alphaf=a,AntiAlias=True); v=1-.75*dim; dim and p.setColorFilter(skia.ColorFilters.Blend(skia.Color4f(v,v,v,1).toColor(),skia.BlendMode.kModulate)); c.drawImageRect(im,skia.Rect.MakeXYWH(-w/2,-h/2,w,h),SP,p); c.restore(); ring_ or c.drawRoundRect(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),ce,ce,P("#FFFFFF",.35*a*(1-dim),max(.8,w*.012))); c.restore()
import random as _rnd
def pick15():
    """fifteen countries choose at random: the first choice that somebody else already has is number 15"""
    P_=[tuple(c) for c in itertools.product(range(7),repeat=3) if c[0]!=c[1]!=c[2]]; U=[tuple(q) for q in STR["all"]]
    for sd in range(20000):
        r=_rnd.Random(sd); L=[]
        for n in range(1,40):
            q=r.choice(P_); k=U.index(min(q,q[::-1]))
            if k in L:
                if n==15 and abs(L.index(k)-3)<3: return L+[k]
                break
            L.append(k)
import itertools; PICK=pick15(); assert len(PICK)==15 and PICK[-1] in PICK[:-1]
class SceneB(SceneA):
    def pose(s,c,t,q,x,w=430.,y=YF,rot=0.,lab=None,ghost=False,names=True,**k):
        """one guest in any position, with its name; falls when its time has come; ghost: already out"""
        d=DIE[IX9[q]]
        if ghost: guest(c,qz(q),x,y,w,t,1.,rot=rot,al=.40,look=(.7 if x<960 else -.7,0)); tag(c,"already out",x,y-.20*w-.36*w,38,"#FF9AA6"); s.nametag(c,lab or UP9[IX9[q]],x,y+54,46); return
        kw=dict(dance=1.-min(1.,abs(rot)/40.),look=(.7 if x<960 else -.7,0)); kw.update(k)
        if t>=d-.02: kw.update(fear=1.,up=1.,dance=0.,lid=0.)
        drop15(c,t,d,x,y,w,lambda dy: guest(c,qz(q),x,y+dy,w,t,rot=rot,sh=dy==0,**kw)); names and t<d and s.nametag(c,lab or UP9[IX9[q]],x,y+54,46)
    # --- round three ------------------------------------------------------------------------------------------------------
    def do_r3(s,c,t,a,b): u=ease((t-a-.85)/.4); s.title15(c,t,a,3,"UPSIDE DOWN",PINK,2,[q for q in POPU if not gone(t,q)],rot=180*u,dance=1-.7*min(1.,u))
    def do_poland(s,c,t,a,b):
        D=s.duel("id","pl","upside"); up_=AT["c5"]-.35; u=ease((t-up_)/.5); ck=W("c5","Poland",-.1); d=DIE[IX9["pl"]]; s.club(c,t); wob=6*math.sin((t-up_)*9)*math.exp(-1.6*max(0.,t-up_-.4)) if t>up_+.3 else 0.
        if t<AT["c3"]-.05: s.ledvis(c,t,1); s.ledtext(c,t,[("POLAND",180,"#FFFFFF",-100),("IS SAFE?",180,GREEN,95)],a+.05,dark=.5)
        elif t<Z_("c3")+.12: s.ledbob(c,t,brow=.5,look=(-.8,.5))
        elif t<ck: s.ledvis(c,t,2); s.ledtext(c,t,[("DON'T",190,"#FFFFFF",-100),("DO IT!",190,"#FF5A6E",95)],AT["c4"],dark=.5)
        else: s.leddu(c,t,D,ck,.75)
        t>=d and s.stamp15(c,"OUT!",t,d-.02,b+1,960,352,240,rot=-7)
        s.desk(c,t,look=(-.7,.2)) if t<ck else s.pct(c,t,D,ck,.75); s.pose(c,t,"pl",X1,rot=180*u+wob,brow=-.8*(t>AT["c3"]),shock=.5*(t>AT["c3"]),up=.9*u); s.pose(c,t,"id",X2,ghost=True); s.hosts(c,t,m=t>=AT["c5"]-.1,gk_=dict(shock=.7*(t>AT["c4"]-.1),arms=1.*(t>AT["c4"]-.1)) if t>AT["c4"]-.1 else {}); s.board(c,t)
    # --- round four --------------------------------------------------------------------------------------------------------
    def do_r4(s,c,t,a,b): u=ease((t-W("d1","lie down",.1))/.4); s.title15(c,t,a,4,"LIE DOWN",CYAN,0,[q for q in POPU if not gone(t,q)],rot=-90*u,dance=1-u)
    def lie15(s,c,t,q,z,lay,ck,sg=-1,d=.55,tx=None,ghost=True,**k):
        """q lies down at lay (sg −1: counterclockwise) and is compared with z from ck on"""
        D=s.duel(z,q); u=ease((t-lay)/.42); s.leddu(c,t,D,ck,d) if t>=ck else s.ledvis(c,t,1); s.pct(c,t,D,ck,d,tx) if t>=ck else s.desk(c,t,look=(-.7,.2)); s.pose(c,t,q,X1,rot=sg*90*u,**k); s.pose(c,t,z,X2,ghost=ghost and gone(t,z)) if z else None; return D
    def do_france(s,c,t,a,b):
        lay=AT["d3"]-.15; ck=W("d3","France",-.05); s.club(c,t); s.lie15(c,t,"fr","nl",lay,ck)
        if t<ck: s.ledtext(c,t,[("FRANCE",180,"#FFFFFF",-100),("IS SAFE?",180,GREEN,95)],a+.05,dark=.5)
        s.hosts(c,t,g=t<AT["d3"]-.1,m=t>=AT["d3"]-.1); s.board(c,t)
    def do_peru(s,c,t,a,b):
        h=W("d4","Hungary")-.10; s.club(c,t)
        if t<h: s.lie15(c,t,"pe","at",a+.02,a+.30,d=.45)
        else: s.lie15(c,t,"hu","it",h+.02,h+.28,sg=1,d=.45)
        s.hosts(c,t,g=False); s.board(c,t)
    def do_india(s,c,t,a,b):
        lay=AT["d6"]-.10; ck=AT["d6"]+.25; s.club(c,t); D=s.lie15(c,t,"in","ie",lay,ck,sg=1,d=.9)
        if t<ck: s.ledtext(c,t,[("INDIA HAS",170,"#FFFFFF",-100),("A WHEEL!",180,GOLD,95)],a+.1,dark=.5)
        else:
            w=W("d6","wheel")
            if t>=ck+.5: z=ease((t-ck-.5)/.3); ringmark(c,LX+LW/2,LY+LH/2,120*(1.6-.6*z),t,GOLD,z,8.)
            tx=W("d6","two and",-.05); big(c,"ONLY 2.5%",LX+LW/2,LY+LH-84,92,t,tx,b,GOLD,out=14)
        s.hosts(c,t,g=t<AT["d6"]-.1,m=t>=AT["d6"]-.1); s.board(c,t)
    def do_g4(s,c,t,a,b):
        x=W("d7","forty",-.05); u=ease((t-x)/.2); s.above(c,t,warn=a+.05,dim=.75*u if t<b-.1 else .75)
        t>=x and (big(c,"42 TWINS",676,500,190,t,x,1e9,GOLD,out=22),big(c,"1 flag in 5 is out",676,656,80,t,W("d7","More",-.05),1e9,"#FFFFFF",out=14))
    # --- did they copy? ------------------------------------------------------------------------------------------------------
    def backdrop(s,c,t,beam=.7): c.drawRect(skia.Rect.MakeWH(1920,1080),grad(0,0,0,1080,(("#0B0526",1,0),("#220E54",1,.6),("#3A1670",1,1)))); beams(c,t,beam)
    def do_copy(s,c,t,a,b):
        s.backdrop(c,t); q=W("e2","Fifty",-.1); G=s.places("g51",lambda: gridf(list(range(51)),(300,212,1900,1066),.0,.16)); nm=s.places("t51",lambda: {x:tuple(c_) for x,c_ in _three()})
        big(c,"DID THEY COPY?" if t<q else "51 FLAGS = 3 STRIPES",1090,108,110 if t<q else 104,t,a+.1 if t<q else q,1e9,GOLD)
        for i,f in enumerate(STR["flags"]):
            x,y,w=G[i]; k=pop(t,a+.15+.022*i,.2,.2); z=ease((t-q-.35-.018*i)/.30); fl=math.cos(PI*z) if z<1 else -1.; h=.05*hop(t+(i%2)*BEAT)
            if k>0:
                c.save(); c.translate(x,y-w*h); c.scale(max(.03,abs(fl))*k,k)
                if fl>0: cardf(c,f,0,0,w)
                else: lay,tr=nm[f]; small15(c,tri15(tr) if lay=="lying" else tri15b(tr),0,0,w)
                c.restore()
        s.hosts(c,t,gx=140.,h=250.,y=1060.,m=False); M=lips(t,"M"); mth(c,140,640,230*(1+.03*(M>.05)),t,say=M,mood=.8,look=(.7,0),point=.8*(M>.2))
    def do_quiz1(s,c,t,a,b):
        s.backdrop(c,t,.5); e=W("e3","How many",-.15)
        if t<e:      # how such a flag is made: seven colors, three stripes
            n=int((t-a)/.30); r=_rnd.Random(n*7+3); L=[r.randrange(7)]; 
            while len(L)<3: q=r.randrange(7); L[-1]!=q and L.append(q)
            big(c,"7 COLORS, 3 STRIPES",690,130,100,t,a+.05,1e9,GOLD); small15(c,tri15(tuple(L)),690,520,720*(1+.03*math.exp(-9*((t-a)%.30)))); [(c.drawCircle(690+(j-3)*150,930,(64 if j in L else 50)*pop(t,a+.1+.05*j,.2,.3),P("#FFFFFF",.9)),c.drawCircle(690+(j-3)*150,930,(57 if j in L else 44)*pop(t,a+.1+.05*j,.2,.3),P(KOL[j]))) for j in range(7)]
        else: s.quiz(c,t,e,b,"e3",[("HOW MANY DIFFERENT FLAGS","How many"),("WITH 3 STRIPES?","three stripes")],("147","2,000","1 MILLION"),("A: one","B: two","Or C"),0,"copy","e4",box=(70,80,1310,960))
        s.hostbig(c,t)
    def hostbig(s,c,t,gk_={},mk_={}):
        """Gut and Math large on the right, for the quiz"""
        G,M=lips(t,"G"),lips(t,"M"); gk,mk=talking(t,"G"),talking(t,"M"); kw=dict(say=G,mood=1.,brow=.3*(gk is not None),look=(-.6,-.2),arms=.6*(G>.25),jump=.03*hop(t)); kw.update(gk_); h=330.; gut(c,1560,1050,h*(1+.03*(G>.05)),t,**kw); s.hat(c,1560,1050-h*kw["jump"],h,t); kw=dict(say=M,mood=.8,look=(-.6,-.1),point=.8*(M>.2 and t%4<2.4)); kw.update(mk_); mth(c,1775,505,h*(1+.03*(M>.05)),t,**kw); s.sayf(c,t,"G",1640,1590,1050-h*1.25,42,18,x0=1420,x1=1908)
    def do_all147(s,c,t,a,b):
        s.backdrop(c,t,.5); rn=W("e5","Now",-.05); end=W("e5","probably",-.1); cr=AT["e6"]-.05; G=s.places("g147",lambda: gridf(list(range(147)),(40,210,1380,1060),.0,.13,row=14)); n=0 if t<rn else min(15,1+int((t-rn-.15)/(end-rn-.15)*14.999)); P2=PICK[:n]; tw_=n==15
        big(c,"ALL 147 FLAGS WITH 3 STRIPES" if t<rn else f"COUNTRY {max(1,n)}" if not tw_ else "TWINS AFTER 15 COUNTRIES!",710,112,92 if t<rn else 120 if not tw_ else 88,t,a+.05 if t<rn else rn if not tw_ else end,1e9,"#FFFFFF" if t<rn else GOLD if not tw_ else "#FF6A7A")
        for i,q in enumerate(STR["all"]):
            x,y,w=G[i]; k=pop(t,a+.10+.010*i,.18,.2); on=i in P2; dup=tw_ and i==PICK[-1]
            if k<=0: continue
            z=1.+.10*on+(.55+.10*math.sin(t*14))*dup; small15(c,tri15(tuple(q)),x,y,w*k*z if not dup else 2,1,GOLD if on else None,4.,0.,.62 if t>=rn and not on else 0.)
        if tw_: x,y,w=G[PICK[-1]]; X=min(max(x,260),1160); Y=min(max(y,360),920); u=ease((t-end)/.25); [small15(c,tri15(tuple(STR["all"][PICK[-1]])),X+sg*.56*w*3.0*u,Y,w*(1+2.0*u),1,"#FF2A3C",8.,sg*4) for sg in(-1,1)]
        t>=rn and [text(c,str(j+1),G[i][0],G[i][1]+12,34,"#FFFFFF",1,900,out=7) for j,i in enumerate(P2[:14]) if not(tw_ and i==PICK[-1])]; s.hostbig(c,t,gk_=dict(shock=.6*(tw_ and t<cr)))
    # --- the limit goes down ------------------------------------------------------------------------------------------------
    def do_g90(s,c,t,a,b):
        q=AT["f3"]-.15; u=ease((t-q)/.3); s.above(c,t,warn=AT["f2"]+.3,dim=.8*u)
        for j,(f,w_) in enumerate((("cn","China"),("vn","Vietnam"),("ma","Morocco"),("tr","Türkiye"))):
            k=pop(t,W("f3",w_,-.06),.2,.25); X=676+(j%2-.5)*530; Y=300+(j//2)*450
            if k>0: cardf(c,f,X,Y,430*k,1,1.5*math.sin(t*3+j),0,"#FF2A3C",6.); s.nametag(c,UP9[IX9[f]],X,Y+196,50,min(1.,k),edge=False); tag(c,f"{PCT[f]:.0f}%",X+165,Y-140,42,"#FF9AA6",min(1.,k))
    def do_g85(s,c,t,a,b): s.above(c,t,warn=a+.1)
    def do_quiz2(s,c,t,a,b):
        s.backdrop(c,t,.5); e=W("f6","which",-.25)
        if t<e:
            big(c,"CANADA IS SAFE?",690,120,110,t,a+.05,1e9,"#FFFFFF"); guest(c,"ca",690,1005,680,t,1.,look=(.3*math.sin(t*2),.1))
        else:
            fv=("dk","pe","lb"); pic=lambda c_,t_,j,f: clothf(c_,fv[j],0,14,300,t_+j,.02,f); s.quiz(c,t,e,b,"f6",[("WHICH FLAG LOOKS MOST","which flag"),("LIKE CANADA?","most like")],("DENMARK","PERU","LEBANON"),("A: Den","B: Per","Or C"),2,"leaf","f7",pic,(70,80,1310,960)); cardf(c,"ca",1530,170,230*pop(t,e+.2,.2,.2),1,2*math.sin(t*2)); 
        s.hostbig(c,t) if t<e else s.hostbig(c,t)
    def do_lebanon(s,c,t,a,b):
        lay=W("f7","Lebanon",.25); ck=W("f7","Red, white",-.1); D=s.duel("ca","lb"); u=ease((t-lay)/.42); s.club(c,t); s.leddu(c,t,D,ck,1.5) if t>=ck else (s.ledvis(c,t,2),s.ledtext(c,t,[("LEBANON",170,GREEN,-100),("LYING DOWN",130,"#FFFFFF",90)],lay,dark=.5)); s.pct(c,t,D,ck,1.5,"84.7%") if t>=ck else s.desk(c,t,look=(.7,.2)); al15=W("f7","almost",-.1)
        s.pose(c,t,"ca",X1,brow=-.7*(t>al15),shock=.5*(t>al15)); s.pose(c,t,"lb",X2,rot=(-90 if D.way in("side","side4") else 90)*u,brow=-.7*(t>al15),shock=.5*(t>al15)); pl=W("f7","plant",-.1)
        if pl<=t: z=ease((t-pl)/.3); ringmark(c,LX+LW/2,LY+LH/2,190*(1.5-.5*z),t,GOLD,z*min(1.,max(0.,(al15-t)/.2)),8.)
        s.hosts(c,t,g=False); s.board(c,t)
    def do_g80(s,c,t,a,b): s.above(c,t,warn=a+.1)
    def do_ukraine(s,c,t,a,b):
        D=s.duel("ua","co","upside"); tu=W("f10","upside",-.2); u=ease((t-tu)/.5); ck=W("f10","Three",-.2); s.club(c,t)
        if t<AT["f10"]-.1: s.ledvis(c,t,1); s.ledtext(c,t,[("UKRAINE",180,"#FFFFFF",-100),("HAS A TWIN?",150,GOLD,95)],a+.1,dark=.5)
        elif t<ck: s.led(c,D.image(0.)) if u>=1 else (s.ledvis(c,t,1))
        elif t<AT["f10c"]-.05: s.leddu(c,t,D,ck,.9)
        else: s.ledvis(c,t,0,.3); s.ledtext(c,t,[("A TWIN",190,"#FFFFFF",-100),("IS A TWIN!",170,PINK,95)],AT["f10c"]-.03,dark=.5)
        s.pct(c,t,D,ck,.9,"75%") if t>=ck else s.desk(c,t); s.pose(c,t,"ua",X1,brow=-.7*(t>ck),shock=.5*(t>ck+.8),look=(.8,0)); guest(c,"co",X2,YF,430,t,1-u,rot=180*u,al=.40 if t>=AT["f10b"]-.1 else .92,look=(-.7,0)); s.nametag(c,"COLOMBIA",X2,YF+54,46); t>=AT["f10b"]-.1 and tag(c,"already out",X2,YF-.56*430,38,"#FF9AA6",pop(t,AT["f10b"]-.1)); s.hosts(c,t,m=AT["f10"]-.1<=t<AT["f10b"]-.05 or t>=AT["f10c"]-.05); s.board(c,t)
    def do_haiti(s,c,t,a,b):
        y36=W("f11","1936",-.1) if "1936" in al("f11")[0] else AT["f11"]+.5; same=W("f11","exactly",-.1); cr=W("f11","added",.1); s.club(c,t); s.led(c,visuals(t,0,.8),n=40,m=30); d=1936 if t<W("f11","Then",-.1) else 1937; c.save(); c.clipRect(skia.Rect.MakeXYWH(LX,LY,LW,LH))
        big(c,str(d),LX+LW/2,LY+92,150,t,y36 if d==1936 else W("f11","Then",-.1),1e9,GOLD)
        for q,X,t0 in(("ht",LX+205,W("f11","Haiti",-.1)),("li",LX+595,W("f11","Liechtenstein",-.1))):
            k=pop(t,t0,.2,.2)
            if k>0:
                w=330*k; h=w*.72; Y=LY+330; c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(X-w/2,Y-h/2,w,h),12,12),skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeXYWH(X-w/2,Y-h/2,w,h/2),P("#00209F")); c.drawRect(skia.Rect.MakeXYWH(X-w/2,Y,w,h/2),P("#D21034")); c.restore(); labf(c,("HAITI" if q=="ht" else "LIECHTENSTEIN"),X,Y+h/2+44,44,"#FFFFFF",min(1.,k))
                q=="li" and t>=cr and crown(c,X-82,Y-30,92*pop(t,cr,.25,.5))
        t>=same and t<cr-.3 and text(c,"=",960,LY+358,86,"#FFFFFF",1,900); c.restore(); t>=same and big(c,"EXACTLY THE SAME!" if t<cr-.2 else "PROBLEM SOLVED?",LX+LW/2,LY+LH-52,70,t,same if t<cr-.2 else cr+.3,b,"#FFFFFF" if t<cr-.2 else GREEN)
        s.desk(c,t); s.pose(c,t,"ht",X1); s.pose(c,t,"li",X2); s.hosts(c,t,g=False); s.board(c,t)
    def do_g70(s,c,t,a,b): x=W("f13","seventy",-.1); s.above(c,t,warn=a+.1,dim=.72*ease((t-x)/.3)); t>=x and big(c,"70% LIMIT, 70 FLAGS",676,560,110,t,x,b,GOLD,out=18)
_T3=None
def _three():
    """how each of the 51 flags is striped"""
    global _T3
    if _T3 is None:
        N=dots15(); _T3=[]
        for q in STR["flags"]: a=N[IX9[q]]; h=G_//3; best=max((sum((b[i*h:i*h+h]==k[i]).sum() for i in range(3)),w,k) for w,b in(("lying",a),("standing",a.T)) for k in itertools.product(range(7),repeat=3) if k[0]!=k[1]!=k[2]); _T3.append((q,best[1:]))
    return _T3
_TRB={}
def tri15b(k):
    if k not in _TRB: q=surf(160,120); g=q.getCanvas(); [g.drawRect(skia.Rect.MakeXYWH(160/3*i,0,160/3+.5,120),P(KOL[c])) for i,c in enumerate(k)]; _TRB[k]=q.makeImageSnapshot().withDefaultMipmaps()
    return _TRB[k]
