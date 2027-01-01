"""x07, part 3: what is always there (the grid of planets, the belt into Bob's mouth, the rule cards, the questions, Bob, Gut and Math on the right, the line on top)"""
from world7 import *
WLD=World()
RT={1:("NO SEA?","sea"),2:("YOU DRIVE|ON THE LEFT?","left"),3:("A KING OR|A QUEEN?","king"),4:("ON THE|EQUATOR?","equator"),5:("YOU PAY|WITH EUROS?","euro"),6:("A STAR ON|YOUR FLAG?","star"),7:("AN “A” IN|YOUR NAME?","a"),8:("ONLY|STRIPES?","stripes"),9:("THE SMALLER|PYRAMID?","pyramid")}
SHORTR={1:"NO SEA",2:"DRIVES ON THE LEFT",3:"KING OR QUEEN",4:"ON THE EQUATOR",5:"PAYS WITH EUROS",6:"STAR ON THE FLAG",7:"“A” IN THE NAME",8:"ONLY STRIPES",9:"SMALLER PYRAMID"}
PICK=[("ch",W("o4","Switzerland")),("jp",W("a13","Japan")),("be",W("b13","Belgium")),("br",W("c14","Brazil")),("it",W("d10","Italy")),("us",W("e10","The United")),("kr",W("f15","South")),("pe",W("g11","Peru")),("eg",W("h9","Egypt"))]
QU={1:("HOW MANY COUNTRIES HAVE NO SEA?",("14","24","44"),2,"a2","a3"),2:("HOW MANY PEOPLE LIVE THERE?",("1 IN 3","1 IN 10","1 IN 30"),0,"b3","b4"),3:("WHO HAS A KING?",("pt","ca","gr"),1,"c2","c3"),4:("THE EQUATOR RUNS THROUGH|EQUATORIAL GUINEA",("TRUE","FALSE"),1,"d2","d3"),5:("EUROS, BUT NOT IN THE EU?",("no","is","me"),2,"e3","e4"),6:("HOW MANY FLAGS HAVE A STAR?",("20","40","70"),2,"f5","f6"),7:("HOW MANY NAMES HAVE NO “A”?",("30","60","90"),0,"g2","g3"),9:("WHERE IS THE BIGGEST PYRAMID?",("eg","mx"),1,"i3","i4")}
def icon(c,k,x,y,r,a=1.,col="#FFFFFF"):
    """a small sign for every rule"""
    p=lambda w=.16: P(col,a,r*w)
    if k=="sea": [c.drawPath(skia.Path().moveTo(x-.75*r,y+q*r).cubicTo(x-.4*r,y+(q-.38)*r,x-.3*r,y+(q-.38)*r,x,y+q*r).cubicTo(x+.3*r,y+(q+.38)*r,x+.4*r,y+(q+.38)*r,x+.75*r,y+q*r),p()) for q in(-.25,.25)]; c.drawLine(x-.65*r,y+.7*r,x+.65*r,y-.7*r,P(RED,a,r*.18))
    elif k=="left": c.drawPath(skia.Path().moveTo(x+.55*r,y+.65*r).lineTo(x+.55*r,y).quadTo(x+.55*r,y-.35*r,x+.15*r,y-.35*r).lineTo(x-.55*r,y-.35*r),p(.2)); c.drawPath(skia.Path().moveTo(x-.2*r,y-.75*r).lineTo(x-.62*r,y-.35*r).lineTo(x-.2*r,y+.05*r),p(.2))
    elif k=="king": c.save(); c.translate(x,y+.55*r); c.scale(r*1.25,r*1.25); c.drawPath(skia.Path().moveTo(-.5,0).lineTo(-.56,-.62).lineTo(-.24,-.30).lineTo(0,-.80).lineTo(.24,-.30).lineTo(.56,-.62).lineTo(.5,0).close(),P(col,a)); c.restore()
    elif k=="equator": c.drawCircle(x,y,.72*r,p(.14)); c.drawLine(x-.98*r,y,x+.98*r,y,P(RED,a,r*.2))
    elif k=="euro": text(c,"€",x,y+.55*r,r*1.6,col,a,900)
    elif k=="star": z=skia.Path(); [(z.lineTo if i else z.moveTo)(x+r*.9*(1 if i%2==0 else .40)*math.sin(i*PI/5),y-r*.9*(1 if i%2==0 else .40)*math.cos(i*PI/5)) for i in range(10)]; z.close(); c.drawPath(z,P(col,a))
    elif k=="a": text(c,"A",x,y+.58*r,r*1.65,col,a,900)
    elif k=="stripes": [c.drawRect(skia.Rect.MakeXYWH(x-.75*r+i*.5*r,y-.55*r,.5*r,1.1*r),P(q,a)) for i,q in enumerate(("#FF6A5E","#FFFFFF","#6FA8FF"))]
    elif k=="pyramid": c.drawPath(skia.Path().moveTo(x,y-.75*r).lineTo(x+.85*r,y+.6*r).lineTo(x-.85*r,y+.6*r).close(),P(col,a)); c.drawPath(skia.Path().moveTo(x,y-.75*r).lineTo(x+.85*r,y+.6*r).lineTo(x+.15*r,y+.6*r).close(),P("#000000",.25*a))
