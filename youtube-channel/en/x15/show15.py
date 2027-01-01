"""x15, part 1: the film class. The club from the front (wall of lights, DJ Bob at his desk, guests, dance floor), the dance floor from above with all flags, the limit, the count"""
from base15 import *
import bob as BOBM
LX,LY,LW,LH=560.,52.,800.,600.      # the wall of lights
FULL=(16,92,1904,1072); BOX=(22,96,1344,1066); FALL=.46
# --- who leaves when ---
DIE=np.full(N9,1e9)
def dies(t,*codes): [DIE.__setitem__(IX9[q],t) for q in codes]
dies(W("t3","twins",.35),"td","ro"); dies(W("a4","out",.10),"mc","id","sg"); dies(W("a7","mates",.18),"au","nz")
MONT=[(("nl","lu","py"),W("a8","The Nether",-.10),W("a8","Egypt",-.12)),(("eg","ye","iq"),W("a8","Egypt",-.12),W("a8","Russia",-.12)),(("ru","si"),W("a8","Russia",-.12),W("a8","And Mexico",-.12)),(("mx","it"),W("a8","And Mexico",-.12),st("g1")[0])]
for g_,a_,b_ in MONT[:3]: dies(b_-.46,*g_)
dies(Z_("a10")+.10,"mx","it"); dies(Z_("b7")+.02,"ie","ci"); dies(Z_("b8")+.05,"gn"); dies(Z_("c5")+.12,"pl"); dies(W("d3","Netherlands",.14),"fr"); dies(W("d4","Hungary",-.50),"pe","at"); dies(Z_("d4")-.05,"hu"); dies(Z_("d6")+.10,"in"); 
dies(W("i5","out",.06),"ug"); dies(W("i5","out",.06,1),"zw"); dies(W("i5","out",.06,2),"cf"); dies(Z_("i7")+.02,"za"); dies(Z_("i9")-.05,"jm"); dies(st("win")[0]+.02,"bt")
def spread(n,hi,lo,even=False):
    """the floor opens when the limit passes the value of a flag"""
    a,b=OUT[n]; M=sorted((i for i in range(N9) if DIE[i]>1e8 and PCT[CC9[i]]>=lo),key=lambda i:-PCT[CC9[i]])
    for j,i in enumerate(M): DIE[i]=a+(b-a)*(j/max(1,len(M)-1) if even else .30*j/max(1,len(M)-1)+.70*(hi-min(hi,PCT[CC9[i]]))/(hi-lo))
    return M
DEAD={}; DEAD["face"]=[i for i in RD[1] if DIE[i]>1e8]; a_,b_=OUT["face"]
for j_,i_ in enumerate(DEAD["face"]): DIE[i_]=a_+(b_-a_)*j_/(len(DEAD["face"])-1)
DEAD["lie"]=spread("lie",100,95,True); HI={"90":95,"85":90,"80":85,"70":80,"60":70,"50":60}
for n_ in("90","85","80","70","60","50"): DEAD[n_]=spread(n_,HI[n_],float(n_))
assert sum(DIE<1e8)==194 and SN9[int(np.argmax(DIE))]=="Brunei",(int(sum(DIE<1e8)),)
def nleft(t): return int((DIE+FALL*.5>t).sum())
for n_,t_ in((165,OUT["face"][1]+.5),(153,OUT["lie"][1]+.5),(139,OUT["90"][1]+.5),(123,OUT["85"][1]+.5),(112,OUT["80"][1]+.5),(70,OUT["70"][1]+.5),(24,OUT["60"][1]+.5),(7,OUT["50"][1]+.5)): assert nleft(t_)==n_,(n_,nleft(t_))
def limit(t):
    """how much alike two flags may be"""
    v=95.
    for n,lo in(("90",90.),("85",85.),("80",80.),("70",70.),("60",60.),("50",50.)):
        a,b=OUT[n]; lo0=v
        if t>=b: v=lo
        elif t>a: return lo0+(lo-lo0)*(t-a)/(b-a)
        else: break
    return v
