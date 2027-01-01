"""x20, the picture of a room with everything in it, and the hall: nine doors, the list of the fakes, who was here last night, and the tenth flag."""
from museum20 import *
FAKE={n:D20.ROOMS[n][2] for n in D20.ROOMS}; NM20={n:FULL20(FAKE[n]) for n in FAKE}; HFL=862.; DX=lambda i: 160.+200.*(i-1); DW,DH=146.,272.; FLG=(960.,258.,282.)      # the flag in the hall: middle, height
LST=(64.,96.,540.,392.); STF=(1316.,96.,540.,392.); WHO20=(("GUT","the guard"),("MATH","the director"),("BOB","the cleaner"))
FIXE={n:st("fix%d"%n)[1]-.28 for n in range(1,10)}      # the second at which the fake arrives in the strip above
def found(t):
    """how many fakes have been found at second t"""
    return sum(t>=z for z in FIXE.values())
class Hall(Fab):
    def setup(s): super().setup()
    # ---------------------------------------------------------------- rooms
    def roomv(s,c,t,n,dim=0.,bar=True,skip=None,only=None):
        """the wall of room n with all flags (drawn once); only: countries that stay bright"""
        fl=FL20 if n<8 else 930. if n==8 else 948.
        def f(g):
            def th(g):
                H=hang(n)
                for q,(x,y,h,ns) in H.items(): r=max(h*asp(q),h)*.95+40; g.drawCircle(x,y-h*.28,r,skia.Paint(BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeRadial((x,y-h*.28),r,[C4("#FFE0A0",.17 if n<8 else .06),C4("#FFE0A0",0)],[0,1])))
                for q,(x,y,h,ns) in H.items(): framef(g,q+"_f" if q==FAKE[n] else q,x,y,h,named(q,h,ns) if n<8 else PLN(q),ns,glass=.08 if n<8 else .05)
            wall(g,n,fl,th); vign(g,.36)
        s.put(c,s.flat(("room",n),1920,1080,f))
        if only is not None:      # everything else gets dark
            H=hang(n); k,L=only; c.saveLayer(skia.Rect.MakeWH(1920,1080),None); c.drawRect(skia.Rect.MakeLTRB(0,88,1920,fl-26),P("#070A16",.82*k))
            for q in L: x,y,h,ns=H[q]; e=h*.052+5; w=h*asp(q); c.drawRoundRect(skia.Rect.MakeLTRB(x-w/2-e,y-h/2-e,x+w/2+e,y+h/2+e+ns*1.5),5,5,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kClear))
            c.restore()
        if bar: s.topbar(c,t,n)
    def topbar(s,c,t,n,a=1.):
        """above: the room and the fakes that have been found"""
        k=len(D20.flags(n)); text(c,f"ROOM {n}",34,55,40,GOLD,a,900,"l"); text(c,D20.ROOMS[n][0],34+tw(f"ROOM {n}",40,900)+22,55,40,"#FFFFFF",a,900,"l"); text(c,f"{k} FLAGS · 1 FAKE",960,54,34,"#FFE9B5",a,800); s.slots(c,t,a)
    def slots(s,c,t,a=1.):
        m=found(t)
        for i in range(9):
            x=1402+i*57; y=39; r=skia.Rect.MakeLTRB(x-25,y-18,x+25,y+18); c.drawRoundRect(r,4,4,P("#000000",.45*a)); c.drawRoundRect(r,4,4,P("#FFFFFF",.30*a,1.5))
            if i<m: q=FAKE[i+1]+"_f"; w=min(46,32*asp(q)); h=w/asp(q); c.drawImageRect(pic20(q),skia.Rect.MakeLTRB(x-w/2,y-h/2,x+w/2,y+h/2),SP,skia.Paint(Alphaf=a)); cross(c,x,y,13,.95*a,4.)
            else: text(c,"?",x,y+10,27,"#FFFFFF",.42*a,800)
    def duo20(s,c,t,n=1,gk={},mk={},only="",x0=None,x1=None,y=1071.,h=None,hats=True):
        """Gut, the guard, on the left and Math, the director, on the right; the clock has the corner"""
        h=h or (196. if n<8 else 132. if n==8 else 116.); x0=x0 or (118. if n<8 else 84.); x1=x1 or (1556. if n<8 else 1664.); G,M=lips(t,"G"),lips(t,"M"); gt,mt=talking(t,"G"),talking(t,"M")
        if only!="M": kw=dict(say=G,mood=.9,brow=.25*(gt is not None),look=(.55,.75),arms=.55*(G>.25)); kw.update(gk); gut(c,x0,y,h*(1+.03*(G>.05)),t,**kw); hats and cap(c,x0,y,h*(1+.03*(G>.05)),t,kw.get("jump",0.))
        if only!="G": kw=dict(say=M,mood=.75,look=(-.5,.75) if mt is None else (-.3,.2),arms=.5*(M>.25)); kw.update(mk); mth(c,x1,y,h*(1+.03*(M>.05)),t,**kw); hats and deer(c,x1,y,h*(1+.03*(M>.05)),t,kw.get("jump",0.))
    def talk(s,c,t,n=1,sz=42,mx=34,who="GMB",keys=(),G=None,M=None,B=(1446.,962.,-1)):
        """what somebody says: Gut's bubble on the left, Math's on the right (x, y, side)"""
        small_=n>=8; at=dict(G=G or ((232.,964.,1) if not small_ else (160.,1012. if n==8 else 1018.,1)),M=M or ((1446.,964.,-1) if not small_ else (1590.,1012. if n==8 else 1018.,-1)),B=B); sz=sz if not small_ else 38
        for v in who:
            q=talking(t,v,.02,.28)
            if q is None or q in keys: continue
            P2=s.places(("say",q),lambda: thoughts(q)); j=max(0,sum(t>=p[0]-.06 for p in P2)-1); t0,tx=P2[j]; t1=P2[j+1][0]-.06 if j+1<len(P2) else Z_(q)+.28; u=t-t0+(.06 if j else 0.); g=min(1.,max(0.,u/.14)); g*=1+.14*math.sin(g*PI); bg,col=BG20[v]; tx=wrapf(tx,max(mx if not small_ else 44,len(tx)/2.35)); f=min(sz,min(fit(z,sz,800,1120) for z in tx.split("|"))); x,y,sd=at[v]; A_=max(0.,min(1.,(t1-t)/.15)); bubu(c,tx,x,y,f,A_,g,col,bg) if sd==0 else bubl(c,tx,x,y,f,A_,g,col,bg,sd); return True
    def accuse(s,c,t,n,L,ta,tb,word="FAKE?",good="REAL!"):
        """Gut points at a flag (ta), Math says that it is real (tb)"""
        H=hang(n)
        for q in L:
            x,y,h,ns=H[q]; w=h*asp(q); e=h*.052+9
            if ta<=t<tb+1.1:
                ok=t>=tb; col=GREEN if ok else GOLD; k=pop(t,tb if ok else ta,.22,.3); a=fade(t,ta,tb+1.1,.1,.25); p=(t*1.6)%1 if not ok else 0; c.drawRoundRect(skia.Rect.MakeLTRB(x-w/2-e-6*p,y-h/2-e-6*p,x+w/2+e+6*p,y+h/2+e+6*p),8,8,P(col,a*(1-.5*p),6 if n<9 else 4)); z=max(30.,min(58.,h*.36)) if n<8 else 34; tx=good if ok else word; tx and labf(c,tx,x,y,min(z,fit(tx,z,900,w*1.25)),col,k,a=a)
    def beam(s,c,t,n,tg=(),a=1.):
        """Gut's flashlight wanders over the wall; tg: (from, to, country): it stays there"""
        H=hang(n); L=list(H.values()); rg=random.Random(n); K=[(0.,960.,420.)]; z=-3.
        K=[(i*1.15,*(rg.choice(L)[:2])) for i in range(-3,45)]; u=t-T_["CLOCK"][f"r{n}"][0]; j=max(0,min(len(K)-2,int(u/1.15)+3)); f=sm(u,K[j][0]+.25,.8); x=K[j][1]+(K[j+1][1]-K[j][1])*f; y=K[j][2]+(K[j+1][2]-K[j][2])*f
        for p,q,k in tg: m=sm(t,p-.35,.35)*(1-sm(t,q,.5)); x+=(H[k][0]-x)*m; y+=(H[k][1]-y)*m
        r=330 if n<6 else 250 if n<8 else 170; c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeRadial((x,y),r,[C4("#FFEBB8",.20*a),C4("#FFEBB8",.13*a),C4("#FFEBB8",0)],[0,.62,1])))
    # ---------------------------------------------------------------- the hall
    def door(s,g,i,open_=0.,lamp=None,t=0.):
        """door i, its lower edge on the floor; open_ 0…1; lamp: None, or (color, brightness)"""
        x=DX(i); y1=HFL; y0=y1-DH; w=DW; a,b=WALL[i]
        g.drawRect(skia.Rect.MakeLTRB(x-w/2-13,y0-13,x+w/2+13,y1),gold(x-w/2,y0,x+w/2,y1)); g.drawRect(skia.Rect.MakeLTRB(x-w/2-5,y0-5,x+w/2+5,y1),P("#2A1A08"))
        g.drawRect(skia.Rect.MakeLTRB(x-w/2,y0,x+w/2,y1),skia.Paint(Shader=rad(x,y0+DH*.42,w*1.2,(("#FFF6D8",1,0),("#FFD98A",1,.40),(mixk(a,"#FFD98A",.35),1,1)))))
        k=w/2*math.cos(open_*1.32)      # the two wings turn inwards
        for sg in(-1,1):
            q=skia.Path().moveTo(x+sg*w/2,y0).lineTo(x+sg*(w/2-k),y0+open_*24).lineTo(x+sg*(w/2-k),y1-open_*14).lineTo(x+sg*w/2,y1).close(); g.drawPath(q,lin(x+sg*w/2,0,x,0,((mixk(a,"#FFFFFF",.10),0),(mixk(a,b,.45),1)))); g.drawPath(q,P("#05060C",.6,2))
            for u0,u1 in((.07,.46),(.52,.93)): X0=x+sg*(w/2-k*.16); X1=x+sg*(w/2-k*.84); Y=lambda u,z: y0+open_*24*z+(DH-open_*38*z)*u; z=skia.Path().moveTo(X0,Y(u0,.16)).lineTo(X1,Y(u0,.84)).lineTo(X1,Y(u1,.84)).lineTo(X0,Y(u1,.16)).close(); g.drawPath(z,P("#000000",.22)); g.drawPath(z,P("#FFFFFF",.20,2))
            g.drawCircle(x+sg*(w/2-k*.90),y0+DH*.53,4.5,P("#FFD36B"))
        g.drawCircle(x,y0-58,33,gold(x-33,y0-91,x+33,y0-25)); g.drawCircle(x,y0-58,26,P("#0B1230")); text(g,str(i),x,y0-58+14.5,41,"#FFFFFF",1,900)
        if lamp: col,l=lamp; g.drawCircle(x+50,y0-58,9.5,P("#05060C")); g.drawCircle(x+50,y0-58,7.5,P(col,.35+.65*l)); l>0 and g.drawCircle(x+50,y0-58,30,skia.Paint(BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeRadial((x+50,y0-58),30,[C4(col,.65*l),C4(col,0)],[0,1])))
    def hallpic(s,c):
        def f(g):
            def th(g):
                for x,y,r in((960,150,620),(334,200,420),(1586,200,420)): g.drawCircle(x,y,r,skia.Paint(BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeRadial((x,y),r,[C4("#FFE0A0",.20),C4("#FFE0A0",0)],[0,1])))
                framef(g,"us49",*FLG,"UNITED STATES",21.)
                x,y,w,h=LST; g.drawRect(skia.Rect.MakeXYWH(x-10,y-6,w+30,h+30),skia.Paint(Color4f=skia.Color4f(0,0,0,.5),MaskFilter=blur(12))); g.drawRect(skia.Rect.MakeXYWH(x-12,y-12,w+24,h+24),P("#6B4428")); g.drawRect(skia.Rect.MakeXYWH(x,y,w,h),lin(x,y,x+w,y+h,(("#C99A62",0),("#A87A45",1)))); rg=random.Random(1); [g.drawCircle(x+rg.uniform(4,w-4),y+rg.uniform(4,h-4),rg.uniform(.8,2.1),P("#7A5228",.5)) for _ in range(700)]
                paper(g,x+w/2,y+h/2+2,w-44,h-30,-.5); text(g,"THE FAKES",x+w/2,y+54,31,"#C2283A",1,900); [g.drawCircle(x+w/2+a,y+18,7,P("#E8303F")) for a in(-200,200)]
                x,y,w,h=STF; g.drawRect(skia.Rect.MakeXYWH(x-10,y-6,w+30,h+30),skia.Paint(Color4f=skia.Color4f(0,0,0,.5),MaskFilter=blur(12))); g.drawRect(skia.Rect.MakeXYWH(x-12,y-12,w+24,h+24),P("#6B4428")); g.drawRect(skia.Rect.MakeXYWH(x,y,w,h),lin(x,y,x+w,y+h,(("#2C3C6E",0),("#1B2748",1)))); text(g,"HERE LAST NIGHT",x+w/2,y+48,31,"#FFE9B5",1,900)
                for i,(nm,jb) in enumerate(WHO20): s.portrait(g,i,x+94+i*176,y+206,156,1.,hat=False); text(g,nm,x+94+i*176,y+336,30,"#FFFFFF",1,900); text(g,jb,x+94+i*176,y+366,fit(jb,23,700,164),"#AFC2FF",1,700)
            wall(g,0,HFL,th); [s.door(g,i) for i in range(1,10)]; text(g,"THE FLAG MUSEUM",960,56,46,GOLD,1,900); text(g,"9 ROOMS",64,55,34,"#FFE9B5",.9,800,"l"); text(g,"9 FAKES",1856,55,34,"#FFE9B5",.9,800,"r")
            for i in range(1,10): y=HFL-DH; text(g,D20.ROOMS[i][0],DX(i),y+DH+41,fit(D20.ROOMS[i][0],23,800,184),"#FFE2B8",.92,800)
            vign(g,.40)
        s.put(c,s.flat("hall",1920,1080,f))
    def portrait(s,g,i,x,y,w,a=1.,t=1.3,frame="#FFD36B",kw={},hat=True):
        """a suspect in a small frame: 0 Gut, 1 Math, 2 Bob"""
        h=w*1.18; r=skia.Rect.MakeXYWH(x-w/2,y-h/2,w,h); g.drawRoundRect(r,w*.07,w*.07,lin(x,y-h/2,x,y+h/2,((("#FFB25E","#6EB4FF","#7A3A86")[i],0),(("#B4431A","#1E4AA8","#1E0C2C")[i],1)),a)); g.save(); g.clipRRect(skia.RRect.MakeRectXY(r,w*.07,w*.07),skia.ClipOp.kIntersect,True)
        if i==0: gut(g,x,y+h*.60,w*1.03,t,**dict(dict(mood=.9,look=(0,.1)),**kw)); cap(g,x,y+h*.60,w*1.03,t)
        elif i==1: mth(g,x,y+h*.60,w*1.02,t,**dict(dict(mood=.7,look=(0,.1)),**kw)); hat and deer(g,x,y+h*.60,w*1.02,t)
        else: bob(g,x,y+h*.06,w*.33,t,**dict(dict(look=(0,0),smile=.8,glow=.6),**kw))
        g.restore(); g.drawRoundRect(r,w*.07,w*.07,P(frame,a,max(2.,w*.028)))
    def names(s,c,t,k,typed=None):
        """the list: k names; typed = second at which the last one is written"""
        x,y,w,h=LST
        for i in range(k):
            tx=NM20[i+1]; last=i==k-1 and typed is not None; m=len(tx) if not last else int(max(0,min(len(tx),(t-typed)/.045))); f=29.; Y=y+96+i*32.; text(c,f"{i+1}",x+58,Y,23,"#8A6A3E",1,800,"r"); m and text(c,tx[:m],x+74,Y,min(f,fit(tx,f,900,w-150)),"#17223F",1,900,"l")
    def hall(s,c,t,k,typed=None,open_=None,lamps=None):
        """the hall with k solved rooms; open_: (door, 0…1)"""
        s.hallpic(c); s.names(c,t,k,typed)
        for i in range(1,10):
            done=i<k or (i==k and (typed is None or t>=typed+.1)); col=GREEN if done else "#FF4D5E"; l=1. if done else .35+.3*math.sin(t*4+i); x=DX(i); y0=HFL-DH; c.drawCircle(x+50,y0-58,9.5,P("#05060C")); c.drawCircle(x+50,y0-58,7.5,P(col,.35+.65*l)); c.drawCircle(x+50,y0-58,32,skia.Paint(BlendMode=skia.BlendMode.kPlus,Shader=skia.GradientShader.MakeRadial((x+50,y0-58),32,[C4(col,.65*l),C4(col,0)],[0,1])))
            if done: check(c,x-50,y0-58,11,1.,6.)
        if open_ and open_[1]>0: s.door(c,open_[0],open_[1])
    def enter(s,c,t,a,n,draw):
        """from the hall through door n into the room: 2.3 s; draw(c,t): the room"""
        u=t-a; T1,T2,T3=1.02,2.02,2.42
        if u<T2:
            z=sm(u,T1,T2-T1)**1.6; x,y=DX(n),HFL-DH*.50; k=math.exp(z*math.log(7.6)); o=sm(u,T1-.22,.62); c.save(); px=960+(x-960)*(1-z); X=x+(960-x)*z; Y=y+(520-y)*z; X=min(x*k,max(X,1920-(1920-x)*k)); Y=min(y*k,max(Y,1080-(1080-y)*k)); c.translate(X,Y); c.scale(k,k); c.translate(-x,-y); s.hall(c,t,n-1,a+.16 if n not in(2,5) else None,(n,o))
            w1=sm(u,.10,.4)
            if z<.5: s.walk(c,t,x,HFL+150,u)
            c.restore(); f=sm(u,T2-.30,.30); f>0 and c.drawRect(skia.Rect.MakeWH(1920,1080),P("#FFF1CC",f))
        else: draw(c,t); f=1-sm(u,T2,T3-T2); f>0 and c.drawRect(skia.Rect.MakeWH(1920,1080),P("#FFF1CC",f))
    def walk(s,c,t,x,y,u):
        """Gut and Math run to the door"""
        for i,(f,dx) in enumerate(((gut,-62),(mth,62))): X=x+dx+(-260 if x>600 else 260)*(1-sm(u,0.,.95)); j=.09*abs(math.sin(t*13+i*1.4))*(u<1.); f(c,X,y,150,t,mood=.9,jump=j,look=(.3,.5),say=lips(t,"GM"[i])); (cap,deer)[i](c,X,y,150,t,j)
