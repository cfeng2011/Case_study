"""x11, part 2: what comes back all the time: the globe with the rising sea, countries that pop up and fly into Bob's mouth, the level at the top left, the list of who is gone, single countries cut out of the map with their own water, the towers that stand in the sea, Bob's hat, his tap and his pot"""
from base11 import *
BOBX,BOBY,BOBR=1712.,150.,62.; FLY=(.46,.50); FT=sum(FLY); WA0,WA1="#3FA9E8","#0B3E8C"
EMB=np.array([(0.,255,255,255,1.),(.10,255,130,120,.92),(.35,96,66,100,.82),(.9,38,44,80,.74),(2.,30,36,70,.74)])
def bump(u,a=.20,b=.16):
    """0 … 1 … 0 around u=0"""
    return max(0.,1+u/a) if u<0 else max(0.,1-u/b)
def feet(m): return f"{m*3.28084:,.0f} ft"
def meters(m): return f"{m:,.0f} m" if m>=9.95 else f"{m:.1f} m"
def nr(i): v=LV[i]; return f"{math.ceil(v-.5):,} m" if v>=2.05 else "2 m"
def wave(x,t,A=6.,ph=0.): return A*(math.sin(x*.021+t*1.9+ph)+.55*math.sin(x*.047-t*2.6+ph*2)+.35*math.sin(x*.011+t*.8))
def waterpath(x0,x1,y,y1,t,A=6.,ph=0.,st=10.):
    p=skia.Path().moveTo(x0,y1); n=max(2,int((x1-x0)/st)); [p.lineTo(x0+(x1-x0)*i/n,y+wave(x0+(x1-x0)*i/n,t,A,ph)) for i in range(n+1)]; p.lineTo(x1,y1); p.close(); return p
def water(c,x0,x1,y,y1,t,a=.80,A=6.,c0=WA0,c1=WA1,top=True,back=True):
    """a body of water with waves on top"""
    if y1<=y: return
    if back: c.drawPath(waterpath(x0,x1,y-A*1.1,y1,t*.8+5,A,2.),P("#7FD0F5",.35*a))
    c.drawPath(waterpath(x0,x1,y,y1,t,A),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,y),(0,max(y+60,y1))],[C4(c0,a),C4(c1,min(1.,a*1.12))])))
    if top:
        p=skia.Path(); n=max(2,int((x1-x0)/10)); [(p.lineTo if i else p.moveTo)(x0+(x1-x0)*i/n,y+wave(x0+(x1-x0)*i/n,t,A)) for i in range(n+1)]; c.drawPath(p,P("#E8FAFF",.95*a+.05,max(2.5,A*.7)))
def drops(c,x,y,u,k=1.,seed=0,n=12,col=("#E8FAFF","#7FD0F5","#3FA9E8")):
    """a splash, u seconds old"""
    if not 0<=u<.75: return
    rg=np.random.default_rng(seed)
    for j in range(n): w=rg.uniform(.15*PI,.85*PI); v=rg.uniform(150,420)*k; X,Y=x+v*u*math.cos(w),y-v*u*math.sin(w)+720*k*u*u; c.drawCircle(X,Y,rg.uniform(2.5,7.)*k*(1-u/.75),P(col[j%3],1.))
