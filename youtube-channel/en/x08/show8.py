"""x08, part 2: what comes back all the time: the lottery machine with its letter balls, names that are pulled into Bob's mouth letter by letter, the alphabet on top, Bob, Gut and Math on the right"""
from base8 import *
from orbs import _mk
LB=LIGHT+"""
uniform shader tex; uniform float2 c; uniform float R; uniform float3 a0; uniform float3 a1; uniform float3 a2; uniform float2 ts; uniform float w; uniform float3 col; uniform float ex;
half4 main(float2 p){ float2 q=(p-c)/R; float r=length(q); float aa=0.8*w/R; if(r>1.0+aa) return half4(0); if(r>1.0) q/=r; float z=sqrt(max(0.0,1.0-dot(q,q))); float3 n=float3(q.x,-q.y,z); float3 m=float3(dot(a0,n),dot(a1,n),dot(a2,n)); float3 b=abs(m); float2 uv;
  if(b.z>=b.x&&b.z>=b.y) uv=float2(m.x*sign(m.z),m.y)/b.z; else if(b.x>=b.y) uv=float2(-m.z*sign(m.x),m.y)/b.x; else uv=float2(m.x,-m.z*sign(m.y))/b.y;
  half4 s=tex.eval(float2(0.5+uv.x*0.56,0.5-uv.y*0.56)*ts); float3 a=toL(col)*(1.0-s.a)+toL(s.rgb/max(0.01,s.a))*s.a; return done(shade(a,n,n,z,0.75,ex),smoothstep(1.0+aa,1.0-aa,r)); }"""
_L={}
def ltex(l):
    """the print on a ball: a white disc with the letter"""
    if l not in _L: q=surf(256,256); g=q.getCanvas(); g.clear(skia.ColorTRANSPARENT); g.drawCircle(128,128,110,P("#FFFFFF")); g.drawCircle(128,128,100,P(INK,.9,5)); text(g,l,128,128+55,154,INK,1,900); l in "MWNZ" and g.drawLine(92,206,164,206,P(INK,1,9)); _L[l]=q.makeImageSnapshot().withDefaultMipmaps()
    return _L[l]
VCOL,CCOL=(1.,.34,.38),(1.,.76,.18)
def lball(c,l,x,y,R,M=None,a=1.,ex=1.,col=None):
    """the lottery ball with letter l; M = rows of the turn view → ball"""
    if "e" not in _L: _L["e"]=_mk(LB)
    b=skia.RuntimeShaderBuilder(_L["e"]); w=px(c); im=ltex(l); M=np.eye(3) if M is None else M; b.setChild("tex",im.makeShader(CL,CL,SP)); b.setUniform("c",skia.V2(float(x),float(y))); b.setUniform("R",float(R)); [b.setUniform(f"a{i}",skia.V3(*[float(v) for v in M[i]])) for i in range(3)]; b.setUniform("ts",skia.V2(256.,256.)); b.setUniform("w",float(w)); b.setUniform("col",skia.V3(*(col or (VCOL if l in VOW else CCOL)))); b.setUniform("ex",float(ex)); p=skia.Paint(Shader=b.makeShader()); p.setAlphaf(a); c.drawRect(skia.Rect.MakeLTRB(x-R-2*w,y-R-2*w,x+R+2*w,y+R+2*w),p)
def qmat(q): a,b,c_,d=[float(v) for v in q/np.linalg.norm(q)]; return np.array([[1-2*(c_*c_+d*d),2*(b*c_-a*d),2*(b*d+a*c_)],[2*(b*c_+a*d),1-2*(b*b+d*d),2*(c_*d-a*b)],[2*(b*d-a*c_),2*(c_*d+a*b),1-2*(b*b+c_*c_)]])
VW=np.array([[1,0,0],[0,0,-1],[0,1,0.]])      # picture (right, up, to us) → machine (right, away, up)
def slerpI(M,u):
    """a turn that ends with the letter upright (u 0…1)"""
    w=math.acos(max(-1.,min(1.,(np.trace(M)-1)/2)))
    if w<1e-4 or u>=1: return np.eye(3)
    k=np.array([M[2,1]-M[1,2],M[0,2]-M[2,0],M[1,0]-M[0,1]]); k=k/max(1e-9,np.linalg.norm(k)); w*=1-u; K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]); return np.eye(3)+math.sin(w)*K+(1-math.cos(w))*K@K
