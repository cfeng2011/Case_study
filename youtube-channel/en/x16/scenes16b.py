"""x16, pictures 2: rounds 11 to 20 (one flag = one thousand people), the wall with the numbers, rounds 21 to 29 (one flag = one person), Gut is eaten"""
from scenes16a import *
PAT=dict(r16=(12,16),r17=(12,17),r18=(12,18),r20=(12,20),r22=(12,22))      # Gut's pattern: from this round up to (not with) that one
GE0=Z_("c4")+.12; GE1=GE0+.78; GB0=AT["c9"]-.55; GB1=GB0+.62      # Gut is eaten from … to …, and he comes back
GX,GY=104.,1074.
def burst(s,c,t,t0,X,src):
    """the last flags burst into thousands of small ones: src = [(x,y,w,code)], X = the new crowd"""
    u=t-t0
    if u<.42:
        for j,(x,y,w,q) in enumerate(src): z=1+.10*u/.42*abs(math.sin(u*40+j)); guest16(c,q,x+6*math.sin(u*90+j)*u/.42,y,w*z,1 if u>.12 else 0,t,dance=0.)
        return
    v=u-.42; n=X.n; I=X.I0; j=np.arange(n)%len(src); sx,sy,sw=(np.array([q[k] for q in src])[j] for k in(0,1,2)); d=np.clip((v-.25*X.z)/.85,0,1); d=1-(1-d)**3; a=np.arange(n)*2.399963; r_=np.sin(PI*d)*(60+150*X.z); x=sx+(I["x"]-sx)*d+np.cos(a)*r_; y=sy+(I["y"]-sy)*d+np.sin(a)*r_*.8; flock(c,s.m0,X.c,x,y,I["w"]*(.6+.4*d),(1-d)*(X.z*9-4),0,False)
    if v<.35:
        for x_,y_,w_,q in src: c.drawCircle(x_,y_,w_*(.5+2.4*v),P("#FFFFFF",.8*(1-v/.35),14*(1-v/.35)+1))
