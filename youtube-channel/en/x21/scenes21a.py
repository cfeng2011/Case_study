"""x21, what every round shows: the box, the counter on the left, the new countries on the right, the ten boxes at the lower edge, Gut and Math with their bets"""
from deco21 import *
import world21 as WO
VOICE={"italy":"I","texas":"T","greenland":"N","africa":"A","moon":"O","pacific":"P"}
def fimg(c,code,x,y,h,w=1e9,a=1.,frame=2.,rot=0.):
    """the flag as a picture with a white edge, middle at x,y"""
    im=BO.flag(code); hh=h; ww=hh*im.width()/im.height()
    if ww>w: ww=w; hh=ww*im.height()/im.width()
    c.save(); c.translate(x,y); rot and c.rotate(rot); r=skia.Rect.MakeLTRB(-ww/2,-hh/2,ww/2,hh/2); p=skia.Paint(Alphaf=a,AntiAlias=True)
    if code=="np": c.drawImageRect(im,r,LN,p)
    else: frame and c.drawRect(r.makeOutset(frame,frame),P("#FFFFFF",a)); c.drawImageRect(im,r,LN,p)
    c.restore(); return ww
def out_(u): return 1-(1-min(1.,max(0.,u)))**3
# the bets: who, what, when
def BETS_():
    w=W; return dict(italy=[("G","20",w("b3","twenty")),("M",str(MELT["italy"]),w("b4","forty-eight"))],texas=[("G","100",w("c4","one hundred")),("M",str(MELT["texas"]),Z_("c4")-.25)],
     greenland=[("G","ALL",w("d1","Now they")),("M",str(MELT["greenland"]),AT["d3"]+.35)],russia=[("G","ALL",w("f2","all")),("M",str(MELT["russia"]),w("f3","one hundred"))],
     africa=[("G","ALL",st("africa")[0]+.15),("M",str(MELT["africa"]),st("africa")[0]+.35)],moon=[("G","ALL",st("moon")[0]+.25),("M",str(MELT["moon"]),st("moon")[0]+.50)],
     atlantic=[("G","ALL",w("i2","all")),("M",str(MELT["atlantic"]),Z_("i2")-.5)],mars=[("G","ALL!",w("j3","All")),("M",str(MELT["mars"]),Z_("j3"))],pacific=[("G","ALL!!",w("k1","please")),("M",str(MELT["pacific"]),AT["k2"]+.4)],race=[("G","AUSTRALIA",w("e2","Australia")),("M","USA",w("e3","USA"))])
# who is turned away, and when
def REJ_():
    w=W; L=dict(italy=[("sv",Z_("b9")-.15)],texas=[("rw",w("c6","But")-.25)],greenland=[("lk",w("d5","They know")+.2)],russia=[("it",w("f5","Italy")+.15)],africa=[("th",w("g5","But fifty")+.1),("es",w("g5","one countries")),("mx",w("g5","still"))],moon=[("tr",Z_("h8")-.35)],
     atlantic=[("id",w("i4","Only eighteen")+.15),("mx",w("i4","countries are")),("in",w("i4","still dry"))],mars=[(q,w("j5","the five")+.05+.42*i) for i,q in enumerate(("us","br","cn","ca","ru"))],pacific=[("ca",w("k4","Canada")),("cn",w("k4","China")),("br",w("k4","Brazil")),("ru",w("k4","Russia"))]); return L
# countries that Math names: they come out of the pile so that everybody can see them
def LIFT_():
    w=W; return dict(italy=[(("va","mc","tv"),[w("b5",q) for q in("Vatican","Monaco","Tuvalu")],Z_("b5")+.35),(("jm",),[w("b9","Jamaica")],Z_("b9")-.25)],texas=[(("kw","si","sv"),[w("c6",q) for q in("Kuwait","Slovenia","El Salvador")],Z_("c6")+.15)],greenland=[(("ch","bt"),[w("d5",q) for q in("Switzerland","Bhutan")],w("d5","They know")+.1)],
     russia=[(("gb",),[w("f5","United")],w("f5","Italy")-.1)],africa=[(("jp","de","it"),[w("g5",q) for q in("Japan","Germany","Italy")],w("g5","But fifty"))],moon=[(("fr","es","th"),[w("h8",q) for q in("France","Spain","Thailand")],Z_("h8")-.45)],atlantic=[(("eg","ng","pk"),[w("i4",q) for q in("Egypt","Nigeria","Pakistan")],w("i4","Only eighteen"))],mars=[(("in","mx"),[w("j5",q) for q in("India","Mexico")],w("j5","But the five"))],pacific=[(("us",),[w("k4","The USA")],w("k4","Canada")-.1)])
