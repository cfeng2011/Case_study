"""Shorts: a seesaw weighs countries by their people. Gut stands on the left end, Math on the right one; balls drop into two glass tanks, and at the end the winner jumps and the loser gets launched.
Real 2D physics for the balls (Chipmunk through pymunk): the area of a ball is its people. The seesaw leans by the difference of the two sums, like a balance with hanging pans, so it does not matter where a ball lies (1080x1920 units, drawn at 1440x2560, 60 pictures a second).
python3 en/b3/seesaw.py NAME say | cut | sim | look T1,T2,… [COLS] [TILE] | video | audio | meta        episodes: duels.py"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tall import *
import board as BO,pickle
from board import flag
from duels import DU,PE
sys.path.append(MH+"/../x06"); import cast
PX,PY=505.,1322.; XI,XO,XE=42.,350.,470.; TH=300.; LIM=.190; GY=1440.; GR=2300.; LN=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear); ORA,BLU="#FF8A1F","#2F7BFF"
MAPY=572.; MAPW=1180.
# ---- the world in an equal-area map (Equal Earth)
def eearth(r):
    """ring (longitude, latitude) → points on the picture"""
    l=r[:,0]-11.; l=l-360*round(float(l.mean())/360); l,f=np.radians(l),np.radians(r[:,1]); a,b,c,d=1.340264,-.081106,.000893,.003796; q=np.arcsin(math.sqrt(3)/2*np.sin(f)); k=MAPW/5.4133
    return np.stack([540+k*2*math.sqrt(3)*l*np.cos(q)/(3*(9*d*q**8+7*c*q**6+3*b*q**2+a)),MAPY+40-k*(d*q**9+c*q**7+b*q**3+a*q)],1)
def world():
    f=BO.CACHE+f"world{MAPW:.0f}.pkl"
    if os.path.exists(f): D=pickle.load(open(f,"rb"))
    else:
        import geo9; own,rest=geo9.countries(BO.ATLAS,set(PE)); own["ru"]=BO.merge([[np.stack([r[:,0]+(360 if r[:,0].mean()<0 else 0),r[:,1]],1) for r in p] for p in own["ru"]]); [own.update({c:BO.merge(own[c])}) for c in BO.GROW]; D=dict(own={},rest=[])
        def put(P,small):
            o=[]
            for p in P:
                g=[BO.thin(eearth(BO.dense(np.asarray(r,float),3.)),.22) for r in p]
                if len(g[0])>3 and BO.area(g[0])>small: o.append([q.astype(np.float32) for j,q in enumerate(g) if len(q)>3 and (j==0 or BO.area(q)>1)])
            return o
        for c,P in own.items():
            v=put(P,.35); big=max(P,key=lambda p: BO.area(np.asarray(p[0],float))); D["own"][c]=(v,eearth(np.asarray(big[0],float)).mean(0),sum(BO.area(g[0]) for g in v))
        D["rest"]=[g for n,P in rest if "ntarctic" not in n for g in put(P,.6)]; pickle.dump(D,open(f,"wb"))
    return {c:(BO.path(v),(float(m[0]),float(m[1])),a) for c,(v,m,a) in D["own"].items()},BO.path(D["rest"])
AIMB=dict(cn=(.30,.42,1.),us=(.36,.5,1.),my=(.36,.5,1.),au=(.52,.5,.86),nz=(.5,.5,.9),gr=(.42,.5,1.),sg=(.42,.5,1.),pk=(.60,.5,1.),uy=(.38,.5,1.),pt=(.42,.5,1.))      # middle of the ball on the flag, and how large the flag is
class Seesaw(Short):
    COL=("#0A1236","#1B2A78","#4A2F9A"); G=.0
    def build(s):
        e=DU[s.nm]; s.e=e; s.wld,s.rest=world(); s.T_=[]; s.side=[]; s.code=[]; s.val=e.get("val",PE); tot=[sum(s.val[c] for c in e[k][1]) for k in "LR"]; s.tot=tot; s.win=int(tot[1]>tot[0]); big=max(tot); one=max(max(s.val[c] for c in e[k][1]) for k in "LR")
        s.RS=min(math.sqrt((XO-XI)*e.get("heap",262.)*.80/math.pi/big),143./math.sqrt(one)); s.rof=lambda c: max(5.5,s.RS*math.sqrt(s.val[c]))
        for j,k in enumerate("LR"):
            L=sorted(e[k][1],key=lambda c:s.val[c]); a,b=e["f"+k.lower()]; g=np.array([.10+(s.rof(c)/40)**.8 for c in L]); q=np.concatenate([[0],np.cumsum(g[1:])]); q=a+(b-a)*(q/max(1e-9,q[-1])); q=np.array(e["at"][k]) if k in e.get("at",{}) else q
            for c,t in zip(L,q): s.code.append(c); s.side.append(j); s.T_.append(float(t))
        o=np.argsort(s.T_,kind="stable"); s.code=[s.code[i] for i in o]; s.side=[s.side[i] for i in o]; s.T_=[s.T_[i] for i in o]; s.r=[s.rof(c) for c in s.code]; s.J=e["jump"]; s.SL=s.J+.36; s.sim(); s.talk={}; s._coin={}
        for k,_ in s.sc: y=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f"{s.d}/audio/{k}.mp3","-f","f32le","-ac","1","-ar","6000","-"]),np.float32); n=len(y)//100; v=np.sqrt((y[:n*100].reshape(n,100)**2).mean(1)); s.talk[k]=v/max(1e-6,np.percentile(v,95))
        [s.coin(i) for i in range(len(s.code))]; s.back()
    # ---- physics
    def sim(s):
        import pymunk as pm; key=json.dumps([s.code,[round(t,3) for t in s.T_],[round(r,3) for r in s.r],s.J,s.END,XI,XO,XE,TH,LIM,GR,s.e.get("sens",.13),s.e.get("seed",3),14]); f=os.environ["WORK"]+f"/saw/{s.nm}.npz"; os.makedirs(os.path.dirname(f),exist_ok=True)
        if os.path.exists(f):
            z=np.load(f)
            if str(z["key"])==key: s.an,s.X,s.hit=z["an"],z["X"],z["hit"]; return
        sp=pm.Space(); sp.gravity=(0,GR); sp.iterations=40; sp.collision_slop=.1; M=max(s.tot); arm=(XI+XO)/2; beam=pm.Body(body_type=pm.Body.KINEMATIC); beam.position=(PX,PY); sp.add(beam); W=[]; OM=2*math.pi*.85; ZE=.34; av=0.; sen=s.e.get("sens",.13)
        for q in(-1,1):
            for a,b in(((XI,-26),(XO,-26)),((XI,-26),(XI-6,-26-TH)),((XO,-26),(XO+6,-26-TH)),((XI-6,-26-TH),(XI-30,-900)),((XO+6,-26-TH),(XO+30,-900)),((XI,-34),(XI+36,-26)),((XO-36,-26),(XO,-34))): z=pm.Segment(beam,(q*a[0],a[1]),(q*b[0],b[1]),6); z.friction=.35; z.elasticity=.12; W.append(z)
        sp.add(*W); n=len(s.code); B=[None]*n; N=int(round(s.END*60))+1; an=np.zeros(N); X=np.full((N,n,3),np.nan,np.float32); hit=np.zeros((n,2)); SUB=10; dt=1/60/SUB; rg=np.random.default_rng(s.e.get("seed",3)); pv_=[(0,0)]*n; kin=False; gone=set(); sgn=1 if s.win else -1; th0=0.; boost=False
        def want(t):      # the winner leaves the ground, the seesaw swings back, then it slams down
            u=t-s.J
            if u<.36: w=u/.36; w=w*w*(3-2*w); return lerp(th0,-sgn*.105,w)
            w=min(1,(u-.36)/.06); v=max(0,u-.42); return lerp(-sgn*.105,sgn*.232,w)+sgn*.020*math.exp(-6*v)*math.sin(30*v)*(w>=1)
        for fr in range(N):
            t=fr/60; an[fr]=beam.angle
            for i,b in enumerate(B):
                if b and not(i in gone and (b.position.y<-s.r[i]-60 or X[fr-1,i,1]!=X[fr-1,i,1])): X[fr,i]=(b.position.x,b.position.y,b.angle)
            for j in range(SUB):
                tt=t+j*dt
                for i in range(n):
                    if B[i] is None and tt>=s.T_[i]:
                        r=s.r[i]; q=1 if s.side[i] else -1; a=beam.angle; lx=q*arm; ly=-26-TH-r-30; w=max(0,(XO-XI)/2-r-10); lx+=rg.uniform(-w,w)*.8; x=PX+lx*math.cos(a)-ly*math.sin(a); y=PY+lx*math.sin(a)+ly*math.cos(a); m=max(.08,s.val[s.code[i]]/1e6); b=pm.Body(m,pm.moment_for_circle(m,0,r)*1.5); b.position=(x,y); b.velocity=(0,820); c=pm.Circle(b,r); c.friction=.32; c.elasticity=.16; sp.add(b,c); B[i]=b; pv_[i]=(0,820)
                if not kin and tt>=s.J: kin=True; th0=beam.angle
                if kin: beam.angular_velocity=(want(tt+dt)-beam.angle)/dt
                else:
                    d=sum((1 if s.side[i] else -1)*s.val[s.code[i]] for i in range(n) if hit[i,0]>0)/M; go=LIM*max(-1.,min(1.,d/sen)); av+=(-OM*OM*(beam.angle-go)-2*ZE*OM*av)*dt; nx=beam.angle+av*dt
                    if abs(nx)>LIM*1.12: nx=math.copysign(LIM*1.12,nx); av*=-.25
                    beam.angular_velocity=(nx-beam.angle)/dt
                if kin and not boost and tt>=s.J+.40:
                    boost=True; sp.gravity=(0,1500)
                    for i,b in enumerate(B):
                        if b and s.side[i]!=s.win: gone.add(i); [setattr(z,'sensor',True) for z in b.shapes]; b.velocity=(float(rg.uniform(-230,230)),-float(rg.uniform(2350,2950))); b.angular_velocity=float(rg.uniform(-9,9))
                for i,b in enumerate(B):
                    if b and s.r[i]>=22 and not(boost and s.side[i]!=s.win): b.angular_velocity-=(70*math.sin(b.angle)+7*b.angular_velocity)*dt      # big balls stand up again, like a roly-poly toy
                sp.step(dt)
                for i,b in enumerate(B):
                    if b:
                        if hit[i,0]==0:
                            dv=abs(b.velocity.y-pv_[i][1]-sp.gravity[1]*dt)+abs(b.velocity.x-pv_[i][0])
                            if dv>60: hit[i]=(tt,min(1.5,abs(pv_[i][1])/1500))
                        pv_[i]=(b.velocity.x,b.velocity.y)
        s.an,s.X,s.hit=an,X,hit; np.savez_compressed(f,key=key,an=an,X=X,hit=hit)
    def ang(s,t): q=min(len(s.an)-1,max(0,t*60)); i=int(q); j=min(len(s.an)-1,i+1); return lerp(float(s.an[i]),float(s.an[j]),q-i)
    def spot_(s,t,lx,ly): a=s.ang(t); return PX+lx*math.cos(a)-ly*math.sin(a),PY+lx*math.sin(a)+ly*math.cos(a)
    # ---- pictures that stay
    def coin(s,i):
        """a country as a ball, at its size"""
        c_=s.code[i]
        if c_ not in s._coin:
            r=s.r[i]; k=1440/1080*(1.5 if r<30 else 1.05); R=r*k; q=surf(int(2*R+8),int(2*R+8)); c=q.getCanvas(); c.clear(skia.ColorTRANSPARENT); m=R+4; im=flag(c_); u,v,y=AIMB.get(c_,(.5,.5,1.)); z=max(2*R/im.width(),2*R/im.height())*y; M_=skia.Matrix(); M_.setScale(z,z); M_.postTranslate(m-u*im.width()*z,m-v*im.height()*z); c.save(); c.clipPath(skia.Path().addCircle(m,m,R),skia.ClipOp.kIntersect,True); c.drawCircle(m,m,R,skia.Paint(AntiAlias=True,Shader=im.makeShader(skia.TileMode.kClamp,skia.TileMode.kClamp,LN,M_))); lw=max(1.6*k,.06*R); c.drawCircle(m,m,R-lw*.4,P("#FFFFFF",1,lw))
            c.drawCircle(m,m,R,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((m-.35*R,m-.45*R),1.6*R,[skia.Color4f(1,1,1,.42).toColor(),skia.Color4f(1,1,1,0).toColor(),skia.Color4f(0,0,.1,.10).toColor(),skia.Color4f(0,0,.1,.50).toColor()],[0,.32,.62,1]))); c.restore(); c.drawCircle(m,m,R,P("#0A1236",.55,max(1,.9*k))); s._coin[c_]=(q.makeImageSnapshot().withDefaultMipmaps(),(R+4)/k)
        return s._coin[c_]
    def back(s):
        if not hasattr(s,"_bg"):
            q=surf(1440,2560); c=q.getCanvas(); c.scale(4/3,4/3); c.drawRect(skia.Rect.MakeWH(1080,1920),lin_(0,0,0,900,("#071033","#0D2460","#143A8C")))
            for j,(x0,x1,a,b,d) in enumerate(((0,PX,"#FFB347","#FF8A1F","#E8590C"),(PX,1080,"#6FB1FF","#2F7BFF","#1746B8"))):
                c.save(); c.clipRect(skia.Rect.MakeLTRB(x0,806,x1,GY)); c.drawRect(skia.Rect.MakeLTRB(x0,806,x1,GY),skia.Paint(Shader=skia.GradientShader.MakeRadial((PX,GY-40),760,[skia.Color(*hx(a)),skia.Color(*hx(b)),skia.Color(*hx(d))],[0,.5,1])))
                for i in range(12): w0=math.pi+math.pi*i/12; z=skia.Path().moveTo(PX,GY); z.lineTo(PX+1500*math.cos(w0),GY+1500*math.sin(w0)); z.lineTo(PX+1500*math.cos(w0+math.pi/24),GY+1500*math.sin(w0+math.pi/24)); z.close(); c.drawPath(z,P("#FFFFFF",.10))
                c.restore()
            for j,(x0,x1,a,b) in enumerate(((0,PX,"#B8420A","#5E1E04"),(PX,1080,"#12379A","#081B52"))): c.drawRect(skia.Rect.MakeLTRB(x0,GY,x1,1920),lin_(0,GY,0,1920,(a,b)))
            c.drawRect(skia.Rect.MakeLTRB(0,GY-5,1080,GY+5),P("#FFFFFF",.85)); c.drawRect(skia.Rect.MakeLTRB(PX-5,806,PX+5,1920),P("#FFFFFF",.9)); c.drawRect(skia.Rect.MakeLTRB(0,801,1080,811),P("#FFFFFF",.9)); c.save(); c.clipRect(skia.Rect.MakeLTRB(0,0,1080,801)); c.drawPath(s.rest,P("#4C69A8",.55)); oth=skia.Path()
            for k,(p,m,a) in s.wld.items():
                if k not in s.code: oth.addPath(p)
            c.drawPath(oth,P("#6E8BC8",.80)); c.drawPath(oth,P("#0B1F55",.8,1.)); c.restore(); s._bg=q.makeImageSnapshot()
        return s._bg
    # ---- time
    def say(s,pre,t):
        for k,_ in s.sc:
            if k[0]==pre and 0<=t-s.AT[k]<s.DUR[k]: v=s.talk[k]; return float(min(1,v[min(len(v)-1,int((t-s.AT[k])*60))]))
        return 0.
    def sums(s,t):
        o=[0.,0.]
        for i,c in enumerate(s.code):
            h=s.hit[i,0] or s.T_[i]+.3; o[s.side[i]]+=s.val[c]*sm(t,h-.02,.22)
        return o
    def num(s,v): d=s.e.get("dec",0); return f"{v/1e6:,.{d}f}"
    # ---- the picture
    def draw(s,c,t):
        e=s.e; c.drawImageRect(s.back(),skia.Rect.MakeWH(1080,1920),LN); K=s.SL; res=sm(t,K+.10,.25); out=sm(t,s.END-.32,.3)
        # the map
        for i,k in enumerate(s.code):
            p,m,a=s.wld[k]; T=s.T_[i]-.5; col=(ORA,BLU)[s.side[i]]; u=t-T; c.drawPath(p,P(col if u<0 else ("#8A4A12","#12357E")[s.side[i]])); 0<=u<.35 and c.drawPath(p,P("#FFFFFF",1-u/.35)); c.drawPath(p,P("#FFFFFF",.75 if u<0 else .25,1.1))
            if a<9: c.drawCircle(m[0],m[1],3.4,P(col if u<0 else "#DDE6FF",1 if u<0 else .5))
        a_=s.ang(t); sh=(6*math.exp(-9*(t-K))*math.sin(70*(t-K)) if t>K else 0.); c.save(); c.translate(0,sh); s.saw(c,t,a_)
        # balls on their way and in the tanks
        q=min(len(s.X)-1,t*60); f=int(q); g=min(len(s.X)-1,f+1); w=q-f; order=sorted(range(len(s.code)),key=lambda i:s.r[i])
        for i in order:
            T=s.T_[i]; r=s.r[i]; im,R=s.coin(i); lost=s.side[i]!=s.win
            if T-.5<=t<T:
                u=(t-T+.5)/.5; x0,y0=s.wld[s.code[i]][1]; x1,y1=(float(v) for v in s.X[min(len(s.X)-1,int(math.ceil(T*60))+1),i,:2]) if not np.isnan(s.X[min(len(s.X)-1,int(math.ceil(T*60))+1),i,0]) else (x0,900.); v=u*u*(3-2*u); x=lerp(x0,x1,v); y=lerp(y0,y1,u*u)-120*math.sin(PI*u)*(1-u); z=lerp(.12,1.,sm(u,0,.7)); s.put(c,i,im,x,y,0.,R*z)
            elif t>=T and not np.isnan(s.X[f,i,0]):
                x,y,an=(lerp(float(s.X[f,i,k]),float(s.X[g,i,k]),w) for k in range(3)); y>-300 and s.put(c,i,im,x,y,an,R)
        s.glass(c,t,a_); c.restore(); s.tags(c,t); s.hud(c,t,res,out)
        if out>0: [c.drawRect(skia.Rect.MakeXYWH(0 if j%2 else 1080*(1-out),j*240,1080*out,240),P((ORA,BLU)[j%2])) for j in range(8)]
        elif t<.22: o=1-sm(t,0,.22); [c.drawRect(skia.Rect.MakeXYWH(0 if (j+1)%2 else 1080*(1-o),j*240,1080*o,240),P((ORA,BLU)[j%2])) for j in range(8)] if s.e.get("wipe",0) else None
    def put(s,c,i,im,x,y,an,R):
        c.save(); c.translate(x,y); R>20 and c.drawCircle(3,7,R*.97,P("#020A2A",.28)); c.rotate(math.degrees(an)); c.drawImageRect(im,skia.Rect.MakeXYWH(-R,-R,2*R,2*R),LN)
        if s.r[i]>=26: face(c,0,0,R*.94,look=(0.,.15),mood=s.mood(i),blink=1. if (s.t+i*.37)%3.3<.1 else 0.,big=1.05+.3*(s.t>s.SL and s.side[i]!=s.win),sep=.40)
        c.restore()
    def mood(s,i): return (1. if s.side[i]==s.win else -1.) if s.t>s.J else .8
    def saw(s,c,t,a):
        """the stand, the beam and the two on its ends"""
        z=skia.Path().moveTo(PX,PY-8).lineTo(PX+70,GY).lineTo(PX-70,GY).close(); c.drawPath(z,lin_(PX-70,0,PX+70,0,("#F4F7FF","#AEBEEA"))); c.drawPath(z,P("#0A1236",.8,5)); c.save(); c.translate(PX,PY); c.rotate(math.degrees(a))
        c.drawRoundRect(skia.Rect.MakeLTRB(-XE-8,-20,XE+8,16),16,16,P("#0A1236")); c.drawRoundRect(skia.Rect.MakeLTRB(-XE-3,-15,XE+3,11),12,12,lin_(0,-15,0,11,("#FFE27A","#F2A51E"))); [c.drawRect(skia.Rect.MakeLTRB(x,-15,x+14,11),P("#0A1236",.16)) for x in range(-450,451,60)]
        for q in(-1,1): rr(c,*( (XI-10,) if q>0 else (-XO-10,)),-40,XO-XI+20,24,8,"#0A1236"); rr(c,(XI-6 if q>0 else -XO-6),-36,XO-XI+12,16,6,BLU if q>0 else ORA)
        c.restore(); s.two(c,t,a,front=False)
        c.drawCircle(PX,PY-2,20,P("#0A1236")); c.drawCircle(PX,PY-2,13,P("#FFFFFF"))
    def two(s,c,t,a,front):
        h=156; J,K=s.J,s.SL
        for j in(0,1):
            q=(j*2-1); lx=q*((XO+XE)/2+8); x,y=s.spot_(t,lx,-14); w=j==s.win; lk=((.5 if j==0 else -.5),.35) if t<J else (0,.2); u=t-J; f=cast.gut if j==0 else cast.mth; sp_=s.say("gm"[j],t); jm=0.
            if w: jm=max(0,1.25*(1-((u-.18)/.18)**2)) if 0<u<.36 else .16*abs(math.sin((t-K)*7))*(t>K+.5); c.save(); c.translate(x,y); c.rotate(math.degrees(a)*.6); f(c,0,0,h,t,sp_,.9,0.,lk,jump=jm,cheer=sm(t,K+.1,.2)) if j==0 else f(c,0,0,h,t,sp_,.9,lk,jump=jm,cheer=sm(t,K+.1,.2)); c.restore()
            elif t<K+.03: c.save(); c.translate(x,y); c.rotate(math.degrees(a)*.6); ld=s.sums(t); ah=ld[j]>ld[1-j]; md=.9 if ah else .1; f(c,0,0,h,t,sp_,md,0.,lk,shock=.8*sm(t,J,.15)) if j==0 else f(c,0,0,h,t,sp_,md,lk,shock=.8*sm(t,J,.15)); c.restore()
            else:
                v=t-K; x0,y0=s.spot_(K,lx,-14); X=x0-q*70*v; Y=y0-1900*v+.5*1050*v*v
                if -200<Y<2000 and v<3: c.save(); c.translate(X,Y-h/2); c.rotate(-q*430*v); c.translate(0,h/2); f(c,0,0,h*(1+.25*min(1,v)),t,max(sp_,.6),-1.,shock=1.,arms=1.); c.restore()
    def glass(s,c,t,a):
        c.save(); c.translate(PX,PY); c.rotate(math.degrees(a))
        for q in(-1,1):
            p=skia.Path().moveTo(q*(XI-4),-34-TH).lineTo(q*XI,-38).lineTo(q*XO,-38).lineTo(q*(XO+4),-34-TH); c.drawPath(p,P("#FFFFFF",.10)); c.drawPath(p,P("#FFFFFF",.85,7)); c.drawLine(q*(XI+18),-60,q*(XI+16),-TH,P("#FFFFFF",.35,9))
        c.restore()
    def tags(s,c,t):
        """the name of a big country while it falls"""
        few=len(s.code)<=8; seen=[i for i in range(len(s.code)) if few or s.r[i]>=24]; nxt={i:min([s.T_[j]-.34 for j in seen if s.side[j]==s.side[i] and s.T_[j]>s.T_[i]],default=99.) for i in seen}
        for i,k in enumerate(s.code):
            if i not in nxt or len(s.e["LR"[s.side[i]]][1])==1: continue
            T=s.T_[i]-.34; a=pop(t,T,.16)*(1-sm(t,min(T+(1.6 if few else .95),nxt[i]-.10),.10))
            if a>0 and t<s.J:
                q=s.side[i]; x=PX+(XI+XO)/2*(1 if q else -1); nm=LD[k]["l"].replace("|"," "); sz=fit(nm,56,800,330); y=902 if s.r[i]<110 else 872; c.save(); c.translate(x,y); c.scale(a,a); text(c,nm,0,0,sz,"#FFFFFF",1,800,out=10); text(c,"+"+s.num(s.val[k])+" M",0,48,46,"#FFE27A",1,800,out=9); c.restore()
    def hud(s,c,t,res,out):
        e=s.e; u=1+.05*math.exp(-3*t)*math.cos(18*t); v=s.sums(t)
        if res<1: c.save(); c.translate(540,210); c.scale(u,u); c.translate(-540,-210); text(c,e.get("q1","WHO HAS"),540,150,76,"#FFFFFF",1-res,800,out=11); text(c,e.get("q2","MORE PEOPLE?"),540,272,fit(e.get("q2","MORE PEOPLE?"),134,800,960),"#FFD23F",1-res,800,out=16); c.restore()
        if res>0:
            k="LR"[s.win]; nm=e.get("name",e[k][0].replace("|"," ")); g=pop(t,s.SL+.10,.35); col=(ORA,BLU)[s.win]; c.save(); c.translate(540,200); c.scale(g,g); c.translate(-540,-200); text(c,nm,540,164,fit(nm,128,800,960),("#FFB04A","#7FB6FF")[s.win],1,800,out=16); text(c,e.get("won","HAS MORE PEOPLE!"),540,262,fit(e.get("won","HAS MORE PEOPLE!"),92,800,960),"#FFFFFF",1,800,out=13); c.restore(); d=abs(v[1]-v[0]); tx=e.get("by") or f"by {'only ' if d/min(v)<.02 else ''}{d/1e6:,.{e.get('dec',0)}f} million  (+{d/min(v)*100:.{e.get('pd',0)}f}%)"; text(c,tx,540,336,fit(tx,52,800,960),"#FFD23F",sm(t,s.SL+.35,.2),800,out=9)
        for j,k in enumerate("LR"):
            x0=34 if j==0 else PX+24; w=PX-58; nm=e[k][0]; ld=v[j]>=v[1-j] and v[j]>0; y=GY+22; rr(c,x0,y,w,176,26,"#0A1236",.74); rr(c,x0,y,w,176,26,"#FFFFFF" if ld else "#9FB2E0",1 if ld else .5,5); L=nm.split("|"); z=min(fit(q,48 if len(L)<2 else 31,800,w-30) for q in L); [text(c,q,x0+w/2,y+(50 if len(L)<2 else 32+i*28),z,("#FFB04A","#9CC8FF")[j],1,800) for i,q in enumerate(L)]; cn=e.get("count")==k; q=str(sum(1 for i in range(len(s.code)) if s.side[i]==j and (s.hit[i,0] or s.T_[i]+.3)<=t)) if cn else s.num(v[j]); text(c,q,x0+w/2,y+(124 if len(L)<2 else 128),fit(q,84 if len(L)<2 else 68,800,w-30),"#FFFFFF" if not cn else "#FFD23F",1,800); text(c,("countries · "+s.num(v[j])+" million") if cn else e.get("unit","million people"),x0+w/2,y+161,fit(("countries · "+s.num(v[j])+" million") if cn else "x",34,800,w-30),"#C9D6F8",1,800)
        a=(1-sm(t,e.get("names",2.55),.25))*sm(t,-.3,.25)
        if a>0:
            for j,k in enumerate("LR"):
                L=e[k][0].split("|"); z=min(fit(q,88 if len(L)<2 else 66,800,430) for q in L); [text(c,q,PX/2+4 if j==0 else PX+(1080-PX)/2-14,904+i*z*1.12-(len(L)-1)*z*.5,z,"#FFFFFF",a,800,out=12) for i,q in enumerate(L)]
            c.drawCircle(PX,1010,58,P("#0A1236",a)); c.drawCircle(PX,1010,58,P("#FFFFFF",a,6)); text(c,"VS",PX,1028,50,"#FFD23F",a,800)
        if t>s.SL: cast.confetti(c,t,s.SL+.15,1.,5,110)
    # ---- sound
    def sounds(s):
        E=[]; n=len(s.code)
        for i in range(n):
            h,v=s.hit[i]; r=s.r[i]; h=h or s.T_[i]+.3
            E.append((h,"mar",s.note(h,84-10*math.log2(max(1,r/5.5))),min(.5,.16+.010*r)*min(1.,1.3*max(.5,v)),-.5 if s.side[i]==0 else .5))
            if r>45: E.append((h,"thud",110-.35*r,min(1.,.35+r/190),-.3 if s.side[i]==0 else .3))
        K=s.SL; E+=[(s.J+.02,"bell",s.note(s.J,76),.3,0.),(K,"thud",48.,1.3,0.),(K+.05,"thud",62.,1.,0.)]+[(K+.25+.09*i,"bell",s.note(K,(72,76,79,84,88)[i]),.34,0.) for i in range(5)]; return E
    def slide(s,f0,f1,d,g=.16): u=np.arange(int(d*48000))/48000; f=f0*(f1/f0)**(u/d)*(1+.012*np.sin(2*PI*7*u)); y=np.sin(2*PI*np.cumsum(f)/48000)*np.minimum(1,np.minimum(u/.02,(d-u)/.12).clip(0))*g; return np.stack([y,y],1).astype(np.float32)
    def track(s,out): s.UI=[(.02,"whoosh"),(s.SL-.06,"whoosh"),(s.SL+.05,"whoosh"),(s.END-.36,"whoosh")]; return super(March,s).track(out)
    def bed(s,n):
        J,K,a,b=s.J,s.SL,s.e["fr"][0],s.e["fr"][1]; z=lambda *v: [(x+.001,q) for x,q in v]; x=1.35*s.music(n,dict(pluck=z((0,.9),(a,.6),(b,1.),(J-.02,1.),(J,0.),(K-.02,0.),(K,1.)),bass=z((0,.8),(J-.02,.8),(J,0.),(K-.02,0.),(K,1.)),pad=z((0,.5),(J-.02,.8),(J,0.),(K,.5)),kick=[(0,.6),(a-.01,.6),(a,.45),(b,.8),(J-.02,.8),(J,0.),(K-.02,0.),(K,1.)],hat=[(0,.1),(b,.2),(J-.02,.2),(J,0.),(K,.2)],fast=[(0,.3),(a,.35),(b,.95),(J-.02,.95),(J,0.),(K-.02,0.),(K,.8)],rise=[(max(a,J-2.2),J,.5)]),[(K,1.)])
        for t0,y in((s.J,s.slide(300,900,.34,.10)),(K+.02,s.slide(500,2600,1.0,.13))): i=int(t0*48000); m=min(len(y),n-i); x[i:i+m]+=y[:m]
        return x
    @classmethod
    def cut(cl,name):
        d=MH+"/../"+name; src=os.environ["WORK"]+"/wrong/"+name+"/"; e=DU[name]; D={}; AT={}; SC=[]
        for k,(at,tx) in e["V"].items(): take(d,k,src+"rec/"+k,tx,D); AT[k]=round(at,3); SC.append([k,tx])
        o=sorted(AT,key=lambda k:AT[k]); [print("!! overlap",x,y,round(AT[x]+D[x]-AT[y],2)) for x,y in zip(o,o[1:]) if AT[x]+D[x]>AT[y]-.03]; T=dict(AT=AT,DUR=D,END=e["END"]); json.dump(T,open(d+"/times.json","w"),indent=0); json.dump([x for k in o for x in SC if x[0]==k],open(d+"/script.json","w"),indent=0,ensure_ascii=False); print(name,{k:(AT[k],round(AT[k]+D[k],2)) for k in o})
def hx(a): return tuple(int(a[i:i+2],16) for i in(1,3,5))
def lin_(x0,y0,x1,y1,col): return skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(x0,y0),(x1,y1)],[skia.Color(*hx(q)) for q in col],[i/(len(col)-1) for i in range(len(col))]))
if __name__=="__main__":
    n=sys.argv.pop(1)
    if sys.argv[1]=="say": d=os.environ["WORK"]+"/wrong/"+n; os.makedirs(d+"/rec",exist_ok=True); [(os.makedirs(f"{d}/{v}",exist_ok=True),json.dump([[k,x[1]] for k,x in DU[n]["V"].items() if k[0]==v],open(f"{d}/{v}/script.json","w"))) for v in "gm"]; print(len(DU[n]["V"]),"lines")
    elif sys.argv[1]=="cut": os.makedirs(MH+"/../"+n,exist_ok=True); Seesaw.cut(n)
    elif sys.argv[1]=="meta": import duels; duels.meta(n)
    else: Seesaw(n).cli()
