"""Shorts: how many countries fit inside one country? Real outlines, true size, nothing is cut. The smallest first; every tile is dropped into the outline, real 2D physics (Chipmunk), and when the next one finds no place we shake. At the end the floor opens and everything falls out (this closes the loop).
python3 en/b3/pour.py NAME sim | say | cut | look T1,T2,… [COLS] [TILE] | video | audio | meta        episodes: pours.py"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tall import *
import tiles as TL,board as BO,lands as LA
from pours import PO,the
from seesaw import hx,lin_
sys.path.append(MH+"/../x06"); import cast
LN=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear); GR=2100.; QUIET=set("il ps kp kr ru ua ir iq af sy cu".split())      # never the one who is turned away: too close to real conflicts
def nice(c): return LD[c]["l"].replace("|"," ")
class MP:
    """is a point inside this ring? (all points at once)"""
    def __init__(s,r): s.a=np.asarray(r,float); s.b=np.roll(s.a,-1,0)
    def contains_points(s,q):
        q=np.atleast_2d(np.asarray(q,float)); o=np.zeros(len(q),bool)
        for i in range(0,len(q),4000):
            x,y=q[i:i+4000,0][:,None],q[i:i+4000,1][:,None]; up=(s.a[:,1]>y)!=(s.b[:,1]>y); d=s.b[:,1]-s.a[:,1]; d=np.where(d==0,1e-12,d); o[i:i+4000]=((up&(x<(s.b[:,0]-s.a[:,0])*(y-s.a[:,1])/d+s.a[:,0])).sum(1)%2)==1
        return o
    def contains_point(s,p): return bool(s.contains_points([p])[0])
def wall(e):
    """the outline on the picture"""
    if "k" not in e: r=LA.land(e["of"])["ring"]; lo,hi=r.min(0),r.max(0); w,h=e.get("max",(1000.,1020.)); e["k"]=round(float(min(w/(hi[0]-lo[0]),h/(hi[1]-lo[1]))),4); m=(lo+hi)/2*e["k"]; e["at"]=(round(540-float(m[0]),1),round(e.get("cy",888.)-float(m[1]),1))
    r=LA.land(e["of"])["ring"]*e["k"]+np.array(e["at"],float); return BO.thin(r,.8)
def order_(e):
    D=TL.load(list(json.load(open(MH+"/../x19/people.json")))); return sorted([c for c in D if c!=e["of"] and c not in e.get("without",())],key=lambda c:D[c]["km2"])
def simulate(name,force=False):
    """drops the tiles until the next one finds no place; → file with the way of every tile, 60 pictures a second. full = nothing fits any more, open = the floor opens, end"""
    import pymunk as pm
    e=PO[name]; wall(e); f=os.environ["WORK"]+f"/pour/{name}.npz"; os.makedirs(os.path.dirname(f),exist_ok=True); order=order_(e); D=TL.load(order); key=json.dumps([e["of"],e["k"],e["at"],e.get("t0",.5),e.get("fill",8.5),e.get("n0",80),e.get("seed",1),e.get("shakes",2),e.get("rest",3.5),len(order),GR,17]+([e["who"]] if "who" in e else [])+([e["vm"]] if "vm" in e else []))
    if os.path.exists(f) and not force:
        z=np.load(f,allow_pickle=True)
        if str(z["key"])==key: return z
    k=e["k"]; ring=wall(e); inside=MP(ring); sp=pm.Space(); sp.gravity=(0,GR); sp.iterations=24; sp.collision_slop=.25; rg=np.random.default_rng(e.get("seed",1)); W=[]
    for a,b in zip(ring,np.roll(ring,-1,0)):
        if np.hypot(*(a-b))>.01: z=pm.Segment(sp.static_body,tuple(a),tuple(b),2.5); z.friction=.12; z.elasticity=.05; sp.add(z); W.append(z)
    x0,y0,x1,y1=ring[:,0].min(),ring[:,1].min(),ring[:,0].max(),ring[:,1].max(); land=LA.land(e["of"])["km2"]; N0=e.get("n0",80); FI=e.get("fill",8.5); gb=min(.28,4*max(0,FI/N0-.02)); ga=FI/N0-gb/4
    B=[]; C=[]; drop=[]; P0=[]; left=list(order); skip=[]; PEO=json.load(open(MH+'/../x19/people.json')); SUB=6; dt=1/60/SUB; F=[]; t=0.; nxt=e.get("t0",.5); shakes=[]; full=None; until=-1.; fails=0; used=0.; opened=False
    def hull(c,small=1.): return [np.asarray(h,float)*k*small for h in D[c]["hull"]]
    G=2.; gx0,gy0=x0-40,y0-40; nx,ny=int((x1-x0+80)/G)+1,int((y1-y0+80)/G)+1; paths={}; wp=skia.Path(); wp.addPoly([skia.Point(float(a),float(b)) for a,b in ring],True)
    def mask(w,h,f): q=skia.Surface(w,h); cv=q.getCanvas(); f(cv); return q.makeImageSnapshot().toarray()[:,:,0]>90
    def poly(c):
        if c not in paths:
            z=skia.Path(); [z.addPoly([skia.Point(float(a),float(b)) for a,b in h],True) for h in hull(c)]; paths[c]=z
        return paths[c]
    WH=skia.Paint(Color=skia.ColorWHITE); BL=skia.Paint(Color=skia.ColorBLACK,AntiAlias=True)
    def taken():
        """1 where there is no room: outside the country, or a tile lies there"""
        def f(cv):
            cv.clear(skia.ColorWHITE); cv.scale(1/G,1/G); cv.translate(-gx0,-gy0); cv.drawPath(wp,BL); cv.drawPath(wp,skia.Paint(Color=skia.ColorWHITE,Style=skia.Paint.kStroke_Style,StrokeWidth=5))
            for b,c in zip(B,C): cv.save(); cv.translate(b.position.x,b.position.y); cv.rotate(math.degrees(b.angle)); cv.drawPath(poly(c),WH); cv.restore()
        return mask(nx,ny,f)
    def place(c,angles,FT):
        """every free place for the tile in these directions (the overlap of two pictures, by Fourier): one from the upper part of them"""
        H=np.concatenate(hull(c)); r=float(np.hypot(*H.T).max()); m=int(2*r/G)+5; best=[]
        for an in angles:
            def f(cv): cv.clear(skia.ColorBLACK); cv.translate(m/2,m/2); cv.scale(1/G,1/G); cv.rotate(math.degrees(an)); cv.drawPath(poly(c),WH); cv.drawPath(poly(c),skia.Paint(Color=skia.ColorWHITE,Style=skia.Paint.kStroke_Style,StrokeWidth=2.2))
            t_=np.zeros((ny,nx),np.float32); k_=mask(m,m,f); t_[:m,:m]=k_[:ny,:nx]; o=np.fft.irfft2(FT*np.conj(np.fft.rfft2(t_)),s=(ny,nx)); Y,X=np.nonzero(o[:ny-m,:nx-m]<.5)
            if len(Y): best.append(np.stack([X,Y,np.full(len(Y),an)],1))
        if not best: return None
        q=np.concatenate(best); q=q[np.argsort(q[:,1],kind="stable")]; v=q[rg.integers(max(1,int(len(q)*e.get("top",.22))))]; return gx0+(v[0]+m/2)*G,gy0+(v[1]+m/2)*G,float(v[2])
    full_t=99.; op=None; end=None
    while True:
        F.append([(b.position.x,b.position.y,b.angle) for b in B])
        if end is not None and t>=end+.05: break
        for s_ in range(SUB):
            tt=t+s_*dt
            if full is None and tt>=nxt and tt>until:
                FT=np.fft.rfft2(taken().astype(np.float32)); q=None; c=None; AN=lambda: (rg.normal(0,.3,2),np.arange(-4,5)*.13,np.arange(24)*math.pi/12)
                def try_(c):
                    for a_ in AN():
                        z=place(c,a_,FT)
                        if z: return z
                if left and fails<e.get("shakes",2): c=left[0]; q=try_(c)
                else:      # both shakes are used: whoever finds no place is left out, the next ones may try
                    for c in skip+left[:8]:
                        q=try_(c)
                        if q: break
                if q:
                    r=math.sqrt(D[c]["km2"])*k; m=max(.05,r*r/400); b=pm.Body(m,1); H=hull(c); b.position=(q[0],q[1]); b.angle=q[2]; P_=[pm.Poly(b,[tuple(v) for v in h],radius=.5) for h in H]
                    for z in P_: z.friction=.13; z.elasticity=.06; z.mass=m*z.area/max(1e-9,sum(w.area for w in P_))
                    b.velocity=(0,260); sp.add(b,*P_); B.append(b); C.append(c); P0.append(q); drop.append(tt); used+=D[c]["km2"]; nxt=tt+max(1/60,ga+gb*(min(1.2,len(C)/N0))**3)
                    if c in skip: skip.remove(c)
                    else: j=left.index(c); skip+=left[:j]; left=left[j+1:]
                elif fails<e.get("shakes",2): fails+=1; shakes.append(tt); until=tt+1.30
                else: full=tt; op=full+e.get("rest",3.5); end=op+1.5; who=e["who"] if e.get("who") in skip+left[:8] else max([c for c in skip+left[:8] if c not in QUIET] or skip+left[:8] or [""],key=lambda c:PEO.get(c,0))
            if op is not None and not opened and tt>=op: opened=True; sp.remove(*W); sp.gravity=(0,GR*1.9); [b.activate() for b in B]
            if opened: pass
            elif tt<until: u=tt-shakes[-1]; w=max(0,min(1,u/.1,(1.0-u)/.2)); sp.gravity=(w*7000*math.sin(2*math.pi*4.6*u),GR*(1+.6*w)-w*6200*max(0.,math.sin(2*math.pi*9.2*u)))
            else: sp.gravity=(0,GR)
            for b in B:
                if "vm" in e and not opened and b.mass<.3 and b.velocity.length>e["vm"]: b.velocity=b.velocity*(e["vm"]/b.velocity.length)      # a tiny tile must not jump through the edge
                if b.velocity.length>(1500 if not opened else 4000): b.velocity=b.velocity*((1500 if not opened else 4000)/b.velocity.length)
            sp.step(dt)
        t+=1/60
        if t>40: print("!! too long"); break
    n=len(B); A=np.full((len(F),n,3),np.nan,np.float32)
    for q,a in enumerate(F):
        if a: A[q,:len(a)]=a
    I=int(op*60); out=sum(1 for p in A[I] if not inside.contains_point(p[:2])); cap=np.cumsum([D[c]["km2"] for c in order]); byarea=int((cap<=land).sum()); print(f"{name} {e['of']:12s} countries: {n} | full at {full:.2f} end {end:.2f} | shaken {[round(x,2) for x in shakes]} | filled {used/land*100:.1f} % | no room: {nice(who)} ({', '.join(nice(c) for c in skip+left[:4])}) | last: {', '.join(nice(c) for c in C[max(0,n-5):n])} | outside {out} | by area alone {byarea}"); np.savez_compressed(f,key=key,A=A,code=np.array(C),nxt=who,drop=np.array(drop),P0=np.array(P0),full=full,open=op,end=end,shakes=np.array(shakes),land=land,km2=np.array([D[c]["km2"] for c in C]),byarea=byarea,used=used); return np.load(f,allow_pickle=True)
class Pour(Short):
    COL=("#0A1236","#1B2A78","#4A2F9A"); G=.0
    def build(s):
        e=PO[s.nm]; s.e=e; z=simulate(s.nm); s.way=z["A"]; s.code=[str(c) for c in z["code"]]; s.T_=[float(x) for x in z["drop"]]; s.birth=z["P0"]; s.full,s.op,s.END=(float(z[k]) for k in("full","open","end")); s.shk=[float(x) for x in z["shakes"]]; s.nxt=str(z["nxt"]); s.km=np.cumsum(z["km2"]); s.cnt=len(s.code); s.art=[TL.Art(c,e["k"]) for c in s.code]; s.who=TL.Art(s.nxt,e["k"]) if s.nxt else None; r=wall(e); s.ring=r; s.out_=skia.Path(); s.out_.addPoly([skia.Point(float(a),float(b)) for a,b in r],True); s.talk={}; lines(s.nm); s.RJ=s.T.get("REJ",s.full+1.8)-s.full
        for k,_ in s.sc: y=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f"{s.d}/audio/{k}.mp3","-f","f32le","-ac","1","-ar","6000","-"]),np.float32); n=len(y)//100; v=np.sqrt((y[:n*100].reshape(n,100)**2).mean(1)); s.talk[k]=v/max(1e-6,np.percentile(v,95))
        s.chip={c:BO.flag(c) for c in s.code+([s.nxt] if s.nxt else [])}; s.ground_()
    def ground_(s):
        """everything that never changes: the ground, the outline with a shade of its own flag"""
        if not hasattr(s,"_bg"):
            e=s.e; q=surf(1440,2560); c=q.getCanvas(); c.scale(4/3,4/3); mx,my=(s.ring.min(0)+s.ring.max(0))/2; A,B,C=e.get("sky",("#2E6BE6","#123A93","#071238")); c.drawRect(skia.Rect.MakeWH(1080,1920),skia.Paint(Shader=skia.GradientShader.MakeRadial((540,float(my)),1180,[skia.Color(*hx(v)) for v in(A,B,C)],[0,.5,1])))
            for i in range(14): w=2*math.pi*i/14; z=skia.Path().moveTo(540,float(my)); z.lineTo(540+2200*math.cos(w),my+2200*math.sin(w)); z.lineTo(540+2200*math.cos(w+math.pi/14),my+2200*math.sin(w+math.pi/14)); z.close(); c.drawPath(z,P("#FFFFFF",.045))
            if e.get("stars"): g=np.random.default_rng(3); [c.drawCircle(float(g.uniform(0,1080)),float(g.uniform(0,1920)),float(.8+2.2*g.random()**3),P("#FFFFFF",float(.25+.6*g.random()))) for _ in range(190)]
            s._bg=q.makeImageSnapshot()
            q=surf(1440,2560); c=q.getCanvas(); c.clear(0); c.scale(4/3,4/3); c.save(); c.translate(0,16); c.drawPath(s.out_,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(0,0,.08,.55),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,16))); c.restore(); c.drawPath(s.out_,P("#050C2C")); im=s.home()
            if im: c.drawPath(s.out_,im)
            c.save(); c.clipPath(s.out_,skia.ClipOp.kIntersect,True); s.skin(c,e.get("skin")); c.restore()
            s._in=q.makeImageSnapshot(); q=surf(1440,2560); c=q.getCanvas(); c.clear(0); c.scale(4/3,4/3); c.drawPath(s.out_,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(1,.82,.25,.55),Style=skia.Paint.kStroke_Style,StrokeWidth=20,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9))); c.drawPath(s.out_,P("#0A1236",1,13)); c.drawPath(s.out_,P("#FFFFFF",1,7)); s._rim=q.makeImageSnapshot()
        return s._bg
    def skin(s,c,k):
        """what the ground of the outline is made of"""
        if not k: return
        b=s.out_.getBounds(); A,B=dict(sea=("#0F4F96","#051F4C"),moon=("#5B606E","#2A2D38"),mars=("#8E3F22","#45190C"),ice=("#4E7FA8","#244B70"),sand=("#5E3D18","#2C1A08"))[k]; c.drawRect(b,lin_(0,b.top(),0,b.bottom(),(A,B))); g=np.random.default_rng(5)
        if k=="sea":
            for j,y in enumerate(np.arange(b.top(),b.bottom(),34)):
                for x in np.arange(b.left()-20+(j%2)*38,b.right(),76): z=skia.Path().moveTo(float(x),float(y)); z.quadTo(float(x+9),float(y-9),float(x+18),float(y)); z.quadTo(float(x+27),float(y-9),float(x+36),float(y)); c.drawPath(z,P("#9CD0FF",.13,3))
        if k in("moon","mars"):
            for _ in range(70): r=float(6+58*g.random()**3); x,y=float(g.uniform(b.left(),b.right())),float(g.uniform(b.top(),b.bottom())); c.drawCircle(x,y,r,P("#000000",.16)); c.drawCircle(x+r*.10,y+r*.12,r*.9,P("#FFFFFF",.05)); c.drawCircle(x,y,r,P("#FFFFFF",.10,2))
        if k=="ice":
            for _ in range(26):
                x,y=float(g.uniform(b.left(),b.right())),float(g.uniform(b.top(),b.bottom())); z=skia.Path().moveTo(x,y); w=float(g.uniform(0,6.28))
                for _ in range(5): w+=float(g.normal(0,.6)); x+=42*math.cos(w); y+=42*math.sin(w); z.lineTo(x,y)
                c.drawPath(z,P("#DDF1FF",.16,2.5))
    def home(s):
        """the flag of the country that is filled, very dark"""
        o=s.e["of"]
        if len(o)!=2 and not s.e.get("flag"): return None
        b=s.out_.getBounds(); nm=s.e.get("flag",o); im=BO.flag(TL.ALT.get(nm,nm)); p=skia.Paint(AntiAlias=True,Shader=BO.sheet(im,(b.left(),b.top(),b.right(),b.bottom()),nm,None)); p.setAlphaf(.24); return p
    # ---- time
    def say(s,pre,t):
        for k,_ in s.sc:
            if k[0]==pre and 0<=t-s.AT[k]<s.DUR[k]: v=s.talk[k]; return float(min(1,v[min(len(v)-1,int((t-s.AT[k])*60))]))
        return 0.
    def count(s,t): return int(np.searchsorted(s.T_,t,side="right"))
    def wob(s,t):
        x=y=0.
        for a in s.shk:
            u=t-a
            if 0<u<1.0: w=max(0,min(1,u/.1,(1-u)/.2)); x+=-15*w*math.sin(2*math.pi*4.6*u); y+=-10*w*max(0.,math.sin(2*math.pi*9.2*u))
        return x,y
    # ---- the picture
    def draw(s,c,t):
        e=s.e; c.drawImageRect(s._bg,skia.Rect.MakeWH(1080,1920),LN); dx,dy=s.wob(t); W=skia.Rect.MakeWH(1080,1920); c.save(); c.translate(dx,dy); c.drawImageRect(s._in,W,LN)
        q=min(len(s.way)-1.,max(0.,t*60)); f=int(q); g=min(len(s.way)-1,f+1); w=q-f; last=s.count(t)
        for i in range(s.cnt):
            T=s.T_[i]; A=s.art[i]; n=.20 if A.R>9 else .12
            if T-n<=t<T or (t>=T and np.isnan(s.way[f,i,0])):
                u=min(1.,(t-T+n)/n); z=1+1.5*(1-u)**2; c.save(); c.translate(float(s.birth[i,0]),float(s.birth[i,1])-60*(1-u)); c.rotate(math.degrees(float(s.birth[i,2]))); c.scale(z,z); A.draw(c,lw=s.lw(A),al=min(1,u*1.6),turn=float(s.birth[i,2])); c.restore()
            elif t>=T:
                a=s.way[f,i]; b=s.way[g,i]; x,y,an=(lerp(float(a[k]),float(b[k]),w) for k in range(3))
                if y<2300: c.save(); c.translate(x,y); A.R>14 and t<s.op and s.under(c,A,an); c.rotate(math.degrees(an)); A.draw(c,lw=s.lw(A),turn=an); u=t-T; u<.16 and c.drawPath(A.path,P("#FFFFFF",.75*(1-u/.16))); c.restore()
        c.drawImageRect(s._rim,W,LN); s.reject(c,t); c.restore(); s.hud(c,t,last)
    def lw(s,A): return min(1.7,.10*math.sqrt(A.km2)*A.k)
    def under(s,c,A,an): c.save(); c.translate(2.,5.); c.rotate(math.degrees(an)); c.drawPath(A.path,P("#000820",.35)); c.restore()
    def reject(s,c,t):
        """the next country comes, finds no room and bounces off"""
        if not s.who: return
        T=s.full+s.RJ; u=t-T; A=s.who; x0=s.e.get("rx",540.); y0=s.e.get("ry",float(s.ring[:,1].mean()))
        if u<-.25 or u>1.3: return
        if u<0: v=(u+.25)/.25; z=1+1.6*(1-v)**2; x,y,an=x0,y0-80*(1-v),0.; a=min(1,v*1.6)
        else: v=u/1.0; z=1+.9*v; x=x0+620*v*v+120*v; y=y0-760*v+560*v*v; an=300*v*v; a=1
        c.save(); c.translate(x,y); c.rotate(an); c.scale(z,z); A.draw(c,lw=1.8,al=a,turn=math.radians(an)); 0<=u<.35 and c.drawPath(A.path,P("#FF2D3D",.85*(1-u/.35))); c.restore()
        if 0<=u<.3: c.drawCircle(x0,y0,40+620*u,P("#FFFFFF",1-u/.3,14*(1-u/.3)+1))
    def hud(s,c,t,n):
        e=s.e; F=s.full; res=sm(t,F+.10,.18)*(1-sm(t,s.op+.80,.14)); u=1+.05*math.exp(-3*t)*math.cos(18*t); A=(1-sm(t,F+.10,.18)) if t<s.op else pop(t,s.op+.98,.22)
        if A>0: q1,q2=e.get("q1","HOW MANY COUNTRIES"),"FIT INSIDE "+e["name"]+"?" if "q2" not in e else e["q2"]; c.save(); c.translate(540,210); c.scale(u,u); c.translate(-540,-210); text(c,q1,540,150,fit(q1,80,800,960),"#FFFFFF",A,800,out=11); text(c,q2,540,268,fit(q2,122,800,980),"#FFD23F",A,800,out=16); c.restore()
        if res>0: g=pop(t,F+.10,.35); c.save(); c.translate(540,210); c.scale(g,g); c.translate(-540,-210); text(c,f"{s.cnt} COUNTRIES",540,170,fit(f"{s.cnt} COUNTRIES",134,800,980),"#FFD23F",res,800,out=16); q=e.get("res","FIT INSIDE "+e["name"]+"!"); text(c,q,540,272,fit(q,84,800,960),"#FFFFFF",res,800,out=12); c.restore(); u=sm(t,F+s.RJ+.02,.2)*res; u>0 and s.nxt and text(c,f"no room for {the(s.nxt,nice(s.nxt))}!",540,346,fit(f"no room for {the(s.nxt,nice(s.nxt))}!",54,800,900),"#FF9BA3",u,800,out=9)
        # the counter and the newest country
        y=1452; gone=sum(1 for i in range(n) if t>s.op and not np.isnan(s.way[min(len(s.way)-1,int(t*60)),i,1]) and s.way[min(len(s.way)-1,int(t*60)),i,1]>1420); m=n-gone if t>s.op else n; b=max((math.exp(-9*(t-s.T_[i])) for i in range(max(0,n-1),n)),default=0) if t<F else 0; rr(c,208,y,664,196,34,"#070F35",.86); rr(c,208,y,664,196,34,"#FFFFFF",.95,5); c.save(); c.translate(362,y+104); c.scale(1+.10*b,1+.10*b); text(c,str(m),0,20,128,"#FFD23F",1,800,out=8); c.restore(); text(c,"COUNTRIES" if m!=1 else "COUNTRY",362,y+172,36,"#FFFFFF",1,800)
        if n>0:
            k=s.code[n-1]; im=s.chip[k]; hh=84.; ww=min(150.,hh*im.width()/im.height()); hh=ww*im.height()/im.width(); X=690.; Y=y+66; r=skia.Rect.MakeXYWH(X-ww/2,Y-hh/2,ww,hh); c.drawRect(r.makeOutset(4,4),P("#FFFFFF")); c.drawImageRect(im,r,LN); text(c,nice(k),X,y+158,fit(nice(k),44,800,330),"#FFFFFF",1,800)
        for j,(x,f) in enumerate(((104,cast.gut),(976,cast.mth))):
            win=s.e.get("best"); ch=.55*sm(t,F+.4,.2)*(1-sm(t,s.op,.2)) if win==j else 0.; sad=win is not None and win!=j and t>F+.4; jm=.18*abs(math.sin((t-s.shk[0])*9)) if any(0<t-a<1. for a in s.shk) else (.16*abs(math.sin((t-F)*7)) if ch>.1 else 0.); md=.15 if sad else .9; lk=((.45 if j==0 else -.45),-.35); sh_=.8*(sm(t,s.op,.1)*(1-sm(t,s.op+.9,.2))); sp_=s.say("gm"[j],t); f(c,x,1652,176,t,sp_,md,0.,lk,jump=jm,cheer=ch,shock=sh_) if j==0 else f(c,x,1652,176,t,sp_,md,lk,jump=jm,cheer=ch,shock=sh_)
            k="gm"[j]+"B"
            if s.e.get("bet"): a=pop(t,s.T["BET"][j],.25)*(1-sm(t,s.op+.5,.2)); v=s.e["bet"][j]; col=("#FF8A1F","#2F7BFF")[j]; a>0 and s.bet(c,x,1452-(0 if j==0 else 0),str(v),col,a,1.+.25*ch)
        if t>F and t<s.op+.6: cast.confetti(c,t,F+.12,1.,5,90)
    def bet(s,c,x,y,tx,col,a,z):
        c.save(); c.translate(x,y-40); c.scale(a*z,a*z); rr(c,-74,-46,148,88,26,"#FFFFFF"); p=skia.Path().moveTo(-16,38).lineTo(16,38).lineTo(0,62).close(); c.drawPath(p,P("#FFFFFF")); text(c,tx,0,24,66,col,1,800); c.restore()
    # ---- sound
    def sounds(s):
        E=[]; n=s.cnt
        for i,T in enumerate(s.T_):
            r=math.sqrt(s.art[i].km2)*s.e["k"]; x=(float(s.birth[i,0])-540)/540; E.append((T+.02,"mar",s.note(T,58+34*i/max(1,n-1)),min(.42,.16+.005*r),.6*x)); r>28 and E.append((T+.10,"thud",130-.5*min(r,120),min(.9,.25+r/160),.5*x))
        for a in s.shk: E+=[(a+.06+i/9.2,"thud",70.,.75,(-.4,.4)[i%2]) for i in range(9)]+[(a+.05+.031*i,"mar",50+((i*7)%19),.10,(-.6,.6)[i%2]) for i in range(31)]
        F=s.full; E+=[(F+.10+.07*i,"bell",s.note(F,(72,76,79,84,88)[i]),.34,0.) for i in range(5)]+[(F+.10,"thud",56.,1.1,0.)]; J=F+s.RJ; E+=[(J,"thud",95.,1.1,0.),(J+.01,"mar",s.note(J,62),.5,0.),(J+.09,"mar",s.note(J,57),.4,.3)]+[(s.op+.03+.021*i,"mar",92-.9*i,.12,(-.5,.5)[i%2]) for i in range(36)]; return E
    def slide(s,f0,f1,d,g=.16): u=np.arange(int(d*48000))/48000; f=f0*(f1/f0)**(u/d)*(1+.012*np.sin(2*PI*7*u)); y=np.sin(2*PI*np.cumsum(f)/48000)*np.minimum(1,np.minimum(u/.02,(d-u)/.12).clip(0))*g; return np.stack([y,y],1).astype(np.float32)
    def track(s,out): s.UI=[(.02,"whoosh"),(s.full+.04,"whoosh"),(s.full+s.RJ-.2,"whoosh"),(s.op,"whoosh"),(s.op+.3,"whoosh")]; return super(March,s).track(out)
    def bed(s,n):
        a=s.T_[0]; A,B=s.shk[0],s.shk[-1]+1.1; F,O=s.full,s.op; z=lambda *v: [(x+.001,q) for x,q in v]; x=1.3*s.music(n,dict(pluck=z((0,.9),(a,.8),(A,.35),(B,.9),(F,1.),(O,0.)),bass=z((0,.8),(A,.25),(F-.3,.0),(F,1.),(O,0.)),pad=z((0,.5),(A,.7),(F,.6),(O,.4)),kick=[(0,.5),(a,.7),(A-.02,.85),(A,0.),(F-.02,0.),(F,1.),(O-.02,1.),(O,0.)],hat=[(0,.1),(a,.18),(A-.02,.22),(A,0.),(F,.2),(O,0.)],fast=[(0,.3),(a,.5),(A-.02,1.),(A,.2),(F-.02,.3),(F,.85),(O,0.)],rise=[(max(a,A-2.),A,.35),(F-1.2,F,.4)]),[(F,1.)])
        for t0,y in((s.full+s.RJ+.02,s.slide(260,900,.55,.11)),(O+.02,s.slide(1300,150,.95,.12))): i=int(t0*48000); m=min(len(y),n-i); x[i:i+m]+=y[:m]
        return x
    @classmethod
    def cut(cl,name):
        d=MH+"/../"+name; src=os.environ["WORK"]+"/wrong/"+name+"/"; e=PO[name]; z=simulate(name); D={}; AT={}; SC=[]; M=dict(f=float(z["full"]),s=float(z["shakes"][0]),o=float(z["open"])); when=lambda a: M[a[0]]+float(a[1:] or 0) if isinstance(a,str) else a
        for k,(at,tx) in lines(name).items(): take(d,k,src+"rec/"+k,tx,D); AT[k]=round(when(at),3); SC.append([k,tx])
        AT["g2"]=round(max(AT["g2"],AT["m2"]+D["m2"]+.05),3); AT["m3"]=round(max(AT["m3"],AT["g2"]+D["g2"]+.06),3); AT["g0"]=round(max(AT["g0"],AT["m0"]+D["m0"]+.06),3); AT["m1"]=round(max(AT["m1"],AT["g0"]+D["g0"]+.06),3)
        o=sorted(AT,key=lambda k:AT[k]); [print("!! overlap",x,y,round(AT[x]+D[x]-AT[y],2)) for x,y in zip(o,o[1:]) if AT[x]+D[x]>AT[y]-.03]; T=dict(AT=AT,DUR=D,END=round(float(z["end"]),3),REJ=round(AT["g2"]-.1,3),BET=[AT[e["bk"][0]]+.2,AT[e["bk"][1]]+.5] if "bk" in e else [99,99]); json.dump(T,open(d+"/times.json","w"),indent=0); json.dump([x for k in o for x in SC if x[0]==k],open(d+"/script.json","w"),indent=0,ensure_ascii=False); print(name,{k:(AT[k],round(AT[k]+D[k],2)) for k in o},"full",round(M["f"],2),"open",round(M["o"],2),"end",T["END"])
def lines(n):
    """the words of an episode; {n} = how many fit, {a} = how many by area alone, {x} = the one that finds no room"""
    import pours; return pours.lines(n,simulate(n))
if __name__=="__main__":
    n=sys.argv.pop(1)
    if sys.argv[1]=="sim": [simulate(k,"force" in sys.argv) for k in n.split(",")]
    elif sys.argv[1]=="say": d=os.environ["WORK"]+"/wrong/"+n; V=lines(n); os.makedirs(d+"/rec",exist_ok=True); [(os.makedirs(f"{d}/{v}",exist_ok=True),json.dump([[k,x[1]] for k,x in V.items() if k[0]==v],open(f"{d}/{v}/script.json","w"))) for v in "gm"]; print(n,V)
    elif sys.argv[1]=="cut": os.makedirs(MH+"/../"+n,exist_ok=True); Pour.cut(n)
    elif sys.argv[1]=="meta": import pours; pours.meta(n,simulate(n))
    else: Pour(n).cli()