HUSH=[(1.28,W("o4","Welcome",-.05)),(W("o6","Quick",0)+1e6,1e7)]
class Floor:
    """the dance floor from above: every flag stands on a tile of light; the tile opens when its flag has a twin. keys = [(second, flags, box, room for the name)]"""
    def __init__(s,keys,mv=.8): s.K=[(t,gridf(L,box,nm,gap=.20),nm,L) for t,L,box,nm in keys]; s.mv=mv
    def k(s,t): return max(0,sum(t>=q[0] for q in s.K)-1)
    def place(s,i,t):
        k=s.k(t); _,g,nm,_=s.K[k]; p=g[i]
        if k>0 and i in s.K[k-1][1]:
            v=(t-s.K[k][0]-.10*(p[0]/1920))/s.mv
            if v<1: u=ease(v); q=s.K[k-1][1][i]; p=tuple(q[j]+(p[j]-q[j])*u for j in range(3)); n0=s.K[k-1][2]; nm=n0+(nm-n0)*u if min(nm,n0)>0 else (nm*u if nm else n0*(1-u))
        return (*p,nm)
    def draw(s,c,t,hit=None,dim=0.,names=True,warn=None,only=None,al=1.):
        """hit(i) 0…1: how much a flag stands out; warn: second from which the next ones blink"""
        L=s.K[s.k(t)][3]; b=int(t/BEAT); u=(t%BEAT)/BEAT; g=.30+.34*math.exp(-3.2*u); fall=[]
        for i in L:
            x,y,w,nm=s.place(i,t); d=DIE[i]; h=hit(i) if hit else 0.; D=dim*(1-min(1.,h)); tw_,th=w*1.17,w*(.75+nm)+w*.17; cy=y+w*nm/2; z=(i*2654435761+b*(3+2*(i%2))*40503)%997/997; k=DISCO[int(z*6)%6]; lum=g*(.55+.7*((z*37)%1)); r=skia.Rect.MakeLTRB(x-tw_/2,cy-th/2,x+tw_/2,cy+th/2); ce=w*.10
            if t>=d+FALL+.25: c.drawRoundRect(r,ce,ce,P("#0D0828",al)); c.drawRoundRect(r,ce,ce,P("#2A1F5C",.8*al,max(1.,w*.018))); continue
            red=warn is not None and t>=warn and d<1e8 and t<d and d-t<3.2 and d<s.next(t)
            col=mixk("#140A34",k,min(1.,lum*(1-.75*D))) if not red else mixk("#3A0818","#FF2A3C",.45+.55*((t*5)%1<.5)); c.drawRoundRect(r,ce,ce,P(col,al))
            if h>.05: c.drawRoundRect(r,ce,ce,P(GOLD,min(1.,h)*al,w*.05))
            if t<d:
                j=(.020 if not red else .012)*w*(hop(t+(i%2)*BEAT)-.5); sh_=(2.0*math.sin(t*61+i) if red else 0.)*w/90; zz=1+.14*min(1.,h)+.02*hop(t+(i%2)*BEAT); cardf(c,qz(CC9[i]),x+sh_,y-j,w*zz,al,0,D*.75,None)
                if names and nm>.02 and w>34: f=fit(UP9[i],min(w*.17,w*nm*.86),800,w*1.10); text(c,UP9[i],x,y+w*.375+w*nm*.62+f*.20,f,"#FFFFFF",al*(1-.6*D)*min(1.,nm/.1),800,out=f*.13)
            else: fall.append((d,i,x,y,w,nm,r,ce,cy))
        for d,i,x,y,w,nm,r,ce,cy in fall:
            u=(t-d)/FALL; o=min(1.,(t-d)/.09) if u<1 else max(0.,1-(t-d-FALL)/.25); c.save(); c.clipRRect(skia.RRect.MakeRectXY(r,ce,ce),skia.ClipOp.kIntersect,True); c.drawRect(r,P("#FF2A3C",al)); hw=r.width()/2*o; c.drawRect(skia.Rect.MakeLTRB(x-hw,r.top(),x+hw,r.bottom()),skia.Paint(AntiAlias=True,Shader=rad(x,cy,r.width()*.75,(("#1A0A40",1,0),("#05020F",1,1))))); u<1 and c.restore()
            if u<1: z=(1-min(1.,u))**1.25; cardf(c,qz(CC9[i]),x,y+w*.05*u,w*z,al,(1 if i%2 else -1)*(70*u*u+12*u),min(1.,u*1.1),None,sh=False)
            else: c.restore()
            c.drawRoundRect(r,ce,ce,P("#FFD22E",.9*al*(1-.7*min(1.,u)),max(1.2,w*.03)))
    def next(s,t): k=s.k(t); return s.K[k+1][0] if k+1<len(s.K) else 1e9
