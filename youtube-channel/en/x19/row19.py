"""x19, the stage: a row of 195 flag balls, sorted from small to big; the crowd of every round rolls along and eats every country with fewer people. The balls are as large as the numbers of people, all sizes on the screen are true.
class Run: one round in lengths and seconds; class Row19: the pictures"""
import eaters19
from fabric import *
from lands19 import *
import data19 as D18, bisect, re
from parade import pchip
ROW=D18.ROW; AREA=D18.AREA; TH=D18.THINGS; MEAL=D18.MEAL; RK={q:math.sqrt(AREA[q]/PI) for q in ROW}; RT=[math.sqrt(z[3]/PI) for z in TH]; IXR=[IX9[q] for q in ROW]
NM18={q:UP9[IX9[q]] for q in ROW}; EX=620.
RN=["r1","r2","r3","r4","r5","r6","r7","r8","r9","r10"]; RSZ=[165,175,165,172,165,165,140,150,165,138]
SUBT=["Gut vs Math, this channel","Icon of the Seas","City Montessori School, Lucknow, India","Narendra Modi Stadium, Ahmedabad, India","Lady Gaga in Rio, May 3, 2025","Shinjuku Station, Tokyo","Steal a Brainrot, October 11, 2025","Jakarta, Indonesia","Roblox, every day, summer of 2025","MrBeast, December 2026","A piece as small as a fingertip"]
NUMT=["3","9,950","61,345","132,000","2.1 million","3.59 million","25,868,678","41.9 million","151.5 million","533 million","54,000,000,000"]
UNIT=["SUBSCRIBERS","PEOPLE ON BOARD","STUDENTS","SEATS","PEOPLE","PEOPLE EVERY DAY","PLAYERS AT ONCE","PEOPLE","PLAYERS A DAY","SUBSCRIBERS","BACTERIA"]
VOICE="UHEKYTVJBWL"; COLS={}
def many(v):
    """a number of people: all digits below ten million, millions above"""
    return f"{v:,.0f}" if v<1e7 else (f"{v/1e6:.1f} million" if v<1e8 else f"{v/1e6:,.0f} million") if v<2e9 else f"{v/1e9:,.0f} billion"
def short(v): return f"{v:,.0f}" if v<1e6 else f"{v/1e6:.2f} M" if v<1e7 else f"{v/1e6:.1f} M" if v<1e8 else f"{v/1e6:,.0f} M" if v<1e9 else f"{v/1e9:.2f} B"
def cols(q):
    """four colors of the flag, for the crumbs"""
    if q not in COLS:
        f=WF+"cols19.json"; d=json.load(open(f)) if os.path.exists(f) else {}
        if q not in d:
            for k in ROW:
                a=np.array(tilef(k).toarray())[...,:4]; p=a[::24,::24].reshape(-1,4); p=p[p[:,3]>200][:,[2,1,0]]//40; u,n=np.unique(p,axis=0,return_counts=True); o=np.argsort(-n)[:4]; d[k]=["#%02X%02X%02X"%tuple(min(255,int(v)*40+22) for v in u[i]) for i in o]
            json.dump(d,open(f,"w"))
        COLS.update(d)
    return COLS[q]
def eats(n):
    """[(second, country)] of round n (0 = the park)"""
    T=[x for k in(() if n==0 else ("r10a","r10b") if n==9 else (f"r{n+1}",)) for x in T_["EAT"][k][2]]; assert len(T)==len(MEAL[n]),(n,len(T),len(MEAL[n])); return list(zip(T,MEAL[n]))
