"""x17, pictures 2: the question with the four colors, rule 4 (chocolate in the Mississippi), rule 5 (one tower), rule 6 (the first thirteen)"""
from scenes17a import *
RIV=np.array(O17["river"]); _s=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(RIV,axis=0).T))]); _s/=_s[-1]
def rivat(p): return float(np.interp(p,_s,RIV[:,0])),float(np.interp(p,_s,RIV[:,1]))
def rivpath(p0,p1,wob=0.,seed=2):
    z=skia.Path(); n=max(2,int((p1-p0)*260)); rg=np.random.default_rng(seed); o=rg.uniform(0,6.28,4)
    for i in range(n+1): p=p0+(p1-p0)*i/n; x,y=rivat(p); w=wob*(math.sin(p*61+o[0])+.7*math.sin(p*143+o[1])); (z.lineTo if i else z.moveTo)(x+w,y+wob*.6*math.sin(p*97+o[2]))
    return z
def choc(c,p,k=1.):
    """the river of chocolate down to the share p of its length (map units)"""
    if p<=0: return
    N=26; W_=lambda u: k*(.9+5.2*u**.7)
    for col,f,dx in((P("#2A1006",.45),1.30,1.),(None,1.,0.)):
        for i in range(N):
            a,b=i/N,min(p,(i+1)/N+.004)
            if b<=a: break
            z=rivpath(a,b); c.save(); c.translate(dx,dx); q=P("#2A1006",.45,W_(a)*f) if col else P(CHOC,1,W_(a)); c.drawPath(z,q); c.restore()
    for i in range(N):
        a,b=i/N,min(p,(i+1)/N+.004)
        if b<=a: break
        c.save(); c.translate(-W_(a)*.20,-W_(a)*.18); c.drawPath(rivpath(a,b),P("#A8683A",.9,W_(a)*.16)); c.restore()
    if p<1: x,y=rivat(p); r=W_(p)*.62; c.drawCircle(x,y,r,P(CHOC)); c.drawCircle(x-r*.3,y-r*.3,r*.25,P("#D79A6A",.9))
def splash(c,q,u):
    """chocolate on the cookie q, as far as it lies near the river; u 0…1"""
    if u<=0: return
    c.save(); c.clipPath(pa(q),skia.ClipOp.kIntersect,True); rg=np.random.default_rng(sum(map(ord,q)))
    for col,w,dx in((P("#2A1006",.55),1.06,1.2),(None,1.,0.)): c.save(); c.translate(dx,dx); c.drawPath(rivpath(0,1,5.,9),P("#2A1006",.5,46*u*w) if col else P(CHOC,1,46*u)); c.restore()
    for i in range(7): x,y=rivat(rg.uniform(.02,.98)); X,Y=x+rg.uniform(-38,38),y+rg.uniform(-26,26); c.drawCircle(X,Y,rg.uniform(2,6)*u,P(CHOC))
    c.save(); c.translate(-7,-5); c.drawPath(rivpath(0,1,5.,9),P("#A8683A",.75,2.2*u)); c.restore(); c.restore()
def chocsprite(q):
    """a cookie of rule 4 with its chocolate, as a picture"""
    if (q,"choc") not in MAP_CK:
        im=ck(q); g=surf(im.width(),im.height()); h=g.getCanvas(); h.clear(0); h.drawImage(im,0,0); x0,y0,x1,y1=PL[q]["box"]; h.scale(im.width()/(x1-x0),im.height()/(y1-y0)); h.translate(-x0,-y0); h.clipPath(pa(q),skia.ClipOp.kIntersect,True); splash(h,q,1.); m=surf(im.width(),im.height()); n=m.getCanvas(); n.clear(0); n.drawImage(im,0,0); n.drawImage(g.makeImageSnapshot(),0,0,skia.SamplingOptions(),skia.Paint(BlendMode=skia.BlendMode.kSrcATop)); MAP_CK[q,"choc"]=m.makeImageSnapshot().withDefaultMipmaps()
    return MAP_CK[q,"choc"]
