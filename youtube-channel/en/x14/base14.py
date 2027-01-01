"""x14, base: the Black Hole Diner. The flags (small, as waving cloth, under the magnifying glass), the table on which they lie, who is eaten when, the order cards and tickets, Bob with his bib, Gut the waiter, Math with the magnifying glass"""
import sys,os; H14=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H14,H14+"/../b3",H14+"/../sim",H14+"/../x04",H14+"/../x06"]
import words; from kit import *
from dishes14 import *
WX=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work")+"/x14/"; FE={k:frozenset(v) for k,v in json.load(open(H14+"/feat.json")).items()}; FX=[FE[q] for q in CC9]; EAT=[tuple(x) for x in T_["EAT"]]; BOX=(44,126,1322,1050); BOBX,BOBY=1634.,436.; FLY=.80
def who(*codes): return [IX9[q] for q in codes]
# --- pictures of the flags ------------------------------------------------------------------------------------------------
NEP=[(0,0),(392,243),(146,243),(376,478),(0,478)]      # the corners of Nepal's flag in the 640x480 drawing
_PI={}; _RG={}
def pic14(q):
    """the flag as a picture 1600 wide (Nepal: cut out along its own edge)"""
    if q not in _PI:
        im=skia.Image.open(WX+("rg/pyB.png" if q=="pyB" else f"fl/{q}.png"))
        if q=="np": s_=surf(1600,1200); g=s_.getCanvas(); g.clear(skia.ColorTRANSPARENT); p=skia.Path().moveTo(0,0); [p.lineTo(x*2.5,y*2.5) for x,y in NEP[1:]]; p.close(); g.clipPath(p,skia.ClipOp.kIntersect,True); g.drawImage(im,0,0); im=s_.makeImageSnapshot()
        _PI[q]=im.withDefaultMipmaps()
    return _PI[q]
_TI={}
def tile14(q):
    """the same 640 wide, for the table"""
    if q not in _TI:
        f=WX+f"t640/{q}.png"
        if not os.path.exists(f): os.makedirs(WX+"t640",exist_ok=True); s_=surf(640,480); g=s_.getCanvas(); g.clear(skia.ColorTRANSPARENT); g.drawImageRect(pic14(q),skia.Rect.MakeWH(640,480),SP); s_.makeImageSnapshot().save(f,skia.kPNG); _PI.pop(q,None)
        _TI[q]=skia.Image.open(f).makeRasterImage().withDefaultMipmaps()
    return _TI[q]
RG=json.load(open(WX+"regions.json")) if os.path.exists(WX+"regions.json") else []; REG={}      # details drawn again, larger: flag -> [(name, box in the 640x480 drawing)]
for n_,f_,x_,y_,w_,h_,_ in RG:
    if f_.endswith("rev.svg"): k_=480/660; REG.setdefault("pyB",[]).append((n_,((x_-160)*k_,y_*k_,w_*k_,h_*k_)))
    else: REG.setdefault(n_[:2],[]).append((n_,(x_,y_,w_,h_)))
REG["pyB"]=[q for q in REG.get("pyB",[]) if q[0]!="pyB"]
def reg14(n):
    if n not in _RG: _RG[n]=skia.Image.open(WX+f"rg/{n}.png").makeRasterImage().withDefaultMipmaps()
    return _RG[n]
def fdraw(c,q,a=1.):
    """the flag into 0..640 x 0..480, sharp at every size: where the camera is close, the larger drawings are laid over it"""
    M_=c.getTotalMatrix(); k=math.hypot(M_.getScaleX(),M_.getSkewY()); p=skia.Paint(Alphaf=a); c.drawImageRect(pic14(q),skia.Rect.MakeWH(640,480),SP,p)
    if k>2.0:
        for n,(x,y,w,h) in REG.get(q,[]):
            if not c.quickReject(skia.Rect.MakeXYWH(x,y,w,h)): c.drawImageRect(reg14(n),skia.Rect.MakeXYWH(x,y,w,h),SP,p)
