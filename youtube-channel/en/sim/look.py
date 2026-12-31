"""Drawing and sound for the simulation videos. Every scene is drawn in a 1080x1080 square; show.py places it in the Short or the long video."""
import os,math,colorsys,numpy as np,skia
HERE=os.path.dirname(os.path.abspath(__file__)); BG,FG,DIM,YEL,RED,TEAL,PANEL="#0A0F1E","#F6F3EA","#8492B4","#FFC83D","#FF6B5E","#3FD0B6","#18233F"
_tf={w:skia.Typeface.MakeFromFile(f"{HERE}/../brand/fonts/Poppins-{w}.ttf") for w in("ExtraBold","SemiBold")}; _fc={}
def font(sz,w=800):
    k=(round(sz*4),w>=700)
    if k not in _fc: f=skia.Font(_tf["ExtraBold" if w>=700 else "SemiBold"],k[0]/4); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); _fc[k]=f
    return _fc[k]
def C4(c,a=1): return skia.Color(*[int(c[i:i+2],16) for i in(1,3,5)],int(255*max(0,min(1,a))))
def P(c,a=1,stroke=0,cap=1,add=0,blur=0):
    p=skia.Paint(AntiAlias=True,Color=C4(c,a) if isinstance(c,str) else c)
    if stroke: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(skia.Paint.kRound_Cap if cap else skia.Paint.kButt_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if add: p.setBlendMode(skia.BlendMode.kPlus)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p
def tw(s,sz,w=800): return font(sz,w).measureText(s)
def text(c,s,x,y,sz,col=FG,a=1,w=800,al="c",out=0):
    """out: width of a dark outline, for words on top of a busy scene"""
    if a<=0: return
    f=font(sz,w); m=f.measureText(s); X=x-(m/2 if al=="c" else m if al=="r" else 0)
    if out: c.drawString(s,X,y,f,P("#05080F",a,out*2))
    c.drawString(s,X,y,f,P(col,a))
def fit(s,sz,w,mx): m=tw(s,sz,w); return sz if m<=mx else sz*mx/m
def rr(c,x,y,w,h,r,col,a=1,stroke=0): c.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,h),r,r,P(col,a,stroke))
def e(t,t0,d=.4): u=max(0,min(1,(t-t0)/d)); return 1-(1-u)**3
def sm(t,t0,d): u=max(0,min(1,(t-t0)/d)); return u*u*(3-2*u)
def pop(t,t0,d=.35): u=(t-t0)/d; return 0 if u<=0 else 1 if u>=1 else 1+2.70158*(u-1)**3+1.70158*(u-1)**2
def hsv(h,s=.75,v=1): r,g,b=colorsys.hsv_to_rgb(h%1,s,v); return "#%02X%02X%02X"%(int(r*255),int(g*255),int(b*255))
def rain(h,s=.72,v=1.):
    """hues 0..1 -> array of 0xAARRGGBB"""
    h=np.asarray(h,float)%1; k=(np.array([5,3,1])[:,None]+h.ravel()*6)%6; q=v-v*s*np.clip(np.minimum(k,4-k),0,1); r=(q*255).astype(np.uint32); return (0xFF000000|(r[0]<<16)|(r[1]<<8)|r[2]).reshape(h.shape)
# --- balls: one shaded white sprite, tinted per ball
_SP=128
def _sprite():
    f=skia.Surface.MakeRasterN32Premul(_SP*2,_SP); c=f.getCanvas(); r=_SP/2-2; m=_SP/2
    p=skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeRadial((m-r*.30,m-r*.36),r*1.45,[0xFFFFFFFF,0xFFFAFAFA,0xFFBEBEBE,0xFF6E6E6E],[0,.42,.84,1])); c.drawCircle(m,m,r,p)
    p=skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeRadial((m+_SP-r*.36,m-r*.42),r*.42,[0xE6FFFFFF,0x00FFFFFF],[0,1])); c.drawCircle(m+_SP-r*.36,m-r*.42,r*.42,p)   # highlight
    return f.makeImageSnapshot().makeRasterImage() if hasattr(skia.Image,"makeRasterImage") else f.makeImageSnapshot()
_sp=None; _gl=None; SM=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
def balls(c,x,r,col,a=None,shine=True):
    """x (n,2), r (n) or number, col (n) 0xAARRGGBB"""
    global _sp
    n=len(x)
    if n==0: return
    if _sp is None: _sp=_sprite().withDefaultMipmaps() if hasattr(skia.Image,"withDefaultMipmaps") else _sprite()
    r=np.broadcast_to(np.asarray(r,float),(n,)); k=r/(_SP/2-2); X=np.asarray(x,float); m=_SP/2
    T=[skia.RSXform(float(s),0.,float(p[0]-m*s),float(p[1]-m*s)) for s,p in zip(k,X)]; q=skia.Paint(AntiAlias=True)
    c.drawAtlas(_sp,T,[skia.Rect.MakeXYWH(0,0,_SP,_SP)]*n,[int(v) for v in np.broadcast_to(col,(n,))],skia.BlendMode.kModulate,SM,None,q)
    if shine: c.drawAtlas(_sp,T,[skia.Rect.MakeXYWH(_SP,0,_SP,_SP)]*n,None,skia.BlendMode.kModulate,SM,None,q) if False else c.drawAtlas(_sp,T,[skia.Rect.MakeXYWH(_SP,0,_SP,_SP)]*n,[0xFFFFFFFF]*n,skia.BlendMode.kModulate,SM,None,q)
