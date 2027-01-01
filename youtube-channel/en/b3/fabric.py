"""Flags of the 195 countries as waving cloth and as cards, grids that find the largest size, neon letters, labels, speech bubbles (first made for x14). Needs the kit: import words; from kit import *; from fabric import *
The pictures (1600x1200, drawn from flag-icons, MIT) are in $WORK/x14/fl"""
from kit import *
WF=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work")+"/x14/"; NEP=[(0,0),(392,243),(146,243),(376,478),(0,478)]      # the corners of Nepal's flag in a 640x480 drawing
def who(*codes): return [IX9[q] for q in codes]
_PI={}; _TI={}; _CL={}
def picf(q):
    """the flag as a picture 1600 wide; "np": cut out along its own edge, "npc": on a white tablecloth"""
    if q not in _PI:
        im=skia.Image.open(WF+f"fl/{q[:2]}.png")
        if q in("np","npc"): s_=surf(1600,1200); g=s_.getCanvas(); g.clear(skia.ColorWHITE if q=="npc" else skia.ColorTRANSPARENT); p=skia.Path().moveTo(0,0); [p.lineTo(x*2.5,y*2.5) for x,y in NEP[1:]]; p.close(); g.clipPath(p,skia.ClipOp.kIntersect,True); g.drawImage(im,0,0); im=s_.makeImageSnapshot()
        _PI[q]=im.withDefaultMipmaps()
    return _PI[q]
def tilef(q):
    """the same 640 wide, for crowds"""
    if q not in _TI:
        f=WF+f"t640/{q}.png"
        if not os.path.exists(f): os.makedirs(WF+"t640",exist_ok=True); s_=surf(640,480); g=s_.getCanvas(); g.clear(skia.ColorTRANSPARENT); g.drawImageRect(picf(q),skia.Rect.MakeWH(640,480),SP); s_.makeImageSnapshot().save(f,skia.kPNG); _PI.pop(q,None)
        _TI[q]=skia.Image.open(f).makeRasterImage().withDefaultMipmaps()
    return _TI[q]
def clothf(c,q,x,y,w,t,amp=.022,a=1.,rot=0.,sh=True,lum=1.,mir=False):
    """a large flag that waves; middle at x,y; w wide; mir: seen from behind"""
    if a<=0 or w<2: return
    h=w*.75
    if "e" not in _CL: e=skia.RuntimeEffect.MakeForShader("""uniform shader im; uniform float2 s; uniform float t; uniform float amp; uniform float lum;
half4 main(float2 p){ float u=p.x/s.x; float A=amp*s.y*(0.30+0.70*u); float f=u*6.6-t*3.9; float g=u*12.1-t*5.3+1.0+p.y/s.y*1.3; float y=p.y-A*(sin(f)+0.30*sin(g)); float l=(cos(f)+0.42*cos(g))*amp/0.022; float ed=clamp(min(min(p.x,s.x-p.x),min(y,s.y-y))+0.5,0.0,1.0);
  half4 k=im.eval(float2(clamp(p.x,0.5,s.x-0.5),clamp(y,0.5,s.y-0.5))); float m=(1.0-0.085*l)*lum; return half4(half3(min(k.rgb*m+0.030*max(0.0,-l)*k.a,half3(k.a))),k.a)*ed; }"""); _CL["e"]=getattr(e,"effect",e); assert _CL["e"] is not None
    im=picf(q); m=skia.Matrix(); m.setScale((-1 if mir else 1)*w/im.width(),h/im.height()); mir and m.postTranslate(w,0); b=skia.RuntimeShaderBuilder(_CL["e"]); b.setChild("im",im.makeShader(skia.TileMode.kClamp,skia.TileMode.kClamp,SP,m)); b.setUniform("s",skia.V2(w,h)); b.setUniform("t",float(t%500)); b.setUniform("amp",float(amp)); b.setUniform("lum",float(lum))
    c.save(); c.translate(x,y); c.rotate(rot); c.translate(-w/2,-h/2)
    if sh and q!="np": c.drawRoundRect(skia.Rect.MakeXYWH(w*.012,h*.030,w,h),10,10,skia.Paint(Color4f=skia.Color4f(0,0,.05,.50*a),AntiAlias=True,MaskFilter=blur(w*.016)))
    p=skia.Paint(Shader=b.makeShader(),Alphaf=a); c.drawRect(skia.Rect.MakeLTRB(-2,-h*.06,w+2,h*1.06),p); c.restore()
