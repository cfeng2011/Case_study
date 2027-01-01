"""x16, part 1: the film class. The studio (two halves HEADS and TAILS, the black hole as host, the coin, the list of results, the counters), the bite, the boards on the empty half, Gut and Math"""
from base16 import *
from sm16 import *
SA,SB,SC_=T_["SHOTS"][0][1],TS["two"],TS["three"]; BOBY=334.; BOBR=116.
NUM=lambda n: f"{int(n):,}"
LOOK=dict(A=("#170E45","#1F1459","#5A3BE0","#2A1A80"),B=("#052A38","#083846","#0FA3A8","#0A4E66"),C=("#33082E","#440D3C","#D0359A","#6A1466"),D=("#0A0F2E","#151C4A","#FFB02E","#8A4A10"))
def sunburst(c,x,y,t,cols=None,n=18,w=.05):
    """rays behind everything; every act has its own colour"""
    cols=cols or LOOK["A" if t<SB else "B" if t<SC_ else "C" if t<TS["last"] else "D"]; c.drawPaint(P(cols[0])); p=skia.Path()
    for i in range(n): a=2*PI*i/n+t*w; b=a+PI/n; p.moveTo(x,y); p.lineTo(x+1600*math.cos(a),y+1600*math.sin(a)); p.lineTo(x+1600*math.cos(b),y+1600*math.sin(b)); p.close()
    c.drawPath(p,P(cols[1])); c.drawRect(skia.Rect.MakeWH(1920,1080),skia.Paint(Shader=rad(x,y,1250,((cols[2],.34,0),(cols[3],.10,.45),("#05021A",.72,1)))))
def bulbs16(c,x0,y0,x1,y1,t,a=1.,n=(15,17),on=True,r=5.2):
    """a frame of little lamps"""
    b=int(t*4); m,k=n; L=[(x0+i*(x1-x0)/m,Y) for Y in(y0,y1) for i in range(m+1)]+[(X,y0+j*(y1-y0)/k) for X in(x0,x1) for j in range(1,k)]
    for j,(x,y) in enumerate(L): lit=on and (int(round((x-x0+y-y0)/46))+b)%3==0; c.drawCircle(x,y,r*(1.25 if lit else 1),P("#FFF2B0" if lit else "#8A6A2A",a))