alive=lambda t:[i for i in ALPH9 if DIE[i]>t]
_g1,_g4,_g90,_g85,_g80,_g70,_g60=(st(n)[0] for n in("g1","g4","g90","g85","g80","g70","g60"))
TOP=Floor([(0.,list(ALPH9),FULL,.17),(st("g1")[0]-5.,list(ALPH9),BOX,0.),(st("g4")[0]-5.,alive(OUT["face"][1]+1.),BOX,0.),(st("g90")[0]-3.,alive(OUT["lie"][1]+1.),BOX,0.),(OUT["90"][1]+1.3,alive(OUT["90"][1]+1.),BOX,0.),(st("g80")[0]-3.,alive(OUT["85"][1]+1.),BOX,0.),(st("g70")[0]-3.,alive(OUT["80"][1]+1.),BOX,0.),(OUT["70"][1]+1.1,alive(OUT["70"][1]+1.),BOX,.17),(OUT["60"][1]+.85,alive(OUT["60"][1]+.8),BOX,.17)])
def bits(k,n=30):
    """a line in short pieces with the second each one starts"""
    X,A,_=al(k); o=[]; P2=thoughts(k); pos=0
    for t0,tx in P2:
        i=X.index(tx[:12],pos); pos=i+len(tx); m=max(1,math.ceil(len(tx)/n)); w=tx.split(); c=[[i,""]]; q=i
        for z in w:
            j=X.index(z,q); q=j+len(z)
            if c[-1][1] and len(c)<m and len(c[-1][1])+len(z)/2>len(tx)/m: c.append([j,""])
            c[-1][1]=(c[-1][1]+" "+z).strip()
        o+=[(AT[k]+A[a],b) for a,b in c]
    return o