def nepf(x,y,k): p=skia.Path().moveTo(x,y); [p.lineTo(x+a*k,y+b*k) for a,b in NEP[1:]]; p.close(); return p
def cardf(c,q,x,y,w,a=1.,rot=0.,dim=0.,ring_=None,rw=3.,flip=1.,way="front",sh=True,h=None):
    """a flag as a card, middle at x,y; w wide (h high, else 3:4); dim 0…1 darker; ring_: color of a frame; flip: width of a card that is turned; way: one of the eight ways to turn a flag (the card keeps its shape)"""
    if a<=0 or w<1.5: return
    h=h or w*.75; c.save(); c.translate(x,y); rot and c.rotate(rot); flip!=1 and c.scale(flip,1); r=skia.Rect.MakeLTRB(-w/2,-h/2,w/2,h/2); d=max(1.,w*.022); ce=max(1.2,w*.05); N_=q!="np"
    if N_ and sh: c.drawRoundRect(skia.Rect.MakeLTRB(-w/2+d,-h/2+d*2.2,w/2+d,h/2+d*2.2),ce,ce,P("#02040F",.45*a))
    ring_ and N_ and c.drawRoundRect(skia.Rect.MakeLTRB(-w/2-rw,-h/2-rw,w/2+rw,h/2+rw),ce+rw,ce+rw,P(ring_,a))
    if N_: c.save(); c.clipRRect(skia.RRect.MakeRectXY(r,ce,ce),skia.ClipOp.kIntersect,True)
    p=skia.Paint(Alphaf=a,AntiAlias=True); v=1-.72*dim; v!=1 and p.setColorFilter(skia.ColorFilters.Blend(skia.Color4f(v*.94,v*.96,min(1.,v*1.10),1.).toColor(),skia.BlendMode.kModulate)); im=tilef(q) if w<520 else picf(q)
    if way=="front": c.drawImageRect(im,r,SP,p)
    else: c.save(); c.concat(waym(way,w,h)); c.drawImageRect(im,r,SP,p); c.restore()
    N_ and c.restore(); N_ and not ring_ and c.drawRoundRect(r,ce,ce,P("#FFFFFF",.38*a*(1-dim),max(.8,w*.010))); q=="np" and ring_ and c.drawPath(nepf(-w/2,-h/2,w/640),P(ring_,a,rw*1.3)); c.restore()
def waym(way,w,h):
    """the matrix that turns a picture of w x h (middle 0,0) one of eight ways and keeps its shape; the same as TURN in x15/twins.py: new[y,x] = old[...]"""
    k=w/h; A=dict(front=(1,0,0,1),back=(-1,0,0,1),upside=(-1,0,0,-1),upback=(1,0,0,-1),side=(0,k,1/k,0),side2=(0,-k,1/k,0),side3=(0,k,-1/k,0),side4=(0,-k,-1/k,0))[way]; return skia.Matrix.MakeAll(A[0],A[1],0,A[2],A[3],0,0,0,1)