class Run:
    """codes: everybody who stands in the row, the first one at kilometer 0; ch: [(second, country)]; t0…t1; old: number of the thing that is eaten at the beginning; bonk: (second, country)"""
    def __init__(s,n,codes,ch,t0,t1,old=None,bonk=None,rs=170.,tc=1.0,drop=0.,start=None):
        R=s.R=RT[n]; s.n,s.codes,s.ch,s.t0,s.t1,s.old,s.rs,s.drop=n,codes,ch,t0,t1,old,rs,drop; s.px=rs/R; s.r={q:RK[q] for q in codes}; x=0.; s.x={codes[0]:0.}
        for a,b in zip(codes,codes[1:]): x+=2*math.sqrt(s.r[a]*s.r[b])+.10*(s.r[a]+s.r[b]); s.x[b]=x
        s.time={q:a for a,q in ch}; r0=s.r[codes[0]]; last=ch[-1][0]; nx=codes[len(ch)] if len(codes)>len(ch) else None; s.nx=nx; K=[]; off=(EX+1.6*rs)/s.px
        if old is not None: Ro=RT[old]; s.ro=Ro; s.eo=-(2*math.sqrt(r0*Ro))-.55*Ro; s.tc=t0+tc; Ec=s.eo+Ro-R; K=[(t0+.12,Ec-off),(s.tc,Ec)]
        else: s.tc=None; Ec=-r0-.8*R-R if start is None else start; K=[(t0-.5,Ec)]
        ft=ch[0][0]; K.append((ft-.50,Ec+(.001*R if K[-1][0]<ft-.5 else 0.))); P0=Ec
        for j,(a,q) in enumerate(ch):
            p=s.x[q]+s.r[q]-R; gap=a-(ch[j-1][0] if j else ft-9)
            if j and gap>.9: K+=[(ch[j-1][0]+.20,P0+.02*R),(a-.40,P0+.021*R)]
            K.append((a,max(p,K[-1][1]+1e-6*R))); P0=K[-1][1]
        s.bonk=bonk[0] if bonk else last+.62; s.soft=bonk is None; s.saved=bonk[1] if bonk else None; tb=s.bonk
        if nx: Eb=s.x[nx]-2*math.sqrt(s.r[nx]*R); K+=([(last+.20,P0+.02*R),(tb-.34,P0+.021*R)] if tb-last>.9 else [])+[(tb,Eb)]; z=.55 if bonk else .30; s.end=Eb-.55*R; K+=[(tb+.36,Eb-z*R),(tb+.9,s.end),(max(t1+2,tb+1.5),s.end)]
        else: s.end=P0+.1*R; K+=[(last+.5,s.end),(max(t1+2,last+2),s.end)]
        k=[K[0]]
        for a,b in K[1:]:
            if a>k[-1][0]+1e-3: k.append((a,b))
        f=pchip([a for a,_ in k],[b for _,b in k]); s.T0=t0-.3; s.T1=t1+1.2; tt=np.arange(s.T0,s.T1,1/120); s.E=f(tt); cam=np.array(s.E)
        if old is not None: cam=np.maximum(cam,Ec)                                                             # the camera waits where the first meal is
        m=24; w=np.exp(-.5*(np.arange(-m,m+1)/9.)**2); w/=w.sum(); s.C=np.convolve(np.pad(cam,m,mode="edge"),w,"valid"); s.cl=sorted(([s.tc] if s.tc else [])+[a for a,_ in ch]); s.prev=None; s.count=[a for a,_ in ch]; s.f=f
    def _a(s,A,t): u=min(max((t-s.T0)*120,0.),len(A)-1.001); i=int(u); return float(A[i]+(A[i+1]-A[i])*(u-i))
    def view(s,t):
        """(kilometer at the place of the hungry thing, pixels per kilometer); in the beginning the camera comes from the round before"""
        C=s._a(s.C,t); px=s.px; p=s.prev; u=ease((t-s.t0-.02)/.95)
        if p is not None and u<1.:
            C0=p.end-p.x[s.codes[0]]; p0=p.px; q=math.exp(math.log(p0)+(math.log(px)-math.log(p0))*u); g=(1/q-1/px)/(1/p0-1/px) if abs(p0/px-1)>1e-3 else 1-u; return C+(C0-C)*g,q
        return C,px
    def mouth(s,t):
        L=s.cl; j=bisect.bisect_right(L,t); p=L[j-1] if j else -99.; q=L[j] if j<len(L) else 1e9
        if q>1e8 or t<q-.44: return .22*abs(math.sin((t-p)*13))*math.exp(-2.6*(t-p)) if t-p<1.6 else 0.
        d=q-p; a=max(p+.02,q-.42); b=a+min(.26,.42*d); k=min(.055,.33*d); return 1.08*ease((t-a)/max(.02,b-a))*(1-ease((t-(q-k))/k))
    def near(s,t):
        """seconds since the last bite, seconds until the next one"""
        L=s.cl; j=bisect.bisect_right(L,t); return (t-L[j-1] if j else 99.),(L[j]-t if j<len(L) else 99.)
