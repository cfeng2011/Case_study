"""Shorts from the planet engine: a country is rolled up into a ball, then all countries of a region are called by name from the smallest to the biggest, in two columns that climb (1080x1920 units, drawn at 1440x2560, 60 pictures a second).
python3 en/b3/march.py NAME cut | times | look T1,T2,… [COLS] [TILE] | video | audio | meta   (the region and the lines of a Short: CONF)
cut: takes the names out of the recordings of film x04 and the lines out of $WORK/march/out, a little faster, and writes script.json and times.json"""
import sys,os,json,math,subprocess; MH=os.path.dirname(os.path.abspath(__file__)); X4=MH+"/../x04/"; sys.path[:0]=[X4,MH]
from parade import *
import base as F,tune
PI=math.pi; CY=F.CY; HOP=.38; LD={q["c"]:q for q in F.LA}; REG=json.load(open(X4+"regions.json")); OUT=os.environ.get("WORK","")+"/march/out/"
# region, country that is rolled up (flag, outline, middle), what it says, moon of the same size and its country, lines, what stands after the last one
CONF=dict(
 s131=dict(reg="Europe",roll=("de","deu",10.4,51.2),say="Hallo!",moon=("mimas","es"),L=("eu1","eu2","eu3","eu4","z1"),plus=["pluto"],end=(430,0.),col=("#0A1236","#1B2A78","#4A2F9A")),
 s132=dict(reg="Asia",roll=("th","tha",101.2,14.6),say="Sawasdee!",moon=("janus","kr"),L=("as1","as2","as3","as4","z1"),plus=["moon"],end=(300,0.),col=("#1A0A24","#4A1650","#8A2A5A")),
 s133=dict(reg="Africa",roll=("ng","nga",8.1,9.2),say="Hello!",moon=("enceladus","mz"),L=("af1","af2","af3","af4","z2"),plus=[],col=("#061A1E","#0C444A","#1E7A62")),
 s134=dict(reg="North America",roll=("us","usa48",-96.,38.5),say="Howdy!",moon=None,L=("na1","na2",None,"na4","z1"),plus=[],end=(450,0.),col=("#0A1030","#1A2A6E","#7A2F6A")),
 s135=dict(reg="South America",roll=("cl","chl",-71.5,-36.5),say="¡Hola!",moon=("ceres","ar"),L=("sa1","sa2","sa3","sa4","z2"),plus=[],col=("#0A1A10","#1A4A2E","#5A7A2A")),
 s136=dict(reg="Oceania",roll=("au","aus",134.,-25.6),say="G'day!",moon=None,L=("oc1","oc2",None,"oc4","z1"),plus=[],col=("#04162A","#0A3E6E","#1E8AA8")))
