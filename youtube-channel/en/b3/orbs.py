"""Planets without Blender: balls with a flag or a map, drawn by a shader (light, varnish, relief, potato shapes), and faces with moods. About 0.02 s for a ball 400 points wide.
flag(c,img,x,y,R,…) | globe(c,img,x,y,R,…) | face(c,x,y,R,…); x, y, R in the units of the canvas. Pictures: load(path) keeps them with smaller copies for a clean reduction."""
import skia,math,os,functools,numpy as np
LIGHT="""
float3 toL(float3 x){ return x*x*(0.3*x+0.7); }
float3 shade(float3 a,float3 n,float3 nb,float z,float vn,float ex){      // a color, n smooth normal, nb normal with relief; x right, y up, z to us
  float3 K=normalize(float3(-0.50,0.66,0.60)); float d=max(0.0,dot(nb,K)); d=mix(d,d*d*(3.0-2.0*d),0.35);
  float sky=0.5+0.5*nb.y; float3 L=float3(1.05,1.0,0.93)*0.93*d+float3(0.25,0.30,0.46)*(0.50+0.75*sky)+float3(0.18,0.14,0.20)*max(0.0,-n.y);
  L*=mix(0.60,1.0,smoothstep(-1.0,-0.40,n.y)); float3 o=a*0.90*L*ex; float fr=pow(1.0-z,3.0);
  float3 rf=2.0*n.z*n-float3(0,0,1); float3 bx=normalize(float3(-0.58,0.62,0.53)); float3 bu=normalize(float3(bx.z,0,-bx.x)); float3 bv=cross(bx,bu); float t=dot(rf,bx); float2 h=float2(dot(rf,bu),dot(rf,bv))/max(t,0.05);
  float k=t>0.0?smoothstep(0.42,0.30,abs(h.x))*smoothstep(0.32,0.21,abs(h.y))*(0.75+0.25*smoothstep(-0.3,0.3,h.y)):0.0; o+=vn*k*0.50*float3(1.0,0.98,0.94);
  float g=max(0.0,dot(rf,normalize(float3(0.75,-0.10,0.35)))); o+=vn*0.05*smoothstep(0.55,1.0,g)*float3(0.7,0.85,1.0);
  o+=fr*float3(0.20,0.34,0.72)*(0.35+0.65*smoothstep(-0.3,0.9,n.x-0.2*n.y))*(0.55+0.60*vn); return o; }
half4 done(float3 o,float al){ o=o*(1.0+o*0.10)/(1.0+o*0.20); o=pow(clamp(o,0.0,1.0),float3(0.4545)); return half4(half3(o)*al,al); }
"""
FLAG=LIGHT+"""
uniform shader tex; uniform float2 c; uniform float R; uniform float4 rot; uniform float2 ts; uniform float ex; uniform float vn;
half4 main(float2 p){
  float2 q=(p-c)/R; float r2=dot(q,q); float aa=0.8*rot.w/R; float r=sqrt(r2); if(r>1.0+aa) return half4(0); if(r>1.0) q/=r;
  float z=sqrt(max(0.0,1.0-dot(q,q))); float3 n=float3(q.x,-q.y,z); float cr=cos(rot.x),sr=sin(rot.x),cy=cos(rot.y),sy=sin(rot.y),cp=cos(rot.z),sp=sin(rot.z);
  float3 m=float3(cr*n.x-sr*n.y,sr*n.x+cr*n.y,n.z); m=float3(cy*m.x-sy*m.z,m.y,sy*m.x+cy*m.z); m=float3(m.x,cp*m.y+sp*m.z,-sp*m.y+cp*m.z);
  float2 w=float2(asin(clamp(m.x,-1.0,1.0)),asin(clamp(m.y,-1.0,1.0)))*0.63662; w=mix(m.xy,w,0.42); float2 uv=float2(0.5+0.4925*w.x,0.5-0.4925*w.y)*ts;
  return done(shade(toL(tex.eval(uv).rgb),n,n,z,vn,ex),smoothstep(1.0+aa,1.0-aa,r)); }"""