_CL={}
def cloth(c,q,x,y,w,t,amp=.022,a=1.,rot=0.,sh=True,lum=1.):
    """a large flag that waves; middle at x,y; w wide"""
    if a<=0 or w<2: return
    h=w*.75
    if "e" not in _CL: e=skia.RuntimeEffect.MakeForShader("""uniform shader im; uniform float2 s; uniform float t; uniform float amp; uniform float lum;
half4 main(float2 p){ float u=p.x/s.x; float A=amp*s.y*(0.30+0.70*u); float f=u*6.6-t*3.9; float g=u*12.1-t*5.3+1.0+p.y/s.y*1.3; float y=p.y-A*(sin(f)+0.30*sin(g)); float l=(cos(f)+0.42*cos(g))*amp/0.022; float ed=clamp(min(min(p.x,s.x-p.x),min(y,s.y-y))+0.5,0.0,1.0);
  half4 k=im.eval(float2(clamp(p.x,0.5,s.x-0.5),clamp(y,0.5,s.y-0.5))); float m=(1.0-0.085*l)*lum; return half4(half3(min(k.rgb*m+0.030*max(0.0,-l)*k.a,half3(k.a))),k.a)*ed; }"""); _CL["e"]=getattr(e,"effect",e); assert _CL["e"] is not None
    im=pic14(q); m=skia.Matrix(); m.setScale(w/im.width(),h/im.height()); b=skia.RuntimeShaderBuilder(_CL["e"]); b.setChild("im",im.makeShader(skia.TileMode.kClamp,skia.TileMode.kClamp,SP,m)); b.setUniform("s",skia.V2(w,h)); b.setUniform("t",float(t%500)); b.setUniform("amp",float(amp)); b.setUniform("lum",float(lum))
    c.save(); c.translate(x,y); c.rotate(rot); c.translate(-w/2,-h/2)
    if sh and q!="np": c.drawRoundRect(skia.Rect.MakeXYWH(w*.012,h*.030,w,h),10,10,skia.Paint(Color4f=skia.Color4f(0,0,.05,.50*a),AntiAlias=True,MaskFilter=blur(w*.016)))
    p=skia.Paint(Shader=b.makeShader(),Alphaf=a); c.drawRect(skia.Rect.MakeLTRB(-2,-h*.06,w+2,h*1.06),p); c.restore()
def small14(c,i,x,y,w,a=1.,rot=0.,dim=0.,ring_=None,rw=3.,flip=1.,q=None,lum=1.):
    """a flag on the table, middle at x,y; w wide; dim 0…1 darker; ring_: color of a frame; flip: width of a card that is turned"""
    if a<=0 or w<1.5: return
    h=w*.75; q=q or CC9[i]; c.save(); c.translate(x,y); rot and c.rotate(rot); flip!=1 and c.scale(flip,1); r=skia.Rect.MakeLTRB(-w/2,-h/2,w/2,h/2); d=max(1.,w*.022); ce=max(1.2,w*.05)
    if q!="np": c.drawRoundRect(skia.Rect.MakeLTRB(-w/2+d,-h/2+d*2.2,w/2+d,h/2+d*2.2),ce,ce,P("#02040F",.45*a))
    ring_ and q!="np" and c.drawRoundRect(skia.Rect.MakeLTRB(-w/2-rw,-h/2-rw,w/2+rw,h/2+rw),ce+rw,ce+rw,P(ring_,a))
    if q!="np": c.save(); c.clipRRect(skia.RRect.MakeRectXY(r,ce,ce),skia.ClipOp.kIntersect,True)
    p=skia.Paint(Alphaf=a,AntiAlias=True); v=1-.72*dim; v!=1 and p.setColorFilter(skia.ColorFilters.Blend(skia.Color4f(v*.94,v*.96,min(1.,v*1.10),1.).toColor(),skia.BlendMode.kModulate)); c.drawImageRect(tile14(q),r,SP,p); q!="np" and c.restore(); q!="np" and not ring_ and c.drawRoundRect(r,ce,ce,P("#FFFFFF",.38*a*(1-dim),max(.8,w*.010))); q=="np" and ring_ and c.drawPath(nep14(-w/2,-h/2,w/640),P(ring_,a,rw*1.3)); c.restore()
