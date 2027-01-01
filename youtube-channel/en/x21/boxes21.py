"""x21: the boxes. Every box is one run of the physics of b3/pour.py (the same as in the Shorts), drawn into a place of the wide picture. Also the faces of the boxes, the card with the counter, the list of all rounds."""
import words
from kit import *
import tiles as TL,board as BO,lands as LA
from pours import PO
from seesaw import hx,lin_
LN=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear); WD21=os.environ["WORK"]; PEO=json.load(open(HK+"/../x19/people.json"))
NM=json.load(open(HK+"/../b3/names.json")) if os.path.exists(HK+"/../b3/names.json") else {}
def nice(c): return SN9[IX9[c]] if c in IX9 else c
def deep(c,k): return tuple(int(v) for v in hx(c)) if k is None else None
# name on the picture, short name for the list, skin of the ground, sky (three colors), flag on the ground, face (share of the width and height of the outline, radius), voice
B21=dict(
 italy=("ITALY","Italy",None,("#3DB877","#12724A","#06301F"),"it",(.28,.17,74),"I"),
 texas=("TEXAS","Texas",None,("#F0934A","#A8481C","#43170A"),"texas",(.56,.45,150),"T"),
 greenland=("GREENLAND","Greenland","ice",("#8FD6F2","#3A86B8","#0F3350"),None,(.47,.42,128),"N"),
 aus=("AUSTRALIA","Australia",None,("#9A6BFF","#5330B8","#1D0F4E"),"au",(.50,.44,120),None),
 usa=("THE USA","USA",None,("#9A6BFF","#5330B8","#1D0F4E"),"us",(.47,.46,120),None),
 russia=("RUSSIA","Russia",None,("#5C93FF","#2049B0","#0A1A4C"),"ru",(.44,.56,130),None),
 africa=("AFRICA","Africa","sand",("#FFC75A","#C4761A","#4F2807"),None,(.47,.30,150),"A"),
 moon=("THE MOON","The Moon","moon",("#26305E","#121839","#050818"),None,(.50,.47,210),"O"),
 atlantic=("THE ATLANTIC","Atlantic","sea",("#34B7C6","#0E6C86","#042B3C"),None,(.47,.33,120),None),
 mars=("MARS","Mars","mars",("#5A2235","#2A1027","#0A050F"),None,(.50,.47,210),None),
 pacific=("THE PACIFIC","Pacific","sea",("#3E8BFF","#1440A6","#05154A"),None,(.47,.47,200),"P"))
RO21=["italy","texas","greenland","race","russia","africa","moon","atlantic","mars","pacific"]      # the ten rounds
ON=("moon","mars"); BXC=(985.,566.); BXM=(1120.,792.)
def fitq(c,tx,x,y,sz,w,col,a=1.,out=14,weight=900): f=fit(tx,sz,weight,w); text(c,tx,x,y,f,col,a,weight,out=out); return f
_BGS={}
def sky21(c,t,cols,x=985.,y=560.,stars=False,a=1.):
    """a bright middle, darker outside, sixteen slow rays"""
    k=(cols,x,y,stars)
    if k not in _BGS:
        if len(_BGS)>5: _BGS.pop(next(iter(_BGS)))
        q=surf(960,540); g=q.getCanvas(); g.scale(.5,.5); g.drawRect(skia.Rect.MakeWH(1920,1080),skia.Paint(Shader=skia.GradientShader.MakeRadial((x,y),1250,[skia.Color(*hx(v)) for v in cols],[0,.5,1]))); _BGS[k]=q.makeImageSnapshot()
    p=skia.Paint(Alphaf=a); c.drawImageRect(_BGS[k],skia.Rect.MakeWH(1920,1080),LN,p)
    z=skia.Path()
    for i in range(14): w=2*PI*i/14+t*.035; z.moveTo(x,y); z.lineTo(x+2300*math.cos(w),y+2300*math.sin(w)); z.lineTo(x+2300*math.cos(w+PI/14),y+2300*math.sin(w+PI/14)); z.close()
    c.drawPath(z,P("#FFFFFF",(.03 if stars else .055)*a))
    if stars:
        g=np.random.default_rng(3)
        for X,Y,r,b,f in zip(g.uniform(0,1920,230),g.uniform(0,1080,230),.8+2.1*g.random(230)**3,.25+.6*g.random(230),g.uniform(0,6.3,230)): c.drawCircle(float(X),float(Y),float(r),P("#FFFFFF",float(b*a*(.7+.3*math.sin(1.6*t+f)))))