def rnd(t):
    """number of the round at second t, 0 before, 10 at the end"""
    s=next((k for k,a in TS.items() if a<=t<TE[k]),"end"); return 0 if s=="open" else 10 if s=="end" else int(s[1])
_SPR={}
def small(c,i,x,y,R,roll=0.,a=1.,ex=1.):
    """a small flag ball: the shader draws it once for every size, then it is only moved and turned (20 times faster)"""
    r=R*abs(c.getTotalMatrix().getScaleX()); k=max(18,int(math.ceil(math.log(max(8.,r))/math.log(1.13)))); q=_SPR.get((i,k))
    if q is None: z=1.13**k; n=int(2*z+8); g=surf(n,n); h=g.getCanvas(); h.clear(skia.ColorTRANSPARENT); flag(h,flagim(i),n/2,n/2,z,0.,0.,.14,1.,.8); q=_SPR[i,k]=(g.makeImageSnapshot().withDefaultMipmaps(),z,n)
    im,z,n=q; m=n/2*R/z; p=skia.Paint(AntiAlias=True,Alphaf=a); ex!=1. and p.setColorFilter(skia.ColorFilters.Blend(skia.Color4f(min(1.,ex),min(1.,ex),min(1.,ex),1.).toColor(),skia.BlendMode.kModulate)); c.save(); c.translate(x,y); c.rotate(math.degrees(roll)); c.drawImageRect(im,skia.Rect.MakeLTRB(-m,-m,m,m),SP,p); c.restore()
