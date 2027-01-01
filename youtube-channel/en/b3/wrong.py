"""Shorts: one flag on the map is wrong, four seconds to find it. Every round has another wrong one, and the first letters of the wrong countries spell an animal;
the last country is never shown, but the missing letter gives it away (1080x1920 units, drawn at 1440x2560, 60 pictures a second).
python3 en/b3/wrong.py NAME cut | look T1,T2,… [COLS] [TILE] | video | audio | meta      python3 en/b3/wrong.py fakes   (draws our own wrong flags)
One round = three bars of two seconds: four seconds to look, two to see the answer. The pictures of all tiles turn over in a wave, so nobody sees which one is swapped."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tall import *
from board import Board,flag,sheet,spot,CACHE
from fakes import EP,NAME,LAND
sys.path.append(MH+"/../x06"); import cast
RND,LOOK,FLIP,WAVE,WD,FD=6.,4.,.98,1.50,.24,.26      # a round; time to look; the right flag comes back; the wave starts (seconds after the answer); its spread; one turn
TOP="#FFFFFF"; LV=(("EASY","#4EE08A"),("MEDIUM","#FFD23F"),("HARD","#FF8A3D"),("VERY HARD","#FF5A5F")); LAST=("LAST ONE","#C58BFF")
LN=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
class Wrong(Short):
    COL=("#061A3E","#0D356F","#1B5FA8")
    def build(s):
        e=EP[s.nm]; s.e=e; s.RD=e["R"]; s.N=len(s.RD); s.word=e["word"]; assert len(s.word)==s.N and all(NAME[r[0]][0]==w for r,w in zip(s.RD,s.word)),(s.word,[NAME[r[0]] for r in s.RD]); s.reg=e["reg"]; s._aim={}; s.B=Board(s.reg,only=set(LAND[s.reg])); s.Z=[]
        for c,*_ in s.RD: p=s.B.p[c]; s.Z.append(min(4.4,max(1.25,560/max(p.w,p.h*.86))))
        mid=(540.,880.); s.dl=[]
        for i in range(s.N):      # when each tile turns in the wave that starts after round i
            q=s.B.p[s.RD[i][0]] if i<s.N-1 else None; x0,y0=(q.x,q.y) if q else mid; d={c:math.hypot(p.x-x0,p.y-y0) for c,p in s.B.p.items()}; m=max(d.values()); s.dl.append({c:WD*min(1,v/(.62*m)) for c,v in d.items()})
        s._pic={}; s.talk={}
        for k,_ in s.sc: y=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f"{s.d}/audio/{k}.mp3","-f","f32le","-ac","1","-ar","6000","-"]),np.float32); n=len(y)//100; v=np.sqrt((y[:n*100].reshape(n,100)**2).mean(1)); s.talk[k]=v/max(1e-6,np.percentile(v,95))
        [s.still(i,h) for i in range(s.N) for h in(False,True) if not(h and i==s.N-1)]; [s.near(i) for i in range(s.N-1)]; s.bare()
    # ---- pictures that stay the same during a round
    def pic(s,i,c):
        """which picture lies on country c when round i begins"""
        return s.RD[i][1] if i<s.N and c==s.RD[i][0] else c
    def ground(s,c,hole=None):
        B=s.B; c.drawPath(B.grid,P("#9CC8FF",.15,1.5)); [c.drawPath(B.every,P("#8FD0FF",a,w)) for w,a in((22,.10),(13,.14),(6,.20))]; c.save(); c.translate(0,15); c.drawPath(B.every,P("#020A1C",.55)); c.restore()
        for d in range(8,0,-1): c.save(); c.translate(0,d); c.drawPath(B.rest,P("#1B2A4C")); c.drawPath(B.land,P("#5E6E94" if d>3 else "#B4C2DE")); c.restore()
        c.drawPath(B.rest,P("#33466F")); c.drawPath(B.rest,P("#7E95C4",.55,1.2)); c.drawPath(B.land,P("#16284E"))
    def aim(s,name):
        q=AIM.get(name)
        if not q: return None
        if name not in s._aim: s._aim[name]=(q[0],q[1],*spot(s.reg,q[2],q[3]),q[4])
        return s._aim[name]
    def tile(s,c,p,name,a=1.):
        home=name==p.c; im=flag(TILE.get(name,name) if home else name); [c.drawPath(pa,skia.Paint(AntiAlias=True,Shader=sheet(im,b,name,s.aim(name) if home and j==0 else None),Alphaf=a)) for j,(pa,b) in enumerate(p.parts)]
        if name in EDGE: c.save(); c.clipPath(p.path,skia.ClipOp.kIntersect,True); c.drawPath(p.path,P(EDGE[name],a,11)); c.restore()
        c.drawPath(p.path,P("#0A1638",.45*a,3.6)); c.drawPath(p.path,P("#FFFFFF",.96*a,1.7))
    def still(s,i,hole=False):
        """the whole board of round i; hole: without the wrong tile"""
        if ("s",i,hole) not in s._pic:
            k=1.6; q=surf(int(1320*k),int(2040*k)); c=q.getCanvas(); c.clear(skia.ColorTRANSPARENT); c.scale(k,k); c.translate(120,60); s.ground(c); [s.tile(c,p,s.pic(i,a)) for a,p in s.B.p.items() if not(hole and a==s.RD[i][0])]; s._pic["s",i,hole]=q.makeImageSnapshot().withDefaultMipmaps()
        return s._pic["s",i,hole]
    def near(s,i):
        """the same place, as sharp as the camera comes close"""
        if ("n",i) not in s._pic:
            z=s.Z[i]; p=s.B.p[s.RD[i][0]]; w,h=1080/z*1.16,1920/z*1.16; k=1440/1080*z; q=surf(int(w*k),int(h*k)); c=q.getCanvas(); c.clear(skia.ColorTRANSPARENT); c.scale(k,k); x0,y0=p.x-w/2,p.y-h*(860/1920); c.translate(-x0,-y0); s.ground(c); [s.tile(c,q_,a) for a,q_ in s.B.p.items() if a!=s.RD[i][0]]; s._pic["n",i]=(q.makeImageSnapshot().withDefaultMipmaps(),x0,y0,w,h)
        return s._pic["n",i]
    def bare(s):
        if "b" not in s._pic: k=1.6; q=surf(int(1320*k),int(2040*k)); c=q.getCanvas(); c.clear(skia.ColorTRANSPARENT); c.scale(k,k); c.translate(120,60); s.ground(c); s._pic["b"]=q.makeImageSnapshot().withDefaultMipmaps()
        return s._pic["b"]
    # ---- time
    def say(s,pre,t):
        """how wide the mouth is for the lines that begin with this letter"""
        for k,_ in s.sc:
            if k[0] in pre and 0<=t-s.AT[k]<s.DUR[k]: v=s.talk[k]; return float(min(1,v[min(len(v)-1,int((t-s.AT[k])*60))]))
        return 0.
    def at_(s,t): i=min(s.N-1,int(t//RND)); return i,t-i*RND
    def wave(s,t):
        for i in range(s.N):
            w=(i*RND+LOOK+WAVE) if i<s.N-1 else s.END-(WD+FD)
            if 0<=t-w<WD+FD: return i,t-w
        return None
    def cam(s,t):
        """zoom of the map, the point it looks at, where that point is on the picture"""
        i,u=s.at_(t); p=s.B.p[s.RD[i][0]]; a=u-LOOK; br=(1+.016*sm(u,0,LOOK)*(1-sm(u,LOOK,.3)))*(1+.07*(1-sm(t,0,.6))+.07*sm(t,s.END-.5,.5))
        if i<s.N-1 and a>0:
            g=sm(a,0,.34)*(1-sm(a,WAVE-.02,.52)); z=s.Z[i]; return z**g*br,(p.x,p.y),(lerp(p.x,540.,g),lerp(p.y,860.,g)),g
        return br,(540.,872.),(540.,872.),0.
    # ---- the picture
    def draw(s,c,t):
        i,u=s.at_(t); a=u-LOOK; end=i==s.N-1; c.drawRect(skia.Rect.MakeWH(1080,1920),skia.Paint(Shader=skia.GradientShader.MakeRadial((540,820),1250,[0xFF1F68B5,0xFF0E3A78,0xFF061A3E],[0,.5,1]))); z,(px,py),(sx,sy),g=s.cam(t); w=s.wave(t); M=lambda: (c.translate(sx,sy),c.scale(z,z),c.translate(-px,-py)); big=skia.Rect.MakeXYWH(-120,-60,1320,2040)
        c.save(); M()
        if w:
            j,v=w; c.drawImageRect(s.bare(),big,LN); k=(j+1)%s.N
            for q,p in sorted(s.B.p.items(),key=lambda x:x[1].y):
                f=min(1,max(0,(v-s.dl[j][q])/FD)); old=s.pic(j,q) if j==s.N-1 else q; s.turned(c,p,old if f<.5 else s.pic(k,q),f*math.pi,6.*math.sin(math.pi*f))
        elif a<0 or end:
            c.drawImageRect(s.still(i),big,LN); v=((u-.35)%2.)/1.15
            if 0<v<1: x=lerp(-260,1340,v); g_=skia.GradientShader.MakeLinear([(x-150,0),(x+150,90)],[skia.Color4f(1,1,1,0).toColor(),skia.Color4f(1,1,1,.20*math.sin(PI*v)).toColor(),skia.Color4f(1,1,1,0).toColor()],[0,.5,1]); c.drawPath(s.B.land,skia.Paint(AntiAlias=True,Shader=g_))      # a light that runs over the board
        else:
            c.drawImageRect(s.still(i,True),big,LN); im,x0,y0,w_,h_=s.near(i); q=sm(z/s.Z[i],.55,.35); q>0 and c.drawImageRect(im,skia.Rect.MakeXYWH(x0,y0,w_,h_),LN,skia.Paint(Alphaf=q)); c.restore(); c.drawRect(skia.Rect.MakeWH(1080,1920),P("#030B20",.55*g)); c.save(); M()
            p=s.B.p[s.RD[i][0]]; f=min(1,max(0,(a-FLIP)/.34)); up=sm(a,.02,.22)*(1-sm(a,WAVE-.14,.14)); s.turned(c,p,s.RD[i][1] if f<.5 else s.RD[i][0],f*math.pi,(10+10*math.sin(math.pi*f))*up/z**.5,1+.05*up,gold=up*(1 if f<.5 else 0),ok=up*(f>=.5))
        c.restore(); s.words(c,t,i,a,end)
    def turned(s,c,p,im,an,lift,big=1.,gold=0.,ok=0.):
        """a tile in the air: an = angle around its upright axis"""
        x=max(.02,abs(math.cos(an))); c.save(); c.translate(p.x,p.y)
        if lift>.05: c.save(); c.translate(lift*.35,lift*1.5); c.scale(x*big,big); c.translate(-p.x,-p.y); c.drawPath(p.path,P("#01060F",.45)); c.restore()
        c.translate(0,-lift); c.scale(x*big,big); c.translate(-p.x,-p.y); n=5 if lift>.05 or an not in(0.,math.pi) else 0
        for d in range(n,0,-1): c.save(); c.translate(0,d*1.3); c.drawPath(p.path,P("#7485AC" if d>2 else "#C3CFE6")); c.restore()
        if gold>0: c.drawPath(p.path,P("#FFD23F",gold,9.));
        if ok>0: c.drawPath(p.path,P("#4EE08A",ok,9.))
        s.tile(c,p,im);
        if x<.98: c.drawPath(p.path,P("#020A1C" if an<math.pi/2 else "#FFFFFF",.32*(1-x)))
        c.restore()
    def words(s,c,t,i,a,end):
        N=s.N; g=skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,520)],[skia.Color4f(.01,.04,.13,.90).toColor(),skia.Color4f(.01,.04,.13,.70).toColor(),skia.Color4f(.01,.04,.13,0).toColor()],[0,.60,1])); c.drawRect(skia.Rect.MakeWH(1080,520),g); g=skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,1300),(0,1560)],[skia.Color4f(.01,.04,.13,0).toColor(),skia.Color4f(.01,.04,.13,.66).toColor()],[0,1])); c.drawRect(skia.Rect.MakeLTRB(0,1300,1080,1920),g)
        u=t-i*RND; ask=(1-sm(u,LOOK-.06,.12)) if not end else 1.; back=sm(a,WAVE+.05,.2) if not end else 0.; fin=sm(t,s.END-.5,.3) if end else 0.
        # the question
        for al,j in((ask*(1-fin),i),(back,i+1),(fin,0)):
            if al<=0: continue
            lv,col=LAST if j==N-1 else LV[j]; l=j==N-1; pu=1+.05*math.exp(-3*max(0,t-j*RND))*math.cos(18*max(0,t-j*RND)) if t>=j*RND else 1; c.save(); c.translate(540,250); c.scale(pu,pu); c.translate(-540,-250)
            if l: text(c,"THE LAST ONE:",540,188,72,TOP,al,800,out=10); text(c,"COMMENT IT!",540,310,fit("COMMENT IT!",128,800,900),"#C58BFF",al,800,out=14)
            else: text(c,"ONE FLAG IS",540,188,72,TOP,al,800,out=10); text(c,"WRONG",540,318,150,"#FF5A5F",al,800,out=15)
            c.restore(); left=LOOK if j!=i else max(0.,(LOOK if not end else LOOK+1.2)-u); f=left/(LOOK if not l else LOOK+1.2); k=1. if left>LOOK else left-math.floor(left); m=math.ceil(left) if left<=4 else 4; bx,bw=318,444; rr(c,bx,352,bw,26,13,"#FFFFFF",.20*al); f>0 and rr(c,bx,352,max(26,bw*f),26,13,"#4EE08A" if left>2.9 else "#FFD23F" if left>1.5 else "#FF5A5F",al); tx_=lv; wd=tw(tx_,34,800)+44; rr(c,bx-22-wd,342,wd,48,24,col,al); text(c,tx_,bx-22-wd/2,378,34,"#0A1638",al,800)
            d=1+.35*max(0,k-.72)/.28 if 0<left<LOOK else 1; c.save(); c.translate(bx+bw+62,365); c.scale(d,d); c.drawCircle(0,0,42,P("#0A1638",.92*al)); c.drawCircle(0,0,42,P(TOP,al,5)); text(c,str(m) if left>0 else "0",0,20,56,TOP,al,800); c.restore()
        # the answer
        if not end and a>0:
            q=pop(a,.04,.26)*(1-sm(a,WAVE-.02,.14)); nm=NAME[s.RD[i][0]]
            if q>0:
                sz=fit(nm,160,800,960); c.save(); c.translate(540,250); c.scale(q,q); x0=-tw(nm,sz)/2; fl=sm(a,.95,.05); w1=tw(nm[0],sz); text(c,nm,x0,sz*.36-20,sz,TOP,1,800,"l",out=15); text(c,nm[0],x0,sz*.36-20,sz,"#FFD23F",1,800,"l"); c.restore()
                v=pop(a,.24,.24)*(1-sm(a,WAVE-.02,.14)); tx=s.RD[i][2]; cd=s.RD[i][1]; ic=cd in NAME; t6=fit(tx,58,800,700); wd=tw(tx,t6)+(124 if ic else 0); c.save(); c.translate(540,372); c.scale(v,v); rr(c,-wd/2-34,-42,wd+68,84,42,"#FF5A5F" if a<FLIP+.17 else "#1FAF62",.96); text(c,tx,-wd/2,t6*.36,t6,TOP,1,800,"l")
                if ic: im=flag(cd); h=54; w_=min(96,h*im.width()/im.height()); c.drawImageRect(im,skia.Rect.MakeXYWH(wd/2-w_,-h/2,w_,h),LN); rr(c,wd/2-w_,-h/2,w_,h,4,"#FFFFFF",1,2.5)
                c.restore()
        # the letters
        sl,gp=(112,15) if N<5 else (100,12); x0=540-(N*sl+(N-1)*gp)/2; y0=1446; hint=.5+.5*math.sin(t*6); got=lambda j: t>=j*RND+LOOK+1.36; on=1+.06*hint*end; c.save(); c.translate(540,1408); c.scale(on,on); text(c,s.e.get("hint","The answers spell an ANIMAL"),0,0,44,"#FFD23F" if end else TOP,1-fin*0,800,out=8); c.restore()
        for j in range(N):
            x=x0+j*(sl+gp); k=pop(t,j*RND+LOOK+1.36,.22) if j<N-1 else 0; emp=1-fin if j<N-1 else 1
            rr(c,x,y0,sl,sl,20,"#0A1638",.82); rr(c,x,y0,sl,sl,20,"#8FB4F0" if not(end and j==N-1) else "#C58BFF",.9 if not(end and j==N-1) else .6+.4*hint,4); text(c,"?",x+sl/2,y0+sl*.70,sl*.62,"#8FB4F0" if not(end and j==N-1) else "#E7CCFF",1 if end and j==N-1 else .55*(1 if not got(j) else fin),800)
            if j<N-1 and k>0 and emp>0: s.brick(c,s.word[j],x+sl/2,y0+sl/2,sl,0.,emp,k)
        if not end and .98<a<1.38:      # it flies down from the name
            v=(a-.98)/.38; v=v*v*(3-2*v); nm=NAME[s.RD[i][0]]; sz=fit(nm,160,800,960); xa,ya=540-tw(nm,sz)/2+tw(nm[0],sz)/2,230; xb,yb=x0+i*(sl+gp)+sl/2,y0+sl/2; x=lerp(xa,xb,v)-190*math.sin(PI*v); s.brick(c,s.word[i],x,lerp(ya,yb,v),lerp(sz*.9,sl,v),-360*(1-v),1,1)
        s.pair(c,t,i,a,end)
    def brick(s,c,l,x,y,sz,rot,a,k):
        """a tile as in a word game"""
        c.save(); c.translate(x,y); c.rotate(rot); c.scale(k*sz/100,k*sz/100); rr(c,-50,-44,100,100,18,"#8A5A12",a); rr(c,-50,-50,100,100,18,"#FFD23F",a); rr(c,-44,-45,88,40,14,"#FFFFFF",.28*a); text(c,l,0,26,74,"#3A2305",a,800); c.restore()
    def pair(s,c,t,i,a,end):
        """Gut looks for it, Math knows it"""
        u=t-i*RND; lk=(math.sin(t*2.3),-.55+.35*math.sin(t*1.7)); win=sm(a,.05,.2)*(1-sm(a,1.3,.25)) if not end else 0.; h=158
        cast.gut(c,100,1566,h,t,s.say("g",t),.9 if a>0 and not end else .35,0.,lk,cheer=win,jump=.20*abs(math.sin(a*9))*win); cast.mth(c,966,1566,h,t,s.say("m",t),.8,(-.6,-.8),point=.9*(s.say("m",t)>.02))
    # ---- sound
    def sounds(s):
        E=[]; N=s.N
        for i in range(N):
            r=i*RND; L=LOOK if i<N-1 else LOOK+1.2; E+=[(r+L-4+k,"tick",1300.+130*k,.52,0.) for k in range(4)]
            if i<N-1: d=r+LOOK; E+=[(d+.04,"bell",s.note(d,76),.40,0.),(d+.12,"bell",s.note(d,83),.34,.1),(d+FLIP+.30,"thud",64.,.75,0.),(d+1.36,"bell",s.note(d,72+4*i),.42,(i-N/2)/N),(d+1.36,"mar",s.note(d,60+4*i),.55,(i-N/2)/N)]
            w=r+LOOK+WAVE if i<N-1 else s.END-(WD+FD); E+=[(w+.10+.30*k/15,"mar",s.note(w,70+1.6*k),.20,k/8-1) for k in range(15)]
        E+=[(6*(N-1)+k*1.0+.5,"bell",s.note(6*(N-1)+k,88-5*(k%2)),.10,.5) for k in range(5)]; return E
    def track(s,out):
        s.UI=[(.02,"whoosh")]+[(i*RND+LOOK-.02,"whoosh") for i in range(s.N-1)]+[(i*RND+LOOK+FLIP-.05,"whoosh") for i in range(s.N-1)]+[(i*RND+LOOK+WAVE-.05,"whoosh") for i in range(s.N-1)]+[(s.END-.55,"whoosh")]; return super(March,s).track(out)
    def bed(s,n):
        k=[]; f=[]; ri=[]
        for i in range(s.N):
            r=i*RND; l=i==s.N-1; k+=[(r,.55 if not l else .30),(r+LOOK-.5,.60 if not l else .3)]+([(r+LOOK-.48,0.),(r+LOOK-.02,0.),(r+LOOK,1.),(r+RND-.02,1.)] if not l else [(r+RND,.3)]); f+=[(r,.30),(r+LOOK-.02,.50),(r+LOOK,.8 if not l else .5),(r+RND-.02,.8 if not l else .5)]; ri+=[(r+LOOK-1.4,r+LOOK,.45)] if not l else [(r+RND-1.2,r+RND,.35)]
        b=lambda *v: [(a+.001,q) for a,q in v]; return 1.4*s.music(n,dict(pluck=b((0,.9)),bass=b((0,.85)),pad=b((0,.45),(6*(s.N-1)-.01,.45),(6*(s.N-1),.9)),kick=k,hat=[(a,q*.15) for a,q in k],fast=f,rise=ri),[(i*RND+LOOK,.75) for i in range(s.N-1)])
    @classmethod
    def cut(cl,name):
        """recordings of this Short ($WORK/wrong/NAME) → audio/, times.json"""
        d=MH+"/../"+name; src=os.environ["WORK"]+"/wrong/"+name+"/"; e=EP[name]; D={}; AT={}; N=len(e["R"]); SC=[]
        for k,(at,tx) in lines(name).items(): take(d,k,src+"rec/"+k,tx,D); AT[k]=round(at,3); SC.append([k,tx])
        o=sorted(AT,key=lambda k:AT[k]); [print("!! overlap",x,y,round(AT[x]+D[x]-AT[y],2)) for x,y in zip(o,o[1:]) if AT[x]+D[x]>AT[y]-.03]; T=dict(AT=AT,DUR=D,END=RND*N); json.dump(T,open(d+"/times.json","w"),indent=0); json.dump([x for k in o for x in SC if x[0]==k],open(d+"/script.json","w"),indent=0,ensure_ascii=False); print(name,{k:(AT[k],round(AT[k]+D[k],2)) for k in o})
AIM=dict(ch=(.5,.5,8.2,46.8,.74),cn=(.25,.25,96.5,35.,.62),vn=(.5,.5,105.2,21.6,.40),jp=(.5,.5,138.2,36.1,.155),pk=(.61,.5,72.3,31.,.80),bd=(.45,.5,90.3,24.,.80),la=(.5,.5,102.6,20.,.80),kp=(.36,.5,127.,40.1,.90),kr=(.5,.5,127.8,36.4,.72))      # flags whose important part would be lost in the shape of their country: which point of the flag lies on which place (longitude, latitude), and how big the flag is (1 = just covers the country)
TILE=dict(np="np_t",cl="cl_t")      # flags that are drawn anew for the shape of their country
EDGE=dict(np="#003893",np_f="#DC143C")
def lines(name):
    """{key: (second, words)}; g = Gut, m = Math"""
    e=EP[name]; N=len(e["R"]); o={}
    for k,(at,tx) in e["V"].items(): i=int(k[1]); o[k]=((i*RND+at) if k[0]=="g" else (i*RND+LOOK+at if i<N-1 else i*RND+at),tx)
    return o
if __name__=="__main__":
    n=sys.argv.pop(1)
    if n=="fakes": import fakes; fakes.draw()
    elif sys.argv[1]=="say": d=os.environ["WORK"]+"/wrong/"+n; os.makedirs(d+"/rec",exist_ok=True); [(os.makedirs(f"{d}/{v}",exist_ok=True),json.dump([[k,x[1]] for k,x in lines(n).items() if k[0]==v],open(f"{d}/{v}/script.json","w"))) for v in "gm"]; print(len(lines(n)),"lines")
    elif sys.argv[1]=="cut": Wrong.cut(n)
    elif sys.argv[1]=="meta": import fakes; fakes.meta(n)
    else: Wrong(n).cli()