_LOT={}
def lotto(n,seed,mix):
    """frames of the machine (one file per draw), the ball that leaves and when"""
    k=(n,seed,mix)
    if k not in _LOT:
        f=f"{W8}lot_{n}_{seed}_{mix}.f32"; r=subprocess.check_output([W8+"lotto",str(n),str(seed),str(mix),f+f".{os.getpid()}"],text=True).split(); a=np.fromfile(f+f".{os.getpid()}",np.float32).reshape(-1,n,7); os.remove(f+f".{os.getpid()}"); _LOT[k]=(a,int(r[1]),int(r[2])/60)
    return _LOT[k]
CXM,CYM,RM=729.,655.,322.
def machine(c,t,sim,tc,letters,win,cx=CXM,cy=CYM,R=RM,a=1.,tube=True,hide=()):
    """the glass ball with the letters; at the second tc the letter win leaves through the tube"""
    A,w,ts=sim; f=max(0.,min(len(A)-1.001,(ts+t-tc)*60)); i=int(f); u=f-i; B=A[i]*(1-u)+A[min(i+1,len(A)-1)]*u; rest=[l for l in letters if l!=win]; rg=np.random.default_rng(len(rest)*7+3); rest=list(rg.permutation(rest)) if rest else []; lt=[]
    for j in range(A.shape[1]): lt.append(win if j==w else rest.pop() if rest else None)
    c.drawPath(skia.Path().moveTo(cx-R*.52,cy+R*.80).lineTo(cx+R*.52,cy+R*.80).lineTo(cx+R*.74,cy+R*1.20).lineTo(cx-R*.74,cy+R*1.20).close(),lin(0,cy+R*.8,0,cy+R*1.2,(("#FFD667",0),("#C77A1E",1)),a)); c.drawRoundRect(skia.Rect.MakeXYWH(cx-R*.80,cy+R*1.15,R*1.6,R*.10),12,12,P("#FFE08A",a))
    if tube: c.drawRect(skia.Rect.MakeLTRB(cx-R*.185,cy-R*1.52,cx+R*.185,cy-R*.95),P("#BFE0FF",.13*a)); [c.drawLine(cx+q*R*.185,cy-R*1.52,cx+q*R*.185,cy-R*.97,P("#DDF0FF",.75*a,5)) for q in(-1,1)]; c.drawOval(skia.Rect.MakeXYWH(cx-R*.185,cy-R*1.55,R*.37,R*.07),P("#DDF0FF",.8*a,4))
    c.drawCircle(cx,cy,R,skia.Paint(AntiAlias=True,Shader=rad(cx-R*.2,cy-R*.3,R*1.35,(("#3A4FB8",.50*a,0),("#16206A",.62*a,.6),("#0A0F3A",.80*a,1)))))
    for k in range(7): q=(t*1.5+k/7)%1; c.drawLine(cx+(k-3)*R*.055,cy+R*(.86-1.5*q),cx+(k-3)*R*.055,cy+R*(.74-1.5*q),P("#FFFFFF",.20*a*math.sin(q*PI),4))
    for j in np.argsort(-B[:,1]):
        if lt[j] is None or lt[j] in hide: continue
        x,y,z=[float(v) for v in B[j,:3]]; s=1-.10*y; out=j==w and t>tc
        if out and z>1.55: continue
        lball(c,lt[j],cx+x*R*(1 if not out else .0),cy-z*R,.150*R*s,qmat(B[j,3:]).T@VW,a,1.-.22*max(0.,y))
    c.drawCircle(cx,cy,R,P("#DDF0FF",.85*a,6)); c.drawCircle(cx,cy,R-7,P("#7FB4FF",.35*a,6)); q=P("#FFFFFF",.34*a,R*.075); q.setMaskFilter(blur(R*.022)); c.drawArc(skia.Rect.MakeLTRB(cx-R*.84,cy-R*.84,cx+R*.84,cy+R*.84),198,58,False,q); q=P("#FFFFFF",.16*a,R*.05); q.setMaskFilter(blur(R*.02)); c.drawArc(skia.Rect.MakeLTRB(cx-R*.86,cy-R*.86,cx+R*.86,cy+R*.86),25,40,False,q)
    return lt,w