class Stage(Kit):
    def setup(s):
        super().setup(); s._B={}; s._N={}; s._S={}; s.BET=BETS_(); s.REJ=REJ_(); s.LIFT=LIFT_()
    def box(s,n,at=BXC,mx=BXM):
        k=(n,at,mx)
        if k not in s._B: s._B[k]=Box(n,at,mx)
        return s._B[k]
    def sil(s,n,w,h):
        """the outline of a box as a small path in its own middle"""
        k=(n,w,h)
        if k not in s._S:
            r=LA.land(PO[words.BOX[n]]["of"])["ring"]; lo,hi=r.min(0),r.max(0); q=min(w/(hi[0]-lo[0]),h/(hi[1]-lo[1])); r=BO.thin((r-(lo+hi)/2)*q,.35); z=skia.Path(); z.addPoly([skia.Point(float(a),float(b)) for a,b in r],True); s._S[k]=z
        return s._S[k]
    # --- the edges of the picture ------------------------------------------------------------------------------------------------
    def ladder(s,c,t,cur,n=None,a=1.):
        """the ten boxes at the lower edge: what is done, what comes next"""
        i0=RO21.index(cur) if cur in RO21 else 99; x0,w=432.,147.2
        for i,k in enumerate(RO21):
            x=x0+i*w; on=i==i0; done=i<i0; y=994.-(6 if on else 0); h=72.+(8 if on else 0); rr(c,x,y,w-9,h,18,"#0A1030",.86*a if on or done else .60*a); rr(c,x,y,w-9,h,18,GOLD if on else "#8FA2FF",a if on else .35*a,4. if on else 2.); cy=y+h/2
            c.save(); c.translate(x+37,cy)
            if k=="race": c.translate(0,-15); c.drawPath(s.sil("aus",42,27),P("#FFFFFF",a if on or done else .55*a)); c.translate(0,30); c.drawPath(s.sil("usa",44,27),P("#FFFFFF",a if on or done else .55*a))
            else: c.drawPath(s.sil(k,48,54),P({"moon":"#C9CEDC","mars":"#FF8A5C","atlantic":"#6FC4FF","pacific":"#6FC4FF"}.get(k,"#FFFFFF"),a if on or done else .55*a))
            c.restore(); v=str(n) if on and n is not None else str(CNT["aus" if k=="race" else k]) if done else "?"; text(c,v,x+97,cy+13,36,GOLD if done or on else "#FFFFFF",a if on or done else .5*a,900)
    def card(s,c,t,i,n,new=None,bump=0.,left=None,a=1.):
        """left: the round, the counter, the newest country, how many are still outside"""
        rr(c,26,22,376,56,20,"#0A1030",.84*a); text(c,f"ROUND {i} OF 10",214,62,34,"#FFFFFF",a,900); rr(c,26,90,376,222,30,"#0A1030",.84*a); rr(c,26,90,376,222,30,GOLD,.9*a,4.); z=1+.10*bump; c.save(); c.translate(214,188); c.scale(z,z); text(c,str(n),0,56,164,GOLD,a,900,out=6); c.restore(); text(c,"COUNTRIES" if n!=1 else "COUNTRY",214,294,36,"#FFFFFF",a,900)
        if new is not None: rr(c,26,324,376,104,24,"#0A1030",.78*a); w=fimg(c,new,84,376,58,92,a); nm=nice(new); text(c,nm,143,389,fit(nm,38,800,246),"#FFFFFF",a,800,"l")
        if left is not None and left<195: rr(c,26,440,376,52,20,"#7A1026",.86*a); text(c,f"{left} STILL OUTSIDE",214,476,31,"#FFFFFF",a,900)
    def newlist(s,c,t,n,B,x,x0=1566.,x1=1902.,y0=150.,y1=968.,cols=1,ttl=None,a=1.,prev=()):
        """right: the countries that get in for the first time"""
        k=(n,cols,x0)
        if k not in s._N: s._N[k]=[(i,q) for i,q in enumerate(B.code) if FIRST[q]==n]
        L=s._N[k]; m=sum(B.T[i]<=x for i,_ in L)
        if not L: return
        R=-(-len(L)//cols); h=min(47.,(y1-y0)/R); cw=(x1-x0)/cols; f=min(29.,h*.66)
        u=pop(t,CL[n].film(B.T[L[0][0]])-.25,.25) if L[0][0] else pop(t,CL[n].a[0]-.3,.25)
        if u<=0: return
        rr(c,x0-12,y0-58,x1-x0+20,R*h+70,24,"#0A1030",.62*a*min(1,u)); tx=ttl or "FIRST TIME IN"; text(c,tx,(x0+x1)/2,y0-17,fit(tx,34,900,x1-x0-16),GOLD,a*min(1,u),900)
        for j,(i,q) in enumerate(L):
            d=x-B.T[i]
            if d<0: break
            cx=x0+(j//R)*cw; y=y0+(j%R+.5)*h; z=1+.35*max(0.,1-d/.22); c.save(); c.translate(cx+f*.95,y); c.scale(z,z); fimg(c,q,0,0,f*1.0,f*1.62,a); c.restore(); nm=nice(q); d<.8 and rr(c,cx-4,y-h*.46,cw-6,h*.92,9,GOLD,.55*(1-d/.8)*a); text(c,nm,cx+f*2.1,y+f*.36,fit(nm,f,800,cw-f*2.1-10),"#FFFFFF",a,800,"l")
    def bets(s,c,t,n,tf=None,x0=112.,x1=306.,y=822.,ok=None):
        for who,tx,t0 in s.BET[n]:
            u=pop(t,t0,.24)
            if u<=0: continue
            X=x0 if who=="G" else x1; col="#E8632A" if who=="G" else "#2F6BE0"; over=tf is not None and t>tf+.25; f=fit(tx,46,900,150); w=max(96.,tw(tx,f,900)+34); c.save(); c.translate(X+(6*math.sin(t*50)*math.exp(-5*(t-tf-.25)) if over else 0),y); c.scale(u,u); rr(c,-w/2,-33,w,62,20,"#FFFFFF"); rr(c,-w/2,-33,w,62,20,col,1,5.); text(c,tx,0,f*.35-2,f,col,1,900)
            if over and ok!="tie": cross(c,0,-2,26,1.,9.)
            elif over: text(c,"=",w/2+8,-18,58,GREEN,1,900,out=8)
            c.restore()
    def who2(s,c,t,n=None,tf=None,ok=None,gk_={},mk_={},bx=(150.,772.),sz=36,mx=17):
        """Gut and Math at the lower left, they jump when the box is shaken"""
        sh_=0.
        if n: B=s.box(n) if n!="race" else None; x=CL[n].phys(t); sh_=max((1. for q in(B.shk if B else s.SHR) if 0<x-q<1.),default=0.)
        gk=dict(jump=.13*abs(math.sin(t*9))*sh_,look=(.75,.45),arms=.9*sh_); gk.update(gk_); mk=dict(jump=.10*abs(math.sin(t*9+1))*sh_,look=(.75,.45)); mk.update(mk_); s.duo(c,t,112.,306.,1072.,206.,cards=False,gk_=gk,mk_=mk); n and s.bets(c,t,n,tf,ok=ok); s.bubb(c,t,"G",*bx,sz,mx,1)
    def head_(s,c,t,tx,t0,t1,res=None,tf=None,sub="",x=985.):
        """the name of the box on top; when it is full, the number"""
        u=pop(t,t0,.28); v=0. if tf is None else pop(t,tf+.08,.26)
        if v<=0: u>0 and (c.save(),c.translate(x,84),c.scale(u,u),fitq(c,tx,0,36,104,980,"#FFFFFF",1.,20),c.restore()); u>0 and sub and text(c,sub,x,154,28,"#DCE6FF",min(1.,u),800,out=6)
        else: c.save(); c.translate(x,84); c.scale(v,v); fitq(c,res,0,40,118,1080,GOLD,1.,22); c.restore()
    # --- tiles that come out of the pile, tiles that are turned away -------------------------------------------------------------------
    def lift(s,c,t,n,B,x,y=330.,R=92.):
        for codes,TT,t1 in s.LIFT.get(n,()):
            if not TT[0]-.25<=t<t1+.3: continue
            m=len(codes); g=250.; a=min(1.,(t-TT[0]+.25)/.25,(t1+.3-t)/.3); w=m*g+50; X0=B.at[0]; rr(c,X0-w/2,y-R-34,w,2*R+112,40,"#060B26",.66*a)
            for j,(q,t0) in enumerate(zip(codes,TT)):
                u=out_((t-t0+.12)/.36)*(1-sm(t,t1,.3)); i=B.code.index(q) if q in B.code else None; p=B.pose(i,x) if i is not None else None
                if u<=0: continue
                X1=X0+(j-(m-1)/2)*g; A=s.places(("lift",q,R),lambda: TL.Art(q,R/TL.load([q])[q]["R"])); z0=B.k0*B.q*TL.load([q])[q]["R"]/R
                if p is None: px,py,an=X1,y,0.
                else: px,py,an=B.off[0]+p[0]*B.q,B.off[1]+p[1]*B.q,p[2]
                an=(an+PI)%(2*PI)-PI; X,Y=px+(X1-px)*u,py+(y-py)*u-60*math.sin(PI*u); z=z0+(1-z0)*u; c.save(); c.translate(X,Y); c.rotate(math.degrees(an*(1-u))+3*math.sin(t*2.2+j)*u); c.scale(z,z); c.save(); c.translate(6,12); c.drawPath(A.path,P("#000010",.4*u)); c.restore(); A.draw(c,lw=2.,turn=an*(1-u)); c.restore(); nm=nice(q); u>.7 and text(c,nm,X1,y+R+58,fit(nm,40,900,g-16),"#FFFFFF",(u-.7)/.3*a,900,out=8)
    def reject(s,c,t,n,B):
        """the next country falls onto the pile, finds no room and flies away"""
        for j,(q,T) in enumerate(s.REJ.get(n,())):
            u=t-T
            if u<-.28 or u>1.1: continue
            A=s.places(("rej",q,round(B.q,3),n),lambda: TL.Art(q,B.k0*B.q)); sg=(1,-1)[j%2] if len(s.REJ[n])>1 else 1; x0=B.at[0]+(0 if len(s.REJ[n])<2 else sg*-90); y0=B.at[1]-60
            if u<0: v=(u+.28)/.28; x,y,an,z=x0-sg*120*(1-v),y0-620*(1-v)**1.5,-20*(1-v)*sg,1.+.5*(1-v)
            else: x=x0+sg*(820*u+90*u*u); y=y0-900*u+700*u*u; an=330*u*sg; z=1+.5*u
            c.save(); c.translate(x,y); c.rotate(an); c.scale(z,z); A.draw(c,lw=2.,turn=math.radians(an)); 0<=u<.35 and c.drawPath(A.path,P("#FF2D3D",.85*(1-u/.35))); c.restore()
            if 0<=u<.3: c.drawCircle(x0,y0,40+520*u,P("#FFFFFF",1-u/.3,14*(1-u/.3)+1))
            if 0<=u<.95: k=pop(u,0.,.2)*(1-sm(u,.75,.2)); c.save(); c.translate(x0,y0+40); c.rotate(-7*sg); c.scale(k,k); text(c,"NO ROOM!",0,30,92,"#FF5A66",1,900,out=18); c.restore()
    # --- one round -----------------------------------------------------------------------------------------------------------------------
    def move(s,t,a,b):
        """the camera: a new box comes from below, and when the floor opens we go down"""
        u=(t-a)/.50; v=(t-(b-.42))/.42; return (1-out_(u))*1080 if u<1 else -1150*max(0.,v)**2.2 if v>0 else 0.
    def back(s,c,t,n,a):
        i=RO21.index(n); q=lambda k: B21["aus" if k=="race" else k]; u=(t-a)/.35; i and u<1 and sky21(c,t,q(RO21[i-1])[3],stars=RO21[i-1] in ON); sky21(c,t,q(n)[3],stars=n in ON,a=1. if not i else min(1.,max(0.,u)))
    def round_(s,c,t,n,a,b,name_t=None,sub="",cols=1,lx=None,ttl="FIRST TIME IN",eye={},face_=True,extra=None,still=False):
        B=s.box(n); x=CL[n].phys(t); tf=CL[n].film(B.full); i=RO21.index(n)+1; s.back(c,t,n,a-9 if still else a); k=B.count(x); dy=s.move(t,a-9 if still else a,b); c.save(); c.translate(0,dy)
        def ground(g):
            fx,fy,r=B.kind[5]; X,Y=B.bb.left()+fx*B.bb.width(),B.bb.top()+fy*B.bb.height(); B.skin in("sea",) and bubbles21(g,t,B,x)
            if n=="mars": robot21(g,X,Y+150,330.,t,say=lips(t,"R"),wave=1.*(AT["j2"]-.2<t<Z_("j2"))); return
            face_ and B.eyes(g,t,x,say=lips(t,VOICE[n]) if n in VOICE else 0.,**eye); n=="texas" and hat21(g,X,Y-.72*r+4*math.sin(t*2.1),2.25*r,-7+3*math.sin(t*1.3))
        B.draw(c,x,ground=ground); extra and extra(c,t,B,x); c.restore()
        if n=='mars': fx,fy,_=B.kind[5]; s.bubb(c,t,'R',B.bb.left()+fx*B.bb.width()+120,B.bb.top()+fy*B.bb.height()-170+dy,38,18,1)
        if n=='greenland': snow21(c,t); snowballs(c,t,AT['d4']-.05,B)
        if n=='atlantic': wave21(c,t,AT['i3']-.12,1.45)
        if n=='pacific': wave21(c,t,AT['k3']-.12,1.55,col=('#9DD0FF','#1D5BD8'))
        if VOICE.get(n): fx,fy,r=B.kind[5]; s.bubb(c,t,VOICE[n],B.bb.left()+fx*B.bb.width()+r*.45,B.bb.top()+fy*B.bb.height()-r*.55+dy,38,18,1)
        s.reject(c,t,n,B); s.lift(c,t,n,B,x); s.head_(c,t,B21[n][0],name_t or a+.12,b,f"{B.N} COUNTRIES!",tf,sub); lx=lx or (1566.,1902.); s.newlist(c,t,n,B,x,lx[0],lx[1],cols=cols,ttl=ttl); bump=math.exp(-9*max(0.,x-B.T[k-1])) if 0<k and x<B.full else 0.; s.card(c,t,i,k,B.code[k-1] if k else None,bump,195-k if t>tf+.3 else None); s.ladder(c,t,n,k); s.who2(c,t,n,tf); confetti(c,t,tf+.1,1.,i,110); return B,x
    def do_italy(s,c,t,a,b): s.round_(c,t,"italy",a,b,W("b1","Italy",-.06),cols=2,lx=(1380.,1900.))
    def do_texas(s,c,t,a,b): s.round_(c,t,"texas",a,b,W("c1","Texas",-.06))
    def do_greenland(s,c,t,a,b): s.round_(c,t,"greenland",a,b,a+.15)
    def do_russia(s,c,t,a,b): s.round_(c,t,"russia",a,b,W("f1","Russia",-.06))
    def do_africa(s,c,t,a,b): s.round_(c,t,"africa",a,b,a+.15)
    def do_moon(s,c,t,a,b): s.round_(c,t,"moon",a,b,a+.15)
    def do_atlantic(s,c,t,a,b): s.round_(c,t,"atlantic",a,b,W("i1","Atlantic",-.06))
    def do_mars(s,c,t,a,b): s.round_(c,t,"mars",a,b,W("j1","Mars",-.06))
    def do_pacific(s,c,t,a,b): s.round_(c,t,"pacific",a,b,a+.15)
