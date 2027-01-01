"""x06, part 3: everything that lies on top of the battle: who is left, the five biggest, all 195 flags, the last bites, the two players with their bets"""
from stage import *
GOLD="#FFC83D"; RED="#FF4D5E"; GREEN="#39D98A"; INK="#0A1030"; CYAN="#7FE3FF"
ABC=sorted(range(N_),key=lambda i:NAME[i].replace("São","Sao")); CELL={i:(n%13,n//13) for n,i in enumerate(ABC)}
def chip(c,i,x,y,r,a=1.,ring=None):
    """a small round flag"""
    im=flagim(i); z=skia.Path().addCircle(x,y,r); c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True); w,h=im.width(),im.height(); k=2*r/min(w,h); c.drawImageRect(im,skia.Rect.MakeXYWH(x-w*k/2,y-h*k/2,w*k,h*k),SP,skia.Paint(Alphaf=a)); c.restore(); c.drawCircle(x,y,r,P(ring or "#FFFFFF",a*(1 if ring else .55),max(1.2,r*(.16 if ring else .07))))
def rflag(c,i,x,y,w,h,a=1.,rad_=3.):
    """a small flag with round corners, its middle at x,y"""
    im=flagim(i); r=skia.Rect.MakeXYWH(x-w/2,y-h/2,w,h); iw,ih=im.width(),im.height(); k=max(w/iw,h/ih); sw,sh=w/k,h/k; c.save(); c.clipRRect(skia.RRect.MakeRectXY(r,rad_,rad_),skia.ClipOp.kIntersect,True); c.drawImageRect(im,skia.Rect.MakeXYWH((iw-sw)/2,(ih-sh)/2,sw,sh),r,SP,skia.Paint(Alphaf=a)); c.restore()
def cross(c,x,y,r,a=1.,w=3.,col=RED): p=P(col,a,w); c.drawLine(x-r,y-r,x+r,y+r,p); c.drawLine(x+r,y-r,x-r,y+r,p)
TITLE={1:("ROUND 1","ALL EQUAL"),2:("ROUND 2","LAND"),3:("ROUND 3","PEOPLE"),4:("ROUND 4","MONEY"),5:("ROUND 5","UPSIDE DOWN")}
class Hud:
    BW,BH,CW,CH=34*13+20,0,34,25
    def __init__(s,B): s.B=B; s._s=None; s.feed=s.pick(); s.BX=1920-28-13*s.CW; s.BY=34
    def pick(s):
        """the bites that the list shows: at most one in .42 s, the biggest of them"""
        o=[]; L=sorted(s.B.ev,key=lambda e:e.f); t=-9.
        for e in L:
            v=e.mb+(.2 if e.left<30 else 0)
            if o and e.f-o[-1][0]<.42:
                if v>o[-1][2]: o[-1]=(o[-1][0],e,v)
            else: o.append((e.f,e,v))
        return [(f,e) for f,e,_ in o]
    def board(s,c,t,a=1.):
        """all flags, in the order of the alphabet; who is out gets dark and crossed"""
        B=s.B; n=B.left(t); m=c.getTotalMatrix().getScaleX(); key=(n,round(m,3)); w,h=13*s.CW,15*s.CH
        if s._s is None or s._s[0]!=key:
            q=surf(int(w*m)+4,int(h*m)+4); g=q.getCanvas(); g.clear(skia.ColorTRANSPARENT); g.scale(m,m)
            for i,(x,y) in CELL.items():
                X,Y=x*s.CW+s.CW/2,y*s.CH+s.CH/2; out=B.dead[i]<=t; rflag(g,i,X,Y,s.CW-5,s.CH-5,.17 if out else 1.)
                if out: cross(g,X,Y,5.2,.60,2.0)
            s._s=(key,q.makeImageSnapshot())
        rr(c,s.BX-10,s.BY-10,w+20,h+20,14,INK,.74*a); c.drawImageRect(s._s[1],skia.Rect.MakeWH((int(w*m)+4),(int(h*m)+4)),skia.Rect.MakeXYWH(s.BX,s.BY,(int(w*m)+4)/m,(int(h*m)+4)/m),SP,skia.Paint(Alphaf=a))
        for e in B.ev:      # the one that goes out right now
            u=(t-e.f)/.55
            if 0<=u<1: x,y=CELL[e.b]; X,Y=s.BX+x*s.CW+s.CW/2,s.BY+y*s.CH+s.CH/2; k=1+.9*(1-u)**2; rflag(c,e.b,X,Y,(s.CW-5)*k,(s.CH-5)*k,a*(1-u)); c.drawRoundRect(skia.Rect.MakeXYWH(X-s.CW*.5*k,Y-s.CH*.5*k,s.CW*k,s.CH*k),5,5,P(RED,a*(1-u),3)); cross(c,X,Y,5.5*k,a,2.4)
    def mark(s,c,t,i,col=GOLD,a=1.):
        x,y=CELL[i]; X,Y=s.BX+x*s.CW+s.CW/2,s.BY+y*s.CH+s.CH/2; k=1+.10*math.sin(t*7); c.drawRoundRect(skia.Rect.MakeXYWH(X-s.CW*.56*k,Y-s.CH*.60*k,s.CW*1.12*k,s.CH*1.20*k),6,6,P(col,a,3.4))
    def bites(s,c,t,a=1.,rows=5):
        """who ate whom"""
        y0=s.BY+15*s.CH+44; X1=1920-28; L=[(f,e) for f,e in s.feed if f<=t<f+3.6]; L=L[::-1][:rows]; off=0.
        for j,(f,e) in enumerate(L):
            u=t-f; off+=0 if j else 1-min(1.,u/.16); y=y0+(j-off+ (0 if j else 0))*40+ (0 if j else 0); al_=a*min(1.,u/.10)*min(1.,(f+3.6-t)/.5)*(1-.12*j); sz=25; nb=SN[e.b]; w2=tw(nb,sz,800); x=X1; text(c,nb,x-w2/2,y+9,sz,"#FFFFFF",al_*.92,800); rflag(c,e.b,x-w2-24,y,32,24,al_); x-=w2+48
            if e.kind==0: w=tw("ate",21,700); text(c,"ate",x-w/2-6,y+8,21,"#FF9A8A",al_,700); x-=w+14; na=SN[e.a]; w1=tw(na,sz,800); rflag(c,e.a,x-18,y,32,24,al_); text(c,na,x-42-w1/2,y+9,sz,GOLD,al_,800)
            else: q="The sun ate" if e.kind==1 else "Lost in space:"; w=tw(q,23,800); text(c,q,x-w/2-4,y+8,23,"#FFD36A",al_,800)
    def five(s,c,t,a=1.,x0=34,y0=150):
        """the five biggest"""
        B=s.B; L=B.top(t); W_=330
        for r,j,m in L:
            if m<=0: continue
            y=y0+r*50; al_=a*min(1.,max(0.,(4.9-r)*2.5)); n=SN[j]; rr(c,x0,y-20,W_,42,12,INK,.50*al_); w=max(6.,(W_-4)*min(1.,m/.55)**.62); rr(c,x0+2,y-18,w,38,10,vivid()[j],.42*al_); chip(c,j,x0+24,y+1,16,al_); f=fit(n,26,800,180); text(c,n,x0+50,y+10,f,"#FFFFFF",al_,800,"l"); text(c,f"{m*100:.0f}%" if m>=.0995 else f"{m*100:.1f}%",x0+W_-12,y+10,26,GOLD,al_,800,"r")
    def count(s,c,t,a=1.,y=86):
        n=s.B.left(t); i=int(np.searchsorted(s.B.left_,t,side="right")); u=t-(s.B.left_[i-1] if i else -9); k=1+.10*math.exp(-u*9)*(1 if n<60 else .4); c.save(); c.translate(900,y); c.scale(k,k); f=str(n); w=tw(f,84,900); w2=tw("LEFT" if n>1 else "WINS!",40,800); X=-(w+14+w2)/2; text(c,f,X+w/2,0,84,GOLD,a,900); text(c,"LEFT",X+w+14+w2/2,-2,40,"#FFFFFF",a,800); c.restore()
    def badge(s,c,a=1.,x=34,y=34):
        A_,B_=TITLE[s.B.n]; text(c,A_,x+2,y+26,28,CYAN,a,800,"l"); text(c,B_,x,y+74,fit(B_,50,900,330),"#FFFFFF",a,900,"l")
# --- the two players ------------------------------------------------------------------
class Duo:
    """Gut on the left, Math on the right; bets = [(from second, flag or text, note)] for each, score = [(from second, gut, math)]"""
    def __init__(s,bets,score,acts=()): s.bets=bets; s.score=score; s.acts=acts
    def pts(s,t):
        a=[q for q in s.score if q[0]<=t]; return (a[-1][1],a[-1][2],t-a[-1][0]) if a else (0,0,99.)
    def act(s,who,t,k):
        """a gesture at this moment: arms, cheer, shock, jump, point"""
        v=0.
        for w,g,a,b,h in s.acts:
            if w==who and g==k and a-.15<t<b+.2: v=max(v,h*float(sm(t,a-.15,.18))*(1-float(sm(t,b,.2))))
        return v
    def draw(s,c,t,z=0.,a=1.,pan=0.,dead=None,tag=True):
        """z 0: small in the corners … 1: big; dead(flag) = when a country is out"""
        h=225+235*z; yb=1074+34*z; xg,xm=128+150*z,1792-150*z; G=lips(t,"G"); M=lips(t,"M"); gk=talking(t,"G"); mk=talking(t,"M"); g1,m1,du=s.pts(t); A=lambda w,k: s.act(w,t,k)
        sg,sm_=A("G","shock"),A("M","shock"); cg,cm=A("G","cheer"),A("M","cheer"); sad=A("G","sad"); jmp=.10*abs(math.sin(t*9))*max(cg,0)
        gut(c,xg+ (4*math.sin(t*31) if sad>.5 else 0),yb,h*(1+.03*(G>.05)),t,say=G,mood=-1. if sad>.3 or sg>.4 else 1.,brow=-.9 if sad>.3 or sg>.4 else (.35 if gk else .0),look=(.8,.35) if not mk else (1.,.1),arms=max(A("G","arms"),.55*(G>.25)),jump=jmp,shock=sg,cheer=cg)
        mth(c,xm,yb,h*(1+.03*(M>.05)),t,say=M,mood=-1. if sm_>.4 else .8,look=(-.8,.35) if not gk else (-1.,.1),arms=A("M","arms"),jump=.08*abs(math.sin(t*9))*cm,shock=sm_,cheer=cm,point=A("M","point"))
        if tag:
            for x,n,p,col,sd in((xg,"GUT",g1,"#FB8A34",1),(xm,"MATH",m1,"#5AA0FF",-1)):
                k=1+.5*math.exp(-du*3)*(du<2 and p>0 and (p!=s.before(t,sd))); X=x+sd*(h*.60+62); sz=30+10*z; w=max(tw(n,sz,900),60)+30; y0=972-16*z; rr(c,X-w/2,y0,w,92+14*z,16,INK,.66*a); text(c,n,X,y0+sz*1.08,sz,col,a,900); c.save(); c.translate(X,y0+78+12*z); c.scale(k,k); text(c,str(p),0,0,50+8*z,"#FFFFFF",a,900); c.restore()
        for who,x,sd in(("G",xg,1),("M",xm,-1)):
            L=[q for q in s.bets.get(who,()) if q[0]<=t]
            if not L: continue
            t0,f,note=L[-1]; u=t-t0
            if f is None: continue
            k=min(1.,u/.25); k=k*(1+.25*math.sin(k*PI)); r=(31+13*z)*k; X,Y=x+sd*(h*.60+62),972-16*z-r-16
            if isinstance(f,int):
                d=dead(f) if dead else 1e9; out=t>=d; chip(c,f,X,Y,r,a*(.35 if out else 1.),ring=RED if out or note=="not" else "#FB8A34" if who=="G" else "#5AA0FF"); (out or note=="not") and cross(c,X,Y,r*.62,a,6.)
            else: text(c,f,X,Y+12,30*k,"#FFFFFF",a,900)
    def before(s,t,sd):
        a=[q for q in s.score if q[0]<=t]; return (a[-2][1] if sd>0 else a[-2][2]) if len(a)>1 else 0
def says(c,t,keys,x,y,sz=36,mx=17):
    """what Gut says, in a speech bubble"""
    k=talking(t,"G",.02,.30)
    if k is None or k in keys: return
    a=AT[k]; u=t-a; v=Z_(k)+.30-t; g=min(1.,max(0.,u/.14)); g=g*(1+.18*math.sin(g*PI)); al_=min(1.,v/.15); q=LINE[k][3]; W_=q.split(); L=[""]
    for w in W_:
        if len(L[-1])+len(w)>mx and L[-1]: L.append("")
        L[-1]=(L[-1]+" "+w).strip()
    bubble(c,"|".join(L),x,y,sz,max(0.,al_),g)
def big(c,tx,x,y,sz,t,t0,t1,col="#FFFFFF",w=900,pop_=.22,rot=0.):
    """a word that jumps in and out"""
    if not t0<=t<t1: return
    u=min(1.,(t-t0)/pop_); k=u*(1+.35*math.sin(u*PI)); a=min(1.,(t1-t)/.15); c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); text(c,tx,0,sz*.35,sz,col,a,w); c.restore()
