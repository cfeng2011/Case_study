"""x16, pictures 3: the last thirteen, the duel, the winner, why it takes 33 rounds, the genius, the second quiz, one hundred more games, the table, the end"""
from scenes16b import *
HUND=json.load(open(H16+"/hundred.json")); GUESSES=int(TOT[:33].sum()); assert GUESSES==16356262991 and len(HUND)==100 and [sum(h==q for h in HUND) for q in("cn","in","sg",None)]==[16,9,1,27]
def plate(c,x,y,w,k=1.):
    """an empty plate with fork and knife"""
    if k<=0: return
    c.save(); c.translate(x,y); c.scale(k,k); [c.drawOval(skia.Rect.MakeLTRB(-w/2*q,-w*.40*q,w/2*q,w*.40*q),P(col)) for q,col in((1.,"#02040F"),(.97,"#F4F6FF"),(.70,"#D5DBEE"),(.66,"#FFFFFF"))]; fork(c,-w*.64,0,w*.78); knife(c,w*.64,0,w*.78); c.restore()
class SceneC(SceneB):
    def setup(s):
        super().setup(); B=s.board; B(30,AT["d3"],1e9,b_out,r=30,hi=("us","cn"),foot="5 PEOPLE LEFT"); B(31,AT["d4"],1e9,s.b_duel); B(33,0,1e9,lambda *a: None); B(36,AT["e6"],1e9,s.b_lot); B(37,AT["e7"]-.1,1e9,s.b_fifty)
        s.BD.append((AT["d5"]-.05,AT["d6"]-.1,lambda s_,c,t,a,b: b_big(s,c,t,a,b,(("BOTH",110,"#FFFFFF",-70,a),("ARE RIGHT!",92,GOLD,60,a+.15))),"T",{})); s.BD.append((AT["d6"]-.05,FL[33][0],lambda s_,c,t,a,b: (plate(c,0,-20,400,pop(t,a+.05,.2,.2)),labf(c,"NOBODY TO EAT!",0,262,64,"#FF8A98",pop(t,a+.3,.2,.3))),"T",{})); s.BD.append((AT["e2"]-.05,AT["e3"]-.05,s.b_one,"H",{})); s.BD.append((AT["e1"]-.05,AT["e2"]-.10,lambda s_,c,t,a,b: b_big(s,c,t,a,b,(("33",250,"#FFFFFF",-90,a),("RIGHT GUESSES",66,GOLD,80,a+.25),("IN A ROW!",66,GOLD,165,a+.4))),"H",{}))
    def b_duel(s,S_,c,t,a,b): labf(c,"THE LAST 2 PEOPLE",0,-250,58,GOLD,pop(t,a,.2,.3)); k=W("d4","India",-.05); labf(c,"INDIA",0,-110,120,"#FFFFFF",pop(t,k,.2,.3)); labf(c,"AGAINST",0,10,54,"#FFC48F",pop(t,W("d4","against",-.05),.2,.3)); labf(c,"INDONESIA",0,130,112,"#FFFFFF",pop(t,W("d4","Indonesia",-.05),.2,.3))
    def b_lot(s,S_,c,t,a,b):
        head(c,t,a,"THE LOTTERY NUMBERS?",sz=54,col=GOLD)
        for j,(n_,co) in enumerate((("?","#FF5A6E"),("?","#FFD22E"),("?","#39D98A"),("?","#4D94FF"),("?","#B06CFF"),("?","#FF8A3C"))): k=pop(t,a+.15+.08*j,.2,.35); x=-200+200*(j%3); y=-60+200*(j//3)+10*math.sin(t*4+j); k>0 and (c.drawCircle(x,y,78*k,P(co)),c.drawCircle(x-22*k,y-26*k,18*k,P("#FFFFFF",.5)),c.drawCircle(x,y,50*k,P("#FFFFFF")),text(c,n_,x,y+26*k,74*k,INK,1,900))
    def b_fifty(s,S_,c,t,a,b): labf(c,"IT WAS ALWAYS",0,-190,64,"#FFFFFF",pop(t,a+.1,.2,.3)); labf(c,"50 : 50",0,-30,190,GOLD,pop(t,W("e7","fifty",-.06),.22,.35)); [minicoin(c,sg*130,160,84,"HT"[sg>0],1.,pop(t,W("e7","fifty",.1),.22,.3)) for sg in(-1,1)]
    def b_one(s,S_,c,t,a,b):
        """of eight billion one looks like a genius"""
        head(c,t,a,"8 BILLION PEOPLE GUESS …",sz=52,col="#FFFFFF"); G=s.places("one16",lambda: tuple(np.array(v) for v in zip(*[gridf(list(range(195)),(-318,-236,318,210),0,.12)[i] for i in range(195)]))); u=ease((t-W("e2","one of",-.1))/.35); g=c; id_=IX9["id"]; x,y,w=(G[k][id_] for k in(0,1,2)); al_=np.ones(195); flock(g,s.m0,np.delete(np.arange(195),id_),*(np.delete(G[k],id_) for k in(0,1,2)),0.,0,False,1-.72*u); z=1+3.4*u; X,Y=x*(1-u),y*(1-u)-10*u; guest16(c,"id",X,Y,w*z*(1+.0*u),2 if u>.5 else 0,t,dance=.5) if u>.02 else cardf(c,"id",x,y,w); u>.6 and crown(c,X,Y-w*z*.66,w*z*.46); labf(c,"ONE LOOKS LIKE A GENIUS",0,292,52,GOLD,pop(t,W("e2","one of",-.05),.2,.3))
    # --- the last thirteen ---------------------------------------------------------------------------------------------------
    def do_nine(s,c,t,a,b):
        X=s.CR["C"]; P_=X.P[29]; L=[i for i in P_["ids"] if X.d[i]>29]; L.sort(key=lambda i:(ENDR[X.c[i]]*0,NM9[X.c[i]])); n=len(L); sunburst(c,960,520,t); q0,q1=ask("last"); u0=ease((t-a)/.5); u1=ease((t-b+.45)/.42); G=s.places("nine",lambda: {i:(960+(j%7-(3. if j<7 else 2.5))*262,(360 if j<7 else 700),222.) for j,i in enumerate(L)})
        tx="WHO WILL BE THE LAST PERSON ON EARTH?" if t>=W("d1","Who will",-.05) else "PICK ONE!" if t>=W("d1","Now pick",-.05) else "13 PEOPLE FROM 9 COUNTRIES"; t0=max(x for x in(a+.05,W("d1","Now pick",-.05),W("d1","Who will",-.05)) if t>=x or x==a+.05); u1<.5 and labf(c,tx,960,100,fit(tx,86,900,1780),GOLD if t0>a+.1 else "#FFFFFF",pop(t,t0,.2,.25))
        for j,i in enumerate(L):
            x,y,w=G[i]; x1,y1,w1=(float(P_[k][i]) for k in("x","y","w")); v=(1-u0)+u1; x+=(x1-x)*v; y+=(y1-y)*v; w+=(w1-w)*v; q=CC9[X.c[i]]; k=UP9[X.c[i]]; us=q=="us" and t>=AT["d2"]-.05; guest16(c,q,x,y-(14*abs(math.sin(t*9)) if us else 0),w*(1.10 if us else 1),2 if us else 0,t,dance=.45,look=(.7*math.sin(t*1.1+j),.1),ph=j%2); v<.3 and text(c,k,x,y+w*.575+36,fit(k,34,900,236),GOLD if us else "#FFFFFF",1-v/.3,900,out=5)
        ring(c,t,q0,q1,960,954,66); s.hosts(c,t,h=196.,gk_=dict(look=(.6,.8)),mk_=dict(look=(-.6,.8)))
    def duel(s,c,t):
        """the last flight of the coin: everything gets dark, the heart beats"""
        sp,up,ld=FL[33]; d=max(0.,min(1.,(t-up)/.6))*(1-max(0.,min(1.,(t-ld)/.10)))
        if d<=0: return
        hb=math.exp(-7*(((t-up)%1.)))+.7*math.exp(-9*(((t-up-.26)%1.))); c.drawRect(skia.Rect.MakeWH(1920,1080),skia.Paint(Shader=rad(960,560,1180,(("#000000",0,0),("#12000A",.18*d,.42),("#200008",(.72+.16*hb)*d,1)))))
    def do_r30(s,c,t,a,b): s.stage(c,t)
    do_r31=do_r30
    def do_r32(s,c,t,a,b): z=AT["d6"]-.1<t<b; s.stage(c,t,**(dict(brow=-.9,smile=-.6,look=(.6,-.6)) if z else {}))
    def do_r33(s,c,t,a,b): s.stage(c,t); s.duel(c,t)
    def do_win(s,c,t,a,b):
        sunburst(c,960,560,t,w=.16); c.drawPath(skia.Path().moveTo(900,-20).lineTo(1020,-20).lineTo(1500,1000).lineTo(420,1000).close(),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,1000)],[C4("#FFF3C4",.42),C4("#FFF3C4",.05)]))); k=pop(t,a,.28,.22); w=450*k; y=632; guest16(c,"id",960,y,w,2,t,dance=.9); crown(c,960,y-w*.485-.0675*w*hop16(t),w*.46); labf(c,"INDONESIA WINS!",960,112,132,"#FFFFFF",pop(t,a+.05,.2,.3)); labf(c,"THE LAST PERSON ON EARTH",960,960,92,GOLD,pop(t,W("d7","The last",-.05),.2,.3)); confetti(c,t,a+.05); bob(c,300,430,120,t,look=(.8,0),say=lips(t,"B"),smile=.4,lid=.2); s.bow(c,300,430+139,58); s.hosts(c,t,h=230.,gx=150.,mx=1770.,gk_=dict(cheer=1.,jump=.10*abs(math.sin(t*9)),arms=1.,mood=1.),mk_=dict(cheer=.8,arms=.6))
    def do_half(s,c,t,a,b):
        """8,178,153,745 → 1 in 33 steps, with the real numbers"""
        sunburst(c,960,540,t,w=.02); e=W("d8","Because",-.1); z=W("d8","only one",-.05); labf(c,"33 ROUNDS",960,76,110,GOLD,pop(t,a+.05,.2,.3)); t>=a+.5 and (chk(c,590,72,40*pop(t,a+.5,.2,.4)),labf(c,"A: +1 POINT",1500,76,54,GREEN,pop(t,a+.6,.2,.3)))
        for r in range(34):
            k,j=divmod(r,12); x=60+k*610; y=168+j*74; t0=e+(z-e)*(1-(1-r/33)**1.25) if r<33 else z; u=pop(t,t0,.16,.25)
            if u<=0: continue
            g=r==33; w=580; c.save(); c.translate(x+w/2,y+32); c.scale(u,u); rr(c,-w/2,-32,w,64,18,"#05021A" if not g else GOLD,.88 if not g else 1); l=math.log(max(1,TOT[r]))/math.log(TOT[0]); rr(c,-w/2,-32,max(14,w*l),64,18,mixk("#3D8BFF","#FF8A2E",r/33),.34 if not g else 0); r and minicoin(c,-w/2+36,0,23,COIN[r]); text(c,f"{r}" if r else "START",-w/2+76 if r else -w/2+22,12,32,"#B9B4F0" if not g else INK,1,900,"l"); text(c,NUM(TOT[r]),w/2-24,16,46,"#FFFFFF" if not g else INK,1,900,"r"); c.restore()
        s.hosts(c,t,h=200.,gx=1420.,mx=1810.,g=False)
    # --- a genius? -----------------------------------------------------------------------------------------------------------
    def do_genius(s,c,t,a,b):
        r=rnd(t); tx=f"GUESS {r if r>33 else 33}"; gk={}
        if t<AT["e2"]: gk=dict(mood=1.,cheer=.9,arms=1.)
        elif FL[37][2]+.3<t: gk=dict(mood=-1.,shock=.9)
        elif any(AT[k]-.1<t<Z_(k)+.3 for k in("e4","e5","e6")): gk=dict(mood=1.,cheer=.8,arms=1.)
        s.stage(c,t,title=tx,chance=False,legend=False,hk=dict(gk_=gk)); rr(c,1202,908,498,150,26,"#05021A",.90); rr(c,1202,908,498,150,26,GOLD,.9,4.); n=max(33,r if t>=FL[r][2]+.2 else r-1); ok=t<FL[37][2]; text(c,"RIGHT GUESSES IN A ROW",1451,950,30,GOLD,1,900); text(c,str(min(n,36)),1451,1036,82,"#FFFFFF" if ok else "#FF8A98",1,900)
    # --- the end ---------------------------------------------------------------------------------------------------------------
    def do_quiz2(s,c,t,a,b): sunburst(c,1640,300,t); s.pair16(c,t); s.quiz(c,t,a,b,"g1",[("HOW OFTEN DID THE","How often"),("AVERAGE PERSON PLAY?","average")],("2 TIMES","8 TIMES","33 TIMES"),("A: two","B: eight","Or C"),0,"end","g2",box=(60,80,1310,960))
    def do_two(s,c,t,a,b):
        """the first round has as many guesses as all the others together"""
        sunburst(c,960,540,t,w=.02); u3=t>=AT["g3"]-.1; labf(c,"A: JUST 2 TIMES",960,84,104,GREEN,pop(t,a+.05,.2,.3)); x0,x1=130,1790; W_=x1-x0; e=W("g2","Half",-.05); k=ease((t-e+.2)/.4); labf(c,"ROUND 1",x0+150,210,56,"#FFFFFF",pop(t,e-.1,.2,.3)); rr(c,x0,250,W_*k,150,24,HC,1); k>.9 and text(c,"8,178,153,745 GUESSES",960,350,70,"#FFFFFF",1,900); q=W("g2","out",-.1); labf(c,"ALL OTHER ROUNDS",x0+290,480,56,"#FFFFFF",pop(t,q-.9,.2,.3)); x=x0; c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0,520,W_,150),24,24),skia.ClipOp.kIntersect,True); S_=float(TOT[0])
        for r in range(2,24):
            w=W_*TOT[r-1]/S_; u=ease((t-(q-.7+.16*(r-2)))/.25)
            if u>0: c.drawRect(skia.Rect.MakeXYWH(x,520,w*u,150),P(mixk("#FF8A2E","#B06CFF",(r%5)/4))); w>120 and u>.8 and text(c,f"ROUND {r}",x+w/2,612,fit(f"ROUND {r}",50,900,w-24),"#FFFFFF",1,900); c.drawRect(skia.Rect.MakeXYWH(x+w*u-2,520,4,150),P("#05021A",.6))
            x+=w
        c.restore(); t>=q-.9 and rr(c,x0,520,W_,150,24,"#FFFFFF",.35,4.); m=ease((t-AT["g3"])/1.5); u3 and (labf(c,NUM(round(GUESSES*m)),960,800,150,GOLD,pop(t,AT["g3"]-.05,.2,.2)),labf(c,"REAL GUESSES",960,900,58,"#FFFFFF",pop(t,AT["g3"]+.3,.2,.3)),labf(c,"IN 0.27 SECONDS",960,1000,76,CYAN,pop(t,W("g3","less than",-.05),.2,.3))); s.hosts(c,t,h=200.)
    def do_again(s,c,t,a,b):
        """one hundred more games: who wins"""
        sunburst(c,560,560,t,w=.02); labf(c,"100 MORE GAMES: WHO WINS?",960,62,78,GOLD,pop(t,a+.05,.2,.3)); K=(("cn","CHINA",W("g4","China",-.05),16),("in","INDIA",W("g4","India",-.05),9),("sg","SINGAPORE",W("g4","Singapore",-.05),1),(None,"NOBODY",W("g4","nobody",-.05),27)); cur=next((k for k in reversed(K) if t>=k[2]),None)
        for j,h in enumerate(HUND):
            x=110+(j%10)*114; y=170+(j//10)*90; u=pop(t,a+.15+.019*j,.16,.3)
            if u<=0: continue
            on=cur is not None and h==cur[0]; z=u*(1.13+.05*math.sin(t*8) if on else 1); dm=.72 if cur and not on else 0.
            c.save(); c.translate(x,y); c.scale(z,z)
            if h: cardf(c,h,0,0,102,1.,0,dm,GOLD if on else None,4.)
            else: rr(c,-51,-38,102,76,8,"#05021A",.9*(1-.4*dm)); rr(c,-51,-38,102,76,8,"#FF5A6E" if on else "#6A5CE0",.9*(1-.5*dm),3.); text(c,"0",0,20,54,"#FF8A98" if on else "#8F86D8",1-.5*dm,900)
            c.restore()
        for m,(q,nm,t0,n) in enumerate(K):
            u=pop(t,t0,.2,.25); y=236+m*166
            if u<=0: continue
            c.save(); c.translate(1560,y); c.scale(u,u); rr(c,-320,-70,640,140,26,"#05021A",.9); rr(c,-320,-70,640,140,26,GOLD if cur and cur[0]==q else "#6A5CE0",.9,4.); cardf(c,q,-230,0,136) if q else (rr(c,-298,-51,136,102,10,"#1A1240",1),text(c,"0",-230,26,72,"#FF8A98",1,900)); text(c,nm,-144,18,fit(nm,52,900,270),"#FFFFFF",1,900,"l"); text(c,f"{n}x",300,26,76,GOLD,1,900,"r"); c.restore()
        s.hosts(c,t,h=210.,gx=1330.,mx=1800.)
    def do_table(s,c,t,a,b):
        """the round in which the last one of every country was eaten"""
        sunburst(c,960,540,t,w=.01); n0=98; cut=a+(b-a)*.52; p=0 if t<cut else 1; L=ALPH9[:n0] if p==0 else ALPH9[n0:]; ts=a if p==0 else cut; labf(c,"THE ROUND THAT ENDED YOUR COUNTRY",700,54,62,GOLD,1. if p else pop(t,a+.05,.2,.25)); labf(c,f"PAUSE!  PAGE {p+1} OF 2",1660,54,36,"#FFFFFF" if (t*1.6)%1<.7 else GOLD,1.); k=7; m=14; cw,ch=270.,69.5; x0=(1920-k*cw)/2; y0=100
        for j,i in enumerate(L):
            A,B=divmod(j,m); x=x0+A*cw; y=y0+(B+.5)*ch; d=ts+.04+.020*(A*2+B*.6); u=min(1.,max(0.,(t-d)/.14))
            if u<=0: continue
            e=int(ENDR[i]); g=CC9[i]=="id"; rr(c,x+4,y-31,cw-8,62,12,"#05021A" if not g else "#5A4308",.86*u); cardf(c,CC9[i],x+38,y,56,u); tx=str(e) if not g else "WINS"; f=fit(tx,42,900,70); text(c,tx,x+cw-16,y+f*.36,f,GOLD,u,900,"r"); f=fit(UP9[i],26,900,cw-88-68); text(c,UP9[i],x+74,y+f*.36,f,"#FFFFFF",u,900,"l")
    def do_bye(s,c,t,a,b):
        """the stage is full again: the next game"""
        sunburst(c,960,BOBY,t,cols=LOOK["A"]); s.zones(c,t,r=0,counts=False); X=s.CR["A"]; key=("bye",round(s.m0,3))
        if key not in s._cache: z=surf(int(1920*s.m0),int(1080*s.m0)); g=z.getCanvas(); g.clear(skia.ColorTRANSPARENT); g.scale(s.m0,s.m0); q=X.P[1]; flock(g,s.m0,X.c,q["x"],q["y"],q["w"],0.,0,False); s._cache[key]=z.makeImageSnapshot()
        s.put(c,s._cache[key]); s.podium(c); e=AT["h3"]; bob(c,960,BOBY,BOBR,t,look=(.3*math.sin(t*1.3),-.6 if t>e else -.2),say=lips(t,"B"),lid=.06); s.bow(c,960,BOBY+BOBR*1.16,BOBR*.5); u=max(0.,t-e-.2); y=CY-(235*4*min(.5,u/1.9)*(1-min(.5,u/1.9)) if u>0 else 0); coin(c,960,y,CR*(1+.28*min(1.,u*1.2)),2*PI*2.2*u,1.,.5*min(1.,u*2)); k=pop(t,a+.10,.22,.2)
        if t<e: c.save(); c.translate(960,566); c.scale(k,k); rr(c,-640,-98,1280,196,40,"#05021A",.94); rr(c,-640,-98,1280,196,40,GOLD,1,6.); text(c,"WHICH ROUND DID YOU REACH?",0,-8,fit("WHICH ROUND DID YOU REACH?",80,900,1200),"#FFFFFF",1,900); text(c,"TELL US IN THE COMMENTS!",0,68,58,GOLD,1,900); c.restore()
        else: [big(c,q,x,500 if q!="or" else 600,sz,t,t0,1e9,col,900,.16,r_,out=24) for q,x,sz,t0,col,r_ in(("HEADS",370,210,AT["h3"],"#CFE2FF",-5),("TAILS?",1550,190,W("h3","tails",-.05),"#FFE0C2",5))]
        s.hosts(c,t); x0,x1=738,1182; rr(c,x0,892,x1-x0,178,26,"#05021A",.90); rr(c,x0,892,x1-x0,178,26,GOLD,.95,4.); tx,sm_=("50% OF YOU:","ROUND 1") if W("h2","Half",-.05)<=t<e else ("PLAY AGAIN?","SAY IT!"); text(c,tx,960,946,44,GOLD,1,900); text(c,sm_,960,1034,80,"#FFFFFF",1,900)