class SceneB(SceneA):
    def setup(s):
        super().setup(); B=s.board; gp=lambda r1,g,tx,foot=None: lambda s_,c,t,a,b: s.b_row(c,t,a,tuple(range(12,r1)),g,tx,foot)
        B(13,AT["b2"],1e9,b_out,r=13,title="996,689 PEOPLE LEFT",foot="TUVALU IS OUT!"); B(15,AT["b3"],AT["b4"]-.05,b_out,r=15,foot="189 COUNTRIES LEFT"); B(15,AT["b4"],1e9,gp(16,"H","I SEE A PATTERN!")); B(16,AT["b5"]-.05,1e9,gp(17,"H","YES! AGAIN!")); B(17,AT["b6"],AT["b7"]-.05,s.b_stad); B(17,AT["b7"],1e9,gp(18,"T","NOW TAILS!")); B(19,AT["b8"],AT["b9"]-.05,b_out,r=19,hi=("is","lu"),foot="169 COUNTRIES LEFT"); B(19,AT["b9"],1e9,gp(20,"H","I CRACKED THE CODE!"))
        B(20,0,1e9,lambda s_,c,t,a,b: b_big(s,c,t,a,b,(("7,825",200,"#FFFFFF",-60,a),("PEOPLE LEFT ON EARTH",54,GOLD,90,a+.15)))); B(21,AT["c2"],1e9,s.b_six); B(22,AT["c6"],1e9,s.b_nopat); B(23,AT["c7"],1e9,b_out,r=23,hi=("ch","be","nl"),title="22 COUNTRIES IN ONE BITE!")
        k=W("c10","But South",-.06); B(24,AT["c10"],k,s.b_jet); B(24,k,1e9,b_out,r=24,hi=("kr","ke"),foot="89 COUNTRIES LEFT"); k=W("c11","But one",-.06); B(25,AT["c11"],k,b_out,r=25,hi=("es","za"),foot="65 COUNTRIES LEFT"); B(25,k,1e9,s.b_bah); k=W("c13","No more Brazil",-.06); B(26,AT["c13"],k,lambda s_,c,t,a,b: b_big(s,c,t,a,b,(("EXACTLY",84,GOLD,-170,a),("100",270,"#FFFFFF",0,W("c13","one hundred",-.04)),("PEOPLE LEFT",76,GOLD,180,W("c13","people",-.04))))); B(26,k,AT["c14"]-.05,b_out,r=26,hi=("br","ru","jp"),foot="42 COUNTRIES LEFT"); B(26,AT["c14"]-.05,1e9,s.b_bah)
        B(27,AT["c15"]-.1,AT["c16"]-.05,b_out,r=27,hi=("bh",)); B(27,AT["c16"]-.05,1e9,s.b_luck); B(28,AT["c17"],1e9,s.b_class); B(29,0,1e9,lambda s_,c,t,a,b: b_big(s,c,t,a,b,(("13",260,"#FFFFFF",-60,a),("PEOPLE LEFT",76,GOLD,120,a+.15))))
    b_stad=staticmethod(lambda s,c,t,a,b: (head(c,t,a,"62,510 PEOPLE LEFT",col=GOLD),stadium(c,0,10,600,t,pop(t,W("b6","fits",-.12),.25,.2)),labf(c,"ALL IN ONE STADIUM",0,290,52,"#FFFFFF",pop(t,W("b6","one stadium",-.04),.2,.3))))
    b_jet=staticmethod(lambda s,c,t,a,b: (head(c,t,a,"476 PEOPLE LEFT",col=GOLD),c.save(),c.translate(-900*(1-ease((t-W("c10","fits",-.35))/.7)),0),jumbo(c,0,10,640,t),c.restore(),labf(c,"ALL IN ONE JUMBO JET",0,262,50,"#FFFFFF",pop(t,W("c10","one jumbo",-.04),.2,.3))))
    b_class=staticmethod(lambda s,c,t,a,b: (head(c,t,a,"30 PEOPLE LEFT",col=GOLD),blackboard(c,0,-60,560,270,(("30 PEOPLE",70,"#FFFFFF",-62),("= ONE CLASSROOM",54,"#FFE28A",32)),pop(t,W("c17","One",-.05),.22,.2)),s.desks(c,t,W("c17","One",.10))))
    def desks(s,c,t,t0):
        for j in range(10): k=pop(t,t0+.03*j,.16,.3); x=-264+132*(j%5); y=170+120*(j//5); c.save(); c.translate(x,y); c.scale(max(.001,k),max(.001,k)); rr(c,-52,-30,104,40,8,"#C98A4B",1); rr(c,-52,-30,104,14,6,"#E3AE72",1); [c.drawLine(sg*42,10,sg*46,52,P("#8FA2C8",1,7.)) for sg in(-1,1)]; c.restore()
    def b_six(s,S_,c,t,a,b): s.b_row(c,t,a,tuple(range(12,22)),"T","6 IN A ROW! NOW TAILS!",y=-10.)
    def b_nopat(s,S_,c,t,a,b):
        head(c,t,a,"THERE WAS NO PATTERN",col="#FF8A98",sz=56); patternrow(c,t,a-9,tuple(range(12,23)),None,R=54.,gap=112.); k=pop(t,a+.25,.2,.3); k>0 and crs(c,120,212,46*k); labf(c,"JUST LUCK",0,306,66,GOLD,pop(t,W("c6","Flip a",-.05),.2,.3))
    def b_bah(s,S_,c,t,a,b): head(c,t,a,"ONE PERSON FROM",sz=54,col=GOLD); k=pop(t,a+.05,.22,.25); k>0 and guest16(c,"bh",0,10,330*k,2,t,dance=.7); labf(c,"BAHRAIN",0,262,92,"#FFFFFF",pop(t,a+.25,.2,.3))
    def b_luck(s,S_,c,t,a,b):
        head(c,t,a,"BAHRAIN'S LAST PERSON",sz=54,col=GOLD)
        for j in range(26): k=pop(t,a+.10+j*.055,.14,.4); x=-276+69*(j%9) if j<18 else -241.5+69*(j-18); k>0 and chk(c,x,-190+72*(j//9),27*k)
        labf(c,"26 TIMES RIGHT",0,72,70,"#FFFFFF",pop(t,W("c16","twenty-six",-.05),.2,.3)); labf(c,"1 IN 67,108,864",0,200,80,GOLD,pop(t,W("c16","one in",-.05),.2,.3)); labf(c,"AND THEN: EATEN",0,300,44,"#FF8A98",pop(t,E_("c16","million",.15),.2,.3))
    # --- act 2 ---------------------------------------------------------------------------------------------------------------
    def eight(s,k):
        """the last flags of a crowd, where they stand"""
        def f(): X=s.CR[k]; P_=X.P[X.r1 if k!="C" else 20]; L=[i for i in P_["ids"] if X.d[i]>X.r1]; return [(float(P_["x"][i]),float(P_["y"][i]),float(P_["w"][i]),CC9[X.c[i]]) for i in L]
        return s.places(("eight",k),f)
    def opening(s,c,t,a,old,new):
        """an act begins: the last flags burst"""
        if t<a+1.56: s.stage(c,t,crowd=False,board=False); burst(s,c,t,a+.02,s.CR[new],s.eight(old))
        else: s.stage(c,t)
    def do_r11(s,c,t,a,b): s.opening(c,t,SB,"A","B")
    def rb(s,c,t,a,b): s.stage(c,t,hk=s.gutlife(t))
    do_r12=do_r13=do_r14=do_r15=do_r16=do_r17=do_r18=do_r19=do_r20=do_r23=do_r24=do_r25=do_r26=do_r27=do_r28=do_r29=rb
    def gutlife(s,t):
        """is Gut there? what does he do?"""
        g=t<GE0 or t>=GB1; k={}
        if AT["c4"]-.5<t<GE0: k=dict(mood=-.9,shock=1.,look=(.6,.6))
        elif AT["c15"]-.6<t<AT["c16"]+.5: k=dict(mood=-1.,shock=.7)
        elif AT["c2"]<t<FL[22][2]: k=dict(cheer=.8*abs(math.sin(t*4)),mood=1.)
        elif GB1<=t<GB1+1.: k=dict(mood=1.,cheer=.8)
        return dict(g=g,gk_=k)
    def do_wall2(s,c,t,a,b):
        """how many people every country still has after twenty rounds"""
        sunburst(c,960,540,t,w=.02); G=s.places("wall16",lambda: gridf(ALPH9,(14,112,1906,1074),.24,.14)); labf(c,"PEOPLE LEFT AFTER 20 ROUNDS",960,58,70,GOLD,pop(t,a+.05,.2,.25)); n=RUN[20]; u=E_("b10","people are left",.1)
        for j,i in enumerate(ALPH9):
            x,y,w=G[i]; d=a+.05+.35*((x+y*.6)/2500); k=pop(t,d,.2,.2); v=int(n[i])
            if k<=0: continue
            c.save(); c.translate(x,y); c.scale(k,k); cardf(c,CC9[i],0,0,w,1.,0,.72 if v==0 else .12); f=fit(UP9[i],w*.19,900,w*1.16); text(c,UP9[i],0,w*.375+w*.205,f,"#FFFFFF" if v else "#8F86B8",1,900); tx=NUM(v) if v else "0"; q=pop(t,min(u,a+1.2)+.5*((x+y*.6)/2500),.2,.35); q>0 and (c.save(),c.scale(q,q),text(c,tx,0,w*.17,fit(tx,w*.50,900,w*.90),"#FFFFFF" if v else "#FF8A98",1,900,out=w*.055),c.restore()); c.restore()
    # --- act 3 ---------------------------------------------------------------------------------------------------------------
    def do_r21(s,c,t,a,b): s.opening(c,t,SC_,"B","C")
    def gutfly(s,c,x,y,h,rot,t,**k): c.save(); c.translate(x,y-h*.45); c.rotate(rot); gut(c,0,h*.45,h,t,**k); c.restore()
    def do_r22(s,c,t,a,b):
        e=GE0-.25<t<GE1+.35; m=max(0.,min(1.,(t-GE0+.25)/.25))*max(0.,min(1.,(GE1+.30-t)/.25)) if e else None; kw=dict(gulp=1.1*m,look=(-.8,-.8),brow=.6) if e else {}
        if GE1+.3<t<AT["c6"]+1.2: kw=dict(lid=.35 if t<AT["c5"] else .1,smile=1.2,look=(.2*math.sin(t*3),-.1),say=max(lips(t,"B"),.45*max(0.,math.sin((t-GE1)*17))*(t<GE1+1.)))
        s.stage(c,t,hk=s.gutlife(t),**kw)
        if GE0<=t<GE1: u=(t-GE0)/(GE1-GE0); v=u**1.6; x=GX+(MOUTH[0]-GX)*v; y=GY+(MOUTH[1]+20-GY)*v-170*math.sin(PI*v); s.gutfly(c,x,y,188*(1-.80*v),420*u*u,t,mood=-1.,shock=1.,say=.9)
    def do_back(s,c,t,a,b):
        x=W("c8","Excuse",-.1); sh=math.sin(t*70)*.5 if x-.3<t<GB0 else 0.; m=max(0.,min(1.,(t-GB0+.15)/.15))*max(0.,min(1.,(GB0+.45-t)/.2)); kw=dict(gulp=1.15*m,brow=-.5 if t<GB0 else .3,look=(0.,-.5) if t<GB0 else (-.6,-.6),big=1.1)
        s.stage(c,t,hk=s.gutlife(t),x=960.+4*sh,**kw)
        if GB0<=t<GB1: u=(t-GB0)/(GB1-GB0); y=MOUTH[1]+(GY-MOUTH[1])*u-330*4*u*(1-u)*.9; s.gutfly(c,MOUTH[0]+(GX-MOUTH[0])*u,y,188*(.25+.75*min(1.,u*1.6)),-720*u,t,mood=1.,cheer=1.,say=.6)
