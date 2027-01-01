"""x07, part 4c: the envelope, the shuffled rules, who picks the rules, eight questions, nine wrong picks, and Bob is still hungry"""
from scenes7b import *
KEYS_=[k for k,_ in rules.RULES]
def plan(order):
    """step at which every country goes when the first eight rules come in this order, and how many are left after each step"""
    G,_=rules.play(order); st_=np.full(N_,99); n=[195]
    for j,g in enumerate(G): st_[ids(g)]=j; n.append(n[-1]-len(g))
    return st_,n
class SceneC(SceneB):
    def ready(s):
        rg=np.random.default_rng(12); s.perm=[]
        while len(s.perm)<6:
            p=rg.permutation(8)
            if all((p!=q).sum()>=6 for q in s.perm+[np.arange(8)]): s.perm.append(p)
        s.pl=[plan(list(p)) for p in s.perm]; s.half=[list(ABC)]; f=IX["jm"]
        for n in(98,49,25,13,7,4,2,1): q=[i for i in s.half[-1] if i!=f]; k=sorted(rg.choice(len(q),n-1,replace=False)) if n>1 else []; s.half.append(sorted([f]+[q[j] for j in k],key=RK.get))
        s.hl=[layout(len(q),60,1400,250,1050,170.) for q in s.half]; s.ht=[W("k7",w,-.06) for w in("Ninety","Forty","Twenty-five","Thirteen","Seven","Four.","Two.","One.")]; rg=np.random.default_rng(3); s.cyc=[int(i) for i in rg.permutation(N_)[:40]]; super().ready()
    def board(s,c,x0,y0,cw,ch,cols,alive,a=1.,low=.12):
        for n,i in enumerate(ABC): q,w=divmod(n,cols); v=alive(i); card_flag(c,CC[i],x0+w*cw+cw/2,y0+q*ch+ch/2,cw-7,a*(low+(1-low)*v),h=ch-7,lw=1.)
    def base_(s,c,t): s.column(c,t); s.says(c,t)
    def do_envelope(s,c,t,a,b,al_):
        u=float(sm(t,a+.05,.6)); to=AT["k2"]-.55; o=float(sm(t,to,.35)); r=float(sm(t,to+.25,.45)); x,y,w=1806+(729-1806)*u,736+(640-736)*u,128+(640-128)*u
        if r>0: Y=y-60-330*r; panel(c,x-250,Y-170,500,420,1.,24,"#FFFFFF","#C9A24A",1.); card_flag(c,"mx",x,Y-20,330,1.,lw=3); text(c,"MEXICO",x,Y+190,76,"#15204A",1,900)
        env(c,x,y,w,t,o,1.,rot=(1-u)*3); s.base_(c,t); t>AT["k3"]-.1 and big(c,"???",300,330,150,t,AT["k3"],b,ORG,rot=-8)
    def do_shuffle(s,c,t,a,b,al_):
        k="k4"; T0=[W(k,"I shuffle",-.15),W(k,"I shuffle again",-.15)]; R1=[W(k,"Mexico and Egypt",-.02),W(k,"Mexico and Egypt",-.02,1)]; e=W(k,"Every",-.05); R=[(T0[0],R1[0]),(T0[1],R1[1])]+[(e+.52*j,e+.52*j+.40) for j in range(3)]; end=W(k,"So Mexico",-.1); n=sum(q[0]<=t for q in R)-1; cur=np.arange(8) if n<0 else s.perm[n]; old=np.arange(8) if n<1 else s.perm[n-1]; X=lambda j:110+j*176
        ta,tb=R[n] if n>=0 else (1e9,1e9+1); sh=min(.55,(tb-ta)*.35); m=float(sm(t,ta,sh)); step=(t-ta-sh)/max(.01,(tb-ta-sh))*8 if n>=0 else -1; st_,ln=s.pl[max(0,n)]
        panel(c,26,118,1406,232,al_)
        for j in range(8):
            r=int(cur[j]); j0=int(np.where(old==r)[0][0]); x=X(j0)+(X(j)-X(j0))*m; y=205-70*math.sin(m*PI)*(1 if r%2 else -1)*(0<m<1); on=n>=0 and step>=j; rr(c,x-58,y-58,116,116,22,GOLD if on else "#3A4680",al_); icon(c,KEYS_[r],x,y,42,al_,INK if on else "#FFFFFF"); on and text(c,str(ln[j+1]),X(j),326,50,"#FFFFFF" if ln[j+1]>2 else GREEN,al_,900)
        s.board(c,40,372,58,51,16,lambda i:1. if n<0 or st_[i]>step or st_[i]==99 else 0.,al_); done=n>=0 and step>=7.6
        for j,q in enumerate(("mx","eg")): u=min(1.,max(0.,(t-tb+.02*(1-j))/.18)) if n>=0 else 0.; (done or u>0) and (card_flag(c,q,1196,490+j*300,300*max(.01,u),al_,lw=6,col=GREEN),text(c,NAME[IX[q]],1196,490+j*300+160,52,"#FFFFFF",al_*u,900))
        t>end and (rr(c,40,560,1370,220,40,INK,.86*al_*float(sm(t,end,.2))),big(c,"MEXICO HAD ALREADY WON",729,640,84,t,end,b,GOLD),big(c,"BEFORE THE FIRST BITE",729,722,56,t,W(k,"before the",-.05),b)); s.base_(c,t)
    def do_power(s,c,t,a,b,al_):
        t2=AT["k6"]-.1; t3=W("k6","You want Qatar",-.1)
        if t<t2:
            p=W("k5","I picked",-.05); q=W("k5","you can make",-.05); big(c,"I PICKED",729,330,190,t,p,q-.1,ORG); big(c,"THE RULES",729,540,190,t,p+.35,q-.1,ORG)
            if t<p: big(c,"THE MOST|IMPORTANT PART".split("|")[0],729,400,120,t,W("k5","the most",-.05),p-.05); big(c,"IMPORTANT PART",729,540,120,t,W("k5","important",-.05),p-.05)
            if t>q: d=t-q; j=int(13*(1-math.exp(-d*1.1))*2.2); i=s.cyc[j%40]; s.ball(c,i,729,590,230,t,al_,1,mood=1.); crown(c,729,388,230,al_,0); big(c,"ANY COUNTRY CAN WIN",729,210,86,t,q,t2,GOLD); text(c,NAME[i],729,960,fit(NAME[i],90,900,1200),"#FFFFFF",al_,900)
        else:
            one=t<t3; t0=t2 if one else t3; te=W("k6","Eaten",-.02) if one else W("k6","Eaten",-.02,1); k="np" if one else "qa"; L=("IS YOUR FLAG","A RECTANGLE?") if one else ("DOES YOUR NAME","NOT START WITH A Q?"); tq=W("k6","Your flag" if one else "Your name",-.05); g=float(sm(t,te,.22)); s.board(c,40,130,93,71,15,lambda i:1. if CC[i]==k else 1-g,al_,low=.05) if g<1 else None
            if tq<t<te+.25: rr(c,150,420,1160,300,40,INK,.90*al_); big(c,L[0],729,510,92,t,tq,te+.25); big(c,L[1],729,630,92,t,tq+.08,te+.25)
            if t>te:
                u=min(1.,(t-te)/.3); k2=u*(1+.2*math.sin(u*PI)); c.save(); c.translate(729,530); c.scale(k2,k2); c.drawCircle(0,0,430,skia.Paint(AntiAlias=True,Shader=rad(0,0,430,(("#FFC83D",.38*al_,0),("#FF8A3C",0,1)))))
                if one: im=s.__dict__.get("_np") or s.__dict__.setdefault("_np",load(W7+"r43/np_free.png")); c.drawImageRect(im,skia.Rect.MakeXYWH(-120,-270,720,540),SP,skia.Paint(Alphaf=al_))
                else: card_flag(c,"qa",0,0,620,al_,lw=6)
                crown(c,0,-285,200,al_,0); c.restore(); big(c,("NEPAL" if one else "QATAR")+" WINS!",729,930,120,t,te+.1,b,GOLD)
        s.base_(c,t)
    def do_half(s,c,t,a,b,al_):
        k=sum(t>=q for q in s.ht); P0=[{i:p for i,p in zip(q,l[0])} for q,l in zip(s.half,s.hl)] if not s.__dict__.get("_hp") else s._hp; s._hp=P0; tq=s.ht[k-1] if k else -9; u=float(sm(t,tq+.04,.34)); big(c,"8 QUESTIONS",729,176,104,t,W("k7","eight",-.05),s.ht[0],GOLD); big(c,"ANY COUNTRY",729,176,104,t,W("k7","any country",-.05),W("k7","Because",-.1),"#FFFFFF") if False else None
        if k:
            for j in range(8): x=180+j*157; on=j<k; pu=1+.4*math.exp(-7*max(0,t-s.ht[j]))*on; rr(c,x-56*pu,176-46*pu,112*pu,92*pu,20,GOLD if on else "#2A3566",al_); text(c,"?" if not on else str(len(s.half[j+1])),x,176+21,fit("000",58,900,90),INK if on else "#8FA2FF",al_,900)
        for i in s.half[max(0,k-1)]:
            x0,y0=P0[max(0,k-1)][i]; R0=s.hl[max(0,k-1)][1]
            if k and i not in P0[k]:
                v=(t-tq)/.35
                if v<1: s.ball(c,i,x0,y0+260*v*v,R0*(1-.6*v),t,al_*(1-v))
                continue
            x,y,R=(x0,y0,R0) if not k else (x0+(P0[k][i][0]-x0)*u,y0+(P0[k][i][1]-y0)*u,R0+(s.hl[k][1]-R0)*u); s.ball(c,i,x,y,R,t,al_,face_=R>44,mood=.9); R>44 and k and u>.9 and s.lbl(c,i,x,y,R,s.hl[k][2],al_)
        if k==8 and t>tq+.35: crown(c,P0[8][IX["jm"]][0],P0[8][IX["jm"]][1]-150,170,al_,0)
        s.base_(c,t)
    def do_gut(s,c,t,a,b,al_):
        big(c,"GUT'S PICKS",729,190,90,t,a,b,ORG); m=AT["k9"]-.05
        for j,(k,_) in enumerate(PICK):
            x=150+(j%5)*290+(145 if j>4 else 0); y=380+(j//5)*250; u=min(1.,max(0.,(t-a-.06*j)/.2)); g=u*(1+.25*math.sin(u*PI)); tx=a+.55+.07*j
            if u: chip(c,IX[k],x,y,80*g,al_*(.5 if t>tx else 1.),ring=RED if t>tx else None); text(c,SN[IX[k]],x,y+122,fit(SN[IX[k]],34,800,260),"#FFFFFF",al_,800); icon(c,KEYS_[j],x+84,y-62,30,al_,GOLD); t>tx and cross(c,x,y,46*min(1.,(t-tx)/.12),al_,14.)
        big(c,"9 OUT OF 9: WRONG",729,890,92,t,m,W("k9","With",-.1),RED); big(c,"BY PURE LUCK: 1 IN 46,000",729,890,84,t,W("k9","With",-.05),AT["k10"]-.05,GOLD); big(c,"SPECIAL!",729,890,130,t,AT["k10"],b,GREEN,rot=-3); t>AT["k11"]-.3 and confetti(c,t,AT["k11"]-.3); s.base_(c,t)
    def do_cta(s,c,t,a,b,al_):
        tb=AT["k13"]-.3; z=float(sm(t,tb,.5)); ts=Z_("k14")+.30; te=ts+.95; g=float(sm(t,ts-.1,.35))*(1-float(sm(t,te-.06,.12))); v=max(0.,min(1.,(t-ts)/(te-ts)))
        x,y,R,_=s.bobat(t); X,Y=x+(700-x)*z,y+(500-y)*z; Rb=R+(300-R)*z; f=1-z
        if f>0:
            big(c,"YOUR SCORE?",729,250,110,t,W("k12","how many",-.05),tb,"#FFFFFF"); big(c,"? / 9",729,420,190,t,W("k12","nine questions",-.05),tb,GOLD); w=W("k12","which rules",-.05); big(c,"WHICH RULES MAKE",729,640,92,t,w,tb,CYAN); big(c,"YOUR COUNTRY WIN?",729,745,92,t,w+.12,tb,CYAN); q=W("k12","comments",-.1); big(c,"WRITE THEM DOWN!",729,900,84,t,W("k12","Write",-.05),tb,ORG); W("k12","Write")<t<tb and arrow(c,729,960,729,1046+8*math.sin(t*7),ORG,14,f)
        s.drawbob(c,t,X,Y,Rb,tools=z,look=(-.9+1.75*z,-.35-.25*z),gulp=1.15*g,brow=.5*z,lid=.0 if z>.5 else .1,big=1.1)
        if v<1:
            if v<=0: s.duo(c,t,cards=False)
            else:
                w=v**2.1; x0,y0=1558,930; x1,y1=x0+(X-x0)*w,y0+(Y+40-y0)*w-90*math.sin(v*PI); th=math.atan2(Y+40-y0,X-x0); q=1+2.3*max(0.,(v-.15)/.85)**2; mth(c,1806,1060,232,t,mood=-1.,shock=1.,look=(-1.,.4)); c.save(); c.translate(x1,y1); c.rotate(math.degrees(th)); c.scale(q*(1-.6*w),(1-.6*w)/q**.6); c.rotate(-math.degrees(th)); gut(c,0,130,232,t,say=1.,mood=-1.,brow=-1.,arms=1.,shock=1.); c.restore()
        else: mth(c,1806,1060,232,t,mood=-.6,shock=.6*(1-min(1.,(t-te)/.8)),look=(-1.,.4)); big(c,"BURP!",700+30*math.sin(t*50)*max(0,1-(t-te-.25)*3),860,150,t,te+.25,b+9,ORG,rot=-5)
        s.says(c,t,side=-1); k=float(sm(t,b-.34,.28)); k>0 and c.drawPaint(P("#000000",k))
