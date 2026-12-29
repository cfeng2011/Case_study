"""竖版短视频公用部分（1080×1920）。
坐标整体下移 70 像素后显示。主要画面放在 y 260–1200；y>850 时不要超过 x=920（右侧有点赞等按钮），y>1480 会被标题挡住。
节奏：提问 → 倒数三下让观众先猜 → 答案 → 原因 → 模拟 → 一句收尾，尽量能接回开头循环播放。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from enlib import *; import lib
W,H=1080,1920; lib.W,lib.H=W,H; lib.surf.__defaults__=(W,H); CX=540; SAFE=760
CD=.78   # 倒数每一下的秒数
def pop(t,t0,d=.38):
    u=(t-t0)/d
    return 0 if u<=0 else 1 if u>=1 else 1+2.70158*(u-1)**3+1.70158*(u-1)**2
def fit(s,sz,w,mx): 
    m=font(sz,w).measureText(s); return sz if m<=mx else sz*mx/m
def big(c,s,x,y,sz,col,t,t0,w=900,mx=960):
    """弹出式大字，(x,y) 为文字中心附近的基线"""
    g=pop(t,t0)
    if g<=0: return
    sz=fit(s,sz,w,mx); c.save(); c.translate(x,y-sz*.35); c.scale(g,g); text(c,s,0,sz*.35,sz,col,min(1,(t-t0)/.12),w); c.restore()
def head(c,s,t,t0=-1,col=FG,y=330,sz=80):
    """顶部问题，可两行"""
    L=s.split("\n")
    for i,x in enumerate(L): z=fit(x,sz,900,960); text(c,x,CX,y+i*sz*1.18,z,col,e(t,t0,.3),900)
def countdown(c,t,t0,x=CX,y=1010,r=112):
    u=(t-t0)/CD
    if not 0<=u<3: return
    k=3-int(u); f=u%1; c.drawCircle(x,y,r,P(PANEL)); p=P(YEL,1,18)
    c.drawArc(skia.Rect.MakeXYWH(x-r,y-r,2*r,2*r),-90,-360*(1-u/3),False,p); z=150*(1.25-.25*min(1,f*5)); text(c,str(k),x,y+z*.35,z,FG,1,900)
def lockup(c,t,t0,y=1130,sub="Guess first. Then check."):
    a=e(t,t0,.4)
    if a<=0: return
    logo(c,235,y-14,.62,a); text(c,"Gut vs Math",335,y-8,78,FG,a,900,"l"); text(c,sub,337,y+50,fit(sub,42,600,560),DIM,a,600,"l")
class Short(lib.Episode):
    LEAD,GAP,TAIL,CHAP=.12,.2,.75,False
    def __init__(s,d,disp=(),pause="hook",hold={},extra=0):
        """disp：[(念法, 画面写法)]，例如 ("two hundred","200")；pause：倒数放在哪一段之后；hold：{段: 段后多停几秒}；extra：倒数之后再留几秒（比赛）"""
        s.PAUSE={**hold,**({pause:3*CD+.1+extra} if pause else {})}; super().__init__(d); s.SFX=[]; s.caps=[]
        s.cd=s.al[pause][1][-1]+.08 if pause else None      # 倒数开始（段内时间）
        if pause: s.SFX+=[(s.t0[pause]+s.cd+i*CD,"tick") for i in range(3)]
        pats=sorted(disp,key=lambda p:-len(p[0]))
        for k,x in s.sc:
            T=[]; i=0
            while i<len(x):
                if x[i].isspace(): i+=1; continue
                for a,b in pats:
                    if x[i:i+len(a)].lower()==a.lower():
                        j=i+len(a); m=re.match(r"[^\w\s]*",x[j:]).end(); T.append((i,b+x[j:j+m])); i=j+m; break
                else: m=re.match(r"\S+",x[i:]).end(); T.append((i,x[i:i+m])); i+=m
            T=[(s.t0[k]+s.al[k][0][i],w) for i,w in T]; g=[]; L=[]
            for q in T:
                if g and (font(76,900).measureText(" ".join(w for _,w in g+[q]))>SAFE or g[-1][1][-1] in ".?!" or (g[-1][1][-1] in ",:" and len(g)>2)): L.append(g); g=[]
                g.append(q)
            L.append(g); end=s.t0[k]+s.al[k][1][-1]+(.07 if k==pause else .18)   # 倒数出现前字幕先收掉
            s.caps+=[(g[0][0],L[n+1][0][0] if n+1<len(L) else end,g) for n,g in enumerate(L)]
    def snd(s,k,t,kind): s.SFX.append((s.t0[k]+t,kind))
    def frame(s,c,t):
        c.clear(skia.Color(0x10,0x18,0x2B)) if s.plain else backdrop(c,t,W,H); k=[q for q,_ in s.sc if t>=s.t0[q]-.06 or q==s.sc[0][0]][-1]; u=max(0,t-s.t0[k]); c.save(); c.translate(0,70); s.scenes[k](c,u)
        text(c,"Gut vs Math",CX,205,34,DIM,.85,700)
        for a,b,g in s.caps:
            if a<=t<b:
                sp=font(76,900).measureText(" "); ws=[font(76,900).measureText(w) for _,w in g]; x=CX-(sum(ws)+sp*(len(g)-1))/2
                for i,(q,w) in enumerate(g):
                    on=t>=q and (i+1==len(g) or t<g[i+1][0]); text(c,w,x,1345,76,YEL if on else FG,1,900,"l"); x+=ws[i]+sp
                break
        c.restore()
    def cli(s,scenes):
        s.scenes=scenes; m=sys.argv[1]
        if m=="video": s.video()
        elif m=="gaps": s.gaps()
        elif m=="strip": s.strip(sys.argv[2],[float(x) for x in sys.argv[3].split(",")],int(sys.argv[4]) if len(sys.argv)>4 else 9)
        else:   # sheet 目录 [张数]：等间隔抽帧
            os.makedirs(sys.argv[2],exist_ok=True); f=surf(); n=int(sys.argv[3]) if len(sys.argv)>3 else 14
            for i in range(n): s.frame(f.getCanvas(),s.total*(i+.5)/n); f.makeImageSnapshot().resize(432,768).save(f"{sys.argv[2]}/{i:02}.png",skia.kPNG)
def chart(c,t,dur,idx,series,ymax,yt,unit,y=430,h=620,x=150,w=720,xlab="simulated so far →"):
    """收敛曲线。series：(数组, 颜色)；返回曲线末端各自的 y"""
    Y=lambda v:y+h-h*v/ymax; X=lambda i:x+w*math.log(idx[i]/idx[0])/math.log(idx[-1]/idx[0]); n=max(2,int(len(idx)*min(1,max(0,t)/dur)))
    for v in yt: line(c,x,Y(v),x+w,Y(v),PANEL,1,4); text(c,str(v),x-22,Y(v)+15,44,DIM,1,700,"r")
    text(c,unit,x-60,y-34,40,DIM,1,700,"l"); text(c,xlab,x+w,y+h+58,36,DIM,1,600,"r")
    for M,col in series:
        p=skia.Path(); p.moveTo(X(0),Y(M[0])); [p.lineTo(X(i),Y(M[i])) for i in range(1,n)]; q=P(col,1,12); q.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(p,q); c.drawCircle(X(n-1),Y(M[n-1]),16,P(col))
    return [Y(M[-1]) for M,_ in series]
