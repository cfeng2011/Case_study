"""x08, part 5: upside down, four letters, your turn"""
from scenes8b import *
CUT={1:"A",2:"AE",3:"AEO",4:"AEOI"}
class SceneC(SceneB):
    # --- upside down ------------------------------------------------------------------------
    def do_flip(s,c,t,a,b,al_):
        t2=W("u2","Now you",-.05); t3=W("u2","If you",-.05); t4=AT["u3"]-.1; t5=W("u4","I'm taking",-.05)
        big(c,"REMATCH!",729,540,190,t,AT["u1"]-.1,W("u1","Upside",-.05),ORG,rot=-3); big(c,"UPSIDE DOWN",729,540,190,t,W("u1","Upside",-.05),t2,GOLD)
        if t2<=t<t4:
            al1=fade(t,t2,t4,.15,.12); lball(c,"K",729,300,150*pop(t,t2),turn(.15*math.sin(t*2),.05),al1); rows_=(("dk","K",t2+.25,"STAYS",GREEN),("it","",t3+.1,"EATEN",RED))
            for j,(k,h,q,w_,col) in enumerate(rows_):
                y=590+200*j; i=IX[k]; z=pop(t,q)
                if z>0: ball(c,i,330,y,66*z,t,al1,1,mood=1. if not j else -.9,fear=0. if not j else .6); word(c,UP[i],430,y+36,100*min(1.,z),h,"#FFFFFF",GREEN,al1); tag(c,w_,1230,y,60,INK,al1*min(1.,z),bg=col)
        if t>=t4:
            f=IX["fj"]; e=float(sm(t,t5-.2,.35)); z=1-e
            if z>0: planet(c,f,729,430,150,t,t4+.1,z); tiles(c,t,"FIJI",729,760,170,t4+.15,a=z); big(c,"ONLY 3 LETTERS",729,930,80,t,W("u4","Not",-.05),t5-.05,RED)
            if t>=t5-.1:
                L=("DEMOCRATIC","REPUBLIC OF","THE CONGO"); F_=first("".join(L)); n=0; i=IX["cd"]; planet(c,i,729,225,96,t,t5,mood=1.)
                for r,l in enumerate(L): h={j:t5+.25+.05*F_.index(n+j) for j,ch in enumerate(l) if n+j in F_}; tiles(c,t,l,729,425+148*r,112,t5+.10*r,{j:"#C77A1E" for j in h if t>=h[j]},h); n+=len(l)
                k=sum(t>=t5+.25+.05*m for m in range(17)); text(c,str(k),640,985,170,GOLD,1,900); text(c,"LETTERS",770,968,88,"#FFFFFF",1,900,"l")
        s.column(c,t); s.says(c,t)
    def do_qgulp(s,c,t,a,b,al_):
        G=set(ids(A8.L2[0])); e=float(sm(t,a,.25)); s.strip(c,t); s.wall(c,t,"up",meal="up1") if 0 else s.reverse(c,t,G); big(c,"1 BALL",729,420,120,t,AT["u7"]-.05,b); big(c,"191 COUNTRIES",729,600,160,t,W("u7","One hundred",-.05),b,RED,rot=-2); s.topball(c,t,"Q",a); s.column(c,t); s.says(c,t)
    def reverse(s,c,t,keep):
        """everybody without the letter goes"""
        mo=s.mouth(t); T_m=MEAL["up1"]["T"]
        for i in ALPH:
            g=WALL[i]
            if i in keep: x0,x1=g[0]-g[2]-6,g[3]+wide(UP[i])*g[5]+8; c.drawRoundRect(skia.Rect.MakeLTRB(x0,g[1]-g[2]-6,x1,g[1]+g[2]+6),12,12,P(GREEN,1,4+1.5*math.sin(t*8))); ball(c,i,g[0],g[1],g[2],t); word(c,UP[i],g[3],g[4],g[5],"Q","#FFFFFF",GREEN)
            elif T_m[i]+.9>t: train(c,i,g,t,T_m[i],mo,"",1.)
        crumbs(c,t,mo)
    def do_qfour(s,c,t,a,b,al_):
        s.strip(c,t); mo=s.mouth(t); K=["iq","qa","mz","gq"]; G=s.places("q4",lambda: rows(ids(K),40,150,1432,1000,kmax=1,fmax=118.,q=1.)); pn={"iq":"Iraq","qa":"Qatar","mz":"Mozam","gq":"And Equa"}; T={**MEAL["up2"]["T"],**MEAL["up3"]["T"]}; tU,tZ=AT["u9"],AT["u11"]; e=float(sm(t,AT["u12"]-.05,.5)); win=IX["mz"]
        need="Q"+("U" if t>=tU else "")+("Z" if t>=tZ else "")
        for k in K:
            i=IX[k]; g=G[i]; u=pop(t,W("u8",pn[k],-.05)); tt=T.get(i,1e9)
            if u<=0 or t>tt+.9: continue
            if k=="mz" and e>0: y=g[1]+(520-g[1])*e; g=(g[0]+(300-g[0])*e,y,g[2]*(1+.45*e),g[3]+(470-g[3])*e,y+g[5]*.36,g[5])
            c.save(); c.translate(g[0],g[1]); c.scale(min(u,1.2),min(u,1.2)); c.translate(-g[0],-g[1]); train(c,i,g,t,tt,mo,"".join(l for l in need if l in A8.LS[k]) if t<tt-FL_ else "",1.,hcol=GREEN); k=="mz" and e>0 and crown(c,g[0],g[1]-g[2]*.88,g[2]*1.3*pop(t,AT["u12"]),rot=-6); c.restore()
            miss=[l for l,q in(("U",tU),("Z",tZ)) if t>=q and l not in A8.LS[k]]; miss and t<tt-FL_*.95 and tag(c,f"NO {miss[0]}",g[3]+wide(UP[i])*g[5]+125,g[1],52,"#FFFFFF",1.,bg=RED)
        for l,q in(("U",tU),("Z",tZ)):      # the next balls come straight from the machine
            v=t-(q-.55)
            if 0<v<1.35: u=min(1.,v/.5); w=max(0.,(v-.95)/.4); j=A8.ABC26.index(l); w=float(sm(min(1.,w),0,1.)); x=(1500+(1170-1500)*u)*(1-w)+(47+j*41.5)*w; y=(1150+(360-1150)*math.sin(u*PI/2))*(1-w)+60*w; lball(c,l,x,y,(190*min(1.,.3+u))*(1-w)+18*w,slerpI(turn(2.5,1.2),u))
        crumbs(c,t,mo); big(c,"MOZAMBIQUE WINS!",729,760,118,t,AT["u12"]+.05,AT["u14"]-.05,GOLD,rot=-2); t>=AT["u14"]-.05 and (big(c,"A GOOD BET",729,760,110,t,AT["u14"]-.05,b),big(c,"STAYS A GOOD BET",729,890,110,t,W("u14","And I",-.05),b,GOLD)); s.column(c,t); s.says(c,t); confetti(c,t,AT["u12"],1.,8,90)
    # --- four letters -------------------------------------------------------------------------
    def do_quiz(s,c,t,a,b,al_):
        k="q2"; s.wall(c,t,"four","",.16); q0,q1=ask("four"); tq=W(k,"You want",-.05); th=W(k,"How many",-.05); R_=t>=AT["q3"]; O=("4","9","14"); ph=("A: four","B: nine","Or C")
        if t>=AT["q2"]-.1: panel(c,70,140,1320,900,pop(t,AT["q2"]-.1,.2,0),34)
        t<th and (big(c,"195 COUNTRIES",729,330,120,t,tq,b),big(c,"- 194",729,490,150,t,W(k,"one hundred",-.05),b,RED),big(c,"= 1",729,680,190,t,W(k,"only one",-.05),b,GOLD))
        if t>=th:
            big(c,"HOW MANY LETTERS",729,255,104,t,th,b); big(c,"DO YOU NEED?",729,365,104,t,th+.15,b,GOLD); w=388; h=330; y=450
            for j,o in enumerate(O):
                u=pop(t,W(k,ph[j],-.03),.22,.18); good=R_ and j==0; bad=R_ and j
                if u<=0: continue
                g=u*(1+.07*good*math.exp(-3*(t-AT["q3"]))); X=110+j*(w+36)+w/2; f=.35 if bad else 1.; c.save(); c.translate(X,y+h/2); c.scale(g,g); rr(c,-w/2,-h/2,w,h,30,"#1E8F5A" if good else "#26305F",.96*f); rr(c,-w/2,-h/2,w,h,30,GREEN if good else "#9FB0FF",.9*f,5.); c.drawCircle(-w/2+52,-h/2+52,34,P(GOLD,f)); text(c,"ABC"[j],-w/2+52,-h/2+68,46,INK,f,900); text(c,o,20,72,200,"#FFFFFF",f,900); c.restore(); good and check(c,X+w/2-50,y+44,28,1.,13.,"#FFFFFF")
        ring(c,t,q0,q1,729,905); R_ and big(c,"+1 POINT",729,905,70,t,AT["q3"]+.15,b,GREEN,rot=-3); s.column(c,t); s.says(c,t)
    def do_four(s,c,t,a,b,al_):
        D_=DEAD["four"]; mo=s.mouth(t); q=[x[1] for x in DRAWN["four"]]; n=sum(t>=v-.02 for v in q); ed=[MEAL[f"four{j}"]["b"]+.55 for j in(1,2,3)]; st_=sum(t>=v for v in ed); s.strip(c,t)
        if st_==0: s.wall(c,t,"four",meal="four1")
        else:
            t0=ed[st_-1]; lay=lambda k: s.places(f"f{k}",lambda: grid([i for i in ALPH if D_[i]>ed[k-1]],y0=150,cap=170.,fcap=70.)); L=lay(st_); P0=lay(st_-1) if st_>1 else WALL; m=MEAL.get(f"four{st_+1}"); l=m["l"] if m and t>=q[st_]-.02 else ""; e=float(sm(t,t0,.5))
            for i in sorted(L,key=lambda i:-(m["T"].get(i,1e9) if m else 0)):
                T=m["T"].get(i,1e9) if m else 1e9
                if T+.9<t: continue
                g=tuple(p+(w_-p)*e for p,w_ in zip(P0[i],L[i])); train(c,i,g,t,T,mo,l,1.,calm=T>1e8)
        for j,(l,v) in enumerate(DRAWN["four"]):
            u=(t-(v-.30))/.30
            if 0<u and t<v+.85: w=min(1.,max(0.,(t-v-.35)/.5)); k=A8.ABC26.index(l); w=float(sm(w,0,1.)); u=min(1.,u); y_=250. if j==3 else 580.; lball(c,l,729+(47+k*41.5-729)*w,(1180+(y_-1180)*math.sin(u*PI/2))*(1-w)+60*w,(150. if j==3 else 190.)*(1-w)+18*w,slerpI(turn(2.,1.),u))
        crumbs(c,t,mo); s.column(c,t); s.says(c,t)
    def do_cyprus(s,c,t,a,b,al_):
        i=IX["cy"]; s.strip(c,t); t9=AT["q9"]-.1; tx3=AT["q10"]-.1; y=430; u=pop(t,a,.35,.3); [c.drawCircle(729,y,210*(1.05+1.2*q),P(GOLD,.5*(1-q)**2,14*(1-q)+1)) for q in(((t-a)*.7)%1,((t-a)*.7+.5)%1)]; planet(c,i,729,y,200,t,a,mood=1.,look=(.3*math.sin(t*2),.1)); crown(c,729,y-180,230*pop(t,a+.25),rot=-5)
        X=tiles(c,t,"CYPRUS",729,790,150,a+.15,{1:"#C77A1E"} if t>=t9 else {}); big(c,"THAT'S Y!",X[1]+10,940,90,t,W("q9","Y is",-.1),tx3,GOLD,rot=-3)
        for j,l in enumerate("AEIO"):
            z=pop(t,W("q8",("A, E","E, I","I, or","O.")[j],-.05)); q=1.
            if z>0 and t<tx3: lball(c,l,170 if j%2==0 else 1290,330+260*(j//2),80*z); cross(c,170 if j%2==0 else 1290,330+260*(j//2),70,1.,18.,"#FFFFFF")
        big(c,"3 LETTERS: 2,600 TRIES",729,930,74,t,tx3,b); big(c,"0 HITS",729,1015,80,t,tx3+.35,b,RED); s.column(c,t); s.says(c,t); confetti(c,t,a,1.,12,110)
    # --- your turn ------------------------------------------------------------------------------
    def do_cta(s,c,t,a,b,al_):
        k="k1"; R_=A8.recipe(); big(c,"YOUR TURN!",729,560,190,t,AT[k]-.05,W(k,"Which",-.15),GOLD,rot=-3); big(c,"WHICH LETTERS LEAVE",729,95,86,t,W(k,"Which",-.05),b); big(c,"ONLY YOUR COUNTRY?",729,195,100,t,W(k,"only your",-.1),b,GOLD); tc=W(k,"Write",-.1); u=pop(t,tc)
        if u>0: panel(c,100,275,1258,580,min(1.,u),34); big(c,"COMMENTS",729,325,46,t,tc,b,CYAN)
        for j,q in enumerate(("cy","fj","pe","ph")):
            t0=tc+.25+.28*j; z=pop(t,t0); y=410+92*j; i=IX[q]
            if z>0: ball(c,i,170,y,36*z,t,1.,1); word(c,UP[i],225,y+16,46.); [lball(c,l,745+76*m,y,35*pop(t,t0+.05*m)) for m,l in enumerate(R_[q])]
        t0=W(k,"The shortest",-.05); z=pop(t,t0); z>0 and (rr(c,128,765,1202,76,20,GOLD,.95*min(1.,z)),text(c,"YOUR COUNTRY",170,818,46,INK,1,900,"l"),[ (c.drawCircle(745+76*m,803,29,P(INK,.9,5)),text(c,"?",745+76*m,820,46,INK,1,900)) for m in range(8)])
        big(c,"IMPOSSIBLE? SOMEBODY'S HIDING INSIDE!",729,940,56,t,AT["k2"]-.05,b,GREEN); s.column(c,t); s.says(c,t)
    def do_burp(s,c,t,a,b,al_):
        k="k3"; tt=[W(k,w,-.02) for w in("B.","U.","R.","P.")]; e=float(sm(t,a-.02,.35)); x,y,R=s.bobat(t); X,Y,R_=x+(960-x)*e,y+(430-y)*e,R+(235-R)*e; op=max([math.sin(PI*min(1.,max(0.,(t-q)/.42)))*.95 for q in tt]+[0.]); g=0.; ts=Z_("k4")+.55; g=float(sm(t,ts,.55))*(1-float(sm(t,ts+1.15,.07))); z=1+2.6*float(sm(t,ts+.10,1.0))
        c.save(); c.translate(960,430); c.scale(z,z); c.translate(-960,-430); bob(c,X,Y,R_,t,say=op,gulp=1.15*g,look=(.25*math.sin(t*1.3),-.1),brow=.3*op+.5*g,lid=.10*(1-op),big=1.1+.1*op); c.restore()
        for j,(l,q) in enumerate(zip("BURP",tt)):
            u=(t-q)/.55
            if u<=0 or g>.3: continue
            v=min(1.,u); e_=1-(1-v)**3; lball(c,l,960+(525+290*j-960)*e_,520+(890-520)*e_-150*math.sin(PI*v),112*(.25+.75*e_)*(1+.05*math.sin(t*5+j)),slerpI(turn(2.2,1.3*(j-1.5)),v))
        g<.3 and (s.duo(c,t,1.,200.,1720.,1060.,300.,cards=False),s.says(c,t,300.,720.,46,22,1)); t>ts+1.18 and c.drawRect(skia.Rect.MakeWH(1920,1080),P("#020104",min(1.,(t-ts-1.18)/.06)))
class Scenes(SceneC):
    def draw(s,c,t):
        M_=c.getTotalMatrix(); s.m0=math.hypot(M_.getScaleX(),M_.getSkewY()); c.clear(skia.ColorBLACK); k=max(0,next((i for i in range(len(STG)) if STG[i][2]<=t<STG[i][3]),len(STG)-1)); N,sc,a,b=STG[k]; al_=fade(t,a-.001 if k==0 else a,b+.05 if k+1<len(STG) else b+9,.16,.14); flip=0.
        if "u1" in AT: q=W("u1","Upside",-.05); flip=180*(float(sm(t,q,.45))-float(sm(t,AT["u2"]-.15,.45)))
        if flip: c.save(); c.translate(960,540); c.rotate(flip); z=1-.16*math.sin(math.radians(min(flip,180))); c.scale(z,z); c.translate(-960,-540)
        s.back(c,t,PALOF.get(sc,0)); getattr(s,"do_"+N)(c,t,a,b,al_)
        if flip: c.restore()
        for q in TS.values():
            u=t-q
            if q and -.10<u<.26: c.drawRect(skia.Rect.MakeWH(1920,1080),P("#FFFFFF",((1+u/.10)*.45 if u<0 else (1-u/.26)**2*.45)))