def outball(c,t,sim,tc,l,t1,cx=CXM,cy=CYM,R=RM,to=(729.,560.),big_=226.,a=1.):
    """the ball that left the machine flies to the front and shows its letter at t1"""
    A,w,ts=sim; t0=tc+.27
    if t<t0: return
    u=min(1.,(t-t0)/(t1-t0)); e=u*u*(3-2*u); x=cx+(to[0]-cx)*e; y=(cy-1.55*R)+(to[1]-cy+1.55*R)*e-60*math.sin(u*PI); r=.150*R+(big_-.150*R)*e**1.3; M=qmat(A[min(len(A)-1,int(ts*60)),w,3:]).T@VW; v=t-t1; r*=1+(.10*math.exp(-v*7)*math.cos(v*22) if v>0 else 0)
    if v>0: [c.drawCircle(x,y,r*(1+1.6*q_),P("#FFFFFF",.55*(1-q_)**2*a,14*(1-q_)+1)) for q_ in(min(1.,v/.55),min(1.,max(0.,v-.10)/.55)) if 0<q_<1]
    c.drawCircle(x+r*.05,y+r*.10,r*1.0,skia.Paint(Color4f=skia.Color4f(.01,.02,.08,.5*a),AntiAlias=True,MaskFilter=blur(r*.10))); R_=slerpI(M,e); w_=.10*math.sin(t*2.1) if v>0 else 0.; R_=R_ if not w_ else turn(w_,.06*math.sin(t*1.7)); lball(c,l,x,y,r,R_,a)
