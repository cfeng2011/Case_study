"""Rounds about infinity. Same idea as rounds.py: one class per round, drawn in a 1080x1080 square, used as a Short and in the long quiz.
Many pictures are self-similar, so the camera can fall into them forever and always find the same thing again."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sims import *; from show import Round,CD,rich,Tm,tag,plain; from rounds import label; from endless_say import SAY as TXT
BLUE,VIO="#5B8DFF","#B07CFF"; PAL=(YEL,TEAL,RED,BLUE,VIO,"#8FD14F")
def lerp(a,b,u): return a+(b-a)*u
def face(c,x,y,r,hue,look=0,sad=False):
    """a round guest with two eyes"""
    if r<.7: return
    balls(c,[[x,y]],r,rain([hue],.66))
    if r>4:
        for q in(-1,1): X=x+q*r*.33+look*r*.08; c.drawCircle(X,y-r*.12,r*.21,P("#FFFFFF")); c.drawCircle(X+look*r*.08,y-r*.10,r*.105,P("#10162B"))
def arrow(c,x0,y0,x1,y1,col,a=1,w=7):
    c.drawLine(x0,y0,x1,y1,P(col,a,w)); g=math.atan2(y1-y0,x1-x0); [c.drawLine(x1,y1,x1-w*3.6*math.cos(g+q),y1-w*3.6*math.sin(g+q),P(col,a,w)) for q in(-.55,.55)]
# ---------------------------------------------------------------- 0.999…
class RNines(Round):
    name="0.999…"; ask="0.999… and it never stops.\n*Is it less than 1?*"; opts=("a bit less","exactly 1","no one knows"); ans=1; opt_at="Is that"; run=3.4; take="No last nine, *no gap.*"; take_at=("w","There is no last"); SAY=TXT["nines"]; hold={"a":.25,"x":1.7}
    disp=[("Zero point nine, nine, nine","0.999…"),("zero point three three three","0.333…")]
    def tie(s,T):
        s.T=T; q=[T.at("q",p,-.05) for p in("nine, nine, nine","nine, nine, and","nine, and the")]; s.on=q+[q[2]+.3+.17*i for i in range(60)]; w,l,b,x=T.at("w","you could zoom",-.15),T.at("w","There is no last",-.1),T.at("w","so there is no",.1),T.start("x")
        w=T.start("w")-.1; s.Z=[(T.cd-.3,0),(T.go,.95),(T.ans-.2,6.),(T.ans+.2,0),(w,0),(l,6.2),(b,10.),(b+.75,0),(x+99,0)]
    def zoom(s,t):
        for (a,x),(b,y) in zip(s.Z,s.Z[1:]):
            if a<=t<b: u=(t-a)/(b-a); return lerp(x,y,u*u*(3-2*u) if min(x,y)==0 or y==10 else u)
        return 0.
    def draw(s,c,t):
        T=s.T; z=s.zoom(t); x=T.start("x")-.1; pie=e(t,x,.35); a=1-pie
        if a>0:
            c.saveLayerAlpha(None,int(255*a)); Y0,Y1=430,720; k0=max(1,int(z)); rr(c,60,Y0,930,Y1-Y0,0,"#0D1428")
            for k in range(k0,k0+7):
                g=sm(t,s.on[min(59,k-1)],.22); l=990-900*10**(z-k+1); r=990-900*10**(z-k)
                if g<=0 or r-l<.4: continue
                L=max(60,l); R=l+(r-l)*g
                if R<=L: continue
                col=PAL[(k-1)%6]; c.drawRect(skia.Rect.MakeLTRB(L,Y0,R,Y1),P(col)); m=(L+min(R,r))/2; sz=min(230,(r-L)*.78); sz>9 and text(c,"9",m,(Y0+Y1)/2+sz*.35,sz,BG,g)
                lab="0."+"9"*k; w=tw(lab,34,600); g>.9 and r-l>110 and r-w/2>70 and r<985 and k<8 and text(c,lab,r,Y1+48,34,DIM,sm(r-l,110,60),600)
            c.drawRect(skia.Rect.MakeLTRB(60,Y0,990,Y1),P("#5870AD",.9,4,0)); c.drawLine(990,Y0-34,990,Y1+16,P(FG,1,8)); text(c,"1",990,Y0-52,70,FG); z<.4 and text(c,"0",90,Y1+52,44,DIM,1-z/.4,600)
            n=sum(t>=q for q in s.on); eq=pop(t,T.ans,.35); w1="0."+"9"*min(n,6)+("…" if n>6 else ""); big=150-22*max(0,min(1,eq)); W=tw(w1,big)+(tw(" = 1",big) if eq>0 else 0); X=540-W/2; text(c,w1,X,240,big,FG,1,800,"l"); eq>0 and text(c," = 1",X+tw(w1,big),240,big*min(1.15,eq),TEAL,1,800,"l")
            z>.5 and text(c,f"zoom × {10**int(z+.02):,}",300,Y1+140,60,YEL,sm(z,.5,.3)); one=e(t,T.ans+.15,.3)*(1-sm(t,T.start("w")-.1,.35)); one>0 and (c.drawRect(skia.Rect.MakeLTRB(60,Y0,990,Y1),P(TEAL,one)),text(c,"1",525,Y0+230,250+10*math.sin((t-T.ans)*5),BG,one)); q=e(t,T.at("q","Is that"),.3)*(1-sm(t,T.go+.5,.3))
            if q>0: b_=6*math.sin(t*7); text(c,"gap?",850,Y1+158,72,RED,q); arrow(c,895+b_,Y1+92+b_,980+b_*.4,Y1+18+b_*.4,RED,q)
            c.restore()
        if pie>0:
            c.saveLayerAlpha(None,int(255*pie)); f=[T.at("x","A third",-.1),T.at("x","Now take",.1),T.at("x","three times",.0)]; cx,cy,R=540,590,330; n=sum(t>=q for q in f); n+=n>2 and 0
            for i in range(3):
                g=pop(t,f[i],.4)
                if g>0: q=math.radians(-90+120*i+60); o=16*(1-sm(t,f[2]+.45,.4)); p=skia.Path(); p.moveTo(cx+o*math.cos(q),cy+o*math.sin(q)); p.arcTo(skia.Rect.MakeXYWH(cx-R*g+o*math.cos(q),cy-R*g+o*math.sin(q),2*R*g,2*R*g),-90+120*i,120,False); p.close(); c.drawPath(p,P(PAL[i])); text(c,"0.333…",cx+R*.60*math.cos(q),cy+R*.60*math.sin(q)+20,58*g,BG)
            w=("1/3 = 0.333…","2/3 = 0.666…","3/3 = 0.999…")[max(0,n-1)]; h=sm(t,f[2]+.5,.25); rich(c,w if h<.5 else "0.999… = *1*",540,200,104 if h<.5 else 130); c.drawCircle(cx,cy,R+12,P(FG,h,9)); c.restore()
    def sound(s):
        T=s.T; o=[(q,"mar",note(6+i%9),.5 if i<3 else .3,(i%5-2)/4) for i,q in enumerate(s.on) if q<T.cd]; last=0
        for f in range(int(T.go*60),int(T.start("x")*60)):
            k=int(s.zoom(f/60)+.02)
            if k!=last: o+=[(f/60,"mar",note(5+k*2),.5,0),(f/60,"mar",note(7+k*2),.35,.2)]; last=k
        return o+[(T.at("x",p,q),"bell",note(8+2*i),.4,(i-1)*.4) for i,(p,q) in enumerate((("A third",-.1),("Now take",.1),("three times",0)))]+[(T.at("x","three times")+.5,"bell",f,.4,0) for f in(659.25,880.,1318.5)]
# ---------------------------------------------------------------- the hotel that is always full
class RHotel(Round):
    name="The full hotel"; ask="Infinitely many rooms, all full.\n*Is there room for one more?*"; opts=("no","yes","if one leaves"); ans=1; opt_at="Is there"; run=.9; take="Full, and *always room*"; take_at=("x","Completely"); SAY=TXT["hotel"]; hold={"a":.75,"w":.3,"x":1.5}
    Q=.8; VX,VY=1050,480
    def tie(s,T): s.T=T; s.t1=T.at("a","Everyone",.05); s.t2=T.at("a","room one is",.25); s.t3=T.at("w","Everyone moves",.25); s.t4=T.at("x","Completely",-.05); s.tb=T.start("w")-.15
    def cam(s,t):
        T=s.T; b=T.at("q","and every single",.2); z=T.at("x","there's always",-.1); u=sm(t,T.q-.6,b-T.q+.6); k=13*(1-u)+(13*sm(t,z,T.end-z+.5) if t>z else 0); return s.Q**-k
    def at(s,n,Z): k=s.Q**(n-1)*Z; return s.VX-1000*k,k
    def guest(s,c,n,Z,hue,u=0,look=0):
        x,k=s.at(n,Z); r=62*k
        if r>.7 and x<1100 and x+200*k>-60: face(c,x+100*k,s.VY+226*k-r-math.sin(math.pi*u)*150*k,r,hue,look)
    def draw(s,c,t):
        T=s.T; Z=s.cam(t); V=(s.VX,s.VY); q=s.Q; n1=1+max(1,int(math.log(1.2/(200*Z))/math.log(q))); n0=max(1,int(1+math.log(1300/(1000*Z))/math.log(q))) if Z>1.3 else 1; hue=lambda g:(.02+.147*g)%1
        u1=[sm(t,s.t1+.012*i,.62) for i in range(80)]; u3=[sm(t,s.t3+.012*i,.8) for i in range(80)]; k1=Z; x0=s.VX-1000*Z
        p=skia.Path(); p.moveTo(x0-16,s.VY-330*Z); p.lineTo(*V); p.lineTo(x0-16,s.VY-270*Z); p.close(); c.drawPath(p,P("#C9503F")); p=skia.Path(); p.moveTo(x0-16,s.VY+226*Z); p.lineTo(*V); p.lineTo(x0-16,s.VY+256*Z); p.close(); c.drawPath(p,P("#39497F"))
        free1=s.t1+.55<t<s.t2+.55; odd=e(t,T.at("w","all the odd",-.1),.35)*(1-sm(t,s.t4+.35,.3))
        for n in range(n1,n0-1,-1):
            x,k=s.at(n,Z); w=200*k; y0,y1=s.VY-280*k,s.VY+230*k; fr=(free1 and n==1) or (odd>0 and n%2==1); R=skia.Rect.MakeLTRB(x+5*k,y0+8*k,x+w-5*k,y1); c.drawRoundRect(R,14*k,14*k,P("#1E2C5C" if not fr else "#175E5B")); c.drawRoundRect(R,14*k,14*k,P(TEAL if fr else "#4A5FA5",1,(7 if fr else 4)*k)); 34*k>5 and text(c,str(n),x+w/2,y0+76*k,(58 if n<10 else 48)*k,TEAL if fr else FG)
        for g in range(75,0,-1):            # guests, far ones first; after the first move they live one room further
            if t<s.t3: n=g+u1[g]; u=u1[g]
            else: m=g+1; n=m+m*u3[m]; u=u3[m]
            s.guest(c,n,Z,hue(g),u if 0<u<1 else 0,1 if 0<u<1 else 0)
        a=e(t,T.at("q","Then one more"),.5)*(Z<1.25)
        if a>0 and t<s.t2+.6: u=sm(t,s.t2,.55); x,k=s.at(1,Z); gx,gy=lerp(-80+230*a,x+100,u),lerp(860,s.VY+226-62,u)-math.sin(math.pi*u)*170; u<=0 and (rr(c,gx+62,gy+4,62,56,10,"#A0673C"),rr(c,gx+80,gy-10,26,18,6,"#A0673C",1,6)); face(c,gx,gy,62,.99,1); u<=0 and t<T.ans and text(c,"?",gx+176,gy+40,120+8*math.sin(t*6),YEL)
        elif t>=s.t2+.6:
            u=u3[1] if t>=s.t3 else 0; s.guest(c,1+u,Z,.99,u if 0<u<1 else 0)
        if t>s.tb:
            d=(1-e(t,s.tb,.9))*1150+1300*sm(t,s.t4+1.0,.8); B=lambda j:(s.VX-990*q**(j-1)+d,q**(j-1)); yb=872
            if d<1200:
                p=skia.Path(); p.moveTo(40+d,yb-84); p.lineTo(s.VX+d,yb); p.lineTo(40+d,yb+84); p.close(); c.drawPath(p,P(YEL)); rr(c,34+d,yb-84,30,168,14,YEL); c.drawPath(p,P("#8A6510",1,4)); [c.drawCircle(s.VX+d-z*(990-60),yb+84*z,26*z,P("#10162B")) for z in(.97,.80,.62,.48,.37,.28)]
                for j in range(24,0,-1):
                    x,k=B(j); rr(c,x+16*k,yb-54*k,164*k,92*k,16*k,"#1B2547"); h=sm(t,s.t4+.02*j,.5)
                    if h<=0: face(c,x+98*k,yb-54*k+92*k-36*k,36*k,(.52+.05*(j%3)),-1)
            for j in range(26,0,-1):
                h=sm(t,s.t4+.02*j,.55)
                if h>0:
                    x,k=B(j); X,K=s.at(2*j-1,Z); x+=98*k; X+=100*K; y=yb+2*k; Y=s.VY+164*K; r=lerp(36*k,62*K,h); face(c,lerp(min(1040,x-0*d) if h<1 else X,X,h),lerp(y,Y,h)-math.sin(math.pi*h)*120*K,r,.52+.05*(j%3),0)
            if s.t3>t>s.tb+.7: text(c,"∞ guests",330,yb-108,56,YEL,1,800,"c",out=6)
        a=1-sm(Z,1.02,.4); a>0 and text(c,"HOTEL ∞",60,128,96,YEL,a,800,"l")
    def sound(s):
        T=s.T; o=[(T.q+.05+.16*i,"mar",note(16-i),.3,.5-.07*i) for i in range(13)]
        for t0,b in((s.t1,4),(s.t3,6)): o+=[(t0+.03*i,"mar",note(b+i),.42,-.6+.08*i) for i in range(14)]
        o+=[(s.t2+.55,"bell",note(9),.4,-.6)]+[(s.t4+.5+.05*i,"mar",note(5+i),.42,-.6+.08*i) for i in range(16)]; z=T.at("x","there's always",-.1); return o+[(z+.12*i,"mar",note(8+i),.28,-.4+.06*i) for i in range(int((T.end-z)/.12))]
    def extra(s,T): return [(s.t1 if hasattr(s,"t1") else T.ans,"whoosh"),(T.start("w")-.15,"whoosh")]
# ---------------------------------------------------------------- ten in, one out
class Vase(Sim):
    """Round k: ten balls with the next numbers drop in, then ball k is taken out."""
    r=24.5; ROUNDS=13; D=(2.3,1.9,1.35,1.05,.85,.7,.6,.52,.46,.42,.4,.4,.4); WL=((150,250,214,930),(730,250,666,930),(214,930,666,930))
    def compute(s,seed,last=False):
        """last: take out the ball that went in last, not the lowest number"""
        n=s.ROUNDS*10; w=World(n,g=(0,2000),e=.25,mu=.18,sub=10,iters=5,drag=.5,evth=300); [w.wall(*q,r=6) for q in s.WL+((150,-400,150,250),(730,-400,730,250))]; rg=np.random.default_rng(seed); t0=np.concatenate([[.2],.2+np.cumsum(s.D)]); X=[]; A=[]; out=[]; E=[]; add=[]
        for k in range(s.ROUNDS):
            for i in range(10): add.append((t0[k]+s.D[k]*.42*i/10,k*10+i))
        j=0; o=0
        for f in range(int((t0[-1]+1.2)*60)):
            t=f/60
            while j<len(add) and add[j][0]<=t: w.add(440+rg.uniform(-150,150),-40-rg.uniform(0,30),s.r,rg.uniform(-60,60),500); j+=1
            if o<s.ROUNDS and t>=t0[o]+s.D[o]*.72: q=o*10+9 if last else o; out.append((t,*w.x[q])); w.alive[q]=0; o+=1
            q=w.step(); w.v[:w.n]=np.clip(w.v[:w.n],-1500,1500); X.append(w.x.copy()); A.append(w.alive.copy()); E+=[(float(h["t"]),float(h["x"]),float(h["s"])) for h in q[:12]]
        return dict(X=np.array(X,np.float32),A=np.array(A,np.int8),out=np.array(out),E=np.array(E,np.float32),t0=t0)
    def setup(s): s.dur=len(s.d["X"])/60; s.col=rain(np.arange(130)*.0777+.1,.62); inside=s.d["X"][-1][s.d["A"][-1]>0]; s.facts=dict(balls_left=int(s.d["A"][-1].sum()),lost=int(((inside[:,1]>960)|(inside[:,0]<120)|(inside[:,0]>760)).sum()),highest=float(inside[:,1].min()))
class RVase(Round):
    name="Ten in, one out"; ask="10 in, 1 out, infinitely often.\n*How many are left?*"; opts=("none","9","infinite"); ans=0; opt_at="How many"; take="Every ball has *its round.*"; take_at=("w","Every ball"); SAY=TXT["vase"]
    disp=[("one minute","1 minute"),("Ten balls","10 balls"),("Number seven","Number 7"),("round seven","round 7"),("Number one million","Number 1,000,000"),("Round one million","Round 1,000,000")]
    def prep(s,left): s.sim=s.sim or Vase(seed=3); s.run=4.6; s.hold={"a":.8,"w":.2,"x":1.1}
    def knots(s,T):
        t0=s.sim.d["t0"]; o=s.sim.d["out"][:,0]; a=T.at("q","Ten balls",.1); b=T.at("q","the lowest",.35); r=T.at("q","Every round",0); x=T.at("x","it only ever",-.2); z=T.at("x","Welcome",.1); s.zero=z+.55; e_=s.sim.dur-.1
        return [(T.q,.25),(b,o[0]-.02),(b+.45,o[0]+.45),(r,t0[1]),(T.cd,t0[3]+.2),(T.go,t0[4]),(T.ans-1.25,e_),(x-.02,e_),(x,.25),(z+.35,e_),(T.end,e_)]
    def left(s,t):
        """1 = as simulated, 0 = the vase is empty (after infinitely many rounds)"""
        T=s.T; x=T.at("x","it only ever",-.2); return 0 if T.ans<=t<x or t>=s.zero else 1
    def draw(s,c,t):
        T=s.T; S=s.sim; u=s.u(t); f=S.fr(u,len(S.d["X"])); X=S.d["X"][f]; A=S.d["A"][f]>0; on=s.left(t); z0=T.ans if t<T.at("x","it only ever",-.2) else s.zero; v=1 if on else 0; p=skia.Path(); w=S.WL; p.moveTo(w[0][0],w[0][1]); p.lineTo(w[0][2],w[0][3]); p.lineTo(w[1][2],w[1][3]); p.lineTo(w[1][0],w[1][1]); q=skia.Path(p); q.close(); c.drawPath(q,P("#13204A"))
        I=np.nonzero(A&(X[:,1]>-60))[0]
        if v>0 and len(I): balls(c,X[I]+0.,S.r*v,S.col[I]); [text(c,str(i+1),float(X[i,0]),float(X[i,1])+9,(28 if i<99 else 23)*v,BG) for i in I if X[i,1]>-30]
        if not on and t<z0+.85:
            J=np.nonzero(S.d["A"][-1]>0)[0]; Z=S.d["X"][-1]; J=J[np.argsort(Z[J,1])]
            for k,i in enumerate(J): g=sm(t,z0+.35*k/len(J),.42); g<1 and balls(c,[[lerp(Z[i,0],905+60*math.sin(i*2.4),g),lerp(Z[i,1],520,g)-math.sin(math.pi*g)*330]],S.r*(1-.35*g),S.col[i:i+1])
        c.drawPath(p,P("#C9D4F5",.95,12))
        # the list of balls that came out
        text(c,"OUT",905,150,56,TEAL); O=S.d["out"]; slot=lambda i:(818+(i%3)*87,215+(i//3)*76)
        n=len(O)
        for i in range(n):
            to=O[i][0]
            if u>=to:
                g=sm(u,to,.42) if on and s.K[0][0]<=t<T.ans-1.25 else 1; a,b=slot(i); x,y=lerp(O[i][1],a,g),lerp(O[i][2],b,g)-math.sin(math.pi*g)*260*(g<1); balls(c,[[x,y]],30,S.col[i:i+1]); text(c,str(i+1),x,y+12,34,BG)
        if u>=O[-1][0] or not on: [text(c,"…",818+j*87,215+5*76-20,60,DIM) for j in range(3)]
        # round counter: at the end the rounds rush by
        k=int(np.searchsorted(S.d["t0"],u,"right")); k=max(1,min(S.ROUNDS,k)); g=(t-(T.ans-1.25))/1.25; big=f"{k}"
        if T.ans-1.25<t<T.ans: big=f"{int(13*(1e7/13)**max(0,g)):,}"
        elif not on: big="∞"
        text(c,"round",905,830,44,DIM,1,600); text(c,big,905,910,min(88,fit(big,88,800,250)),YEL)
        h=pop(t,T.ans+.55,.35)*(1-sm(t,T.at("w","Number seven",-.1),.2)); text(c,"EMPTY",440,640,(120+7*math.sin((t-T.ans)*5))*h,TEAL,min(1,h),out=8)
        for ph,num,rd,i in(("Number seven","7","It came out",6),("Number one million","1,000,000","Round one",0)):
            a=T.at("w",ph,-.05); b=T.at("w",rd,.2); d=T.at("w","Number one million",-.15) if i==6 else T.at("w","Every ball",-.1); g=pop(t,a,.35)*(1-sm(t,d,.2))
            if g>0 and t<d+.2: v2=sm(t,b,.6); R=lerp(120,120,v2); y=600-v2*330; balls(c,[[440,y]],R*g,S.col[i:i+1] if i else rain([.47],.62)); text(c,num,440,y+(34 if i else 18),(100 if i else 47)*g,BG); v2>.5 and text(c,f"out in round {num}",440,480+40,52,TEAL,(v2-.5)*2*g,out=6)
    def sound(s):
        T=s.T; S=s.sim; n=[(float(t),"mar",note(4+int(x//90)),min(.42,v/3600),(x-440)/500) for t,x,v in S.d["E"]]+[(float(q[0]),"bell",note(10+i%5),.30,.6) for i,q in enumerate(S.d["out"])]; o=[q for q in s.mapped(n) if not(T.ans<=q[0]<T.at("x","it only ever",-.2)) and q[0]<s.zero]
        return o+[(T.ans-1.25+1.25*i/30,"tick",700.+45*i,.4,0) for i in range(30)]+[(q,"thud",70.,.9,0) for q in(T.ans,s.zero)]+[(q+.35*i/24,"mar",note(20-i//2),.32,-.5+i/24) for q in(T.ans+.12,s.zero+.12) for i in range(24)]+[(T.at("w",p,.2),"bell",note(9+3*i),.35,.3) for i,p in enumerate(("It came out","Round one"))]
# ---------------------------------------------------------------- infinitely many bounces in nine seconds
class RBounce(Round):
    name="The last bounce"; ask="Each bounce takes 20% of its speed.\n*How many until it stops?*"; opts=("20","1,000","infinite"); ans=2; opt_at="So how often"; run=4.2; take="Endless bounces, *8 seconds*"; take_at=("w","and you get"); SAY=TXT["bounce"]; hold={"a":.35,"x":.55}
    X0,XE,FL,H=70,1010,850,640; E=.8; r=30
    def tie(s,T): s.T=T; s.t0=T.q+.05; s.w=T.start("w"); s.c=T.at("w","There's always",-.1); s.sp=9/(s.c-s.w-.25); s.b=T.at("w","But add up",-.05); s.y=T.at("w","exactly eight",.1)
    def h(s,u):
        """height (1 = drop height) after u seconds, and number of bounces so far"""
        if u<1: return 1-u*u,0
        if u>=9: return 0.,10**9
        n=int(math.log(1-(u-1)/8)/math.log(s.E)+1e-9); a=1+8*(1-s.E**n); d=2*s.E**(n+1); 
        if u>a+d: n+=1; a+=d; d*=s.E
        v=(u-a)/d; return 4*v*(1-v)*(s.E**(n+1))**2,n+1
    def kap(s,t):
        """camera: how many bounces it has zoomed in on the end point"""
        T=s.T
        if t<T.go: return 0.
        if t<T.ans+.1: u=(t-T.go)/(T.ans-T.go); return 60*u**2.6
        if t<T.ans+.75: return 60*(1-sm(t,T.ans+.1,.65))
        if t<s.c: return 0.
        if t<s.b: return (t-s.c)*3.2*sm(t,s.c,.8)
        return max(0,(s.b-s.c)*3.2*(1-sm(t,s.b,.7)))
    def draw(s,c,t):
        T=s.T; k=s.kap(t); sx=s.E**-k; sy=s.E**(-2*k); W=s.XE-s.X0; px=lambda u:s.XE-(9-u)/9*W*sx; py=lambda h:s.FL-s.r-h*s.H*sy; live=t<T.go; u=max(0,min(9,t-s.t0)) if live else 9
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0,0,1080,s.FL+8)); n0=max(0,int(k)-9)
        if n0==0:
            p=skia.Path(); m=max(2,int(60*min(1,u))); [(p.moveTo if i==0 else p.lineTo)(px(min(1,u)*i/m),py(1-(min(1,u)*i/m)**2)) for i in range(m+1)]; c.drawPath(p,P(FG,.9-.7*sm(t,s.b,.4)*(t>s.b),6))
        for n in range(n0,n0+46):
            a=1+8*(1-s.E**n); d=2*s.E**(n+1); A=(s.E**(n+1))**2
            if a>=u or d/9*W*sx<.5: break
            b=min(1,(u-a)/d); xa,xb=px(a),px(a+d)
            if xb<-20: continue
            hi=s.w-.1<t<s.c and n<3; m=max(4,min(60,int((xb-xa)/6))); p=skia.Path(); [(p.moveTo if i==0 else p.lineTo)(px(a+d*b*i/m),py(4*b*i/m*(1-b*i/m)*A)) for i in range(m+1)]; c.drawPath(p,P(hsv(.12+.083*n,.62,1),1,6))
        c.restore(); c.drawLine(20,s.FL,1060,s.FL,P("#5870AD",1,6))
        if live or t<T.go+.01:
            h,n=s.h(u); x=px(u) if u<9 else s.XE; q=1-.0*h; balls(c,[[x,py(h)]],s.r,rain([.12],.7)); label(c,f"{u:.1f} s",905,150,84,FG) if t<T.go else None
        else:
            v=(t-s.w-.1)*s.sp; rp=s.w+.1<t<s.c and v<9; balls(c,[[px(v),py(s.h(v)[0])] if rp else [s.XE,s.FL-s.r]],s.r,rain([.12],.7)); cnt=int(k)
            if t<T.ans: big=f"{int(max(1,math.exp(9.2*((t-T.go)/(T.ans-T.go))**1.4))):,}"; label(c,big,470,190,150,YEL); text(c,"bounces",470,262,54,DIM,1,600)
            elif t<s.w-.05: g=pop(t,T.ans,.4); text(c,"∞",470,260,300*g,TEAL); text(c,"9 s",s.XE-30,s.FL+76,60,YEL,e(t,T.at("a","it's over",-.1),.3))
        if t>=s.w-.05:
            z=s.w+.1
            if t<s.c:
                for n,q in enumerate(("1.6 s","1.28 s","1.02 s")): a=1+8*(1-s.E**n); d=2*s.E**(n+1); g=pop(t,z+(a+d/2)/s.sp,.3); g>0 and text(c,q,(px(a)+px(a+d))/2+(14 if n==0 else 26),py((s.E**(n+1))**2)-26,54*g,hsv(.12+.083*n,.62,1))
            elif t<s.b: text(c,"always one more",540,120,84,YEL,e(t,s.c,.3)); k>1.5 and text(c,f"slow motion × {s.E**-k:,.0f}",540,190,50,DIM,1,600)
            else:
                y=250; L=lambda q:90+q/8*900; text(c,"8 s",990,y+84,56,YEL,1); g=sm(t,s.b+.1,max(.6,s.y-s.b)); rr(c,90,y-60,900,84,0,"#0D1428"); 
                for n in range(40): a=8*(1-s.E**n); d=2*s.E**(n+1); q=max(0,min(1,(g*8.001-a)/d)); q>0 and c.drawRect(skia.Rect.MakeXYWH(L(a),y-60,max(.6,d*q/8*900-(2 if d>.1 else 0)),84),P(hsv(.12+.083*n,.62,1)))
                n=0; [text(c,q,L(a_)+w_/8*450,y-4,z_,BG,sm(g*8,a_+w_*.6,.2)) for q,a_,w_,z_ in(("1.6",0,1.6,52),("1.28",1.6,1.28,48),("1.02",2.88,1.024,42),("0.8",3.904,.819,38))]; c.drawRect(skia.Rect.MakeXYWH(90,y-60,900,84),P("#5870AD",1,4,0)); g=e(t,T.at("x","Plus one"),.3); text(c,"+ 1 s",120,s.FL+72,60,FG,g); xs=T.at("x","A real",-.6); t>xs and balls(c,[[px(min(9,(t-xs)*3.4)),py(s.h(min(8.999,(t-xs)*3.4))[0])]],s.r,rain([.02],.7))
    def sound(s):
        T=s.T; o=[]; a=1.
        for n in range(60):
            t=s.t0+1+8*(1-s.E**n); t<s.t0+8.999 and o.append((t,"mar",note(min(22,4+n//2)),max(.10,.75*.9**n),-.8+1.7*(1+8*(1-s.E**n))/9))
        o+=[(s.w+.1+(1+8*(1-s.E**n))/s.sp,"mar",note(min(22,4+n//2)),max(.08,.6*.88**n),-.8+1.7*(1+8*(1-s.E**n))/9) for n in range(34)]; last=0
        for f in range(int(T.go*60),int(T.end*60)):
            k=int(s.kap(f/60))
            if k!=last: abs(k-last)<9 and k>last and o.append((f/60,"mar",note(5+k%12),.45,0)); last=k
        g=s.b+.1; return o+[(g+i*.11,"mar",note(4+i),.4,-.5+.06*i) for i in range(int((s.y-g)/.11))]+[(s.y,"bell",f,.4,0) for f in(659.25,880.,1318.5)]
# ---------------------------------------------------------------- the edge of a snowflake
def koch(n,p=1.):
    """closed snowflake after n rounds, center 0, corners at distance 1; the last round is grown to the share p"""
    z=np.array([-1j,math.sqrt(3)/2+.5j,-math.sqrt(3)/2+.5j])
    for k in range(n): d=(np.roll(z,-1)-z)/3; q=p if k==n-1 else 1.; z=np.stack([z,z+d,z+1.5*d-1j*d*math.sqrt(3)/2*q,z+2*d],1).ravel()
    return z
_kp={}
def kpath(n,p=1.):
    k=(n,round(p,3))
    if k not in _kp or p<1: q=skia.Path(); q.addPoly([skia.Point(float(v.real),float(v.imag)) for v in koch(n,p)],True); _kp[k]=q
    return _kp[k]
def dist(m): return f"{m:.2f} m" if m<10 else f"{m:,.0f} m" if m<1e4 else f"{m/1e3:,.0f} km" if m<1e9 else f"{m/1e9:,.0f} million km"
class RSnow(Round):
    name="The snowflake"; ask="A tiny triangle, 94 rounds.\n*How long is its edge?*"; opts=("to the Sun","around Earth","100 meters"); ans=0; opt_at="After ninety-four"; run=4.0; take="Endless edge, *tiny snowflake*"; take_at=("x","And the whole"); SAY=TXT["snow"]; hold={"a":2.1,"w":.6,"x":1.5}; CX,CY,RR=540,560,420
    disp=[("ninety-four rounds","94 rounds"),("twenty-six rounds","26 rounds"),("sixty-six","66"),("half a kilometer","half a kilometer")]
    L=staticmethod(lambda n:.3*(4/3)**n)
    def flake(s,c,x,y,R,n,p=1.,rot=0,a=1,lw=5,Z=None):
        """Z: zoom into the top corner, which stays at x,y; beyond 9 the picture repeats every factor of 3"""
        if R<1 or a<=0: return
        c.save(); c.translate(x,y)
        if Z is not None: Z=Z if Z<9 else 3**(1+(math.log(Z,3)%1)); R*=Z; c.scale(R,R); c.translate(0,1)
        else: c.rotate(rot); c.scale(R,R)
        q=kpath(n,p); c.drawPath(q,P("#A9D4FF",.92*a)); c.drawPath(q,P("#FFFFFF",a,lw/R)); c.restore()
    def tie(s,T): s.T=T; s.g=[T.at("q","Put a smaller",.1),T.at("q","Then again",.05),T.at("q","and again",.0),T.at("q","and again",.55)]; s.go=T.cd-.15
    def draw(s,c,t):
        T=s.T; n94=T.at("q","After ninety-four",-.1); w=T.start("w")-.12; x=T.start("x")-.12
        if t<T.ans:
            k=sum(t>=g for g in s.g); u=max(0,min(1,(t-s.go)/(T.ans-s.go))); Z=3**(9*u**1.7); m=e(t,s.go,.9) if t>s.go else 0; p=sm(t,s.g[k-1],.5) if k else 1; lv=k if t<n94+.1 else 7 if u>0 else 5; g=e(t,T.q-.1,.5)
            if u<=0: s.flake(c,s.CX,s.CY,s.RR*g,k if k<4 or t<n94 else 4,max(.001,p),0,1,5)
            else: s.flake(c,540,lerp(s.CY-s.RR,330,sm(u,0,.35)),s.RR,5 if Z<2 else 7,1,Z=Z,lw=5)
            a=1-sm(t,s.g[0]-.1,.3)
            if a>0 and t>T.q+.7: arrow(c,540,815,540+s.RR*.80,815,YEL,a,6); arrow(c,540,815,540-s.RR*.80,815,YEL,a,6); text(c,"10 cm",540,880,64,YEL,a)
            if t>s.g[0]:
                r=k if t<s.go else int(4+8*(t-s.go)/(T.go-s.go)) if t<T.go else int(12+82*sm(t,T.go,T.ans-.25-T.go)); tag(c,f"round {r}",None); text(c,dist(s.L(r)),1050,102,78,YEL,1,800,"r",out=9); text(c,"edge",1050,152,40,DIM,1,600,"r",out=6)
        elif t<w:
            g=e(t,T.ans+.1,1.6); a=e(t,T.ans,.25); S=(790,330); glow(c,*S,420,"#FFB02E",.9*a); c.drawCircle(*S,150,P("#FFD34D",a)); x0,y0=170,690; [c.drawLine(x0,y0,lerp(x0,S[0]-90,g),lerp(y0,S[1]+118,g),P(col,a,wd)) for col,wd in(("#05080F",18),("#A9D4FF",9))]; [c.drawCircle(lerp(x0,lerp(x0,S[0]-90,g),q),lerp(y0,lerp(y0,S[1]+118,g),q),11,P("#FFFFFF",a)) for q in((t*.45+i/5)%1 for i in range(5))]; s.flake(c,x0,y0,120,5,1,t*40,a,3); text(c,dist(s.L(94)*g**3) if g<.995 else "166 million km",560,905,96,YEL,a); text(c,"Sun",S[0],S[1]+24,72,BG,a)
        elif t<x:
            b=T.at("w","But after",-.1); z=T.at("w","After sixty-six",-.1)
            if t<b:
                g=sm(t,w+.5,.9); a=e(t,w,.3); x0,x1=150,930; d=(x1-x0)/3; y=560; q=[(x0,y),(x0+d,y),(x0+1.5*d,y-d*.866*g),(x0+2*d,y),(x1,y)]; p=skia.Path(); p.moveTo(*q[0]); [p.lineTo(*v) for v in q[1:]]; c.drawPath(p,P(FG,a,16)); [c.drawCircle(*v,15,P(YEL,a)) for v in q]; j=0
                for i in range(4): A,B_=q[i],q[i+1]; mx,my=(A[0]+B_[0])/2,(A[1]+B_[1])/2; ox=(-46 if i==1 else 46 if i==2 else 0); text(c,str(i+1) if g>.5 else ("1","2","2","3")[i] if i!=2 else "",mx+ox*g,my-(26 if i in(1,2) and g>.3 else 34)+(0 if i in(0,3) else 0),70,TEAL,a)
                text(c,"3 pieces" if g<.5 else "4 pieces",540,760,92,YEL,a); text(c,"every round, on every side",540,840,50,DIM,a*g,600)
            else:
                k=t>=z; t0=z if k else b; a=e(t,t0,.3); s.flake(c,300,470,235,5,1,(t-b)*14,1,4); label(c,"round 66" if k else "round 26",300,830,72,FG,a); X=770
                if k: r=205*pop(t,z,.4); balls(c,[[X,470]],r,np.array([0xFF3F7FE0],np.uint32)); q=sm(t,z+.25,1.1); c.drawArc(skia.Rect.MakeXYWH(X-r-34,470-62,2*r+68,124),180,-360*q,False,P("#A9D4FF",1,12)); label(c,"52,854 km",X,830,72,YEL,a)
                else: h=e(t,b+.15,.8); [rr(c,X-190,640-i*86,380*max(0,min(1,h*5-i)),70,10,"#2F7D4F") for i in range(5)]; label(c,"532 m",X,830,72,YEL,a); text(c,"5 soccer fields",X,200,46,DIM,h,600)
        else:
            g=e(t,x,.4); s.flake(c,s.CX,s.CY-30,s.RR*.95*g,5,1,0,1,5); a=e(t,T.at("x","fits"),.3); arrow(c,540,905,540+s.RR*.80,905,YEL,a,6); arrow(c,540,905,540-s.RR*.80,905,YEL,a,6); text(c,"10 cm",540,970,60,YEL,a)
    def sound(s):
        T=s.T; o=[(g,"mar",note(5+2*i),.5,0) for i,g in enumerate(s.g)]+[(g+.12,"mar",note(7+2*i),.4,.2) for i,g in enumerate(s.g)]; n=46
        for i in range(n): u=(i/n)**.75; o.append((T.go+(T.ans-.25-T.go)*u,"mar",note(4+i//3),.34,math.sin(i)*.5))
        return o+[(T.at("w",p,-.1),"bell",note(9+3*i),.35,0) for i,p in enumerate(("But after","After sixty-six"))]+[(T.start("w")+.5+.12*i,"mar",note(6+i),.4,(i-2)*.2) for i in range(4)]
    def extra(s,T): return [(T.cd-.2,"whoosh"),(T.start("w")-.1,"whoosh")]
# ---------------------------------------------------------------- an ant on a rubber rope
def ant(c,x,y,z,ph,col="#FF6B5E"):
    """walks to the right; z = size, ph = leg phase"""
    c.save(); c.translate(x,y); c.scale(z,z)
    for i,q in enumerate((-9,0,9)):
        for sd in(-1,1): v=math.sin(ph+i*2.1+(sd>0)*3.14); c.drawLine(q,-10,q*1.5+v*7,-1+min(0,-v*4),P(col,1,2.6))
    [c.drawOval(skia.Rect.MakeXYWH(a-w/2,-14-h/2,w,h),P(col)) for a,w,h in((-15,22,16),(0,13,11),(13,14,13))]; c.drawCircle(16,-17,2.1,P("#FFFFFF")); c.drawLine(18,-19,26,-28,P(col,1,2)); c.drawLine(16,-20,21,-30,P(col,1,2)); c.restore()
def power(c,a,b,x,y,sz,col=FG,al=1):
    """a to the power b, centered"""
    w1,w2=tw(a,sz),tw(b,sz*.62); text(c,a,x-(w1+w2)/2,y,sz,col,al,800,"l",out=6); text(c,b,x-(w1+w2)/2+w1+3,y-sz*.42,sz*.62,col,al,800,"l",out=6)
class RRope(Round):
    name="The rubber rope"; ask="The rope grows 10× as fast\nas the ant walks. *Does it arrive?*"; opts=("in 1 hour","in 6 hours","never"); ans=1; opt_at="Will the ant"; run=4.4; take="It adds up to *100%.*"; take_at=("w","but it adds"); SAY=TXT["rope"]; hold={"a":.35,"w":.35,"x":.7}
    disp=[("ten centimeters","10 cm"),("a whole meter","a whole meter"),("six hours and seven minutes","6 hours and 7 minutes"),("twenty-two kilometers","22 km"),("one hundred percent","100%"),("one millimeter","1 mm")]; END=math.e**10-1; X0,YR=80,600
    def tie(s,T): s.T=T; s.t0=T.at("q","But every",.0); s.w=T.start("w")-.1; s.p=T.at("w","And every second",-.1); s.x=T.start("x")-.1
    def u(s,t):
        """seconds on the rope's clock"""
        T=s.T
        if t<T.go: return max(0,t-s.t0)
        if t<T.ans: g=(t-T.go)/(T.ans-T.go); g=g*g*(3-2*g)*.35+g*.65; a=1+T.go-s.t0; return a**(1-g)*(1+s.END)**g-1
        if t<s.w: return s.END
        return max(0,t-s.w-.35)
    def clock(s,u): return f"{u:.0f} s" if u<60 else f"{int(u//60)} min" if u<3600 else f"{int(u//3600)} h {int(u%3600//60)} min"
    def long(s,L): return f"{L:.0f} m" if L<1000 else f"{L/1000:.0f} km"
    def rope(s,c,L,f,px,ph,y=None,a=1,hop=0):
        """L meters long, the ant has done the share f, px pixels per meter"""
        y=y or s.YR; x0,x1=s.X0,s.X0+L*px; c.drawLine(x0,y,x1,y,P("#05080F",a,34)); c.drawLine(x0,y,x1,y,P("#B0703A",a,24)); c.drawLine(x0,y-5,x1,y-5,P("#D79A62",a,6)); [c.drawCircle(lerp(x0,x1,j/10),y,13,P(PAL[j%6],a)) for j in range(11)]
        k=1 if px>60 else 10 if px>6 else 100 if px>.6 else 1000 if px>.06 else 5000
        for m in range(0,int(L)+1,k): X=x0+m*px; c.drawLine(X,y+40,X,y+58,P(DIM,a,3)); (px*k>58 and (m//k)%1==0) and text(c,f"{m}" if m<1000 else f"{m//1000}k",X,y+94,32,DIM,a,600)
        c.drawLine(x1,y-12,x1,y-150,P(FG,a,7)); q=skia.Path(); q.moveTo(x1,y-150); q.lineTo(x1-74,y-124); q.lineTo(x1,y-98); q.close(); c.drawPath(q,P(TEAL,a)); ant(c,lerp(x0,x1,f),y-12-hop,4.2,ph)
    def draw(s,c,t):
        T=s.T; u=s.u(t); ph=t*17
        if t<s.t0-.02:
            f=min(1,.1*(t-T.q)); s.rope(c,1,f,900,ph); a=e(t,T.at("q","ten centimeters",-.1),.3); text(c,"10 cm per second",540,340,84,RED,a); text(c,"1 m",1005,700,1,FG,0); return
        if t>=s.p and t<s.x:       # what share of the rope each second adds
            z=e(t,s.p,.35); v=max(0,t-s.p-.2); K=v*2.2 if v<1.6 else 3.52*math.exp((v-1.6)*3.1); K=min(K,s.END); f=.1*math.log(1+K); y=300; W=940; c.saveLayerAlpha(None,int(255*z)); rr(c,70,y,W,150,0,"#0D1428"); E=[0,1,2,3,4,5,6,7,8,9,10,60,600,3600,s.END]
            for j,(p_,q_) in enumerate(zip(E,E[1:])):
                if K<=p_: break
                a_,b_=.1*math.log(1+p_),.1*math.log(1+min(K,q_)); c.drawRect(skia.Rect.MakeLTRB(70+W*a_,y,70+W*b_-2,y+150),P(PAL[j%6])); q=("6.9%","4.1%","2.9%","","","","","","","","1 min","10 min","1 hour","6 hours")[j]; q and K>=q_-.01 and text(c,q,70+W*(a_+b_)/2,y+88,fit(q,60,800,W*(b_-a_)*.84),BG)
            c.drawRect(skia.Rect.MakeLTRB(70,y,1010,y+150),P("#5870AD",1,4,0)); label(c,f"{100*f:.0f}%",815,190,150,YEL); label(c,s.clock(K),280,180,100 if len(s.clock(K))<9 else 84,FG); text(c,"time",280,60,44,DIM,1,600); s.rope(c,1+K,f,min(230,940/(1+K)),ph,700); c.restore(); return
        if t>=s.x:
            a=e(t,s.x,.3); s.rope(c,1,min(1,.02*(t-s.x)),900,ph,640,a); text(c,"1 mm per second",540,210,76,RED,a); g=e(t,T.at("x","It would just",-.1),.3); g>0 and (power(c,"10","434",540,400,150,YEL,g),text(c,"seconds",540,470,56,DIM,g,600)); return
        L=1+u; f=min(1,.1*math.log(L)); s.rope(c,L,f,min(230,940/L),ph,hop=60*abs(math.sin((t-T.ans)*6)) if T.ans<=t<s.w else 0); a=1 if t<s.w else e(t,s.w,.3); label(c,s.clock(u),250,170,100 if len(s.clock(u))<9 else 84,YEL,a); text(c,"time",250,60,44,DIM,a,600); label(c,s.long(L),830,170,100,FG,a); text(c,"rope",830,60,44,DIM,a,600); text(c,f"{100*f:.0f}% done",540,350,84,RED,a if t>=T.go or t>=s.w else e(t,s.t0+1.2,.4),out=8)
        if t>=T.ans and t<s.w: g=pop(t,T.ans,.4); glow(c,1010,s.YR-30,260*g,YEL,.5); text(c,"ARRIVED",540,880,120*g,TEAL,1,out=8)
        if s.w<=t<s.p: g=e(t,T.at("w","everywhere",-.1),.3); [arrow(c,lerp(s.X0,s.X0+L*min(230,940/L),q)-20,s.YR+150,lerp(s.X0,s.X0+L*min(230,940/L),q)+30+40*q,s.YR+150,TEAL,g,7) for q in(.2,.4,.6,.8)]
    def sound(s):
        T=s.T; o=[(T.q+.12*i,"tick",1100.+(i%2)*260,.22,-.6+.01*i) for i in range(int((T.go-T.q)/.12))]+[(s.t0+i,"soft",note(3+i),.35,0) for i in range(int(T.go-s.t0)+1)]; n=40
        o+=[(T.go+(T.ans-T.go)*i/n,"mar",note(4+i//2),.36,-.8+1.6*i/n) for i in range(n)]+[(T.ans,"thud",80.,.6,.5)]; v=[0,1/2.2,2/2.2,3/2.2]+[1.6+math.log((j+.01)/3.52)/3.1 for j in range(4,40)]; o+=[(s.p+.2+q,"mar",note(4+i%16),.36,-.7+.035*i) for i,q in enumerate(v) if s.p+.2+q<s.x]; return o+[(s.x+.12*i,"tick",1100.+(i%2)*260,.2,0) for i in range(int((T.end-s.x)/.12))]
    def extra(s,T): return [(T.at("q","But every",-.1),"whoosh"),(T.start("w")-.1,"whoosh")]
# ---------------------------------------------------------------- Conway's soldiers
_mv=lambda s:[tuple(tuple(int(v) for v in p.split(",")) for p in j.split(">")) for j in s.split()]
ARMIES={1:([(0,0),(0,-1)],_mv("0,-1>0,0>0,1")),2:([(0,0),(0,-1),(1,0),(2,0)],_mv("0,-1>0,0>0,1 2,0>1,0>0,0 0,0>0,1>0,2")),
 4:([(0,0),(-1,0),(1,0),(0,-1),(-2,0),(2,0),(-1,-1),(1,-1),(0,-2),(-3,0),(3,0),(-2,-1),(-1,-2),(1,-2),(0,-3),(-4,0),(4,0),(-3,-1),(-2,-2),(-2,-3)],_mv("0,-1>0,0>0,1 -1,-1>-1,0>-1,1 2,0>1,0>0,0 0,0>0,1>0,2 0,-3>0,-2>0,-1 1,-2>1,-1>1,0 -2,-1>-2,0>-2,1 -2,1>-1,1>0,1 0,1>0,2>0,3 -4,0>-3,0>-2,0 4,0>3,0>2,0 2,0>1,0>0,0 0,-1>0,0>0,1 -2,-3>-2,-2>-2,-1 -3,-1>-2,-1>-1,-1 -1,-2>-1,-1>-1,0 -2,0>-1,0>0,0 0,0>0,1>0,2 0,2>0,3>0,4"))}
GOLD=(math.sqrt(5)-1)/2
ARMIES[3]=([(0,0),(-1,0),(1,0),(0,-1),(-2,0),(2,0),(-1,-1),(-2,-1)],_mv("0,-1>0,0>0,1 -1,-1>-1,0>-1,1 -2,-1>-2,0>-2,1 2,0>1,0>0,0 0,0>0,1>0,2 -2,1>-1,1>0,1 0,1>0,2>0,3"))
def _rush(seed=2):
    """55 soldiers, always the jump that helps row 5 most (ties by chance), until nobody can move"""
    rg=np.random.default_rng(seed); W=lambda p:GOLD**(abs(p[0])+5-p[1]); S={(x,-y) for x in range(-5,6) for y in range(5)}; A=sorted(S); J=[]
    while True:
        M=[]
        for a in sorted(S):
            for dx,dy in((0,1),(1,0),(-1,0),(0,-1)):
                b=(a[0]+dx,a[1]+dy); q=(a[0]+2*dx,a[1]+2*dy)
                if b in S and q not in S and abs(q[0])<6 and -5<q[1]<6: M.append((W(q)-W(a)-W(b)+.02*W(q)+1e-4*rg.random(),a,b,q))
        if not M: return A,J
        _,a,b,q=max(M); S=(S-{a,b})|{q}; J.append((a,b,q))
class RArmy(Round):
    name="Row five"; ask="2, 4, 8, 20 soldiers…\n*How many for row 5?*"; opts=("36","1,000","impossible"); ans=2; opt_at="How many for"; run=4.2; take="Row 5 = *the whole endless army*"; take_at=("w","And row five"); SAY=TXT["army"]; hold={"a":.4,"w":.4,"x":1.0}; Q=90
    X=lambda s,x:540+x*s.Q; Y=lambda s,y:515-(y-.5)*s.Q
    def tie(s,T):
        s.T=T; s.rush=max((_rush(k) for k in range(12)),key=lambda r:max(q[1] for _,_,q in r[1])); s.best=max(q[1] for _,_,q in s.rush[1]); P_=[T.at("q",p) for p in("For row two","Row three","Row four","How many for")]; j=T.at("q","whoever gets",-.1)
        s.plays=[(T.q-9,ARMIES[1],j,j+.5),(P_[0]-.08,ARMIES[2],P_[0]+.25,P_[1]-.18),(P_[1]-.08,ARMIES[3],P_[1]+.2,P_[2]-.15),(P_[2]-.08,ARMIES[4],P_[2]+.15,P_[3]+.75),(T.go-.3,s.rush,T.go,T.ans-.15)]; x=T.start("x")-.1; s.xp=(x,ARMIES[4],x+.1,x+2.3); s.got=[(1,"2",T.at("q","you need two")),(2,"4",P_[1]-.25),(3,"8",P_[2]-.2),(4,"20",P_[3]+.7)]
    def pegs(s,c,play,t,a=1):
        _,(A,J),t0,t1=play; S=list(A); u=max(0,min(1,(t-t0)/(t1-t0)))*len(J); k=int(u); 
        for f,o,q in J[:k]: S.remove(f); S.remove(o); S.append(q)
        mv=J[k] if k<len(J) and u>0 else None
        for p in S:
            if mv and p in mv[:2]: continue
            hue=.47 if p[1]<1 else .13; face(c,s.X(p[0]),s.Y(p[1])+(0 if t>=t0-.05 else -5*abs(math.sin(t*5+p[0]))),35*a,hue,0)
        if mv:
            v=u-k; f,o,q=mv; sm_=v*v*(3-2*v); x=lerp(s.X(f[0]),s.X(q[0]),sm_); y=lerp(s.Y(f[1]),s.Y(q[1]),sm_)-math.sin(math.pi*v)*34; g=max(0,1-max(0,v-.45)*2.2); face(c,s.X(o[0]),s.Y(o[1])+(1-g)*30,35*g,.0,0); face(c,x,y,41,.13,0)
        return k
    def draw(s,c,t):
        T=s.T; w=T.start("w")-.1; x=s.xp[0]; q=s.Q; r5=s.Y(5); line=515; W=lambda a,b:GOLD**(abs(a)+5-b); wn=e(t,T.at("w","gave every",-.05),.6)*(t<x); tot=T.at("w","And row five",-.1)
        for y in range(5,-5,-1):
            for a in range(-5,6):
                col="#1D2C5E" if y<1 else "#111A38"; hot=(y==5 and a==0); rr(c,s.X(a)-q/2+3,s.Y(y)-q/2+3,q-6,q-6,14,col if not hot else ("#5A1F2A" if t>=T.ans else "#4A3A12"))
                if wn>0: v=W(a,y); g=max(0,min(1,wn*16-(abs(a)+5-y))); text(c,"1" if hot else f"{v:.3f}"[1:],s.X(a),s.Y(y)+(18 if hot else 10),50 if hot else 28,YEL if hot else mixc(DIM,"#FFFFFF",min(1,v*2.4)),g,800 if hot else 600)
        c.drawLine(45,line,1035,line,P(YEL,1,7)); 
        if wn<=0:
            for y in range(1,6 if not T.ans<=t<w else 1):
                n=next((n for r,n,ti in s.got if r==y and t>=ti),None) if y<5 else ("?" if T.at("q","How many for")<=t<T.ans else None); ti=next((ti for r,_,ti in s.got if r==y),0); g=pop(t,ti,.3) if y<5 else 1
                if n and y<5: face(c,s.X(-5),s.Y(y),24*g,.47); text(c,n,s.X(-4)-38,s.Y(y)+19,54*g,TEAL,1,800,"l",out=5)
                elif not n or y<5: text(c,f"{y}",s.X(5),s.Y(y)+14,40,"#33467F",1,700)
            pl=[p for p in s.plays if t>=p[0]]; hot=T.at("q","How many for")
            if t<T.ans: k=s.pegs(c,pl[-1],t); hot<=t and text(c,"?",540,r5+30,84+8*math.sin(t*8),YEL)
            elif t<w: s.pegs(c,s.plays[-1],t); g=pop(t,T.ans,.35); [c.drawLine(540-30*g*d,r5-30*g,540+30*g*d,r5+30*g,P(RED,1,13)) for d in(-1,1)]; label(c,"IMPOSSIBLE",540,300,120*g,RED)
            elif t<x: s.pegs(c,(0,([(a,-b) for a in range(-5,6) for b in range(5)],[(((0,0)),((0,0)),(0,0))]),1e9,2e9),t,1-e(t,T.at("w","gave every",-.05),.5))
            else: s.pegs(c,s.xp,t); [c.drawLine(540-30*d,r5-30,540+30*d,r5+30,P(RED,1,13)) for d in(-1,1)]
        else:
            j=T.at("w","no jump",-.1); a=e(t,j,.3)*(1-sm(t,tot-.1,.2))
            if a>0:
                v=sm(t,j+.7,.7); face(c,540,s.Y(0),38*a*(1-sm(v,.45,.4)),.0); face(c,540,lerp(s.Y(-1),s.Y(1),v)-math.sin(math.pi*v)*30,40*a,.13); rr(c,150,555,780,120,24,"#070B16",.93*a) if False else None; rr(c,170,190,740,116,24,"#070B16",.94*a); rich(c,".056 + .090 = *.146*",540,274,84,a)
            b=e(t,tot,.35)
            if b>0:
                g=sm(t,tot+.2,1.6)
                for y in range(0,-5,-1):
                    for a_ in range(-5,6): d=abs(a_)-y; h=max(0,min(1,g*11-d)); h>0 and rr(c,s.X(a_)-q/2+3,s.Y(y)-q/2+3,q-6,q-6,14,TEAL,.42*h)
                rr(c,120,190,840,128,24,"#070B16",.94*b); rich(c,"∞ soldiers = *row 5* = 1" if g>.7 else "∞ soldiers = …",540,276,74,b)
    def sound(s):
        o=[]
        for (_,(A,J),t0,t1) in s.plays+[s.xp]:
            for i in range(len(J)): t=t0+(t1-t0)*(i+.5)/len(J); o.append((t,"clack",1000.+220*J[i][2][1],.5,J[i][2][0]/6)); (len(J)<30 or i%2==0) and o.append((t,"mar",note(6+J[i][2][1]*2),.34,J[i][2][0]/6))
        T=s.T; return o+[(T.ans,"thud",60.,1,0),(T.ans+.02,"thud",45.,.8,0)]+[(T.at("w","gave every")+.07*i,"mar",note(18-i),.22,0) for i in range(12)]+[(T.at("w","And row five")+.13*i,"mar",note(4+i),.3,0) for i in range(12)]
def mixc(a,b,u): return "#"+"".join("%02X"%int(lerp(int(a[i:i+2],16),int(b[i:i+2],16),u)) for i in(1,3,5))
# ---------------------------------------------------------------- the same numbers in another order
class RShuffle(Round):
    name="Shuffle the sum"; ask="Same numbers, new order.\n*What do they add up to?*"; opts=("still 0.69","anything","a bit less"); ans=1; opt_at="What do you"; run=4.8; take="Same numbers, *any sum*"; take_at=("x","Same numbers"); SAY=TXT["shuffle"]; hold={"a":.5,"w":.5,"x":1.1}; N=120
    disp=[("zero point six nine","0.69"),("a hundred","100")]; X=lambda s,i:50+980*(i/s.N)**.5; Y=lambda s,v:930-(v+1.25)/4.45*690
    def order(s,goal=None):
        """denominators with sign and running sums: plus and minus in turn, or always toward the goal"""
        p,q,D,V=1,2,[],[0.]
        for i in range(s.N):
            if (i%2==0) if goal is None else V[-1]<=goal: D.append(p); V.append(V[-1]+1/p); p+=2
            else: D.append(-q); V.append(V[-1]-1/q); q+=2
        return D,np.array(V)
    def prep(s,left):
        O={k:s.order(k) for k in(None,2.,0.,3.,-1.,100.)}; s.D={k:o[0] for k,o in O.items()}; s.V={k:o[1] for k,o in O.items()}; s.P={k:{d:i for i,d in enumerate(v)} for k,v in s.D.items()}; rg=np.random.default_rng(4); s.mix=[np.arange(10)]+[rg.permutation(10) for _ in range(60)]
    def tie(s,T):
        s.T=T; s.on=[T.at("q",p,-.05) for p in("One, minus","minus a half","plus a third","minus a fourth")]; s.z=T.at("q","and so on",0); s.sh=T.at("q","Now take",.1); s.w=T.start("w")-.1; s.x=T.start("x")-.1; s.stops=[(T.go+.05,None,2.),(T.go+1.65,2.,0.),(T.go+3.2,0.,3.),(T.ans,3.,-1.)]; s.a,s.b,s.d,s.g=T.at("w","Add plus",.1),T.at("w","Then take",.05),T.at("w","then plus",.05),T.at("w","Every number",0)
    def card(s,c,d,x,y,z=1.,a=1.,hot=0.):
        if a<=0 or x>1080+70*z or x<-70*z: return
        w,h=94*z,112*z; hot>0 and rr(c,x-w/2-9,y-h/2-9,w+18,h+18,24*z,YEL,hot*a); rr(c,x-w/2,y-h/2,w,h,16*z,TEAL if d>0 else RED,a)
        if d==1: text(c,"1",x,y+27*z,76*z,BG,a); return
        n=str(abs(d)); text(c,"+" if d>0 else "−",x-27*z,y+15*z,44*z,BG,a); text(c,"1",x+16*z,y-9*z,42*z,BG,a); c.drawLine(x-3*z,y+1*z,x+35*z,y+1*z,P(BG,a,5*z)); text(c,n,x+16*z,y+42*z,fit(n,42*z,800,44*z),BG,a)
    def row(s,k,d,off=0.): i=s.P[k].get(d,99)-off; return max(-200,min(62+106*i,1260))
    def deck(s,c,a,b,u):
        """cards on their way from order a to order b"""
        u=u*u*(3-2*u)
        for d in sorted(set(s.D[a][:11])|set(s.D[b][:11]),key=abs,reverse=True): p,q=s.row(a,d),s.row(b,d); s.card(c,d,lerp(p,q,u),92+math.sin(math.pi*u)*70*((q<p)*1.-(q>p)*.6))
    def table(s,t):
        """the ten cards while somebody shuffles them"""
        q=max(0,(t-s.sh-.45)/.5); m=int(q); v=sm(q-m,.06,.88); g=sm(t,s.sh,.45); f=lambda i:(150+195*(i%5),380+250*(i//5)); o=[]
        for j in range(10): (xa,ya),(xb,yb)=f(s.mix[m][j]),f(s.mix[m+1][j]); o.append((lerp(62+106*j,lerp(xa,xb,v),g),lerp(92,lerp(ya,yb,v)+math.sin(math.pi*v)*60*(1 if j%2 else -1),g),lerp(1,1.6,g)))
        return o
    def sums(s,c,V,D,n,al=1.):
        """running sum: blocks for the first numbers, one line through all of them"""
        k=int(min(n,s.N)); c.drawLine(40,s.Y(0),1040,s.Y(0),P("#5870AD",al,4)); L=[(s.X(0),s.Y(V[0]))]
        for i in range(k):
            x0,x1,y0,y1=s.X(i),s.X(i+1),s.Y(V[i]),s.Y(V[i+1]); L.append(((x0+x1)/2,y1)); x1-x0>4.6 and c.drawRect(skia.Rect.MakeLTRB(x0+1,min(y0,y1),x1-1,max(y0,y1)),P(TEAL if D[i]>0 else RED,al))
        if k: p=skia.Path(); p.addPoly([skia.Point(float(a),float(b)) for a,b in L[1:]],False); c.drawPath(p,P("#FFFFFF",al,7)); c.drawCircle(*L[-1],13,P("#FFFFFF",al))
        return L[-1]
    def goal(s,c,v,a=1.,line=1.):
        y=s.Y(max(-1.2,min(3.2,v))); p=P(YEL,a*line,6); p.setPathEffect(skia.DashPathEffect.Make([18,16],0)); line>0 and c.drawLine(50,y,1030,y,p); q="0.69" if abs(v-.6931)<1e-3 else f"{v:.0f}" if abs(v-round(v))<1e-6 else f"{v:.1f}"; text(c,q.replace("-","−"),1030,y-26,130,YEL,a,800,"r",out=11)
    def draw(s,c,t):
        T=s.T; G=lambda k:.69315 if k is None else k
        if t<T.go+.05:
            n=sum(t>=q for q in s.on); n=n if t<s.z else 4+(s.N-4)*sm(t,s.z,1.5); f=1-sm(t,s.sh,.3)
            if f>0: s.sums(c,s.V[None],s.D[None],n,f); g=e(t,T.at("q","zero point",-.3),.3)*f; g>0 and s.goal(c,G(None),g)
            for j,(d,(x,y,z)) in enumerate(zip(s.D[None],s.table(t))): s.card(c,d,x,y,z*pop(t,s.on[j] if j<4 else s.z+.07*(j-4),.25))
            text(c,"= ?",540,880,150+8*math.sin(t*6),YEL,e(t,s.sh+.4,.3))
        elif t<s.w:
            q=[k for k in s.stops if t>=k[0]][-1]; u=min(1,(t-q[0])/.8); v=u*u*(3-2*u)
            if q[1] is None:
                for (x,y,z),d in zip(s.table(q[0]),s.D[None]): s.card(c,d,lerp(x,s.row(2.,d),v),lerp(y,92,v),lerp(z,1,v))
                for d in s.D[2.][:10]: d in s.D[None][:10] or s.card(c,d,lerp(1260,s.row(2.,d),v),92)
                s.sums(c,v*s.V[2.],s.D[2.],s.N,v)
            else: s.deck(c,q[1],q[2],u); s.sums(c,lerp(s.V[q[1]],s.V[q[2]],v),s.D[q[2]] if u>.5 else s.D[q[1]],s.N)
            s.goal(c,lerp(0 if q[1] is None else q[1],q[2],v),1,sm(u,.7,.3)); t>=T.ans and label(c,"anything",470,360,150*pop(t,T.ans+.1,.4),TEAL)
        elif t<s.x:
            a,b,d,g=s.a,s.b,s.d,s.g; n=0 if t<a else 8*min(1,(t-a)/max(.3,b-a-.25)) if t<b else 9 if t<d else 9+13*min(1,(t-d)/max(.5,g-d-.15)) if t<g else 22+(s.N-22)*sm(t,g,2.6); k=int(n); f=1-sm(t,g-.1,.4); f0=1-sm(t,s.w,.35); f0>0 and s.sums(c,s.V[-1.],s.D[-1.],s.N,f0)
            if t<s.w+.7: s.deck(c,-1.,2.,(t-s.w)/.7)
            else: off=max(0,n-8.5); [s.card(c,d_,s.row(2.,d_,off),92,1,f,1. if i==k-1 else 0) for i,d_ in enumerate(s.D[2.][:40])]
            s.goal(c,2.,e(t,T.at("w","you want two",.0),.3)); x,y=s.sums(c,s.V[2.],s.D[2.],k,1-f0); 
            if 0<k<=22: text(c,f"{s.V[2.][k]:.2f}",x+26,y+58,66,FG,1,800,"l",out=8)
            t<b and t>a and text(c,"plus, plus, plus…",540,880,76,TEAL); b<=t<d and text(c,"one minus",540,880,76,RED); d<=t<g and text(c,"plus again",540,880,76,TEAL)
        else:
            u=min(1,(t-s.x)/1.2); v=u*u*(3-2*u); s.deck(c,2.,100.,u); s.sums(c,lerp(s.V[2.],s.V[100.],v),s.D[100.],s.N); g=pop(t,s.x+.15,.35); b_=14*math.sin(t*6); label(c,"100?",200,330,150*g,YEL); arrow(c,430,360,430,215+b_,YEL,min(1,g),12); h=e(t,T.at("x","Same numbers"),.3); h>0 and (text(c,"first minus only after",540,820,54,DIM,h,600),power(c,"10","86",420,930,104,FG,h),text(c,"plus",655,930,80,TEAL,h))
    def sound(s):
        T=s.T; o=[(q,"mar",note((10,6,9,7)[i]),.55,0) for i,q in enumerate(s.on)]+[(s.z+1.5*(i/40)**.8,"mar",note(9 if i%2 else 7),.30*(1-i/50),0) for i in range(40)]; m=0
        while s.sh+.45+.5*m<T.go: o+=[(s.sh+.45+.5*m+.09*i,"clack",700.+90*((m*3+i*5)%7),.30,-.6+.4*i) for i in range(4)]; m+=1
        for t0 in[q[0] for q in s.stops]+[s.x]: o+=[(t0+.034*i,"mar",note(4+(i*7)%13),.28,math.sin(i*2)*.7) for i in range(24)]+[(t0+.8,"bell",note(12),.25,.4)]
        return o+[(s.a+(s.b-s.a-.25)*i/8,"mar",note(5+i),.45,0) for i in range(8)]+[(s.b,"mar",note(5),.6,0),(s.b,"thud",90.,.4,0)]+[(s.d+max(.5,s.g-s.d-.15)*i/13,"mar",note(7+i//2),.4,0) for i in range(13)]+[(s.g+2.6*(i/40)**.8,"mar",note(12-(i%5==0)*2),.25,0) for i in range(40)]
# ---------------------------------------------------------------- the horn that never ends
class RHorn(Round):
    """opening 1 dm in radius, radius 1/x after x dm. Seen from x=Z with the length squeezed and the width stretched by Z, it always looks the same"""
    name="The endless horn"; ask="This horn never ends.\n*How much water fits inside?*"; opts=("3.14 liters","a poolful","endless"); ans=0; opt_at="How much"; run=4.8; take="Fill it? Yes. *Paint it? Never.*"; take_at=("x","So you can"); SAY=TXT["horn"]; hold={"a":1.7,"w":.8,"x":1.2}
    disp=[("Three point one four liters","3.14 liters")]; CX,L,S,R0=540,150,225,300; wet=("#2F7FE6","#8CC4FF")
    Y=lambda s,x,Z=1.: s.L+(x/Z-1)*s.S
    R=lambda s,x,Z=1.: s.R0*Z/x
    def prep(s,left):
        q=np.linspace(0,60*math.log(10),60001); f=2*math.pi*np.sqrt(1+np.exp(-4*q)); s.lx=q; s.ar=np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2*np.diff(q))])       # painted area in dm² up to x=e^q
    area=lambda s,x: float(np.interp(math.log(x),s.lx,s.ar))
    def tie(s,T): s.T=T; s.z0,s.z1=T.at("q","gets thinner",-.1),T.at("q","How much",-.25); s.w=T.start("w")-.1; s.f=T.at("w","The further",-.1); s.b=T.at("w","But the painted",-.1); s.x=T.start("x")-.1
    def body(s,c,a,b,Z,col,al=1.,wave=0.,t=0.):
        xs=np.geomspace(a,b,40); y=[float(s.Y(x,Z)) for x in xs]; r=[float(s.R(x,Z)) for x in xs]
        for k,o,q,g in((1.,0.,col,1.),(.64,-.18,"#FFFFFF",.10),(.24,-.36,"#FFFFFF",.16)):
            p=skia.Path(); p.addPoly([skia.Point(s.CX+(o-k)*v,u) for u,v in zip(y,r)]+[skia.Point(s.CX+(o+k)*v,u) for u,v in zip(y[::-1],r[::-1])],True); R=r[-1]
            if k==1:
                c.drawOval(skia.Rect.MakeXYWH(s.CX-R,y[-1]-.16*R,2*R,.32*R),P(q,al*g))
                for i in range(7 if wave else 0): d=(-.78+.26*i)*R; h=wave*(.35+.65*abs(math.sin(i*2.3+t*1.3))); rr(c,s.CX+d-.085*R,y[-1]-.1*R,.17*R,h+.2*R,.085*R,q,al)
            c.drawPath(p,P(q,al*g))
    def oval(s,c,x,Z,col,a=1.,st=0): r=s.R(x,Z); c.drawOval(skia.Rect.MakeXYWH(s.CX-r,s.Y(x,Z)-.16*r,2*r,.32*r),P(col,a,st))
    def horn(s,c,Z=1.,lev=None,front=None,t=0.,lab=900):
        xa=max(1.,Z*.18); xb=Z*(1+(1010-s.L)/s.S); c.saveLayer(skia.Rect.MakeLTRB(-1100,-400,2200,1080)); s.body(c,xa,xb,Z,"#22336B"); Z<=1.001 and s.oval(c,1,1,"#0E1733")
        if lev is not None and lev<xb: s.body(c,max(lev,xa),xb,Z,s.wet[0]); lev>=xa and s.oval(c,lev,Z,s.wet[1])
        if front is not None: s.body(c,xa,min(front,xb),Z,"#FF8A3D",1.,60. if front<xb else 0.,t); Z<=1.001 and s.oval(c,1,1,"#0E1733")
        xs=np.geomspace(xa,xb,50)
        for sg in(-1,1): p=skia.Path(); p.addPoly([skia.Point(float(s.CX+sg*s.R(x,Z)),float(s.Y(x,Z))) for x in xs],False); c.drawPath(p,P("#C9D4F5",.95,7))
        for k in range(-1,60):
            for m in(1,2,5):
                d=m*10.**k; x=1+10*d; y=s.Y(x,Z); r=s.R(x,Z)
                if y<-20 or y>1000: continue
                c.drawArc(skia.Rect.MakeXYWH(s.CX-r,y-.16*r,2*r,.32*r),0,180,False,P("#C9D4F5",.75 if m==1 else .28,5 if m==1 else 3)); lab and m==1 and s.CX+r<lab and y>s.Y(1)+60 and text(c,f"{d*100:.0f} cm" if d<1 else f"{d:.0f} m" if d<1000 else f"{d/1000:,.0f} km" if d<1e9 else "",s.CX+r+18,y+14,42,DIM,sm(y,40,60),600,"l")
        Z<=1.001 and s.oval(c,1,1,"#C9D4F5",.95,7); q=skia.Paint(); q.setBlendMode(skia.BlendMode.kDstIn); q.setShader(skia.GradientShader.MakeLinear([(0,860),(0,985)],[C4("#FFFFFF",1),C4("#FFFFFF",0)])); c.drawRect(skia.Rect.MakeLTRB(-1100,-400,2200,1080),q); c.restore()
    def zoom(s,t):
        if t<s.w: return 10**(4.6*sm(t,s.z0,s.z1-s.z0)*(1-sm(t,s.z1,.75)))
        return 10**(1.15*max(0,t-s.f)+1.0*max(0,t-s.b)**1.35)
    def draw(s,c,t):
        T=s.T
        if t<s.w:
            v=max(0,min(1,(t-T.go-.15)/(T.ans-T.go-.35))); V=math.pi*v; lev=1/v if v>0 else None; s.horn(c,s.zoom(t),lev,None,t)
            if T.go<=t<T.ans-.1: yl=min(1000,s.Y(lev)) if lev else 1000*min(1,(t-T.go)/.2); rr(c,s.CX-15,-30,30,yl+30,12,"#6DB2FF",.95); text(c,"",0,0,10)
            if t>=T.go: a=e(t,T.go,.3); label(c,f"{V:.2f}",240,620,130,YEL if t<T.ans else TEAL,a); text(c,"liters",240,690,60,DIM if t<T.ans else TEAL,a,600)
            if t>=T.ans: g=pop(t,T.at("a","Yes, that",-.05),.35); g>0 and label(c,"= π",850,620,170*g,TEAL); h=T.at("a","Yes, that",.75); [text(c,q,s.CX,y,z,"#FFFFFF",e(t,h+.35*i,.3),800,"c",7) for i,(q,y,z) in enumerate((("1/2",285,92),("1/4",575,70),("1/8",880,46)))]; [s.ringline(c,x,e(t,h+.35*i,.3)) for i,x in enumerate((2,4))]
        elif t<s.x:
            Z=s.zoom(t); fr=(1+2.7*sm(t,s.w+.15,max(.5,s.f-s.w-.2))) if t<s.f else 3.7*Z; s.horn(c,Z,None,fr,t,640); A=s.area(fr); cans=s.area(3.7*Z)/(2*math.pi*math.log(10)); n=int(cans); tag(c,f"{A*100:,.0f} cm²","painted",YEL)
            off=max(0,cans-8) if n>8 else 0
            for i in range(max(0,n-10),n+1):
                y=850-(i-off)*92; g=1 if i<n else pop(cans-n,0,.5)
                if 0<y<900: rr(c,898-50*g,y-78*g,100*g,78*g,10,"#FF8A3D"); rr(c,898-50*g,y-78*g,100*g,16*g,6,"#FFC38F"); g>.9 and text(c,str(i+1),898,y-16,44,BG)
            a=e(t,s.f+.5,.4); text(c,"10× longer",212,790,54,FG,a); text(c,"= 1 more can",212,856,54,"#FF8A3D",a)
        else:
            for i,(ph,col) in enumerate((("So you can",TEAL),("but you can",RED))):
                a=pop(t,T.at("x",ph,-.05),.4)
                if a<=0: continue
                c.save(); c.translate(275+530*i,470); c.scale(.74*a,.74*a); c.translate(-540,-470); u=t-T.at("x",ph,-.05); s.horn(c,1.,1. if i==0 else None,None if i==0 else 1.01+1.5*max(0,u-.2),t,0); c.restore()
                label(c,"3.14 liters" if i==0 else "∞ paint",275+530*i,930,84,col,min(1,a))
    def ringline(s,c,x,a): r=s.R(x); a>0 and c.drawArc(skia.Rect.MakeXYWH(s.CX-r,s.Y(x)-.16*r,2*r,.32*r),0,180,False,P("#FFFFFF",a,8))
    def sound(s):
        T=s.T; o=[(s.z0+.13*i,"mar",note(18-i//2),.3,0) for i in range(int((s.z1-s.z0)/.13))]; n=34; o+=[(T.go+.15+(T.ans-T.go-.35)*(i/n),"mar",note(3+i//2),.36,-.3+.6*(i%2)) for i in range(n)]; last=0
        for f in range(int(s.f*60),int(s.x*60)):
            k=int(s.area(3.7*s.zoom(f/60))/(2*math.pi*math.log(10)))
            if k!=last: o.append((f/60,"mar",note(5+k%14),.5,.5)); o.append((f/60,"clack",800.+40*(k%8),.3,.5)); last=k
        return o+[(T.at("a","Yes, that",.75)+.35*i,"bell",note(9+2*i),.35,0) for i in range(3)]
    def extra(s,T): return [(s.z0,"whoosh"),(s.z1,"whoosh"),(s.w,"whoosh"),(s.x,"whoosh")]
# ---------------------------------------------------------------- the lamp that is switched infinitely often
class RLamp(Round):
    """on for 1 minute, off for 1/2, on for 1/4 … The camera slows time down by 2 at every switch, so the lamp never changes more than about twice a second"""
    name="The last switch"; ask="On, off, on, off, ever faster.\n*What is it after 2 minutes?*"; opts=("on","off","no answer"); ans=2; opt_at="After exactly"; run=4.6; take="There is *no last switch.*"; take_at=("w","There is no last"); SAY=TXT["lamp"]; hold={"a":1.7,"w":.3,"x":1.2}
    disp=[("one minute","1 minute"),("exactly two minutes","exactly 2 minutes"),("before two minutes","before 2 minutes")]; X0,X1,TY,BH=80,1000,700,110; V=2.05
    def tie(s,T):
        s.T=T; s.on=[(T.q-.2,0.),(T.at("q","Then off",-.1),1.),(T.at("q","On for",-.1),2.),(T.at("q","off for an",-.1),3.),(T.at("q","and so on",-.05),4.),(T.at("q","After exactly",-.2),6.)]; s.w=T.start("w")-.1; s.w2=T.at("w","Whenever it went off",-.1); s.n0=T.at("w","There is no last",-.1); s.n1=T.at("w","so nothing",-.05); s.x=T.start("x")-.1
    def n(s,t):
        """how many switches have happened (as a number that grows evenly), or None when the two minutes are over"""
        T=s.T
        if t<s.on[-1][0]:
            for (a,x),(b,y) in zip(s.on,s.on[1:]):
                if t<b: return x+(y-x)*max(0,(t-a)/(b-a))
        if T.go<=t<T.ans: return 1+(t-T.go)*s.V
        if s.n0<=t<s.n1: return 1+(t-s.n0)*s.V
        return None
    def k(s,t):
        T=s.T
        for a,b in((T.go,T.ans),(s.n0,s.n1)):
            if a<=t<b: return (t-a)*s.V
            if b<=t<b+.55: return (b-a)*s.V*(1-sm(t,b,.55))
        return 0.
    def bulb(s,c,on,q=0.,z=1.):
        """on: brightness 0..1; q: half and half with a question mark"""
        x,y,r=540,330,165; c.save(); c.translate(x,y); c.scale(z,z); c.translate(-x,-y); c.drawLine(x,-20,x,100,P("#5870AD",1,9)); on>0 and q<.5 and glow(c,x,y,430,"#FFC83D",.75*on); rr(c,x-52,92,104,92,14,"#8492B4"); [rr(c,x-58,112+24*i,116,10,5,"#5C6A8E") for i in range(3)]
        c.drawCircle(x,y,r,P("#1D2B5A")); 
        if q>0: c.save(); c.clipRect(skia.Rect.MakeLTRB(x-r-9,y-r-9,x,y+r+9)); c.drawCircle(x,y,r,P("#FFD34D",q)); c.restore(); text(c,"?",x,y+70,210,"#FFFFFF",q,out=10)
        else: c.drawCircle(x,y,r,P("#FFD34D",on))
        c.drawCircle(x,y,r,P("#C9D4F5",1,8)); c.restore()
    def draw(s,c,t):
        T=s.T; n=s.n(t); k=s.k(t); px=lambda m:s.X1-(2-m)/2*(s.X1-s.X0)*2**k; Y,H=s.TY,s.BH; W1=s.w<=t<s.w2; W2=s.w2<=t<s.n0; past=2. if n is None else 2-2**(1-n)
        if n is not None: j=int(n); f=n-j; d=(s.V if t>=T.go else 1/max(.2,next((b-a)/(y-x) for (a,x),(b,y) in zip(s.on,s.on[1:]) if t<b))); g=min(1,f/d/.10); b=g if j%2==0 else 1-g; b=1. if j==0 else b; s.bulb(c,b)
        elif W1 or W2: u=(t-(s.w if W1 else s.w2)); on=1-sm(u,.95,.12) if W1 else sm(u,.95,.12); s.bulb(c,on)
        else: g=pop(t,T.ans,.4) if T.ans<=t<s.w else 1; s.bulb(c,0,1.,.9+.1*g+.012*math.sin(t*5))
        # timeline toward the two-minute mark
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0,Y-10,s.X1,Y+H+10)); rr(c,px(0),Y,s.X1-px(0),H,0,"#0D1428")
        for i in range(max(0,int(k)-2),int(k)+12):
            a,b=2-2.**(1-i),2-2.**(-i)
            if a>=past: break
            x0,x1=px(a),px(min(b,past)); x1-x0>.4 and c.drawRect(skia.Rect.MakeLTRB(x0,Y,x1,Y+H),P("#FFD34D" if i%2==0 else "#3A4C86")); f=x1-x0>70 and b<=past+1e-12; f and text(c,"on" if i%2==0 else "off",(max(x0,0)+x1)/2,Y+H*.66,54,BG if i%2==0 else FG)
        c.restore(); c.drawRect(skia.Rect.MakeLTRB(max(-10,px(0)),Y,s.X1,Y+H),P("#5870AD",1,4,0)); c.drawLine(s.X1,Y-34,s.X1,Y+H+14,P(FG,1,8)); text(c,"2:00",s.X1-8,Y+H+66,54,YEL)
        for m,q in((0,"0:00"),(1,"1:00")): px(m)>40 and (c.drawLine(px(m),Y+H,px(m),Y+H+14,P(DIM,1,4)),text(c,q,px(m),Y+H+62,46,DIM,1,600))
        if n is not None:
            x=px(past); c.drawLine(x,Y-26,x,Y+H+26,P(RED,1,8)); left=120*2**(-n); k>.7 and (text(c,f"slow motion × {2**int(k):,}",s.X0,Y-46,54,YEL,1,800,"l",out=7),text(c,(f"{left:.0f} s left" if left>=10 else f"{left:.2f} s left" if left>=.1 else f"{left:.3f} s left"),s.X0,Y+H+66,54,RED,1,800,"l"))
        ask=T.at("q","After exactly",-.1)
        if ask<=t<T.go: arrow(c,s.X1,Y-190+12*math.sin(t*6),s.X1,Y-52,YEL,e(t,ask,.3),12)
        if T.ans<=t<s.w: label(c,"no answer",540,630,120*pop(t,T.ans+.1,.4),TEAL)
        if W1 or W2 or (s.n0<=t<s.n0+.25):
            for i in range(0,8):
                on=i%2==0; a=e(t,(s.w if on else s.w2)+.25+.16*(i//2),.3)*(1-sm(t,s.n0,.25)); x0,x1=(px(2-2.**(1-i))+px(2-2.**(-i)))/2,(px(2-2.**(-i))+px(2-2.**(-i-1)))/2
                if a<=0: continue
                r=(x1-x0)/2; hh=min(120,r*.9); col="#FFD34D" if on else "#8FA6E8"; p=skia.Path(); yb=Y-6 if on else Y+H+6; sg=-1 if on else 1; p.moveTo(x0,yb); p.cubicTo(x0,yb+sg*hh,x1,yb+sg*hh,x1,yb); c.drawPath(p,P(col,a,7)); w_=min(16,r*.35); c.drawLine(x1,yb,x1-w_,yb+sg*w_,P(col,a,6)); c.drawLine(x1,yb,x1+w_,yb+sg*w_,P(col,a,6))
        if t>=s.x:
            a=e(t,s.x+.1,.35); g=sm(t,s.x+.2,1.5); y=Y-60; c.drawLine(s.X0,y,lerp(s.X0,s.X1-22,g),y,P(TEAL,a,12)); c.drawLine(s.X0,y-18,s.X0,y+18,P(TEAL,a,12)); label(c,"the rule",500,y-30,84,TEAL,a); b=pop(t,T.at("x","Just not",-.05),.35); b>0 and (c.drawCircle(s.X1,y,24*b,P(BG)),c.drawCircle(s.X1,y,24*b,P(RED,1,10)),label(c,"not here",860,y-150,84,RED,min(1,b)))
    def sound(s):
        T=s.T; o=[]
        for a,b in((T.q,s.on[-1][0]),(T.go,T.ans),(s.n0,s.n1)):
            last=None
            for f in range(int(a*120),int(b*120)):
                n=s.n(f/120); j=None if n is None else int(n)
                if j is not None and j!=last: last is not None and o.extend([(f/120,"clack",1500. if j%2==0 else 900.,.9,0),(f/120,"mar",note(9 if j%2==0 else 5),.5,0)]); last=j
        return o+[(s.w+.25+.16*i,"mar",note(9+i),.35,-.3+.2*i) for i in range(4)]+[(s.w2+.25+.16*i,"mar",note(5+i),.35,-.3+.2*i) for i in range(4)]+[(s.w+.95,"clack",900.,.8,0),(s.w2+.95,"clack",1500.,.8,0)]
    def extra(s,T): return [(T.ans-.05,"whoosh"),(s.n1,"whoosh")]
# ---------------------------------------------------------------- one line that fills a square
def hilbert(n):
    """4^n cell centers of the unit square in the order in which the curve visits them (y up)"""
    x=np.array([.5]); y=np.array([.5])
    for _ in range(n): x,y=np.concatenate([y/2,x/2,x/2+.5,1-y/2]),np.concatenate([x/2,y/2+.5,y/2+.5,.5-x/2])
    return np.stack([x,y],1)
class RLine(Round):
    name="The endless line"; ask="A line has zero width.\n*Can it fill a whole square?*"; opts=("completely","almost","never"); ans=0; opt_at="Can one"; run=4.8; take="Zero width, *yet it fills a square*"; take_at=("x","One line"); SAY=TXT["line"]; hold={"a":1.3,"w":.7,"x":1.3}
    disp=[("eighteen ninety-one","1891")]; QX,QY,QS=145,140,790; CH=96; _c={}
    def pts(s,n):
        if n not in s._c: s._c[n]=hilbert(n)
        return s._c[n]
    def pos(s,p): return np.stack([s.QX+p[:,0]*s.QS,s.QY+(1-p[:,1])*s.QS],1)
    def path(s,q): p=skia.Path(); p.addPoly([skia.Point(*v) for v in q.tolist()],False); return p
    def curve(s,c,n,w,u=1.,a=1.,upto=1.,h0=0.,h1=.86):
        """round n of the curve; u<1: still unfolding from the round before; upto: only the first part of it"""
        p=s.pts(n) if u>=1 else lerp(np.repeat(s.pts(n-1),4,0),s.pts(n),u); N=len(p); C=min(s.CH,N-1); key=("p",n)
        if u>=1 and upto>=1 and key in s._c: L=s._c[key]
        else:
            q=s.pos(p); M=max(1,int(round((N-1)*upto))) if n>4 else max(.01,(N-1)*upto); L=[]
            for i in range(C):
                k0,k1=i*(N-1)//C,(i+1)*(N-1)//C
                if k0>=M: break
                z=q[k0:min(k1,int(M))+1]
                if k1>M and M<N-1 and n<=4: f=M-int(M); z=np.concatenate([z,[q[int(M)]*(1-f)+q[min(N-1,int(M)+1)]*f]])
                len(z)>1 and L.append((i/C,s.path(z)))
            if u>=1 and upto>=1: s._c[key]=L
        for f,z in L: c.drawPath(z,P(hsv(lerp(h0,h1,f),.62,1),a,w))
        k=min(N-1,(N-1)*upto); i=int(k); f=k-i; h=p[i]*(1-f)+p[min(N-1,i+1)]*f; return s.pos(h[None])[0]
    def frame_(s,c,a=1.,fill="#0D1428"): c.drawRect(skia.Rect.MakeXYWH(s.QX,s.QY,s.QS,s.QS),P(fill,a)); c.drawRect(skia.Rect.MakeXYWH(s.QX,s.QY,s.QS,s.QS),P("#5870AD",a,5,0))
    def tie(s,T): s.T=T; s.sq=T.at("q","Can one",-.1); s.g=T.at("q","without a single",-.1); s.w=T.start("w")-.1; s.t1=T.at("w","Take this",-.1); s.t2=T.at("w","and replace",.05); s.t3=T.at("w","Then do that",-.05); s.t4=T.at("w","and again",-.05); s.t5=T.at("w","forever",-.05); s.x=T.start("x")-.1
    def seq(s,c,t,L,w=9.):
        """L: (time, round) – each round unfolds from the one before; the last rounds fade over each other"""
        i=max(k for k,(a,_) in enumerate(L) if t>=a or k==0); a,n=L[i]; u=sm(t,a,.55); W=lambda n:max(4.4,w-1.1*(n-3)) if n>3 else w
        if n<=6: s.curve(c,n,lerp(W(max(1,n-1)),W(n),u),u if n>1 else 1.)
        else: u<1 and s.curve(c,n-1,W(n-1)); s.curve(c,n,W(n),1.,u)
        return n
    def draw(s,c,t):
        T=s.T
        if t<T.ans:
            a=e(t,s.sq,.4); a>0 and s.frame_(c,a)
            if t<s.sq: g=sm(t,T.q-.15,.7); q=s.QX+s.QS*g; c.drawLine(s.QX,560,q,560,P(YEL,1,9)); c.drawCircle(q,560,15,P("#FFFFFF")); b=e(t,T.q+.35,.3); text(c,"width: 0",540,490,120,YEL,b)
            elif t<s.g: u=sm(t,s.sq+.1,max(.5,s.g-s.sq-.15)); h=s.curve(c,2,9.,1.,1.,u); c.drawCircle(*h,16,P("#FFFFFF"))
            elif t<T.go: s.seq(c,t,[(s.g-9,2),(s.g,3)]); u=((t-s.g)*.22)%1; p=s.pts(3); k=u*(len(p)-1); i=int(k); h=s.pos((p[i]*(1-k+i)+p[i+1]*(k-i))[None])[0]; t>s.g+.6 and c.drawCircle(*h,16,P("#FFFFFF"))
            else: d=(T.ans-T.go-.5)/5; n=s.seq(c,t,[(T.go-9,3)]+[(T.go+.05+d*i,4+i) for i in range(5)]); tag(c,f"round {n}"); text(c,f"length: {2**n-2.**-n:,.0f} sides",s.QX+s.QS,104,56,YEL,1,800,"r")
        elif t<s.w:
            s.frame_(c); s.curve(c,8,4.4); g=e(t,T.ans,.5); sh=1-e(t,T.ans,.7); sh>0 and c.drawRect(skia.Rect.MakeXYWH(s.QX,s.QY,s.QS,s.QS),P("#FFFFFF",.4*sh)); rg=np.random.default_rng(3); b=T.at("a","Every last",-.05)
            for i,(x,y) in enumerate(rg.random((14,2))*.86+.07):
                a=pop(t,b+.13*i,.3)
                if a>0: x,y=s.QX+x*s.QS,s.QY+y*s.QS; c.drawCircle(x,y,30*a,P("#05080F",.8)); c.drawCircle(x,y,30*a,P("#FFFFFF",1,5)); p=skia.Path(); p.addPoly([skia.Point(x-13*a,y),skia.Point(x-3*a,y+11*a),skia.Point(x+15*a,y-12*a)],False); c.drawPath(p,P("#FFFFFF",1,6))
        elif t<s.x:
            f=1-sm(t,s.w,.4); s.frame_(c); f>0 and s.curve(c,8,4.4,1.,f)
            if t<s.t1: label(c,"1891",540,520,230*pop(t,T.at("w","eighteen",-.1),.4),YEL); text(c,"David Hilbert",540,620,72,FG,e(t,T.at("w","eighteen",.25),.3))
            elif t<s.t2: h=s.curve(c,1,16.,1.,1.,sm(t,s.t1,.8)); c.drawCircle(*h,20,P("#FFFFFF"))
            elif t<s.t3:
                u=sm(t,s.t2,.75); p=s.pts(1); B=s.pts(2); v=sm(t,s.t2+1.0,.5); lk=T.at("w","of itself",.0)
                for q in range(4):
                    i=(t-s.t2-.0)/.0 if False else 0; tgt=s.pos(B[4*q:4*q+4]); src=s.pos(p); g=sm(t,s.t2+.16*q,.6); col=PAL[q]; c.drawPath(s.path(lerp(src,tgt,g)),P(col,1,lerp(16,13,g)))
                g=e(t,lk,.35); [c.drawLine(*s.pos(B[4*q+3][None])[0],*lerp(s.pos(B[4*q+3][None])[0],s.pos(B[4*q+4][None])[0],g),P("#FFFFFF",g,13)) for q in range(3) if g>0]
            else: L=[(s.t3-9,2),(s.t3,3),(s.t4,4),(s.t5,5),(s.t5+.6,6),(s.t5+1.15,7),(s.t5+1.7,8)]; n=s.seq(c,t,L,11.); tag(c,f"round {n}")
        else:
            s.frame_(c); u=sm(t,s.x+.1,2.6); v=e(t,s.x+2.7,.5); u<1 and (lambda h:c.drawCircle(*h,17,P("#FFFFFF")))(s.curve(c,6,9.,1.,1.,u)); u>=1 and s.curve(c,6,9.); v>0 and s.curve(c,8,4.4,1.,v)
    def sound(s):
        T=s.T; o=[(s.sq+.1+i*max(.5,s.g-s.sq-.15)/15,"mar",note(4+i%9),.42,math.sin(i)*.6) for i in range(16)]; d=(T.ans-T.go-.5)/5
        for i in range(5): o+=[(T.go+.05+d*i+.03*j,"mar",note(4+i*2+(j*3)%8),.26,math.sin(j*2.)*.7) for j in range(12+3*i)]
        for i,q in enumerate((s.t3,s.t4,s.t5,s.t5+.6,s.t5+1.15,s.t5+1.7)): o+=[(q+.03*j,"mar",note(4+i*2+(j*3)%8),.26,math.sin(j*2.)*.7) for j in range(12+2*i)]
        return o+[(T.at("a","Every last",-.05)+.13*i,"mar",note(8+(i*4)%9),.4,math.sin(i*2.)*.6) for i in range(14)]+[(s.t1+.2*i,"mar",note(5+2*i),.5,0) for i in range(4)]+[(s.t2+.16*q+.4,"mar",note(7+2*q),.5,-.4+.27*q) for q in range(4)]+[(s.x+.1+2.6*i/60,"mar",note(4+(i*5)%15),.22,math.sin(i*.9)*.7) for i in range(60)]
    def extra(s,T): return [(s.sq,"whoosh"),(s.w,"whoosh"),(s.x,"whoosh")]
# ---------------------------------------------------------------- books beyond the edge of the table
class RStack(Round):
    """from the top: each book sticks out by 1/2, 1/4, 1/6, 1/8 … of a book over the one below; then the center of mass of everything above lies exactly over its edge"""
    name="The leaning stack"; ask="No glue, just balance.\n*How far can the top book get?*"; opts=("half a book","one book","no limit"); ans=2; opt_at="How far"; run=4.8; take="*No limit.* Just very, very slow."; take_at=("w","It gets slower"); SAY=TXT["stack"]; hold={"a":.8,"w":.7,"x":1.4}
    disp=[("two hundred twenty-seven","227"),("thirty-one","31")]; HB=.1; reach=staticmethod(lambda n:sum(.5/i for i in range(1,n+1)))
    def cam(s,n):
        """book width in pixels, table edge x, table top y – so that n books fit"""
        B=min(430,640/(s.HB*n),560/max(1.,s.reach(n))) if n<150 else 28.; return B,(400 if n<150 else 420),(800 if n<150 else 805)
    def tie(s,T): s.T=T; s.add=[T.q-.3,T.at("q","table",-.2),T.at("q","each one",.1)]; s.f=T.at("a","With just",-.1); s.w=T.start("w")-.1; s.h=[T.at("w",p,-.05) for p in("The top one","the next by","then a sixth","an eighth")]; s.g=T.at("w","It gets slower",-.1); s.x=T.start("x")-.1; s.x2=T.at("x","Three books",-.1)
    def books(s,c,n,C,f=1.,hot=(),a=1.):
        """n books; the lowest one is still sliding in when f<1"""
        B,ex,ty=C; h=s.HB*B; r=s.reach(n)-(1-f)*.5/n; right=lambda i:r-s.reach(i-1) if i<n else .5/n-(1-f)*1.4
        th=max(8,.14*B); c.drawRect(skia.Rect.MakeLTRB(-20,ty,ex,ty+th),P("#8A5A33",a)); c.drawRect(skia.Rect.MakeLTRB(-20,ty,ex,ty+th*.28),P("#B47A48",a)); lx=ex-.9*B; B<200 and c.drawRect(skia.Rect.MakeLTRB(lx,ty+th,lx+.25*B,ty+3.75*B),P("#8A5A33",a))
        for i in range(n,0,-1):
            x=ex+right(i)*B; y=ty-(n-i+(1. if i==n else f))*h; col=PAL[(i-1)%6]; k=min(6,h*.16); rr(c,x-B,y+.5,B,h-1,k,col,a*(1 if i<n else min(1,f*2)))
            if h>9: rr(c,x-B*.05-2,y+h*.16,B*.05,h*.68,1,"#FFFFFF",.85*a); rr(c,x-B*.93,y+.5,B*.035,h-1,0,BG,.28*a)
            i in hot and rr(c,x-B,y+.5,B,h-1,k,"#FFFFFF",a,6)
        return ex+r*B,ty-(n-1+f)*h
    def edge(s,c,C,a=1.,top=120): p=P(FG,a*.8,5); p.setPathEffect(skia.DashPathEffect.Make([16,14],0)); c.drawLine(C[1],top,C[1],C[2],p)
    def dim(s,c,x0,x1,y,txt,a=1.,sz=80,col=YEL,dy=-26): a>0 and (c.drawLine(x0,y,x1,y,P(col,a,7)),[c.drawLine(x,y-16,x,y+16,P(col,a,7)) for x in(x0,x1)],text(c,txt,(x0+x1)/2,y+dy,sz,col,a,out=8))
    def draw(s,c,t):
        T=s.T; mixc_=lambda A,B_,u:(math.exp(lerp(math.log(A[0]),math.log(B_[0]),u)),lerp(A[1],B_[1],u),lerp(A[2],B_[2],u))
        if t<T.go:
            n=max(1,sum(t>=q for q in s.add)); f=sm(t,s.add[n-1],.55); C=s.cam(3); x,y=s.books(c,n,C,f if n>1 else e(t,T.q-.3,.3)); a=e(t,T.at("q","How far",-.1),.3); s.edge(c,C,a); a>0 and s.dim(c,C[1],x,y-50,"?",a,120+10*math.sin(t*6),YEL,-30)
        elif t<s.f:
            u=min(1,(t-T.go)/(T.ans-T.go-.15)); v=3+28*u**1.7; n=int(v); C=mixc_(s.cam(n),s.cam(n+1),v-n) if n<31 else s.cam(31); x,y=s.books(c,n,C); s.edge(c,C); s.dim(c,C[1],x,y-34,f"{s.reach(n):.2f}",1.,84); label(c,f"{n} books",780,900,90,FG); t>=T.ans and label(c,"no limit",760,640,140*pop(t,T.ans,.4),TEAL)
        elif t<s.g:
            C=mixc_(s.cam(31),s.cam(4),sm(t,s.f,.45)); x,y=s.books(c,4,C,1.,[i+1 for i,q in enumerate(s.h) if t>=q and (i==3 or t<s.h[i+1])] if t>=s.w else ((1,) if t>T.at("a","the top one") else ())); s.edge(c,C,1.,250)
            if t<s.w: g=pop(t,T.at("a","completely",-.05),.35); g>0 and (label(c,"past the edge",690,300,84*g,TEAL),arrow(c,690,330,690,y-30,TEAL,min(1,g),9)); label(c,"4 books",780,930,90,FG,e(t,s.f,.3))
            else:
                R=[C[1]+(s.reach(4)-s.reach(i))*C[0] for i in range(5)]
                for i,(q,l) in enumerate(zip(s.h,("1/2","1/4","1/6","1/8"))): a=e(t,q,.25); h=s.HB*C[0]; z=fit(l,84,800,(R[i]-R[i+1])*1.0); yl=y+(i+1)*h+20; s.dim(c,R[i+1]+4,R[i]-4,yl,l,a,z,PAL[i],z*.95+8)
        elif t<s.x:
            v=4*(60/4)**sm(t,s.g,max(1.,s.x-s.g)); n=int(v); C=mixc_(s.cam(n),s.cam(n+1),v-n); x,y=s.books(c,n,C); s.edge(c,C); s.dim(c,C[1],x,y-34,f"{s.reach(n):.2f}",1.,84); label(c,f"{n} books",780,900,90,FG)
        else:
            u=sm(t,s.x2,1.5); v=math.exp(lerp(math.log(31),math.log(227.01),u)); n=int(v); C=mixc_(s.cam(31),s.cam(227),u); x,y=s.books(c,n,C); s.edge(c,C,1.,max(60,y-10)); s.dim(c,C[1],x,y-34,"2 books" if u<=0 else f"{s.reach(n):.1f}" if u<1 else "3 books",1.,84); label(c,f"{n} books",770,lerp(900,470,u),lerp(90,100,u),FG)
            if u>.3:      # somebody 1.75 m tall, for scale (a book is 20 cm wide)
                a=sm(u,.72,.28); B=C[0]; fl=C[2]+3.75*B; X=800; H_=8.75*B; c.drawCircle(X,fl-H_*.92,H_*.08,P("#8FA6E8",a)); rr(c,X-H_*.09,fl-H_*.82,H_*.18,H_*.42,H_*.06,"#8FA6E8",a); [rr(c,X+d*H_-H_*.035,fl-H_*.44,H_*.07,H_*.44,H_*.03,"#8FA6E8",a) for d in(-.05,.05)]; c.drawLine(560,fl,1060,fl,P("#5870AD",a,4))
    def sound(s):
        T=s.T; o=[(q+.45,"thud",110.+20*i,.7,-.2) for i,q in enumerate(s.add[1:])]+[(s.add[0]+.4,"thud",110.,.7,-.2)]; last=3
        for f in range(int(T.go*60),int(T.ans*60)):
            n=int(3+28*max(0,min(1,(f/60-T.go)/(T.ans-T.go-.15)))**1.7)
            if n!=last: o+=[(f/60,"clack",500.+12*n,.5,-.2),(f/60,"mar",note(3+n//2),.32,.1)]; last=n
        last=4
        for f in range(int(s.g*60),int(s.x*60)):
            n=int(4*(60/4)**sm(f/60,s.g,max(1.,s.x-s.g)))
            if n!=last: o.append((f/60,"mar",note(3+n//4),.26,.1)); last=n
        return o+[(q,"mar",note(8+2*i),.5,.4-.2*i) for i,q in enumerate(s.h)]+[(s.x2+1.5*i/40,"mar",note(3+i//2),.26,0) for i in range(40)]+[(s.x,"bell",note(9),.35,0),(s.x2+1.5,"bell",note(12),.35,0)]
    def extra(s,T): return [(s.f-.05,"whoosh"),(s.x,"whoosh"),(s.x2,"whoosh")]
ALL=dict(nines=RNines,hotel=RHotel,vase=RVase,bounce=RBounce,snow=RSnow,rope=RRope,army=RArmy,shuffle=RShuffle,horn=RHorn,lamp=RLamp,line=RLine,stack=RStack)
