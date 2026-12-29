"""各期共用：绘图、时间轴、字幕、混音。没有配音时按语速估算时间轴，输出 *_draft.mp4。"""
import json,sys,os,subprocess,math,re
import numpy as np, skia
from multiprocessing import Process
W,H,FPS=1920,1080,30
BRAND,TAG,CUE,XLAB,LANG="反直觉实验室","用代码，验证你的直觉","这里是","模拟局数（对数刻度）→","zh"
FONT=os.environ.get("SC_FONT","/tmp/claude-0/s/791909806012/scratchpad/fonts/sc.ttf")
BG,FG,DIM,YEL,RED,TEAL="#10182B","#F4F1E8","#7C89A6","#FFC83D","#FF6B5E","#3FD0B6"
PANEL="#1B2742"
_tf={}
def font(sz,w=500):
    if w not in _tf:
        base=skia.Typeface.MakeFromFile(FONT)
        a=skia.FontArguments(); C=skia.FontArguments.VariationPosition
        co=C.Coordinates([C.Coordinate(int.from_bytes(b"wght","big"),float(w))])
        a.setVariationDesignPosition(C(co)); _tf[w]=base.makeClone(a)
    f=skia.Font(_tf[w],sz); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); return f
def P(c,a=1,stroke=0):
    p=skia.Paint(AntiAlias=True,Color=skia.Color(*[int(c[i:i+2],16) for i in(1,3,5)],int(255*max(0,min(1,a)))))
    if stroke: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(skia.Paint.kRound_Cap)
    return p
def text(c,s,x,y,sz,col=FG,a=1,w=500,al="c"):
    if a<=0: return
    f=font(sz,w); tw=f.measureText(s); c.drawString(s,x-(tw/2 if al=="c" else tw if al=="r" else 0),y,f,P(col,a))
def rr(c,x,y,w,h,r,col,a=1,stroke=0): c.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,h),r,r,P(col,a,stroke))
def line(c,x1,y1,x2,y2,col,a=1,s=4): c.drawLine(x1,y1,x2,y2,P(col,a,s))
def e(t,t0,d=.5):
    u=max(0,min(1,(t-t0)/d)); return 1-(1-u)**3