def crumb18(c,x,y,r,col,rot): c.save(); c.translate(x,y); c.rotate(rot); c.drawRoundRect(skia.Rect.MakeXYWH(-r,-.7*r,2*r,1.4*r),.4*r,.4*r,P(col)); c.restore()
NUM=[("one hundred ninety-five","195"),("nine thousand nine hundred fifty","9,950"),("five hundred seventeen","517"),("five hundred beds","500 beds"),("sixty-one thousand","61,000"),("one hundred thirty-two thousand","132,000"),("Three thousand","3,000"),("two point one million","2.1 million"),("thirty-three countries","33 countries"),("In twenty eighteen","In 2018"),("three point six million","3.6 million"),("twenty-six million","26 million"),("Sixty-four thousand","64,000"),("Forty-two million","42 million"),("twenty twenty-five","2025"),("one hundred fifty-one million","151 million"),("Five hundred thirty-three million","533 million"),("fifty-four billion","54 billion"),("eleven rounds","11 rounds"),("Eleven rounds","11 rounds"),("five times","5 times"),("January first","January 1"),("three subscribers","3 subscribers"),("six times","6 times")]
def digits(tx):
    for a,b in NUM: tx=tx.replace(a,b)
    return tx
class Row19(Fab):
    def setup(s):
        super().setup(); s.RUN=[None]; i=0
        for n in range(1,10):
            a,b=TS[RN[n]] if n!=6 else W("j1","Seventy",-.30),TE[RN[n]] if n!=6 else TE["quiz"]; bo=next(((t,q) for q,t in T_["BONK"].items() if a<=t<b),None); r=Run(n,ROW[i:],eats(n),a,b,n-1,bo,RSZ[n],tc=2.3 if n==1 else 1.0)
            if n>1: r.prev=s.RUN[-1]
            s.RUN.append(r); i+=len(MEAL[n])
        s.RUN[9].tend=W("n5","They",-.15)
        # Gut's countries: (second when he takes it, country, second when it is eaten)
        D_={q:a for r in s.RUN[1:] for a,q in r.ch}; D_["cn"],D_["in"]=T_["EAT"]["r11"][2]; s.PK=[(W("b3","Iceland"),"is",D_["is"]),(W("g6","Mongolia"),"mn",D_["mn"]),(W("h5","Australia"),"au",D_["au"]),(W("k5","Russia"),"ru",D_["ru"]),(W("m2","United"),"us",D_["us"]),(W("n5","India"),"in",D_["in"])]; s.DE=D_
    def pick(s,t): return next((p for p in reversed(s.PK) if t>=p[0]),None)
    # --- the row -------------------------------------------------------------------------------------------------------------
    def label(s,c,q,x,y,r,a=1.,area=True,col="#FFFFFF"):
        """the name over a ball, the size on the ground"""
        if r<15 or a<=0: return
        nm=NM18[q]; z=min(30.,2.02*r/(tw(nm,100,800)/100)); z=max(z,12.); text(c,nm,x,y-2*r-11,z,col,a,800,out=max(4.,z*.24)); area and r>50 and text(c,short(AREA[q]),x,G+27,min(24.,2.0*r/(tw(short(AREA[q]),100,800)/100)),"#FFFFFF",.92*a,800,out=4)
    def stage(s,c,t,r,names=True,area=True,eater={},hide=(),land=None,lum=1.,happy=None,say=None,jolt=0.):
        """one moment of round r: landscape, countries, the hungry thing, crumbs"""
        n=r.n; C,px=r.view(t); E=r._a(r.E,t); u=(t-r.t0)/.55; off=(C+r.R*6)*r.px; z0=land if land is not None else n
        if r.prev is not None and u<1.:
            draw(c,r.prev.n,(r.prev.end+r.prev.R*6)*r.prev.px,t); c.save(); w=2100*ease(u); c.clipPath(skia.Path().addPoly([skia.Point(-10,-10),skia.Point(w-130,-10),skia.Point(w,1090),skia.Point(-10,1090)],True),skia.ClipOp.kIntersect,True); draw(c,z0,off,t); c.restore(); c.drawLine(w-130,-10,w,1090,P("#FFFFFF",1-u,16))
        else: draw(c,z0,off,t)
        sc=lambda X: EX+(X-C)*px; dt,nx_=r.near(t); ba=t-r.bonk; bz=0<=ba<1.; M=[]; thud=math.exp(-7*(t-r.drop))*(t>=r.drop) if r.drop else 0.; landed=(t-r.tc) if r.tc else 9.
        for j,q in reversed(list(enumerate(r.codes))):
            if q in hide: continue
            x=sc(r.x[q]); R=r.r[q]*px
            if x-R>1990: continue
            T=r.time.get(q,1e9)
            if t>=T: continue
            i=IX9[q]; safe=T>1e8; iv=.2 if not j else T-(r.ch[j-1][0] if j<len(r.ch) else -9); w=min(.20,max(.09,1.25*iv))
            if T-w<t: M.append((q,i,x,R,(t-(T-w))/w)); continue
            if x+R<-60: continue
            d=x-R-(sc(E)+r.R*px); f=max(0.,min(1.,1.15-d/760.))*(1. if not safe else .30)*min(1.,max(0.,(t-r.t0-.5)*2.2) if r.prev or r.drop else 1.); hop=0.
            if 0<=landed<.5: hop=.10*R*abs(math.sin(landed*PI/.5))*(1-landed)
            if r.drop and 0<=t-r.drop<.5: hop=.16*R*abs(math.sin((t-r.drop)*PI/.5))
            y=G-R-hop; x+=1.6*math.sin(t*47+j)*f*min(1.,R/60); mood=.8; look=(-1.,.12); say_=0.
            if q==r.saved and ba>=0: sh=math.exp(-5*ba); x+=.16*R*sh*math.sin(ba*26+.8); f=0.; mood=1.; say_=.5*max(0.,math.sin(ba*9))*(ba<2.2); y-=.22*R*abs(math.sin(ba*5.4))*max(0.,1-max(0.,ba-.3)/2.4)*(ba>.3)
            elif safe and j and r.codes[j]==r.nx and r.soft and 0<=ba: x+=.05*R*math.exp(-6*ba)*math.sin(ba*24+.8); f=.1
            ball(c,i,x,y,R,t,face_=1,look=look,mood=mood,fear=f,say=say_,ex=lum); names and s.label(c,q,x,y+R if hop==0 else y+R,R,min(1.,max(0.,(t-r.t0-.55)*3.) if r.prev else 1.),area)
        # the hungry thing of the round before, until it is eaten itself
        xe=sc(E); R=r.R*px; m=r.mouth(t); hopp=.055*R*math.sin(PI*min(1.,dt/max(.01,dt+nx_)))*(dt+nx_<.9); sx=sy=1.; e=.07*math.exp(-15*dt)*(dt<1); sy-=e; sx+=e; y=G-R-hopp; rot=-5.*m+2.0*math.sin(t*2.1)*(nx_>1)
        if r.drop and t<r.drop: y-=1250*(1-max(0.,(t-r.drop+.55)/.55)**2)
        sy-=.24*thud*math.cos(22*(t-r.drop)) if r.drop else 0.; sx+=.20*thud*math.cos(22*(t-r.drop)) if r.drop else 0.
        if 0<=ba<1.2: k=(1. if not r.soft else .35)*math.exp(-6.5*ba)*math.cos(ba*27); sx-=.20*k; sy+=.14*k; rot+=(6. if not r.soft else 2.)*math.exp(-2.2*ba)*math.sin(ba*11)
        K=dict(look=(.9,.05) if nx_<2. or dt<.3 else (.55+.3*math.sin(t*.7),.10*math.sin(t*1.1)),m=m,rot=rot,sx=sx,sy=sy); v=VOICE[n]; lp=lips(t,v) if v!="." else 0.
        if lp>0 or (v!="." and talking(t,v)): K["say"]=lp; K["look"]=(.25,-.05)
        if 0<=ba<1.9 and not r.soft: K["look"]=(math.cos(ba*9),math.sin(ba*9)); K["fear"]=.5*(ba<1.5)
        K.update(eater); ky=R/100; oldx=sc(r.eo) if r.old is not None else 0.
        def prey(g):
            for q,i,X,Rq,u in sorted(M,key=lambda z:-z[4]):
                v_=u*u*(3-2*u) if u<1 else 1.; k=1+(min(1.,.44/(Rq/R))-1)*v_; Y=G-Rq; X2=X+(xe+.34*R-X)*v_; Y2=Y+(y+.02*R-Y)*v_; ball(g,i,(X2-xe)/ky,(Y2-y)/ky,Rq*k/ky,t,fear=1.,mood=-1.,look=(-1,.2),say=.9,roll=-2.2*v_)
            if r.tc and r.tc-.26<t<r.tc+.004: u=(t-r.tc+.26)/.26; v_=u*u; Ro=r.ro*px; k=1+(min(1.,.5/(Ro/R))-1)*v_; X2=oldx+(xe+.32*R-oldx)*v_; Y2=G-Ro+(y-(G-Ro))*v_; thing(g,r.old,(X2-xe)/ky,(Y2-y)/ky,Ro*k/ky,t,fear=1.,look=(-.8,.5),m=.5,rot=-60*v_)
        if r.tc and t<=r.tc-.26: Ro=r.ro*px; fr=min(1.,max(0.,(t-r.t0-.25)*4)); thing(c,r.old,oldx,G-Ro,Ro,t,fear=fr,look=(-.9*fr+.4,.3*fr),m=.35*fr,sx=1-.05*fr)
        c.drawOval(skia.Rect.MakeLTRB(xe-.62*R,G-5,xe+.62*R,G+9),P("#02040F",.35)); thing(c,n,xe,y,R,t,prey=prey,**K)
        s.crumbs(c,t,r,xe,y,R)
        if r.drop and 0<=t-r.drop<.6: s.dust(c,xe,G,(t-r.drop)/.6,R)
        if 0<=ba<.7: k=1. if not r.soft else .45; X=sc(r.x[r.nx])-r.r[r.nx]*px*.72 if r.nx else xe; s.pow_(c,(xe+R+X)/2-6,G-.9*min(R,(r.r[r.nx]*px if r.nx else R)),ba/.7,k)
        if 0<=ba<2. and not r.soft:
            for i in range(5): w=ba*7+i*1.257; star_(c,xe+.62*R*math.cos(w),y-1.08*R+.17*R*math.sin(w),.115*R,GOLD,min(1.,(2-ba)*2)*(.6+.4*math.sin(w)),w)
        return xe,y,R
    def dust(s,c,x,y,u,R): [c.drawCircle(x+sg*(R*.6+u*R*1.5*(.5+.5*a)),y-10-u*40*b,(16+26*b)*(1-.3*u),P("#FFFFFF",.65*(1-u))) for sg in(-1,1) for a,b in rnd(901,7,(0,1),(0,1))]
    def pow_(s,c,x,y,u,k=1.):
        a=min(1.,(1-u)*2.2); g=k*(1+.35*math.sin(min(1.,u*4)*PI)); star_(c,x,y,118*g,"#FFFFFF",a,.1,.62); star_(c,x,y,98*g,GOLD,a,.1,.62); k>.9 and (c.save(),c.translate(x,y),c.rotate(-9),text(c,"BONK!",0,18*g,52*g,"#C2261E",a,900),c.restore())
    def crumbs(s,c,t,r,x,y,R):
        for a,q in r.ch:
            u=t-a
            if not 0<=u<.75: continue
            k=cols(q); R0=r.r[q]/r.R
            for i,(v,w,z,g) in enumerate(rnd(7000+IX9[q],13,(.25,1.),(-.2,2.2),(.030,.075),(0,360))): V=R*(3.4+1.6*v); X=x+.55*R+V*v*math.cos(w)*u; Y=y+.05*R-V*.95*math.sin(w)*u+R*9.5*u*u; Y<G-3 and crumb18(c,X,Y,R*z*(.7+.6*R0),k[i%len(k)],g+u*700)
    # --- the words around it ---------------------------------------------------------------------------------------------------
    def title(s,c,t,n,t1,t2,end,x=880.):
        """ROUND 4 / ONE AIRPORT / its name and its size"""
        a=min(1.,(end-t)/.2)
        if t<t1 or a<=0: return
        big(c,f"ROUND {n+1}",x,48,40,t,t1,end,GOLD,out=9); f=fit(TH[n][1],104,900,860); big(c,TH[n][1],x,124,f,t,t2,end,"#FFFFFF",out=16); u=pop(t,t2+.45,.2,.15)
        if u>0: tx=f"{SUBT[n]}  ·  {NUMT[n]} {UNIT[n].lower()}"; z=fit(tx,35,800,1090); c.save(); c.translate(x,205); c.scale(u,u); w=tw(tx,z,800); rr(c,-w/2-22,-26,w+44,50,25,"#0A1030",.72*a); text(c,tx,0,z*.34,z,"#FFFFFF",a,800); c.restore()
    def medals(s,c,t,n,x0=1578.,y=40.,d=31.):
        """the eleven rounds: eaten ones, this one, and the secret ones"""
        rr(c,x0-26,y-25,10*d+52,50,25,"#0A1030",.66)
        for i in range(11):
            X=x0+i*d
            if i<=n: thing(c,i,X,y,12.5 if i<n else 15.5+1.2*math.sin(t*4),t,0.,hats=False,a=.55 if i<n else 1.)
            else: c.drawCircle(X,y,11,P("#3A4680")); text(c,"?",X,y+6.5,18,"#C9D2FF",1,900)
    def dash(s,c,t,left,eaten,total=None,a=1.,names=None,tt="EATEN IN THIS ROUND",lt="COUNTRIES LEFT"):
        """under the ground: Gut and Math, how many are left, and who was eaten in this round [(second, country)]"""
        x0,y0,x1,y1=372.,858.,1896.,1066.; rr(c,x0,y0,x1-x0,y1-y0,26,"#070C26",.80*a); rr(c,x0,y0,x1-x0,y1-y0,26,"#FFFFFF",.22*a,2.5); lt_=[z for z,_ in eaten if z<=t]; k=len(lt_); d=t-lt_[-1] if lt_ else 9.; g=1+.22*math.exp(-11*d)
        text(c,str(left-k),x0+118,y0+118,104*g,"#FFFFFF" if d>.12 else "#FF9AA4",a,900); text(c,lt,x0+118,y0+154,20,"#AFC0FF",a,800); b=(left-k)/195; rr(c,x0+28,y0+170,180,14,7,"#26305F",a); rr(c,x0+28,y0+170,max(8.,180*b),14,7,"#39D98A" if b>.5 else GOLD if b>.15 else RED,a); c.drawLine(x0+236,y0+20,x0+236,y1-20,P("#FFFFFF",.20*a,2)); n=total or len(eaten)
        if not n:
            xm=(x0+236+x1)/2; text(c,"ONLY TWO COUNTRIES ARE LEFT",xm,y0+34,24,GOLD,a,800)
            for q,nm,X in(("cn","CHINA",xm-320),("in","INDIA",xm+300)): cardf(c,q,X-90,y0+118,150,a,h=100,sh=False); text(c,nm,X+12+tw(nm,56,900)/2,y0+137,56,"#FFFFFF",a,900)
            return
        text(c,tt if k else "WHO IS EATEN NOW?",(x0+236+x1)/2,y0+32,22,GOLD if k else "#AFC0FF",a,800); nm=names if names is not None else (.27 if n<=17 else 0.); L=gridf(list(range(n)),(x0+256,y0+42,x1-16,y1-10),nm,.10 if n<30 else .07,row=(n+1)//2 if 12<n<20 else None,asp=.72)
        if n==1: L=[((x0+236+x1)/2,y0+104,150.)]
        for j,(z,q) in enumerate(eaten):
            X,Y,w=L[j]
            if t<z: rr(c,X-w/2,Y-w*.36,w,w*.72,w*.06,"#FFFFFF",.07*a); continue
            u=t-z; p=1+1.1*math.exp(-13*u); cardf(c,q,X,Y,w*p,a*min(1.,u*14+.3),h=w*.72*p,sh=False); nm and text(c,NM18[q],X,Y+w*.36+w*nm*.80,min(w*nm*.80,w*.99/(tw(NM18[q],100,800)/100)),"#FFFFFF",a*min(1.,u*6),800)
    def combo(s,c,t,r,x=1742.,y=190.):
        """how many has it eaten? grows with every bite"""
        k=sum(a<=t for a in r.count)
        if not k: return
        d=t-r.count[k-1]; z=min(1.,(getattr(r,"tend",r.t1)-t)/.2)
        if z<=0: return
        g=1+.30*math.exp(-10*d); c.save(); c.translate(x,y); c.rotate(-5); c.scale(g,g); text(c,str(k),0,52,150 if k<100 else 120,GOLD,z,900,out=20); c.restore(); text(c,"EATEN" if k>1 else "EATEN",x,y+92,34,"#FFFFFF",z,900,out=8)
    def saved(s,c,t,r,tx="SAVED!"):
        """the stamp over the first country that is too big"""
        if not r.saved or t<r.bonk+.30: return
        C,px=r.view(t); q=r.saved; x=EX+(r.x[q]-C)*px; R=r.r[q]*px; a=min(1.,(r.t1+.3-t)/.25); y=max(300.,G-2.2*R-96); big(c,tx,x,y,66,t,r.bonk+.30,r.t1+.3,GREEN,out=13,rot=-6)
    def talk(s,c,t,x0=372.,y=966.,w=1500.,sz=46,gk_={},mk_={},card=True):
        """Gut and Math in the corner; what they say stands beside them in large letters (for scenes without the board)"""
        s.crew(c,t,gk_=gk_,mk_=mk_,bub=False,card=card)
        for v,nm,col in(("G","GUT","#FF8A3C"),("M","MATH","#4D94FF")):
            q=talking(t,v,.02,.30)
            if q is None: continue
            P2=s.places(("say",q),lambda: [(a,digits(x)) for a,x in thoughts(q)]); j=max(0,sum(t>=p[0]-.06 for p in P2)-1); t0,tx=P2[j]; t1=P2[j+1][0]-.06 if j+1<len(P2) else Z_(q)+.30; g=min(1.,max(0.,(t-t0+.06)/.14)); a=max(0.,min(1.,(t1-t)/.15)); L=wrapf(tx,46).split("|"); z=min(sz,fit(max(L,key=len),sz,800,w-90)); ww=max(tw(k,z,800) for k in L)+76; h=len(L)*z*1.22+34; c.save(); c.translate(x0,y); c.scale(.9+.1*g,.9+.1*g); rr(c,0,-h/2,ww,h,26,"#FFFFFF",a); rr(c,0,-h/2,ww,h,26,col,a,5.); c.drawPath(skia.Path().moveTo(2,-20).lineTo(-26,-34).lineTo(2,10).close(),P("#FFFFFF",a)); rr(c,26,-h/2-19,tw(nm,24,900)+32,36,18,col,a); text(c,nm,42+tw(nm,24,900)/2,-h/2+8,24,"#FFFFFF",a,900); [text(c,k,38+tw(k,z,800)/2,-h/2+17+z*.95+i*z*1.22,z,"#15204A",a,800) for i,k in enumerate(L)]; c.restore()
    def crew(s,c,t,keys=(),mx=18,sz=33,gk_={},mk_={},only=None,by=846.,bub=True,card=True):
        """Gut and Math in the corner, over Gut's head the country he has chosen"""
        p=s.pick(t); K={}; G_=lips(t,"G")
        if p:
            q,z=p[1],p[2]; d=t-z
            if 0<=d<2.4: K=dict(mood=-1.,shock=min(1.,max(0.,1.6-d*.6)),look=(.7,.3))
            elif p[0]<=t<p[0]+1.2: K=dict(mood=1.,cheer=.8)
        K.update(gk_); K.setdefault("look",(.8,.25)); gut(c,96,1072,196,t,say=G_,**K); mth(c,258,1072,196,t,say=lips(t,"M"),**{"look":(.7,.25),**mk_})
        if p and card and not talking(t,"G",.02,.3) and not talking(t,"M",.02,.3): s.pickcard(c,t,p,*((96,812) if bub else (480,966)))
        for w,x in(("G",100.),("M",262.)) if bub else (): s.saynum(c,t,w,210.,x,by+18,sz,mx,keys)
    def pickcard(s,c,t,p,x,y,k=1.):
        a,q,z=p; u=pop(t,a,.25,.3)*k; out=t>=z
        if u<=0: return
        c.save(); c.translate(x,y); c.scale(u,u); rr(c,-82,-56,164,112,18,"#0A1030",.86); rr(c,-82,-56,164,112,18,RED if out else GOLD,1,4.); text(c,"GUT'S PICK",0,-34,17,"#FF9AA4" if out else GOLD,1,800); cardf(c,q,0,4,76,1.,dim=.5 if out else 0.,sh=False); text(c,NM18[q],0,48,min(18.,150/(tw(NM18[q],100,800)/100)),"#FFFFFF",1,800); out and cross(c,0,4,26,1.,9.); c.restore()
    def saynum(s,c,t,who_,xc,tipx,y,sz=33,mx=18,keys=(),x0=8.,**k):
        """what somebody says, in a bubble, with digits"""
        q=talking(t,who_,.02,.30)
        if q is None or q in keys: return
        P2=s.places(("say",q),lambda: [(a,digits(x)) for a,x in thoughts(q)]); j=max(0,sum(t>=p[0]-.06 for p in P2)-1); t0,tx=P2[j]; t1=P2[j+1][0]-.06 if j+1<len(P2) else Z_(q)+.30; u=t-t0+(.06 if j else 0.); g=min(1.,max(0.,u/.14)); g*=1+.18*math.sin(g*PI); bubf(c,wrapf(tx,max(mx,len(tx)/3.3)),xc,tipx,y,sz,max(0.,min(1.,(t1-t)/.15)),g,x0=x0,**k)
    def facts(s,c,t,x,y,w,rows,end,sz=40,col="#0A1030"):
        """a small board: rows [(second, flag code or number of a thing or None, words, number, color)]"""
        rows=sorted(rows,key=lambda z:z[0]); h=sz*1.62; n=sum(t>=z[0] for z in rows); a=min(1.,(end-t)/.2)
        if not n or a<=0: return
        u=pop(t,rows[0][0],.2,.1); H=h*len(rows)+20; c.save(); c.translate(x+w/2,y+H/2); c.scale(u,u); c.translate(-w/2,-H/2); rr(c,0,0,w,H,22,col,.90*a); rr(c,0,0,w,H,22,"#FFFFFF",.35*a,2.5)
        for j,(z,q,tx,num,k) in enumerate(rows):
            v=pop(t,z,.18,.15)
            if v<=0: continue
            Y=10+h*(j+.5); X=26
            if q is not None:
                if isinstance(q,str): cardf(c,q,X+sz*.62,Y,sz*1.24*v,a,sh=False)
                else: thing(c,q,X+sz*.62,Y,sz*.52*v,t,0.,hats=False,a=a)
                X+=sz*1.52
            nw=tw(num,sz*1.05,900) if num else 0; f=fit(tx,sz*.86,800,w-X-nw-44); text(c,tx,X+tw(tx,f,800)/2,Y+f*.35,f,"#E6ECFF",a*min(1.,v),800); num and text(c,num,w-24-nw/2,Y+sz*.37,sz*1.05*min(1.,v),k,a,900)
        c.restore()
    def itsays(s,c,t,r,xe,y,R,sz=46,mx=22):
        v=VOICE[r.n]
        if v==".": return
        q=talking(t,v,.02,.35)
        if q and r.t0-.1<=AT[q]<r.t1: s.saynum(c,t,v,xe+R+230,xe+.74*R,max(330.,y-.72*R),sz,mx,x0=EX+40)
    def round(s,c,t,n,extra=None,**k):
        """everything of a normal round"""
        r=s.RUN[n]; xe,y,R=s.stage(c,t,r,**k); q={1:"d1",2:"e1",3:"f1",4:"g1",5:"h1",6:"j1",7:"k1",8:"l1",9:"n1"}[n]; t1=W(q,"Round" if n!=6 else "Seventy",-.05); t2=W(q,{1:"One ship",2:"One school",3:"One stadium",4:"One concert",5:"One train",6:"On one",7:"One city",8:"One playground",9:"One YouTube"}[n],-.05)
        s.title(c,t,n,t1,t2,getattr(r,"tend",r.t1)); s.medals(c,t,n); s.combo(c,t,r); s.saved(c,t,r); extra and extra(c,t,r,xe,y,R); s.itsays(c,t,r,xe,y,R); s.dash(c,t,195-sum(len(e) for e in MEAL[:n]),r.ch); s.crew(c,t); return xe,y,R
