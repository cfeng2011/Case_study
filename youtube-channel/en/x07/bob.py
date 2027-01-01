"""x07: BOB, a black hole with a face. His ring of gas is real: lens.cpp follows the light of every pixel around the hole, this shader lets the gas rotate (the inside faster).
bob(c,x,y,R,t,…): R = half the width of the dark face; the whole ring is about 4.5 R wide"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+"/../x06",D+"/../b3"]
from cast import *
MH=os.path.dirname(os.path.abspath(__file__)); WD_=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); EL,RI,RO,HW,MW_,MH_=27.,7.,12.6,15.2,1216,900
def maps():
    """the two pictures the shader reads: radius and direction of the first and the second crossing of the disc"""
    f=MH+"/lens.npz"
    if not os.path.exists(f):
        import subprocess; subprocess.check_call([WD_+"/x07/lens",str(MW_),str(MH_),str(HW),str(EL),"2.05","30",WD_+"/x07/b.f32"]); a=np.fromfile(WD_+"/x07/b.f32",np.float32).reshape(MH_,MW_,10); o=[]
        for k in(0,1): r=np.clip(a[...,k*3]/30,0,1); o.append(np.stack([r,.5+.5*a[...,k*3+1],.5+.5*a[...,k*3+2],np.ones_like(r)],-1).astype(np.float16))
        np.savez_compressed(f,a=o[0],b=o[1])
    z=np.load(f); return [skia.Image.fromarray(z[k].astype(np.float16).copy(),colorType=skia.kRGBA_F16_ColorType) for k in "ab"]
def noise(w=1024,h=256,seed=4):
    """streaks along the orbit, without a seam"""
    rg=np.random.default_rng(seed); o=np.zeros((h,w))
    for sx,sy,a in((70,3.2,1.),(34,6.,.8),(120,1.5,.7),(16,9.,.45)):
        n=np.fft.rfft2(rg.standard_normal((h,w))); fy=np.fft.fftfreq(h)[:,None]; fx=np.fft.rfftfreq(w)[None]; n=np.fft.irfft2(n*np.exp(-2*(np.pi*fx*sx)**2-2*(np.pi*fy*sy)**2),(h,w)); o+=a*n/n.std()
    o=(o-o.min())/(o.max()-o.min()); o=np.clip((o-.22)/.56,0,1); b=(o*255).astype(np.uint8); return skia.Image.fromarray(np.dstack([b,b,b,np.full_like(b,255)]),colorType=skia.kRGBA_8888_ColorType).withDefaultMipmaps()
SRC="""
uniform shader m1; uniform shader m2; uniform shader nz; uniform float t; uniform float2 ms; uniform float hot; uniform float second;
float tex(float ph,float x,float tt,float om){ float a=(ph+om*tt)/6.2831853; return nz.eval(float2(mod(a,1.0)*1023.0+0.5,x*200.0+20.0)).r; }
float3 gas(float4 q,float w){ float r=q.x*30.0; float x=(r-7.0)/5.6; if(x<=0.0||x>=1.0) return float3(0); float2 d=q.yz*2.0-1.0; float ph=atan(d.y,d.x); float om=1.5*pow(7.0/r,1.5);
  float T=7.0; float a=mod(t,T), b=mod(t+T*0.5,T); float u=abs(a/T*2.0-1.0); float n=mix(tex(ph,x,a,om),tex(ph+2.1,x,b,om),u); n=0.30+1.15*n*n;
  float v=0.95/sqrt(r); float g=1.0/(1.0+v*0.89*d.x); g=g*g; float e=smoothstep(0.0,0.10,x)*pow(1.0-x,1.25)*n*g*1.75*w; float k=clamp(1.0-x*1.15,0.0,1.0);
  float3 c=float3(1.0,0.90,0.55)*pow(k,1.6)+float3(1.0,0.36,0.04)*(1.0-k)*k*3.0+float3(0.78,0.10,0.55)*pow(1.0-k,1.5); return c*e*(0.75+0.5*hot); }