class Show15(Fab):
    def setup(s): super().setup(); [tilef(qz(q)) for q in CC9]; tilef("np"); rgbs(); dots15(); BOBM._ring(0.,200.); s._du={}
    def duel(s,a,b,way=None):
        k=(a,b,way)
        if k not in s._du: s._du[k]=Duel(a,b,way)
        return s._du[k]
    # --- the club from the front -------------------------------------------------------------------------------------------
    def wall15(s,g):
        """what never moves: the back wall, the frame of the wall of lights, loudspeakers"""
        g.drawRect(skia.Rect.MakeWH(1920,1080),grad(0,0,0,760,(("#0B0526",1,0),("#1D0C4A",1,.55),("#3A1670",1,1))))
        for i in range(24): x=i*80.; g.drawRect(skia.Rect.MakeXYWH(x,0,78,650),P("#FFFFFF",.018+.018*(i%2))); g.drawLine(x,0,x,650,P("#05021A",.5,2.))
        g.drawRect(skia.Rect.MakeLTRB(0,600,1920,660),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,600),(0,660)],[C4("#05021A",0),C4("#05021A",.8)])))
        for X in(66,1854):
            for j,(Y,R) in enumerate(((196,52),(344,66),(516,74))): rr(g,X-92,Y-R-14,184,2*R+28,12,"#0A0820",1); rr(g,X-92,Y-R-14,184,2*R+28,12,"#3A2F7A",.9,3.)
        rr(g,LX-24,LY-24,LW+48,LH+48,22,"#05030F",1); rr(g,LX-24,LY-24,LW+48,LH+48,22,"#5B49C8",.9,4.)
    def speakers(s,c,t,hush):
        b=beat_(t,5)*(1-hush)
        for X in(66,1854):
            for Y,R in((196,52),(344,66),(516,74)): r=R*(1+.05*b); c.drawCircle(X,Y,r,P("#1B1642")); c.drawCircle(X,Y,r,P("#4E43A8",1,4.)); c.drawCircle(X,Y,r*.62,P("#0C0926")); c.drawCircle(X,Y,r*.30*(1+.18*b),P("#6A5CE0"))
    def bulbs(s,c,t,hush,x=LX,y=LY,w=LW,h=LH):
        n,m=26,20; b=int(t/BEAT*2)
        for i in range(n+1): [c.drawCircle(x+i*w/n,Y,4.6,P("#FFF2B0" if (i+b)%3==0 and hush<.5 else "#6E5A2A",1)) for Y in(y-12,y+h+12)]
        for j in range(m+1): [c.drawCircle(X,y+j*h/m,4.6,P("#FFF2B0" if (j+b)%3==0 and hush<.5 else "#6E5A2A",1)) for X in(x-12,x+w+12)]
    def led(s,c,im,x=LX,y=LY,w=LW,h=LH,n=G_,m=G_,fine=True):
        """a picture on the wall of lights"""
        c.drawImageRect(im,skia.Rect.MakeXYWH(x,y,w,h),NEAR); s.put(c,s.flat(("mask",round(w),round(h),n,m),w+1,h+1,lambda g:led_mask(g,w,h,n,m)),x,y)
    def ledvis(s,c,t,mode=0,hush=0.,**k): s.led(c,visuals(t,mode,hush),n=40,m=30,**k)
    def ledtext(s,c,t,L,t0=-9.,x=LX,y=LY,w=LW,h=LH,bg=True,dark=.62):
        """words on the wall of lights: [(text, size, color, y from the middle)]"""
        bg and c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),P("#05030F",dark)); k=pop(t,t0,.2,.25); c.save(); c.clipRect(skia.Rect.MakeXYWH(x,y,w,h)); c.translate(x+w/2,y+h/2); c.scale(k,k)
        for tx,sz,col,dy in L: f=fit(tx,sz,900,w-50); g=P(col,.8); g.setMaskFilter(blur(f*.16)); c.drawString(tx,-tw(tx,f,900)/2,dy+f*.36,font(f,900),g); text(c,tx,0,dy+f*.36,f,mixk(col,"#FFFFFF",.35),1,900)
        c.restore()
    def ledbob(s,c,t,x=LX,y=LY,w=LW,h=LH,ty=None,**k):
        """Bob live on the wall"""
        c.save(); c.clipRect(skia.Rect.MakeXYWH(x,y,w,h)); c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),grad(0,y,0,y+h,(("#2A0B52",1,0),("#7A1E6E",1,1)))); bob(c,x+w/2,y+h*.47,h*.28*(1+.03*beat_(t)),t,say=lips(t,"B"),**k); s.phones(c,x+w/2,y+h*.47,h*.28); c.restore()
        s.put(c,s.flat(("mask",round(w),round(h),100,75),w+1,h+1,lambda g:led_mask(g,w,h,100,75)),x,y,.55); q_=talking(t,"B",.02,.30); P2=s.places(("say",q_),lambda: thoughts(q_)) if q_ else None; tx=P2[max(0,sum(t>=p[0]-.06 for p in P2)-1)][1].upper() if P2 else ""
        if tx: f=fit(tx,62,900,w-40); yt=y+h-48 if ty is None else y+ty; c.drawRect(skia.Rect.MakeXYWH(x,yt-48,w,96),P("#05030F",.80)); g=P(PINK,.7); g.setMaskFilter(blur(9)); c.drawString(tx,x+w/2-tw(tx,f,900)/2,yt+f*.36,font(f,900),g); text(c,tx,x+w/2,yt+f*.36,f,"#FFD3E6",1,900)
        text(c,"LIVE",x+w-62,y+44,30,"#FF4D5E",.6+.4*((t*2)%1<.5),900); c.drawCircle(x+w-112,y+34,9,P("#FF4D5E",.6+.4*((t*2)%1<.5)))
    def phones(s,c,x,y,R,a=1.):
        """headphones"""
        c.save(); c.translate(x,y); c.scale(R,R); p=skia.Path().addArc(skia.Rect.MakeLTRB(-1.06,-1.20,1.06,.92),195,150); c.drawPath(p,P("#0A0A24",a,.15)); c.drawPath(p,P("#FF4FA0",a,.095))
        for sg in(-1,1): c.drawRoundRect(skia.Rect.MakeXYWH(sg*1.03-.15,-.42,.30,.56),.14,.14,P("#0A0A24",a)); c.drawRoundRect(skia.Rect.MakeXYWH(sg*1.03-.11,-.38,.22,.48),.10,.10,P("#FF4FA0",a)); c.drawRoundRect(skia.Rect.MakeXYWH(sg*1.03-.05,-.30,.10,.32),.05,.05,P("#FFC2DD",a))
        c.restore()
    def leddu(s,c,t,D,t0,d=.75,names=True,full=True,x=LX,y=LY,w=LW,h=LH):
        """two flags on top of each other, dot by dot: at t0 the scan starts"""
        u=min(1.,max(0.,(t-t0)/d)); s.led(c,D.image(u),x=x,y=y,w=w,h=h)
        if 0<u<1: X=x+w*u; c.drawRect(skia.Rect.MakeLTRB(X-46,y,X+4,y+h),skia.Paint(BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeLinear([(X-46,0),(X+4,0)],[C4("#FFFFFF",0),C4("#FFFFFF",.85)])))
        return u
    def desk(s,c,t,x=960.,y=862.,R=92.,hush=0.,tx=None,col=GOLD,k=1.,look=(0,-.1),w=760.,**kw):
        """Bob behind his desk; the front of the desk shows a number or a word"""
        b=beat_(t,5)*(1-hush); B=lips(t,"B"); bob(c,x,y-7*b,R,t,say=B,look=look,**kw); s.phones(c,x,y-7*b,R); X0=x-w/2; Y=y+R*.62; H=150.
        rr(c,X0-12,Y-10,w+24,34,14,"#0A0A24",1); rr(c,X0-8,Y-7,w+16,26,11,"#3B2F8C",1)
        for sg in(-1,1):      # turntables
            tx0=x+sg*(w/2-118); c.drawOval(skia.Rect.MakeXYWH(tx0-96,Y-26,192,38),P("#0A0A24")); c.drawOval(skia.Rect.MakeXYWH(tx0-88,Y-25,176,30),P("#1A1A30")); an=t*3.5*(1-hush); [c.drawArc(skia.Rect.MakeXYWH(tx0-80,Y-23,160,26),math.degrees(an)+q*180,46,False,P("#8A8FC8",.8,3.)) for q in(0,1)]; c.drawOval(skia.Rect.MakeXYWH(tx0-26,Y-15,52,10),P("#FF4FA0"))
        rr(c,X0,Y+16,w,H,16,"#0A0620",1); rr(c,X0,Y+16,w,H,16,"#7A6BFF",.9,4.)
        if tx is None:
            n=24
            for i in range(n): h=(.15+.85*abs(math.sin(i*1.9+int(t/BEAT*2)*1.3))*(.35+.65*b))*(H-36)*(1-.9*hush); rr(c,X0+18+i*(w-36)/n,Y+16+H-16-h,(w-36)/n-6,h,4,DISCO[i*6//n],.95)
        else: f=fit(tx,128,900,w-50); c.save(); c.translate(x,Y+16+H/2); c.scale(k,k); g=P(col,.75); g.setMaskFilter(blur(f*.14)); c.drawString(tx,-tw(tx,f,900)/2,f*.36,font(f,900),g); text(c,tx,0,f*.36,f,mixk(col,"#FFFFFF",.4),1,900); c.restore()
    def club(s,c,t,hush=0.,floor_=True,beam=1.):
        s.put(c,s.flat("wall",1920,1080,s.wall15)); s.speakers(c,t,hush); s.bulbs(c,t,hush); floor_ and dance_floor(c,t,hush=hush); beam and beams(c,t,beam,hush=hush)
    def board(s,c,t,n=None,lim=None,a=1.):
        """top corners: the limit and how many are left"""
        n=nleft(t) if n is None else n; lim=limit(t) if lim is None else lim; m=max([0.]+[math.exp(-9*(t-d-FALL*.5)) for d in s._dl if 0<=t-d-FALL*.5<.5])
        for X,tx,lab,col in((300,f"{lim:.0f}%","THE LIMIT","#FF7A8A"),(1620,str(n),"FLAGS LEFT" if n!=1 else "FLAG LEFT",GOLD)): z=1+.12*m*(X>900); rr(c,X-120,18,240,118,24,"#05030F",.88*a); rr(c,X-120,18,240,118,24,col,.95*a,4.); text(c,tx,X,88,78*z,"#FFFFFF",a,900); text(c,lab,X,122,25,col,a,900)
    _dl=sorted(d for d in DIE if d<1e8)
    def hosts(s,c,t,g=True,m=True,h=196.,gx=104.,mx=1816.,y=1074.,gk_={},mk_={},quiet=(),mquiet=True):
        """Gut with a party hat, Math with a badge, in the front corners"""
        G,M=lips(t,"G"),lips(t,"M"); gk,mk=talking(t,"G"),talking(t,"M")
        if g: kw=dict(say=G,mood=1.,brow=.3*(gk is not None),look=(.7,-.5),arms=.6*(G>.25),jump=.03*hop(t)); kw.update(gk_); gut(c,gx,y,h*(1+.03*(G>.05)),t,**kw); s.hat(c,gx,y-h*kw["jump"],h,t); s.beside(c,t,"G",gx+h*.56,1018.,quiet)
        if m: kw=dict(say=M,mood=.8,look=(-.6,-.4),point=.8*(M>.2 and t%4<2.4)); kw.update(mk_); mth(c,mx,y,h*(1+.03*(M>.05)),t,**kw)
    def beside(s,c,t,who_,x,y,quiet=(),w=386.,hh=104.):
        """what somebody says, in a bubble to the right of them"""
        q=talking(t,who_,.02,.30)
        if q is None or q in quiet: return
        P2=s.places(("bit",q),lambda: bits(q)); j=max(0,sum(t>=p[0]-.06 for p in P2)-1); t0,tx=P2[j]; t1=P2[j+1][0]-.06 if j+1<len(P2) else Z_(q)+.30; u=t-t0+(.06 if j else 0.); g=min(1.,max(0.,u/.12)); g*=1+.14*math.sin(g*PI); a=max(0.,min(1.,(t1-t)/.06)) if j+1<len(P2) else max(0.,min(1.,(t1-t)/.15)); n=1 if len(tx)<=15 else 2 if len(tx)<=46 else 3; L=wrapf(tx,max(8,math.ceil(len(tx)/n)+3)).split("|"); n=len(L); sz=min(42.,(hh-16)/(1.16*n),*[fit(l,42,800,w-44) for l in L]); W_=max(tw(l,sz,800) for l in L)+44; H=sz*1.16*n+22
        if g<=0 or a<=0: return
        c.save(); c.translate(x,y); c.scale(g,g); rr(c,18,-H/2+6,W_,H,24,"#02040F",.35*a); c.drawPath(skia.Path().moveTo(24,-15).lineTo(-8,4).lineTo(24,17).close(),P("#FFFFFF",a)); rr(c,16,-H/2,W_,H,24,"#FFFFFF",a); [text(c,l,16+W_/2,-H/2+11+sz*(.90+1.16*i),sz,"#15204A",a,800) for i,l in enumerate(L)]; c.restore()
    def hat(s,c,x,y,h,t):
        c.save(); c.translate(x,y); c.scale(h,h); c.rotate(2.2*math.sin(t*2.6)); c.translate(.02,-.84); c.rotate(8); p=skia.Path().moveTo(-.155,.03).quadTo(0,.085,.155,.03).lineTo(.0,-.36).close(); c.drawPath(p,P("#0A0A24",1,.035)); c.drawPath(p,P("#2EC4FF")); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); [c.drawLine(-.3,-.30+.13*i,.3,-.18+.13*i,P("#FFD22E",1,.042)) for i in range(5)]; c.restore(); c.drawCircle(0,-.37,.050,P("#0A0A24")); c.drawCircle(0,-.37,.038,P("#FF4FA0")); c.restore()
    def crowd15(s,c,t,L,seed=0,a=1.,rows=((740.,118.,13,.35),(850.,168.,10,.15),(1010.,240.,8,0.)),dance=1.,skip=None,look=None,**k):
        """many guests in three rows; L: codes"""
        n=0
        for r,(y,w,m,dk) in enumerate(rows):
            for j in range(m):
                q=L[n%len(L)]; n+=1; x=960+(j-(m-1)/2)*(1920/m)*1.04+(40 if r%2 else -20); lk=(.6*math.sin(t*.7+n),.2) if look is None else look; guest(c,qz(q),x,y,w,t,dance,look=lk,ph=(n%2),al=a,lid=.08+.1*(n%3),**k)
            dk>0 and c.drawRect(skia.Rect.MakeLTRB(0,y-w*1.3,1920,y+30),P("#0B0524",0.))
    def say(s,c,tx,x,y,sz,t,t0,t1,**k):
        """a bubble of a guest"""
        if t0<=t<t1: u=t-t0; g=min(1.,u/.14); g*=1+.18*math.sin(g*PI); bubf(c,tx,x,x,y,sz,min(1.,(t1-t)/.15),g,**k)
    def nametag(s,c,tx,x,y,sz=44,k=1.,col="#FFFFFF",w=420,edge=True):
        sz=fit(tx,sz,900,w); m=tw(tx,sz,900)/2
        if edge: x=max(x,212+m) if x<700 else min(x,1708-m) if x>1220 else x
        labf(c,tx,x,y,sz,col,k)
    def stamp15(s,c,tx,t,t0,t1,x=960.,y=340.,sz=170.,col="#FF2A3C",rot=-8.):
        if not t0<=t<t1: return
        u=min(1.,(t-t0)/.16); z=2.2-1.2*ease(u); a=min(1.,u*1.6)*min(1.,(t1-t)/.12); c.save(); c.translate(x,y); c.rotate(rot); c.scale(z,z); w=tw(tx,sz,900); rr(c,-w/2-sz*.30,-sz*.62,w+sz*.60,sz*1.24,sz*.22,"#12040A",.80*a); rr(c,-w/2-sz*.30,-sz*.62,w+sz*.60,sz*1.24,sz*.22,col,a,sz*.075); text(c,tx,0,sz*.36,sz,mixk(col,"#FFFFFF",.12),a,900); c.restore()
    # --- the floor from above ----------------------------------------------------------------------------------------------
    def side15(s,c,t,quiet=(),gk_={},mk_={}):
        """right of the floor: Bob, the limit, the count, Gut and Math"""
        lim=limit(t); x0,y0,y1=1384.,120.,1046.; q_=talking(t,"B",.02,.30); P2=s.places(("say",q_),lambda: thoughts(q_)) if q_ else None; tx=P2[max(0,sum(t>=p[0]-.06 for p in P2)-1)][1].upper() if P2 else "NO TWINS!"; neon(c,tx,1660,72,fit(tx,66,900,490),PINK,t); Y=lambda v:y0+(y1-y0)*(100-v)/100; yl=Y(lim)
        rr(c,x0-20,y0-16,40,y1-y0+32,20,"#05030F",1); rr(c,x0-14,y0-10,28,y1-y0+20,14,"#173A66",1); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0-14,y0-10,x0+14,y1+10),14,14),skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeLTRB(x0-14,y0-10,x0+14,yl),P("#FF2A3C")); c.restore(); rr(c,x0-20,y0-16,40,y1-y0+32,20,"#6A5CE0",.9,3.)
        for v in range(0,101,10): c.drawLine(x0+22,Y(v),x0+32,Y(v),P("#B9B4F0",.8,2.5)); abs(v-lim)>4 and text(c,f"{v}%",x0+40,Y(v)+8,22,"#B9B4F0",.9,800,"l")
        mv=any(a<=t<b for a,b in OUT.values() if (a,b) not in(OUT["face"],OUT["lie"])); z=1+.10*mv*math.sin(t*26); c.save(); c.translate(x0+20,yl); c.scale(z,z); c.drawPath(skia.Path().moveTo(0,0).lineTo(24,-17).lineTo(24,17).close(),P("#FF4D5E")); rr(c,22,-27,104,54,14,"#FF4D5E",1); text(c,f"{lim:.0f}%",74,15,40,"#FFFFFF",1,900); c.restore()
        s.desk(c,t,1722.,262.,92.,tx=f"LIMIT {lim:.0f}%",col="#FF5A6E",w=344.,look=(-.8,.3)); n=nleft(t); m=max([0.]+[math.exp(-9*(t-d-FALL*.5)) for d in s._dl if 0<=t-d-FALL*.5<.5]); rr(c,1612,516,220,142,24,"#05030F",.92); rr(c,1612,516,220,142,24,GOLD,.95,4.); text(c,str(n),1722,606,98*(1+.1*m),"#FFFFFF" if m<.3 else GOLD,1,900); text(c,"FLAGS LEFT",1722,643,27,GOLD,1,900)
        G,M=lips(t,"G"),lips(t,"M"); gk,mk=talking(t,"G"),talking(t,"M"); kw=dict(say=G,mood=1.,brow=.3*(gk is not None),look=(-.6,-.2),arms=.6*(G>.25),jump=.03*hop(t)); kw.update(gk_); h=212.; gut(c,1560,1072,h*(1+.03*(G>.05)),t,**kw); s.hat(c,1560,1072-h*kw["jump"],h,t); kw=dict(say=M,mood=.8,look=(-.6,-.1),point=.8*(M>.2 and t%4<2.4)); kw.update(mk_); mth(c,1806,1072,h*(1+.03*(M>.05)),t,**kw); s.sayf(c,t,"G",1690,1586,1072-h*1.25,36,18,quiet,x0=1440,x1=1908)
    def above(s,c,t,warn=None,hit=None,dim=0.,quiet=(),side=True,names=True,**k):
        c.drawRect(skia.Rect.MakeWH(1920,1080),grad(0,0,0,1080,(("#0B0526",1,0),("#220E54",1,.6),("#3A1670",1,1)))); beams(c,t,.7)
        if side: rr(c,8,82,1346,992,30,"#05030F",.85); rr(c,8,82,1346,992,30,"#6A5CE0",.8,3.)
        TOP.draw(c,t,hit,dim,names,warn); side and s.side15(c,t,quiet,**k)
