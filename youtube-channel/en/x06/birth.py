"""x06, the cutaway in round four: how our own eight planets (and probably the Moon) were made. Sizes and distances are stylized, the order is real."""
from hud import *
import worlds
TX=D+"/tex/"
def prep():
    """Venus and Mercury are not among the worlds drawn before"""
    from PIL import Image
    if not os.path.exists(TX+"venus.png"): os.makedirs(TX,exist_ok=True); s=worlds.giant(["#C98C45","#E9BD74","#F6DFAE","#D9A459"],211,5,1.1); Image.fromarray(np.clip(s.a,0,255).astype(np.uint8)).save(TX+"venus.png")
# name, picture, distance, radius, color
PLN=(("Mercury","w_mimas",160,14,"#B9A99A"),("Venus","venus",228,25,"#EBC27C"),("Earth","earth",312,27,"#5AA8FF"),("Mars","w_mars",392,18,"#E07B4C"),("Jupiter","w_jupiter",520,68,"#E3B98D"),("Saturn","w_saturn",672,56,"#EBD49B"),("Uranus","w_uranus",806,39,"#A9E6E8"),("Neptune","w_neptune",924,38,"#5C8BF0"))
def per(a): return 5.2*(a/312)**1.5      # seconds for one lap: Kepler
class Birth:
    def __init__(s):
        prep(); o=lambda p,d=0.: W("h7",p,d); s.t0=o("Four",-.35); s.t1=o("And the big",-.1); s.t2=o("only eight",.25); s.t3=o("Even our",-.15); s.t4=o("probably",.10); s.t5=o("leftovers",.30); s.end=AT["h8"]-.30
        rg=np.random.default_rng(8); n=5200; s.a=np.sqrt(rg.uniform(115**2,1010**2,n)); s.ph=rg.uniform(0,2*PI,n); s.sz=rg.choice([1.5,2.3,3.4,5.0],n,p=[.45,.3,.17,.08]); s.z=rg.normal(0,9,n); pa=np.array([p[2] for p in PLN]); s.own=np.abs(np.sqrt(s.a)[:,None]-np.sqrt(pa)[None]).argmin(1); s.te=s.t1+(s.t2-s.t1)*rg.uniform(.0,1.,n)**.8; s.co=np.where(s.a<440,rg.integers(0,3,n),rg.integers(3,6,n)); s.p0=rg.uniform(0,2*PI,8); tq=s.t2+.55; r_=math.radians      # screen angles (0 right, 90 far, 180 left, 270 near) at the moment all eight are named; Earth stands in front of the sun when Theia comes
        for j,p in enumerate(PLN): T_0,f=(s.t4,294) if p[0]=="Earth" else (tq,dict(Mercury=70,Venus=318,Mars=12,Jupiter=222,Saturn=318,Uranus=12,Neptune=152)[p[0]]); s.p0[j]=r_(f)-s.az(T_0)-2*PI*T_0/per(p[2])
        m=64; s.ma=np.sqrt(rg.uniform(140**2,980**2,m)); s.mp=rg.uniform(0,2*PI,m); s.mr=rg.uniform(7,15,m)*np.where(s.ma>440,1.15,.85); s.mown=np.abs(np.sqrt(s.ma)[:,None]-np.sqrt(pa)[None]).argmin(1); k=np.argsort(s.mr); te=np.empty(m); te[k]=np.linspace(0,1,m)**.85; s.mte=s.t1+.10+(s.t2-s.t1-.10)*te; s.mk=rg.integers(0,4,m); s.tx={p[1]:load((TX if p[1]=="venus" else worlds.T)+p[1]+".png") for p in PLN}; s.rk=[load(worlds.T+f"w_{k}.png") for k in("vesta","ceres","janus","proteus")]; s.moon=load(worlds.T+"w_moon.png"); s.sky=Sky(12)
    def az(s,t): return .15+.05*(t-s.t0)
    def on(s,t): return min(1.,max(0.,(t-s.t0)/.35),max(0.,(s.end-t)/.30)) if s.t0<t<s.end else 0.
    def pos(s,j,t): a=PLN[j][2]; w=s.p0[j]+2*PI*t/per(a); return a*math.cos(w),a*math.sin(w)
    def draw(s,c,t):
        s.sky.draw(c,t,t*10,("#0B0714","#241433","#3B2140"),("#C97A3B","#8E3E9A","#3B5BC9")); z=float(sm(t,s.t3,1.0)); ex,ey=s.pos(2,t); u0=float(sm(t,s.t0,s.t1-s.t0+1.)); cam=Cam(ex*z,ey*z,math.exp(math.log(2080-120*u0)*(1-z)+math.log(300)*z),.50*(1-z)+.34*z,s.az(t),560-20*z); sx,sy,sk,sd=[float(v) for v in cam(0.,0.)]
        cols=("#C69B77","#9B8472","#E4C39C","#CFE2F7","#9DBFE6","#F3F8FF"); px_,py_=np.array([s.pos(j,t) for j in range(8)]).T
        def orbit(a,ph,te,own):      # around the sun, in the last half second toward the planet that eats it
            w=ph+2*PI*t/(5.2*(a/312)**1.5); u=np.clip((t-(te-.55))/.55,0,1); u=u*u; pw=np.arctan2(py_[own],px_[own]); pr=np.hypot(px_[own],py_[own]); w=w+((pw-w+PI)%(2*PI)-PI)*u; r=a+(pr-a)*u; return r*np.cos(w),r*np.sin(w),u
        X,Y,u=orbit(s.a,s.ph,s.te,s.own); al=t<s.te; x,y,k,d=cam(X,Y,s.z); al&=(x>-10)&(x<1930)&(y>-10)&(y<1090); far=d>sd
        def dust(m):
            for q in range(6):
                for v in(1.5,2.3,3.4,5.0):
                    i=np.where(m&(s.co==q)&(s.sz==v))[0]
                    if len(i): c.drawPoints(skia.Canvas.kPoints_PointMode,[skia.Point(float(a),float(b)) for a,b in zip(x[i],y[i])],P(cols[q],.95,max(1.2,v*float(k[i].mean()))))
        if z<1:
            for p in PLN: w=np.linspace(0,2*PI,90); a_,b_,_,_=cam(p[2]*np.cos(w),p[2]*np.sin(w)); q=skia.Path().moveTo(float(a_[0]),float(b_[0])); [q.lineTo(float(g),float(h)) for g,h in zip(a_[1:],b_[1:])]; c.drawPath(q,P(p[4],.22*float(sm(t,s.t2-.6,.8))*(1-z),2.5))
        dust(al&far); O=[(sd,"sun",0)]; MX,MY,mu=orbit(s.ma,s.mp,s.mte,s.mown); mx,my,mk,md=cam(MX,MY); O+=[(float(md[i]),"rock",i) for i in range(len(s.ma)) if t<s.mte[i]]; qx,qy,qk,qd=cam(px_,py_); O+=[(float(qd[j]),"pl",j) for j in range(8)]; O.sort(reverse=True); g=float(sm(t,s.t1,s.t2-s.t1)); lab=[]
        for _,w,i in O:
            if w=="sun": sun(c,sx,sy,62*sk,t,look=(.3*math.sin(t),-.1),glad=.6)
            elif w=="rock":
                r=float(s.mr[i]*mk[i])*(1-.35*float(mu[i])); a_,b_=float(mx[i]),float(my[i]); globe(c,s.rk[s.mk[i]],a_,b_,r,t*1.5+i,.2,i,None,0,1.25,.3); fr=min(1.,max(0.,(t-(s.mte[i]-.9))/.5)); r>7.5 and face(c,a_,b_,r,look=(.5*math.sin(t+i),0),mood=.6-1.5*fr,brow=fr,say=.8*fr,big=1+.3*fr)
            else:
                n,tx,a,R,col=PLN[i]; near_=[s.mte[q] for q in range(len(s.ma)) if s.mown[q]==i]; op=max([math.exp(-((t-v+.06)/.13)**2) for v in near_]+[0.]); r=R*(.34+.66*g)*float(qk[i])*(1+.05*op); a_,b_=float(qx[i]),float(qy[i])
                oa=1. if i==2 else 1-float(sm(z,.15,.5))
                if r<1 or a_+r*3<0 or a_-r*3>1920 or oa<=.01: continue
                oa<1 and c.saveLayerAlpha(None,int(255*oa))
                hurt=math.exp(-max(0.,t-s.t4)*1.3)*(t>=s.t4) if i==2 else 0.; fear=float(sm(t,s.t4-.55,.4))*(t<s.t4) if i==2 else 0.; ring=lambda f: [c.save(),c.translate(a_,b_),c.rotate(-16),c.scale(1,.30),c.clipRect(skia.Rect.MakeLTRB(-r*3,0 if f else -r*9,r*3,r*9 if f else 0)),c.drawCircle(0,0,r*1.75,P("#E9D6A4",.85,r*.42)),c.drawCircle(0,0,r*2.12,P("#CDB27C",.8,r*.20)),c.restore()]
                i==5 and g>.5 and ring(False); globe(c,s.tx[tx],a_,b_,r,-t*.9+i,.2,0,None,0,1.08,.3,(0,0,0,0),(.30,.55,1.,.5) if i==2 else (0,0,0,0)); i==5 and g>.5 and ring(True)
                if r>7:
                    if op>.12: c.save(); c.clipRect(skia.Rect.MakeLTRB(a_-r*1.2,b_-r*1.2,a_+r*1.2,b_+r*.16)); face(c,a_,b_,r,look=(.4*math.sin(t*.8+i),0),mood=1.,brow=-.7); c.restore(); jaw(c,a_,b_,r,op)
                    else: face(c,a_,b_,r,look=(.8*fear+.45*math.sin(t*.8+i)*(1-fear),.3*fear),mood=.9-1.8*max(fear,hurt),brow=max(fear,hurt),say=max(fear*.5,hurt),big=1+.3*max(fear,hurt),blink=1. if (t+i*.7)%3.1<.11 and hurt<.1 else 0.)
                oa<1 and c.restore(); lab.append((i,a_,b_,r))
        dust(al&~far); a=float(sm(t,s.t2-.05,.3))*(1-z)
        if a>.02:
            for i,x_,y_,r in lab: f=30 if r<34 else 36; pill(c,PLN[i][0],x_,y_+r+f*1.25,f,"#FFFFFF",a)
        if t>s.t3: s.leftovers(c,t,cam,float(qk[2])*27,float(qx[2]),float(qy[2]),z)
        e=float(sm(t,s.t0+.1,.3))*(1-float(sm(t,s.t3+.15,.35))); text(c,"THIS REALLY HAPPENED",36,60,28,CYAN,e,800,"l"); text(c,"4.5 BILLION YEARS AGO",34,108,50,"#FFFFFF",e,900,"l")
        v=(t-s.t1)/(s.t2-s.t1); v=min(1.,max(0.,v)); n=None if v<=0 else int(round(8*10**(5.1*(1-v)**1.35))); A=1-z; f="BILLIONS" if n is None else f"{n:,}"; w=tw(f,84,900); w2=tw("LEFT",40,800); X=900-(w+14+w2)/2; text(c,f,X+w/2,86,84,GOLD,e*A,900); text(c,"LEFT",X+w+14+w2/2,84,40,"#FFFFFF",e*A,800)
    def leftovers(s,c,t,cam,R,x,y,z):
        """a planet as big as Mars hits the young Earth; the Moon grows out of the pieces"""
        K=R/22.; hx,hy=x+R*.72,y-R*.52; T=s.t4
        if t<T:      # Theia comes from the upper right
            u=min(1.,max(0.,(t-(T-.95))/.95)); q=1-u**1.5; X,Y=hx+520*q*K/6.,hy-250*q*K/6.; r=12.*K; X+=r*.9*.72; Y-=r*.9*.52; globe(c,s.rk[0],X,Y,r,t*3,.2,0,None,0,1.15,.3); face(c,X,Y,r,look=(-.8,-.5),mood=-1.,brow=-1.,say=.9,big=1.35); u>.05 and pill(c,"Theia",X,Y-r-16,36,"#FFFFFF",min(1.,(u-.05)*6)*min(1.,(1-u)*8)); return
        v=t-T; th=lambda t_: -.55+1.15*(t_-T); md=70*K; mx,my=x+md*math.cos(th(t)),y+md*.30*math.sin(th(t)); gr=float(sm(t,T+.35,max(.3,s.t5-T-.15))); behind=math.sin(th(t))<0
        rg=np.random.default_rng(3); n=150; w0=rg.normal(-.62,.38,n); sp=rg.uniform(.5,1.3,n); sz=rg.uniform(.35,1.5,n)*K; dl=rg.uniform(.45,1.25,n); u=np.minimum(1,v/.55); rr_=(R+(md-R)*sp*(1-(1-u)**2)); w=-.55+w0*(.3+.9*u)+1.15*v*(1.25-.35*sp); px1,py1=x+rr_*np.cos(w),y+rr_*np.sin(w)*(.9-.6*u); eat=np.clip((v-dl)/.35,0,1)**1.5; px1,py1=px1+(mx-px1)*eat,py1+(my-py1)*eat
        for i in range(n):
            if eat[i]<1: c.drawCircle(float(px1[i]),float(py1[i]),float(sz[i])*(1-.5*float(eat[i])),P(("#FFB35C","#FF7A3C","#D9B48F","#9B8472")[i%4] if v<.6 else ("#D9B48F","#9B8472","#C9C2BA","#FFCF8A")[i%4],1.))
        v<.5 and c.drawCircle(hx,hy,R*(.25+2.6*v),P("#FFF3C8",.9*(1-v/.5)**2)); 0<v<.7 and c.drawCircle(x,y,R*(1.05+1.6*v),P("#FFFFFF",.6*(1-v/.7)**2,10*(1-v/.7)+1))
        if gr>.02: r=7.6*K*gr; globe(c,s.moon,mx,my,r,.3,.1,0,None,0,1.25,.3); r>8 and face(c,mx,my,r,look=(-.6,0),mood=1.,big=1.05); pill(c,"Moon",mx,my+r+44,38,GOLD,min(1.,gr*1.5))