class Box:
    """one box and everything that falls into it. at = middle on the picture, mx = largest width and height"""
    def __init__(s,name,at=BXC,mx=BXM):
        s.n=name; e=PO[words.BOX[name]]; z=np.load(f"{WD21}/pour/{words.BOX[name]}.npz",allow_pickle=True); s.code=[str(c) for c in z["code"]]; s.T=np.array(z["drop"],float); s.A=z["A"]; s.P0=np.array(z["P0"],float); s.full,s.open,s.end=(float(z[k]) for k in("full","open","end")); s.shk=[float(x) for x in z["shakes"]]; s.by=int(z["byarea"]); s.N=len(s.code); s.at=at
        import pour; r=pour.wall(e); s.k0=e["k"]; lo,hi=r.min(0),r.max(0); q=min(mx[0]/(hi[0]-lo[0]),mx[1]/(hi[1]-lo[1])); s.q=q; m=(lo+hi)/2; s.off=(at[0]-float(m[0])*q,at[1]-float(m[1])*q); s.ring=r*q+np.array(s.off); s.path=skia.Path(); s.path.addPoly([skia.Point(float(a),float(b)) for a,b in s.ring],True); s.bb=s.path.getBounds(); s._im=None; s._art=None; s.kind=B21[name]; s.skin=s.kind[2]
    @property
    def art(s):
        if s._art is None: s._art=[TL.Art(c,s.k0*s.q) for c in s.code]
        return s._art
    def ims(s):
        """ground and edge as pictures, drawn once"""
        if s._im is None:
            b=s.bb.makeOutset(46,46); k=4/3; w,h=int(b.width()*k)+2,int(b.height()*k)+2; _,_,skin,cols,fl,_,_=s.kind; o=[]
            for part in(0,1):
                q=surf(w,h); c=q.getCanvas(); c.clear(0); c.scale(k,k); c.translate(-b.left(),-b.top())
                if part==0:
                    c.save(); c.translate(0,16); c.drawPath(s.path,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(0,0,.05,.55),MaskFilter=blur(15))); c.restore(); d=[int(.16*v) for v in hx(cols[1])]; c.drawPath(s.path,skia.Paint(AntiAlias=True,Color=skia.Color(*[int(.55*x+y) for x,y in zip(d,(3,5,16))])))
                    if fl: im=BO.flag(TL.ALT.get(fl,fl)); p=skia.Paint(AntiAlias=True,Shader=BO.sheet(im,(s.bb.left(),s.bb.top(),s.bb.right(),s.bb.bottom()),fl,None)); p.setAlphaf(.26); c.drawPath(s.path,p)
                    c.save(); c.clipPath(s.path,skia.ClipOp.kIntersect,True); ground21(c,s.bb,skin); c.restore()
                else: c.drawPath(s.path,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(1,.85,.35,.55),Style=skia.Paint.kStroke_Style,StrokeWidth=19,MaskFilter=blur(8.5))); c.drawPath(s.path,P("#0A1236",1,12)); c.drawPath(s.path,P("#FFFFFF",1,6.5))
                o.append(q.makeImageSnapshot())
            s._im=(o[0],o[1],b)
        return s._im
    def count(s,x): return int(np.searchsorted(s.T,x,side="right"))
    def wob(s,x):
        X=Y=0.
        for a in s.shk:
            u=x-a
            if 0<u<1.: w=max(0,min(1,u/.1,(1-u)/.2)); X+=-14*w*math.sin(2*PI*4.6*u); Y+=-9*w*max(0.,math.sin(2*PI*9.2*u))
        return X,Y
    def pose(s,i,x):
        """place and angle of tile i at second x of the physics, None before it is there"""
        q=min(len(s.A)-1.,max(0.,x*60)); f=int(q); g=min(len(s.A)-1,f+1); w=q-f; a=s.A[f,i]; b=s.A[g,i]
        if np.isnan(a[0]): return None
        return tuple(float(a[j]+(b[j]-a[j])*w) for j in range(3))
    def draw(s,c,x,ground=1,tiles=1,rim=1,only=None,a=1.):
        """the box at second x of the physics"""
        I=s.ims(); dx,dy=s.wob(x); c.save(); c.translate(dx,dy); k=s.q; lw=lambda A: min(1.5,.10*math.sqrt(A.km2)*A.k)
        if ground: c.drawImageRect(I[0],I[2],LN,skia.Paint(Alphaf=a))
        if callable(ground): ground(c)
        if tiles:
            last=s.count(x+.2); X0,Y0=s.off
            for i in range(last):
                T=s.T[i]; A=s.art[i]; n=.20 if A.R>7 else .12; p=s.pose(i,x) if x>=T else None
                if p is None:
                    if x<T-n: continue
                    u=min(1.,(x-T+n)/n); z=1+1.5*(1-u)**2; b=s.P0[i]; c.save(); c.translate(X0+b[0]*k,Y0+b[1]*k-50*(1-u)); c.rotate(math.degrees(b[2])); c.scale(z,z); A.draw(c,lw=lw(A),al=min(1,u*1.6)*a,turn=float(b[2])); c.restore()
                else:
                    X,Y,an=X0+p[0]*k,Y0+p[1]*k,p[2]
                    if Y<1200: c.save(); c.translate(X,Y); c.rotate(math.degrees(an)); A.draw(c,lw=lw(A),turn=an,al=a); u=x-T; u<.16 and c.drawPath(A.path,P("#FFFFFF",.75*(1-u/.16)*a)); c.restore()
        if rim: c.drawImageRect(I[1],I[2],LN,skia.Paint(Alphaf=a))
        c.restore()
    def eyes(s,c,t,x,say=0.,a=1.,mood=.8,look=None,**k):
        """the face on the ground; it looks up when it starts to rain countries"""
        fx,fy,r=s.kind[5]; z=s.q/ (BXM[1]/1020.) if s.n not in("aus","usa") else 1.; X=s.bb.left()+fx*s.bb.width(); Y=s.bb.top()+fy*s.bb.height(); rain=min(1.,max(0.,(x-.3)/.5)); c.save(); face(c,X,Y,r,look=look or (.25*math.sin(t*1.1),.9*rain+.1),mood=mood,say=max(say,.35*rain),brow=.55*rain,big=1.08+.18*rain,blink=1. if (t+.9)%3.3<.11 else 0.,al=a,**k); c.restore()