def chk(c,x,y,r,a=1.): c.drawCircle(x,y,r,P(GREEN,a)); check(c,x,y-.02*r,r*.52,a,r*.24,"#FFFFFF")
def crs(c,x,y,r,a=1.): c.drawCircle(x,y,r,P("#FF2A3C",a)); cross(c,x,y,r*.42,a,r*.24,"#FFFFFF")
class Show16(Fab):
    def setup(s):
        super().setup(); [tilef(q) for q in CC9]; BOBM._ring(0.,200.); [coinface(k) for k in "HT"]; s.CR=dict(A=Crowd(1e6,0,10,1),B=Crowd(1e3,10,20,2),C=Crowd(1,20,37,3)); s._cache={}; s.BD=[]
    def act(s,t): return "A" if t<SB else "B" if t<SC_ else "C"
    # --- the crowd ----------------------------------------------------------------------------------------------------------
    def folk(s,c,t,live=True,hide=()):
        """everybody who is left; while nobody moves, the picture is kept"""
        k=s.act(t); X=s.CR[k]; q=X.still(t); big_=live and s.alive_big(X,t)
        if q is not None and not big_:
            key=(k,*q,round(s.m0,3))
            if key not in s._cache:
                while len(s._cache)>3: s._cache.pop(next(iter(s._cache)))
                z=surf(int(1920*s.m0),int(1080*s.m0)); g=z.getCanvas(); g.clear(skia.ColorTRANSPARENT); g.scale(s.m0,s.m0); s._flock(g,X,t); s._cache[key]=z.makeImageSnapshot()
            s.put(c,s._cache[key])
        elif big_: s.guests(c,X,t,hide)
        else: s._flock(c,X,t)
    def alive_big(s,X,t): r=max(rnd(t),X.r0+1); r=min(r,X.r1); return len(X.P[r]["ids"])<=34
    def _flock(s,c,X,t): o=X.now(t); ids=o[0]; flock(c,s.m0,X.c[ids],o[1],o[2],o[3],o[4],o[5],o[6])
    def guests(s,c,X,t,hide=(),k_n=1.,crown_=True):
        """not many left: every flag is drawn alive"""
        ids,x,y,w,rot,mood,g,r=X.now(t); mood=np.broadcast_to(mood,(len(ids),)); o=np.argsort(y,kind="stable"); cx=coinat(t)[0]
        for j in o:
            if ids[j] in hide or w[j]<2: continue
            ph=float(X.z[ids[j]]); md=int(mood[j]); fl_=abs(rot[j])>.01; up=md==2; kw=dict(mood=md,t=t,look=(max(-1,min(1,(960-x[j])/420)),max(-1.,min(1.,-(cx-y[j])/420))) if md==0 else ((0,-.3) if md==1 else (0,-.1)),dance=.16 if md==0 else .55 if md==2 else 0.,ph=int(ids[j])%2,blink=True,rot=math.degrees(rot[j]) if fl_ else 0.,sh=not fl_ and w[j]>40)
            guest16(c,CC9[X.c[ids[j]]],float(x[j]),float(y[j]),float(w[j]),**kw)
            if len(ids)<=16 and not fl_ and k_n>0: i=X.c[ids[j]]; W_=float(w[j]); f=fit(UP9[i],W_*.155,900,W_*1.25); text(c,UP9[i],float(x[j]),float(y[j])+W_*.575+W_*.145,f,"#FFFFFF",k_n,900,out=f*.13)
            if len(ids)==1 and r>=33 and crown_: crown(c,float(x[j]),float(y[j])-float(w[j])*(.485+.075*kw["dance"]*abs(math.sin(PI*(t+kw["ph"]*BEAT)/BEAT))),float(w[j])*.46)
    # --- the stage ----------------------------------------------------------------------------------------------------------
    def zoneflat(s,g,side,mode):
        """one half of the stage: 0 waiting, 1 right, 2 wrong"""
        x0,y0,x1,y1=ZONE[side]; col=SIDE[side]; a,b={0:(.34,.16),1:(.60,.34),2:(.10,.06)}[mode]; g.drawRoundRect(skia.Rect.MakeLTRB(x0,y0,x1,y1),30,30,P("#0A0628")); g.drawRoundRect(skia.Rect.MakeLTRB(x0,y0,x1,y1),30,30,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,y0),(0,y1)],[C4(mixk("#0A0628",col if mode!=2 else "#FF2A3C",a)),C4(mixk("#0A0628",col if mode!=2 else "#FF2A3C",b))])))
        g.save(); g.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0,y0,x1,y1),30,30),skia.ClipOp.kIntersect,True); g.drawRect(skia.Rect.MakeLTRB(x0,y0,x1,y0+74),P(col if mode!=2 else "#4A2740",1)); g.drawRect(skia.Rect.MakeLTRB(x0,y0+74,x1,y0+78),P("#05021A",.5)); g.restore(); rr(g,x0,y0,x1-x0,y1-y0,30,(col if mode==0 else "#FFE28A" if mode==1 else "#8A2A40"),1,5.)
        minicoin(g,x0+46,y0+38,26,side,1. if mode!=2 else .55); text(g,WORD[side],x0+88,y0+57,54,"#FFFFFF",1. if mode!=2 else .55,900,"l")
    def zones(s,c,t,r=None,counts=True,modes=None):
        r=rnd(t) if r is None else r; z=t-FL[r][2] if r else -1
        if (r==10 and t>=SB) or (r==20 and t>=SC_): modes=dict(H=0,T=0); counts=False      # a new act: everybody gets a place again
        for side in "HT":
            m=0 if r==0 or z<.02 else 1 if COIN[r]==side else 2; m=modes[side] if modes else m; s.put(c,s.flat(("zone",side,m),1920,1080,lambda g: s.zoneflat(g,side,m))); x0,y0,x1,y1=ZONE[side]
            if m==1: bulbs16(c,x0,y0,x1,y1,t)
            if m==1 and 0<=z<.5: c.drawRoundRect(skia.Rect.MakeLTRB(x0,y0,x1,y1),30,30,P("#FFFFFF",.55*math.exp(-7*z)))
            if counts:
                q=r if r else 1; n=int(TOT[q] if COIN[q]==side else TOT[q-1]-TOT[q])
                if r==0 or t<FL[r][0]+.5: n=int(TOT[q] if COIN[q]==side else TOT[q-1]-TOT[q]) if r==0 or t>=FL[r][0]+.28 else None
                if n is not None: text(c,NUM(n),x1-24-(64 if m else 0),y0+54,fit(NUM(n),44,900,330),"#FFFFFF",1. if m!=2 else .75,900,"r")
                if m: k=pop(t,FL[r][2]+.02,.2,.5); c.save(); c.translate(x1-46,y0+38); c.scale(k,k); (chk if m==1 else crs)(c,0,0,26); c.restore()
    def strip(s,c,t,n=33,y=48.,hi=()):
        """what the coin has shown so far"""
        r=rnd(t); D=48.; x0=960-(n-1)*D/2; rr(c,x0-36,y-32,(n-1)*D+72,64,32,"#05021A",.80); rr(c,x0-36,y-32,(n-1)*D+72,64,32,"#6A5CE0",.7,2.5)
        for i in range(1,n+1):
            x=x0+(i-1)*D; done_=i<r or (i==r and t>=FL[i][2])
            if done_: minicoin(c,x,y,20,COIN[i],1.,pop(t,FL[i][2]+.03,.25,.6) if i==r else 1.)
            else: now_=i==r+(1 if r==0 or t>=FL[r][2]+BITE(t) else 0); c.drawCircle(x,y,15 if not now_ else 17+2*math.sin(t*9),P("#2A2266" if not now_ else "#FFC83D",1,3.)); text(c,str(i),x,y+7,18,"#8F86D8" if not now_ else GOLD,1,800)
            if i in hi: c.drawCircle(x,y,25,P("#FFFFFF",.9,3.5))
    def host(s,c,t,y=BOBY,R=BOBR,x=960.,look=None,**k):
        """Bob: he watches the coin, then he eats the wrong half"""
        r=rnd(t); cy=coinat(t)[0]; fly=coinat(t)[2]; z=t-FL[r][2] if r else 99.; g=0.
        if 0<=z and r and TOT[r]<TOT[r-1] and t<END-40: g=1.08*min(1.,max(0.,(z-B0+.22)/.25))*min(1.,max(0.,(B1+.10-z)/.18))
        L=look or ((.25*math.sin(t*1.3),max(-1,min(1,(y-cy)/260.))) if fly else ((-.9 if COIN[r]=="T" else .9) if r and B0-.35<z<B1 else .35*math.sin(t*.9),-.25)); nom=.08*math.sin(t*38)*(g>.5); munch=max(0.,math.sin((z-B1)*19))*.5 if r and B1+.02<z<B1+.60 and TOT[r]<TOT[r-1] else 0.; kw=dict(look=L,say=max(lips(t,"B"),munch),gulp=g+nom*.5,brow=.6 if g>.1 else .25,smile=1.,lid=.06 if g>.1 or fly else .16,big=1.08 if fly else 1.); t<.5 and kw.update(blink=0.); kw.update(k); bob(c,x,y,R*(1+.10*g+.02*hop16(t)),t,**kw); s.bow(c,x,y+R*1.16,R*.50)
    def bow(s,c,x,y,w):
        """a bow tie"""
        for sg in(-1,1): p=skia.Path().moveTo(x,y-w*.10).lineTo(x+sg*w*.62,y-w*.36).quadTo(x+sg*w*.74,y,x+sg*w*.62,y+w*.36).lineTo(x,y+w*.10).close(); c.drawPath(p,P("#05021A",.8,w*.10)); c.drawPath(p,P("#FF2F4A")); c.drawPath(skia.Path().moveTo(x+sg*w*.16,y).lineTo(x+sg*w*.46,y-w*.10),P("#B3122C",1,w*.05))
        c.drawRoundRect(skia.Rect.MakeXYWH(x-w*.14,y-w*.17,w*.28,w*.34),w*.08,w*.08,P("#05021A",.8,w*.08)); c.drawRoundRect(skia.Rect.MakeXYWH(x-w*.14,y-w*.17,w*.28,w*.34),w*.08,w*.08,P("#FF5A6E"))
    def podium(s,c,y=CY+CR*.98,w=230.):
        c.drawOval(skia.Rect.MakeLTRB(960-w/2,y-16,960+w/2,y+22),P("#05021A",.55)); c.drawRoundRect(skia.Rect.MakeLTRB(960-w/2+14,y+2,960+w/2-14,y+38),12,12,P("#3B2F8C")); c.drawRoundRect(skia.Rect.MakeLTRB(960-w/2,y-10,960+w/2,y+14),12,12,P("#FFC83D")); c.drawRoundRect(skia.Rect.MakeLTRB(960-w/2,y-10,960+w/2,y+14),12,12,P("#7A4E08",1,3.))
    def thecoin(s,c,t,x=960.,dy=0.,R=CR,r=None):
        y,th,fly=coinat(t,r); r=rnd(t) if r is None else r; u=0. if not fly else (t-FL[r][1])/(FL[r][2]-FL[r][1]); z=t-FL[r][2] if r else 9.
        if fly: c.drawOval(skia.Rect.MakeLTRB(x-R*.7,CY+dy+R*.84,x+R*.7,CY+dy+R*1.06),P("#05021A",.5*(1-.8*math.sin(PI*u))))
        coin(c,x,y+dy,R*(1+.28*math.sin(PI*u)*(fly>0)),th,1.,.9*math.exp(-3*z) if 0<=z<2 else .45*math.sin(PI*u) if fly else 0.)
        if 0<=z<.55:
            for i in range(14): a=i*2*PI/14+.2; d=R*(1.1+1.5*ease(z/.5)); c.drawCircle(x+d*math.cos(a),y+dy+d*math.sin(a)*.8,7*(1-z/.55),P("#FFE28A",1-z/.55))
    def call(s,c,t,y=585.,sz=112.):
        """the result as a big word"""
        r=rnd(t)
        if r and 0<=t-FL[r][2]<1.25: big(c,WORD[COIN[r]]+"!",960,y,fit(WORD[COIN[r]]+"!",sz,900,430),t,FL[r][2],FL[r][2]+1.25,mixk(SIDE[COIN[r]],"#FFFFFF",.35),900,.18,-4.,out=16)
    def center(s,c,t,who=True,r=None,title=None):
        """ROUND n at the top, people left at the bottom"""
        r=rnd(t) if r is None else r; z=t-FL[r][2] if r else -1; u=eaten(t,r) if r and z>0 else 0.; n=TOT[0] if r==0 else TOT[r-1]-(TOT[r-1]-TOT[r])*u; nc=LEFT[0] if r==0 else LEFT[r] if u>.7 else LEFT[r-1]; q=1 if r==0 else r; k=1+.25*math.exp(-6*max(0.,t-FL[r][0])) if r>1 and t>=FL[r][0] else 1.; q=q+1 if (q==10 and t>=SB) or (q==20 and t>=SC_) else q; tx=title or f"ROUND {q}"; f=fit(tx,74,900,400); labf(c,tx,960,150,f,GOLD,k)
        if not who: return
        x0,x1,y0,y1=738,1182,892,1070; mv=0<u<1 and TOT[r]<TOT[r-1]; rr(c,x0,y0,x1-x0,y1-y0,26,"#05021A",.90); rr(c,x0,y0,x1-x0,y1-y0,26,"#FF5A6E" if mv else GOLD,.95,4.); tx=NUM(round(n)); f=fit(tx,80,900,408); text(c,tx,960,y0+46+f*.42,f,"#FFFFFF" if not mv else "#FFB3BC",1,900); text(c,"PEOPLE LEFT" if round(n)!=1 else "PERSON LEFT",960,y0+118,27,GOLD,1,900); text(c,f"{nc} COUNTRIES" if nc!=1 else "1 COUNTRY",960,y0+156,31,"#B9B4F0" if nc==195 else "#FFFFFF",1,900)
    def chance(s,c,t,x0=1202.,x1=1700.):
        """bottom right: how lucky the viewer is"""
        r=rnd(t); r=r if r and t>=FL[r][2]+.30 else max(0,r-1)
        if r<1 and t<FL[1][2]+.30:
            k=1+.05*math.sin(t*9); rr(c,x0,908,x1-x0,150,26,GOLD,1); c.save(); c.translate((x0+x1)/2,983); c.scale(k,k); text(c,"SAY IT",0,-8,64,INK,1,900); text(c,"OUT LOUD!",0,50,58,INK,1,900); c.restore(); return
        if r<1 or r>33: return
        k=pop(t,FL[r][2]+.30,.22,.25) if t<FL[r][2]+1. else 1.; n=2**r; rr(c,x0,908,x1-x0,150,26,"#05021A",.90); rr(c,x0,908,x1-x0,150,26,"#39D98A",.9,4.); text(c,"YOU'RE STILL IN?",(x0+x1)/2,950,30,"#9CF0C6",1,900); tx=f"YOU'RE 1 IN {NUM(n)}"; c.save(); c.translate((x0+x1)/2,1006); c.scale(k,k); text(c,tx,0,18,fit(tx,56,900,x1-x0-44),"#FFFFFF",1,900); c.restore()
    def legend(s,c,t,x0=214.,x1=718.):
        """bottom left: how many people a flag stands for"""
        if talking(t,"G",.05,.30): return
        k=s.act(t); tx=dict(A="1 MILLION PEOPLE",B="1,000 PEOPLE",C="1 PERSON")[k]; a0=dict(A=-9.,B=SB+.3,C=SC_+.3)[k]; z=pop(t,a0,.22,.25) if t<a0+1 else 1.; rr(c,x0,908,x1-x0,150,26,"#05021A",.90); rr(c,x0,908,x1-x0,150,26,"#FF8A3C",.9,4.); text(c,"1 FLAG =",(x0+x1)/2,950,30,"#FFC48F",1,900); c.save(); c.translate((x0+x1)/2,1006); c.scale(z,z); text(c,tx,0,18,fit(tx,56,900,x1-x0-44),"#FFFFFF",1,900); c.restore()
    def hosts(s,c,t,gk_={},mk_={},g=True,m=True,quiet=(),h=188.,gx=104.,mx=1812.,y=1074.):
        G,M=lips(t,"G"),lips(t,"M"); gk,mk=talking(t,"G"),talking(t,"M"); cy=coinat(t); lk=.5 if cy[2] else -.1
        if g: kw=dict(say=G,mood=1.,brow=.3*(gk is not None),look=(.7,lk),arms=.6*(G>.25)); kw.update(gk_); gut(c,gx,y,h*(1+.03*(G>.05)),t,**kw); s.beside(c,t,"G",gx+h*.56,988.,quiet)
        if m: kw=dict(say=M,mood=.8,look=(-.7,lk),point=.8*(M>.2 and t%4<2.4)); kw.update(mk_); mth(c,mx,y,h*(1+.03*(M>.05)),t,**kw)
    def beside(s,c,t,who_,x,y,quiet=(),w=500.,hh=128.,left=False):
        """what somebody says, in a bubble next to them"""
        q=talking(t,who_,.02,.30)
        if q is None or q in quiet: return
        P2=s.places(("bit",q),lambda: bits(q)); j=max(0,sum(t>=p[0]-.06 for p in P2)-1); t0,tx=P2[j]; t1=P2[j+1][0]-.06 if j+1<len(P2) else Z_(q)+.30; u=t-t0+(.06 if j else 0.); g=min(1.,max(0.,u/.12)); g*=1+.14*math.sin(g*PI); a=max(0.,min(1.,(t1-t)/.06)) if j+1<len(P2) else max(0.,min(1.,(t1-t)/.15)); s.bub16(c,tx,x,y,g,a,w,hh,left)
    def bub16(s,c,tx,x,y,g=1.,a=1.,w=500.,hh=128.,left=False,szm=48.):
        if g<=0 or a<=0: return
        n=1 if len(tx)<=15 else 2 if len(tx)<=46 else 3; L=wrapf(tx,max(8,math.ceil(len(tx)/n)+3)).split("|"); n=len(L); sz=min(szm,(hh-16)/(1.16*n),*[fit(l,szm,800,w-44) for l in L]); W_=max(tw(l,sz,800) for l in L)+44; H=sz*1.16*n+22; sg=-1 if left else 1; X=16 if not left else -16-W_
        c.save(); c.translate(x,y); c.scale(g,g); rr(c,X+2,-H/2+6,W_,H,24,"#02040F",.35*a); c.drawPath(skia.Path().moveTo(sg*24,-15).lineTo(-sg*8,4).lineTo(sg*24,17).close(),P("#FFFFFF",a)); rr(c,X,-H/2,W_,H,24,"#FFFFFF",a); [text(c,l,X+W_/2,-H/2+11+sz*(.90+1.16*i),sz,"#15204A",a,800) for i,l in enumerate(L)]; c.restore()
    def bobsays(s,c,t,x=1086.,y=250.):
        """what the host says besides the result"""
        q=talking(t,"B",.02,.35)
        if q and not q.startswith("f") and q not in("o1","a1","a3","a8","h3"): s.beside(c,t,"B",x,y,(),360.,120.)
    def stage(s,c,t,board=True,strip_=True,hosts=True,chance=True,hide=(),hk={},call=True,zone=True,crowd=True,title=None,legend=True,**k):
        """everything together"""
        r_=rnd(t); z_=t-FL[r_][2] if r_ else 9.; kz=1+.030*math.exp(-5.5*z_)*min(1.,z_/.05) if 0<=z_<1.5 else 1.; kz!=1. and (c.translate(960,480),c.scale(kz,kz),c.translate(-960,-480)); sunburst(c,960,BOBY,t); zone and s.zones(c,t); strip_ and s.strip(c,t,37 if t>=TS["genius"] else 33); s.center(c,t,title=title); s.podium(c); z=t-FL[rnd(t)][2] if rnd(t) else 9.; fl_=rnd(t)>0 and 0<=z<B1+.1
        board and not fl_ and s.boards(c,t); s.host(c,t,**k); crowd and s.folk(c,t,hide=hide); s.thecoin(c,t); call and s.call(c,t); chance and s.chance(c,t); legend and s.legend(c,t); hosts and s.hosts(c,t,**hk); s.bobsays(c,t)
    # --- the boards on the empty half ----------------------------------------------------------------------------------------
    def boards(s,c,t):
        r=rnd(t)
        if r and TOT[r]<TOT[r-1] and t>=FL[r][2]+B1+.06 and not any(a-.16<=t<b for a,b,*_ in s.BD):
            x0,y0,x1,y1=ZONE["T" if COIN[r]=="H" else "H"]; k=pop(t,FL[r][2]+B1+.06,.2,.3); a_=max(0.,min(1.,(FL[r+1][0]+.10-t)/.12)) if r+1 in FL else 1.; c.save(); c.translate((x0+x1)/2,(y0+78+y1)/2); c.rotate(-8); c.scale(k,k); rr(c,-236,-84,472,168,30,"#FF2A3C",.30*a_,9.); text(c,"EATEN!",0,42,118,"#FF5A6E",.55*a_,900); c.restore()
        for a,b,f,side,kw in s.BD:
            if a<=t<b: u=min(1.,(t-a)/.16); x0,y0,x1,y1=ZONE[side]; c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0+4,y0+78,x1-4,y1-4),26,26),skia.ClipOp.kIntersect,True); c.translate((x0+x1)/2,(y0+78+y1)/2); k=ease(u); c.scale(.9+.1*k,.9+.1*k); b-t<.14 and c.scale(max(.01,(b-t)/.14),max(.01,(b-t)/.14)); f(s,c,t,a,b,**kw); c.restore()
    def board(s,r,t0,t1,f,/,**kw):
        """a board on the side that has lost round r, between t0 and t1 (in a box 696 x 696 around 0,0)"""
        s.BD.append((max(t0,FL[r][2]+B1+.06),min(t1,FL[r+1][0]+.02 if r+1 in FL else 1e9),f,"T" if COIN[r]=="H" else "H",kw))