GLOBE=LIGHT+"""
uniform shader tex; uniform shader hgt; uniform float2 c; uniform float R; uniform float3 a0; uniform float3 a1; uniform float3 a2; uniform float2 ts; uniform float ex; uniform float vn; uniform float bump; uniform float4 pot; uniform float w; uniform float4 air;
const float PI=3.14159265;
float H(float2 u){ return hgt.eval(float2(mod(u.x,ts.x),clamp(u.y,0.5,ts.y-0.5))).r; }
half4 main(float2 p){
  float2 q=(p-c)/R; float th=atan(q.y,q.x); float sh=1.0+pot.x*sin(2.0*th+pot.w)+pot.y*sin(3.0*th+1.7*pot.w)+pot.z*sin(5.0*th+2.9*pot.w); q/=sh; float aa=0.8*w/R; float r=length(q); float glow=air.w*exp(-max(0.0,r-1.0)*11.0)*step(1.0,r);
  if(r>1.0+aa) { if(air.w<=0.0||r>1.5) return half4(0); float g=clamp(glow*(0.55+0.45*(-q.x*0.5-q.y*0.66)),0.0,1.0)*smoothstep(1.5,1.1,r); return half4(half3(air.rgb)*g,g); } if(r>1.0) q/=r;
  float z=sqrt(max(0.0,1.0-dot(q,q))); float3 n=float3(q.x,-q.y,z); float3 m=float3(dot(a0,n),dot(a1,n),dot(a2,n)); float la=asin(clamp(m.y,-1.0,1.0)), lo=atan(m.x,m.z); float2 uv=float2(0.5+lo/(2.0*PI),0.5-la/PI)*ts; float3 nb=n;
  if(bump>0.0){ float e=max(1.5,0.55*ts.y*w/(R*PI)); float cl=max(0.12,cos(la)); float hx=(H(uv+float2(e,0))-H(uv-float2(e,0)))/(2.0*e)*ts.x/(2.0*PI*cl), hy=(H(uv-float2(0,e))-H(uv+float2(0,e)))/(2.0*e)*ts.y/PI;
    float3 E=float3(cos(lo),0,-sin(lo)), N=float3(-sin(la)*sin(lo),cos(la),-sin(la)*cos(lo)); float3 mb=normalize(m-bump*(hx*E+hy*N)); nb=float3(a0.x*mb.x+a1.x*mb.y+a2.x*mb.z,a0.y*mb.x+a1.y*mb.y+a2.y*mb.z,a0.z*mb.x+a1.z*mb.y+a2.z*mb.z); }
  float2 uu=float2(clamp(uv.x,0.5,ts.x-0.5),uv.y); float3 o=shade(toL(tex.eval(uu).rgb),n,nb,z,vn,ex); o+=air.rgb*air.rgb*air.w*pow(1.0-z,2.2)*(0.35+0.65*max(0.0,dot(n,normalize(float3(-0.5,0.66,0.6)))));
  return done(o,smoothstep(1.0+aa,1.0-aa,r)); }"""
def _mk(src): r=skia.RuntimeEffect.MakeForShader(src); e=r.effect if hasattr(r,"effect") else r; assert e is not None,getattr(r,"errorText",r); return e
_E={}
def eff(k):
    if k not in _E: _E[k]=_mk(dict(f=FLAG,g=GLOBE)[k])
    return _E[k]
SP=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear); CL=skia.TileMode.kClamp
def load(p):
    im=skia.Image.open(p).convert(alphaType=skia.kPremul_AlphaType,colorType=skia.kRGBA_8888_ColorType); return im.withDefaultMipmaps()
def px(c):
    """size of one pixel in canvas units"""
    m=c.getTotalMatrix(); return 1/max(1e-6,math.hypot(m.getScaleX(),m.getSkewY()))