def ground21(c,b,k):
    """what the ground of a box is made of"""
    if not k: return
    A,B=dict(sea=("#1261AE","#062655"),moon=("#6B7080","#363A48"),mars=("#A04A28","#571F0E"),ice=("#5B93BE","#2D5A85"),sand=("#6E4A1E","#38230B"))[k]; c.drawRect(b,lin_(0,b.top(),0,b.bottom(),(A,B))); g=np.random.default_rng(5); f=min(b.width(),b.height())/1000.
    if k=="sea":
        for j,y in enumerate(np.arange(b.top(),b.bottom(),30)):
            for x in np.arange(b.left()-20+(j%2)*36,b.right(),72): z=skia.Path().moveTo(float(x),float(y)); z.quadTo(float(x+8),float(y-8),float(x+16),float(y)); z.quadTo(float(x+24),float(y-8),float(x+32),float(y)); c.drawPath(z,P("#9CD0FF",.14,2.6))
    if k in("moon","mars"):
        for _ in range(70): r=float(6+58*g.random()**3)*max(.35,f); x,y=float(g.uniform(b.left(),b.right())),float(g.uniform(b.top(),b.bottom())); c.drawCircle(x,y,r,P("#000000",.16)); c.drawCircle(x+r*.10,y+r*.12,r*.9,P("#FFFFFF",.05)); c.drawCircle(x,y,r,P("#FFFFFF",.10,2))
    if k=="ice":
        for _ in range(26):
            x,y=float(g.uniform(b.left(),b.right())),float(g.uniform(b.top(),b.bottom())); z=skia.Path().moveTo(x,y); w=float(g.uniform(0,6.28))
            for _ in range(5): w+=float(g.normal(0,.6)); x+=38*math.cos(w); y+=38*math.sin(w); z.lineTo(x,y)
            c.drawPath(z,P("#DDF1FF",.18,2.4))
class Clock:
    """second of the film → second of the physics of a box, and back"""
    def __init__(s,K): s.a=np.array([p[0] for p in K],float); s.x=np.array([p[1] for p in K],float)
    def phys(s,t): return float(np.interp(t,s.a,s.x)) if t>=s.a[0] else float(s.x[0]-(s.a[0]-t))
    def film(s,x):
        """first second of the film at which the physics reaches x"""
        i=int(np.searchsorted(s.x,x,side="left"))
        if i<=0: return float(s.a[0])
        if i>=len(s.x): return float(s.a[-1])
        d=s.x[i]-s.x[i-1]; return float(s.a[i] if d<=1e-9 else s.a[i-1]+(x-s.x[i-1])/d*(s.a[i]-s.a[i-1]))
CL={b:Clock(K) for b,K in T_["POUR"].items()}
for _b in("aus","usa"): CL[_b]=CL["race"]
SETS={b:[str(c) for c in np.load(f"{WD21}/pour/{s}.npz",allow_pickle=True)["code"]] for b,s in words.BOX.items()}
CNT={b:len(v) for b,v in SETS.items()}; MELT={b:int(np.load(f"{WD21}/pour/{s}.npz",allow_pickle=True)["byarea"]) for b,s in words.BOX.items()}
FIRST={}
for _b in("italy","texas","greenland","aus","usa","russia","africa","moon","atlantic","mars","pacific"):
    for _c in SETS[_b]: FIRST.setdefault(_c,"race" if _b in("aus","usa") else _b)
NEVER=[c for c in PEO if c not in FIRST]
GUTS=dict(italy="20",texas="100",greenland="ALL",race="AUSTRALIA",russia="ALL",africa="ALL",moon="ALL",atlantic="ALL",mars="ALL!",pacific="ALL!!")
