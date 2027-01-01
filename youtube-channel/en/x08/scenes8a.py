"""x08, part 3: the opening, the rules, and the lottery down to the last three"""
from show8 import *
DRAW={"x":("X","x1"),"y":("Y","y1"),"b":("B","b1"),"j":("J","j1"),"a":("A","a1"),"s":("S","s1"),"v":("V","v1"),"t":("T","t1"),"n":("N","n1"),"g":("G","g1"),"fin":("R","f7"),"up":("Q","u5")}
SEEDS={"x":11,"y":12,"b":13,"j":14,"a":15,"s":16,"v":17,"t":18,"n":19,"g":20,"fin":21,"up":31}
def pool(sc):
    """the letters that are still in the machine before the ball of scene sc"""
    l=DRAW[sc][0]; o=A8.GAME1 if sc!="up" else A8.GAME2; return [q for q in A8.ABC26 if q not in o[:o.index(l)]]
def ring(c,t,t0,t1,X,Y,R=64):
    """the countdown"""
    if not t0<=t<t1: return
    z=t1-t; d=int(math.ceil(z/((t1-t0)/3))); v=1-z/(t1-t0); c.drawCircle(X,Y,R*1.35,P("#060818",.72)); c.drawCircle(X,Y,R,P("#FFFFFF",.16,11)); c.drawArc(skia.Rect.MakeLTRB(X-R,Y-R,X+R,Y+R),-90,360*(1-v),False,P(GOLD,1,11)); e=1+.25*math.exp(-8*((t-t0)%((t1-t0)/3))); text(c,str(d),X,Y+.42*R*e,1.19*R*e,"#FFFFFF",1,900)
def first(s_):
    """positions of the letters that are new in the word"""
    seen=set(); o=[]
    for j,ch in enumerate(s_):
        q=pl(ch)
        if q and q not in seen: seen.add(q); o.append(j)
    return o
def tiles(c,t,s_,x,y,z,t0=-9.,hit={},handles=None,dim=(),a=1.,step=.02,bg="#26305F"):
    """a word on squares, middle at x,y; hit: position → color of the square; handles: position → second"""
    n=len(s_); X=x-(n-1)/2*z
    for j,ch in enumerate(s_):
        if ch==" ": continue
        u=pop(t,t0+step*j,.2,.3); h=min(1.3,pop(t,handles[j],.22,.5)) if handles and j in handles else 0.
        if u>0: tile(c,ch,X+j*z,y,z*u,"#FFFFFF" if j not in dim else "#8C98C8",hit.get(j,bg),a*(.40 if j in dim else 1.),handle=h)
    return [X+j*z for j in range(n)]
def tongue(c,x0,y0,x1,y1,u,w=34.):
    """Bob's tongue from x0,y0 to x1,y1, u 0…1 stretched"""
    if u<=0: return
    X,Y=x0+(x1-x0)*u,y0+(y1-y0)*u; z=skia.Path().moveTo(x0,y0).cubicTo(x0-(x0-X)*.30,y0+90*u,X+(x0-X)*.35,Y-70*u,X,Y); c.drawPath(z,P("#8E1F38",1,w+9)); c.drawPath(z,P("#FF6F7D",1,w)); c.drawPath(z,P("#FFB0B6",.55,w*.22)); c.drawCircle(X,Y,w*.86,P("#8E1F38")); c.drawCircle(X,Y,w*.74,P("#FF6F7D")); c.drawCircle(X-w*.2,Y-w*.25,w*.2,P("#FFD0D4",.8))
def planet(c,i,x,y,R,t,t0=-9.,a=1.,**k):
    u=pop(t,t0,.28,.3)
    if u>0: c.drawCircle(x,y,R*u*1.10,skia.Paint(Color4f=skia.Color4f(.6,.8,1.,.20*a),AntiAlias=True,MaskFilter=blur(R*.10))); ball(c,i,x,y,R*u,t,a,1,**k)
