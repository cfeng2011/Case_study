"""x04, part 3: the opening (France is lifted off the Earth and rolled up; the wall of 195; the question) and the ending (all stick together, water, Earth)."""
from parade import *
import base as F
W,E_,Z_,AT,TS,CY,PI=F.W,F.E_,F.Z_,F.AT,F.TS,F.CY,math.pi
tag,arrow,bubble,panel=F.tag,F.arrow,F.bubble,F.panel
BYE=lambda t,b,d=.25: 1-sm(t,b-d,d)
CROWD="us br in gb de jp fr ca mx au ng za kr es it nl tr id ph eg ar pl se pk co ke vn ma".split()
NEAR=("esp","prt","gbr","irl","bel","nld","lux","deu","che","ita","aut","dnk","cze","pol","mar","dza","tun","swe","nor","hrv","svn","hun","svk","bih","srb")
ERD=(.30,.55,1.,.55)
def earth(c,x,y,R,lon,tilt=.25,ex=1.05,al=1.,air=ERD,fc=None): globe(c,F.pic("earth"),x,y,R,lon,tilt,0,None,0,ex,.35,(0,0,0,0),air,al); fc is not None and face(c,x,y,R,**fc)
class Ends:
    # ---- the sheet: a country that is lifted and rolled up with its area unchanged at every moment ----
    _sh=None
    def sheet(s,c,cx,cy,k,u1,u2,pit,yaw=0.,al=1.):
        """u1: outline → round disc of the same area; u2: flat → closed ball (pieces of balls of the same area); pit: tipped back; k: units per km"""
        NR,NP=15,96; A=551695.; R=math.sqrt(A/4/PI)
        if Ends._sh is None:
            F.shape("zaf",0,0,1,0,0); r=max(F.SH["fra"],key=len); a=np.radians(np.array(r)); lo,la=a[:,0],a[:,1]; l0,b0=math.radians(2.45),math.radians(46.6); q=np.sqrt(2/(1+np.sin(b0)*np.sin(la)+math.cos(b0)*np.cos(la)*np.cos(lo-l0))); P_=np.stack([6371*q*np.cos(la)*np.sin(lo-l0),6371*q*(math.cos(b0)*np.sin(la)-math.sin(b0)*np.cos(la)*np.cos(lo-l0))],1); B=[]
            for f in np.arange(NP)/NP*2*PI:      # how far the outline is from the middle in every direction
                d=np.array([math.cos(f),math.sin(f)]); a_,b_=P_[:-1],P_[1:]; e_=b_-a_; den=d[0]*e_[:,1]-d[1]*e_[:,0]; den=np.where(abs(den)<1e-9,1e-9,den); tt=(a_[:,0]*e_[:,1]-a_[:,1]*e_[:,0])/den; uu=(a_[:,0]*d[1]-a_[:,1]*d[0])/den; ok=(tt>0)&(uu>=0)&(uu<=1); B.append(tt[ok].max() if ok.any() else 1.)
            Ends._sh=np.array(B)
        b=Ends._sh; f=np.arange(NP+1)/NP*2*PI; B=np.concatenate([b,b[:1]]); q=(np.arange(NR+1)/NR)[:,None]; r=q*(B*(1-u1)+2*R*u1)[None]; x0,y0=q*B*np.cos(f),q*B*np.sin(f); kap=max(1e-5,u2/R); th=2*np.arcsin(np.clip(r*kap/2,0,1)); rr_=np.sin(th)/kap; X=rr_*np.cos(f); Y=rr_*np.sin(f); Z=-(1-np.cos(th))/kap+R*u2; n=np.stack([np.sin(th)*np.cos(f),np.sin(th)*np.sin(f),np.cos(th)],-1)
        cp,sp,cw,sw=math.cos(pit),math.sin(pit),math.cos(yaw),math.sin(yaw); rot=lambda x,y,z: (x*cw+z*sw,(y*cp+(-x*sw+z*cw)*sp),(-y*sp+(-x*sw+z*cw)*cp)); X2,Y2,Z2=rot(X,Y,Z); N=np.stack(rot(n[...,0],n[...,1],n[...,2]),-1)
        H=float(max(abs(b*np.cos(f[:-1])).max(),abs(b*np.sin(f[:-1])).max()))*1.0; m=n; w=.58*m+.42*np.arcsin(np.clip(m,-1,1))*.63662; mix_=u2**2; U=(.5+x0/H*.5)*(1-mix_)+(.5+.4925*w[...,0])*mix_; V=(.5-y0/H*.5)*(1-mix_)+(.5-.4925*w[...,1])*mix_; K=np.array([-.50,.66,.60]); K/=np.linalg.norm(K); im=F.fl("fr"); i,j=np.meshgrid(np.arange(NR),np.arange(NP),indexing="ij"); id_=lambda a,b: (a*(NP+1)+b).ravel(); Q=np.concatenate([np.stack([id_(i,j),id_(i+1,j),id_(i+1,j+1)],1),np.stack([id_(i,j),id_(i+1,j+1),id_(i,j+1)],1)]); fx,fy,fz=X2.ravel(),Y2.ravel(),Z2.ravel(); Nz=N[...,2].ravel()
        def layer(sel,tex,dark,dy=0.):
            T=Q[sel]; 
            if not len(T): return
            T=T[np.argsort(fz[T].mean(1))]; ids=T.ravel(); nn=N.reshape(-1,3)[ids]*(1 if tex else -1); d=np.clip(nn@K,0,1); L=np.clip((.50+.62*d+.10*nn[:,1])*dark,0,1); pos=[skia.Point(float(a),float(b)) for a,b in zip(cx+fx[ids]*k,cy-fy[ids]*k+dy)]; col=[skia.Color(*([int(255*v)]*3 if tex else [int(150*v),int(104*v),int(70*v)]),int(255*al)) for v in L]; tx=[skia.Point(float(a)*im.width(),float(b)*im.height()) for a,b in zip(U.ravel()[ids],V.ravel()[ids])]
            p=skia.Paint(AntiAlias=True); 
            if tex: p.setShader(im.makeShader(CL,CL,SP)); c.drawVertices(skia.Vertices(skia.Vertices.kTriangles_VertexMode,pos,tx,col),p,skia.BlendMode.kModulate)
            else: c.drawVertices(skia.Vertices(skia.Vertices.kTriangles_VertexMode,pos,pos,col),p,skia.BlendMode.kDst)
        fr=Nz[Q].mean(1)>0
        if u2<.6: layer(fr,True,.34,15*(1-u2/.6)*math.sin(max(.15,pit)))
        layer(~fr,False,1.); layer(fr,True,1.)
    def intro(s,c,t):
        q2,q3,q4,q5=AT["q2"],AT["q3"],AT["q4"],AT["q5"]; lift=W("q2","Lift",.05); roll=W("q2","roll",-.15); s.sky.draw(c,t,t*26)
        if t<q2+1.3:      # the Earth and a ring of little planets
            u=sm(t,q2-.62,1.15); R=250*math.exp(u*math.log(2500/250)); cy=lerp(590,1000,u) if False else 590+u*(0); out=1+u*2.2; n=len(CROWD); L=[]; a=e(t,-.4,1.3)
            for i,k in enumerate(CROWD): g=i/n*2*PI+.33*t; d=math.sin(g); L.append((d,k,960+math.cos(g)*(330+470*a)*out,cy-20+d*(90+185*a)*out,(54+26*d)*out**.5,i))
            L.sort(); [s.small(c,k,x,y,r,t,i) for d,k,x,y,r,i in L if d<0]; earth(c,960,cy,R,lerp(.9+.22*t,.045,sm(t,q2-.8,1.2)),lerp(.22,.813,sm(t,q2-.7,1.2)),1.05,1,ERD,None); u<.5 and face(c,960,cy,R,(0,.25),1.,0 if (t%3.1)>.12 else 1,1.,0,.75*abs(math.sin(t*9))*(t<E_("q1","planet")) if t>.5 else 0,al=1-min(1,u*3)); [s.small(c,k,x,y,r,t,i) for d,k,x,y,r,i in L if d>=0]
            a=sm(t,.35,.3)*BYE(t,q2-.25); 
            if a>0: g=pop(t,.35,.4); c.save(); c.translate(960,128); c.scale(g,g); text(c,"Every country = one planet",0,0,92,"#FFFFFF",a,800,out=12); c.restore()
        if t>=q2+.12 and t<q3+.2:      # the map of Europe
            a=sm(t,q2+.12,.5)*(1-sm(t,roll-.5,.7)); m=sm(t,lift,1.0)
            if a>0:
                k=.72*(1+.10*sm(t,q2+.5,3)); cx,cy=960,590; c.saveLayerAlpha(None,int(255*a)); c.drawRect(skia.Rect.MakeWH(1920,1080),grad(0,0,1920,1080,(("#2C74D6",1,0),("#1B57B4",1,1))))
                if not hasattr(s,"_eu"): s._eu=[F.shape(q,0,0,1.,2.45,46.6) for q in NEAR]; s._fr=F.shape("fra",0,0,1.,2.45,46.6)
                c.save(); c.translate(cx,cy); c.scale(k,k); [c.drawPath(p,P("#7CC86B" if i%3 else "#93D37C",1)) or c.drawPath(p,P("#FFFFFF",.55,4)) for i,p in enumerate(s._eu)]; hot=sm(t,W("q2","France",.15),.3); c.drawPath(s._fr,P(F.mixc("#7CC86B","#5B3A24",m))); hot>0 and m<.02 and c.drawPath(s._fr,P(YEL,hot,14)); c.restore(); c.restore()
        if t>=q2+.62 and t<q4+.1:
            a=sm(t,q2+.62,.3); u1=sm(t,roll,.75); u2=sm(t,roll+.25,1.15); m=sm(t,lift,.8); pit=1.02*sm(t,lift+.1,.8)*(1-sm(t,roll+1.15,.65)); k=lerp(.79,.95,m); cx=lerp(960,1310,sm(t,q3-.25,.6)); cy=590-60*m+12*math.sin(t*2.2)*m; done=roll+1.72
            if t<done: c.save(); m>0 and c.drawOval(skia.Rect.MakeXYWH(960-330,720+20*m,660,120),skia.Paint(Color4f=skia.Color4f(0,0,.05,.34*m*(1-u1)),AntiAlias=True,MaskFilter=blur(26))); s.sheet(c,cx,cy,k,u1,u2,pit,0.,a); c.restore(); t>done-.16 and F.flag(c,F.fl("fr"),cx,cy,209.53*k,.05*math.sin(t*2),0,.20,.6,1.,(t-done+.16)/.16)
            else:
                R=209.53*k; u=t-done; hp=W("q3","Bonjour"); v=(t-hp)/HOP_; y=40*4*v*(1-v) if 0<=v<1 else 0; x=lerp(960,1310,sm(t,q3-.25,.6)); z=1+.10*math.exp(-u*7)*math.cos(u*26); g=1-sm(t,q4-.05,.15); R*=z*max(.01,g); F.flag(c,F.fl("fr"),x,cy-y,R,.05*math.sin(t*2),0,.20,.6+.4*sm(t,done,.3)); face(c,x,cy-y,R,(0,0) if t>hp-.3 else (-.9,0),1.,1. if t<done+.25 else 0.,1.1,0,.9*(0<t-hp<.55)); bubble(c,"Bonjour!",x+70,cy-y-R-8,58,1,pop(t,hp,.3)*g)
                b=sm(t,q3-.1,.4)*g
                if b>0: b1=s._fr.getBounds(); c.save(); c.translate(560,cy); c.scale(k*.80,k*.80); c.drawPath(s._fr,P("#FFFFFF",.16*b)); pe=P("#FFFFFF",.95*b,6); pe.setPathEffect(skia.DashPathEffect.Make([26,18],0)); c.drawPath(s._fr,pe); c.restore(); text(c,"=",930,cy+34,130,YEL,b,800); text(c,"551,695 km²",560,930,58,"#FFFFFF",b*sm(t,W("q3","same area"),.25),800); text(c,"551,695 km²",1310,930,58,"#FFFFFF",b*sm(t,W("q3","same area",.25),.25),800)
        if q4-.1<t<W("q5","Pluto",-.30):      # the wall of 195
            g1=1-sm(t,W("q5","Pluto",-.80),.45); L=s.p_all; w0=W("q4","from"); w1=E_("q4","biggest")
            for i,k in enumerate(L):
                x,y=60+(i%20)*94.7+(237 if i>=180 else 0),76+(i//20)*103; u=pop(t,q4+.05+.9*((i*73)%195)/195,.3)*g1
                if u<=0: continue
                v=(t-lerp(w0,w1,i/194))/.34; h=34*4*v*(1-v) if 0<v<1 else 0; r=43*u; F.flag(c,F.fl(k),x,y-h,r,.05*math.sin(t*2+i),0,.2,1.); face(c,x,y-h,r,(0,0),1.,1. if ((t+i*.37)%3.3)<.12 else 0.,1.,0,.8 if 0<v<1.2 else 0.)
        g=pop(t,W("q5","Guess"),.35)*BYE(t,W("q5","Pluto",-.25)); g>0 and (c.save(),c.translate(960,540),c.scale(g,g),rr(c,-470,-120,940,220,60,"#0A1030",.92),text(c,"Guess first!",0,40,130,YEL,1,800),c.restore())
        if t>=W("q5","Pluto",-.45):
            px,py=960,300; R=175*pop(t,W("q5","Pluto",-.35),.45); w,h=F.wd("pluto"); up=t>W("q5","Is it")
            if R>1: globe(c,w,px,py,R,.0,.06,.04*math.sin(t*1.6),h,.08,1.08,.1); face(c,px,py-R*.02,R*.92,(0,-.5) if up else (0,0),1.,0. if ((t*1.)%2.9)>.12 else 1.); text(c,"Pluto",px+R+30,py+22,64,CY,sm(t,W("q5","Pluto"),.25),800,"l")
            for i,(k,n,ph) in enumerate((("au","Australia","Australia"),("us","United States","the United"),("ru","Russia","Russia"))):
                g=pop(t,W("q5",ph,-.05),.35)
                if g>0: x=400+560*i; y=735; r=128*g; v=(t-W("q5",ph))/HOP_; y-=36*4*v*(1-v) if 0<v<1 else 0; F.flag(c,F.fl(k),x,y,r,.04*math.sin(t*2+i),0,.2); face(c,x,y,r,(0,.5) if t>Z_("q5") else (0,0),1.,0. if ((t+i)%2.7)>.11 else 1.,1.,0,.8*(0<v<1)); c.drawCircle(x-r*.86,y-r*.78,36*g,P(YEL)); text(c,"ABC"[i],x-r*.86,y-r*.78+17*g,46*g,"#0A1030",1,800); text(c,n,x,950,52,"#FFFFFF",g,800)
            s.ring(c,t,Z_("q5")+.08,1.45,1500,300,64)
            b=sm(t,Z_("q5")-.2,.3); text(c,"Which one is as big as Pluto?",960,70,56,YEL,sm(t,W("q5","ends"),.3),800,out=6)
    def small(s,c,k,x,y,r,t,i): F.flag(c,F.fl(k),x,y,r,.06*math.sin(t*2+i),0,.2); face(c,x,y,r,(math.copysign(.5,960-x),.1),1.,1. if ((t+i*.41)%3.1)<.12 else 0.)
    # ---- the ending ----
    def finale(s,c,t):
        t0=TS["sZ"]; h1,h2,h3,h4,h5,h6=(AT["h%d"%i] for i in range(1,7)); s.sky.draw(c,t,t*26); q=F.pic("quilt",1); qh=F.pic("quilt_h",1); S_=s.p.I
        if not hasattr(s,"_ga"):
            L=sorted(F.LA,key=lambda z:-z["a"]); rg=np.random.default_rng(4); n=len(L); s._ga=[(z["c"],z["d"],t0+.10+2.0*(i/n)**.75,rg.uniform(0,2*PI),rg.uniform(.5,1.1)*(1 if i%2 else -1),z["a"]) for i,z in enumerate(L)]; s._gs=sum(z["a"] for z in L)
        FL=.95; k0=300/3261.; got=sum(z[5] for z in s._ga if z[2]+FL<=t)/s._gs; grow=math.sqrt(max(0.,got)); ml=sm(t,h2-.1,.7)*(1-sm(t,h4+.05,.9)); zo=sm(t,h4+.1,1.1); wt=sm(t,W("h4","water",.15),2.1); Rq=300*grow*lerp(1,.72,zo); Re=Rq*lerp(1,12742/6522.,wt); cx=lerp(960,560,ml); cy=560; spin=.9*max(0,t-t0)*.5+.22*max(0,t-h2); nb=sum(1 for z in s._ga if 0<t-z[2]-FL<.12); Re*=1+.006*min(5,nb)
        if Re>4:
            if wt<1: globe(c,q,cx,cy,Re,spin,.12,0,qh,.10,1.05,.85,(0,0,0,0),(.3,.55,1.,.35*wt))
            if wt>0:
                c.save(); yl=cy+Re*(1.12-2.3*wt); p=skia.Path().moveTo(0,1080).lineTo(0,yl); [p.lineTo(x,yl+13*math.sin(x*.021+t*9)+7*math.sin(x*.047-t*6)) for x in range(0,1930,16)]; p.lineTo(1920,1080).close(); wt<1 and c.clipPath(p,skia.ClipOp.kIntersect,True); earth(c,cx,cy,Re,lerp(-1.6,.35,sm(t,h4,4))+.10*max(0,t-h5),.22,1.05,1.,(.30,.55,1.,.55*wt)); c.restore()
                if wt<1: c.save(); c.clipPath(skia.Path().addCircle(cx,cy,Re),skia.ClipOp.kIntersect,True); p2=skia.Path().moveTo(0,yl); [p2.lineTo(x,yl+13*math.sin(x*.021+t*9)+7*math.sin(x*.047-t*6)) for x in range(0,1930,16)]; c.drawPath(p2,P("#E6F6FF",.95,10)); c.restore()
            fa=sm(t,h2-.5,.35)
            if fa>0:
                wk=W("h5","Hello"); wink=1. if (wk+.55<t<wk+1.0) else 0.; bl=1. if ((t%3.2)<.12) else 0.; sp=.8*(0<t-W("h3","Almost")<1.1)*abs(math.sin(t*9)); wet=sm(t,W("h4","water",.3),.4)*(1-sm(t,h5-.3,.4)); face(c,cx,cy,Re,(.9,.05) if h3<t<h4 else (0,.9) if h4-.0<t<W("h4","water",.4) else (0,0),lerp(1.,-.2,wet) if t<h5 else 1.,max(bl,wet*.9*(1 if t<h5-.35 else 0)),1+.15*(h4<t<h5),0,max(sp,.9*(0<t-wk<.5)),al=fa,blush=.5*sm(t,h5,.4))
        for k,d,a,g,w_,_ in s._ga:      # all the balls fly in
            u=(t-a)/FL
            if -1.2<u<1: v=max(0,u); z=1-v**2.2; r=(1150+150*w_)*z; ang=g+w_*2.4*v; R=max(7.,d/2*k0)*(1+.25*z); x,y=960+math.cos(ang)*r,560+math.sin(ang)*r*.8; F.flag(c,F.fl(k),x,y,R,ang*2,0,.2); R>16 and face(c,x,y,R,(0,0),.2,0,1.2,0,.9)
        if h1<t<h2+.1 and grow>.6: text(c,"All 195 together",960,110,78,"#FFFFFF",sm(t,Z_("h1"),.3)*BYE(t,h2+.1),800,out=10)
        a=sm(t,h2,.3)*BYE(t,h3+.05)
        if a>0:
            text(c,"How big is this planet?",960,96,70,YEL,a,800,out=8)
            for i,(k,n,ph) in enumerate((("moon","like the Moon","Like the Moon"),("mars","like Mars","like Mars"),("earth","like the Earth","the Earth"))):
                g=pop(t,W("h2",ph),.3)*a
                if g>0:
                    x,y,r=1210,290+255*i,(56,80,112)[i]*g
                    if k=="earth": earth(c,x,y,r,.2)
                    else: w,h=F.wd(k); globe(c,w,x,y,r,0,.1,0,h,.08,1.05,.1)
                    c.drawCircle(x-170,y,36*g,P(YEL)); text(c,"ABC"[i],x-170,y+17,46,"#0A1030",g,800); text(c,n,x+150,y+18,54,"#FFFFFF",g,800,"l")
            s.ring(c,t,Z_("h2")+.05,1.5,560,965,56)
        a=sm(t,h3-.1,.3)*BYE(t,h4+.55,.4)
        if a>0:
            u=e(t,h3-.05,.8)-sm(t,h4+.1,.6); x=lerp(2400,1330,u); R=300*6779/6522; w,h=F.wd("mars"); globe(c,w,x,560,R,.2+.05*t,.15,0,h,.13,1.05,.1,al=1); face(c,x,560,R,(-.9,0),.8,0,1.15,0,.4*(t<h3+1)); text(c,"all 195 countries",560,960,50,"#FFFFFF",a,800,out=6); text(c,"6,522 km",560,1022,50,YEL,a,800,out=6); text(c,"Mars",x,960,50,"#FFFFFF",a,800,out=6); text(c,"6,779 km",x,1022,50,YEL,a,800,out=6); g=pop(t,W("h3","Mars"),.3)*a; g>0 and (c.save(),c.translate(960,110),c.scale(g,g),tag(c,"B  almost like Mars",0,20,70,"#6CF0B0"),c.restore())
        a=sm(t,W("h4","water"),.25)*BYE(t,h5-.2)
        if a>0:      # water
            rg=np.random.default_rng(2)
            for i in range(150): ph=rg.random(); an=rg.uniform(0,2*PI); v=(t*1.1+ph)%1.; r=Re*(1+.9*(1-v)); x,y=cx+math.cos(an)*r,cy+math.sin(an)*r; c.drawCircle(x,y,rg.uniform(5,13)*(.5+v*.5),P("#58BBFF",.85*a*min(1,v*4)))
            tag(c,"+ oceans",960,120,70,"#8FD3FF",a)
        if t>h5-.1: text(c,"Hello, Earth!",960,92,80,"#FFFFFF",sm(t,W("h5","Hello"),.25)*BYE(t,h6+.1),800,out=10)
        if t>h6-.4:      # the ring again
            a=e(t,h6-.4,1.2); n=len(CROWD)
            for i,k in enumerate(CROWD): g=i/n*2*PI+.30*t; d=math.sin(g); x,y=960+math.cos(g)*(430+400*a),540+d*(120+190*a); hid=d<0 and math.hypot(x-960,y-560)<Re+40; (not hid) and s.small(c,k,x,y,(50+22*d)*min(1,a*1.3),t,i)
            b=sm(t,h6+.2,.4); tag(c,"Who was next to your country?",960,110,66,YEL,b); tag(c,"Tell me in the comments",960,1010,50,"#FFFFFF",sm(t,W("h6","Tell"),.3))
HOP_=.40