def flag(c,im,x,y,R,roll=0.,yaw=0.,pitch=.20,ex=1.,vn=1.,al=1.):
    b=skia.RuntimeShaderBuilder(eff("f")); w=px(c); b.setChild("tex",im.makeShader(CL,CL,SP)); b.setUniform("c",skia.V2(float(x),float(y))); b.setUniform("R",float(R)); b.setUniform("rot",skia.V4(float(roll),float(yaw),float(pitch),float(w))); b.setUniform("ts",skia.V2(float(im.width()),float(im.height()))); b.setUniform("ex",float(ex)); b.setUniform("vn",float(vn))
    p=skia.Paint(Shader=b.makeShader()); p.setAlphaf(al); c.drawRect(skia.Rect.MakeLTRB(x-R-2*w,y-R-2*w,x+R+2*w,y+R+2*w),p)
def turn(lon=0.,tilt=0.,roll=0.):
    """rows of the matrix view → map: lon = longitude that faces us, tilt = latitude that faces us, roll = turned in the picture"""
    cl,sl,ct,st,cr,sr=math.cos(lon),math.sin(lon),math.cos(tilt),math.sin(tilt),math.cos(roll),math.sin(roll); A=np.array([[cr,-sr,0],[sr,cr,0],[0,0,1.]]); B=np.array([[1,0,0],[0,ct,st],[0,-st,ct]]); C=np.array([[cl,0,sl],[0,1,0],[-sl,0,cl]]); return C@B@A
def globe(c,im,x,y,R,lon=0.,tilt=0.,roll=0.,hgt=None,bump=0.,ex=1.,vn=.25,pot=(0,0,0,0),air=(0,0,0,0),al=1.,M=None):
    b=skia.RuntimeShaderBuilder(eff("g")); w=px(c); M=turn(lon,tilt,roll) if M is None else M; b.setChild("tex",im.makeShader(CL,CL,SP)); b.setChild("hgt",(hgt or im).makeShader(CL,CL,SP)); b.setUniform("c",skia.V2(float(x),float(y))); b.setUniform("R",float(R))
    for i in range(3): b.setUniform(f"a{i}",skia.V3(*[float(v) for v in M[i]]))
    b.setUniform("ts",skia.V2(float(im.width()),float(im.height()))); b.setUniform("ex",float(ex)); b.setUniform("vn",float(vn)); b.setUniform("bump",float(bump if hgt else 0.)); b.setUniform("pot",skia.V4(*[float(v) for v in pot])); b.setUniform("w",float(w)); b.setUniform("air",skia.V4(*[float(v) for v in air]))
    k=1.5 if air[3]>0 else 1+sum(abs(v) for v in pot[:3])+.01; p=skia.Paint(Shader=b.makeShader()); p.setAlphaf(al); c.drawRect(skia.Rect.MakeLTRB(x-R*k-2*w,y-R*k-2*w,x+R*k+2*w,y+R*k+2*w),p)
# --- faces -----------------------------------------------------------------
P=lambda col,a=1.,w=0: skia.Paint(Color4f=skia.Color4f(*[int(col[i:i+2],16)/255 for i in(1,3,5)],a),AntiAlias=True,**({"Style":skia.Paint.kStroke_Style,"StrokeWidth":w,"StrokeCap":skia.Paint.kRound_Cap,"StrokeJoin":skia.Paint.kRound_Join} if w else {}))
def rad(x,y,r,stops): return skia.GradientShader.MakeRadial(skia.Point(x,y),r,[skia.Color4f(*[int(k[i:i+2],16)/255 for i in(1,3,5)],a).toColor() for k,a,_ in stops],[q for _,_,q in stops])
_bl={}
def blur(s):
    k=round(s,2)
    if k not in _bl: _bl[k]=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,max(.05,k))
    return _bl[k]