def BITE(t): return B1
def hop16(t): return abs(math.sin(PI*t/BEAT))
def bits(k,n=34):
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
# --- what can stand on a board (drawn around 0,0; free room 650 x 640) ----------------------------------------------------------
def head(c,t,a,tx,y=-292.,sz=62.,col="#FFFFFF",w=640.): labf(c,tx,0,y,fit(tx,sz,900,w),col,pop(t,a+.02,.2,.3))
def b_out(s,c,t,a,b,r=0,foot=None,hi=(),title=None,step=None,big_=None):
    """who went out in this round"""
    L=OUTR[r]; n=len(L); head(c,t,a,title or f"OUT IN ROUND {r}",col="#FF8A98"); y1=262 if foot else 316; G=s.places(("out",r,foot is None,big_),lambda: gridf(L,(-322,-238,322,y1),.24,.10)); d=step if step is not None else min(.06,.7/max(1,n))
    for j,i in enumerate(L):
        x,y,w=G[i]; k=pop(t,a+.10+j*d,.18,.3)
        if k<=0: continue
        h=CC9[i] in hi; z=k*(1+.06*h*math.sin(t*7)); c.save(); c.translate(x,y); c.scale(z,z); cardf(c,CC9[i],0,0,w,1.,0,.0,GOLD if h else None,max(3.,w*.03)); crs(c,w*.42,-w*.30,max(8.,w*.13)); f=fit(UP9[i],w*.19,900,w*1.04); text(c,UP9[i],0,w*.375+w*.20,f,"#FFFFFF" if not h else GOLD,1,900,out=f*.10); c.restore()
    foot and labf(c,foot,0,300,fit(foot,42,900,630),GOLD,pop(t,a+.25+n*d,.2,.3))
def b_big(s,c,t,a,b,L=(),pic=None,py=0.):
    """some lines: (text, size, colour, y, second)"""
    pic and pic(s,c,t,a)
    for tx,sz,col,y,t0 in L: labf(c,tx,0,y,fit(tx,sz,900,640),col,pop(t,t0,.2,.3))