def nep14(x,y,k): p=skia.Path().moveTo(x,y); [p.lineTo(x+a*k,y+b*k) for a,b in NEP[1:]]; p.close(); return p
def glass14(c,X,Y,R,rot=40.,a=1.,k=1.):
    """the rim and the handle of a magnifying glass"""
    c.save(); c.translate(X,Y); c.scale(k,k); c.save(); c.rotate(rot); rr(c,-R*.085,R*1.03,R*.17,R*.26,R*.04,"#C9D4EA",a); c.drawRoundRect(skia.Rect.MakeXYWH(-R*.115,R*1.25,R*.23,R*.80),R*.11,R*.11,lg(-R*.115,0,R*.115,0,("#FF9A4A",0),("#D9541E",.55),("#8E2F12",1))); rr(c,-R*.115,R*1.25,R*.23,R*.80,R*.11,"#3A1204",.9*a,R*.022); c.restore(); c.drawCircle(0,0,R*1.03,P("#0B1230",a,R*.145)); c.drawCircle(0,0,R*1.03,P("#DCE6FA",a,R*.100)); c.drawCircle(0,-R*.012,R*1.045,P("#FFFFFF",.8*a,R*.022)); c.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(-R*.84,-R*.84,R*.84,R*.84),198,52),P("#FFFFFF",.38*a,R*.045)); c.restore()
def lens14(c,q,cx,cy,half,X,Y,R,rot=40.,k=1.,a=1.,bg="#0B1230",zoom=1.):
    """what lies around cx,cy of flag q (drawing 640x480), seen through a magnifying glass at X,Y"""
    if k<=0.02: return
    c.save(); c.translate(X,Y); c.scale(k,k); z=skia.Path().addCircle(0,0,R); c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True); c.drawCircle(0,0,R,P(bg)); s_=R/half*zoom; c.scale(s_,s_); c.translate(-cx,-cy); fdraw(c,q); c.restore(); c.drawCircle(0,0,R,skia.Paint(AntiAlias=True,Shader=rad(0,0,R,(("#000018",0,0),("#000018",0,.82),("#000018",.34,1))))); c.restore(); glass14(c,X,Y,R,rot,a,k)