def gridf(L,box,names=0.,gap=.07,row=None,asp=.75):
    """a place for every flag of L: i -> (x,y,w); names = room for the name below, in widths of a flag"""
    x0,y0,x1,y1=box; n=len(L); best=(0,)
    for k in range(1,n+1):
        r=-(-n//k); cw,ch=(x1-x0)/k,(y1-y0)/r; w=min(cw*(1-gap),(ch-cw*gap)/(asp+names))
        if w>best[0]*1.0001 and (row is None or k==row): best=(w,k,r,cw,ch)
    w,k,r,cw,ch=best; ch=min(ch,w*(asp+names)*1.30); cw=min(cw,w*1.35); oy=(y1-y0-ch*r)/2; o={}
    for j,i in enumerate(L): a,b=divmod(j,k); m=k if a<r-1 else n-k*(r-1); ox=(x1-x0-cw*m)/2; o[i]=(x0+ox+(b+.5)*cw,y0+oy+(a+.5)*ch-w*names/2,w)
    return o
def mixk(a,b,u): A=[int(a[i:i+2],16) for i in(1,3,5)]; B=[int(b[i:i+2],16) for i in(1,3,5)]; return "#%02X%02X%02X"%tuple(int(round(x+(y-x)*u)) for x,y in zip(A,B))
def neon(c,tx,x,y,sz,col,t,a=1.,w=900):
    f=1.-.25*(math.sin(t*41)>.985)-.15*(math.sin(t*13.7+2)>.97); g=P(col,.85*a*f); g.setMaskFilter(blur(sz*.24)); m=tw(tx,sz,w); F_=font(sz,w); c.drawString(tx,x-m/2,y,F_,g); text(c,tx,x,y,sz,mixk(col,"#FFFFFF",.62),a*f,w)
def labf(c,tx,x,y,sz,col="#FFFFFF",k=1.,w=900,a=1.):
    """a word with a dark edge, middle at x,y"""
    if k<=.02 or a<=0: return
    c.save(); c.translate(x,y); c.scale(k,k); text(c,tx,0,sz*.36,sz,"#03061C",.9*a,w,out=max(7,sz*.17)); text(c,tx,0,sz*.36,sz,col,a,w); c.restore()
def bubf(c,tx,xc,tipx,y,sz,a=1.,g=1.,col="#15204A",bg="#FFFFFF",x0=10.,x1=1910.):
    """a speech bubble whose middle is near xc; the tip points down at tipx,y; "|" = new line"""
    if g<=0 or a<=0: return
    L=tx.split("|"); w=max(tw(q,sz,800) for q in L)+sz*1.2; h=sz*1.20*len(L)+sz*.62; xc=min(max(xc,x0+w/2),x1-w/2); c.save(); c.translate(tipx,y); c.scale(g,g); X=xc-tipx-w/2; Y=-h-sz*.55; rr(c,X+4,Y+7,w,h,sz*.6,"#02040F",.35*a); c.drawPath(skia.Path().moveTo(-sz*.40,-sz*.62).lineTo(0,0).lineTo(sz*.40,-sz*.62).close(),P(bg,a)); rr(c,X,Y,w,h,sz*.6,bg,a); [text(c,q,X+w/2,Y+sz*1.12+i*sz*1.20,sz,col,a,800) for i,q in enumerate(L)]; c.restore()
def wrapf(tx,n):
    L=[""]
    for w in tx.split():
        if len(L[-1])+len(w)>n and L[-1]: L.append("")
        L[-1]=(L[-1]+" "+w).strip()
    return "|".join(L)
class Fab(Kit):
    def setup(s): super().setup(); s._im={}
    def flat(s,key,w,h,f):
        """a picture that is drawn once for every size of the film"""
        k=(key,round(s.m0,3))
        if k in s._im: s._im[k]=s._im.pop(k); return s._im[k]
        q=surf(int(w*s.m0),int(h*s.m0)); g=q.getCanvas(); g.clear(skia.ColorTRANSPARENT); g.scale(s.m0,s.m0); f(g); s._im[k]=q.makeImageSnapshot()
        while len(s._im)>8 and sum(z.width()*z.height() for z in s._im.values())>60e6: s._im.pop(next(iter(s._im)))      # a zooming camera makes a new size for every picture: keep at most 240 MB
        return s._im[k]
    def put(s,c,im,x=0.,y=0.,a=1.): c.save(); c.translate(x,y); c.scale(1/s.m0,1/s.m0); c.drawImage(im,0,0,skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(Alphaf=a)); c.restore()
    def sayf(s,c,t,who_,xc,tipx,y,sz=36,mx=20,keys=(),only=None,**k):
        """what somebody says, in a bubble"""
        q=talking(t,who_,.02,.30)
        if q is None or q in keys or (only and q not in only): return
        P2=s.places(("say",q),lambda: thoughts(q)); j=max(0,sum(t>=p[0]-.06 for p in P2)-1); t0,tx=P2[j]; t1=P2[j+1][0]-.06 if j+1<len(P2) else Z_(q)+.30; u=t-t0+(.06 if j else 0.); g=min(1.,max(0.,u/.14)); g*=1+.18*math.sin(g*PI); bubf(c,wrapf(tx,max(mx,len(tx)/3.2)),xc,tipx,y,sz,max(0.,min(1.,(t1-t)/.15)),g,**k)