def face(c,x,y,R,look=(0,0),mood=1.,blink=0.,big=1.,brow=0.,say=0.,yaw=0.,pitch=0.,blush=.0,al=1.,sep=.37,roll=0.,mouth="#5A1626"):
    """look = where the pupils go (−1…1, y up); mood 1 smile … −1 sad; big = size of the eyes; brow −1 worried … 1 angry; say 0…1 open mouth; yaw/pitch = turn of the head"""
    if R<7 or al<=0: return
    c.save(); c.translate(x,y); roll and c.rotate(math.degrees(roll)); c.scale(R,R); al<1 and c.saveLayerAlpha(skia.Rect.MakeLTRB(-1.2,-1.2,1.2,1.2),int(255*al))
    def at(a,e): a+=yaw; e+=pitch; return math.sin(a)*math.cos(e),-math.sin(e),math.cos(a)*math.cos(e)
    er=.205*big; n=max(1.,math.hypot(*look)); lx,ly=look[0]/n,look[1]/n
    if blush>0: [c.drawCircle(*at(sg*.66,-.20)[:2],.105,skia.Paint(Color4f=skia.Color4f(1,.42,.50,blush*.75),AntiAlias=True,MaskFilter=blur(.045))) for sg in(-1,1)]
    for sg in(-1,1):
        ex_,ey,ez=at(sg*sep,.10); fx=max(.35,ez); c.save(); c.translate(ex_,ey); c.rotate(math.degrees(math.atan2(ey,ex_))*0); c.scale(.55+.45*fx,1); k=er
        if blink>.6: z=skia.Path().moveTo(-k*.85,0).quadTo(0,k*.75,k*.85,0); c.drawPath(z,P("#FFFFFF",.38,.088)); c.drawPath(z,P("#0B1020",1,.050)); c.restore(); continue
        c.drawCircle(k*.10,k*.16,k*1.05,skia.Paint(Color4f=skia.Color4f(.02,.03,.10,.42),AntiAlias=True,MaskFilter=blur(k*.16))); c.save()
        if blink>0: c.clipRect(skia.Rect.MakeLTRB(-k*1.2,-k+2*k*blink*.8,k*1.2,k*1.2),skia.ClipOp.kIntersect,True)
        c.drawCircle(0,0,k,skia.Paint(AntiAlias=True,Shader=rad(-k*.30,-k*.38,k*1.55,(("#FFFFFF",1,0),("#FDFEFF",1,.55),("#C9D4EA",1,.86),("#8E9CBC",1,1))))); c.drawCircle(0,0,k*.985,P("#33405F",.30,k*.045)); pr=k*.56; d=k-pr*1.04; qx,qy=lx*d,-ly*d
        c.drawCircle(qx,qy,pr,skia.Paint(AntiAlias=True,Shader=rad(qx-pr*.2,qy-pr*.25,pr*1.25,(("#1C2742",1,0),("#070A16",1,.72),("#05070F",1,1))))); c.drawCircle(qx-pr*.34,qy-pr*.38,pr*.30,P("#FFFFFF",.96)); c.drawCircle(qx+pr*.34,qy+pr*.36,pr*.13,P("#BFD2FF",.55)); c.restore()
        if brow: a=brow*sg*.34; c.save(); c.translate(0,-k*1.16); c.rotate(math.degrees(a)); c.drawLine(-k*.72,0,k*.72,0,P("#0B1020",1,.055)); c.restore()
        c.restore()
    mx,my,mz=at(0,-.40); w=.26*(1+.12*abs(mood)); c.save(); c.translate(mx,my); c.scale(.6+.4*mz,1)
    if say>.04:
        h=.05+.17*say; z=skia.Path().moveTo(-w*.72,-.03*mood).quadTo(0,-.05+.02*mood,w*.72,-.03*mood).cubicTo(w*.70,h*1.15,-w*.70,h*1.15,-w*.72,-.03*mood).close(); c.drawPath(z,P(mouth)); c.save(); c.clipPath(z,skia.ClipOp.kIntersect,True); c.drawOval(skia.Rect.MakeXYWH(-w*.45,h*.50,w*.9,h*.9),P("#F0647C")); c.restore(); c.drawPath(z,P("#2E0A14",.55,.018))
    else: c.drawPath(skia.Path().moveTo(-w,-.07*mood).quadTo(0,.20*mood,w,-.07*mood),P("#FFFFFF",.55,.094)); c.drawPath(skia.Path().moveTo(-w,-.07*mood).quadTo(0,.20*mood,w,-.07*mood),P(mouth,1,.056))
    c.restore(); al<1 and c.restore(); c.restore()