def said(c): import words; return words.said(c)
class March(Flat):
    FP=60
    def __init__(s,name):
        s.nm=name; s.C=CONF[name]; d=MH+"/../"+name; T=json.load(open(d+"/times.json")); s.AT=T["AT"]; s.DUR=T["DUR"]; s.END=T["END"]; s.SHOTS=[("s",0.,T["END"])]; s.T=T; super().__init__(d); s.W,s.H=1080,1920; s.build(); s.PALE=s.C["col"]
    # ---- the list: two columns that climb, everything to scale ----
    def build(s):
        C=s.C; cs=[c for c in REG[C["reg"]] if not(C["reg"]=="Oceania" and c=="au")]; I=[Item(c,"flag",LD[c]["d"],LD[c]["l"]) for c in cs]+[Item(k,"moon",*F.MOON[k]) for k in ([C["moon"][0]] if C["moon"] else [])+C["plus"]]; I.sort(key=lambda q:q.d); s.I=I; s.N={q.k:q for q in I}; y=0.; s.X=[]; s.Y=[]; last=0.
        for j,q in enumerate(I): y+=.42*(last+q.d) if j else 0.; last=q.d; s.Y.append(y); s.X.append((-1 if j%2 else 1)*-.57*q.d)
        s.X,s.Y=np.array(s.X),np.array(s.Y); K=s.T["KEYS"]; P_=[(s.T["ROW"]-.6,-1.6),(s.T["ROW"]-.05,-.15)]; idx={q.k:j for j,q in enumerate(I)}
        for i,(t,k) in enumerate(K):
            s.N[k].wake=min(s.N[k].wake,t); nx=K[i+1][0] if i+1<len(K) else s.END+1; a=max(P_[-1][0]+.02,t+.04); P_.append((a,idx[k])); b=nx-.42
            if b>a+.12: P_.append((b,idx[k]+.02))
        P_.append((s.END+1,P_[-1][1]+.02)); P_.append((s.END+3,P_[-1][1]+.02)); s.f=pchip([p[0] for p in P_],[p[1] for p in P_]); s.ld=np.log([q.d for q in I]); s.ix=idx
        for k in ([C["moon"][0]] if C["moon"] else []): s.N[k].wake=s.N[C["moon"][1]].wake+.15
        for k in C["plus"]: s.N[k].wake=s.N[K[-1][1]].wake+.9
        s.order=sorted([q for q in I if q.wake<1e8],key=lambda q:q.wake); s.cnt=sorted(q.wake for q in I if q.kind=="flag")
    def zoom(s,t): L=s.T["KEYS"][-1][0]; return lerp(440.,s.C.get("end",(590,.72))[0],sm(t,L-.1,.9))
    def cam(s,t):
        f=float(s.f(t)); n=np.arange(len(s.I)); f0=max(0.,min(len(s.I)-1.,f)); ex=min(0.,f)*.9; d=math.exp(np.interp(f0,n,s.ld)); px=s.zoom(t)/d; Y=float(np.interp(f0,n,s.Y))+ex*d*.84; L=s.T["KEYS"][-1][0]; X=s.X[s.ix[s.T["KEYS"][-1][1]]]*s.C.get("end",(590,.72))[1]*sm(t,L-.1,.9); return X,Y,px
    def place(s,t):
        X,Y,px=s.cam(t); V=[]
        for q,x,y in zip(s.I,s.X,s.Y):
            R=q.d/2*px; a,b=540+(x-X)*px,1030-(y-Y)*px
            if R>1.5 and -R<a<1080+R and -R<b<1920+R+90: V.append((q,a,b,R))
        return V,px
    # ---- pictures ----
    def sky(s,c,t,pan):
        if not hasattr(s,"_lo"):
            s._lo=surf(270,480); rg=np.random.default_rng(1); z=np.zeros((256,256,4),np.uint8); z[...,:3]=rg.integers(0,255,(256,256,1)); z[...,3]=255; s._no=skia.Image.fromarray(z,skia.kRGBA_8888_ColorType); rg=np.random.default_rng(3); s._st=[(rg.uniform(0,1080,n),rg.uniform(0,2100,n),rg.uniform(r0,r1,n),rg.uniform(.25,1.,n),v,rg.uniform(0,6.3,n)) for n,r0,r1,v in((230,.8,1.5,.03),(90,1.4,2.3,.06),(24,2.2,3.3,.11))]; s._ne=[(rg.uniform(0,1080),rg.uniform(0,2600),rg.uniform(380,700),k) for k in range(7)]
        A,B,C=s.PALE; g=s._lo.getCanvas(); g.save(); g.scale(.25,.25); g.drawRect(skia.Rect.MakeWH(1080,1920),grad(0,0,0,1920,((A,1,0),(B,1,.60),(C,1,1)))); neb=(F.mixc(C,"#FFFFFF",.15),F.mixc(B,"#FF4FA0",.45),F.mixc(B,"#3FC8FF",.45))
        for x,y,r,k in s._ne: Y=(y+pan*.018)%2700-400; g.drawRect(skia.Rect.MakeLTRB(x-r,Y-r,x+r,Y+r),skia.Paint(Shader=rad(x,Y,r,((neb[k%3],.24,0),(neb[k%3],.08,.5),(neb[k%3],0,1)))))
        g.restore(); c.drawImageRect(s._lo.makeImageSnapshot(),skia.Rect.MakeWH(270,480),skia.Rect.MakeWH(1080,1920),skia.SamplingOptions(skia.FilterMode.kLinear),None); c.drawRect(skia.Rect.MakeWH(1080,1920),skia.Paint(Shader=s._no.makeShader(skia.TileMode.kRepeat,skia.TileMode.kRepeat,skia.SamplingOptions(skia.FilterMode.kNearest)),Alphaf=.010,BlendMode=skia.BlendMode.kPlus))
        for X,Y,R,A_,v,ph in s._st:
            for x,y,r,q in zip(X,(Y+pan*v)%2100-90,R,A_*(.72+.28*np.sin(t*1.9+ph))): c.drawCircle(float(x),float(y),float(r),skia.Paint(Color4f=skia.Color4f(1,1,1,float(q)),AntiAlias=True))
    def ball(s,c,q,x,y,R,ex=1.,roll=0.,look=(0,0),mood=1.,blink=0.,big=1.,say=0.,blush=0.,al=1.,sq=1.):
        R>40 and ex>.8 and c.drawCircle(x,y,R*1.16,skia.Paint(AntiAlias=True,Shader=rad(x,y,R*1.16,(("#9FD4FF",0,0),("#9FD4FF",.34*al,.84),("#9FD4FF",.10*al,.93),("#9FD4FF",0,1))))); c.save(); c.translate(x,y); c.scale(1/math.sqrt(sq),sq)
        if q.kind=="flag": F.flag(c,F.fl(q.k),0,0,R,roll,.14*look[0],.20,ex,1.,al)
        else: w,h=F.wd(q.k); globe(c,w,0,0,R,-.15 if q.k=="mimas" else 0.,.35 if q.k=="enceladus" else .08,roll,h,min(.33,max(.03,HGT[q.k]*.55)),ex*1.05,.10,POT.get(q.k,(0,0,0,0)),(0,0,0,0),al)
        R>13 and face(c,0,0 if q.kind=="flag" else -R*.02,R*(1. if q.kind=="flag" else .9),look,mood,blink,big,0.,say,.20*look[0],0.,blush,al,roll=roll); c.restore()
    def row(s,c,t):
        V,px=s.place(t); X,Y,_=s.cam(t); act=[q for q in s.order if q.wake<=t]; act=act[-1] if act else None; P0={q.k:(x,y) for q,x,y,_ in V}; s.V=P0
        for q,x,y,R in V[::-1]:
            u=t-q.wake; on=u>=0; look=(0.,0.); h=0.; sq=1.; say=0.; bl=1.; ex=.50
            if on:
                v=u/HOP; ex=.5+.5*e(t,q.wake,.14); h=.20*4*v*(1-v)*2*R if v<1 else 0.; z=u-HOP; sq=1-.12*math.exp(-z*9)*math.cos(z*27) if z>0 else 1+.06*math.sin(PI*v); say=.85*(1-sm(t,q.wake+.20,.3)); bl=1. if (u>.8 and (t+q.seed)%3.3<.11) or u<.04 else 0.
                if act is not q and act.k in P0: dx,dy=P0[act.k][0]-x,y-P0[act.k][1]; n=max(1.,math.hypot(dx,dy)); look=(dx/n*.95,dy/n*.95)
            s.ball(c,q,x,y-h,R,ex,(.05*math.sin(t*2.1+q.seed) if on else .03*math.sin(t+q.seed)),look,1. if on else .2,bl,1+.18*math.exp(-max(0,u)*2.5)*on,say,0.,1.,sq)
        for q,x,y,R in V:
            u=t-q.wake
            if u<0: continue
            fs=min(60.,R*.285)
            if fs<15: continue
            L=q.name.split("|"); wm=min(2*min(x,1080-x)-30,max(2.2*R,250)); fs=min(fs,min(fit(l,fs,800,wm) for l in L)); g=pop(t,q.wake+.04,.26); on=act is q; col=YEL if on else CY if q.kind=="moon" else "#FFFFFF"; c.save(); c.translate(x,y+R+fs*.98); z=g*(1+.12*on*math.exp(-u*3)); c.scale(z,z); yy=0.
            for l in L: text(c,l,0,yy,fs,col,1,800,out=6); yy+=fs*1.02
            if q.kind=="moon": text(c,q.sub,0,yy-fs*.10,fs*.66,"#D5DEFF",1,700,out=5); yy+=fs*.74
            text(c,size(q.d),0,yy-fs*.06,fs*.78,"#C9D6FF",1,700,out=5); c.restore()
        return V,px,act
    # ---- the country that is rolled up ----
    def outline(s):
        if not hasattr(s,"_ol"): k,sh,lo,la=s.C["roll"]; s._ol=F.shape(sh,0,0,1.,lo,la,big=14); b=s._ol.getBounds(); s._ob=b; s._HH=max(b.width(),b.height())/2; s._ox,s._oy=(b.left()+b.right())/2,(b.top()+b.bottom())/2
        return s._ol
    def flat(s,c,cx,cy,k,pit,al=1.):
        p=s.outline(); H=s._HH; im=F.fl(s.C["roll"][0]); c.save(); al<1 and c.saveLayerAlpha(None,int(255*al)); c.translate(cx,cy)
        for i in range(int(26*math.sin(pit)),0,-2): c.save(); c.translate(0,i*1.4); c.scale(k,k*math.cos(pit)); c.drawPath(p,P("#6B4226" if i>8 else "#3F8E3A")); c.restore()
        c.scale(k,k*math.cos(pit)); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); c.drawImageRect(im,skia.Rect.MakeLTRB(s._ox-H,s._oy-H,s._ox+H,s._oy+H),SP); c.restore(); c.drawPath(p,P("#FFFFFF",1,3.5/k)); al<1 and c.restore(); c.restore()
    def mesh(s,c,cx,cy,k,u1,u2,pit,al=1.):
        """outline → round disc of the same area → closed ball; every moment has the same area"""
        key,sh,l0,b0=s.C["roll"]; A=LD[key]["a"]; R=math.sqrt(A/4/PI); NR,NP=15,96
        if not hasattr(s,"_b"):
            F.shape("zaf",0,0,1,0,0); r=max(F.SH[sh],key=len); a=np.radians(np.array(r)); lo,la=a[:,0],a[:,1]; l0,b0=math.radians(l0),math.radians(b0); q=np.sqrt(2/(1+np.sin(b0)*np.sin(la)+math.cos(b0)*np.cos(la)*np.cos(lo-l0))); P_=np.stack([6371*q*np.cos(la)*np.sin(lo-l0),6371*q*(math.cos(b0)*np.sin(la)-math.sin(b0)*np.cos(la)*np.cos(lo-l0))],1); B=[]
            for f in np.arange(NP)/NP*2*PI: d=np.array([math.cos(f),math.sin(f)]); a_,e_=P_[:-1],P_[1:]-P_[:-1]; den=d[0]*e_[:,1]-d[1]*e_[:,0]; den=np.where(abs(den)<1e-9,1e-9,den); tt=(a_[:,0]*e_[:,1]-a_[:,1]*e_[:,0])/den; uu=(a_[:,0]*d[1]-a_[:,1]*d[0])/den; ok=(tt>0)&(uu>=0)&(uu<=1); B.append(tt[ok].max() if ok.any() else 1.)
            s._b=np.array(B)
        s.outline(); f=np.arange(NP+1)/NP*2*PI; B=np.concatenate([s._b,s._b[:1]]); q=(np.arange(NR+1)/NR)[:,None]; r=q*(B*(1-u1)+2*R*u1)[None]; x0,y0=q*B*np.cos(f),q*B*np.sin(f); kap=max(1e-5,u2/R); th=2*np.arcsin(np.clip(r*kap/2,0,1)); rr_=np.sin(th)/kap; X,Y,Z=rr_*np.cos(f),rr_*np.sin(f),-(1-np.cos(th))/kap+R*u2; n=np.stack([np.sin(th)*np.cos(f),np.sin(th)*np.sin(f),np.cos(th)],-1); cp,sp=math.cos(pit),math.sin(pit); rot=lambda x,y,z: (x,y*cp+z*sp,-y*sp+z*cp); X2,Y2,Z2=rot(X,Y,Z); N=np.stack(rot(n[...,0],n[...,1],n[...,2]),-1)
        H=s._HH; w=.58*n+.42*np.arcsin(np.clip(n,-1,1))*.63662; m=u2**2; U=(.5+(x0-s._ox)/H*.5)*(1-m)+(.5+.4925*w[...,0])*m; V=(.5-(y0+s._oy)/H*.5)*(1-m)+(.5-.4925*w[...,1])*m; K=np.array([-.50,.66,.60]); K/=np.linalg.norm(K); im=F.fl(key); i,j=np.meshgrid(np.arange(NR),np.arange(NP),indexing="ij"); I_=lambda a,b: (a*(NP+1)+b).ravel(); Q=np.concatenate([np.stack([I_(i,j),I_(i+1,j),I_(i+1,j+1)],1),np.stack([I_(i,j),I_(i+1,j+1),I_(i,j+1)],1)]); fx,fy,fz,Nz=X2.ravel(),Y2.ravel(),Z2.ravel(),N[...,2].ravel()
        def layer(sel,tex,dark,dy=0.):
            T=Q[sel]
            if not len(T): return
            T=T[np.argsort(fz[T].mean(1))]; ids=T.ravel(); nn=N.reshape(-1,3)[ids]*(1 if tex else -1); d=np.clip(nn@K,0,1); L=np.clip((.50+.62*d+.10*nn[:,1])*dark,0,1); pos=[skia.Point(float(a),float(b)) for a,b in zip(cx+fx[ids]*k,cy-fy[ids]*k+dy)]; col=[skia.Color(*([int(255*v)]*3 if tex else [int(150*v),int(104*v),int(70*v)]),int(255*al)) for v in L]; tx=[skia.Point(float(a)*im.width(),float(b)*im.height()) for a,b in zip(U.ravel()[ids],V.ravel()[ids])]; p=skia.Paint(AntiAlias=True)
            if tex: p.setShader(im.makeShader(CLAMP,CLAMP,SP)); c.drawVertices(skia.Vertices(skia.Vertices.kTriangles_VertexMode,pos,tx,col),p,skia.BlendMode.kModulate)
            else: c.drawVertices(skia.Vertices(skia.Vertices.kTriangles_VertexMode,pos,pos,col),p,skia.BlendMode.kDst)
        fr=Nz[Q].mean(1)>0; u2<.6 and layer(fr,True,.34,18*(1-u2/.6)*math.sin(max(.15,pit))); layer(~fr,False,1.); layer(fr,True,1.)
    def opening(s,c,t):
        h1,h2=s.AT["h1"],s.AT["h2"]; key=s.C["roll"][0]; R0=math.sqrt(LD[key]["a"]/4/PI); s.outline(); b=s._ob; long=s.C["roll"][1]=="chl"; k=1220/b.height() if long else 900/max(b.width(),b.height()*.9); R=R0*k; grow=1. if not long else 1.; cx,cy=540,(1090 if long else 1010); roll=s.T["ROLL"]; done=roll+(1.9 if long else 1.75); out=sm(t,s.T["ROW"]-.55,.5); q=Item(key,"flag",1.,"")
        if out>=1: return
        c.save(); c.translate(0,2100*out**2)
        if long:      # a strip: the ball rolls over it from the top to the bottom and picks it up
            u=sm(t,roll,1.9); yb=b.top()+b.height()*u; p=s.outline(); y0=cy-(b.top()+b.bottom())/2*k; c.save(); c.translate(540-(b.left()+b.right())/2*k,y0); c.scale(k,k)
            if u<1: c.save(); c.clipRect(skia.Rect.MakeLTRB(-9e3,yb,9e3,9e3),skia.ClipOp.kIntersect,False); c.drawPath(p,grad(0,b.top(),0,b.bottom(),(("#1B4FC0",1,0),("#1B4FC0",1,.3),("#FFFFFF",1,.3),("#FFFFFF",1,.62),("#D52B1E",1,.62),("#D52B1E",1,1)))); c.drawPath(p,P("#FFFFFF",1,2.5/k)); c.restore()
            c.restore(); Rb=R*math.sqrt(max(.0,u)); yy=y0+yb*k
            if u>0: z=sm(t,done,.5); Rb=lerp(Rb,250,z); yy=lerp(yy,cy,z); s.ball(c,q,540,yy,Rb,1.,(1-sm(t,done,.3))*u*14.,(0,0),1.,0. if t>done+.1 else 1.,1.1,.9*(0<t-done-.35<.6))
        else:
            lift=h1+.10; u1=sm(t,roll,.7); u2=sm(t,roll+.25,1.1); m=sm(t,lift,.7); pit=1.0*m*(1-sm(t,roll+1.1,.62)); kk=k*lerp(.97,1.04,m); cyy=cy-40*m+12*math.sin(t*2.2)*m; z=sm(t,done,.45); off=(-(b.left()+b.right())/2*kk*(1-u1),-(b.top()+b.bottom())/2*kk*(1-u1)*math.cos(pit))
            if t<done:
                m>0 and c.drawOval(skia.Rect.MakeXYWH(540-430,cyy+250,860,170),skia.Paint(Color4f=skia.Color4f(0,0,.05,.34*m*(1-u1)),AntiAlias=True,MaskFilter=blur(30)))
                if u1<.25: s.flat(c,cx+off[0],cyy+off[1],kk,pit)
                if u1>0: s.mesh(c,cx+off[0],cyy+off[1],kk,u1,u2,pit,min(1,u1/.25))
                if t>done-.16: F.flag(c,F.fl(key),cx,cyy,R0*kk,0,0,.2,.6,1.,(t-done+.16)/.16)
            else: Rb=lerp(R0*kk,270,z)*(1+.10*math.exp(-(t-done)*7)*math.cos((t-done)*26)); v=(t-done-.25)/HOP; y=70*4*v*(1-v) if 0<v<1 else 0; s.ball(c,q,cx,cyy-y,Rb,.6+.4*sm(t,done,.3),.05*math.sin(t*2),(0,0),1.,1. if t<done+.12 else 0.,1.1,.9*(0<t-done-.25<.6))
        a=pop(t,done+.3,.3)*(1-sm(t,h2+.6,.25)); F.bubble(c,s.C["say"],640,cy-290,74,1,a); c.restore()
        # all the others fly around it, and the moon that is looked for
        a=e(t,h2-.1,1.)*(1-out)
        if a>0:
            L=[q for q in s.I if q.kind=="flag" and q.k!=key]; n=len(L)
            for i,q in enumerate(sorted(L,key=lambda z:hash(z.k)%97)): g=i/n*2*PI+.5*t; r=lerp(1400,1,a); x,y=540+math.cos(g)*(440+r*(r>1)),1085+math.sin(g)*(610+r*(r>1)); s.ball(c,q,x,y,min(62.,1500/n+18),1.,.1*math.sin(t*2+i),(0,0),1.,1. if (t+i*.37)%3.3<.12 else 0.)
        mo=s.C["moon"]; tm=s.T["MOON"]
        if mo and t>tm-.1:
            g=pop(t,tm-.05,.35)*(1-out); c.save(); c.translate(540,1010); c.scale(g,g); c.drawCircle(0,0,330,skia.Paint(AntiAlias=True,Shader=rad(0,0,400,(("#05081C",.92,0),("#05081C",.85,.7),("#05081C",0,1))))); s.ball(c,s.N[mo[0]],0,-20,235,1.,.05*math.sin(t*2)); text(c,s.N[mo[0]].name,0,290,72,CY,1,800,out=8); text(c,s.N[mo[0]].sub,0,345,44,"#FFFFFF",1,700,out=6); text(c,"?",250,-170+10*math.sin(t*4),170,YEL,1,800,out=12); c.restore()
    def draw(s,c,t):
        r0=s.T["ROW"]; X,Y,px=s.cam(t); pan=(float(s.f(t))+2)*360+t*30; s.sky(c,t,pan); s.opening(c,t); t>r0-.62 and s.show(c,t); a=1-sm(t,s.AT["h2"]-.1,.3) if t<r0 else 0.
        h=pop(t,-.3,.25); ti=s.C["reg"]
        if t<r0-.3: o=1-sm(t,r0-.6,.3); text(c,"Every country in",540,210,70,"#FFFFFF",o,800,out=10); text(c,ti,540,318,fit(ti,118,800,960),YEL,o,800,out=14); text(c,"as a planet",540,398,70,"#FFFFFF",o,800,out=10)
        else: n=int(np.searchsorted(s.cnt,t,side="right")); N=len(s.cnt); o=sm(t,r0-.2,.3); rr(c,290,120,500,112,34,"#080D28",.72*o); text(c,ti,540,162,38,"#FFFFFF",o,700); text(c,f"{n} of {N}",540,214,46,YEL,o,800); rr(c,320,238,440,8,4,"#FFFFFF",.22*o); rr(c,320,238,440*n/N,8,4,YEL,o)
        ti=="Oceania" and s.sidebyside(c,t)
    def show(s,c,t):
        """the row and what is said in it"""
        if s.C["reg"]=="Oceania" and t>s.AT["e"]-.25: return
        V,px,act=s.row(c,t); P0={q.k:(x,y,R) for q,x,y,R in V}; mo=s.C["moon"]; A=s.AT
        if mo and "m" in A and mo[1] in P0 and mo[0] in P0:
            g=pop(t,A["m"]+.5,.35)*(1-sm(t,s.T["MEND"]-.1,.25))
            if g>0: (x0,y0,_),(x1,y1,_)=P0[mo[0]],P0[mo[1]]; c.save(); c.translate((x0+x1)/2,(y0+y1)/2); c.scale(g,g); F.tag(c,"=",0,42,110,YEL); c.restore()
        if "cap" in s.T:
            for a,b,x,col in s.T["cap"]:
                g=pop(t,a,.3)*(1-sm(t,b-.2,.2))
                if g>0: c.save(); c.translate(540,1560); c.scale(g,g); F.tag(c,x,0,0,min(64,fit(max(x.split("|"),key=len),64,800,900)),col); c.restore()
        if t>A["z"]:      # where the other ones are
            g=pop(t,A["z"]+1.0,.3); y=1530; c.save(); c.translate(540,y); c.scale(g,g); F.tag(c,"All 195: on my channel" if s.C["L"][4]=="z1" else "Who was next to you?",0,0,62,YEL); c.restore()
    def sidebyside(s,c,t):
        """Oceania: all the others next to each other, over Australia"""
        t0=s.AT["e"]-.62; a=sm(t,t0,.35)
        if a<=0: return
        c.saveLayerAlpha(None,int(255*a)); s.sky(c,t,(float(s.f(t))+2)*360+t*30); D=LD["au"]["d"]; k=860/D; R=430; y=1180+1400*(1-e(t,t0,.7)); I=s.I; q=Item("au","flag",D,"Australia"); no=t>s.AT["e"]; s.ball(c,q,540,y,R,1.,.03*math.sin(t*2),(-.1,.9),1.,1. if t%3.1<.11 else 0.,1.1,.8*(0<t-s.AT["e"]<.5)); x=110.; text(c,"Australia",540,y+R+80,70,"#FFFFFF",1,800,out=7); text(c,size(D),540,y+R+136,50,"#C9D6FF",1,700,out=5); yy=600
        for i,z in enumerate(I):
            r=z.d/2*k; u=pop(t,t0+.25+.06*i,.25); x0=x+r; x+=2*r; u>0 and s.ball(c,z,x0,yy-r,r*u,1.,.05*math.sin(t*2+i),(0,-.9),1.,1. if (t+i*.4)%3.3<.11 else 0.)
        w=sm(t,t0+1.,.4); w>0 and (F.arrow(c,110,yy+46,110+(x-110)*w,yy+46,YEL,8,1,True),F.arrow(c,110,yy+120,110+860*w,yy+120,CY,8,1,True)); text(c,size(sum(z.d for z in I)),x+34,yy+68,62,YEL,w,800,"l",out=7); g=pop(t,s.AT["e"],.3)*(1-sm(t,s.AT["z"]-.1,.2)); g>0 and (c.save(),c.translate(540,300),c.scale(g,g),F.tag(c,"No!",0,40,150,"#FF8A80"),c.restore()); c.restore()
        if t>s.AT["z"]: g=pop(t,s.AT["z"]+1.0,.3); c.save(); c.translate(540,300); c.scale(g,g); F.tag(c,"All 195: on my channel",0,0,62,YEL); c.restore()
    # ---- sound ----
    def sounds(s):
        E=[]; d0,d1=s.I[0].d,s.I[-1].d; note=lambda t,m: 440*2**((min([q+12*o for q in tune.CH[int(t/2.)%4][:5] for o in(-2,-1,0,1,2,3)],key=lambda z:abs(z-m))-69)/12)
        for q in s.order: u=math.log(q.d/d0)/max(1e-6,math.log(d1/d0)); m=90-40*u; E+=[(q.wake+.01,"mar",note(q.wake,m),.60,0.),(q.wake+HOP,"thud",150-70*u,.10+.14*u,0.)]+([(q.wake+.03,"bell",note(q.wake,m+12),.26,.2)] if q.kind=="moon" else [])
        r=s.T["ROLL"]; E+=[(r+.11*i,"mar",note(r,60+2.5*i),.36,0.) for i in range(12)]; h=s.AT["h2"]; E+=[(h+.03*i,"mar",note(h,70+(i*7)%20),.16,(i%7)/3.5-1) for i in range(30)]
        if s.C["moon"]: t=s.T["MOON"]; E+=[(t+.1*i,"bell",note(t,74+5*i),.30,0.) for i in range(3)]+[(s.T["THINK"]+.3*i,"tick",1500.,.5,0.) for i in range(3)]; t=s.AT["m"]+.5; E+=[(t+.1*i,"bell",note(t,76+4*i),.34,0.) for i in range(4)]
        t=s.T["KEYS"][-1][0]; E+=[(t+.05,"thud",46.,1.,0.)]+[(t+.3+.1*i,"bell",note(t,72+4*i),.30,0.) for i in range(4)]; return E
    def track(s,out): s.UI=[(.05,"whoosh"),(s.T["ROLL"]-.1,"whoosh"),(s.AT["h2"]-.15,"whoosh"),(s.T["ROW"]-.55,"whoosh"),(s.T["ROLL"]+1.95,"pop")]; return super().track(out)
    def bed(s,n):
        r0=s.T["ROW"]; t1=s.T["KEYS"][-1][0]; b=lambda *v: [(a+.01,q) for a,q in v]; th=s.T["THINK"]; k=[(0,.5),(s.AT["h2"],.7),(th-.05,.0),(r0,.85),(t1-.35,0.),(t1,1.)]
        if "m" in s.AT: k+=[(s.AT["m"]-.02,.35),(s.T["MEND"],.9)]
        k=sorted(k); st=[p for i,(a,q) in enumerate(k) for p in ([(a-.001,k[i-1][1])] if i else [])+[(a,q)]]; L=dict(pluck=b((0,.9),(r0,1.)),bass=b((0,.6),(r0,.9)),pad=b((0,.5),(t1,.9)),kick=st,hat=[(a,q*.14) for a,q in st],fast=[(a,.35 if q>.8 else 0.) for a,q in st],rise=[(th-.4,r0,.5)]); x=tune.tune(s.total,2.,L,[(r0,.6),(t1,1.1)],key=lambda t:{"Europe":0,"Asia":3,"Africa":5,"North America":2,"South America":-2,"Oceania":4}[s.C["reg"]])[:n]; x=np.pad(x,((0,n-len(x)),(0,0))); g=.050/max(1e-6,float(np.sqrt((x**2).mean()))); return np.tanh(x*g*2.6)/2.6
    # ---- tall pictures ----
    def chunk(s,i,a,b,out):
        w,h=1440,2560; f=f"{out}/c{i:03}.mp4"; p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgra","-s",f"{w}x{h}","-r",str(s.FP),"-i","-","-c:v","libx264","-preset","veryfast","-crf","17","-threads","1","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-vf","scale=out_color_matrix=bt709",f+".part.mp4"],stdin=subprocess.PIPE); q=surf(w,h); c=q.getCanvas(); c.scale(4/3,4/3)
        for n in range(a,b): c.clear(skia.ColorBLACK); s.frame(c,n/s.FP); p.stdin.write(q.makeImageSnapshot().tobytes())
        p.stdin.close(); assert p.wait()==0; os.replace(f+".part.mp4",f)
    def look(s,T,cols=6,tile=360,name="look"):
        h=tile*16//9; R=-(-len(T)//cols); o=surf(cols*tile,R*h); q=surf(tile,h); c=q.getCanvas(); G=o.getCanvas(); os.makedirs(s.out,exist_ok=True)
        for i,t in enumerate(T): c.save(); c.scale(tile/1080,tile/1080); c.clear(skia.ColorBLACK); s.frame(c,t); text(c,f"{t:.1f}",1060,1900,34,"#FF66FF",1,700,"r"); c.restore(); G.drawImage(q.makeImageSnapshot(),i%cols*tile,i//cols*h)
        o.makeImageSnapshot().save(f"{s.out}/{name}.png",skia.kPNG); print(f"{s.out}/{name}.png")
def cut(name,tempo=None):
    """recordings → audio/, the running clock → times.json"""
    import words; C=CONF[name]; tempo=tempo or (1.25 if len(REG[C["reg"]])>40 else 1.12); d=MH+"/../"+name; os.makedirs(d+"/audio",exist_ok=True); SC={k:t for k,t in json.load(open(OUT+"../rec/script.json"))}; T4=json.load(open(X4+"times.json")); N4={c for _,cs in words.GROUPS for c in cs}; dur=lambda f: float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
    def take(src,k,tx,sp=1.): subprocess.check_call(["ffmpeg","-v","error","-y","-i",src]+(["-af",f"atempo={sp}"] if sp!=1 else [])+["-b:a","192k",f"{d}/audio/{k}.mp3"]); D[k]=round(dur(f"{d}/audio/{k}.mp3"),3); S_.append([k,tx]); j=json.load(open(src[:-3]+"json")); json.dump({a:(v if a=="characters" else [round(z/sp,3) for z in v]) for a,v in j.items()},open(f"{d}/audio/{k}.json","w"))
    D={}; S_=[]; AT={}; KEYS=[]; g=lambda t,q=.25: math.ceil(t/q-1e-6)*q; L=C["L"]; cs=[c for c in REG[C["reg"]] if not(C["reg"]=="Oceania" and c=="au")]; X=dict(ROLL=0.,cap=[])
    def line(k,src,t): take(OUT+src+".mp3",k,SC[src]); AT[k]=round(t,3); return t+D[k]
    def word(k,src,w):      # when a word of a line is said
        j=json.load(open(OUT+src+".json")); x="".join(j["characters"]); return AT[k]+j["character_start_times_seconds"][x.index(w)]
    t=line("h1",L[0],.20); X["ROLL"]=round(word("h1",L[0],"Roll it" if name=="s135" else "Roll")+(.0 if name=="s135" else .55),3); t=line("h2",L[1],max(g(t+.30,.5),g(X["ROLL"]+2.5,.5))); m=C["moon"]; mk=F.MOON[m[0]][1] if m else None; X["MOON"]=round(word("h2",L[1],mk)-.25,3) if m else 1e9; X["THINK"]=round(t+.05,3); t=g(t+(1.0 if m else .55),.5); X["ROW"]=t
    for i,c in enumerate(cs):
        if m and c==m[1]: e_=line("m",L[2],t); KEYS.append((t,c)); t=g(e_+.35); X["MEND"]=t
        elif i==len(cs)-1:
            if name=="s134": e_=line("e","na3",t); KEYS.append((t,"us")); t=g(e_+.35); e_=line("e2",L[3],t); KEYS.append((word("e2",L[3],"Canada")-.05,"ca")); X["cap"].append((word("e2",L[3],"By"),e_+.6,"only 14 km apart",YEL))
            elif name=="s136": take(X4+"audio/"+c+".mp3",c,said(c)+".",tempo); AT[c]=t; KEYS.append((t,c)); t=g(t+D[c]+.05); e_=line("e",L[3],t+2.0)
            else: e_=line("e",L[3],t); KEYS.append((word("e",L[3],"Algeria")-.05 if name=="s133" else word("e",L[3],"Brazil")-.05 if name=="s135" else t,c))
            t=g(e_+.45)
        elif name=="s134" and c=="us": continue
        else:
            f=X4+"audio/"+c+".mp3" if c in N4 else OUT+c+".mp3"; take(f,c,said(c)+".",tempo); AT[c]=t; KEYS.append((t,c)); t=max(g(t+.5),g(t+D[c]+.04))
    e_=line("z",L[4],t); X.update(AT=AT,DUR=D,KEYS=KEYS,END=round(g(e_+.5)*60)/60); json.dump(X,open(d+"/times.json","w"),indent=0); json.dump(S_,open(d+"/script.json","w"),indent=0,ensure_ascii=False); print(name,C["reg"],len(cs),"names, end",X["END"],"row from",X["ROW"])
META=dict(
 s131=("Every country in EUROPE as a planet 🪐 Where is yours? #geography #planets #europe","45 countries, each one rolled up into a planet with exactly the same area. One of them is a twin of Mimas, a moon of Saturn.",("de","es","ru"),"Russia lies on two continents. I counted it here, because its capital is in Europe. Not on the list of the United Nations, same math: Kosovo 59 km. Just for fun: England 204 km, Scotland 157 km, Wales 81 km.",["europe","countries of europe","europe map"],"#geography #europe #planets"),
 s132=("Every country in ASIA as a planet 🪐 Where is yours? #geography #planets #asia","47 countries, each one rolled up into a planet with exactly the same area. One of them is a twin of Janus, a moon of Saturn.",("th","kr","cn"),"Türkiye, Georgia, Azerbaijan, Armenia and Kazakhstan are in this video, Russia and Cyprus are in the one about Europe. Not on the list of the United Nations, same math: Taiwan 107 km.",["asia","countries of asia","asia map"],"#geography #asia #planets"),
 s133=("Every country in AFRICA as a planet 🪐 Where is yours? #geography #planets #africa","54 countries, each one rolled up into a planet with exactly the same area. One of them is a twin of Enceladus, the moon of Saturn that sprays water into space.",("ng","mz","dz"),"Not on the list of the United Nations, same math: Western Sahara 291 km.",["africa","countries of africa","africa map"],"#geography #africa #planets"),
 s134=("Every country in NORTH AMERICA as a planet 🪐 Guess the biggest! #geography #planets #usa","23 countries, each one rolled up into a planet with exactly the same area. Guess first: which one is the biggest?",("mx","us","ca"),"All areas are with lakes. Without its lakes, Canada would be smaller than the United States. Just for fun: Greenland 830 km, Texas 471 km, California 367 km, Puerto Rico 53 km.",["north america","countries of north america","usa vs canada"],"#geography #usa #canada #planets"),
 s135=("Every country in SOUTH AMERICA as a planet 🪐 Where is yours? #geography #planets","12 countries, each one rolled up into a planet with exactly the same area. One of them is a twin of Ceres, the biggest thing in the asteroid belt.",("cl","ar","br"),"French Guiana belongs to France. As a planet it would be 163 km wide.",["south america","countries of south america","sudamerica"],"#geography #southamerica #planets"),
 s136=("Every country in OCEANIA as a planet 🪐 Can they beat Australia? #geography #planets","All the countries of Oceania, each one rolled up into a planet with exactly the same area. Then 13 of them stand side by side, next to Australia.",("nz","pg","au"),"",["oceania","countries of oceania","australia","new zealand"],"#geography #australia #planets"))
def meta(name):
    C=CONF[name]; ti,a,ex,note,tg,ht=META[name]; cs=REG[C["reg"]]; nm=lambda c: LD[c]["l"].replace("|"," "); W=max(len(nm(c)) for c in ex); code="from math import pi, sqrt\n"+"for land, name in ("+", ".join(f'({LD[c]["a"]:_.0f}, "{nm(c)}")' for c in ex)+"):\n    print(name, round(sqrt(land / pi)), \"km wide\")"; o=subprocess.check_output([sys.executable,"-c",code],text=True).strip().split("\n")
    for l,c in zip(o,ex): assert l==f"{nm(c)} {round(LD[c]['d'])} km wide",(l,c)
    moon=F.MOON[C["moon"][0]] if C["moon"] else None; L=sorted([(LD[c]["d"],nm(c)) for c in cs]+([(moon[0],f"{moon[1]} ({moon[2]})")] if moon else [])); lst=", ".join(f"{n} {size(d)}" for d,n in L)
    d=f"{a}\n\nHow wide are they? {lst}.\n\nCheck it yourself (Python):\n\n{code}\n\nA ball that is d kilometers wide has a surface of pi x d x d. So four times as much land makes a planet that is twice as wide.\n"+(f"\n{note}\n" if note else "")+f"\nAreas: World Bank and the open data set world-countries, with lakes, without territories overseas. Some borders are disputed, and every source has slightly different numbers.\n\nAll 195 countries in one film: on my channel, Gut vs Math.\n\nAnimation generated with code. Narration is an AI voice.\n\n{ht} #shorts"
    assert len(ti)<=100 and len(d.encode())<5000 and "<" not in d and ">" not in d,(len(ti),len(d.encode())); json.dump(dict(title=ti,description=d,tags=["geography","countries as planets","country size comparison","flags","planets","size comparison","every country","3d animation","math","shorts"]+tg,chapters={}),open(f"{MH}/../{name}/meta.json","w"),ensure_ascii=False,indent=1); print(name,len(ti),len(d.encode()))
if __name__=="__main__":
    n=sys.argv.pop(1)
    if sys.argv[1]=="meta": meta(n); sys.exit()
    if sys.argv[1]=="cut": cut(n)
    else: March(n).cli()
