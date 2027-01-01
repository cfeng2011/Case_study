"""x06, part 1: 195 planets around one sun, seen by a camera in space. The places come from the simulation (sim.cpp, 120 pictures a second); everything here is drawing:
Run = the log of one battle, Cam = the camera, Scene = sky, orbits, sun, planets with moods, open mouths and bites."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+"/../b3"]
from parade import *
LA=json.load(open(D+"/lands.json")); CC=[q["c"] for q in LA]; IX={k:i for i,k in enumerate(CC)}; N_=len(LA); PI=math.pi
SHORT={"Bosnia and Herzegovina":"Bosnia","Central African Republic":"Central African Rep.","Saint Vincent and the Grenadines":"St. Vincent","Antigua and Barbuda":"Antigua","São Tomé and Príncipe":"São Tomé","Saint Kitts and Nevis":"St. Kitts","Trinidad and Tobago":"Trinidad","United Arab Emirates":"UAE","Papua New Guinea":"Papua N. Guinea","Dominican Republic":"Dominican Rep.","United States":"USA","United Kingdom":"UK"}
NAME=[q["n"] for q in LA]; SN=[SHORT.get(n,n) for n in NAME]; FL=D+"/../x04/art/flags/flag_"
class NS:
    def __init__(s,**k): s.__dict__.update(k)
class Run:
    """one simulated battle: at(t) → x, y, r, mass (−1 = gone) of all planets; ev = who ate whom"""
    def __init__(s,f):
        a=np.fromfile(f+".log",np.float32).reshape(-1,1+4*N_); s.T=a[:,0].astype(float); s.A=a[:,1:].reshape(-1,N_,4).astype(np.float32); s.h=float(s.T[1]-s.T[0]); s.ev=[]
        for l in open(f+".txt"):
            q=l.split()
            if q and q[0]=="E": s.ev.append(NS(t=float(q[1]),a=int(q[2]),b=int(q[3]),kind=int(q[4]),ma=float(q[5]),mb=float(q[6]),left=int(q[7])))
        s.win=int(np.argmax(s.A[-1,:,3])); s.end=s.ev[-1].t
        for e in s.ev:      # how far the eater jumps when the two become one (drawn as a smooth step), and where the eaten one was seen last
            i=min(len(s.T)-1,int(math.ceil(e.t/s.h-1e-6))); i=max(2,i)
            while i<len(s.T)-1 and s.A[i,e.b,3]>=0: i+=1
            e.i=i; e.p=s.A[i-1,e.b,:3].astype(float)
            if e.kind==0: e.q=s.A[i-1,e.a,:3].astype(float); g=2*s.A[i-1,e.a,:2]-s.A[i-2,e.a,:2]-s.A[i,e.a,:2]; e.j=np.clip(g.astype(float),-90,90); e.dr=float(s.A[i,e.a,2]-s.A[i-1,e.a,2])
    def at(s,t):
        u=min(max(t/s.h,0),len(s.T)-1.001); i=int(u); f=u-i; a,b=s.A[i],s.A[i+1]; o=a+(b-a)*f; o[:,3]=a[:,3]; g=(a[:,3]>=0)&(b[:,3]<0); o[g]=a[g]; return o
class Cam:
    """looks at (x,y) of the plane from the height el (1.57 = from above), turned by az; span = width of the picture at this place"""
    F=2600.
    def __init__(s,x=0.,y=0.,span=2000.,el=.75,az=0.,cy=540.,cx=960.): s.x,s.y,s.span,s.el,s.az,s.cy,s.cx=x,y,span,el,az,cy,cx; s.D=s.F*span/1920; s.ca,s.sa,s.ce,s.se=math.cos(az),math.sin(az),math.cos(el),math.sin(el)
    def __call__(s,X,Y,Z=0.):
        dx,dy=X-s.x,Y-s.y; u=dx*s.ca-dy*s.sa; v=dx*s.sa+dy*s.ca; d=np.maximum(s.D+v*s.ce-Z*s.se,s.D*.08); k=s.F/d; return s.cx+u*k, s.cy-(v*s.se+Z*s.ce)*k, k, d
_fl={}
def flagim(i):
    if i not in _fl: _fl[i]=load(FL+CC[i]+".png")
    return _fl[i]
_vv=[]
def vivid():
    """one strong color per flag, for its trail"""
    if not _vv:
        for k in CC:
            a=skia.Image.open(FL+k+".png").resize(24,24).toarray()[...,:3][...,::-1].reshape(-1,3).astype(float); mx,mn=a.max(1),a.min(1); w=(mx-mn)*(mx>70)+1e-3; c=(a*w[:,None]).sum(0)/w.sum(); c=c/max(c.max(),1)*255 if w.sum()>200 else np.array([220,225,240.]); _vv.append("#%02X%02X%02X"%tuple(int(max(40,v)) for v in c))
    return _vv
def sun(c,x,y,R,t,hole=0.,a=1.,look=(0,0),glad=0.,gulp=0.,fear=0.):
    """the sun (hole 0) … a black hole with the same weight (hole 1)"""
    c.save(); c.translate(x,y); k=1-hole
    if hole<1:
        for r,al in((9.,.16),(4.6,.26),(2.3,.55)): c.drawCircle(0,0,R*r,skia.Paint(Shader=rad(0,0,R*r,(("#FFC860",al*k*a,0),("#FF9A30",al*.45*k*a,.35),("#FF7A20",0,1))),BlendMode=skia.BlendMode.kPlus))
        for i in range(14): w=i*2*PI/14+t*.11; l=R*(1.35+.22*math.sin(t*1.7+i*2.1)); c.save(); c.rotate(math.degrees(w)); c.drawPath(skia.Path().moveTo(R*.9,-R*.16).lineTo(l,0).lineTo(R*.9,R*.16).close(),P("#FFD36A",.55*k*a)); c.restore()
        c.drawCircle(0,0,R*(1+.06*gulp),skia.Paint(AntiAlias=True,Shader=rad(-R*.25,-R*.3,R*1.35,(("#FFF7D0",k*a,0),("#FFE07A",k*a,.45),("#FFB338",k*a,.80),("#F08A1E",k*a,1)))))
        if R>20 and hole<.02: face(c,0,0,R,look=look,mood=.8-1.8*fear,brow=fear,say=max(.9*gulp,.9*fear),blink=1. if (t%4.1)<.11 and fear<.2 else 0.,big=.92+.30*fear)
    if hole>0:
        h=hole*a; c.drawCircle(0,0,R*7,skia.Paint(Shader=rad(0,0,R*7,(("#6A3BFF",.0,0),("#FF8A3C",.34*h,.16),("#B23E9A",.16*h,.4),("#4B3BC9",0,1))),BlendMode=skia.BlendMode.kPlus)); c.save(); c.scale(1,.34); c.rotate(t*40)
        for r,w,al,col in((2.9,.5,.35,"#FF7A3C"),(2.35,.55,.6,"#FFB35C"),(1.85,.45,.9,"#FFF0C8")): q=P(col,al*h,R*w); q.setMaskFilter(blur(max(.5,R*.10))); c.drawCircle(0,0,R*r,q)
        c.restore(); c.drawCircle(0,0,R*1.12,P("#000000",h)); q=P("#FFE9C0",.95*h,max(1.5,R*.07)); c.drawCircle(0,0,R*1.15,q); c.save(); c.clipRect(skia.Rect.MakeLTRB(-R*4,R*.16,R*4,R*4)); c.scale(1,.34); q=P("#FFE2A8",.95*h,R*.42); q.setMaskFilter(blur(max(.5,R*.07))); c.drawCircle(0,0,R*2.05,q); c.restore()
    c.restore()
def jaw(c,x,y,R,o,roll=0.):
    """a wide open mouth with teeth"""
    c.save(); c.translate(x,y); roll and c.rotate(math.degrees(roll)); c.scale(R,R); c.translate(0,.36); w=.50+.16*o; h=.58*o+.02; z=skia.Path().moveTo(-w,-.10*o).quadTo(0,-.20*o,w,-.10*o).cubicTo(w*1.02,h*1.12,-w*1.02,h*1.12,-w,-.10*o).close()
    c.drawPath(z,P("#3A0814")); c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True); c.drawOval(skia.Rect.MakeXYWH(-w*.56,h*.42,w*1.12,h*.75),P("#F0647C")); n=6
    for i in range(n): X=-w+2*w*i/n; c.drawPath(skia.Path().addRoundRect(skia.Rect.MakeXYWH(X+.008,-.30*o,2*w/n-.016,.30*o+.13*o),.05,.05),P("#FFFFFF"))
    c.restore(); c.drawPath(z,P("#26060E",.9,.035)); c.restore()
class Scene:
    """sky, orbits, sun and planets of one battle. ft = time of the film at which the events happen"""
    def __init__(s,run,sky=None): s.r=run; s.viv=vivid(); s.sky=sky or Sky(5); s.ft=None; s.by={}; s.zones=(); s.fear=0.
    def clock(s,T,ST):
        """T, ST: samples of the film's time and the time of the simulation"""
        s.T_,s.ST=np.asarray(T,float),np.asarray(ST,float); q=np.array([e.t for e in s.r.ev]); i=np.searchsorted(s.ST,q); i=np.clip(i,1,len(s.ST)-1); a,b=s.ST[i-1],s.ST[i]; s.ft=s.T_[i-1]+(s.T_[i]-s.T_[i-1])*np.clip((q-a)/np.maximum(b-a,1e-9),0,1); s.by={}
        for e,f in zip(s.r.ev,s.ft): e.f=float(f); s.by.setdefault(e.a if e.kind==0 else -1,[]).append(e); s.by.setdefault(("x",e.b),[]).append(e)
    def st(s,t): return float(np.interp(t,s.T_,s.ST))
    def state(s,t,st):
        """like Run.at, with the jumps at the bites smoothed"""
        A=s.r.at(st).astype(float); A[:,4:]; G={}
        for a,L in s.by.items():
            if not isinstance(a,int) or a<0: continue
            for e in L:
                u=(t-e.f)/.32
                if 0<=u<1: q=1-u*u*(3-2*u); A[a,0]+=e.j[0]*q; A[a,1]+=e.j[1]*q; A[a,2]-=e.dr*q; G[a]=max(G.get(a,0.),min(1.,(e.mb/max(e.ma,1e-12))**.4)*math.exp(-u*1.6)*math.sin(u*9))
        return A,G
    def draw(s,c,t,cam,tint=(("#05071C","#0D1238","#1B1A52"),("#3B3BC9","#8E3E9A","#1E6FC9")),trail=.55,hole=0.,grow=None,pins=(),names=1e9,top=0,st=None,sunr=45.,dark=0.,calm=0.,rings=1.,only=None):
        """t = time of the film; grow = size of every planet (0…1), pins = [(planet, text, strength)] of called ones; names = radius from which a name is written, top = the biggest ones always get it"""
        st=s.st(t) if st is None else st; s.sky.draw(c,t,cam.az*900+t*6,tint[0],tint[1]); A,G=s.state(t,st); al=A[:,3]>=0; gr=np.ones(N_) if grow is None else grow
        if only is not None: al=al&only
        X,Y,k,d=cam(A[:,0],A[:,1]); R=A[:,2]*k*gr; sx,sy,sk,sd=[float(v) for v in cam(0.,0.)]; s.A,s.R=A,R; s.alive=al
        if rings>0:
            for a_ in(250,420,590,760,930):
                w=np.linspace(0,2*PI,73); x,y,_,_=cam(a_*np.cos(w),a_*np.sin(w)); p=skia.Path().moveTo(float(x[0]),float(y[0])); [p.lineTo(float(u),float(v)) for u,v in zip(x[1:],y[1:])]; c.drawPath(p,P("#8FA8FF",.10*rings,1.6))
        vis=al&(X+R>-60)&(X-R<1980)&(Y+R>-60)&(Y-R<1140)&(R>.4); I=np.where(vis)[0]
        if trail>0 and st>.02:      # a tail of light: where they come from
            m=8; H=[s.r.at(max(0.,st-trail*j/m)) for j in range(m+1)]; U=[cam(h[:,0],h[:,1]) for h in H]; dx0,dy0=X-U[0][0],Y-U[0][1]
            for i in I:
                P_=[(float(U[j][0][i]+dx0[i]*(1-j/m)),float(U[j][1][i]+dy0[i]*(1-j/m))) for j in range(m+1) if H[j][i,3]>=0]
                if len(P_)<3: continue
                w0=max(1.3,float(R[i])*.80); L=[];Q=[]; ln=math.hypot(P_[0][0]-P_[-1][0],P_[0][1]-P_[-1][1])
                if ln<w0*.5: continue
                for j,(x,y) in enumerate(P_):
                    a,b=P_[max(0,j-1)],P_[min(len(P_)-1,j+1)]; ux,uy=a[0]-b[0],a[1]-b[1]; l=math.hypot(ux,uy) or 1; w=w0*(1-j/(len(P_)-1))**.8; L.append((x-uy/l*w,y+ux/l*w)); Q.append((x+uy/l*w,y-ux/l*w))
                z=skia.Path().moveTo(*L[0]); [z.lineTo(*p) for p in L[1:]+Q[::-1]]; z.close(); c.drawPath(z,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([P_[0],P_[-1]],[C4(s.viv[i],.55),C4(s.viv[i],0)])))
        # who is afraid of whom, who is hungry: in the plane, all pairs
        J=np.where(al)[0]; M=A[J,3]; dx=A[J,0][None]-A[J,0][:,None]; dy=A[J,1][None]-A[J,1][:,None]; dd=np.hypot(dx,dy)+1e-6; r=A[J,2]; gap=dd-r[None]-r[:,None]; thr=(M[None]>M[:,None]*1.02)*np.exp(-np.maximum(gap,0)/(18+.55*r[None]))*np.minimum(1,r[None]/(r[:,None]+4)); np.fill_diagonal(thr,0); f=thr.sum(1); fx,fy=(thr*dx/dd).sum(1),(thr*dy/dd).sum(1); ix={int(j):n for n,j in enumerate(J)}
        o=[(float(d[i]),int(i)) for i in I]+([(sd,-1)] if only is None else []); o.sort(reverse=True); s.V={}; H1=s.r.at(st+.03); Xv,Yv,_,_=cam(H1[:,0],H1[:,1]); lab=[]
        tops=set(int(j) for j in J[np.argsort(-M)[:top]]) if top else set(); pin={p[0]:p for p in pins}; gone=[e for e in s.by.get(-1,()) if -.9<t-e.f<1.2]
        for _,i in o:
            if i<0:
                e=max(gone,key=lambda e:-abs(t-e.f-.1),default=None) if gone else None; gl=math.exp(-abs(t-e.f-.12)*6) if e else 0.; sun(c,sx,sy,sunr*sk,t,hole,look=(math.sin(t*.7)*.5,-.2),gulp=gl,fear=s.fear); continue
            x,y,q=float(X[i]),float(Y[i]),float(R[i]); s.V[i]=(x,y,q); ph=(i*.7919)%1*6.28; n=ix[i]; roll=.10*math.sin(t*.8+ph)
            op=0.; prey=None
            for e in s.by.get(i,()):
                v=t-e.f
                if -1.6<v<.40 and q>11: w=sm(t,e.f-.42,.34)*(1-sm(t,e.f+.16,.14)); op=max(op,w*min(1.,.45+.9*(e.mb/max(e.ma,1e-12))**.33)); prey=e if prey is None and v<.16 else prey
            sq=G.get(i,0.); sx_,sy_=1+.10*sq,1-.07*sq; fear=min(1.,float(f[n])*1.15)*(1-calm); c.save(); c.translate(x,y); c.scale(sx_,sy_); flag(c,flagim(i),0,0,q,roll,.25*math.sin(t*.5+ph),.12,1.-.35*dark,.9)
            if q>8.5:
                vx,vy=float(Xv[i]-X[i]),float(Yv[i]-Y[i]); l=math.hypot(vx,vy)+1e-6; look=(vx/l*.7,-vy/l*.5) if l>.01 else (.5*math.sin(t*.9+ph),.3*math.cos(t*.7+ph)); mood,brow,big,say=.7,0.,1.,0.
                if fear>.03 and op<.05: ux=float(fx[n]/max(f[n],1e-6)); uy=float(fy[n]/max(f[n],1e-6)); a_,b_,_,_=cam(A[i,0]+ux*50,A[i,1]+uy*50); l2=math.hypot(float(a_)-float(X[i]),float(b_)-float(Y[i]))+1e-6; look=(look[0]*(1-fear)+fear*(float(a_)-float(X[i]))/l2,look[1]*(1-fear)-fear*(float(b_)-float(Y[i]))/l2); mood=.7-1.6*fear; brow=1.*fear; big=1+.28*fear; say=max(0.,fear-.45)*1.1
                if prey is not None:
                    b=prey.b; w=sm(t,prey.f-1.5,.6)*(1-sm(t,prey.f,.15)); px,py=(float(X[b]),float(Y[b])) if al[b] else (x,y+q); l3=math.hypot(px-x,py-y)+1e-6; look=(look[0]*(1-w)+w*(px-x)/l3,look[1]*(1-w)-w*(py-y)/l3); mood=mood*(1-w)+w*1.; brow=brow*(1-w)-.95*w; say=max(say,.0)
                bl=1. if (t+ph*3)%(3.3+ph*.3)<.11 and fear<.3 else 0.
                if op>.06: c.save(); c.clipRect(skia.Rect.MakeLTRB(-q*1.2,-q*1.2,q*1.2,q*.16)); face(c,0,0,q,look=look,mood=1.,brow=brow,big=big,roll=roll); c.restore(); jaw(c,0,0,q,op,roll)
                else: face(c,0,0,q,look=look,mood=mood,blink=bl,big=big,brow=brow,say=say,roll=roll)
            c.restore()
            for e in s.by.get(i,()):      # the eaten one flies into the mouth
                u=(t-e.f)/.20
                if 0<=u<1 and q>6: a_,b_,kk,_=cam(e.p[0],e.p[1]); g0,g1,_,_=cam(e.q[0],e.q[1]); ox,oy=float(a_-g0),float(b_-g1); rb=float(e.p[2]*kk)*(1-.9*u**1.5); z=u*u; xx,yy=x+ox*(1-z),y+oy*(1-z)+q*.42*z; flag(c,flagim(e.b),xx,yy,rb,u*2.5); rb>8 and face(c,xx,yy,rb,look=(0,0),mood=-1.,brow=1.,say=.9,big=1.3,roll=u*1.2)
                v=(t-e.f)/.55; big_=e.p[2]*float(k[i])
                if 0<=v<1 and big_>13: col=s.viv[e.b]; c.drawCircle(x,y,q*(1.02+.55*v),P("#FFFFFF",.55*(1-v)**2,max(1.5,q*.10*(1-v)))); rg=np.random.default_rng(e.b); [c.drawCircle(x+math.cos(w)*q*(.8+l*v),y+math.sin(w)*q*(.8+l*v)+q*.5*v*v,max(1.,big_*.14*(1-v)),P(col if j%3 else "#FFFFFF",1-v)) for j,(w,l) in enumerate(zip(rg.uniform(0,6.28,12),rg.uniform(.5,1.2,12)))]
            if i in pin or i in tops or q>names: lab.append((i,x,y,q))
        for e in gone:      # into the sun
            last=e.left==1; u=(t-e.f)/(1.05 if last else .45)
            if e.kind==1 and 0<=u<1:
                a_,b_,kk,_=cam(e.p[0],e.p[1]); z=u*u; xx,yy=float(a_)*(1-z)+sx*z,float(b_)*(1-z)+sy*z; rb=float(e.p[2]*kk)*(1-z); tw_=(t-e.f)*(4. if last else 6.); flag(c,flagim(e.b),xx,yy,rb,tw_*.35,ex=1+.9*u); rb>8 and face(c,xx,yy,rb,look=(0,0),mood=-1.,brow=1.,say=1.,big=1.35,roll=tw_*.35)
                c.drawCircle(xx,yy,rb*1.6+6,skia.Paint(Shader=rad(xx,yy,rb*1.6+6,(("#FFE07A",.75*u*(1-u)*2,0),("#FF7A20",.6*(1-u),.6),("#FF5A10",0,1))),BlendMode=skia.BlendMode.kPlus))
            v=(t-e.f)/.9
            if e.kind==1 and 0<=v<1: c.drawCircle(sx,sy,sunr*sk*(1+3.5*v),P("#FFD36A",.7*(1-v)**2,max(2.,sunr*sk*.25*(1-v))))
        disc=[(j,)+s.V[j] for _,j in o if j>=0]; nr={q[0]:n for n,q in enumerate(disc)}
        def hid(i,q,px,py,pinned):
            """how much of a name at (px,py) lies on another planet: one in front of its own, or a much bigger one"""
            h=0.
            for n,(j,X_,Y_,Q_) in enumerate(disc):
                if j!=i and Q_>14 and (n>nr[i] or (Q_>1.7*q and not pinned)): h=max(h,min(1.,max(0.,(Q_-math.hypot(px-X_,py-Y_))/16+.3)))
            return h
        for i,x,y,q in lab:
            p=pin.get(i); a=min(1.,p[2]) if p else min(1.,(q-6)/8)
            if s.zones: a*=1-max([min(1.,max(0.,min(x-z[0],z[2]-x,y+q+26-z[1],z[3]-y-q-26)/26)) for z in s.zones if len(z)>4 or not p]+[0.])
            sz=max(20,min(40,q*.36)) if not p else max(30,min(46,q*.36))
            if a<=.02: continue
            tx=p[1] if p and p[1] else SN[i]; col=YEL if p else "#FFFFFF"
            if p and q<26: w=y-q-16; c.drawPath(skia.Path().moveTo(x,w).lineTo(x-13,w-20).lineTo(x+13,w-20).close(),P(YEL,a)); pill(c,tx,x,w-34,sz,YEL,a); continue
            y1=y+q+sz*1.02; h=hid(i,q,x,y1-sz*.3,p); h<.98 and pill(c,tx,x,y1,sz,col,a*(1-h))
            if h>.02 and q>26: y2=y-q-sz*.55; h2=hid(i,q,x,y2-sz*.3,p); y2>sz and h2<.98 and pill(c,tx,x,y2,sz,col,a*h*(1-h2))
        return A
def pill(c,tx,x,y,sz,col="#FFFFFF",a=1.,bg="#0A1030",ba=.72,w=800):
    m=tw(tx,sz,w); rr(c,x-m/2-sz*.42,y-sz*.92,m+sz*.84,sz*1.28,sz*.40,bg,ba*a); text(c,tx,x,y,sz,col,a,w)
