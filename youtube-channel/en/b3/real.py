"""3D Shorts: Blender draws the pictures (scene.py, 30 a second), this file adds voice, sounds, lettering and captions.
A Short is a class with BEATS (name: section, phrase, offset), draw(c,t) for its lettering and sounds(). Commands: beats | frames FROM TO STEP (tests) | plates | video | strip | times
Environment: WORK (big files), BL (python with bpy)"""
import sys,os,json,subprocess,math,time,types
EN=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[EN,EN+"/sim"]
import enlib,lib; from show import *; import nextup,hooks
FPS=30; WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); BLP=os.environ.get("BL","/tmp/claude-0/s/791909806012/scratchpad/bl/bin/python")
UI=os.environ.get("UI")
def vivid(sat,con):
    """color filter: Blender's AgX pictures are a little pale; more color and contrast (sat 1, con 1 = unchanged)"""
    r,g,b=.2126,.7152,.0722; k=1-sat; M=[[k*r+sat,k*g,k*b],[k*r,k*g+sat,k*b],[k*r,k*g,k*b+sat]]; o=.5*(1-con); return skia.ColorFilters.Matrix([v for q in M for v in(*[x*con for x in q],0,o)]+[0,0,0,1,0])
class Real(Show):
    SAT,CON=1.30,1.07
    BEATS={}; HOLD={}; THINK=2.1; DISP=(); PW=810; SPP=3; JOBS=1; CAPY=1510; ASK=""; ASK_Y=250; NIGHT=None; PH=0; ENV={}; LG=(.10,.20); CUT=(); FOLLOW="A new puzzle *every day*"; FY=-128      # CUT: ((beat where something goes out, beat where it goes on or "end"),…)
    def __init__(s,d):
        bad=[k for k in s.BEATS if hasattr(type(s),k)]; assert not bad,f"beat names that are methods already: {bad}"
        s.v=True; s.scene=d+"/scene.py"; s.R=[types.SimpleNamespace(disp=list(s.DISP))]; s.W,s.H=1080,1920; s.Z=4/3; lib.W,lib.H,lib.FPS=1080,1920,FPS; s.CHAP=False; s.LEAD,s.GAP=s.LG; s.PAUSE={"q":s.THINK+.15,**s.HOLD}; lib.Episode.__init__(s,d); s.roomfor(d); s.SFX=[]; s.UI=[]
        s.b={k:s.t0[v[0]]+s.at(v[0],v[1])+(v[2] if len(v)>2 else 0) for k,v in s.BEATS.items()}; s.b["cd"]=s.t0["q"]+s.al["q"][1][-1]+.08; s.b["go"]=s.b["cd"]+s.THINK; s.b["total"]=s.total; s.chunks(); s.R=[]; s.out=f"{WD}/{s.name}"; s.pl=s.out+"/plates"; s._im={}
        s.holes=[(s.b[a]-.06,s.total if b=="end" else s.b[b]-.13) for a,b in s.CUT]; s.F=[f for f in range(int(s.total*FPS)) if not any(a<=f/FPS<b for a,b in s.holes)]      # the pictures that stay
        s.UI+=[(s.b["cd"]+j*s.THINK/3,"tick") for j in range(3)]; s.tz=None
        if s.te: s.lw=s.lastword(); e0=s.afterq(s.lw); s.tz=e0+min(.5,max(.27,len(s.F)/FPS-e0-s.te[1]-.25)); s.caps=[(a,min(b,s.lw+.15),g) if a<s.lw else (a,b,g) for a,b,g in s.caps]
    def __getattr__(s,k):
        b=s.__dict__.get("b",{}); 
        if k in b: return b[k]
        raise AttributeError(k)
    def lastword(s):
        """when the last word is over (the last one before the final cut, if the end is cut off)"""
        k=s.sc[-1][0]
        if not s.CUT or s.CUT[-1][1]!="end": return s.t0[k]+s.al[k][1][-1]
        k,p=s.BEATS[s.CUT[-1][0]][:2]; i=s.txt[k].index(p); L=[q for q,_ in s.sc]; h=s.t0[k]+s.al[k][0][i]
        return max(s.t0[q]+b for q in L[:L.index(k)+1] for a,b in zip(*s.al[q]) if s.t0[q]+a<h-1e-6)
    def roomfor(s,d):
        """the spoken line about the next puzzle needs its time after the last word: make the last pause longer if it is too short"""
        s.te=nextup.tease(s.name)
        if not s.te: return
        L=[q for q,_ in s.sc]; k,end=L[-1],s.total
        if s.CUT and s.CUT[-1][1]=="end":
            B=s.BEATS[s.CUT[-1][0]]; end=s.t0[B[0]]+s.at(B[0],B[1])+(B[2] if len(B)>2 else 0)-.06; k=L[L.index(B[0])-1] if s.txt[B[0]].index(B[1])==0 else None
        m=.27+s.te[1]+.09-(end-s.lastword())
        if m<=.01: return
        if k is None: print(s.name,"no room for the spoken line"); s.te=None; return
        s.PAUSE[k]=s.PAUSE.get(k,0)+m; lib.Episode.__init__(s,d)
    def sounds(s): return []
    def track(s,out):
        """the whole sound, then the cut stretches taken out, with 60 ms of overlap at every joint"""
        ev=super().track(out)
        if s.holes:
            x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",out+"/a.wav","-f","f32le","-ac","2","-ar",str(SR),"-"]),np.float32).reshape(-1,2); L=int(.06*SR); u=np.linspace(0,1,L,dtype=np.float32)[:,None]; q=SR//FPS; R=[]; F=s.F
            for f in F:
                if R and R[-1][1]==f: R[-1][1]=f+1
                else: R.append([f,f+1])
            Y=[]
            for i,(a,b) in enumerate(R):
                y=x[a*q:b*q].copy()
                if i: j=R[i-1][1]*q; y[:L]=y[:L]*u+x[j:j+L]*(1-u)
                Y.append(y)
            y=np.concatenate(Y); y[-L:]*=1-u; wav(out+"/a.wav",y)
        if s.te:      # the spoken line, as loud as the voice before it; everything else goes down a little
            g=lambda f,c:np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac",str(c),"-ar",str(SR),"-"]),np.float32); x=g(out+"/a.wav",2).reshape(-1,2).copy(); v=g(s.te[0],1).copy(); i=int(s.tz*SR); v=v[:len(x)-i]; L=min(len(v),int(.05*SR)); v[-L:]*=np.linspace(1,0,L,dtype=np.float32); l=np.abs(v)>.02; v*=.16/math.sqrt((v[l]**2).mean())
            t=np.arange(len(x))/SR; k=1-.55*np.clip(np.minimum((t-s.tz+.08)/.10,(s.tz+s.te[1]+.10-t)/.10),0,1); x*=k[:,None].astype(np.float32); x[i:i+len(v)]+=v[:,None]; wav(out+"/a.wav",x/max(1,np.abs(x).max()/.95))
        return ev
    def said(s):
        """the words that are still heard"""
        return " ".join(m[0] for k,x in s.sc for m in re.finditer(r"\S+",x) if not any(a<=s.t0[k]+s.al[k][0][m.start()]<b for a,b in s.holes))
    def letter(s,t):
        """time for the lettering: nothing fades or flashes at a joint"""
        for a,b in s.holes:
            if b>=s.total: t=min(t,a-.45)
            elif a-.2<=t<a: t=a-.2
            elif b<=t<b+.32: t=b+.32
        return t
    def follow(s,c,t):
        left=(len(s.F)-(int(t*FPS+1e-6)-sum(1 for f in range(int(s.total*FPS)) if f<=t*FPS and any(a<=f/FPS<b for a,b in s.holes))))/FPS; u=len(s.F)/FPS-left-s.tz+.10 if s.te else 2.3-left
        N=nextup.after(s.name)
        if s.te: u=min(u,t-s.lw-.17)
        elif (abs(s.FY)<80 or N and not s.cutend()) and s.caps: u=min(u,t-s.caps[-1][1]-.03)      # at the height of the captions: wait for the last one to go
        g=pop(u,0,.3) if u>0 else 0
        if g<=0 or not s.FOLLOW: return
        s._u=u
        if N: return s.nextcard(c,g,*N,1345 if s.cutend() and not s.te else 1478)
        A=[(p,j%2) for j,p in enumerate(s.FOLLOW.split("*")) if p]; f=50; w=sum(tw(p,f) for p,_ in A); c.save(); c.translate(540,s.CAPY+s.FY); c.scale(g,g); rr(c,-w/2-34,-44,w+68,84,42,"#0B142B",.82); X=-w/2
        for p,h in A: text(c,p,X,17,f,YEL if h else "#FFFFFF",1,800,"l"); X+=tw(p,f)
        c.restore()
    def cutend(s): return bool(s.holes) and s.holes[-1][1]>=s.total-1e-6
    def nextcard(s,c,g,pic,L,y):
        """picture and question of the next puzzle, above the place where YouTube writes the title and left of its buttons"""
        W,H=846,196; f=min(54,*[fit(q,54,800,W-H-40) for q in L]); c.save(); c.translate(474,y); c.scale(g,g); R=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W/2,-H/2,W,H),40,40); c.drawRRect(R,P("#0B142B",.94)); c.drawRRect(R,P(YEL,1,7)); q=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-W/2+12,-H/2+12,H-24,H-24),30,30); c.save(); c.clipRRect(q,True)
        if pic:
            if pic not in s._im: s._im[pic]=skia.Image.MakeFromEncoded(skia.Data.MakeWithCopy(open(pic,"rb").read()))
            c.drawImageRect(s._im[pic],q.rect(),skia.SamplingOptions(skia.CubicResampler.Mitchell()),skia.Paint(ColorFilter=vivid(1.25,1.05)))
        else: c.drawRRect(q,P("#2F4FB0")); [(c.drawCircle(-W/2+H/2+(j-1)*52,0,24,P(k)),text(c,str(j+1),-W/2+H/2+(j-1)*52,13,36,"#0B142B",1,800,"c")) for j,k in enumerate(("#8FD0FF","#FFC93C","#FF9AD5"))]
        c.restore(); X=-W/2+H+14; [text(c,q_,X,(-6,54)[j]+f*.10,f,"#FFFFFF",1,800,"l") for j,q_ in enumerate(L)]; z="TOMORROW" if s.te else "NEXT"; w=tw(z,34)+36; rr(c,X,-H/2-22,w,46,23,YEL); text(c,z,X+18,-H/2+13,34,"#0B142B",1,800,"l")
        if s.te and s.te[2].startswith("Subscribe"):      # a red button while the voice says it
            u=getattr(s,"_u",9.); k=max(.01,pop(u,.12,.28))*(1+.11*math.sin(math.pi*min(1,max(0,(u-1.15)/.35)))); b=tw("Subscribe",36)+48; c.translate(W/2-22-b/2,-H/2+1); c.scale(k,k); rr(c,-b/2,-29,b,58,29,"#E5122B"); text(c,"Subscribe",0,13,36,"#FFFFFF",1,800,"c")
        c.restore()
    SUB="Guessed right?"; SUBT=""; SUBD=.35; BY=0; TY=372      # the button after the answer (SUBT: the beat at which the answer is out, SUBD seconds later), at the height of the timer or at BY; SUB="" for none
    def afterq(s,t):
        """the time in the finished Short, after the cuts"""
        from bisect import bisect_left as B
        return B(s.F,int(t*FPS+1e-6))/FPS
    def button(s,c,t):
        """right after the answer, when people know if their guess was right: a subscribe button"""
        t,t0=s.afterq(t),s.afterq(s.b[s.SUBT]+s.SUBD if s.SUBT else s.go+1.25); g=pop(t,t0,.3)*(1-sm(t,t0+2.85,.2))
        if g<=0 or not s.SUB: return
        f=44; w0=tw(s.SUB,f); w1=tw("Subscribe",f-2)+56; w=w0+w1+74; c.save(); c.translate(540,(s.BY or s.TY)+6); c.scale(g,g); rr(c,-w/2,-47,w,94,47,"#0B142B",.88); text(c,s.SUB,-w/2+34,15,f,"#FFFFFF",1,800,"l"); k=1+.10*math.sin(math.pi*min(1,max(0,(t-t0-.85)/.35))); c.translate(w/2-15-w1/2,0); c.scale(k,k); rr(c,-w1/2,-33,w1,66,33,"#E5122B"); text(c,"Subscribe",0,15,f-2,"#FFFFFF",1,800,"c"); c.restore()
    LAND=()      # when something falls in at the start and lands: (second, pitch, loudness), …
    def extra_sound(s): return s.sounds()+s.cardsound()+[(t,"thud",p,v,0.) for t,p,v in s.LAND]
    def cardsound(s):
        """two quiet notes when the card with the next puzzle comes"""
        if not nextup.after(s.name) or not s.caps: return []
        if s.te: t=(s.holes[-1][0] if s.cutend() else s.total)-len(s.F)/FPS+s.tz-.12; return [(t,"mar",note(7),.22,0.),(t+.10,"mar",note(9),.22,0.)]
        t=s.holes[-1][0]-2.3 if s.cutend() else max(s.total-2.3,s.caps[-1][1]+.03); return [(t+.03,"mar",note(7),.26,0.),(t+.15,"mar",note(9),.26,0.)]
    # ---- pictures from Blender
    def beats(s): os.makedirs(s.out,exist_ok=True); json.dump(s.b,open(s.out+"/beats.json","w"),indent=0); return s.out+"/beats.json"
    def blender(s,out,a,b,st=1,w=None,spp=None,jobs=1,keep=False):
        G=[i for i in range(int(s.total*FPS)) if i not in set(s.F)]; E=dict(os.environ,**s.ENV,SKIP=",".join(f"{i}" for i in G),BEATS=s.beats(),BT=str(max(1,4//jobs)),OMP_NUM_THREADS=str(max(1,4//jobs)),**({"KEEP":"1"} if keep else {})); P_=[]; n=-(-(b-a)//st); os.makedirs(out,exist_ok=True)
        for j in range(jobs):      # each job takes a stretch of its own
            u,v=a+st*(n*j//jobs),a+st*(n*(j+1)//jobs); P_.append(subprocess.Popen([BLP,s.scene,out,str(u),str(min(v,b)),str(st),str(w or s.PW),str(spp or s.SPP),str(s.high(w or s.PW))],env=E,stdout=open(f"{out}/log{j}.txt","w"),stderr=subprocess.STDOUT))
        ok=[p.wait() for p in P_]; L=[open(f"{out}/log{j}.txt").read() for j in range(jobs)]; print([l.strip().split("\n")[-1][-90:] for l in L]); assert not any(ok) and all("DONE" in l for l in L),L[0][-1500:]
    def plates(s,jobs=1,keep=False):
        """all pictures: every 4th from Blender, calm moments in between computed (between.py), everything else from Blender"""
        n=int(s.total*FPS); cv=os.environ.get("CV") or os.path.dirname(os.path.dirname(os.path.dirname(BLP)))+"/cvv/bin/python"
        if keep and not os.environ.get("FULL") and os.path.exists(cv):
            for st,m in((4,"two"),(2,"odd")): s.blender(s.pl,0,n,st,jobs=jobs,keep=True); print(subprocess.check_output([cv,os.path.dirname(os.path.abspath(__file__))+"/between.py",s.pl,m],text=True).strip(),flush=True)
        s.blender(s.pl,0,n,1,jobs=jobs,keep=keep)
    def high(s,w): return round(w*s.PH/s.PW) if s.PH else w*16//9
    def plate(s,t):
        f=min(int(t*FPS+1e-6),int(s.total*FPS)-1)
        if f not in s._im:
            p=f"{s.pl}/p{f:05}"
            if not os.path.exists(p+".jpg"): f0=max((int(x[1:6]) for x in os.listdir(s.pl) if x.endswith(".jpg") and int(x[1:6])<=f),default=None); p=f"{s.pl}/p{f0:05}"      # tests: the nearest picture before
            if len(s._im)>4: s._im.clear()
            s._im[f]=(skia.Image.MakeFromEncoded(skia.Data.MakeWithCopy(open(p+".jpg","rb").read())),json.load(open(p+".json")))
        return s._im[f]
    def an(s,k): return s._A[k]
    def upr(s,x,y): return x,y      # a fixed place in the upright picture; the wide films put it somewhere else
    # ---- lettering
    def shade(s,c,y0,y1,a=.55):
        p=skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([(0,y0),(0,y1)],[C4("#050A18",a),C4("#050A18",0)])); c.drawRect(skia.Rect.MakeLTRB(0,min(y0,y1),1080,max(y0,y1)),p)
    def title(s,c,L,y=250,sz=92,a=1.,z=1.,mx=970,gap=1.12):
        """big lines at the top; *words* in yellow"""
        if s._hk is not None and y<300: k=sm(s._hk,hooks.HT,.16); a*=k; z*=.9+.1*k      # the big words of the first second are still there
        if a<=0 or z<.12: return      # no specks while it pops up
        c.save(); c.translate(540,y); c.scale(z,z); c.translate(-540,-y)
        for i,q in enumerate(L):
            f=fit(plain(q),sz,800,mx); parts=[(p,j%2) for j,p in enumerate(q.split("*")) if p]; X=540-sum(tw(p,f) for p,_ in parts)/2
            for p,h in parts: text(c,p,X,y+i*sz*gap,f,YEL if h else "#FFFFFF",a,800,"l",out=11); X+=tw(p,f)
        c.restore()
    _hk=None; HY=205
    def bigwords(s,c,t):
        """three to five big words in the first second"""
        L=hooks.HOOK[s.name]; a=1-sm(t,hooks.HT-.06,.13); g=(1+.05*min(1,t/hooks.HT))*(.8+.2*a); f=min(176,*[fit(plain(q),176,800,935) for q in L])
        if a<=0: return
        c.save(); c.translate(540,s.HY+f*.15); c.scale(g,g)
        for i,q in enumerate(L):
            P_=[(p,j%2) for j,p in enumerate(q.split("*")) if p]; X=-sum(tw(p,f) for p,_ in P_)/2
            for p,h in P_: text(c,p,X,i*f*1.06,f,YEL if h else "#FFFFFF",a,800,"l",out=16); X+=tw(p,f)
        c.restore()
    def markp(s,c,ok,x,y,a,w=13,z=20):
        """red cross or green check"""
        if a<=0: return
        p=skia.Path()
        if ok: p.moveTo(x-z,y+2); p.lineTo(x-z*.25,y+z*.75); p.lineTo(x+z,y-z*.8)
        else: p.moveTo(x-z*.8,y-z*.8); p.lineTo(x+z*.8,y+z*.8); p.moveTo(x+z*.8,y-z*.8); p.lineTo(x-z*.8,y+z*.8)
        for cc,ww in(("#05080F",w+12),("#35D07F" if ok else "#FF3B4E",w)): c.drawPath(p,skia.Paint(Color4f=C4(cc,a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=ww,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
    def board(s,c,t,L,y=530,size=44,gap=34):
        """score row for step experiments: L = [(text, when it starts, when the result is there, worked?), ...]; a mark appears next to every try"""
        W_=[tw(k,size,900)+44+62 for k,*_ in L]; x=(s.W-sum(W_)-gap*(len(L)-1))/2
        for (k,b,r,ok),w in zip(L,W_):
            g=pop(t,b,.25)
            if g>0:
                a=min(1,g); m=pop(t,r,.22); on=t<r; c.save(); c.translate(x+w/2,y); c.scale(g,g); R_=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2,-size*.78,w,size*1.56),size*.5,size*.5); c.drawRRect(R_,skia.Paint(Color4f=C4("#0B1226",.86*a),AntiAlias=True)); c.drawRRect(R_,skia.Paint(Color4f=C4(YEL if on else "#35D07F" if ok else "#FF3B4E",a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=5)); text(c,k,-w/2+22+tw(k,size,900)/2,size*.36,size,"#FFFFFF",a,900); s.markp(c,ok,w/2-36,0,min(1,m),11,17*max(.01,m)); c.restore()
            x+=w+gap
    def tagp(s,c,s_,x,y,sz,col,g,fg=BG):
        """a label like a sticker, popping up around x,y"""
        if g<=0: return
        w=tw(s_,sz)+sz*.9; c.save(); c.translate(x,y); c.scale(g,g); c.rotate(-3); rr(c,-w/2+5,-sz*.72+8,w,sz*1.44,sz*.42,"#000000",.35); rr(c,-w/2,-sz*.72,w,sz*1.44,sz*.42,col); text(c,s_,0,sz*.35,sz,fg); c.restore()
    def arrow(s,c,x0,y0,x1,y1,col=YEL,a=1.,w=17):
        if a<=0: return
        k=math.hypot(x1-x0,y1-y0) or 1; ux,uy=(x1-x0)/k,(y1-y0)/k; h=w*2.5
        for cc,ww,aa in(("#05080F",w+15,.8*a),(col,w,a)):
            p=skia.Path(); p.moveTo(x0,y0); p.lineTo(x1-ux*3,y1-uy*3); p.moveTo(x1-ux*h-uy*h*.8,y1-uy*h+ux*h*.8); p.lineTo(x1,y1); p.lineTo(x1-ux*h+uy*h*.8,y1-uy*h-ux*h*.8); c.drawPath(p,P(cc,aa,ww))
    def timer(s,c,t,y,w=560):
        s.TY=y; u=(t-s.cd)/s.THINK
        if 0<=u<1: rr(c,540-w/2-6,y-6,w+12,30,15,"#05080F",.7); rr(c,540-w/2,y,w,18,9,"#33467F"); rr(c,540-w/2,y,max(18,w*(1-u)),18,9,YEL if u<.7 else RED)
    def frame(s,c,t):
        im,s._A=s.plate(t); c.drawImageRect(im,skia.Rect.MakeWH(s.W,s.H),skia.SamplingOptions(skia.CubicResampler.Mitchell()),skia.Paint(ColorFilter=vivid(s.SAT,s.CON))); hk=s.name in hooks.HOOK and t<hooks.HT+.2; s._hk=t if hk else None; s.draw(c,s.letter(t)); s._hk=None; hk and s.bigwords(c,t); s.captions(c,t,528 if s.W<1200 else 540,s.CAPY,s.CS); s.button(c,t); s.follow(c,t); UI and s.W<1200 and s.zones(c)
    def zones(s,c):
        """UI=1: what YouTube's own buttons cover on a phone (measured on the owner's screenshot, 1080 x 2424): 37 px at each side are cut off, buttons from x 910 on below y 1050, name and title below y 1640"""
        for r in((0,0,37,1920),(1043,0,37,1920),(37,0,1006,86),(910,1050,133,820),(37,1640,873,280)): c.drawRect(skia.Rect.MakeXYWH(*r),P("#FF2D55",.45))
    def draw(s,c,t): pass
    # ---- film
    def chunk(s,i,a,b,out):
        w,h=int(s.W*s.Z),int(s.H*s.Z); p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgra","-s",f"{w}x{h}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","fast","-crf","16","-threads","1","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-vf","scale=out_color_matrix=bt709",f"{out}/c{i:03}.mp4"],stdin=subprocess.PIPE); f=surf(w,h); c=f.getCanvas(); c.scale(s.Z,s.Z)
        for n in range(a,b): s.frame(c,s.F[n]/FPS); p.stdin.write(f.makeImageSnapshot().tobytes())
        p.stdin.close(); assert p.wait()==0
    def video(s,only=""):
        from multiprocessing import get_context
        import show; n=len(s.F); miss=[f for f in s.F if not os.path.exists(f"{s.pl}/p{f:05}.jpg")]; (s.holes or s.te) and open(s.d+"/said.txt","w").write(s.said()+(" "+s.te[2] if s.te else "")); assert not miss,(len(miss),"pictures missing, first",miss[0]); K=12; b=[n*i//K for i in range(K+1)]; show._S=s
        with get_context("fork").Pool(4) as p: p.starmap(show._go,[(i,b[i],b[i+1],s.out) for i in range(K)],chunksize=1)
        open(s.out+"/l.txt","w").write("".join(f"file c{i:03}.mp4\n" for i in range(K))); s.track(s.out); f=f"{s.d}/{s.name}.mp4"
        subprocess.check_call(["ffmpeg","-v","error","-y","-f","concat","-i",s.out+"/l.txt","-i",s.out+"/a.wav","-filter_complex","[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]","-map","0:v","-map","[o]","-c:v","copy","-c:a","aac","-b:a","256k","-t",str(n/FPS),"-movflags","+faststart",f]); print(f,round(n/FPS,1))
    def opening(s,T,jobs=1):
        """new first T seconds for a finished Short whose pictures are still there: only these are rendered again, then the whole film is put together anew (joining the old file would show a jump in the colours)"""
        import shutil; f=f"{s.d}/{s.name}.mp4"; old=f"{s.out}/{s.name}.old.mp4"; os.path.exists(f) and not os.path.exists(old) and shutil.copy(f,old)
        miss=[x for x in s.F if x>=int(T*FPS) and not os.path.exists(f"{s.pl}/p{x:05}.jpg")]; assert not miss,(len(miss),"pictures of the rest are missing")
        s.blender(s.pl,0,int(T*FPS),1,jobs=jobs); s.video()
    def cli(s):
        m=sys.argv[1]; A=sys.argv[2:]
        if m=="beats": print(s.beats()); print({k:round(v,2) for k,v in s.b.items()})
        elif m=="frames":      # frames T1,T2,… [WIDTH]: single test pictures
            T=[float(x) for x in A[0].split(",")]; w=int(A[1]) if len(A)>1 else 540; os.makedirs(s.pl+"_t",exist_ok=True); [os.remove(s.pl+"_t/"+x) for x in os.listdir(s.pl+"_t")]
            for t in T: pass
            F=sorted({int(t*FPS) for t in T}); E=dict(os.environ,**s.ENV,BEATS=s.beats()); code=f"import sys,runpy; sys.argv=['x','{s.pl}_t','0','0','1','{w}','{s.SPP}','{s.high(w)}']; import os; os.environ['FRAMES']='{','.join(map(str,F))}'; runpy.run_path('{s.scene}',run_name='__main__')"; r=subprocess.run([BLP,"-c",code],env=E,capture_output=True,text=True); print((r.stdout+r.stderr)[-700:] if "DONE" not in r.stdout else r.stdout.strip().split("\n")[-1]); s.pl+="_t"; s.strip(f"{s.out}/test.png",[f/FPS+.001 for f in F],int(A[2]) if len(A)>2 else 5,int(A[3]) if len(A)>3 else 400); print(f"{s.out}/test.png")
        elif m=="plates": z=time.time(); s.plates(int(A[0]) if A else s.JOBS,"keep" in A); print(round(time.time()-z),"s for",int(s.total*FPS),"pictures")
        elif m=="video": s.video()
        elif m=="opening": s.opening(float(A[0]),int(A[1]) if len(A)>1 else s.JOBS)
        elif m=="audio": os.makedirs(s.out,exist_ok=True); s.track(s.out); print(s.out+"/a.wav")
        elif m=="strip": s.strip(A[0],[float(x) for x in A[1].split(",")],int(A[2]) if len(A)>2 else 6,int(A[3]) if len(A)>3 else 360)
        elif m=="times": print(round(s.total,2)); [print(f"{k:<6}{s.t0[k]:7.2f}–{s.t0[k]+s.al[k][1][-1]:6.2f}  {x[:90]}") for k,x in s.sc]