# --- who is eaten when ----------------------------------------------------------------------------------------------------
LEFT=[list(ALPH9)]; GONE=[]; DIE14=[1e9]*N9; RK14=[0]*N9
for d_,a_,b_ in EAT: L_=LEFT[-1]; GONE.append([i for i in L_ if d_ in FX[i]]); LEFT.append([i for i in L_ if d_ not in FX[i]])
assert [len(x) for x in LEFT]==[195,171,157,149,132,120,75,71,19,8,1] and SN9[LEFT[-1][0]]=="Jamaica",[len(x) for x in LEFT]
def grid14(L,box,names=0.,gap=.07,row=None):
    """a place for every flag of L: i -> (x,y,w); names = room for the name below, in widths of a flag"""
    x0,y0,x1,y1=box; n=len(L); best=(0,)
    for k in range(1,n+1):
        r=-(-n//k); cw,ch=(x1-x0)/k,(y1-y0)/r; w=min(cw*(1-gap),(ch-cw*gap)/(.75+names))
        if w>best[0]*1.0001 and (row is None or k==row): best=(w,k,r,cw,ch)
    w,k,r,cw,ch=best; ch=min(ch,w*(.75+names)*1.30); cw=min(cw,w*1.35); oy=(y1-y0-ch*r)/2; o={}
    for j,i in enumerate(L): a,b=divmod(j,k); m=k if a<r-1 else n-k*(r-1); ox=(x1-x0-cw*m)/2; o[i]=(x0+ox+(b+.5)*cw,y0+oy+(a+.5)*ch-w*names/2,w)
    return o
class Wall:
    """flags that lie on the table: keys = [(second, flags, box, room for names)]; at every second they move to their new places; meals = [(flags, from, to)]; mouth(t) = where they fly"""
    def __init__(s,keys,meals=(),mouth=None,mv=.95,seed=1,order=None):
        s.K=[(t,grid14(L,box,nm),nm) for t,L,box,nm in keys]; s.mv=mv; s.mouth=mouth or (lambda t:(BOBX,BOBY+40)); s.die={}; rg=np.random.default_rng(seed); s.sw={i:(rg.uniform(.5,1.)*(1 if rg.random()<.5 else -1),rg.uniform(200,620)) for i in range(N9)}
        for M,a,b in meals:
            G=next((g for t,g,_ in reversed(s.K) if t<=a+.01 and all(i in g for i in M)),None); O=sorted(M,key=lambda i:(s.mouth(a)[0]-G[i][0])+.35*abs(G[i][1]-s.mouth(a)[1])+rg.uniform(0,420)) if order is None else [i for i in order if i in M]; n=len(O)
            for j,i in enumerate(O): s.die[i]=a+(b-a-FLY)*(j/max(1,n-1) if n>1 else .5)
    def place(s,i,t):
        k=max(0,sum(t>=q[0] for q in s.K)-1); g=s.K[k][1]
        if i not in g: return None
        p=g[i]; nm=s.K[k][2]
        if k>0 and i in s.K[k-1][1]:
            v=(t-s.K[k][0]-.12*(p[0]/1920))/s.mv
            if v<1: u=ease(v); q=s.K[k-1][1][i]; p=tuple(q[j]+(p[j]-q[j])*u for j in range(3)); nm=s.K[k-1][2]+(nm-s.K[k-1][2])*u if min(nm,s.K[k-1][2])>0 else (nm*u if nm else s.K[k-1][2]*(1-u))
        return (*p,nm)
    def alive(s,t,L): return sum(1 for i in L if t<s.die.get(i,1e9)+FLY*.92)
    def draw(s,c,t,L,hit=None,dim=0.,ring_=GOLD,only=None,name=True,al=1.,skip=()):
        """hit(i) -> 0…1: how much flag i stands out; dim: how dark the others are"""
        fly=[]
        for i in L:
            if i in skip or (only and i not in only): continue
            d=s.die.get(i,1e9)
            if t>=d+FLY: continue
            p=s.place(i,t)
            if p is None: continue
            if t>=d: fly.append((d,i,p)); continue
            x,y,w,nm=p; h=hit(i,t) if hit else 0.; z=1+.13*h*(1 if h<=1 else 1); z+=.30*max(0.,h-1); j=min(1.,max(0.,(t-d+.25)/.25)) if d<1e8 else 0.
            j and (x:=x+2.2*math.sin(t*60+i)*j); small14(c,i,x,y,w*z,al,0,dim*(1-min(1.,h)),ring_ if h>.5 else None,max(2.,w*.035))
            if name and nm>.02 and w>40: f=fit(UP9[i],min(w*.16,w*nm*.80),800,w*1.10); text(c,UP9[i],x,y+w*z*.375+f*1.12,f,"#FFFFFF" if h<.5 else ring_,al*(1-.55*dim*(1-min(1.,h)))*min(1.,nm/.1),800)
        for d,i,(x,y,w,nm) in sorted(fly):
            u=min(1.,max(0.,(t-d)/FLY)); mx,my=s.mouth(t); v=u*u*(1.6-.6*u); k,A=s.sw[i]; dx,dy=mx-x,my-y; L_=max(1.,math.hypot(dx,dy)); e_=math.sin(PI*min(1.,u*1.02))*(1-.35*u); X=x+dx*v-dy/L_*k*A*.42*e_; Y=y+dy*v+dx/L_*k*A*.42*e_; z=(1.13+.35*math.sin(PI*min(1,u*1.6))*(u<.6))*(1-v)**.55+.02; small14(c,i,X,Y,w*z,al*min(1.,(1-u)/.06),k*540*u*u,0.,ring_ if u<.25 else None,max(2.,w*.035))
# --- the table, the tickets -----------------------------------------------------------------------------------------------
def checks(c,x0,y0,x1,y1,k0="#141D55",k1="#1C2A70",g=46.):
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0,y0,x1,y1),34,34),skia.ClipOp.kIntersect,True); c.drawColor(C4(k0)); n,m=int((x1-x0)/g)+1,int((y1-y0)/g)+1
    for i in range(n):
        for j in range(m): (i+j)%2==0 and c.drawRect(skia.Rect.MakeXYWH(x0+i*g,y0+j*g,g,g),P(k1))
    for i in range(n): c.drawLine(x0+i*g,y0,x0+i*g,y1,P("#31429A",.28,1.))
    for j in range(m): c.drawLine(x0,y0+j*g,x1,y0+j*g,P("#31429A",.28,1.))
    c.drawPaint(skia.Paint(Shader=rad((x0+x1)/2,(y0+y1)/2,900,(("#4D66D8",.20,0),("#4D66D8",.05,.55),("#02040F",.42,1))))); c.restore()