half4 main(float2 p){ float4 a=m1.eval(p); float4 b=m2.eval(p); float below=smoothstep(0.55,0.66,p.y/ms.y); float3 o=gas(a,1.0)+gas(b,0.15+0.75*below)*second; o=1.0-exp(-o*1.55); o=pow(o,float3(0.86)); float al=clamp(max(o.r,max(o.g,o.b))*1.15,0.0,1.0); return half4(half3(o),al); }"""
_B={}
def _ring(t,w,hot=1.,second=1.):
    """the gas as a picture w points wide"""
    if not _B: a,b=maps(); _B.update(a=a,b=b,n=noise(),e=skia.RuntimeEffect.MakeForShader(SRC)); _B["e"]=getattr(_B["e"],"effect",_B["e"]); assert _B["e"] is not None
    w=int(max(60,min(w,900))); h=int(w*MH_/MW_); q=surf(w,h); g=q.getCanvas(); g.clear(skia.ColorTRANSPARENT); k=w/MW_; g.scale(k,k); b=skia.RuntimeShaderBuilder(_B["e"]); T=skia.TileMode.kClamp; L=skia.SamplingOptions(skia.FilterMode.kLinear)
    b.setChild("m1",_B["a"].makeShader(T,T,L)); b.setChild("m2",_B["b"].makeShader(T,T,L)); b.setChild("nz",_B["n"].makeShader(skia.TileMode.kRepeat,T,SP)); b.setUniform("t",float(t%700.)); b.setUniform("ms",skia.V2(float(MW_),float(MH_))); b.setUniform("hot",float(hot)); b.setUniform("second",float(second)); g.drawRect(skia.Rect.MakeWH(MW_,MH_),skia.Paint(Shader=b.makeShader())); return q.makeImageSnapshot()
def gob(c,w,h,smile=1.,a=1.,t=0.):
    """the mouth, upper lip at 0,0; w wide, h open"""
    z=skia.Path(); up=-.10*w*smile; z.moveTo(-w/2,up); z.quadTo(0,-up*.9+.02*w,w/2,up); z.cubicTo(w*.50,h*.72,w*.27,h*1.12,0,h*1.12); z.cubicTo(-w*.27,h*1.12,-w*.50,h*.72,-w/2,up); z.close()
    c.drawPath(z,P("#FF7A2E",.55*a,w*.055)); c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True); c.drawPaint(skia.Paint(AntiAlias=True,Shader=rad(0,h*.50,w*.62,(("#12010A",a,0),("#3A0714",a,.45),("#8E1628",a,1)))))
    for i in range(3): r=(.10+.10*i)*w; c.drawArc(skia.Rect.MakeLTRB(-r*1.25,h*.5-r*.8,r*1.25,h*.5+r*.8),(t*160+i*130)%360,150,False,P("#FF8A3C",.30*a,w*.016))
    c.drawOval(skia.Rect.MakeXYWH(-w*.24,h*.80,w*.48,h*.60),P("#FF6F7D",a)); c.drawLine(0,h*.86,0,h*1.1,P("#C93F55",.7*a,w*.014)); n=6; tw_=w*.90/n; th=min(w*.13,h*.30)
    for i in range(n): X=-w*.45+i*tw_; c.drawRoundRect(skia.Rect.MakeXYWH(X+tw_*.04,up-w*.02+(.055*w*(1-((i-2.5)/2.5)**2)),tw_*.92,th+.05*w),w*.025,w*.025,P("#FFFDF4",a))
    for i in range(4): X=-w*.26+i*w*.13; h>.16*w and c.drawRoundRect(skia.Rect.MakeXYWH(X+w*.008,h*1.10-min(w*.09,h*.20)-.04*w*(((i-1.5)/1.5)**2),w*.114,w*.2),w*.022,w*.022,P("#EFE9DC",a))
    c.restore(); c.drawPath(z,P("#FFC98A",.9*a,w*.018))
def fork(c,x,y,h,rot=0.,a=1.):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(h,h); m=lin(-.1,0,.1,0,(("#8C98B4",0),("#F4F8FF",.45),("#A9B5CF",1)),a); k=skia.Path(); k.addRoundRect(skia.Rect.MakeXYWH(-.028,-.02,.056,.52),.028,.028); k.addRoundRect(skia.Rect.MakeXYWH(-.115,-.20,.23,.16),.07,.07); [k.addRoundRect(skia.Rect.MakeXYWH(X-.019,-.46,.038,.34),.019,.019) for X in(-.095,-.032,.032,.095)]; k.setFillType(skia.PathFillType.kWinding); c.drawPath(k,P("#0B1020",.45*a,.03)); c.drawPath(k,m); c.restore()
def knife(c,x,y,h,rot=0.,a=1.):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(h,h); m=lin(-.1,0,.1,0,(("#8C98B4",0),("#F4F8FF",.45),("#A9B5CF",1)),a); k=skia.Path(); k.addRoundRect(skia.Rect.MakeXYWH(-.036,.02,.072,.48),.034,.034); k.moveTo(-.05,.05).lineTo(-.05,-.44).quadTo(.085,-.40,.085,-.12).lineTo(.06,.05).close(); k.setFillType(skia.PathFillType.kWinding); c.drawPath(k,P("#0B1020",.45*a,.03)); c.drawPath(k,m); c.restore()
def eye(c,x,y,r,look,lid=0.,blink=0.,a=1.,big=1.):
    n=max(1.,math.hypot(*look)); lx,ly=look[0]/n,look[1]/n; r*=big; c.drawCircle(x,y,r*1.12,skia.Paint(Color4f=skia.Color4f(1.,.55,.18,.38*a),AntiAlias=True,MaskFilter=blur(r*.22)))
    if blink>.6: c.drawPath(skia.Path().moveTo(x-r*.9,y).quadTo(x,y+r*.7,x+r*.9,y),P("#FFC98A",a,r*.17)); return
    c.save(); z=skia.Path().addOval(skia.Rect.MakeLTRB(x-r*.92,y-r*1.06,x+r*.92,y+r*1.06)); c.clipPath(z,skia.ClipOp.kIntersect,True); c.drawPaint(skia.Paint(AntiAlias=True,Shader=rad(x-r*.2,y-r*.35,r*1.7,(("#FFFFFF",a,0),("#FFF9EC",a,.55),("#FFD79A",a,1))))); pr=r*.52; qx,qy=x+lx*r*.42,y-ly*r*.50; c.drawCircle(qx,qy,pr,P("#FF8A2A",a)); c.drawCircle(qx,qy,pr*.72,P("#120410",a)); c.drawCircle(qx-pr*.30,qy-pr*.38,pr*.28,P("#FFFFFF",a)); c.drawCircle(qx+pr*.3,qy+pr*.34,pr*.12,P("#FFD9A8",.8*a))
    if lid>0: c.drawRect(skia.Rect.MakeLTRB(x-r*1.2,y-r*1.2,x+r*1.2,y-r*1.06+r*2.1*lid),P("#1A0716",a))
    c.restore()
def bob(c,x,y,R,t,look=(0,0),say=0.,gulp=0.,smile=1.,brow=0.,lid=.10,big=1.,tools=0.,al=1.,blink=None,hot=1.,glow=1.):
    """look −1…1 (y up); say 0…1 speech; gulp 0…1.3 mouth wide open; brow + = greedy, − = worried; tools 0…1 fork and knife"""
    if R<1: return   # still too small to be seen
    if al<=0: return
    M=R/7.6; w=2*HW*M; h=w*MH_/MW_; z=abs(c.getTotalMatrix().getScaleX()); c.save(); c.translate(x,y); k=1+.012*math.sin(t*2.3); c.scale(k,k); al<1 and c.saveLayerAlpha(skia.Rect.MakeLTRB(-w*.7,-h*.9,w*.7,h*.9),int(255*al))
    im=_ring(t,w*z*.95,hot); rc=skia.Rect.MakeXYWH(-w/2,-h/2,w,h)
    if glow:      # the soft light around the ring: blurred small, then blown up
        gw=200; gh=int(gw*MH_/MW_); e_=1.24; q=surf(gw,gh); g=q.getCanvas(); g.clear(skia.ColorTRANSPARENT); sg=R*.16*gw/(w*e_); g.drawImageRect(im,skia.Rect.MakeXYWH(gw*(1-1/e_)/2,gh*(1-1/e_)/2,gw/e_,gh/e_),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),skia.Paint(ImageFilter=skia.ImageFilters.Blur(sg,sg))); c.drawImageRect(q.makeImageSnapshot(),skia.Rect.MakeXYWH(-w*e_/2,-h*e_/2,w*e_,h*e_),skia.SamplingOptions(skia.CubicResampler.Mitchell()),skia.Paint(BlendMode=skia.BlendMode.kPlus,Alphaf=.55*glow))
    c.drawOval(skia.Rect.MakeLTRB(-8.1*M,-7.4*M,8.1*M,5.1*M),skia.Paint(AntiAlias=True,Shader=rad(0,-1.6*M,9.*M,(("#1A0718",1,0),("#0A030C",1,.55),("#020104",1,1))),MaskFilter=blur(.35*M))); c.drawImageRect(im,rc,skia.SamplingOptions(skia.FilterMode.kLinear))
    bl=blink if blink is not None else (1. if t%4.3<.12 or 2.05<t%7.1<2.16 else 0.); ey=-3.0*M; er=1.72*M
    for sg in(-1,1):
        eye(c,sg*3.05*M,ey,er,look,lid,bl,1.,big); c.save(); c.translate(sg*3.05*M,ey-er*big*1.42-.35*M*max(0.,brow)); c.rotate(-sg*brow*16); c.drawLine(-1.5*M,0,1.5*M,0,P("#FFB25A",1,.52*M)); c.restore()
    m=max(.05,.62*say); g=max(0.,gulp); W_=(5.6+1.9*min(1.,g)+.5*say)*M; H_=(.5*M if say<.06 and g<.04 else .5*M+3.2*m*M)*(1-min(1.,g))+5.2*M*g; my_=(.55-.55*min(1.,g))*M
    if say<.05 and g<.03: z_=skia.Path().moveTo(-2.9*M,my_).quadTo(0,my_+2.2*M*smile,2.9*M,my_); c.drawPath(z_,P("#FFB25A",1,.50*M)); [c.drawCircle(sg*2.9*M,my_,.34*M,P("#FFB25A")) for sg in(-1,1)]
    else: c.save(); c.translate(0,my_); gob(c,W_,H_,smile,1.,t); c.restore()
    if tools>0: q=min(1.,tools); b=.35*M*math.sin(t*3.1); fork(c,-11.9*M-(1-q)*4*M,3.2*M+b,9.5*M,-14+5*math.sin(t*2.2),q); knife(c,11.9*M+(1-q)*4*M,3.2*M-b,9.5*M,14-5*math.sin(t*2.2+.8),q)
    al<1 and c.restore(); c.restore()
if __name__=="__main__":
    import time; q=surf(1920,1080); c=q.getCanvas(); c.clear(0xFF0B1030); z=time.time()
    for i,kw in enumerate((dict(tools=1.),dict(say=.7,brow=.6),dict(gulp=1.,brow=.5,big=1.1,look=(-1,0)),dict(lid=.42,brow=-.9,smile=-.5),dict(say=.25,look=(.8,-.4)),dict(gulp=.5,lid=0.,tools=1.))): bob(c,330+630*(i%3),290+520*(i//3),120,1.3+i*.77,**kw)
    print(round((time.time()-z)/6,3),"s each"); q.makeImageSnapshot().save(WD_+"/x07/bob.png",skia.kPNG)
