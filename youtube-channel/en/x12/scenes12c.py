"""x12, the final round: the whole world on the scale, seven against 188, two to the power of 195, the perfect split, and the one person who is left over"""
from scenes12b import *
DG,CG=64.,38.; T195=2**195; GRP=f"{T195:,}".split(","); TRY=47*2**42; SL,SR=[sum(POP[c] for c in t_) for t_ in TEAMS]; AREA_={f["c"]:f["area"] for f in json.load(open(D12+"/../x07/facts.json"))}; LANDL=sum(AREA_[c] for c in TEAMS[0])
OFF_=[612345678]; 
def _offs():
    """the best split so far of a simple random search: real numbers for the screen"""
    f=D12+"/tries12.json"
    if not os.path.exists(f):
        r=np.random.default_rng(5); p=np.array([POP[c] for c in POP if c!="va"],np.int64); s_=r.choice([-1,1],194); d=int(s_@p); o=[abs(d)]
        for n in range(400000):
            k=r.integers(194,size=int(r.integers(1,4))); k=np.unique(k); e=d-2*int((s_[k]*p[k]).sum())
            if abs(e)<abs(d): d=e; s_[k]*=-1; o.append(abs(d))
        json.dump([int(x) for x in o],open(f,"w"))
    return json.load(open(f))
TRIES=_offs()
def whistle(c,x,y,g): c.drawArc(skia.Rect.MakeLTRB(x-24*g,y-60*g,x+24*g,y+4*g),20,140,False,P("#FFFFFF",1,4*g)); c.drawCircle(x,y+10*g,13*g,P("#1A1030")); c.drawCircle(x,y+10*g,10.5*g,P("#FFC93A")); rr(c,x-2*g,y-1*g,26*g,11*g,4*g,"#1A1030"); rr(c,x,y+1*g,22*g,7*g,3*g,"#FFC93A"); c.drawCircle(x,y+10*g,4*g,P("#1A1030"))
def youball(c,x,y,r,t,a=1.,tx="YOU"):
    for q in range(12): w=q*PI/6+t*.6; c.drawLine(x+r*1.25*math.cos(w),y+r*1.25*math.sin(w),x+r*(1.55+.12*math.sin(t*5+q))*math.cos(w),y+r*(1.55+.12*math.sin(t*5+q))*math.sin(w),P("#FFF2B0",.9*a,max(1.,r*.09)))
    c.drawCircle(x,y,r*1.08,P("#FFFFFF",a)); c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Alphaf=a,Shader=rad(x-r*.35,y-r*.4,r*1.5,(("#FFF3A8",1,0),("#FFC21F",1,.5),("#E07A00",1,1))))); text(c,tx,x,y+r*.28,r*(.80 if len(tx)>1 else 1.3),"#FFFFFF",a,900,out=r*.16)
def miniscale(c,x,y,g,L,R,a=1.):
    """a small scale with balls on both sides"""
    c.save(); c.translate(x,y); c.scale(g,g); d=len(R)-len(L); w=.16*(d>0)-.16*(d<0); rr(c,-4,-10,8,76,4,"#FFC93A",a); rr(c,-26,62,52,9,4,"#FFC93A",a)
    for z,S_2,k in((-1,L,ORA),(1,R,BLU)):
        X,Y=z*64*math.cos(w),-10+z*64*math.sin(w); c.drawLine(0,-10,X,Y,P("#FFC93A",a,7)); c.drawArc(skia.Rect.MakeLTRB(X-36,Y-16,X+36,Y+44),0,180,False,P(k,a,6)); m=len(S_2)
        for j,q in enumerate(S_2): c.save(); small(c,CCI[q],X+(j-(m-1)/2)*23*(1 if m<3 else .8),Y+20-(4 if m<3 else 2),12.5*(1 if m<3 else .85),0.,a); c.restore()
    c.restore()