def hat(c,x,y,w,rot=0.,a=1.):
    """a chef's hat, its lower edge at x,y"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(w,w); z=skia.Path()
    for X,Y,r in((-.33,-.62,.25),(0,-.74,.31),(.33,-.62,.25),(0,-.52,.34)): z.addCircle(X,Y,r)
    z.addRect(skia.Rect.MakeLTRB(-.36,-.55,.36,-.10)); q=skia.Simplify(z) if hasattr(skia,"Simplify") else z; q=q or z; c.drawPath(q,P("#8FA2C8",.9*a,.05)); c.drawPath(q,lin(-.5,-.9,.5,0,(("#FFFFFF",0),("#F3F6FF",.6),("#C9D4EE",1)),a)); [c.drawLine(X,-.50,X*.92,-.16,P("#B9C6E4",.8*a,.022)) for X in(-.2,0,.2)]; rr(c,-.40,-.16,.80,.17,.04,"#FFFFFF",a); rr(c,-.40,-.16,.80,.17,.04,"#8FA2C8",.9*a,.025); c.restore()
def tap(c,x,y,k,t,on=1.,ybot=1080.,a=1.,turn_=0.):
    """a big water tap; the water comes out at x,y and falls to ybot"""
    if on>.02:
        w=34*k*on; p=skia.Path().moveTo(x-w*.8,y); n=14
        for i in range(n+1): Y=y+(ybot-y)*i/n; p.lineTo(x-w*(.8+.25*math.sin(i*1.3-t*14)*.35+.30*i/n),Y)
        for i in range(n,-1,-1): Y=y+(ybot-y)*i/n; p.lineTo(x+w*(.8+.25*math.sin(i*1.7-t*13+2)*.35+.30*i/n),Y)
        p.close(); c.drawPath(p,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(x-w*1.2,0),(x+w*1.2,0)],[C4("#2F8FD6",.92*a),C4("#BDEBFF",.95*a),C4("#3FA9E8",.92*a)])))
        for j in range(5): Y=y+((t*900+j*260)%max(1,(ybot-y))); c.drawLine(x-w*.35+j*w*.18,Y,x-w*.35+j*w*.18,min(ybot,Y+60*k),P("#FFFFFF",.6*a,3*k))
    c.save(); c.translate(x,y); c.scale(k,k); ch=lambda x0,x1: skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(x0,0),(x1,0)],[C4("#5E6B8C",a),C4("#F4F8FF",a),C4("#9AA8C8",a),C4("#4A5678",a)],[0,.35,.7,1])); q=skia.Path().moveTo(-34,0).lineTo(34,0).lineTo(34,-40).quadTo(34,-78,80,-78).lineTo(190,-78).lineTo(190,-150).lineTo(70,-150).quadTo(-34,-150,-34,-46).close(); c.drawPath(q,ch(-40,200)); c.drawPath(q,P("#1B2444",.85*a,5)); rr(c,-44,-16,88,24,8,"#DCE5F8",a); rr(c,-44,-16,88,24,8,"#1B2444",.85*a,4); rr(c,186,-172,40,116,8,"#AEBBD9",a); rr(c,186,-172,40,116,8,"#1B2444",.85*a,4); rr(c,86,-196,30,48,6,"#AEBBD9",a); rr(c,86,-196,30,48,6,"#1B2444",.85*a,4); c.translate(101,-204); c.scale(math.cos(turn_),1)
    rr(c,-74,-26,148,30,15,"#FF4D5E",a); rr(c,-74,-26,148,30,15,"#7A1020",.9*a,4); c.drawCircle(0,-11,20,P("#FF8A94",a)); c.drawCircle(0,-11,20,P("#7A1020",.9*a,4)); c.restore()
def pot(c,x,y,w,h,t,body,front=True,fill=.30):
    """a cooking pot, its rim at y, middle x; body(c) draws what swims in it"""
    st=[(x-w/2,0),(x+w/2,0)]; sc=lambda a=1.: skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear(st,[C4("#3E4A6E",a),C4("#C9D4EE",a),C4("#8795B8",a),C4("#E8EEFC",a),C4("#4A5678",a)],[0,.18,.5,.78,1])); ry=w*.085; y0=y+h*fill*.22
    for sg in(-1,1): c.drawRoundRect(skia.Rect.MakeXYWH(x+sg*(w/2+w*.035)-w*.055,y+h*.18,w*.11,h*.16),16,16,P("#2A3352",1,w*.022))
    c.drawOval(skia.Rect.MakeXYWH(x-w/2,y-ry,w,2*ry),P("#1B2444")); c.save(); z=skia.Path(); z.addRect(skia.Rect.MakeLTRB(x-w/2,y-2000,x+w/2,y)); z.addOval(skia.Rect.MakeXYWH(x-w/2,y-ry,w,2*ry)); z.setFillType(skia.PathFillType.kWinding); c.clipPath(z,skia.ClipOp.kIntersect,True); k=.97; c.drawOval(skia.Rect.MakeXYWH(x-w*k/2,y-ry*.72,w*k,2*ry*.96),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,y-ry),(0,y+ry)],[C4("#1E6FC0"),C4("#4FB7EE")]))); body(c); c.restore()
    f=skia.Path().moveTo(x-w/2,y); f.arcTo(skia.Rect.MakeXYWH(x-w/2,y-ry,w,2*ry),180,-180,False); f.lineTo(x+w*.47,y+h*.86); f.quadTo(x+w*.46,y+h,x+w*.36,y+h); f.lineTo(x-w*.36,y+h); f.quadTo(x-w*.46,y+h,x-w*.47,y+h*.86); f.close(); c.drawPath(f,sc()); c.drawPath(f,P("#1B2444",.9,6)); e_=skia.Path(); e_.addArc(skia.Rect.MakeXYWH(x-w/2,y-ry,w,2*ry),180,-180); c.drawPath(e_,P("#F4F8FF",1,10)); c.drawPath(e_,P("#1B2444",.5,2))
def steam(c,x,y,w,t,n=5,a=.5,h=230.):
    for j in range(n):
        u=(t*.28+j/n)%1; X=x+w*(j/(n-1)-.5)*.8+26*math.sin(t*1.3+j*2+u*4); Y=y-h*u; r=26+52*u; c.drawCircle(X,Y,r,skia.Paint(AntiAlias=True,Shader=rad(X,Y,r,(("#FFFFFF",a*(1-u)*min(1.,u*5)*.55,0),("#FFFFFF",0,1)))))
def bar(c,x,y,w,h,v,t,a=1.,out=False,num=True,half_=True):
    """how much of a country is underwater; the mark is the half"""
    v=min(1.,max(0.,v)); rr(c,x,y,w,h,h/2,"#0A1030",.9*a); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),h/2,h/2),skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeXYWH(x,y,w,h),P("#C9A25E",.95*a)); c.drawRect(skia.Rect.MakeXYWH(x,y,w*v,h),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,y),(0,y+h)],[C4("#FF8A94" if out else "#5CC4F5",a),C4("#C22A3E" if out else "#1C6FC4",a)]))); c.restore(); rr(c,x,y,w,h,h/2,"#FFFFFF",.85*a,3.); half_ and c.drawLine(x+w/2,y-h*.28,x+w/2,y+h*1.28,P("#FFFFFF",a,5)); 
    if num: tx=f"{min(100,int(v*100+1e-6))}%"; text(c,tx,x+w+h*.45,y+h*.93,h*1.25,"#FFFFFF" if not out else "#FF9AA4",a,900,"l")
def stamp(c,tx,x,y,sz,t,t0,t1=1e9,rot=-8.,col=RED):
    """a word like a rubber stamp"""
    if not t0<=t<t1: return
    u=min(1.,(t-t0)/.16); k=1+1.3*(1-u)**2; a=min(1.,u*1.6)*min(1.,(t1-t)/.12); w=tw(tx,sz,900)+sz*.7; c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); rr(c,-w/2,-sz*.66,w,sz*1.32,sz*.20,"#14060C",.72*a); rr(c,-w/2,-sz*.66,w,sz*1.32,sz*.20,col,a,sz*.10); text(c,tx,0,sz*.37,sz,"#FFFFFF",a,900); c.restore()
# --- towers: everything in meters, base in the middle at 0,0, upwards negative -----------------------------------------
def eiffel(c,a=1.):
    w=lambda h: 61.*math.exp(-h/93.)+1.6; col="#C08A4E"; H_=list(range(0,301,6)); p=skia.Path().moveTo(-w(0),0); [p.lineTo(-w(h),-h) for h in H_]; [p.lineTo(w(h),-h) for h in reversed(H_)]; p.close(); q=skia.Path().moveTo(-38,0).cubicTo(-33,-34,-18,-43,0,-43).cubicTo(18,-43,33,-34,38,0).close(); z=skia.Op(p,q,skia.PathOp.kDifference_PathOp) or p; g=skia.Path().moveTo(-20,-62).lineTo(20,-62).lineTo(12.5,-110).lineTo(-12.5,-110).close(); z=skia.Op(z,g,skia.PathOp.kDifference_PathOp) or z
    c.drawPath(z,lin(-50,0,50,0,(("#8A5A30",0),("#D9A15E",.42),("#A86E3A",1)),a)); c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True); h=0.
    while h<296: d=max(7.,w(h)*.55); [c.drawLine(sg*w(h),-h,-sg*w(h+d)*.2,-(h+d),P("#6E4422",.75*a,1.3)) or c.drawLine(sg*w(h)*.25,-h,sg*w(h+d),-(h+d),P("#6E4422",.75*a,1.3)) for sg in(-1,1)]; h+=d
    c.restore(); c.drawPath(z,P("#5A3618",.9*a,1.5))
    for h,e_ in((57,1.13),(115,1.22),(276,1.9)): W_=w(h)*e_; rr(c,-W_,-h-4,2*W_,7.5,1.,"#E3B273",a); rr(c,-W_,-h-4,2*W_,7.5,1.,"#5A3618",.9*a,1.1)
    c.drawLine(0,-300,0,-330,P("#D9A15E",a,2.6)); c.drawCircle(0,-302,4.,P("#E3B273",a))
def bigben(c,a=1.):
    rr(c,-7.5,-66,15,66,.6,"#C9A86A",a); [c.drawLine(x,-64,x,-2,P("#8A6A38",.8*a,.8)) for x in(-4.5,-1.5,1.5,4.5)]; rr(c,-8.7,-80,17.4,15,.6,"#DDBE82",a); c.drawCircle(0,-72.5,5.9,P("#FFFFFF",a)); c.drawCircle(0,-72.5,5.9,P("#3A4A3A",a,1.)); c.drawLine(0,-72.5,0,-77,P("#15204A",a,.9)); c.drawLine(0,-72.5,3.,-71,P("#15204A",a,.9)); c.drawPath(skia.Path().moveTo(-8.,-80).lineTo(8.,-80).lineTo(3.4,-88).lineTo(0,-96).lineTo(-3.4,-88).close(),P("#4F7A68",a)); rr(c,-7.5,-66,15,66,.6,"#5A4420",.7*a,.8)
def burj(c,a=1.):
    L=[(0,46),(95,38),(190,33),(310,26),(430,20),(540,14),(618,8)]; R_=[(0,46),(60,41),(150,35),(250,29),(370,23),(490,17),(580,11),(640,6)]; p=skia.Path().moveTo(-46,0)
    for (h,w),(h2,_) in zip(L,L[1:]+[(690,0)]): p.lineTo(-w,-h); p.lineTo(-w,-h2)
    p.lineTo(-4,-690); p.lineTo(-2.2,-740); p.lineTo(0,-828); p.lineTo(2.2,-740); p.lineTo(4,-690)
    for (h,w),(h2,_) in reversed(list(zip(R_,R_[1:]+[(690,0)]))): p.lineTo(w,-h2); p.lineTo(w,-h)
    p.close(); c.drawPath(p,lin(-46,0,46,0,(("#56719C",0),("#E6F1FF",.38),("#9DB6D8",.62),("#4A6390",1)),a)); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); [c.drawLine(x,0,x,-700,P("#3E5680",.55*a,1.5)) for x in range(-42,46,7)]; [c.drawLine(-50,-h,50,-h,P("#2E4368",.45*a,1.6)) for h in range(20,640,26)]; c.restore(); c.drawPath(p,P("#22345A",.9*a,2.6))
def swarm(items,K,xs,x1,r,y0):
    """small flags at their own height: every one gets a free place to the right of the tower (xs: where the tower ends at this height)"""
    o={}; P_=[]
    for i in items:
        y=y0-LV[i]*K; x=xs(LV[i])+r
        while x<x1-r and any((x-a)**2+(y-b)**2<(2.04*r)**2 for a,b in P_ if abs(y-b)<2.1*r): x+=r*.4
        P_.append((x,y)); o[i]=(x,y)
    return o
def spread(Y,d,lo,hi):
    """labels that would lie on top of each other move apart (Y from top to bottom)"""
    o=np.argsort(Y); y=np.array(Y,float)[o]
    for _ in range(400):
        m=False
        for j in range(len(y)-1):
            g=d-(y[j+1]-y[j])
            if g>1e-3: y[j]-=g/2; y[j+1]+=g/2; m=True
        y=np.clip(y,lo,hi)
        if not m: break
    r=np.empty(len(y)); r[o]=y; return r
def low(c,tx,t,t0,t1=1e9,col=GOLD,sz=84.,y=975.,x=860.,w=830.): big(c,tx,x,y,fit(tx,sz,900,w),t,t0,t1,col,out=sz*.14)
def cloud(c,x,y,k,a=.9):
    z=skia.Path(); [z.addCircle(x+k*X,y+k*Y,k*r) for X,Y,r in((-70,8,42),(-20,-18,58),(40,-8,50),(86,14,34))]; z.addRoundRect(skia.Rect.MakeLTRB(x-106*k,y+4*k,x+116*k,y+48*k),24*k,24*k); q=skia.Simplify(z) if hasattr(skia,"Simplify") else None; c.drawPath(q or z,P("#FFFFFF",a))
def fish(c,x,y,k,t,col="#FF8A3C",dir_=1,a=.9):
    c.save(); c.translate(x,y+6*math.sin(t*2+x*.01)); c.scale(k*dir_,k); w=8*math.sin(t*9+x); c.drawPath(skia.Path().moveTo(-34,0).lineTo(-64,-20+w).lineTo(-58,0).lineTo(-64,20+w).close(),P(col,a)); c.drawOval(skia.Rect.MakeXYWH(-42,-20,84,40),P(col,a)); c.drawPath(skia.Path().moveTo(-6,-18).quadTo(4,-36,20,-16).close(),P(col,a)); c.drawLine(8,-14,8,14,P("#FFFFFF",.75*a,6)); c.drawLine(-14,-16,-14,16,P("#FFFFFF",.75*a,6)); c.drawCircle(26,-5,5.5,P("#FFFFFF",a)); c.drawCircle(27.5,-5,2.8,P("#15204A",a)); c.restore()
class Show11(Kit):
    DIE=DG; PICK=([("np",W("r5","Nepal"),AT["f3"]-.05),("ls",W("f3","Lesotho"),1e9)],[("bt",W("r6","Bhutan"),1e9)])
    def setup(s): super().setup(); s.G=Sea()
    def ground(s,t,D=None):
        """who is gone flashes up, then the rest of its land is dark"""
        D=DG if D is None else D; g=Ground(); u=t-D; q=np.flatnonzero(u>=0)
        for j in range(4): g.st[q+1,j]=np.interp(u[q],EMB[:,0],EMB[:,j+1])
        return g
    def world(s,c,t,M,cx,cy,R,lev,g=None,D=None,**kw): s.G.paint(c,cx,cy,R,M,s.ground(t,D) if g is None else g,level=lev,t=t,**kw)
    # --- a country floats up and is eaten -----------------------------------------------------------------------
    def start(s,i,T,cam,cx,cy):
        """where country i lies when it goes; who is on the far side comes around the edge"""
        M,R=cam.M(T),cam.R(T); x,y,z=spot(M,cx,cy,R,LP_[i])
        if z<.10: m=math.hypot(x-cx,y-cy)+1e-6; k=.95*min(R,560.); return cx+(x-cx)/m*k,cy+(y-cy)/m*k,False
        return x,y,True
    def pops(s,c,t,cam,cx=GX,cy=GY,D=None,to=None,loud=(),rmin=17.,rmax=38.,who=None,rl=52.,face_=True,end=.42):
        D=DG if D is None else D; tx,ty=to or (BOBX,BOBY+.08*BOBR)
        for i in sorted(np.flatnonzero((D<=t)&(t<D+FT)),key=lambda i:-D[i]):
            if who is not None and i not in who: continue
            T=float(D[i]); u=t-T; x0,y0,near_=s.start(i,T,cam,cx,cy); L=CC9[i] in loud; r=rl if L else min(rmax,max(rmin,RIN[i]*cam.R(T)*.5)); z=min(1.,u/.16); z*=1+.35*math.sin(PI*z); up=ease(u/FLY[0]); x0=min(max(x0,r+6),1890.); y0=min(max(y0,r+6),1060.)
            x,y=x0,y0-r*1.05*up+4*math.sin(u*16); e=max(0.,(u-FLY[0])/FLY[1]); e=e*e*(1.5-.5*e); X,Y=x+(tx-x)*e,y+(ty-y)*e-130*math.sin(PI*e)*(1 if ty<y else .4); q=r*z*(1+(end-1)*e); near_ and drops(c,x0,y0,u,.5+.5*(r/40),int(i)); sg=1 if i%2 else -1
            ball(c,int(i),X,Y,q,t,1.,face_ and q>13,mood=-.3,fear=1.,look=(.6,.6) if e>0 else (0,.3),roll=sg*5.5*e)
    def lanes(s,O,cam,cx,cy,D,loud,f0,f1,x1,key):
        """names must not lie on top of each other: who comes later goes one line lower or higher"""
        def f():
            o={}; old=[]
            for i in O:
                T=float(D[i]); L=CC9[i] in loud; z=f1 if L else f0; x,y,_=s.start(i,T,cam,cx,cy); nm=UP9[i]; w=max(tw(nm,z,900),tw(nr(i),z*.8,900) if L else 0)+14; h=z*(2.05 if L else 1.1); x=min(max(x,w/2+16),x1-w/2); y=min(max(y+(66 if L else 40),250.),1010.); best=0
                for k in(0,1,-1,2,-2,3,-3,4,-4,5,6):
                    Y=y+k*z*1.15
                    if 236<Y<1030 and all(T>=t1+.02 or abs(X2-x)>(w+w2)/2 or abs(Y2-Y)>(h+h2)*.52 for X2,Y2,w2,h2,t1 in old): best=k; break
                Y=y+best*z*1.15; o[int(i)]=(x,Y,z,L); old.append((x,Y,w,h,T+(1.15 if L else .55)))
            return o
        return s.places(("lanes",key,tuple(O[:4]),len(O)),f)
    def names(s,c,t,O,cam,cx=GX,cy=GY,D=None,loud=(),f0=25.,f1=52.,x1=1262.,key="",quiet=True):
        """the name of every country at the place where it goes; loud: with its number"""
        D=DG if D is None else D; Ln=s.lanes(O,cam,cx,cy,D,loud,f0,f1,x1,(key,round(cx),f1))
        for i in O:
            x,y,z,L=Ln[int(i)]; u=t-D[i]; d=1.15 if L else .55
            if not 0<=u<d or (not L and not quiet): continue
            T=float(D[i]); q0=spot(cam.M(T),cx,cy,cam.R(T),LP_[i]); q1=spot(cam.M(t),cx,cy,cam.R(t),LP_[i]); x+=q1[0]-q0[0]; y+=q1[1]-q0[1]
            a=min(1.,(d-u)/.14); g=pop(t,float(D[i]),.16,.35); c.save(); c.translate(x,y-10*u); c.scale(g,g); text(c,UP9[i],0,z*.36,z,"#FFFFFF",a,900,out=z*.20); L and text(c,nr(i),0,z*1.28,z*.84,GOLD,a,900,out=z*.17); c.restore()
    def bob_(s,c,t,D=None,x=BOBX,y=BOBY,R=BOBR,hat_=True,eat=True,**k):
        """Bob with his hat: the mouth opens for everything that arrives"""
        D=DG if D is None else D; a=t-(D+FT); q=a[(a>-.28)&(a<.18)] if eat else a[:0]; g=max([bump(v) for v in q]+[0.]); m=a[(a>0)&(a<.8)] if eat else a[:0]; ch=.22*abs(math.sin(t*19))*min(1.,len(m)) if g<.05 else 0.; lb=lips(t,"B"); d=dict(look=(-.9,-.5) if len(q) or len(m) else (-.45,-.15),say=max(lb,ch),gulp=1.05*g,brow=.5*g+.2*(lb>.1),lid=.10,smile=1.,big=1.06); d.update(k); z=1+.05*g; bob(c,x,y,R*z,t,**d); hat_ and hat(c,x+R*.10,y-R*(.98+.05*g),R*1.25,6+3*math.sin(t*2.1),d.get("al",1.))
        for i in np.flatnonzero((a>0)&(a<.5))[:8] if eat else (): drops(c,x,y+.35*R,float(a[i]),R/70,int(i)+9,7,("#FFFFFF",GOLD,"#7FD0F5"))
    # --- top left: how high the sea is, how many are left -----------------------------------------------------------
    def hud(s,c,t,lev,L=None,a=1.,x=30.,y=26.,D=None,show=True,only=False):
        """the level in meters and feet; the water stands in the panel"""
        D_=DS if D is None else np.sort(D); L=int((D_>t).sum()) if L is None else L; w=404; h=196; panel(c,x,y,w,h,a,26); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),26,26),skia.ClipOp.kIntersect,True); q=min(1.,math.log(max(1.,lev)+1)/math.log(8900)); water(c,x-5,x+w+5,y+h-8-(h*.60)*q,y+h+10,t,.55*a,3.4); c.restore(); text(c,"SEA LEVEL",x+28,y+46,34,"#BFE6FF",a,800,"l"); tx=f"{lev:,.0f} m" if lev>=10 else f"{lev:.1f} m"; text(c,tx,x+28,y+130,92 if lev<9999 else 80,"#FFFFFF",a,900,"l",out=8); text(c,feet(lev),x+28,y+177,38,"#E8FAFF",a,800,"l",out=5)
        if only: return
        j=int(np.searchsorted(D_,t,side="right")); u=t-(D_[j-1] if j else -9); z=1+.13*math.exp(-u*10); X=x+w+14; w2=206; panel(c,X,y,w2,h,a,26); c.save(); c.translate(X+w2/2,y+88); c.scale(z,z); text(c,str(L),0,34,104,GOLD,a,900,out=8); c.restore(); text(c,"LEFT",X+w2/2,y+174,46,"#FFFFFF",a,800)
    # --- the list on the right: who went last ------------------------------------------------------------------------
    def ticker(s,c,t,x=1300.,y=330.,w=590.,n=10,a=1.,D=None,title="GONE",hi=()):
        D=DG if D is None else D; h=66.; O=s.places(("tick",id(D) if D is not DG else 0),lambda: sorted([i for i in range(N9) if D[i]<1e8],key=lambda i:D[i])); k=sum(1 for i in O if D[i]<=t); panel(c,x,y,w,84+h*n,a,26,ba=.80); text(c,title,x+28,y+58,50,"#FFFFFF",a,900,"l"); text(c,f"{k} OF {N9}",x+w-26,y+56,40,"#FF9AA4",a,900,"r"); c.drawLine(x+24,y+76,x+w-24,y+76,P("#8FA2FF",.35*a,2)); c.save(); c.clipRect(skia.Rect.MakeXYWH(x,y+78,w,h*n+4),skia.ClipOp.kIntersect,True); pos=sum(ease((t-D[O[j]])/.20) for j in range(max(0,k-14),k))+max(0,k-14)
        for j in range(max(0,k-n-2),k):
            i=O[j]; Y=y+80+h*(pos-j-.5); u=t-D[i]; e=math.exp(-u*3.2); q=a*min(1.,u/.1)*min(1.,max(0.,(y+84+h*n-Y)/40))
            if Y>y+84+h*(n+1): continue
            e>.03 and rr(c,x+10,Y-h*.47,w-20,h*.94,16,RED,.55*e*q); chip(c,i,x+50,Y,24,q); v=nr(i); wv=tw(v,40,900); text(c,UP9[i],x+88,Y+14,fit(UP9[i],38,800,w-130-wv),"#FFFFFF",q,800,"l"); text(c,v,x+w-26,Y+14.5,40,GOLD,q,900,"r")
        c.restore()
    # --- one country cut out of the map, with its own water ------------------------------------------------------------
    def view(s,i):
        """camera above the middle of country i; how wide and high it is on a globe with radius 1 (far islands don't count)"""
        def f():
            J=np.flatnonzero(WHO==i); ex=[float(np.ptp(PTS[OFF[j]:OFF[j+1]],axis=0).max()) for j in J]; b=PTS[OFF[BIGP[i]]:OFF[BIGP[i]+1]]; m=unit(b.mean(0)); p=np.concatenate([PTS[OFF[j]:OFF[j+1]] for j,e in zip(J,ex) if e>.12*max(ex)]); far={"us":.87,"no":.965,"ca":.3,"ru":.2,"es":.985,"au":.5,"fr":.99}.get(CC9[i],.90); p=p[p@m>far]; M=turn(m)
            for _ in range(4): q=p@M.T; x,y=(q[:,0].max()+q[:,0].min())/2,(q[:,1].max()+q[:,1].min())/2; m=unit(M.T@np.array([x,y,math.sqrt(max(0.,1-x*x-y*y))])); M=turn(m)
            q=p@M.T; return M,float(np.ptp(q[:,0])),float(np.ptp(q[:,1])),p
        return s.places(("view",i),f)
    def cell(s,c,t,i,x,y,w,h,lev,a=1.,dead=None,name=True,sz=34.,shade_=True,barw=None,num=True):
        """country i in a box (middle x,y): its land, the water on it, name and bar. dead: second when it is out"""
        M,W1,H1,_=s.view(i); R=min((w-8)/max(W1,1e-5),(h-8)/max(H1,1e-5)); g=Ground().only([i]); T=float(DG[i]) if dead is None else dead; u=t-T
        if u>=0: g.st[i+1,:4]=[float(np.interp(u,EMB[:,0],EMB[:,j+1]))*(.75 if j==3 else 1.) for j in range(4)]
        k=1+.06*math.sin(PI*min(1.,max(0.,u/.25))); c.save(); c.translate(x,y); c.scale(k,k); hw,hh=w/2+14,h/2+14
        if shade_: im=s.places(("shade",i,round(w),round(h),round(s.m0,3)),lambda: s.shadow_(i,M,R,w,h)); c.drawImageRect(im,skia.Rect.MakeXYWH(-hw,-hh+9,2*hw,2*hh),SP,skia.Paint(Alphaf=.85*a))
        s.G.paint(c,0,0,R,M,g,level=lev,rim=0.,glow=0.,lum=1.13,clip=None,a=a,box=(-hw,-hh,hw,hh)); c.restore()
        if name: f=fit(UP9[i],sz,900,w*.98); text(c,UP9[i],x,y+h/2+sz*1.02,f,"#FFFFFF" if u<0 else "#FF9AA4",a,900,out=sz*.18); bw=barw or min(w*.62,260.); bar(c,x-bw/2-(34 if num else 0),y+h/2+sz*1.36,bw,sz*.66,share(i,lev),t,a,u>=0,num)
        return R,M
    def shadow_(s,i,M,R,w,h):
        m=s.m0; hw,hh=w/2+14,h/2+14; q=surf(int(2*hw*m),int(2*hh*m)); g=q.getCanvas(); g.clear(skia.ColorTRANSPARENT); g.scale(m,m); g.translate(hw,hh); s.G.paint(g,0,0,R,M,Ground().only([i]),rim=0.,glow=0.,box=(-hw,-hh,hw,hh)); im=q.makeImageSnapshot(); z=surf(im.width(),im.height()); G=z.getCanvas(); G.clear(skia.ColorTRANSPARENT); G.drawImage(im,0,0,skia.SamplingOptions(),skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xFF02030C,skia.BlendMode.kSrcIn),ImageFilter=skia.ImageFilters.Blur(6*m,6*m))); return z.makeImageSnapshot()
    def gone_stamp(s,c,t,i,x,y,sz=46.,T=None,tx=None): T=float(DG[i]) if T is None else T; stamp(c,tx or f"GONE! {nr(i)}",x,y,sz,t,T+.02)
    def fly(s,c,t,i,x,y,r=46.,T=None,to=None):
        """the ball of country i jumps out of its box and flies to Bob"""
        T=float(DG[i]) if T is None else T; u=t-T
        if not 0<=u<FT: return
        tx,ty=to or (BOBX,BOBY+.08*BOBR); z=min(1.,u/.16); z*=1+.35*math.sin(PI*z); e=max(0.,(u-FLY[0])/FLY[1]); e=e*e*(1.5-.5*e); Y0=y-r*1.1*ease(u/FLY[0]); drops(c,x,y,u,.9,i); ball(c,i,x+(tx-x)*e,Y0+(ty-Y0)*e-90*math.sin(PI*e),r*z*(1-.55*e),t,1.,True,mood=-.3,fear=1.,look=(.6,.6),roll=5*e)
    # --- towers in the sea at the right ------------------------------------------------------------------------------
    def gauge(s,c,t,lev,K,named,others=True,x0=1276.,x1=1904.,y0=262.,y1=1056.,tw_=("eiffel",),bx=1634.,bens=None,a=1.,marks=50,lab=31.,big_=True,top=None,lim=None):
        """a tower in the sea: K points per meter; named: countries with name and number at their height; the others as small flags"""
        base=y1-26; panel(c,x0,y0,x1-x0,y1-y0,a,28,ba=.80); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0+3,y0+3,x1-3,y1-3),26,26),skia.ClipOp.kIntersect,True); Y=lambda m: base-m*K
        m=0
        while Y(m)>y0+10: c.drawLine(x1-20,Y(m),x1-4,Y(m),P("#C9D4FF",.8*a,3)); m and text(c,str(m),x1-26,Y(m)+8,22,"#C9D4FF",.85*a,700,"r"); m+=marks
        c.drawRect(skia.Rect.MakeLTRB(x0,base,x1,y1),P("#3A4468",a))
        for n in tw_:
            X,f,k=(bx,eiffel,1.) if n=="eiffel" else (bx,burj,1.) if n=="burj" else (bens or 1796.,bigben,1.) if n=="ben" else (bx-132,eiffel,1.); c.save(); c.translate(X,base); c.scale(K*k,K*k); f(c,a); c.restore()
        yw=Y(lev); water(c,x0-4,x1+4,yw,y1+6,t,.66*a,5.); c.restore()
        rb=10.5 if K>1.5 else 8.6; wd=(lambda h: bx+14+(61.*math.exp(-h/93.)+1.6)*K) if K>1.5 else (lambda h: bx+14+47*K)
        if others: o=s.places(("swarm",round(K,4),tuple(named)),lambda: swarm([i for i in ORD if CC9[i] not in named and Y(LV[i])>y0+20],K,wd,x1-74,rb,base)); [chip(c,i,x,y,rb*pop(t,float(DG[i]),.2,.6),a) for i,(x,y) in o.items() if DG[i]<=t]
        N_=[IX9[q] for q in named]; yy=s.places(("spread",round(K,4),tuple(named)),lambda: spread([base-LV[i]*K for i in N_],lab*1.16,y0+30,y1-40))
        for i,Y1 in zip(N_,yy):
            T=float(DG[i]); z=pop(t,T,.2,.4)
            if z<=0: continue
            Y0=base-LV[i]*K; X=x0+32; c.drawLine(X+185,Y1,bx-58,Y0,P("#FFFFFF",.35*a,2)); c.save(); c.translate(X,Y1); c.scale(z,z); chip(c,i,0,0,lab*.50,a); f=fit(UP9[i],lab*.86,800,205-tw(nr(i),lab*.86,900)*.0); text(c,UP9[i],lab*.72,lab*.30,f,"#FFFFFF",a,800,"l",out=4); text(c,nr(i),lab*.72+tw(UP9[i],f,800)+9,lab*.30,lab*.86,GOLD,a,900,"l",out=4); c.restore()
        if big_: tx=meters(lev); w=tw(tx,44,900)+34; X=x1-30-w; yb=max(y0+40,yw); rr(c,X-8,yb-32,w,58,16,"#0A1030",.92*a); rr(c,X-8,yb-32,w,58,16,"#E8FAFF",a,3); text(c,tx,X-8+w/2,yb+13,44,"#FFFFFF",a,900)
        return Y