def bus(c,x,y,s=1,col=YEL,a=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    rr(c,-60,-70,120,62,12,col,a)
    for i in range(3): rr(c,-50+i*35,-60,28,24,5,BG,a)
    for k in(-32,32): c.drawCircle(k,-8,13,P(FG,a)); c.drawCircle(k,-8,5,P(BG,a))
    c.restore()
def man(c,x,y,s=1,col=TEAL,a=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    c.drawCircle(0,-66,14,P(col,a)); rr(c,-15,-48,30,48,14,col,a); c.restore()

def logo(c,x,y,s,a=1):
    c.save(); c.translate(x,y); c.scale(s,s); c.drawCircle(0,0,120,P(YEL,a))
    p=skia.Path(); p.moveTo(-20,-72); p.lineTo(-20,-22); p.lineTo(-64,52); p.quadTo(-72,72,-48,72); p.lineTo(48,72); p.quadTo(72,72,64,52); p.lineTo(20,-22); p.lineTo(20,-72); p.close()
    c.drawPath(p,P(BG,a)); line(c,-32,-74,32,-74,BG,a,13); text(c,"?",0,56,86,YEL,a,900); c.restore()
_bd={}
def backdrop(c,t,w,h):
    """背景：中间稍亮的渐变、细网格、缓慢上浮的微粒。画面内容少的时候也不死板。"""
    if (w,h) not in _bd:
        y,x=np.mgrid[0:h,0:w].astype(np.float32); d=np.hypot((x-w/2)/(w*.60),(y-h*.44)/(h*.60)); a=np.array([16,24,43],np.float32)*(1-.30*np.clip(d-.5,0,1)[...,None])+np.clip(1-d,0,1)[...,None]*np.array([8,13,27],np.float32)
        a+=(((x+w%60/2)%60<1.5)|((y+30)%60<1.5))[...,None]*np.array([3.2,4.2,6.5],np.float32); r=np.random.default_rng(0); a+=r.uniform(-1,1,(h,w,3)).astype(np.float32)   # 抖动，防止压缩出现色带
        q=np.full((h,w,4),255,np.uint8); q[...,:3]=np.clip(a+.5,0,255); z=skia.Surface.MakeRasterN32Premul(w,h); z.getCanvas().drawImage(skia.Image.fromarray(q,colorType=skia.kRGBA_8888_ColorType),0,0); _bd[(w,h)]=(z.makeImageSnapshot(),[(r.uniform(0,w),r.uniform(0,h+40),r.uniform(9,26),r.uniform(2,4.6),r.uniform(.07,.2),r.uniform(0,6.3)) for _ in range(34)])
    im,pt=_bd[(w,h)]; c.drawImage(im,0,0)
    for x,y,v,r,a,f in pt: c.drawCircle(x+16*math.sin(t*.35+f),(y-v*t)%(h+40)-20,r,P("#9DB2E8",a))
def surf(w=W,h=H): return skia.Surface.MakeRasterN32Premul(w,h)
def png(s,f): s.makeImageSnapshot().save(f,skia.kPNG)
def music(f,TOTAL):
    sr=44100; n=int(TOTAL*sr); x=np.zeros(n); tt=np.arange(int(8.5*sr))/sr
    ch=[(220,261.6,329.6),(174.6,220,261.6),(130.8,196,329.6),(196,246.9,293.7)]
    for j in range(int(TOTAL/8)+1):
        o=j*8*sr
        env=np.minimum(1,tt/2)*np.minimum(1,(8.5-tt)/2); w=sum(np.sin(2*np.pi*h*tt)+.4*np.sin(2*np.pi*h*1.003*tt) for h in ch[j%4])*env*.12
        for q in range(16):
            h=ch[j%4][[0,2,1,2][q%4]]*2; z=int(q*.5*sr); u=tt[:len(tt)-z]; w[z:]+=np.sin(2*np.pi*h*u)*np.exp(-u*5)*.18
        m=min(n-o,len(w)); 
        if m>0: x[o:o+m]+=w[:m]
    fade=np.minimum(1,np.arange(n)[::-1]/sr/3); x*=fade
    import wave; o=wave.open(f,"wb"); o.setparams((1,2,sr,0,"NONE","")); o.writeframes((x/abs(x).max()*32000).astype(np.int16).tobytes()); o.close()

def sfx(f,TOTAL,ev):
    """音效：ev=[(时刻, tick|ding|pop|whoosh)]"""
    sr=44100; n=int(TOTAL*sr); x=np.zeros(n+sr); R=np.random.default_rng(0)
    for t0,k in ev:
        if k=="tick": u=np.arange(int(.09*sr))/sr; y=np.sin(2*np.pi*1500*u)*np.exp(-u*60)*.7
        elif k=="ding": u=np.arange(int(.9*sr))/sr; y=sum(np.sin(2*np.pi*h*u)*w for h,w in((880,.5),(1318.5,.35),(1760,.2)))*np.exp(-u*5)
        elif k=="go": u=np.arange(int(.34*sr))/sr; y=(np.sin(2*np.pi*1046.5*u)+.45*np.sin(2*np.pi*2093*u))*np.exp(-u*7)*.55
        elif k[:4]=="roll": u=np.arange(int(float(k[4:])*sr))/sr; y=np.convolve(R.normal(size=len(u)),np.ones(70)/70,"same")*1.9*(.3+.7*u/u[-1])*np.minimum(1,u*8)*np.minimum(1,u[::-1]*12)*(1+.35*np.sin(2*np.pi*(5*u+3*u*u)))   # 滚动声，越来越快
        elif k=="pop": u=np.arange(int(.08*sr))/sr; y=np.sin(2*np.pi*(320*u+2600*u*u))*np.exp(-u*35)*.6
        else: u=np.arange(int(.35*sr))/sr; y=np.convolve(R.normal(size=len(u)),np.ones(24)/24,"same")*np.sin(np.pi*u/.35)**2*1.3
        i=int(max(0,t0)*sr); m=min(len(y),len(x)-i); x[i:i+m]+=y[:m]
    import wave; o=wave.open(f,"wb"); o.setparams((1,2,sr,0,"NONE","")); o.writeframes((np.clip(x[:n],-1,1)*32000).astype(np.int16).tobytes()); o.close()

def title(c,s,t): text(c,s,W/2,150,60,FG,e(t,0),700)
def curves(c,t,t1,series,ymax,yticks,unit,idx,fmt=str):
    """series: (数组, 颜色, 标签, 标签出现时刻)"""
    x,y,w,h=300,240,1130,600; Y=lambda v:y+h-h*v/ymax; n=max(2,int(len(idx)*min(1,max(0,t-.4)/t1)))
    X=lambda i:x+w*math.log(idx[i]/idx[0])/math.log(idx[-1]/idx[0])
    for v in yticks: line(c,x,Y(v),x+w,Y(v),PANEL,1,3); text(c,fmt(v),x-25,Y(v)+14,38,DIM,1,500,"r")
    text(c,unit,x-60,y-20,34,DIM,1,500,"l"); text(c,XLAB,x+w,y+h+50,34,DIM,1,500,"r")
    for M,col,lab,ts in series:
        p=skia.Path(); p.moveTo(X(0),Y(M[0])); [p.lineTo(X(i),Y(M[i])) for i in range(1,n)]
        q=P(col,1,8); q.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(p,q); text(c,lab,x+w+25,Y(M[-1])+16,46,col,e(t,ts),800,"l")
def outro(c,t):
    a=e(t,0,.35); u=min(1,max(0,t/.5)); g=1+2.70158*(u-1)**3+1.70158*(u-1)**2; logo(c,W/2,370,1.45*max(.01,g),a); text(c,BRAND,W/2,670,120,FG,e(t,.15),900); text(c,TAG,W/2,760,54,YEL,e(t,.5),700)
    if LANG=="en": text(c,"A new question every day",W/2,850,42,DIM,e(t,1.3),600)
def cues(x):
    if LANG=="zh": return [(m.start(),m.end()) for m in re.finditer(r"[^，。：？]+？?",x)]
    out=[]
    for m in re.finditer(r"[^.?!]+[.?!]\s*",x):          # 逐句；超过 52 字符时优先在逗号、其次在空格处断开
        i,j=m.span()
        while len(x[i:j].strip())>52:
            z=x[i:i+52]; k=max(z.rfind(", "),z.rfind(": ")); k=k+1 if k>18 else (z.rfind(" ",0,(len(x[i:j])//2+8) if len(x[i:j])<100 else 52)); out.append((i,i+k)); i+=k+1
        out.append((i,j))
    return out
class Episode:
    LEAD,GAP,TAIL,PAUSE,SFX,CHAP=.4,.45,2.5,{},[],True   # 竖版短视频会改这些
    def __init__(s,d):
        s.d=os.path.abspath(d); s.name=os.path.basename(s.d); s.sc=json.load(open(s.d+"/script.json")); s.txt=dict(s.sc)
        s.voiced=all(os.path.exists(f"{s.d}/audio/{k}.mp3") for k,_ in s.sc); s.al={}; s.t0={}; t=s.LEAD
        for k,x in s.sc:
            if s.voiced:
                a=json.load(open(f"{s.d}/audio/{k}.json")); s.al[k]=(a["character_start_times_seconds"],a["character_end_times_seconds"])
                n=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{s.d}/audio/{k}.mp3"]))
            else:
                n=.1; st=[]; en=[]
                for ch in x: st.append(n); n+=(.42 if ch in "，。：？" else .235) if LANG=="zh" else (.32 if ch in ",.?!:" else .058); en.append(n)
                s.al[k]=(st,en)
            s.t0[k]=t; t+=n+s.GAP+s.PAUSE.get(k,0)
        s.total=t+s.TAIL; s.subs=[]
        for k,x in s.sc:
            for i,j in cues(x): s.subs.append((s.t0[k]+s.al[k][0][i],s.t0[k]+s.al[k][1][min(j,len(x)-1)],x[i:j].strip()))
        if s.CHAP: s.SFX=[(s.t0[k]-.2,"whoosh") for k,_ in s.sc[1:]]
        s.subs=[(p,min(q,s.subs[i+1][0]-.01) if i+1<len(s.subs) else q,x) for i,(p,q,x) in enumerate(s.subs)]
    def at(s,k,ph): return s.al[k][0][s.txt[k].index(ph)]
    def snd(s,k,t,kind): s.SFX.append((s.t0[k]+t,kind))
    plain=False   # gaps() 用纯色背景、固定镜头来量画面
    def frame(s,c,t):
        c.clear(skia.Color(0x10,0x18,0x2B)) if s.plain else backdrop(c,t,W,H); k=[q for q,_ in s.sc if t>=s.t0[q]-.1 or q==s.sc[0][0]][-1]; u=max(0,t-s.t0[k])
        s.end=k=="end" and u>=s.at("end",CUE)
        if s.end: outro(c,u-s.at("end",CUE))
        elif s.plain: s.scenes[k](c,u)
        else:   # 镜头缓慢推近；换场时淡入上移
            z=1+.03*min(1,u/(s.al[k][1][-1]+s.GAP+s.PAUSE.get(k,0))); a=1 if k==s.sc[0][0] else e(t,s.t0[k]-.1,.3); c.save(); c.translate(W/2,520+26*(1-a)); c.scale(z,z); c.translate(-W/2,-520); a<1 and c.saveLayerAlpha(None,int(255*a)); s.scenes[k](c,u); a<1 and c.restore(); c.restore()
        for a,b,x in s.subs:
            if a<=t<b+.12: tw=font(48,600).measureText(x); rr(c,W/2-tw/2-28,940,tw+56,80,16,"#000000",.45); text(c,x,W/2,997,48,FG,1,600); break
        if not s.end: text(c,BRAND,1870,55,30,DIM,.8,600,"r")
    def chunk(s,i,a,b,out):
        p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgra","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-threads","1","-pix_fmt","yuv420p",f"{out}/c{i}.mp4"],stdin=subprocess.PIPE)
        f=surf()
        for n in range(a,b): s.frame(f.getCanvas(),n/FPS); p.stdin.write(f.makeImageSnapshot().tobytes())
        p.stdin.close(); assert p.wait()==0
    def video(s):
        from multiprocessing import get_context
        out=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work")+"/"+s.name; os.makedirs(out,exist_ok=True)
        n=int(s.total*FPS); K=8; b=[n*i//K for i in range(K+1)]; ps=[]
        ctx=get_context("fork"); q=[(i,b[i],b[i+1],out) for i in range(K)]
        global _EP; _EP=s
        with ctx.Pool(4) as p: p.starmap(_run,q)
        open(out+"/l.txt","w").write("".join(f"file c{i}.mp4\n" for i in range(K))); music(out+"/m.wav",s.total)
        inp=[]; fl=""
        if s.voiced:
            for i,(k,_) in enumerate(s.sc): inp+=["-i",f"{s.d}/audio/{k}.mp3"]; fl+=f"[{i+2}:a]aresample=44100,adelay={int(s.t0[k]*1000)}:all=1[a{i}];"
            fl+="".join(f"[a{i}]" for i in range(len(s.sc)))+f"amix={len(s.sc)}:normalize=0,apad[v];[1:a]volume=0.10[m];[v][m]amix=2:normalize=0{'[w];[w][x]amix=2:normalize=0' if s.SFX else ''},loudnorm=I=-14:TP=-1.5,aresample=48000[o]"
            if s.SFX: sfx(out+"/x.wav",s.total,s.SFX); inp+=["-i",out+"/x.wav"]; fl=f"[{len(s.sc)+2}:a]volume=0.30[x];"+fl
        else: fl="[1:a]volume=0.2,aresample=48000[o]"
        f=f"{s.d}/{s.name}{'' if s.voiced else '_draft'}.mp4"
        subprocess.check_call(["ffmpeg","-v","error","-y","-f","concat","-i",out+"/l.txt","-i",out+"/m.wav",*inp,"-filter_complex",fl,"-map","0:v","-map","[o]","-c:v","copy","-c:a","aac","-b:a","192k","-t",str(s.total),"-movflags","+faststart",f])
        ts=lambda v:f"{int(v//3600):02}:{int(v//60%60):02}:{int(v%60):02},{int(v*1000%1000):03}"
        if s.voiced:
            open(f"{s.d}/{s.name}.{LANG}.srt","w").write("\n".join(f"{i+1}\n{ts(a)} --> {ts(b)}\n{x}\n" for i,(a,b,x) in enumerate(s.subs)))
            if not s.CHAP: print(f,round(s.total,1)); return
            m=json.load(open(s.d+"/meta.json"))["chapters"]; z=lambda k:0 if k==s.sc[0][0] else int(s.t0[k])
            open(s.d+"/chapters.txt","w").write("\n".join(f"{z(k)//60}:{z(k)%60:02} {v}" for k,v in m.items())+"\n")
        print(f,round(s.total,1))
    def strip(s,out,T,cols=6,tw=480):
        """把若干时刻的画面拼成一张图：strip 输出.png 1.5,3,4.5 [列数]"""
        w,h=(1920,1080) if s.CHAP else (1080,1920); tw=tw if s.CHAP else 270; th=tw*h//w; f=surf(w,h); g=surf(cols*tw,-(-len(T)//cols)*th)
        for i,t in enumerate(T): s.frame(f.getCanvas(),t); g.getCanvas().drawImageRect(f.makeImageSnapshot(),skia.Rect.MakeWH(w,h),skia.Rect.MakeXYWH(i%cols*tw,i//cols*th,tw,th),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear))
        png(g,out)
    def gaps(s,dt=.25,y0=190,y1=920,empty=.0025,te=1.6,ts=3.2):
        """找出画面空着（只有标题）或一动不动的时段：观众最容易在这里离开。"""
        w,h=(1920,1080) if s.CHAP else (1080,1920); f=surf(w,h); c=f.getCanvas(); s.plain=True; subs,s.subs=s.subs,[]; pv=None; E=[]; Z=[]; lab=lambda t:[q for q,_ in s.sc if t>=s.t0[q]-.1 or q==s.sc[0][0]][-1]
        for i in range(int(s.total/dt)):
            t=i*dt; s.frame(c,t); a=f.makeImageSnapshot().toarray()[y0:y1 if s.CHAP else 1500,:,:3].astype(np.int16); g=np.abs(a-a[2,2]).max(2)>14; E.append(g.mean()<empty); Z.append(pv is not None and (np.abs(a-pv).max(2)>14).mean()<.0002); pv=a
        for nm,L,th in (("空",E,te),("静止",Z,ts)):
            i=0
            while i<len(L):
                j=i
                while j<len(L) and L[j]: j+=1
                if (j-i)*dt>=th: print(s.name,nm,f"{i*dt:.1f}–{j*dt:.1f}s ({(j-i)*dt:.1f})",lab(i*dt))
                i=max(j,i+1)
        s.subs=subs; s.plain=False
    def cli(s,scenes,thumb):
        s.scenes=scenes; m=sys.argv[1]
        if m=="video": s.video()
        elif m=="gaps": s.gaps()
        elif m=="strip": s.strip(sys.argv[2],[float(x) for x in sys.argv[3].split(",")],int(sys.argv[4]) if len(sys.argv)>4 else 6)
        elif m=="thumb": f=surf(1280,720); c=f.getCanvas(); c.clear(skia.Color(0x10,0x18,0x2B)); thumb(c); png(f,s.d+"/thumbnail.png")
        else:  # sheet out.png：每个场景取中段与末尾各一帧
            os.makedirs(sys.argv[2],exist_ok=True); f=surf(); n=0
            for k,_ in s.sc:
                L=s.al[k][1][-1]
                for u in (.45,.97 if k!="end" else .6): s.frame(f.getCanvas(),s.t0[k]+L*u); f.makeImageSnapshot().resize(960,540).save(f"{sys.argv[2]}/{n:02}.png",skia.kPNG); n+=1
def _run(*a): _EP.chunk(*a)
def sm(t,t0,d):
    """平滑过渡 0→1（两头慢）"""
    u=max(0,min(1,(t-t0)/d)); return u*u*(3-2*u)
def strike(c,x1,x2,y,t,t0,col=RED,s=12):
    """划掉"""
    g=e(t,t0,.35); g>0 and line(c,x1,y,x1+(x2-x1)*g,y,col,1,s)