def ticket(c,k,x,y,w,num=None,a=1.,rot=0.,new=0.):
    """an order slip: the dish and how many flags it has cost"""
    h=w*.86; c.save(); c.translate(x,y); c.rotate(rot); z=1+.25*new; c.scale(z,z); rr(c,-w/2+3,-4,w,h+5,7,"#02040F",.45*a); p=skia.Path().moveTo(-w/2,0).lineTo(w/2,0).lineTo(w/2,h); n=8; [p.lineTo(w/2-w*(i+.5)/n,h+(w*.05)) or p.lineTo(w/2-w*(i+1)/n,h) for i in range(n)]; p.close(); c.drawPath(p,P("#FFF6E2",a)); icon(c,k,0,h*.385,w*.60,a); num and text(c,num,0,h*.93,w*.235,"#D8281C",a,900); c.restore()
def rail(c,x0,x1,y): rr(c,x0,y-9,x1-x0,18,9,"#0A1030",.9); c.drawRoundRect(skia.Rect.MakeXYWH(x0+2,y-6,x1-x0-4,12),6,6,lg(0,y-6,0,y+6,("#F4F8FF",0),("#9FB0D8",.5),("#5D6C9C",1)))
def order(c,t,k,t0,tm,t1,slot,qm=False,size=1.,at=(685,545)):
    """the card with the dish: it comes at t0, at tm it says what the dish means, at t1 it flies to its slot on the rail"""
    if not t0<=t<t1+.45: return
    u=ease((t-t1)/.45); g=pop(t,t0,.26,.30)*(1-u*.90); X,Y=at[0]+(slot[0]-at[0])*u,at[1]+(slot[1]+45-at[1])*u-110*math.sin(PI*u); m=pop(t,tm,.24,.35); a=1. if u<.75 else max(0.,(1-u)/.25); c.save(); c.translate(X,Y); c.scale(g*size,g*size); w,h=900,430; rr(c,-w/2+8,-h/2+14,w,h,40,"#02040F",.55*a); rr(c,-w/2,-h/2,w,h,40,"#FFF6E2",a); rr(c,-w/2+14,-h/2+14,w-28,h-28,30,"#D8281C",.8*a,4.)
    dish(c,k,-w/2+222,0,330*(1+.02*math.sin(t*5)),3*math.sin(t*2.4),a); x=176; f=fit(NAMES[k],66,900,420); text(c,NAMES[k],x,-46 if m>0 or qm else 22,f,"#1A1030",a,900)
    if m>0: c.save(); c.translate(x,72); c.scale(m,m); q=MEANS[k]; f2=fit(q,100,900,350); wt=tw(q,f2,900); col={"#FFFFFF":"#FFFFFF"}.get(COLR[k],COLR[k]); rr(c,-wt/2-34,-f2*.72,wt+68,f2*1.36,f2*.36,"#1A1030",a); text(c,q,0,f2*.36,f2,col,a,900); c.restore()
    elif qm: text(c,"?",x,112,130,"#D8281C",a*(.7+.3*math.sin(t*9)),900)
    c.restore()