class SceneC(SceneB):
    def sides(s,c,t,l,r,lv,rv,a=1.,vs="VS"): s.board(c,t,l,r,lv,rv,False,a,vs=vs)
    def do_all(s,c,t,a,b,al_):
        q=SIM["all"]; (nl,vl),(nr,vr)=landed(q,t,0),landed(q,t,1); z,x,y=keys(t,[(a,1.,960,540)]); c.save(); s.see(c,z,x,y); s.hall(c,t); s.rig(c,t,q,fear=lambda i,k:0.); s.pair(c,t,lookg=(.2,-.9),lookm=(-.2,-.9),ag=.6); c.restore(); s.sides(c,t,f"{nl} COUNTRIES",f"{nr} COUNTRIES",vl,vr); e=AT["d2"]-.1; big(c,"THE FINAL ROUND",960,430,170,t,AT["d1"]-.05,W("d1","Everybody",-.05),GOLD,out=32); big(c,"8.2 BILLION PEOPLE",960,430,140,t,W("d1","Eight",-.05),e,out=28); big(c,"2 TEAMS. EXACTLY EQUAL?",960,430,120,t,W("d2","two teams",-.25),b,GOLD,out=26)
    def do_seven(s,c,t,a,b,al_): s.sev(c,t)
    def do_swap(s,c,t,a,b,al_): s.sev(c,t)
    def sev(s,c,t):
        q=SIM["seven"]; k="d5"; z,x,y=keys(t,[(0,1.,960,540)]); c.save(); s.see(c,z,x,y); s.hall(c,t); pos,th,J=s.rig(c,t,q,fear=lambda i,k_:0.)
        for cc,z0,z1,t0 in MOVES:
            u=(t-t0)/FLYT
            if 0<=u<1: y0=s.places(("fly",cc,t0),lambda: next(((float(p[0]),float(p[1])) for i,p in enumerate(q.at(t0-.03)[5]) if q.c[i]==cc and p[0]==p[0]),(1480 if z0 else 440,700.))); X1=PX+(1 if z1 else -1)*LB+next(v[3] for v in q.spec if v[0]==cc and v[1]==z1 and abs(v[2]-t0-FLYT)<.01); X=y0[0]+(X1-y0[0])*u; Y=y0[1]+(-60-y0[1])*u-420*u*(1-u); s.orb(c,cc,X,Y,rad2(cc)*1.15,t,7*u*(1 if z1 else -1),look=(.5,-.3))
        mad=t>W(k,"Argh",-.1); s.pair(c,t,ag=1. if lips(t,"G")>0 or mad else .2,mg=-.9 if mad else .8,bg=-.8 if mad else 0.,shock=.6*mad,lookg=(-.8,-.5) if t<tR or (tET<t<tEO) or t>tVN else (.8,-.5),lookm=(-.5,-.5)); c.restore()
        if t<tBR: nl,vl=landed(q,t,0); nr,vr=landed(q,t,1)
        else: L=lists7(t); nl,vl=len(L),sum(POP[x_] for x_ in L); nr,vr=195-nl,sum(POP.values())-vl
        s.sides(c,t,f"{nl} COUNTR{'Y' if nl==1 else 'IES'}",f"{nr} COUNTRIES",vl,vr); big(c,"7 AGAINST 188",960,430,140,t,W("d4","Seven",-.05),W("d4","And the seven",-.1),out=28); big(c,"STILL TOO HEAVY!",960,430,120,t,W("d4","And the seven",-.05),AT["d5"]-.1,ORA,out=26)
        for w0,w1,tx,kk in(("Too light","Ethiopia","TOO LIGHT!",BLU),("Too heavy","Out!","TOO HEAVY!",ORA),("Argh","Still six","ARGH!",RED),("Still six","This is","6 MILLION TOO MANY!",ORA),("This is",None,"IMPOSSIBLE!",RED)): big(c,tx,960,430,120 if len(tx)<14 else 92,t,W(k,w0,-.05),W(k,w1,-.1) if w1 else Z_(k)+.3,kk,out=26)
        for cc,z0,z1,t0 in MOVES[:2]+MOVES[3:]: big(c,U12(cc),960,290,70,t,t0-.25,t0+.9,out=18)
    def do_ways(s,c,t,a,b,al_):
        s.hall(c,t,dim=.62); k="d6"; A2=W(k,"two countries",-.1); A3=W(k,"Three",-.1); AN=W(k,"And all",-.1); A7=AT["d7"]-.12; import itertools
        if t<W(k,"Every",.1): f=fade(t,a,W(k,"Every",.1),.2,.2); s.pair(c,t,760.,1160.,1066.,330.,ag=.1,mg=-.8 if t<W(k,"Every",-1.) else .2,bg=-.3,lookg=(.8,0),lookm=(-.6,0),am=.7); big(c,"IT'S NOT IMPOSSIBLE.",960,330,120,t,a+.15,W(k,"Every",-.15),out=26); big(c,"IT'S JUST A LOT OF WORK.",960,500,100,t,W(k,"It's just",-.05),W(k,"Every",-.15),GOLD,out=22)
        big(c,"EVERY COUNTRY: LEFT OR RIGHT",960,90,82,t,W(k,"Every",-.05),AN,out=18)
        if t<AN:
            t0=W(k,"Every",-.05); u=pop(t,t0,.25,.2)*(t<A2)
            if u>0: z=math.sin((t-t0)*5); miniscale(c,960,520,4.2*u,["in"] if z<0 else [],["in"] if z>=0 else [])
            for cs,tA,tB,n,y0,nx,g in((("in","us"),A2,A3,4,300,2,2.6),(("in","us","br"),A3,AN,8,270,4,1.9)):
                if tA<=t<tB:
                    for j,bt in enumerate(itertools.product((0,1),repeat=len(cs))): u=pop(t,tA+.35+.07*j,.2,.2); X=960+(j%nx-(nx-1)/2)*(1 if nx==2 else 1)*(520 if nx==2 else 410); Y=y0+70+(j//nx)*(300 if nx==2 else 270); u>0 and (rr(c,X-(210 if nx==2 else 180)*u,Y-95*u,(420 if nx==2 else 360)*u,(250 if nx==2 else 225)*u,24,"#0E1A44",.85),miniscale(c,X,Y,g*u*.92,[q for q,w_ in zip(cs,bt) if not w_],[q for q,w_ in zip(cs,bt) if w_]))
                    big(c,f"{len(cs)} COUNTRIES = {n} WAYS",960,960,110,t,tA+.1,tB,GOLD,out=24)
        else:
            big(c,"195 COUNTRIES =",960,120,96,t,AN,b,out=20); t1=W(k,"This many",-.1); rg=np.random.default_rng(int(t*24)); m=len(GRP)
            for j,G_ in enumerate(GRP):
                u=min(1.,max(0.,(t-AN-.5-.045*j)/.15)); done=t>t1+.05+.05*j
                if u<=0: continue
                r_,q_=divmod(j,7); L_=[len(g)*DG+CG for g in GRP[7*r_:7*r_+7]]; X=960-sum(L_)/2+sum(L_[:q_]); Y=300+r_*140; tx=G_ if done else "".join(str(rg.integers(10)) for _ in G_); k_=GOLD if done else "#9FB0FF"
                for i_,d_ in enumerate(tx): text(c,d_,X+DG*(i_+.5),Y,100,k_,u,900,out=18)
                j<m-1 and text(c,",",X+DG*len(tx)+CG*.38,Y,100,k_,u,900,out=14)
            big(c,"WAYS TO SPLIT THE WORLD",960,670,76,t,t1+.4,b,out=18)
            if t>A7: u=ease((t-A7)/.3); rr(c,250,770,1420,210,30,"#0E1A44",.9*u); globe_=s.orb; c.save(); flag_=None; c.restore(); text(c,"ATOMS IN THE WHOLE EARTH: ONLY ABOUT",960,840,46,"#DCE4FF",u,800); text(c,"130"+",000"*16,960,925,fit("130"+",000"*16,64,900,1340),BLU,u,900)
            w_=AT["d8"]-.25; u=ease((t-w_)/.3); u>0 and (s.bobb(c,t,1790+300*(1-u),905,80,look=(-.8,-.5),gulp=.3),s.bubb(c,t,"B",1700,800,46,12,-1))
    def do_search(s,c,t,a,b,al_):
        if t>=tFND:
            s.hall(c,t,l0=1.5,l1=1.5); s.rig(c,t,SIM["tie"],fear=lambda i,k_:0.); s.pair(c,t,lookg=(.2,-.9),lookm=(-.2,-.9),am=.8,ag=.5); led(c,556,16,808,182); text(c,f"TRY {TRY:,}",960,84,fit(f"TRY {TRY:,}",64,900,760),"#9BFFC4",1,900); big(c,"FOUND!",960,430,190,t,tFND,b,GREEN,out=34); text(c,"OFF BY 1",960,164,62,GREEN,1,900); return
        F=tFND; u=min(1.,(t-a)/(F-a)); k=int((t-a)/.20); j=k%NS; q=SIM[f"try{j}"]; s.hall(c,t,dim=.25); tt=4.1; e=int(round((len(TRIES)-1)*ease(u))); off=TRIES[min(e,len(TRIES)-1)] if t<F else 1; s.rig(c,tt,q,faces=0,fear=lambda i,k_:0.); s.pair(c,t,lookg=(.6,-.5),lookm=(0,-.2),am=.8); L,R=SPL[j]; led(c,556,16,808,182); text(c,f"TRY {int(TRY*ease(u)**3):,}",960,84,fit(f"TRY {TRY:,}",64,900,760),"#9BFFC4",1,900); text(c,f"OFF BY {off:,}",960,164,62,GOLD if off>1 else GREEN,1,900)
    def riv(s,c,t,pos,q):
        """the old rivals: one on the left, one on the right"""
        k="d11"
        for (A,B_),w0,w1 in zip(RIV12,("Brazil","Australia","Spain"),("Australia","Spain",None)):
            t0=W(k,w0,-.08); t1=W(k,w1,-.10) if w1 else Z_(k)+.35
            if not t0<=t<t1: continue
            u=pop(t,t0,.25,.15)*min(1.,(t1-t)/.12)
            for cc,z_ in((A,0),(B_,1)):
                z_=0 if cc in TEAMS[0] else 1; i=next(i for i,v in enumerate(q.c) if v==cc); x0,y0,r0=pos[i]; X,Y=(560. if z_==0 else 1360.),440.; X=x0+(X-x0)*u; Y=y0+(Y-y0)*u; R=r0+(104-r0)*u; c.drawCircle(X,Y,R+26*u,P(ORA if z_==0 else BLU,.35*u)); s.orb(c,cc,X,Y,R,t,rim="#FFFFFF",look=(.9 if z_==0 else -.9,0),brow=-.7,mood=-.3); text(c,U12(cc),X,Y+R+58,50*u,"#FFFFFF",u,900,out=13) if u>.1 else None
            text(c,"VS",960,470,110*u,GOLD,1,900,out=24) if u>.05 else None
    def do_tie(s,c,t,a,b,al_):
        q=SIM["tie"]; z,x,y=keys(t,[(a,1.,960,540)]); w13=W("d13","Orange",-.05); tU=AT["d16"]-.30; c.save(); s.see(c,z,x,y); s.hall(c,t); pos,th,J=s.rig(c,t,q,fear=lambda i,k_:0.); w2=W("d10","Vatican",-.1); g=pop(t,w2,.3,.25)
        if g>0: s.orb(c,"va",960,478,50*g,t,rim="#FFFFFF",look=(.5*math.sin(t*1.3),.3)); whistle(c,960,530,1.15*g); t<AT["d11"]-.1 and text(c,"REFEREE",960,618,40*g,"#FFFFFF",1,900,out=11)
        s.riv(c,t,pos,q); wd=W("d15","Who",-.1); s.pair(c,t,ag=1. if lips(t,"G")>0 else .2,am=.5*(lips(t,"M")>0),lookg=(-.7,-.6) if t>w13 else (.5,-.5),shock=.7*(w13<t<w13+1.2),bow_=False); c.restore()
        (nl,vl),(nr,vr)=landed(q,t,0),landed(q,t,1); ld=W("d12","Both",-.1); pe=W("d12","And the same",-.1); land=ld<=t<pe; vs="=" if nl==97==nr else "VS"
        if land: s.board(c,t,"TEAM ORANGE","TEAM BLUE",None,None,False,vs="="); [text(c,f"{LANDL:,.0f} km²",X,136,45,"#FFFFFF",1,900) for X in(740,1180)]; big(c,"THE SAME LAND",960,430,120,t,ld+.1,pe,GREEN,out=26)
        else: s.sides(c,t,"TEAM ORANGE" if t>AT["d11"]-.2 else f"{nl} COUNTRIES","TEAM BLUE" if t>AT["d11"]-.2 else f"{nr} COUNTRIES",vl,vr,vs=vs if t<w13 else "+1")
        big(c,"97 AGAINST 97",960,290,80,t,W("d10","Ninety-seven on",-.05),w2,GOLD,out=20); big(c,"OLD RIVALS ARE NEVER ON THE SAME TEAM",960,290,58,t,AT["d11"]-.05,ld,out=16); big(c,"THE SAME NUMBER OF PEOPLE...",960,430,84,t,pe,w13-.1,GREEN,out=20)
        if t>w13:
            for X,v,k_ in((520,SL,ORA),(1400,SR,BLU)):
                u=pop(t,w13,.25,.15); tx=f"{v:,}"; f=86*u; W_=tw(tx,f,900); text(c,tx[:-1],X-W_/2,440,f,"#FFFFFF",1,900,"l",out=18); text(c,tx[-1],X-W_/2+tw(tx[:-1],f,900)+13*u,440,f*(1+.18*abs(math.sin(t*6))),GOLD,1,900,"l",out=20)
            big(c,"AN ODD NUMBER OF PEOPLE",960,290,66,t,W("d14","The number",-.05),W("d14","So one",-.05),out=18); big(c,"1 PERSON IS LEFT OVER",960,290,76,t,W("d14","So one",-.05),b,GOLD,out=20)
    def do_you(s,c,t,a,b,al_):
        q=SIM["tie"]; tY=AT["d16"]-.15; u=min(1.,max(0.,(t-a)/.55)); w17=AT["d17"]; dec=W("d17","So you",-.05); d=.52*ease((t-a)/.4); c.save(); s.hall(c,t); pos,th,J=s.rig(c,t,q,fear=lambda i,k_:0.); s.orb(c,"va",960,478,50,t,rim="#FFFFFF",look=(0,-.5) if t<dec else (.7*math.sin(t*2.5),-.4)); whistle(c,960,530,1.15); s.pair(c,t,lookg=(.35,-1.),lookm=(-.35,-1.),ag=.2,am=.4*(lips(t,"M")>0)); c.restore(); c.drawRect(skia.Rect.MakeWH(1920,1080),P("#050310",d)); cone(c,960,-30,960,300,"#FFE9A0",1.*d); x0,y0=440,650; X=x0+(960-x0)*ease(u); Y=y0+(520-y0)*u-420*u*(1-u)+12*math.sin(t*2.1)*(u>=1); r=18+150*ease(u); sw=0.
        if t>dec: sw=165*math.sin((t-dec)*2.4)*ease((t-dec)/.5)
        youball(c,X+sw,Y,r,t,1.,"YOU" if t>tY else "?"); s.sides(c,t,"ORANGE?" if t>dec else "TEAM ORANGE","BLUE?" if t>dec else "TEAM BLUE",SR,SR,vs="="); big(c,"YOU DECIDE WHO WINS",960,850,110,t,dec,b,out=26); o,l=W("d17","Orange",-.05),W("d17","or blue",-.05); big(c,"ORANGE",335,560,124,t,o,b,ORA,out=28,rot=-5); big(c,"BLUE",1590,560,124,t,l,b,BLU,out=28,rot=5)
    def do_teams(s,c,t,a,b,al_):
        c.drawRect(skia.Rect.MakeWH(1920,1080),P("#0B0726")); c.drawRect(skia.Rect.MakeWH(958,1080),lin(0,0,0,1080,(("#8A3E0A",0),("#4A1E06",1)))); c.drawRect(skia.Rect.MakeXYWH(962,0,958,1080),lin(0,0,0,1080,(("#1B4FA8",0),("#0C2454",1)))); u=ease((t-a)/.3)
        for z_,(k,tx,X) in enumerate(((ORA,"TEAM ORANGE",479),(BLU,"TEAM BLUE",1441))):
            text(c,tx,X,66,62,k,u,900,out=14); L=[CCI[q] for q in sorted(TEAMS[z_],key=lambda q:UP9[CCI[q]])]; s.grid97(c,t,z_,L,18+962*z_,92,922,972,min(1.,(t-a)/.8))
    def grid97(s,c,t,z_,L,x0,y0,w,h,g):
        def dr(h_):
            n=len(L); cols=4; r=int(math.ceil(n/cols)); cw=w/cols; rh=h/r
            for j,i in enumerate(L): X=x0+cw*(j//r); Y=y0+rh*(j%r); small(h_,i,X+17,Y+rh/2,14.5); tx=U12(CC9[i]); text(h_,tx,X+38,Y+rh/2+10,fit(tx,27,800,cw-44),"#FFFFFF",1,800,"l")
        s.layer(c,("grid",z_),dr)
    def do_last(s,c,t,a,b,al_):
        q=SIM["tie"]; t0=AT["e2"]; on=ease((t-a)/.45); BX_,BY_=960.,470.; R=60+120*on; tE=Z_("e2")+.02; gl=tE+.95; s.hall(c,t); th=.0; _,_,_,_,_,Q=q.at(q.t0+q.n/60-.1); dx_,dy_=shake(t,[(gl,18)]); c.save(); c.translate(dx_,dy_); w=(t-tE)*1.; swing=.10*math.sin(w*5.2)*math.exp(-.9*w)*(w>0); J=jars(swing)
        for z_,(x,y) in zip((-1,1),J): ex_,ey=PX+z_*LB*math.cos(swing),PY+z_*LB*math.sin(swing); [chain(c,ex_,ey,x+m_*(BB+4),y-HH) for m_ in(-1,1)]
        frame_(c,swing); [jar(c,x,y,k_,0) for (x,y),k_ in zip(J,(ORA,BLU))]; fly=[]
        for i,cc in enumerate(q.c):
            x,y,an=(float(v) for v in Q[i]); d0=math.hypot(x-BX_,y-BY_); t1=tE+.0008*d0+.20*((i*.618)%1); u=(t-t1)/.55; r=float(q.r[i])
            if u>=1: continue
            if u>0: e=u*u; an_=math.atan2(y-BY_,x-BX_)+2.6*e; d=d0*(1-e); x,y=BX_+d*math.cos(an_),BY_+d*math.sin(an_)-60*math.sin(PI*min(1,u))*(1-u); r*=1-.75*e; fly.append((cc,x,y,r,an+6*e)); continue
            s.orb(c,cc,x,y,r,t,an,look=(.3*(1 if x<960 else -1),-.5),fear=.9*(t>t0-.1))
        [jar(c,x,y,k_,1) for (x,y),k_ in zip(J,(ORA,BLU))]; eat=tE-.05<t<tE+1.15; s.bobb(c,t,BX_,BY_-20,R,look=(.6*math.sin(t*9),0) if eat else (0,.1),gulp=1. if eat else 0.,smile=1.,lid=.0 if eat else .15); [s.orb(c,cc,x,y,r,t,an,f=0) for cc,x,y,r,an in fly]
        s.pair(c,t,420. if 0 else 790.,1130.,shock=1.*(t>tE+.1)*(t<AT["e3"]),ag=1. if t>tE else .2,mg=-.5 if t>tE else .8,lookg=(.3,-1.),lookm=(-.3,-1.)); c.restore(); s.board(c,t,"ORANGE","BLUE",SR if t<tE+.5 else 0,SR if t<tE+.5 else 0,False,vs="=",bar=t<tE+.5); big(c,"I TAKE BOTH.",960,800,90,t,t0-.03,tE,out=22); e4=W("e4","Subscribe",-.05)
        if t>e4: u=pop(t,e4,.3,.25); c.save(); c.translate(1490,640); c.scale(u,u); rr(c,-250,-62,500,124,34,"#FFFFFF"); rr(c,-242,-54,484,108,30,"#FF2D46"); text(c,"SUBSCRIBE",0,26,72,"#FFFFFF",1,900); c.restore(); big(c,"WE NEED A NEW SCALE",440,640,52,t,W("e4","We need",-.05),b+1,GOLD,out=14)