class SceneA(Show8):
    # --- the opening ------------------------------------------------------------------
    def do_names(s,c,t,a,b,al_):
        e=float(sm(t,.55,1.75)); z=3.0+(1-3.0)*e; g=WALL0[IX["ca"]]; fx,fy=g[0]+70,g[1]+40; px_,py_=fx+(960-fx)*e,fy+(540-fy)*e; c.save(); c.translate(960,540); c.scale(z,z); c.translate(-px_,-py_); q=W("o1"," A ",-.10); s.wall(c,t,"open","A",1.,dim=.35*float(sm(t,q,.4)),warm=lambda i: q+.55*(WALL[i][0]/1400)+.0004*WALL[i][1]); x,y,R=s.bobat(t); s.drawbob(c,t,x,y,R,tools=1.,look=(-1.,0.)); c.restore()
    def do_gulpa(s,c,t,a,b,al_):
        s.wall(c,t,"open",meal="open",dim=.35*(1-float(sm(t,MEAL["open"]["b"],.4)))); x,y,R=s.bobat(t); k=1+.16*float(sm(t,a,.3))*(1-float(sm(t,MEAL["open"]["b"]+.1,.4))); s.drawbob(c,t,x,y,R*k,look=(-1.,-.1)); t1=W("o3","One letter",-.05); t2=W("o3","one hundred",-.05)
        t1<t and (None,lball(c,"A",440,420,150*pop(t,t1),turn(.12*math.sin(t*2),.05)),big(c,"1 LETTER",900,420,120,t,t1+.05,b),big(c,"166 COUNTRIES GONE",729,720,118,t,t2,b,RED,rot=-2))
    def do_wall(s,c,t,a,b,al_):
        q=AT["o5"]-.05; s.wall(c,t,"rules0" if 0 else "g1","",1.,t0=a); x,y,R=s.bobat(t); s.drawbob(c,t,x,y,R,say=max(lips(t,"B"),.9*fade(t,a,a+.6,.1,.2)),look=(-1.,0.)); rg=np.random.default_rng(6); L=[l for l in A8.ABC26 if l!="A"]
        for j,l in enumerate(L):      # the other 25 circle around Bob
            t0=W("o4","twenty",-.1)+.03*j; u=float(sm(t,t0,.5))*(1-float(sm(t,q,.4)))
            if u>0: w=j*2*PI/25+t*.9; r=(232+18*math.sin(j*2.1))*(.2+.8*u); lball(c,l,x+r*math.cos(w),y+r*.96*math.sin(w),27*u,turn(.5*math.sin(t*2+j),.3*math.sin(t*1.7+j*2)))
        t1=W("o4","only one",-.05)
        if t1<=t<q:      # a light that jumps from name to name
            k=int((t-t1)*14); i=ALPH[(k*67+31)%N_]; g=WALL0[i]; c.drawRoundRect(skia.Rect.MakeLTRB(g[0]-g[2]-8,g[1]-g[2]-8,g[3]+wide(UP[i])*g[5]+10,g[1]+g[2]+8),12,12,P(GOLD,1,6))
        big(c,"FIND",1683,760,110,t,q,b,GOLD,rot=-2); big(c,"YOUR COUNTRY!",1683,860,58,t,W("o5","yours",-.05),b); u=t-Z_("o5"); u>0 and ring(c,t,Z_("o5"),b,1683,985,44)
    # --- the rules ----------------------------------------------------------------------
    def do_machine(s,c,t,a,b,al_):
        k="r2"; tc=W(k,"They come",.55); ob=("pe","cu","ml"); th=W(k,"has that",-.05); te=W(k,"Bob eats",.10); tl=W(k,"The last",-.05); x,y,R=s.bobat(t); mo=s.mouth(t); sim=lotto(26,7,16.)
        machine(c,t,sim,tc,list(A8.ABC26),"U",cx=440,cy=640,R=300); big(c,"26 LETTERS",440,1035,64,t,W(k,"twenty-six",-.05),b,GOLD); outball(c,t,sim,tc,"U",tc+.75,cx=440,cy=640,R=300,to=(1120.,330.),big_=128.)
        for j,q in enumerate(ob):
            i=IX[q]; t0=W(k,"If your",-.1)+.12*j; u=pop(t,t0); f=96.; g=(900.,590+j*165.,58.,985.,590+j*165+34.,f); T=te+.50+.28*j if q!="ml" else 1e9
            if u>0: train(c,i,g,t,T,mo,"U" if t>=th else "",1.); 
            if q=="ml" and t>=tl: crown(c,900,590+j*165-58,92*pop(t,tl),rot=-8); tag(c,"WINS!",1110,1018,54,INK,pop(t,tl)>.5,bg=GOLD)
        s.column(c,t,tools=float(sm(t,a,.5))*(1-float(sm(t,AT["r3"]-.2,.3))),look=(-.6,-.2)); q=W(k,"Bob",-.05); big(c,"BOB",1683,472,74,t,q,W(k,"And these"),ORG); tag(c,"ON A DIET",1683,458,40,GOLD,fade(t,AT["r1"]+.3,AT["r2"]))
    def do_handles(s,c,t,a,b,al_):
        if t<W("r3","Saint",-.05):      # Gut looks for a really long name
            k_=int((t-a)*7); lg=[i for i in ALPH if len(UP[i])>15]; i=lg[(k_*5+2)%len(lg)]; s.wall(c,t,"g1","",al_,mark={i:"#FFB04A"}); s.column(c,t); s.says(c,t); return
        i=IX["vc"]; t0=W("r3","Saint",-.05); L=("SAINT VINCENT","AND THE","GRENADINES"); J="".join(L); F_=first(J); tg=W("r4","Bob needs",.25); q=max(0.,float(sm(t,tg,.16))-float(sm(t,tg+.85,.18))); pull=float(sm(t,tg+.16,.5))-float(sm(t,tg+.85,.10)); mo=s.mouth(t); z=93.; n=0; up_=float(sm(t,AT["r6"]-.15,.45)); th=W("r4","handle",-.10); tc=W("r5","twelve",-.1); V_=None; cnt=0
        c.save(); c.translate(95*pull,-22*pull); c.rotate(-2.2*pull,729,420)
        for r,l in enumerate(L):
            h={}; hi={}; dim=[]
            for j,ch in enumerate(l):
                k=n+j
                if ch==" ": continue
                if k in F_: m=F_.index(k); h[j]=th+.035*m; tq=tc+.085*m; on=t>=tq; cnt+=on; hi[j]="#C77A1E" if on else "#26305F"
                elif t>=th: dim.append(j)
            X=tiles(c,t,l,729+3*math.sin(t*50)*(pull>.1),(250+150*r)*(1-up_)+(190+132*r)*up_,z*(1-.12*up_),t0+.10*r,hi,h,dim)
            if r==0: V_=(X[6],(250+150*r))
            n+=len(l)
        c.restore(); planet(c,i,1310,420*(1-up_)+330*up_,92*(1-.15*up_),t,t0,mood=.8-1.8*pull,fear=pull,look=(.9,.3)); q>0 and tongue(c,mo[0]-10,mo[1]+10,V_[0]+95*pull,V_[1]-52-22*pull,q)
        t>=tc and t<AT["r6"]-.1 and (text(c,str(cnt),640,920,190,GOLD,1,900),text(c,"HANDLES",760,905,92,"#FFFFFF",1,900,"l"))
        if t>=AT["r6"]-.15:      # Fiji
            f=IX["fj"]; t1=W("r6","Fiji",-.05); planet(c,f,190,800,104,t,t1,mood=1.); H={0:W("r6","F, I",-.05),1:W("r6","I, J",-.05),2:W("r6","J.",-.05)}; tiles(c,t,"FIJI",600,810,150,t1,{j:"#C77A1E" for j,v in H.items() if t>=v},H,[3] if t>=H[2] else []); k=sum(t>=v for v in H.values()); tt=W("r6","Only three",-.05); k and (text(c,str(k),1010,860,170,GOLD,1,900),text(c,"HANDLES",1085,845,72,"#FFFFFF",1,900,"l")); big(c,"NOBODY HAS FEWER",729,985,58,t,W("r6","No country",-.05),b,CYAN)
        s.column(c,t); s.says(c,t)
    # --- the lottery --------------------------------------------------------------------
    def do_draw(s,c,t,a,b,al_):
        sc=next(n for n,x,a_,b_ in [(x[1],0,x[2],x[3]) for x in STG if x[0]=="draw"] if a_<=t<b_+.06 and abs(a_-a)<.01); l,k=DRAW[sc]; s.strip(c,t); s.draw_(c,t,l,AT[k],pool(sc),SEEDS[sc],al_); s.column(c,t); s.says(c,t)
        if sc=="y" and t>=AT["y3"]: tag(c,"THE LETTER Y",729,890,58,GOLD,pop(t,AT["y3"])>.4)
        if sc=="fin": t<AT["f7"]-.9 and [chip(c,IX[q],1290,330+150*j,46,1.) or text(c,SN[IX[q]],1290,408+150*j,28,"#FFFFFF",1,800) for j,q in enumerate(("cl","ma","pe"))]
    def do_askx(s,c,t,a,b,al_):
        s.strip(c,t); s.wall(c,t,"g1","",.16); panel(c,120,150,1220,890,al_,34); big(c,"ONLY 2 COUNTRIES",729,240,84,t,W("x2","Only",-.05),b); big(c,"HAVE AN",640,340,84,t,W("x2","have an",-.05),b); u=pop(t,W("x2","have an",-.05)); u>0 and lball(c,"X",950,340,74*u,turn(.15*math.sin(t*2),.05)); q0,q1=ask("x")
        for j,X in enumerate((430,1030)):
            z=pop(t,W("x2","Do you",-.05)+.12*j)
            if z>0: c.save(); c.translate(X,620); c.scale(z,z); rr(c,-240,-150,480,300,34,"#26305F",.95*al_); rr(c,-240,-150,480,300,34,"#9FB0FF",.9*al_,5); text(c,"?",0,72+6*math.sin(t*5+j),210,GOLD,al_,900); c.restore()
        ring(c,t,q0,q1,729,900); s.column(c,t); s.says(c,t)
    def topball(s,c,t,l,a):
        """the letter of this round stays on top of the list until it lies in the alphabet"""
        D_=dict(DRAWN[seg(t)]); u=min(1.,max(0.,(t-D_[l]-.05)/.5)); j=A8.ABC26.index(l)
        if u<1 and t>=a: e=float(sm(u,0,1.)); lball(c,l,729+(47+j*41.5-729)*e,560+(60-560)*e-90*math.sin(PI*e),226+(18-226)*e**.6)
    def do_hit(s,c,t,a,b,al_):
        sc=next(x[1] for x in STG if x[0]=="hit" and abs(x[2]-a)<.01); s.strip(c,t); m=MEAL[sc]; G=None
        if sc=="x": G=s.places("hx",lambda: rows(ids(["mx","lu"]),fmax=150.,q=1.))
        s.eaten(c,t,sc,a,G); s.topball(c,t,m["l"],a)
        if sc=="x":
            g=G[IX["mx"]]; t0=W("x4","Mexico",-.05); T=m["T"][IX["mx"]]; t0<=t<T-.2 and (crown(c,g[0],g[1]-g[2]*.86,g[2]*1.25*pop(t,t0),rot=-6),tag(c,"LAST TIME: CHAMPION",g[3]+330,g[1]-g[2]-34,44,INK,pop(t,t0)>.5,bg=GOLD)); big(c,"GONE!",900,G[IX["mx"]][1],130,t,T+.1,b,RED,rot=-4)
        if sc=="y": t0=W("y5","only one",-.05); i=IX["ye"]; t>=t0 and (c.drawRect(skia.Rect.MakeLTRB(0,110,1446,1080),P("#060818",.0)),big(c,"THE ONLY ONE THAT STARTS WITH Y",729,940,64,t,t0,m["T"][i]-.1,GOLD))
        if sc in("b","a"): n={"b":"43 COUNTRIES","a":"111 COUNTRIES"}[sc]; k,ph={"b":("b2","Forty-three"),"a":("a3","One hundred")}[sc]; big(c,n,729,600,130,t,W(k,ph,-.05),b,GOLD,rot=-3)
        s.column(c,t); s.says(c,t)
    def do_left(s,c,t,a,b,al_):
        sc=next(x[1] for x in STG if x[0]=="left" and abs(x[2]-a)<.01); s.strip(c,t); v=IX["vc"]; s.wall(c,t,"g1","",al_,dim=.0,mark={v:"#FFB04A"})
        if sc=="j":
            t0=AT["j5"]-.05; u=min(1.,max(0.,(t-t0)/.25))
            if u>0: c.drawRect(skia.Rect.MakeLTRB(0,110,1446,1080),P("#060818",.62*u)); tk=W("j5","chance",-.05); planet(c,v,360,420,130,t,t0,mood=1.); big(c,"12 HANDLES",920,350,110,t,W("j5","twelve",-.1),b); big(c,"4 BALLS",920,490,110,t,W("j5","four balls",-.05),b); big(c,"SURVIVES: 1 IN 15",729,770,140,t,W("j5","one in",-.05),b,GOLD)
        s.column(c,t); s.says(c,t)
    def board(s,c,t,a,meal=None,hit="",marks=True,al_=1.,n=None):
        """the planets that are still there, big; the ones of this meal fly into Bob's mouth"""
        S_="g1"; T_m=MEAL[meal]["T"] if meal else {}; key=f"b{meal or a}"; L=s.places(key,lambda: grid([i for i in ALPH if DEAD[S_][i]>a],y1=930.)); mo=s.mouth(t); pk={IX[p[0]]:col for PK,col in((PICKG,"#FB8A34"),(PICKM,BLUE)) for p in PK if p[1]<=t<p[2] and DEAD[S_][IX[p[0]]]>t and p is [q for q in PK if q[1]<=t<q[2]][-1]}
        for i in sorted(L,key=lambda i:-T_m.get(i,1e9)):
            T=T_m.get(i,1e9); g=L[i]; u=pop(t,a+.03*RK[i]/10,.25,.2)
            if T+.9<t or u<=0: continue
            u<1 and (c.save(),c.translate(g[0],g[1]),c.scale(u,u),c.translate(-g[0],-g[1])); marks and i in pk and T>t+FL_+.1 and c.drawCircle(g[0],g[1],g[2]*1.10,P(pk[i],al_,g[2]*.09)); train(c,i,g,t,T,mo,hit,al_,calm=not meal); u<1 and c.restore()
        meal and crumbs(c,t,mo); return L
    def do_grid(s,c,t,a,b,al_):
        s.strip(c,t); s.board(c,t,a); big(c,"14 LEFT",729,1000,130,t,a+.1,W("a5","Is yours",-.1),GOLD); t0=W("a5","Then pick",-.05); big(c,"PICK A NEW ONE!",640,1000,110,t,t0,AT["a6"],"#FFFFFF"); ring(c,t,Z_("a5"),AT["a6"],1270,1000,50); s.column(c,t); s.says(c,t)
    def do_look(s,c,t,a,b,al_):
        q0,q1=ask("s"); s.strip(c,t); s.board(c,t,a,"s","S" if t>=q1 else ""); big(c,"WHO HAS AN S?",640,1000,118,t,AT["s2"]-.05,q1,GOLD); ring(c,t,q0,q1,1270,1000,50); s.topball(c,t,"S",a); s.column(c,t); s.says(c,t)
    def do_none(s,c,t,a,b,al_):
        s.strip(c,t); s.board(c,t,a); s.topball(c,t,"V",a); k=math.sin((t-a)*2.6); t0=AT["v3"]-.05; big(c,"NOBODY!",729,1000,140,t,t0+.35,b,RED); x,y,R=s.bobat(t); w=float(sm(t,a+.2,.3))*(1-float(sm(t,t0,.3))); s.drawbob(c,t,x,y,R,look=(k*w-.5*(1-w),-.5),smile=1-1.7*float(sm(t,t0,.3)),brow=-.9*float(sm(t,t0,.3))); s.duo(c,t); s.says(c,t)
    def do_eat(s,c,t,a,b,al_):
        sc=next(x[1] for x in STG if x[0]=="eat" and abs(x[2]-a)<.01); s.strip(c,t); s.board(c,t,a,sc,MEAL[sc]["l"]); s.topball(c,t,MEAL[sc]["l"],a); sc=="n" and big(c,"4 LEFT",729,1000,130,t,W("n2","four",-.05),b,GOLD); s.column(c,t); s.says(c,t)