SLOT=[(96+j*124.+6,24.) for j in range(10)]
# --- Bob, the waiter, the magnifying glass --------------------------------------------------------------------------------
def bib(c,x,y,R,t,a=1.):
    """his napkin: under the face, tied behind"""
    c.save(); c.translate(x,y); c.scale(R,R); c.rotate(1.8*math.sin(t*2.1)); [c.drawLine(sg*.50,.70,sg*1.02,.36,P("#FFFFFF",a,.075)) for sg in(-1,1)]; p=skia.Path().moveTo(-.56,.66).quadTo(0,.98,.56,.66).cubicTo(.80,1.02,.74,1.46,.52,1.60); n=5; [p.quadTo(.52-.208*(i+.5),1.75,.52-.208*(i+1),1.60) for i in range(n)]; p.cubicTo(-.74,1.46,-.80,1.02,-.56,.66).close(); c.drawPath(p,P("#02040F",.5*a,.09)); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); c.drawPaint(P("#FFFFFF",a)); g=.155
    for i in range(-6,7):
        for j in range(3,13): (i+j)%2==0 and c.drawRect(skia.Rect.MakeXYWH(i*g,j*g,g,g),P("#F0443A",a)); (i%2==0)!=(j%2==0) or c.drawRect(skia.Rect.MakeXYWH(i*g,j*g,g,g),P("#F0443A",.0))
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,.6),(0,1.8)],[C4("#000000",0),C4("#000000",.20*a)]))); c.restore(); c.drawPath(p,P("#B3221A",a,.035)); c.restore()
def cap14(c,x,y,h,t):
    """Gut as the waiter: paper cap, bow tie"""
    c.save(); c.translate(x,y); c.scale(h,h); c.rotate(2.2*math.sin(t*2.6)); c.save(); c.translate(.03,-.845); c.rotate(7); p=skia.Path().moveTo(-.20,.03).quadTo(0,-.035,.20,.03).lineTo(.245,-.105).quadTo(0,-.185,-.245,-.105).close(); c.drawPath(p,P("#02040F",.45,.03)); c.drawPath(p,lg(-.24,0,.24,0,("#FFFFFF",0),("#FFFFFF",.55),("#C7D2EA",1))); c.drawPath(skia.Path().moveTo(-.215,-.022).quadTo(0,-.088,.215,-.022),P("#E23B30",1,.034)); c.restore()
    c.translate(0,-.285); [c.drawPath(skia.Path().moveTo(0,0).lineTo(sg*.115,-.058).quadTo(sg*.135,0,sg*.115,.058).close(),P(k,1,w)) for w,k in((.022,"#02040F"),(0,"#E23B30")) for sg in(-1,1)]; c.drawCircle(0,0,.030,P("#02040F")); c.drawCircle(0,0,.024,P("#FF6A5C")); c.restore()
def hand14(c,x,y,h,t,q):
    """the magnifying glass in Math's hand; q as in mth(point=q)"""
    c.save(); c.translate(x,y); c.scale(h,h); c.rotate(1.4*math.sin(t*2.1+1)); c.translate(.47+.09*q,-.20-.55*q); c.rotate(-8+22*q); c.scale(.01,.01); c.translate(0,-22.); glass14(c,0,0,10.5,0.); c.drawCircle(0,0,10.5,P("#9BD8FF",.28)); c.restore()
def neon(c,tx,x,y,sz,col,t,a=1.,w=900):
    f=1.-.25*(math.sin(t*41)>.985)-.15*(math.sin(t*13.7+2)>.97); g=P(col,.85*a*f); g.setMaskFilter(blur(sz*.24)); m=tw(tx,sz,w); F_=font(sz,w); c.drawString(tx,x-m/2,y,F_,g); text(c,tx,x,y,sz,mixk(col,"#FFFFFF",.62),a*f,w)
def mixk(a,b,u): A=[int(a[i:i+2],16) for i in(1,3,5)]; B=[int(b[i:i+2],16) for i in(1,3,5)]; return "#%02X%02X%02X"%tuple(int(round(x+(y-x)*u)) for x,y in zip(A,B))