SMALL=56.
class Show:
    COL=(1683.,262.); BIG=(1330.,505.)
    def setup(s): s.sky=Sky(9); s._bg={}; lips(0,"M")
    # --- background: painted once for every size of picture, drifting slowly
    def back(s,c,t,k=0):
        m=c.getTotalMatrix().getScaleX(); key=(round(m,3),k)
        if key not in s._bg: q=surf(int(2040*m),int(1080*m)); g=q.getCanvas(); g.scale(m,m); g.clear(0xFF070B22); g.scale(2040/1920,1); s.sky.draw(g,3.+k*7,k*300.,(("#070A24","#111A4E","#2A2268"),("#0B0718","#2A1038","#471B4E"))[k],(("#4B3BC9","#B23E9A","#1E7FC9"),("#FF7A3C","#B23E9A","#6A3BFF"))[k]); s._bg[key]=q.makeImageSnapshot()
        x=-60+56*math.sin(t*.021); c.drawImageRect(s._bg[key],skia.Rect.MakeXYWH(x,0,2040,1080),skia.SamplingOptions(skia.FilterMode.kLinear))
    # --- the grid ---------------------------------------------------------------------
    def spot(s,i,t):
        """place, radius, size of the name of planet i in the grid at second t"""
        k=0
        for n in range(9):
            if t>=RG[n] and i in POS[n+1]: k=n+1
        x,y=POS[k][i]; R,f=LAY[k][1],LAY[k][2]
        if k and t<RG[k-1]+1.25: u=float(sm(t,RG[k-1]+.10+.30*(SURV[k].index(i)/max(1,len(SURV[k])-1)),.72)); x0,y0=POS[k-1][i]; x,y,R,f=x0+(x-x0)*u,y0+(y-y0)*u-60*math.sin(u*PI)*(1-R/200),LAY[k-1][1]+(R-LAY[k-1][1])*u,LAY[k-1][2]+(f-LAY[k-1][2])*u
        return x,y,R,f
    def ball(s,c,i,x,y,R,t,a=1.,face_=0,say=0.,mood=.7,look=(0,0),fear=0.,roll=0.):
        ph=i*1.7; rl=roll+.06*math.sin(t*.9+ph); small(c,i,x,y,R,rl,a) if R<=SMALL else flag(c,flagim(i),x,y,R,roll=rl,yaw=.22*math.sin(t*.7+ph)*float(sm(R,SMALL,26.)),pitch=.14,al=a,vn=.8)
        if face_: face(c,x,y,R,look=look,mood=mood-1.9*fear,brow=fear*.9,say=max(say,.55*fear),blink=1. if (t+ph)%3.9<.11 and fear<.3 else 0.,big=1.+.28*fear,al=a)
    def lbl(s,c,i,x,y,R,f,a=1.,w=None,col="#FFFFFF"):
        n=SN[i] if f<24 else NAME[i]; w=w or R*2.25; z=fit(n,f,800,w); text(c,n,x,y+R+f*1.02,z,col,a,800)
    def grid(s,c,t,a=1.,hot=0.,gone=(),names=1.,mark=None):
        """all planets that are still there. hot 0…1: the ones that this round takes tremble and glow red"""
        n=rnd(t); lost=set(GONE[n-1]) if 1<=n<=9 else set()
        for i in ABC:
            if DEAD[i]<=t or i in gone: continue
            x,y,R,f=s.spot(i,t); h=hot if i in lost else 0.
            if h>0: x+=2.6*h*math.sin(t*47+i*3); y+=2.0*h*math.cos(t*41+i*5); c.drawCircle(x,y,R*1.13,P(RED,a*h*(.75+.25*math.sin(t*9)),max(2.5,R*.11)))
            big_=R>46; s.ball(c,i,x,y,R,t,a*(1-.35*hot if hot and i not in lost else 1.),face_=(h>.3 or big_),fear=h,look=(.9,.25) if h else (.3*math.sin(t*.8+i),.1))
            names and s.lbl(c,i,x,y,R,f,a*names*(.95 if not hot or i in lost else .45),w=None if R>60 else R*2.28)
            if mark and i in mark: q=mark[i]; c.drawCircle(x,y,R*(1.16+.04*math.sin(t*8)),P(q,a,max(3.,R*.10)))
    # --- the belt ---------------------------------------------------------------------
    def beltway(s,c,t,mouth):
        b=BELT[rnd(t)]; u=t-b.a; dim=1-.72*float(sm(t,b.a+.5,.4)); hot=float(sm(t,b.a,.25)); lost=set(b.L)
        for i in ABC:      # those who stay, in the background
            if DEAD[i]<=t or i in lost: continue
            x,y,R,f=s.spot(i,t); s.ball(c,i,x,y,R,t,dim,face_=R>46,look=(.8,.1),fear=.35); s.lbl(c,i,x,y,R,f,.9*dim,w=None if R>60 else R*2.28)
        Q=[]
        for j,i in enumerate(b.L):
            if b.T[j]<=t: continue
            x,y,R,st_,th,w,m=b.at(j,t,mouth)
            if m<=0: x+=2.4*hot*math.sin(t*47+i*3); y+=1.8*hot*math.cos(t*41+i*5); c.drawCircle(x,y,R*1.13,P(RED,hot*(.75+.25*math.sin(t*9)),max(2.5,R*.11))); s.ball(c,i,x,y,R,t,1.,face_=1,fear=hot,look=(.9,.2)); s.lbl(c,i,x,y,R,LAY[b.n-1][2],.95)
            else: Q.append((w,j,i,x,y,R,st_,th,m))
        for w,j,i,x,y,R,st_,th,m in sorted(Q):
            c.save(); c.translate(x,y); c.rotate(math.degrees(th)); c.scale(st_,1/st_**.62); c.rotate(-math.degrees(th)); flag(c,flagim(i),0,0,R,roll=.5*w*w+.05*math.sin(t*3+i)*m+.06*math.sin(t*.9+i*1.7)*(1-m),yaw=.25*math.sin(t*1.3+i)*(1-w)*m,pitch=.14,vn=.9); face(c,0,0,R,look=(1.,.35),mood=-1.2,brow=.9,say=.35+.65*w,big=1.16+.2*w); c.restore()
            if w<.45:
                n=NAME[i]; L=[n]
                if len(n)>17 and " " in n: q=n.split(" "); k=min(range(1,len(q)),key=lambda k:abs(len(" ".join(q[:k]))-len(n)/2)); L=[" ".join(q[:k])," ".join(q[k:])]
                f=(33. if b.lanes==2 else 42.)*(.5+.5*m); al_=m*(1-w/.45); wd=(GAP if b.lanes==2 else 290.)*.97
                for r,q in enumerate(L): z=fit(q,f,900,wd); text(c,q,x+1.5,y+R+f*(1.06+1.0*r)+2.5,z,"#050818",.8*al_,900); text(c,q,x,y+R+f*(1.06+1.0*r),z,"#FFFFFF",al_,900)
        for d,i,_ in BITES[max(0,int(np.searchsorted(BT,t))-6):int(np.searchsorted(BT,t))]:      # crumbs in the colors of the flag
            v=t-d
            if v>.55: continue
            rg=np.random.default_rng(i); col=vivid()[i]
            for k in range(9): g=rg.uniform(0,6.28); q=rg.uniform(60,210)*(1-(1-v/.55)**2); c.drawCircle(mouth[0]+q*math.cos(g),mouth[1]+20+q*math.sin(g)*.7+150*v*v,7*(1-v/.55)+1,P((col,"#FFFFFF","#FFC98A")[k%3],(1-v/.55)))
    # --- the line on top ----------------------------------------------------------------
    def topline(s,c,t,a=1.):
        n=rnd(t)
        if not 1<=n<=9: return
        ru,_=st("rule",f"r{n}"); ren=RG[n-1]; rule=float(sm(t,_-.05,.25))
        if rule>0: panel(c,26,22,70+34+tw(SHORTR[n],40,900)+26,76,a*rule,20,ba=.72); rr(c,34,30,60,60,14,GOLD,a*rule); icon(c,RT[n][1],64,60,23,a*rule,INK); text(c,SHORTR[n],112,75,40,"#FFFFFF",a*rule,900,"l")
        L=left(t); i=int(np.searchsorted(BT,t,side="right")); u=t-(BT[i-1] if i else -9); k=1+.16*math.exp(-u*10); tx=str(L); f=66; w1,w2=tw(tx,f,900),tw("LEFT",34,800); X=1432-w2-12-w1/2; c.save(); c.translate(X,60); c.scale(k,k); text(c,tx,0,f*.35,f,GOLD,a,900); c.restore(); text(c,"LEFT",1432-w2/2,82,34,"#FFFFFF",a,800)
    # --- the right side -----------------------------------------------------------------
    def bobat(s,t):
        """place and size of Bob: in his corner, or big when he reads out a rule"""
        r0=76+44*math.sqrt(min(1.,(N_-left(t))/N_)); z=0.
        for n in range(1,10): a,b=st("rule",f"r{n}"); z=max(z,float(sm(t,a-.02,.42))*(1-float(sm(t,b-.10,.45))))
        x=s.COL[0]+(s.BIG[0]-s.COL[0])*z; y=s.COL[1]+(s.BIG[1]-s.COL[1])*z; return x,y,r0+(262-r0)*z,z
    def drawbob(s,c,t,x,y,R,**k):
        B=max(lips(t,"B"),burp(t)); g=gulp(t); n=rnd(t); d=dict(look=(-.9,-.35),say=B,gulp=1.05*g,smile=1.,brow=.45*min(1.,g+B),lid=.10*(1-g),big=1.1+.12*g,tools=0.); d.update(k); bob(c,x,y,R,t,**d); [big(c,"BURP!",x-R*.1,y+R*1.28,R*.46,t,a,a+d+.22,ORG,rot=-7) for a,d,_ in BURP if a<=t<a+d+.22]
    def duo(s,c,t,a=1.,x0=1558.,x1=1806.,y=1060.,h=232.,cards=True):
        G,M=lips(t,"G"),lips(t,"M"); gk,mk=talking(t,"G"),talking(t,"M"); pk=[q for q in PICK if q[1]<=t]; cur=pk[-1] if pk else None; d=DEAD[IX[cur[0]]] if cur else 1e9; sad=0. if not cur else float(sm(t,d-.9,.3))*(1-(float(sm(t,PICK[len(pk)][1],.2)) if len(pk)<9 else 0.)); new=max(0.,1-(t-cur[1])/1.1) if cur else 0.
        gut(c,x0+(3.5*math.sin(t*31) if sad>.5 and t<d+1.2 else 0),y,h*(1+.03*(G>.05)),t,say=G,mood=-1. if sad>.4 else 1.,brow=-.9 if sad>.4 else .3*(gk is not None),look=(.3,.9) if gk is None else (.5,.3),arms=max(.55*(G>.25),.9*(0<t-d<1.)),jump=.10*abs(math.sin(t*9))*new,cheer=new,shock=.8*(abs(t-d+.3)<.6))
        mth(c,x1,y,h*(1+.03*(M>.05)),t,say=M,mood=.8,look=(-.4,.8) if mk is None else (-.5,.25),point=.8*(M>.2 and (t%5)<2.5))
        if cards and cur:
            u=min(1.,(t-cur[1])/.25); k=u*(1+.3*math.sin(u*PI)); X,Y=x0,y-h-96; out=t>=d; c.save(); c.translate(X,Y); c.scale(k,k); chip(c,IX[cur[0]],0,0,50,a*(.45 if out else 1.),ring=RED if out else "#FB8A34"); out and cross(c,0,0,32,a,9.); text(c,SN[IX[cur[0]]],0,84,fit(SN[IX[cur[0]]],26,800,210),"#FFFFFF" if not out else "#FF9AA4",a,800); c.restore()
        if cards and t>=W("o5","The name",-.1) and t<TS["end"]: u=min(1.,(t-W("o5","The name",-.1))/.3); env(c,x1,y-h-92,128*u*(1+.25*math.sin(u*PI)),t,0.,a,rot=3*math.sin(t*1.7))
    def says(s,c,t,x=1508.,y=872.,sz=34,mx=18,side=-1,keys=()):
        k=talking(t,"G",.02,.30)
        if k is None or k in keys: return
        u=t-AT[k]; v=Z_(k)+.30-t; g=min(1.,max(0.,u/.14)); g*=1+.18*math.sin(g*PI); L=[""]
        for w in LINE[k][3].split():
            if len(L[-1])+len(w)>mx and L[-1]: L.append("")
            L[-1]=(L[-1]+" "+w).strip()
        bubble(c,"|".join(L),x,y,sz,max(0.,min(1.,v/.15)),g,side=side)
    def column(s,c,t,a=1.):
        x,y,R,z=s.bobat(t); s.drawbob(c,t,x,y,R,tools=z,look=(-.9,-.35) if z<.5 else (-.25,.05)); s.duo(c,t,a*1.)
    # --- a rule ------------------------------------------------------------------------
    def rulecard(s,c,t,n):
        a,b=st("rule",f"r{n}"); k={1:"a1",2:"b1",3:"c1",4:"d1",5:"e1",6:"f1",7:"g1",8:"h1",9:"i1"}[n]; out=b
        big(c,f"RULE {n}" if n<9 else "LAST RULE",90,250,74,t,AT[k]-.02,out,CYAN,al_="l"); L=RT[n][0].split("|"); ph={1:"You have",2:"You drive",3:"You have",4:"The equator",5:"You pay",6:"You have",7:"There's",8:"Your flag",9:"Who has"}[n]; t0=W(k,ph,-.02); sz=min(132.,132*760/max(tw(q,132,900) for q in L)); y=400. if len(L)==2 else 460.
        for i,q in enumerate(L): big(c,q,90,y+i*sz*1.06,sz,t,t0+.10*i,out,"#FFFFFF",al_="l")
        te=W(k,"I eat you",-.02); big(c,"I EAT YOU!",90,y+len(L)*sz*1.06+46,112,t,te,out,ORG,al_="l",rot=-2.)
    # --- a question --------------------------------------------------------------------
    def question(s,c,t,n):
        q_,O,ok,k,ka=QU[n]; a,b=st("ask",f"r{n}"); t0,t1=ask(f"r{n}"); al_=fade(t,a,b,.2,.2); panel(c,70,168,1320,850,al_,34); L=q_.split("|"); sz=min(66.,66*1200/max(tw(q,66,900) for q in L))
        for i,q in enumerate(L): big(c,q,730,268+i*sz*1.15-(20 if len(L)>1 else 0),sz,t,(W(k,{1:"How many",2:"So how",3:"Which",5:"Which",6:"How many",7:"Of all",9:"Guess"}.get(n,"True"))-.02),b,"#FFFFFF")
        m=len(O); w=(1240-36*(m-1))/m; h=360; y=430 if len(L)==1 else 470; right_=t>=AT[ka]; L3={1:("A:","B:","C:"),2:("A:","B:","C:"),3:("A:","B:","C:"),4:("True","false"),5:("A:","B:","C:"),6:("A:","B:","C:"),7:("A:","B:","C:"),9:("In Egypt","in Mexico")}[n]
        for j,o in enumerate(O):
            tj=W(k,L3[j],-.03); u=min(1.,max(0.,(t-tj)/.22))
            if u<=0: continue
            g=u*(1+.18*math.sin(u*PI)); good=right_ and j==ok; bad=right_ and j!=ok; g*=1+.07*good*math.exp(-3*(t-AT[ka])); X=110+j*(w+36)+w/2; c.save(); c.translate(X,y+h/2); c.scale(g,g); rr(c,-w/2,-h/2,w,h,30,"#1E8F5A" if good else "#26305F",al_*(.35 if bad else .96)); rr(c,-w/2,-h/2,w,h,30,GREEN if good else "#9FB0FF",al_*(.3 if bad else .9),5.); f=al_*(.35 if bad else 1.)
            if m==3: c.drawCircle(-w/2+52,-h/2+52,34,P(GOLD,f)); text(c,"ABC"[j],-w/2+52,-h/2+68,46,INK,f,900)
            if o in IX: card_flag(c,o,0,-26,min(250,w*.62),f); text(c,NAME[IX[o]],0,h/2-36,fit(NAME[IX[o]],50,900,w*.9),"#FFFFFF",f,900)
            else: text(c,o,0,44 if m==3 else 36,fit(o,126,900,w*.84),"#FFFFFF",f,900)
            c.restore()
            if good: check(c,X+w/2-50,y+40,26,1.,12.,"#FFFFFF")
        if t0<=t<t1:      # think!
            z=t1-t; d=int(math.ceil(z/((t1-t0)/3))); v=1-z/(t1-t0); X,Y=730,912; c.drawCircle(X,Y,64,P("#FFFFFF",.16,11)); c.drawArc(skia.Rect.MakeLTRB(X-64,Y-64,X+64,Y+64),-90,360*(1-v),False,P(GOLD,1,11)); e=1+.25*math.exp(-8*((t-t0)%((t1-t0)/3))); text(c,str(d),X,Y+27*e,76*e,"#FFFFFF",1,900)
        elif right_: big(c,"+1 POINT",730,912,64,t,AT[ka]+.15,b,GREEN,rot=-3)