import map17 as _M; MAP_CK=_M._CK
def jug(c,x,y,h,rot,a=1.):
    """a jug, its lip at x,y"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(h,h); z=skia.Path().moveTo(0,0).lineTo(.16,.10).lineTo(.66,.06).quadTo(.80,.40,.76,.84).quadTo(.46,.96,.14,.84).quadTo(.06,.5,.14,.20).close(); c.drawPath(skia.Path().moveTo(.70,.20).cubicTo(1.05,.16,1.05,.70,.76,.68),P("#E9E2D2",a,.07)); c.drawPath(z,grad(.1,0,.8,0,(("#FFFFFF",a,0),("#E6DFD0",a,.6),("#BEB5A2",a,1)))); c.drawPath(z,P("#8A7F6C",.8*a,.018)); c.drawOval(skia.Rect.MakeXYWH(.10,.03,.56,.11),P(CHOC,a)); c.drawRoundRect(skia.Rect.MakeXYWH(.24,.40,.36,.24),.05,.05,P("#E8414F",a)); star(c,.42,.52,.09,"#FFFFFF",a); c.restore()
def grad(x0,y0,x1,y1,st_): return skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(x0,y0),(x1,y1)],[C4(k,a) for k,a,_ in st_],[p for _,_,p in st_]))
def burj(c,x,y,h,a=1.):
    """the Burj Khalifa, foot at x,y"""
    c.save(); c.translate(x,y); c.scale(h,h)
    for i,(w,t0,t1) in enumerate(((.155,0,.13),(.125,0,.25),(.105,0,.36),(.085,0,.47),(.066,0,.57),(.050,0,.66),(.034,0,.74),(.020,0,.82),(.010,0,.92),(.0045,0,1.))): z=skia.Path().moveTo(-w*(.98 if i%2 else .84),0).lineTo(-w*(.90 if i%2 else .76),-t1).lineTo(w*(.76 if i%2 else .90),-t1).lineTo(w*(.84 if i%2 else .98),0).close(); c.drawPath(z,grad(-w,0,w,0,(("#F2F7FF",a,0),("#A9B9DA",a,.45),("#5C6E9C",a,1)))); c.drawPath(z,P("#3A4A78",.55*a,.0022))
    for i in range(23): Y=-.03-.028*i; w=.145*(1-i/25)**1.1; c.drawLine(-w,Y,w,Y,P("#2B3A66",.30*a,.0025))
    c.restore()
def apple(c,x,y,r,a=1.):
    c.save(); c.translate(x,y); c.scale(r,r); z=skia.Path().moveTo(0,-.62).cubicTo(.50,-1.05,1.15,-.55,.95,.15).cubicTo(.80,.75,.45,1.05,.0,.88).cubicTo(-.45,1.05,-.80,.75,-.95,.15).cubicTo(-1.15,-.55,-.50,-1.05,0,-.62).close(); c.drawPath(z,skia.Paint(AntiAlias=True,Shader=rad(-.3,-.35,1.7,(("#FF8A7A",a,0),("#E8303F",a,.4),("#9E1226",a,1))))); c.drawPath(skia.Path().moveTo(0,-.6).quadTo(.02,-1.0,.20,-1.18),P("#5A3415",a,.13)); c.drawPath(skia.Path().moveTo(.10,-.95).quadTo(.55,-1.45,.95,-1.05).quadTo(.55,-.75,.10,-.95).close(),P("#4CC35A",a)); c.drawOval(skia.Rect.MakeXYWH(-.66,-.50,.34,.42),P("#FFFFFF",.55*a)); c.restore()
def pie(c,x,y,r,a=1.):
    """a slice of apple pie"""
    c.save(); c.translate(x,y); c.scale(r,r); c.drawPath(skia.Path().moveTo(-1.,.10).lineTo(.95,-.42).lineTo(.95,.20).lineTo(-1.,.62).close(),P("#F0B24A",a)); [c.drawOval(skia.Rect.MakeXYWH(-.8+.33*i,.22-.085*i,.30,.20),P("#FFE29A",a)) for i in range(5)]; c.drawPath(skia.Path().moveTo(-1.,.10).lineTo(.55,-.95).quadTo(.95,-.80,.95,-.42).close(),P("#D98B3A",a)); [c.drawLine(-.62+.36*i,-.02-.10*i,.05+.26*i,-.48-.03*i,P("#F7C983",a,.10)) for i in range(3)]; [c.drawLine(-.30+.30*i,-.34-.20*i+.06,-.05+.33*i,-.08-.10*i,P("#F7C983",a,.09)) for i in range(3)]; c.drawPath(skia.Path().moveTo(-1.,.62).lineTo(.95,.20).lineTo(.95,.32).lineTo(-1.,.74).close(),P("#B86A26",a)); c.restore()
def wig(c,x,y,R,a=1.):
    """a powdered wig and a hat with three corners"""
    for sg in(-1,1):
        for i in range(4): c.drawOval(skia.Rect.MakeXYWH(x+sg*(1.02+.05*i)*R-.27*R,y-.58*R+.36*R*i,.54*R,.36*R),P("#B9BECC",a)); c.drawOval(skia.Rect.MakeXYWH(x+sg*(1.02+.05*i)*R-.24*R,y-.58*R+.36*R*i,.46*R,.29*R),P("#FFFFFF",a))
    z=skia.Path().moveTo(x-1.05*R,y-.50*R).cubicTo(x-.95*R,y-1.25*R,x+.95*R,y-1.25*R,x+1.05*R,y-.50*R).cubicTo(x+.5*R,y-.86*R,x-.5*R,y-.86*R,x-1.05*R,y-.50*R).close(); c.drawPath(z,P("#FFFFFF",a)); h=skia.Path().moveTo(x-1.55*R,y-.98*R).quadTo(x-.9*R,y-1.02*R,x-.62*R,y-1.52*R).quadTo(x,y-1.90*R,x+.62*R,y-1.52*R).quadTo(x+.9*R,y-1.02*R,x+1.55*R,y-.98*R).quadTo(x,y-.60*R,x-1.55*R,y-.98*R).close(); c.drawPath(h,P("#1B1526",a)); c.drawPath(h,P(GOLD,a,.055*R)); c.drawPath(skia.Path().moveTo(x-1.5*R,y-.98*R).quadTo(x,y-.68*R,x+1.5*R,y-.98*R),P(GOLD,a,.05*R)); star(c,x,y-1.18*R,.15*R,"#FFFFFF",a)
def doodle(seed=12,n=120):
    """a map that nobody has ever seen, and four colors for it"""
    from scipy.spatial import Voronoi; import random; rg=np.random.default_rng(seed); w,h=1290.,560.; p=np.column_stack([rg.uniform(0,w,n),rg.uniform(0,h,n)])
    for _ in range(2):
        q=np.concatenate([p,p*[-1,1],[2*w,0]-p*[1,-1],p*[1,-1],[0,2*h]+p*[1,-1]]); V=Voronoi(q); R=[V.vertices[V.regions[V.point_region[i]]] for i in range(n)]; p=p*.45+.55*np.array([r.mean(0) for r in R])
    q=np.concatenate([p,p*[-1,1],[2*w,0]-p*[1,-1],p*[1,-1],[0,2*h]+p*[1,-1]]); V=Voronoi(q); R=[V.vertices[V.regions[V.point_region[i]]] for i in range(n)]; X=[set() for _ in range(n)]; [ (X[a].add(b),X[b].add(a)) for a,b in V.ridge_points if a<n and b<n]
    for sd in range(9000):
        g=random.Random(sd); col={}
        while len(col)<n:
            i=max((i for i in range(n) if i not in col),key=lambda i:(len({col[k] for k in X[i] if k in col}),len(X[i]),g.random())); f=[k for k in range(4) if all(col.get(j)!=k for j in X[i])]
            if not f: break
            col[i]=g.choice(f)
        if len(col)==n: break
    assert len(col)==n and all(col[a]!=col[b] for a in range(n) for b in X[a]); Z=[]
    for r in R:
        m=r.mean(0); o=sorted(r.tolist(),key=lambda v:math.atan2(v[1]-m[1],v[0]-m[0])); z=skia.Path().addPoly([skia.Point(*[float(a) for a in v]) for v in o],True); Z.append(z)
    return Z,col,p
class SceneB(SceneA):
    def setup(s): super().setup(); s.doo=doodle(); [chocsprite(q) for q in RU.SETS["river"]]
    def cams2(s):
        a=AT["e2"]; top=W("e2","At the top",-.45); dn=W("e2","Then it",-.15); en=E_("e2","sea",.05); x,y=rivat(.012); K=[(top,(x+14,y+4,6.2,0.,752.,620.),.9)]
        K+=[(dn,(rivat(.20)[0]-10,rivat(.20)[1]+10,2.6,0.,752.,600.),.9),(dn+.9,(rivat(.60)[0]-40,rivat(.60)[1]-10,2.2,0.,752.,600.),.8),(dn+1.7,(rivat(.95)[0]-60,rivat(.95)[1]-60,2.2,0.,752.,640.),.75),(AT["e3"]-.05,TOPV,.6)]; s.CAM=sorted(s.CAM+K,key=lambda k:k[0])
    def fly(s,c,q,u,p0,p1,R,big=False,k1=.16): super().fly(c,q,u,p0,p1,R,"choc" if q in OUT[3] else big,k1)
    # --- four colors -----------------------------------------------------------------------------------------------------------
    def dots4(s,c,t,j,f):
        n=(4,7,12)[j]
        for i in range(n): w=-PI/2+2*PI*i/n; r=58 if n<9 else 72; x,y=(r*math.cos(w),r*math.sin(w)); c.drawCircle(x,y-4,(26,21,17)[j],P((K4+["#B06CFF","#FF8A3C","#7FE3FF","#39D98A","#FFFFFF","#C9884A","#E8414F","#8492B4"])[i],f)); c.drawCircle(x-5,y-10,5,P("#FFFFFF",.7*f))
    def quiz4(s,c,t,a,b): s.quiz(c,t,a,b,"d1",[("HOW MANY COLORS DO YOU","How many"),("NEED FOR THIS MAP?","for that")],("4","7","12"),("A: four","B: seven","Or C"),0,"colors","d2",s.dots4,(70,130,1310,920))
    def do_quiz1(s,c,t,a,b):
        m=W("d1","How many",-.12); L=s.places("pairs4",lambda: [("UT","CO"),("TX","LA"),("GA","FL"),("NY","PA"),("CA","NV"),("MO","IL"),("OR","WA"),("VA","NC")])
        def ov(c):
            for i,(p,q) in enumerate(L):
                k=pop(t,W("d1","two neighbors",-.05)+.16*i,.2,.3)*(t<m)
                if k>0: x0,y0=pole(p); x1,y1=pole(q); c.drawLine(x0,y0,x1,y1,P("#1A1030",.6,7)); c.drawLine(x0,y0,x1,y1,P("#FFFFFF",1,4)); [(c.drawCircle(X,Y,10*k,P("#FFFFFF")),c.drawCircle(X,Y,7.4*k,P(K4[G17[w]["col"]]))) for w,X,Y in((p,x0,y0),(q,x1,y1))]
        s.stage(c,t,over=ov); k=pop(t,AT["d1"]-.05,.24,.25)*min(1.,max(0.,(m-t)/.12)); k>0 and labf(c,"QUIZ TIME!",752,76,84,GOLD,k); k=pop(t,W("d1","two neighbors",-.05),.2,.25)*min(1.,max(0.,(m-t)/.12)); k>0 and labf(c,"NEIGHBORS NEVER HAVE THE SAME COLOR",752,1000,56,"#FFFFFF",k)
        if t>=m: s.quiz4(c,t,m,b)
    def pieces(s):
        """when Bob eats which piece of the map that nobody has ever seen"""
        if "pcs" not in s.lay: p=s.doo[2]; o=np.argsort(-p[:,0]+np.random.default_rng(3).uniform(-260,260,len(p))); q=np.empty(len(p)); q[o]=np.arange(len(p)); s.lay["pcs"]=AT["d3"]+.50+2.55*q/len(p)
        return s.lay["pcs"]
    def gulp(s,t):
        g=super().gulp(t); a,b=AT["d3"]+.45,AT["d3"]+3.5; return max(g,1.05*ease((t-a)/.25)*(1-ease((t-b)/.12))*(.82+.18*abs(math.sin(t*15)))) if a<t<b+.12 else g
    def do_four(s,c,t,a,b):
        m=W("d2","And that",-.10); s.stage(c,t,bk=dict(look=(-.9,.2),brow=.9) if t>=AT["d3"]-.1 else {},gk_=dict(shock=.8) if t>=AT["d3"]+.8 else {})
        if t<m: s.quiz4(c,t,a-60,b+9); return
        s.board(c,min(1.,(t-m)/.15)); Z,col,p=s.doo; c.save(); c.translate(107,296); g=t-m-.10
        fl=[]
        for i,z in enumerate(Z):
            d=math.hypot(p[i][0]-645,p[i][1]-280)/640; k=ease((g-1.25*d)/.20); u=(t-s.pieces()[i])/.50
            if u>0: u<1 and fl.append((u,i,z)); continue
            c.drawPath(z,P("#D9D2C2")); k>0 and c.drawPath(z,P(mixk("#D9D2C2",K4[col[i]],k))); c.drawPath(z,P(CREAM,1,7))
        c.restore(); mx,my=s.mouth(t)
        for u,i,z in fl: e=u**1.5; x0,y0=107+p[i][0],296+p[i][1]; X,Y=x0+(mx-x0)*e,y0+(my-y0)*e-70*math.sin(u*PI); c.save(); c.translate(X,Y); c.rotate((i%7-3)*40*u); c.scale(1-.72*u,1-.72*u); c.translate(-p[i][0],-p[i][1]); c.drawPath(z,P(K4[col[i]])); c.drawPath(z,P("#FFFFFF",.9,4)); c.restore()
        if t>=AT["d3"]: s.head(c,t,0,1e9); return
        k=pop(t,m+.1,.22,.25); y=W("d2","It took",-.05); labf(c,"4 COLORS ARE ENOUGH FOR EVERY FLAT MAP" if t<y else "ASKED IN 1852, PROVED IN 1976",752,238,58 if t<y else 64,"#FFFFFF" if t<y else GOLD,k if t<y else pop(t,y,.22,.25)); text(c,"(if every country is in one piece)",752,896,30,"#5A5244",min(1.,(t-m)/.3),800); k=pop(t,W("d2","one hundred",-.05),.25,.35); k>0 and labf(c,"124 YEARS!",752,580,170,"#FFFFFF",k)
    # --- rule 4: chocolate in the Mississippi --------------------------------------------------------------------------------------
    def do_r4(s,c,t,a,b): s.call(c,t,a,b,4)
    def rivp(s,t):
        a=W("e2","into",-.1); dn=W("e2","Then it",.05); en=E_("e2","sea",.02)
        if t<a: return 0.
        if t<dn: return .05*ease((t-a)/2.2)
        return .05+.95*ease((t-dn)/(en-dn))
    def do_river(s,c,t,a,b):
        p=s.rivp(t); u=ease((t-AT["e3"]-.1)/.9); v=s.cam(t); hide=()
        def ov(c):
            [splash(c,q,u*(1+.25*math.sin(u*PI))) for q in RU.SETS["river"] if q!="IA"]; choc(c,p,1+.5*u*0); w0,w1=W("e2","so small",-.35),W("e2","Then it",.1)
            if w0<t<w1:
                for i in range(3):
                    q=(t-w0-.45*i)/1.5
                    if 0<q<1: X=500+32*q; c.save(); folk(c,X,121.5+4.2*i-3.*math.sin(q*PI),13.5,i,t*1.6); c.restore()
        s.stage(c,t,4,a+.1,over=ov,tags=v[2]<1.6,bk=dict(brow=.8,look=(-.9,-.1)))
        a1=W("e2","pours",-.25); a2=W("e2","Then it",.15)
        if a1<=t<a2:
            x,y,z=see(v,*rivat(.0)); k=pop(t,a1,.25,.1)*min(1.,(a2-t)/.2); f=min(1.,max(0.,(t-W("e2","into",-.45))/.25)); h=150+20*min(1.,z/6); jx,jy=x+26,y-150; c.save(); c.translate(jx,jy); c.scale(k,k); f>0 and c.drawPath(skia.Path().moveTo(0,4).quadTo(-24,10,-26,30+120*f),P(CHOC,1,13)); f>0 and c.drawPath(skia.Path().moveTo(-2,4).quadTo(-28,12,-29,26+120*f),P("#A8683A",1,3)); jug(c,0,0,h,-38+4*math.sin(t*5)); c.restore()
        k=pop(t,W("e2","Minnesota",-.05),.2,.3)*min(1.,max(0.,(W("e2","Then it",-.1)-t)/.12)); k>0 and labf(c,"THE MISSISSIPPI, AT ITS START",752,960,64,"#FFFFFF",k)
        k=pop(t,W("e3","Ten",-.05),.2,.3)*(t<AT["e3b"]); k>0 and labf(c,"10 STATES TOUCH THE MISSISSIPPI",752,1002,54,"#FFFFFF",k); i=W("e3","Iowa",-.05)
        if t>=i: x,y,_=see(v,*pole("IA")); k=pop(t,i,.2,.35); cross(c,x,y,34*k,1.,11.); labf(c,"IOWA",x,y-58,34,"#FFFFFF",k)
    def choccookies(s,c,t,v,L):
        for q in s.order:
            if q in OUT[3] and t<DEP[q][0]: MAP_CK[q,"keep"]=1; s.cookie(c,q,v,L.get(q,0.),None,0.,big="choc")
    def do_eat4(s,c,t,a,b):
        v=s.cam(t); e=AT["e4"]-.1; L={q:(8+3*math.sin(t*9+i)) for i,q in enumerate(OUT[3])}
        def ov(c):
            choc(c,1.)
            if t>=e:
                for q,w,col in(("MO","Missouri",GOLD),("TN","Tennessee","#FF6FA8")):
                    u=min(1.,max(0.,(t-W("e4",w,-.05))/.5)); x0,y0=pole(q)
                    for i,n in enumerate(G17[q]["nb"]): k=ease(u*2-i/8); x1,y1=pole(n); k>0 and (c.drawLine(x0,y0,x0+(x1-x0)*k,y0+(y1-y0)*k,P("#1A1030",.6,8)),c.drawLine(x0,y0,x0+(x1-x0)*k,y0+(y1-y0)*k,P(col,1,5.2)),k>.9 and c.drawCircle(x1,y1,7,P(col)))
                    u>0 and (c.drawCircle(x0,y0,13,P("#1A1030")),c.drawCircle(x0,y0,11.4,P(col)),text(c,q,x0,y0+4.4,12.5,INK,1,900))
        hide=[q for q in OUT[3] if t<DEP[q][0]]; s.stage(c,t,4,a-9,menu=4,hide=hide,over=ov if t>=e else None,under=None if t>=e else (lambda c: choc(c,1.)),gk_=dict(mood=-.3) if t>=AT["e5"]-.1 else {}); s.choccookies(c,t,v,L); hide and s.flying(c,t,v); k=pop(t,W("e4","eight",-.05),.22,.3); k>0 and labf(c,"8 NEIGHBORS EACH",752,226,62,"#FFFFFF",k)
    # --- rule 5: one tower -----------------------------------------------------------------------------------------------------------
    def do_r5(s,c,t,a,b): s.call(c,t,a,b,5)
    def do_tower(s,c,t,a,b):
        s.stage(c,t,5,a+.1,only=[],tags=False,ghosts=False,gk_=dict(arms=1.,mood=1.) if AT["f3"]-.1<=t<AT["f4"] else dict(shock=.9,mood=-.5) if t>=W("f4","three",-.1) and t<AT["f6"] else {}); s.board(c); GY,F=958.,640./2717; c.drawRect(skia.Rect.MakeLTRB(44,GY,1460,GY+4),P("#8A7F6C")); g=ease((t-AT["f2"]+.1)/.8); hi=R17["high"]; L=sorted(RU.SETS["tower"],key=lambda q:hi[q])
        c.save(); c.clipRect(skia.Rect.MakeLTRB(44,186,1460,GY)); m0=AT["f3"]-.05; m1=AT["f4"]-.1
        if m0<=t<m1+.3:      # what Gut imagines
            u=ease((t-m0)/.4)*(1-ease((t-m1)/.3)); z=skia.Path().moveTo(620,GY).lineTo(1010,GY-820*u).lineTo(1100,GY-700*u).lineTo(1210,GY-900*u).lineTo(1600,GY).close(); c.drawPath(z,P("#8FA3C9")); c.drawPath(skia.Path().moveTo(905,GY-600*u).lineTo(1010,GY-820*u).lineTo(1100,GY-700*u).lineTo(1210,GY-900*u).lineTo(1320,GY-640*u).lineTo(1230,GY-690*u).lineTo(1150,GY-600*u).lineTo(1060,GY-680*u).lineTo(980,GY-590*u).close(),P("#FFFFFF"))
        if g>0: c.save(); c.translate(0,(1-g)*700); burj(c,176,GY,640); c.restore()
        k=ease((t-W("f2","two thousand",-.1))/.5); k>0 and [c.drawLine(250+i*34,GY-640,270+i*34,GY-640,P(RED,1,5)) for i in range(int(36*k))]; f6=AT["f6"]-.05
        for i,q in enumerate(L):
            x=338+i*71.5; h=hi[q]*F; t0=f6+.07*i if q!="FL" else AT["f4"]-.02; u=pop(t,t0,.3,.25); old=WHEN[q]<5; now=t>=W("f6","Five",-.05)
            if u<=0: continue
            H=h*u; w=36 if not(q=="FL" and t<f6) else 90; X=x if not(q=="FL" and t<f6) else 560; col=K4[G17[q]["col"]] if not(old and now) else "#CFC6B2"; z=skia.Path().moveTo(X-w,GY).cubicTo(X-w*.55,GY-H*.2,X-w*.35,GY-H,X,GY-H).cubicTo(X+w*.35,GY-H,X+w*.55,GY-H*.2,X+w,GY).close(); c.drawPath(z,P(col)); c.drawPath(z,P("#1A1030",.35,2.5))
            if q=="FL" and t<f6: c.drawLine(X,GY-H,X+4,GY-H-44,P("#8A5A2A",1,8)); [c.drawPath(skia.Path().moveTo(X+4,GY-H-44).quadTo(X+4+34*math.cos(w_),GY-H-70+20*math.sin(w_),X+4+52*math.cos(w_),GY-H-40+26*math.sin(w_)),P("#2FA65A",1,9)) for w_ in(0.,.9,2.2,3.14,-.9,-2.2)]
        c.restore(); k=pop(t,W("f2","Burj",-.05),.2,.25); k>0 and (labf(c,"BURJ KHALIFA",420,244,52,"#FFFFFF",k)); k=pop(t,W("f2","two thousand",-.05),.2,.3); k>0 and labf(c,"2,717 FT",1290,262,68,"#FF8FA0",k)
        if t>=AT["f4"] and t<f6: labf(c,"FLORIDA'S HIGHEST HILL",920,GY-170,50,"#FFFFFF",pop(t,AT["f4"]-.02,.2,.3)); k=pop(t,W("f4","three",-.05),.2,.35); k>0 and labf(c,"345 FT",880,GY-88,86,GOLD,k)
        for i,q in enumerate(L):
            t0=f6+.07*i; k=pop(t,t0+.1,.2,.3); live=WHEN[q]==5; now=t>=W("f6","Five",-.05)
            if k>0: hop=12*abs(math.sin((t-W("f6","Five"))*7)) if live and now else 0; x=338+i*71.5; labf(c,q,x,GY+34-hop*0,34,"#FFFFFF" if not now or live else "#A79E8C",k*(1.15 if live and now else 1.)); (live and now) and labf(c,f"{hi[q]:,}",x,GY-hi[q]*F-30-hop,31,GOLD,1.)
    def do_eat5(s,c,t,a,b): s.stage(c,t,5,a-9,menu=5,lift={q:(8+3*math.sin(t*9+i)) for i,q in enumerate(OUT[4])},bk=dict(look=(-.6,-.1),brow=-.2,lid=.3,smile=1.3) if t>=AT["f7"]-.1 else {})
    # --- rule 6: the first thirteen ---------------------------------------------------------------------------------------------------
    def do_r6(s,c,t,a,b): s.call(c,t,a,b,6); x,y,R=s.bobat(t); wig(c,x,y+5*math.sin(t*1.7),R,pop(t,a+.1,.25,.1) if False else 1.)
    def do_old(s,c,t,a,b):
        L=sorted(RU.SETS["first13"],key=lambda q:pole(q)[1]); t7=W("g2","Seven",-.05); ny=AT["g3"]-.05
        def ov(c):
            for i,q in enumerate(L):
                x,y=pole(q); k=pop(t,W("g2","these",-.05)+.06*i,.22,.4); dead=WHEN[q]<6
                if k>0 and not(q=="NY" and t>=ny): star(c,x+.8,y+1.2,(15 if not dead else 11)*k,"#1A1030",.5); star(c,x,y,(15 if not dead else 11)*k,GOLD if not(dead and t>=t7) else "#A79E8C",1.,.15*math.sin(t*3+i))
        s.stage(c,t,6,a+.1,over=ov,lift={q:(8+3*math.sin(t*8+i)) for i,q in enumerate(OUT[5])} if t>=t7+.8 else {},tags=t<W("g2","these",-.05),gk_=dict(shock=.8,mood=-.8,arms=1.) if t>=ny else {}); x,y,R=s.bobat(t); wig(c,x,y+5*math.sin(t*1.7),R)
        k=pop(t,W("g2","seventeen",-.05),.24,.3); k>0 and labf(c,"1776",230,930,170,GOLD,k); k=pop(t,t7,.22,.3)*(t<ny); k>0 and labf(c,"7 ARE ALREADY EATEN",700,1002,58,"#FFFFFF",k)
        if t>=ny:
            x,y,z=see(s.cam(t),*pole("NY")); k=pop(t,ny+.5,.25,.35); u=ease((t-W("g4","Apple",-.15))/.25)
            if u<1: apple(c,x,y-30,74*k*(1-.0*u),1-u)
            if u>0: pie(c,x-20,y-30,112*pop(t,W("g4","Apple",-.15),.25,.3))
    def do_eat6(s,c,t,a,b): s.stage(c,t,6,a-9,menu=6,lift={q:(8+3*math.sin(t*9+i)) for i,q in enumerate(OUT[5])}); x,y,R=s.bobat(t); wig(c,x,y+5*math.sin(t*1.7),R); s.flying(c,t,s.cam(t))