def glow(c,x,y,r,col,a=1):
    p=skia.Paint(AntiAlias=True); p.setBlendMode(skia.BlendMode.kPlus); k=C4(col,a) if isinstance(col,str) else col; p.setShader(skia.GradientShader.MakeRadial((x,y),r,[k,skia.ColorSetA(k,int(skia.ColorGetA(k)*.35)),skia.ColorSetA(k,0)],[0,.35,1])); c.drawCircle(x,y,r,p)
_bd={}
def back(c,w,h):
    """near-black, a little lighter in the middle, dithered against banding"""
    if (w,h) not in _bd:
        y,x=np.mgrid[0:h,0:w].astype(np.float32); d=np.hypot((x-w/2)/(w*.75),(y-h*.5)/(h*.62)); a=np.array([9,13,26],np.float32)+np.clip(1-d,0,1)[...,None]*np.array([9,13,26],np.float32)+np.random.default_rng(0).uniform(-1,1,(h,w,1)).astype(np.float32); q=np.full((h,w,4),255,np.uint8); q[...,:3]=np.clip(a+.5,0,255); z=skia.Surface.MakeRasterN32Premul(w,h); z.getCanvas().drawImage(skia.Image.fromarray(q,colorType=skia.kRGBA_8888_ColorType),0,0); _bd[(w,h)]=z.makeImageSnapshot()
    c.drawImage(_bd[(w,h)],0,0)
# --- sound
SR=48000; PENTA=[0,3,5,7,10]
def note(k,base=220.): """k-th step of the A minor pentatonic scale (fits the chords of lib.music)"""; return base*2**((PENTA[int(k)%5]+12*(int(k)//5))/12)
def _tone(kind,f,n):
    u=np.arange(n)/SR
    if kind=="mar": return (np.sin(2*np.pi*f*u)*np.exp(-u*9)+.32*np.sin(2*np.pi*3.93*f*u)*np.exp(-u*26)+.10*np.sin(2*np.pi*9.2*f*u)*np.exp(-u*60))*np.minimum(1,u*1500)      # marimba
    if kind=="bell": return (np.sin(2*np.pi*f*u)*np.exp(-u*3.2)+.4*np.sin(2*np.pi*2.76*f*u)*np.exp(-u*6)+.2*np.sin(2*np.pi*5.4*f*u)*np.exp(-u*11))*np.minimum(1,u*900)
    if kind=="clack": return (np.sin(2*np.pi*f*u)*np.exp(-u*70)+.6*np.sin(2*np.pi*2.4*f*u)*np.exp(-u*110)+.35*np.random.default_rng(3).normal(size=n)*np.exp(-u*260))
    if kind=="wood": return (np.sin(2*np.pi*f*u)*np.exp(-u*26)+.55*np.sin(2*np.pi*2.71*f*u)*np.exp(-u*48)+.28*np.sin(2*np.pi*5.15*f*u)*np.exp(-u*85)+.22*np.random.default_rng(5).normal(size=n)*np.exp(-u*320))*np.minimum(1,u*2500)      # a knock on wood
    if kind=="thud": return np.sin(2*np.pi*(f*u-f*.35*u*u))*np.exp(-u*11)*np.minimum(1,u*600)
    if kind=="tick": return np.sin(2*np.pi*f*u)*np.exp(-u*55)
    if kind=="soft": return np.sin(2*np.pi*f*u)*np.exp(-u*5)*np.minimum(1,u*60)
    raise KeyError(kind)
LEN=dict(mar=.55,bell=1.6,clack=.09,thud=.4,wood=.28,tick=.09,soft=1.); _tc={}
def mix(total,ev,cap=.5,rate=400):
    """ev: (time, kind, frequency, loudness 0..1, pan -1..1). Stereo array. At most `rate` notes a second: the rest is dropped evenly, loudest first."""
    n=int(total*SR); x=np.zeros((n+2*SR,2),np.float32); B={}
    for q in ev: B.setdefault(int(q[0]*10),[]).append(q)
    for b in B.values():
        if len(b)>rate/10: b.sort(key=lambda q:-q[3]); b=b[:int(rate/10)]
        g=1/math.sqrt(1+len(b)/7)
        for t,k,f,a,p in b:
            i=int(max(0,t)*SR)
            if i>=n: continue
            key=(k,round(f,1)); y=_tc.get(key)
            if y is None: y=_tc[key]=_tone(k,f,int(LEN[k]*SR)).astype(np.float32)
            th=(p+1)*np.pi/4; x[i:i+len(y),0]+=y*(a*g*math.cos(th)*cap); x[i:i+len(y),1]+=y*(a*g*math.sin(th)*cap)
    return np.tanh(x[:n]*1.15)
def wav(f,x):
    import wave; o=wave.open(f,"wb"); o.setparams((x.shape[1] if x.ndim>1 else 1,2,SR,0,"NONE","")); o.writeframes((np.clip(x,-1,1)*32000).astype(np.int16).tobytes()); o.close()
def surf(w=1080,h=1080): return skia.Surface.MakeRasterN32Premul(w,h)
def sheet(draw,T,out,cols=4,sz=480,w=1080,h=1080,label=True):
    """tile of moments: draw(canvas,t)"""
    g=surf(cols*sz,-(-len(T)//cols)*(sz*h//w)); f=surf(w,h)
    for i,t in enumerate(T):
        c=f.getCanvas(); c.save(); draw(c,t); c.restore(); G=g.getCanvas(); G.drawImageRect(f.makeImageSnapshot(),skia.Rect.MakeWH(w,h),skia.Rect.MakeXYWH(i%cols*sz,i//cols*(sz*h//w),sz,sz*h//w),SM); label and text(G,f"{t:.2f}",i%cols*sz+8,i//cols*(sz*h//w)+22,18,DIM,1,500,"l")
    g.makeImageSnapshot().save(out,skia.kPNG)