# --- a name on its way into Bob's mouth -------------------------------------------------------
FL_=.66
def train(c,i,g,t,T,mouth,hit,a=1.,col="#FFFFFF",hcol=RED,calm=False,glow=True,F=FL_):
    """country i at its place g; at second T the letter that Bob grabbed is in his mouth, the others follow like a train, the ball comes last"""
    x,y,R,tx_,ty,f=g; L,wd=glyphs(UP[i]); n=len(L); h=next((j for j,q in enumerate(L) if pl(q[0]) and pl(q[0]) in hit),n//2) if hit else n//2; u0=t-(T-F)
    if u0<-.001:
        q=max(0.,min(1.,1+u0/.40)) if not calm else 0.; dx=2.4*q*math.sin(t*49+i*3); dy=1.9*q*math.cos(t*43+i*5); ball(c,i,x+dx,y+dy,R,t,a,face_=R>24,fear=q if hit else 0.,look=(.9,.3) if q>.3 else (.3*math.sin(t*.8+i),.1)); word(c,UP[i],tx_+dx,ty+dy,f,hit,col,hcol,a); return True
    v=(t-T-.018*n-.10+F)/F
    if v>=1: return False
    def way(px_,py_,u,k): e=.30*u+.70*u**2.6; X=px_+(mouth[0]-px_)*e; Y=py_+(mouth[1]-py_)*(e**1.15)-46*math.sin(PI*e)*(1+.5*math.sin(i*2.3)); return X,Y,1-.74*e**1.5
    if v<1:      # the ball, longer and longer
        u=max(0.,v); X,Y,s=way(x,y,u,0); X2,Y2,_=way(x,y,min(1.,u+.03),0); th=math.atan2(Y2-Y,X2-X); z=1+1.8*u**3; c.save(); c.translate(X,Y); c.rotate(math.degrees(th)); c.scale(z,1/z**.5); c.rotate(-math.degrees(th)); small(c,i,0,0,R*s,.9*u*math.sin(i),a); R*s>20 and face(c,0,0,R*s,look=(1.,.3),mood=-1.2,brow=.9,say=.35+.6*u,big=1.2,al=a); c.restore()
    F_=font(f,900)
    for j,(ch,lx,m) in enumerate(L):
        if ch==" ": continue
        u=(t-T-.018*abs(j-h)+F)/F
        if u>=1: continue
        u=max(0.,u); px_,py_=tx_+(lx+m/2)*f,ty-.36*f; X,Y,s=way(px_,py_,u,j); red=bool(hit and pl(ch) and pl(ch) in hit); s*=1+(.35 if j==h else 0.)*min(1.,u*3); c.save(); c.translate(X,Y); c.rotate((14*math.sin(j*1.9+i))*u); c.scale(s,s); c.drawString(ch,-m*f/2+f*.045,.36*f+f*.06,F_,P("#050818",.5*a)); c.drawString(ch,-m*f/2,.36*f,F_,P(hcol if red else col,a)); c.restore()
    return True
def crumbs(c,t,mouth):
    """bits in the colors of the flag around the mouth"""
    k=int(np.searchsorted(BT,t))
    for d,i,_ in BITES[max(0,k-5):k]:
        v=t-d
        if v>.55: continue
        rg=np.random.default_rng(i); col=vivid()[i]
        for q_ in range(8): g=rg.uniform(0,6.28); q=rg.uniform(60,210)*(1-(1-v/.55)**2); c.drawCircle(mouth[0]+q*math.cos(g),mouth[1]+20+q*math.sin(g)*.7+150*v*v,7*(1-v/.55)+1,P((col,"#FFFFFF","#FFC98A")[q_%3],(1-v/.55)))
PICKG=[("vc",W("r3","Saint"),TS["odds"]),("tg",W("a6","Togo"),TS["odds"]),("gr",W("t4","Greece"),TS["odds"]),("ma",W("g4","Morocco"),TS["odds"]),("fj",W("u3","Fiji"),TS["four"])]
PICKM=[("fj",W("r6","Fiji"),TS["odds"]),("pe",W("a7","Peru"),TS["odds"]),("cd",W("u4","the Democratic"),TS["four"])]
PAL=[(("#1B0B3A","#3A1466","#7A2A7E"),("#FF5FA8","#7A4BFF","#FF9A3C")),(("#08142E","#123A6A","#1E6A8E"),("#3CC8FF","#4B6BFF","#39D98A")),(("#06201E","#0E4A46","#1E7A5E"),("#39D98A","#3CC8FF","#FFC83D")),(("#2A0816","#5E1230","#8E2A3E"),("#FF5A5F","#FF9A3C","#B23EFF")),(("#0A0F3A","#1E2A8E","#4B3BC9"),("#7FE3FF","#FF7AB8","#FFC83D"))]
PALOF={"open":0,"rules":0,"odds":1,"never":2,"up":3,"four":4,"cta":0}
class Show8:
    COL=(1683.,262.)
    def setup(s): s.sky=Sky(9); s._bg={}; lips(0,"M"); s.lay={}
    def back(s,c,t,k=0):
        """colors of the scene, and big letters that float far behind"""
        m=c.getTotalMatrix().getScaleX(); key=(round(abs(m),3),k)
        if key not in s._bg:
            m=abs(m); q=surf(int(2040*m),int(1080*m)); g=q.getCanvas(); g.scale(m,m); g.clear(0xFF070B22); g.scale(2040/1920,1); s.sky.draw(g,3.+k*7,k*300.,*PAL[k]); rg=np.random.default_rng(k+4); L=list(rg.permutation(list(A8.ABC26)))
            for j in range(16): g.save(); g.translate(120*(j%8)*2+rg.uniform(0,90)+30,270+540*(j//8)+rg.uniform(-130,130)); g.rotate(rg.uniform(-28,28)); z=rg.uniform(150,330); g.drawString(L[j],-z*.35,z*.35,font(z,900),P("#FFFFFF",.040)); g.restore()
            s._bg[key]=q.makeImageSnapshot()
        x=-60+56*math.sin(t*.05); c.drawImageRect(s._bg[key],skia.Rect.MakeXYWH(x,0,2040,1080),skia.SamplingOptions(skia.FilterMode.kLinear))
    # --- places, kept ---------------------------------------------------------------
    def places(s,key,f):
        if key not in s.lay: s.lay[key]=f()
        return s.lay[key]
    # --- Bob ------------------------------------------------------------------------
    def bobat(s,t):
        g=seg(t); e=N_-left(t,g) if g in("open","g1","up","four") else 60; r=88+34*math.sqrt(e/N_); x,y=s.COL
        if g=="open": return 1683.,430.,150.
        return x,y,r
    def mouth(s,t): x,y,R=s.bobat(t); return x,y+.12*R
    def drawbob(s,c,t,x,y,R,**k):
        B=max(lips(t,"B"),burp(t)); g=gulp(t); d=dict(look=(-.9,-.35),say=B,gulp=1.05*g,smile=1.,brow=.45*min(1.,g+B),lid=.10*(1-g),big=1.1+.12*g,tools=0.); d.update(k); bob(c,x,y,R,t,**d); [big(c,"BURP!",x-R*.1,y+R*1.28,R*.46,t,a,a+d_+.22,ORG,rot=-7) for a,d_,_ in BURP if a<=t<a+d_+.22]
    # --- Gut and Math ---------------------------------------------------------------
    def duo(s,c,t,a=1.,x0=1558.,x1=1806.,y=1060.,h=232.,cards=True,gk_={},mk_={}):
        G,M=lips(t,"G"),lips(t,"M"); gk,mk=talking(t,"G"),talking(t,"M"); S_=seg(t); S_="g1" if S_=="open" else S_; cur=[None,None]; sad=[0.,0.]; new=[0.,0.]
        for j,PK in enumerate((PICKG,PICKM)):
            q=[p for p in PK if p[1]<=t<p[2]]; cur[j]=q[-1] if q else None
            if cur[j]: d=DEAD[S_][IX[cur[j][0]]] if S_ in DEAD else 1e9; sad[j]=float(sm(t,d-.5,.3)); new[j]=max(0.,1-(t-cur[j][1])/1.1)
        kw=dict(say=G,mood=-1. if sad[0]>.4 else 1.,brow=-.9 if sad[0]>.4 else .3*(gk is not None),look=(.3,.9) if gk is None else (.5,.3),arms=.55*(G>.25),jump=.10*abs(math.sin(t*9))*new[0],cheer=new[0]); kw.update(gk_); gut(c,x0+(3.5*math.sin(t*31) if .5<sad[0]<1 else 0),y,h*(1+.03*(G>.05)),t,**kw)
        kw=dict(say=M,mood=.8-1.1*sad[1]*(mk is None),look=(-.4,.8) if mk is None else (-.5,.25),point=.8*(M>.2 and (t%5)<2.5),shock=.5*(0<sad[1]<1)); kw.update(mk_); mth(c,x1,y,h*(1+.03*(M>.05)),t,**kw)
        if cards:
            for j,X in((0,x0),(1,x1)):
                if not cur[j]: continue
                k,t0,_=cur[j]; i=IX[k]; d=DEAD[S_][i]; out=t>=d; z=pop(t,t0,.25,.3); Y=y-h-96; c.save(); c.translate(X,Y); c.scale(z,z); chip(c,i,0,0,50,a*(.45 if out else 1.),ring=RED if out else ("#FB8A34",BLUE)[j]); out and cross(c,0,0,32,a,9.); nm="DR Congo" if k=="cd" else SN[i]; text(c,nm,0,84,fit(nm,26,800,210),"#FFFFFF" if not out else "#FF9AA4",a,800); c.restore()
    def says(s,c,t,x=1508.,y=872.,sz=34,mx=18,side=-1,keys=()):
        k=talking(t,"G",.02,.30)
        if k is None or k in keys: return
        u=t-AT[k]; v=Z_(k)+.30-t; g=min(1.,max(0.,u/.14)); g*=1+.18*math.sin(g*PI); L=[""]
        for w in LINE[k][3].split():
            if len(L[-1])+len(w)>mx and L[-1]: L.append("")
            L[-1]=(L[-1]+" "+w).strip()
        bubble(c,"|".join(L),x,y,sz,max(0.,min(1.,v/.15)),g,side=side)
    def column(s,c,t,a=1.,**k): x,y,R=s.bobat(t); s.drawbob(c,t,x,y,R,**k); s.duo(c,t,a)
    # --- the alphabet on top, and how many are left ---------------------------------
    def strip(s,c,t,a=1.,count=True):
        S_=seg(t); D_=dict(DRAWN.get(S_,[])); n=26; w=41.5
        for j,l in enumerate(A8.ABC26):
            x=47+j*w; d=D_.get(l,1e9); on=t>=d+.55; z=1+.5*math.exp(-max(0.,t-d-.55)*6)*(1 if on else 0)
            if on: c.save(); c.translate(x,60); c.scale(z,z); rr(c,-18,-25,36,50,10,RED if l in VOW else GOLD,a); text(c,l,0,12,34,"#FFFFFF" if l in VOW else INK,a,900); c.restore()
            else: rr(c,x-18,35,36,50,10,"#FFFFFF",.10*a); text(c,l,x,72,34,"#FFFFFF",.55*a,800)
        if count: s.count(c,t,a)
    def count(s,c,t,a=1.):
        L=left(t); k_=int(np.searchsorted(BT,t,side="right")); u=t-(BT[k_-1] if k_ else -9); k=1+.16*math.exp(-u*10); tx=str(L); w1,w2=tw(tx,66,900),tw("LEFT",34,800); X=1432-w2-12-w1/2; c.save(); c.translate(X,60); c.scale(k,k); text(c,tx,0,23,66,GOLD,a,900); c.restore(); text(c,"LEFT",1432-w2/2,82,34,"#FFFFFF",a,800)
    # --- a draw -----------------------------------------------------------------------
    def draw_(s,c,t,l,tb,pool,seed,al_=1.,**k):
        """the machine until the ball with letter l comes out; Bob reads it at tb"""
        sim=lotto(len(pool),seed,7.); tc=tb-.80; machine(c,t,sim,tc,pool,l,a=al_,**k); v=float(sm(t,tb-.35,.3)); v>0 and c.drawRect(skia.Rect.MakeWH(1920,1080),P("#060818",.38*v*al_)); outball(c,t,sim,tc,l,tb-.05,a=al_)
    # --- the ones who are hit ---------------------------------------------------------
    def eaten(s,c,t,k,a,G=None,al_=1.,stay=True,mode=None):
        """all countries of meal k with their letters; they pop up, tremble, and go"""
        m=MEAL[k]; mo=s.mouth(t); G=G or s.places(k,lambda: rows(sorted(m["T"],key=RK.get),kmax=7)); q=len(G); J=sorted(G,key=lambda i:-m["T"].get(i,1e9))
        for i in J:
            T=m["T"].get(i,1e9); u=pop(t,a+.02+.45*RK[i]/N_,.24,.25) if q>1 else pop(t,a,.24,.25)
            if u<=0 or t>T+.9: continue
            g=G[i]
            if u<1: c.save(); c.translate(g[0],g[1]); c.scale(u,u); c.translate(-g[0],-g[1])
            train(c,i,g,t,T,mo,m["l"] if T<1e8 else "",al_)
            if u<1: c.restore()
        crumbs(c,t,mo)
    def wall(s,c,t,S_,hit="",a=1.,meal=None,dim=0.,mark=None,t0=-9.,warm=None,G=None):
        """all names that are still there, in columns; the ones with a letter of hit glow"""
        G=G or (WALL0 if t<TS["rules"] else WALL); D_=DEAD[S_]; mo=s.mouth(t); T_m=MEAL[meal]["T"] if meal else {}; l=MEAL[meal]["l"] if meal else hit
        for i in ALPH:
            if D_[i]<=t and i not in T_m: continue
            if T_m.get(i,1e9)+.9<t: continue
            g=G[i]; q=A8.LS[CC[i]]&set(l) if l else (); al_=a*(1-dim*(0 if q else 1)); u=pop(t,t0+.5*RK[i]/N_,.2,.2) if t0>-5 else 1.
            if u<=0: continue
            if i in T_m: train(c,i,g,t,T_m[i],mo,l,al_)
            else: on=l if q and (warm is None or t>=warm(i)) else ""; u<1 and (c.save(),c.translate(g[0],g[1]),c.scale(u,u),c.translate(-g[0],-g[1])); ball(c,i,g[0],g[1],g[2],t,al_); word(c,UP[i],g[3],g[4],g[5],on,"#FFFFFF" if not mark or i not in mark else mark[i],RED,al_); u<1 and c.restore()
            if mark and i in mark and D_[i]>t: x0,x1=g[0]-g[2]-6,g[3]+wide(UP[i])*g[5]+8; c.drawRoundRect(skia.Rect.MakeLTRB(x0,g[1]-g[2]-6,x1,g[1]+g[2]+6),12,12,P(mark[i],a,4+1.5*math.sin(t*8)))
        meal and crumbs(c,t,mo)
