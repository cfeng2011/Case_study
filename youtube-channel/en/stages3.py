"""第三期（8 个大到无法想象的数字）的题目画面，约定同 stages.py / stages2.py：st_xxx(c,t,T) 画在 1120×740 的方框里，T 里没有的时刻当作“永不发生”。
所有数字都由 q03/verify.py 算出并断言；地图是 q03/maps.json（Natural Earth，等面积投影，单位公里）。"""
from stages import *
from stages2 import Ev,ev,win,brace,pcard,GRN,SLATE,CELL
MAP=json.load(open(os.path.dirname(os.path.abspath(__file__))+"/q03/maps.json")); PPL=8_300_000_000
def eo(u): u=max(0,min(1,u)); return 1-(1-u)**3
def big(c,s,x,y,sz,col,t,t0,a=1,al="c"):
    """落下时弹一下的大字"""
    g=a*e(t,t0,.2)
    if g>0: z=1+.16*max(0,math.sin((t-t0)*9))*math.exp(-(t-t0)*3.2); text(c,s,x,y+(z-1)*sz*.3,sz*z,col,g,900,al)
def outline(P,s,x0,y0):
    q=skia.Path()
    for r in P:
        q.moveTo(x0+r[0][0]*s,y0+r[0][1]*s); [q.lineTo(x0+x*s,y0+y*s) for x,y in r[1:]]; q.close()
    return q
_PATH={}
def land(c,k,s,x0,y0,col,a=1,edge=None,w=2):
    if (k,s) not in _PATH: _PATH[k,s]=outline(MAP[k],s,0,0)
    if a<=0: return
    c.save(); c.translate(x0,y0); q=P(col,a,w); q.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(_PATH[k,s],P(col,a)); c.drawPath(_PATH[k,s],q)
    if edge: c.drawPath(_PATH[k,s],P(edge,a,w))
    c.restore()
# ---------- 1 十亿秒 ----------
def leaf(c,x,y,s,n,a=1,col=RED):
    """一页日历"""
    rr(c,x-s/2,y-s/2,s,s,s*.14,FG,a); c.save(); c.clipRect(skia.Rect.MakeXYWH(x-s/2,y-s/2,s,s*.27)); rr(c,x-s/2,y-s/2,s,s,s*.14,col,a); c.restore(); text(c,str(n),x,y+s*.32,s*.5,BG,a,900)
def bison(c,x,y,s,col,a=1):
    """洞穴壁画风格的野牛、马和手印：几笔粗线"""
    c.save(); c.translate(x,y); c.scale(s,s); q=skia.Path(); q.moveTo(-118,30); q.cubicTo(-128,-10,-104,-44,-70,-58); q.cubicTo(-40,-104,10,-86,42,-50); q.cubicTo(78,-46,112,-40,122,-6); q.cubicTo(126,30,112,44,104,48); q.cubicTo(60,40,10,58,-40,50); q.cubicTo(-70,52,-104,54,-118,30); q.close(); c.drawPath(q,P(col,a))
    for x1,x2 in((-62,-70),(-34,-28),(70,62),(96,102)): line(c,x1,40,x2,98,col,a,13)
    h=P(col,a,8); h.setStrokeCap(skia.Paint.kRound_Cap); q=skia.Path(); q.moveTo(-104,-30); q.quadTo(-136,-46,-124,-74); c.drawPath(q,h); q=skia.Path(); q.moveTo(-86,-44); q.quadTo(-106,-66,-94,-88); c.drawPath(q,h); q=skia.Path(); q.moveTo(120,-10); q.quadTo(146,10,136,46); c.drawPath(q,h); c.restore()
def horse(c,x,y,s,col,a=1):
    c.save(); c.translate(x,y); c.scale(s,s); q=skia.Path(); q.moveTo(-128,-46); q.lineTo(-96,-84); q.cubicTo(-70,-86,-58,-60,-44,-40); q.cubicTo(-10,-30,50,-44,86,-26); q.cubicTo(108,-10,100,30,88,40); q.cubicTo(40,30,-10,46,-48,38); q.cubicTo(-70,16,-72,-16,-84,-38); q.lineTo(-114,-26); q.close(); c.drawPath(q,P(col,a))
    for x1,x2 in((-44,-60),(-22,-14),(62,56),(84,96)): line(c,x1,28,x2,96,col,a,11)
    line(c,94,-18,122,34,col,a,9); [line(c,-88+i*12,-86+i*13,-78+i*13,-98+i*14,col,a,7) for i in range(4)]; c.restore()
def palm(c,x,y,s,col,a=1,deg=0):
    c.save(); c.translate(x,y); c.rotate(deg); c.scale(s,s); rr(c,-24,-14,48,52,20,col,a)
    for x1,y1,x2,y2 in((-18,-6,-30,-52),(-6,-10,-10,-66),(7,-10,10,-64),(18,-6,28,-50),(22,16,48,-10)): line(c,x1,y1,x2,y2,col,a,12)
    c.restore()
@ev
def st_billion(c,t,T):
    a=1-sm(t,T["sound"]-.16,.2)
    if a>0:
        n=int(1e6*eo((t-T["q"]-.35)/(T["mil"]+.9-T["q"]))); g=a*e(t,T["q"]+.1); text(c,f"{n:,} seconds",560,96,78,FG,g,900)
        for i in range(12): v=pop_(t,T["days"]-.25+i*.06); v>0 and leaf(c,102+(i%12)*83.4,190,72*v,i+1,a)
        k=a*e(t,T["how"]); r=t>=T["ans"]; text(c,"1,000,000,000 seconds",560,400,84,YEL,k,900)
        if not r: text(c,"= ?",560,560,150*(1+.05*math.sin(t*6)),YEL,k,900)
        else:
            m=int(round(32*eo((t-T["ans"])/1.3))); big(c,f"≈ {m} years",560,545,130,TEAL,t,T["ans"],a)
            for i in range(m): rr(c,53+i*32,600,26,60,6,TEAL,a)
    a=win(t,T["sound"],T["thou"])
    if a>0:
        for i,(s,col) in enumerate((("million",SLATE),("billion",YEL),("trillion",RED))): v=a*e(t,T["sound"]+.1+i*.22); h=130+i*130; rr(c,150+i*280,600-h,250,h,18,col,v); text(c,s,275+i*280,660,58,FG,v,900)
        text(c,"just the next step?",430,110,66,YEL,a*e(t,T["sound"]+.9),900)
    a=win(t,T["thou"],T["tril"])
    if a>0:
        text(c,"a million",60,90,52,FG,a,800,"l"); rr(c,60,112,3,120,1,YEL,a); g=a*e(t,T["thou"]+.2); arrow(c,300,172,82,172,YEL,g,8,22); text(c,"this thin line",320,188,48,YEL,g,900,"l")
        w=1000*sm(t,T["thou"]+.35,1.1); text(c,"a billion",60,330,52,FG,a*e(t,T["thou"]+.3),800,"l"); rr(c,60,352,max(3,w),120,min(14,max(3,w)/2),TEAL,a*(w>0)); text(c,"× 1,000",560,436,76,BG,a*e(t,T["thou"]+1.25),900)
        big(c,"12 days",205,650,86,YEL,t,T["turn"],a); arrow(c,390,620,500,620,FG,a*e(t,T["turn"]+.5),9,24); big(c,"12,000 days",785,650,86,TEAL,t,T["turn"]+.9,a)
    a=win(t,T["tril"],T["rhyme"])
    if a>0:
        p=sm(t,T["paint"]-.25,.4); b=a*(1-p); text(c,"1,000,000,000,000 seconds",560,96,72,FG,b,900); big(c,"31,688 years",560,300,150,RED,t,T["yrs"]-.1,b)
        if b>0:
            q=eo((t-T["yrs"]-.2)/1.3); line(c,60,560,1060,560,"#4A5C8C",b,10); X=lambda y:1060-1000*y/31688; line(c,1060,560,1060-1000*q,560,RED,b,14)
            for y,s,dy,z in((0,"today",70,0),(4590,"the pyramids",-34,.25),(31688,"",70,1)): v=b*(1 if q*31688>=y-1 else 0)*e(t,T["yrs"]-.1); c.drawCircle(X(y),560,16,P(FG,v)); s and text(c,s,X(y),560+dy,46,FG,v,800,"r" if y==0 else "c")
            text(c,"?",60,660,80,YEL,b*(q>=1)*e(t,T["yrs"]+1.4),900)
        if p>0:
            rr(c,20,20,1080,600,40,"#5B4636",a*p); m=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(560+14*math.sin(t*7),300),620,[skia.Color(246,190,110,int(205*a*p)),skia.Color(130,92,60,int(150*a*p)),skia.Color(20,14,12,int(235*a*p))],[0,.55,1])); c.drawRoundRect(skia.Rect.MakeXYWH(20,20,1080,600),40,40,m); z=lambda i:a*e(t,T["paint"]+i*.28,.5)
            bison(c,350,300,1.75,"#5A2216",z(0)); horse(c,800,230,1.35,"#33190F",z(1)); horse(c,890,430,.95,"#7A3219",z(2)); [palm(c,x,y,k,"#8C2F1B",z(2.6+i*.4),d) for i,(x,y,k,d) in enumerate(((556,118,.95,-8),(600,510,1.05,10),(180,530,.85,8)))]; text(c,"about 31,000 years ago",560,705,60,YEL,a*p,900)
    a=win(t,T["rhyme"]-.1,INF)
    if a>0:
        for i,(s,v,col) in enumerate((("million","12 days",SLATE),("billion","32 years",YEL),("trillion","31,688 years",RED))): g=a*e(t,T["rhyme"]+i*.42); y=80+i*205; panel(c,20,y,1080,170,g); text(c,"1 "+s,64,y+108,70,FG,g,900,"l"); text(c,v,1056,y+110,78 if i<2 else 84,col,a*e(t,T["rhyme"]+.25+i*.42),900,"r")
        text(c,"not neighbors",560,725,56,YEL,a*e(t,T["not"]),900)
def pop_(t,t0,d=.3):
    u=(t-t0)/d; return 0 if u<=0 else 1 if u>=1 else 1+2.70158*(u-1)**3+1.70158*(u-1)**2
# ---------- 2 33 个是非题 ----------
def _asks(T):
    """第 1–33 问各自的时刻：第一问慢讲，后面跟着台词 ten / twenty / thirty3 加速"""
    A=[T["half"],T["same"]]; f=lambda p,q,n:[p+(q-p)*i/n for i in range(1,n+1)]; A+=f(T["same"]+.75,T["ten"]+.35,8); A+=f(T["twenty"]-.35,T["twenty"]+.55,10); A+=f(T["thirty3"]-.35,T["thirty3"]+.75,13); return A
def left(n): return 1 if n>=33 else math.ceil(PPL/2**n)
_SIDE=np.random.default_rng(3).integers(0,2,40)
@ev
def st_ask(c,t,T):
    a=1-sm(t,T["list"]-.16,.2)
    if a>0:
        r=t>=T["ans"]; z=1-sm(t,T["ans"]-.02,.2); globe(c,300,330,225,t,a*e(t,T["q"])); k=a*e(t,T["think"]); y=250-14*abs(math.sin(t*3)); p=skia.Path(); p.moveTo(330,y+66); p.cubicTo(270,y,276,y-62,330,y-62); p.cubicTo(384,y-62,390,y,330,y+66); c.drawPath(p,P(RED,k)); c.drawCircle(330,y-14,20,P(FG,k)); text(c,"any person",300,655,58,FG,k,900)
        for i,(s,col,y) in enumerate((("YES",TEAL,150),("NO",RED,310))): g=a*z*pop_(t,T["yesno"]-.1+i*.2); on=not r and int(t*2.2)%2==i; g>0 and (rr(c,690,y,320,125,30,col if on else "#22335E",min(1,g)),rr(c,690,y,320,125,30,col,min(1,g),5),text(c,s,850,y+88,74,BG if on else col,min(1,g),900))
        if not r: text(c,"how many",850,560,72,YEL,a*e(t,T["how"]),900); text(c,"questions?",850,645,72,YEL,a*e(t,T["how"]),900)
        else: big(c,"33",850,390,300,TEAL,t,T["ans"]+.06,a); text(c,"questions",850,490,80,TEAL,a*e(t,T["ans"]+.2),900)
    a=win(t,T["list"],T["cuts"])
    if a>0:
        A=_asks(T); n=sum(t>=x for x in A); lt=t-(A[n-1] if n else T["list"]); nxt=(A[n] if n<33 else T["cuts"])-(A[n-1] if n else T["list"]); d=min(.55,nxt*.8); X0,Y0,W,H=40,150,1040,330
        text(c,f"{left(n):,}" if lt>d*.5 or n==0 else f"{left(n-1):,}",40,92,92 if n<33 else 110,YEL if n<33 else TEAL,a,900,"l"); text(c,"people" if n<33 else "person",1080,92,60,FG,a,800,"r")
        # 一张长名单：答案出来，一半变暗，剩下的一半展开铺满；问得太快时只让数字和格子跳，画面不闪
        cols,rows=26,5; fast=nxt<.34; u=min(1,lt/d) if n else 1; k=int(_SIDE[n]) if n else 0; row=lambda w:Y0+H*(w+1)/rows-6
        def grid(g,wave=False):
            for i in range(cols*rows): q,w=i%cols,i//cols; v=min(1,max(0,(t-T["list"])*cols/.7-q)) if wave else 1; man(c,X0+W*(q+.5)/cols,row(w),.72,TEAL,g*v)
        if n>=33 and lt>=.05: man(c,560,460,3.4*pop_(lt,.05,.35),YEL,a); [arrow(c,x1,330,x2,330,YEL,a*e(lt,.4),12,32) for x1,x2 in((330,470),(790,650))]
        elif n==0 or fast or u>=1: grid(a,n==0)
        else:
            c.save(); c.clipRect(skia.Rect.MakeXYWH(X0-10,Y0-20,W+20,H+40)); z=1+sm(u,.4,.45); f=sm(u,.8,.2); ox=X0+(W if k else 0)
            for i in range(cols*rows):
                q,w=i%cols,i//cols; out=(q<cols//2)==bool(k); man(c,ox+(X0+W*(q+.5)/cols-ox)*z,row(w),.72,RED if out else TEAL,a*(1-f)*(1-.92*sm(u,.05,.35) if out else 1))
            f>0 and grid(a*f); c.restore()
        if n==0: g=a*e(t,T["list"]+.8); text(c,"everyone on Earth, in one long list",560,560,56,FG,g,800)
        if n==1: g=a*win(t,T["half"],T["same"]); text(c,"first half?",300,560,64,FG,g,900); v=a*win(t,T["out"]-.1,T["same"]); rr(c,560,500,210,92,24,TEAL,v); text(c,"YES",665,566,66,BG,v,900); text(c,"half is out",950,566,56,RED,v*e(t,T["out"]+.5),900)
        # 33 个格子记录问了几次
        if n:
            for i in range(33): rr(c,41+i*31.6,668,26,44,7,TEAL if i<n else CELL,a*e(t,T["half"]))
            text(c,f"question {n}",560 if n>1 else 560,620 if n>1 else 740,64 if n>1 else 1,FG,a if n>1 else 0,900)
    a=win(t,T["cuts"],INF)
    if a>0:
        N=[PPL/2**i for i in range(34)]; text(c,"people left after each question",560,60,54,FG,a,800); line(c,40,650,1080,650,"#4A5C8C",a,5)
        for i in range(34):
            g=e(t,T["cuts"]+.1+i*.05,.25); h=540*N[i]/PPL
            if g>0: rr(c,44+i*30.6,650-max(3,h*g),24,max(3,h*g),min(8,max(3,h*g)/2),TEAL if i<33 else YEL,a*g)
        text(c,"8.3 billion",82,128,48,TEAL,a*e(t,T["cuts"]+.2),900,"l"); g=a*e(t,T["cuts"]+1.9); text(c,"33 questions: 1 person",1076,560,60,YEL,g,900,"r"); arrow(c,1064,580,1064,632,YEL,g,8,20)
# ---------- 3 月亮有多远 ----------
SEAM="#7A3A14"
def bball(c,x,y,r,a=1):
    q=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(x-r*.35,y-r*.4),r*1.7,[skia.Color(255,170,90,int(255*a)),skia.Color(226,110,40,int(255*a)),skia.Color(120,50,16,int(255*a))],[0,.45,1])); c.drawCircle(x,y,r,q); c.save(); k=skia.Path(); k.addCircle(x,y,r); c.clipPath(k,skia.ClipOp.kIntersect,True); s=max(1.5,r*.045)
    line(c,x-r,y,x+r,y,SEAM,a,s); line(c,x,y-r,x,y+r,SEAM,a,s); [c.drawCircle(x+d*r*1.18,y,r*.86,P(SEAM,a,s)) for d in(-1,1)]; c.restore()
def tball(c,x,y,r,a=1):
    c.drawCircle(x,y,r,P("#D7E84A",a)); c.save(); k=skia.Path(); k.addCircle(x,y,r); c.clipPath(k,skia.ClipOp.kIntersect,True); [c.drawCircle(x+d*r*1.35,y,r*.95,P(FG,a,max(1,r*.12))) for d in(-1,1)]; c.restore()
def moon(c,x,y,r,a=1):
    q=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(x-r*.35,y-r*.4),r*1.6,[skia.Color(238,238,232,int(255*a)),skia.Color(190,192,196,int(255*a)),skia.Color(90,94,108,int(255*a))],[0,.5,1])); c.drawCircle(x,y,r,q)
    if r>14: [c.drawCircle(x+dx*r,y+dy*r,k*r,P("#8C909C",.55*a)) for dx,dy,k in((-.3,-.2,.2),(.25,.3,.26),(.1,-.5,.12),(-.4,.42,.13),(.5,-.12,.1))]
PL7=(("me","Mercury",4879,"#A9A29A"),("ve","Venus",12104,"#E8C98A"),("ma","Mars",6779,"#D9653B"),("ju","Jupiter",139822,"#D2A679"),("sa","Saturn",116464,"#E3C98F"),("ur","Uranus",50724,"#8FD6E0"),("ne","Neptune",49244,"#4A73E0"))
def planet(c,x,y,r,col,a=1,bands=()):
    c.drawCircle(x,y,r,P(col,a)); c.save(); k=skia.Path(); k.addCircle(x,y,r); c.clipPath(k,skia.ClipOp.kIntersect,True)
    for v,h,cc in bands: rr(c,x-r,y+v*r,2*r,h*r,1,cc,.55*a)
    q=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(x-r*.35,y-r*.4),r*1.6,[skia.Color(255,255,255,int(50*a)),skia.Color(0,0,0,0),skia.Color(4,8,20,int(170*a))],[0,.45,1])); c.drawCircle(x,y,r,q); c.restore()
BANDS={"ju":((-.72,.16,"#A9744F"),(-.34,.2,"#B9825A"),(.08,.14,"#E9D2B0"),(.34,.2,"#A56B45"),(.7,.12,"#C39367")),"sa":((-.6,.16,"#CDAE72"),(-.1,.2,"#F1DDAE"),(.4,.18,"#C7A668")),"ur":((-.2,.3,"#A9E4EC"),),"ne":((.1,.2,"#6B90F0"),)}
@ev
def st_moon(c,t,T):
    a=1-sm(t,T["ans"]-.05,.25)
    if a>0:   # 题目：真地球、真月亮变成篮球和网球
        k=sm(t,T["shrink"]+.25,.7); m=sm(t,T["moon"]+.15,.6); g=a*e(t,T["q"]); r=230-95*k; globe(c,290,330,r,t,g*(1-k)); k>0 and bball(c,290,330,r,a*k); text(c,"Earth",290,625,58,FG,g,900); text(c,"= a basketball",290,692,50,YEL,a*e(t,T["shrink"]+.5),800)
        g=a*e(t,T["shrink"]+.6); r=62.8-25.9*k*1; r=230*.2727*(1-k)+135*.2727*k; moon(c,850,330,r,g*(1-m)); m>0 and tball(c,850,330,r,a*m); text(c,"Moon",850,625,58,FG,g,900); text(c,"= a tennis ball",850,692,50,YEL,a*e(t,T["moon"]+.3),800)
        g=a*e(t,T["far"]); arrow(c,455,330,785,330,YEL,g,10,28,True); text(c,"how far?",620,285,64,YEL,g,900)
    S=1000/7.24; X1,X2,F=58,1058,470   # 1 米 = 138 像素：篮球 24 厘米、网球 6.5 厘米、人 1.75 米，都按真实比例
    a=win(t,T["ans"]+.05,T["most"])
    if a>0:
        line(c,20,F,1100,F,"#4A5C8C",a,6); bball(c,X1,F-16.6,16.6,a); tball(c,X2,F-4.6,4.6,a); g=a*(1-sm(t,T["thirty"]-.1,.3)); man(c,190,F,1.75*S/80,SLATE,g); text(c,"person, to scale",190,F+58,40,DIM,g,700)
        u=eo((t-T["ans"]-.15)/.9); arrow(c,X1,F-300 if g>.01 else F-300,X1+(X2-X1)*u,F-300,TEAL,g*(u>.05),10,28,True); big(c,"7 meters",640,F-330,130,TEAL,t,T["ans"]+.35,g); text(c,"(23 feet)",640,F-240,50,DIM,g*e(t,T["ans"]+.8),700)
        arrow(c,X1,F-90,X1,F-46,YEL,g,7,18); arrow(c,X2,F-78,X2,F-24,YEL,g,7,18); text(c,"Earth",X1-30,F-104,44,YEL,g,900,"l"); text(c,"Moon",X2+30,F-92,44,YEL,g,900,"r")
        h=e(t,T["thirty"]-.1); n=int(30*min(1,max(0,t-T["thirty"])/1.5))
        if h>0:
            for i in range(1,n+1): globe(c,X1+i*33.15,F-16.6,16.2,t+i*.7,a*h)
            text(c,f"{n} Earths",560,F-150,130,TEAL,a*h,900)
    a=win(t,T["most"],T["real"])
    if a>0:
        c.save(); c.translate(560,350); c.rotate(-3); rr(c,-440,-280,880,560,16,"#F3EFE2",a); rr(c,-400,-240,800,400,8,"#141B33",a); globe(c,-150,-40,150,t,a); moon(c,210,-90,46,a); [rr(c,-400,190+i*34,(800,560)[i],14,7,"#C9C3B2",a) for i in(0,1)]; c.restore(); stamp(c,700,560,"NOT TO SCALE",84,RED,t,T["most"]+.75,-8,a)
    a=win(t,T["real"],INF)
    if a>0:
        g=sm(t,T["gap"]+.2,.9); K=1050/405500; x1=36; D=384400+(405500-384400)*g; x2=x1+D*K; Y=330; globe(c,x1,Y,12742*K/2,t,a); moon(c,x2,Y,3474.8*K/2,a); o=1-sm(t,T["me"]-.35,.3)
        text(c,"Earth",x1-22,Y-46,44,FG,a*o,800,"l"); text(c,"Moon",min(1098,x2+40),Y-46,44,FG,a*o,800,"r"); arrow(c,x1+30,Y,x2-20,Y,DIM,.8*a*o,4,16,True)
        text(c,"true to scale",560,150,72,YEL,a*win(t,T["real"]+.2,T["gap"]),900); text(c,"384,400 km",560,Y+86,70,FG,a*win(t,T["real"]+.4,T["gap"]),900)
        h=a*win(t,T["gap"],T["me"]); text(c,"at its farthest: 405,500 km",560,Y+86,70,FG,h,900)
        x=x1+6371*K+8
        for k,nm,d,col in PL7:
            r=d*K/2; u=(t-T[k]+.05)/.4
            if u>0: v=eo(u); planet(c,x+r,Y-(1-v)*420,r,col,a*min(1,u*4),BANDS.get(k,())); text(c,nm,min(1010,max(80,x+r)),715 if r>100 else 600,54,YEL,a*win(t,T[k],T[{"me":"ve","ve":"ma","ma":"ju","ju":"sa","sa":"ur","ur":"ne","ne":"fit"}[k]]),900)
            x+=2*r+4.6
        big(c,"all seven, side by side",560,640,72,TEAL,t,T["fit"],a); text(c,"(Saturn without its rings)",560,712,44,DIM,a*e(t,T["fit"]+.4),700)
# ---------- 4 每分钟翻倍的瓶子 ----------
_BUG=np.random.default_rng(12).random((400,3))
def jar(c,x,y,w,h,f,a=1,t=0):
    """x,y 为左下角；f 为装满的比例"""
    c.save(); k=skia.Path(); k.addRoundRect(skia.Rect.MakeXYWH(x,y-h,w,h),34,34); c.clipPath(k,skia.ClipOp.kIntersect,True); rr(c,x,y-h,w,h,34,"#16223F",a); H=h*min(1,f)
    if H>0:
        c.drawRect(skia.Rect.MakeXYWH(x,y-H,w,H+2),P("#3FA867",a)); n=int(400*min(1,f*1.15)) if f>.02 else 6
        for i in range(n):
            u,v,d=_BUG[i]; yy=y-8-(h-16)*v
            if yy<y-H+6: continue
            c.save(); c.translate(x+14+(w-28)*u+3*math.sin(t*2+i),yy); c.rotate(d*180+12*math.sin(t*1.5+i)); rr(c,-13,-5,26,10,5,"#8FE3A8",.75*a); c.restore()
        c.drawRect(skia.Rect.MakeXYWH(x,y-H,w,min(5,H)),P("#A8F0BC",a))
    c.restore(); rr(c,x,y-h,w,h,34,"#C9D6F5",a,7); rr(c,x-14,y-h-34,w+28,40,14,"#C9D6F5",a); rr(c,x+22,y-h+34,16,h*.55,8,"#FFFFFF",.16*a)
def clock(c,x,y,r,m,a=1,col=FG):
    """m：11 点以后的分钟数，60 为正午"""
    c.drawCircle(x,y,r,P("#0B1326",.9*a)); c.drawCircle(x,y,r,P(col,a,max(5,r*.05)))
    for i in range(12): A=math.radians(i*30); line(c,x+r*.8*math.sin(A),y-r*.8*math.cos(A),x+r*.9*math.sin(A),y-r*.9*math.cos(A),DIM,a,r*(.05 if i%3 else .08))
    A=math.radians(330+m/2); line(c,x,y,x+r*.48*math.sin(A),y-r*.48*math.cos(A),FG,a,r*.085); A=math.radians(m*6); line(c,x,y,x+r*.74*math.sin(A),y-r*.74*math.cos(A),YEL,a,r*.06); c.drawCircle(x,y,r*.07,P(YEL,a))
def hhmm(m): m=int(m+1e-6); return "12:00" if m>=60 else f"11:{m:02d}"
@ev
def st_jar(c,t,T):
    a=1-sm(t,T["trouble"]-.16,.2)
    if a>0:
        if t<T["noon"]: m=50+0*t; f=2.0**(m-60); lab=""
        if t<T["ans"]:
            u=sm(t,T["noon"]-.9,1.1); m=54+6*u; f=2.0**(m-60); h=sm(t,T["half"]-.15,.5); f=f*(1-h)+.5*h; g=a*e(t,T["q"])
            if t<T["noon"]-.9:   # 先演示：1 变 2 变 4 变 8
                f=0; n=2**int(max(0,min(5,(t-T["bact"]-.2)/.42)))
            jar(c,90,640,400,520,f,g,t)
            if f==0:
                for i in range(n): X=290+(i%8-(min(n,8)-1)/2)*46; Yy=600-(i//8)*34; c.save(); c.translate(X,Yy); c.rotate(8*math.sin(t*5+i)); rr(c,-19,-8,38,16,8,"#8FE3A8",a*e(t,T["bact"])); c.restore()
                text(c,"doubles every minute",800,560,52,GRN,a*e(t,T["bact"]+.4),900)
            clock(c,800,250,175,m if h<.02 else 60,g*(1-.0*h)); text(c,hhmm(m) if h<.5 else "??:??",800,560 if f else 1200,104,YEL,g*(1 if f else 0),900); text(c,"full",290,390,110,FG,a*win(t,T["noon"]+.1,T["half"]),900)
            if h>0: q=P(YEL,a*h,6); q.setPathEffect(skia.DashPathEffect.Make([22,14],0)); c.drawLine(96,380,484,380,q); text(c,"half full",290,350,76,YEL,a*h,900); text(c,"when?",800,650,72,YEL,a*h,900)
        else:
            k=sm(t,T["back"]-.1,.1); w=max(.2,(T["five5"]-T["back"]-.4)/4); z=max(0,min(4,(t-T["back"]-.3)/w)) if t>=T["back"]-.1 else 0; i=int(z); z=i+sm(z-i,.0,.55) if i<4 else 4
            m=59+(sm(t,T["dbl"]+.5,.8)*(1-sm(t,T["back"]-.35,.3)) if t<T["back"]-.05 else -z); f=2.0**(m-60); jar(c,90,640,400,520,f,a,t); clock(c,800,250,175,m,a,TEAL if t<T["dbl"] else FG); s=hhmm(round(m)); big(c,s,800,560,120,TEAL if t<T["dbl"] else YEL,t,T["ans"],a)
            p=f*100; v="half full" if abs(m-59)<.02 and t<T["back"] else "full" if m>59.98 else f"{p:.0f}% full" if p>=9.5 or m>55.5 else "3% full"; text(c,v,800,665,80,FG,a*e(t,T["ans"]+.2),900)
            g=a*win(t,T["dbl"]+.4,T["back"]-.1); text(c,"× 2",290,500,170,FG,g,900)
    a=win(t,T["trouble"],INF)
    if a>0:   # 11:30–12:00 的曲线：前 25 分钟贴着地面
        X=lambda m:90+(m-30)/30*960; Y=lambda f:640-560*f; line(c,90,640,1060,640,"#4A5C8C",a,6); line(c,90,640,90,70,"#4A5C8C",a,6); [text(c,hhmm(m),X(m),700,42,DIM,a,800) for m in(30,40,50,60)]; text(c,"how full",112,96,44,DIM,a,800,"l")
        m=30+25.5*sm(t,T["long"]-.5,max(1.2,T["then"]-T["long"]-.1)); m=m if t<T["then"]-.05 else 55.5+4.5*sm(t,T["then"]-.05,1.0); q=skia.Path(); q.moveTo(90,640); n=max(2,int((m-30)*6)); pts=[(X(30+(m-30)*i/n),Y(2.0**(30+(m-30)*i/n-60))) for i in range(n+1)]; [q.lineTo(*z) for z in pts]; w=P(TEAL,a,13); w.setStrokeJoin(skia.Paint.kRound_Join); w.setStrokeCap(skia.Paint.kRound_Cap); q2=skia.Path(q); q2.lineTo(pts[-1][0],640); q2.close(); c.drawPath(q2,P(TEAL,.16*a)); c.drawPath(q,w); c.drawCircle(*pts[-1],17,P(YEL,a))
        g=a*win(t,T["long"],T["then"]+.1); text(c,"nothing to see",480,540,66,FG,g,900); text(c,"full!",930,110,84,YEL,a*e(t,T["then"]+.85),900)
# ---------- 5 全人类站在一起 ----------
def topman(c,x,y,s,col,a=1):
    """从上往下看的人：肩膀和头"""
    c.save(); c.translate(x,y); c.scale(s,s); c.drawOval(skia.Rect.MakeLTRB(-42,-20,42,20),P(col,a)); c.drawCircle(0,0,17,P("#F1C9A5",a)); c.drawArc(skia.Rect.MakeLTRB(-17,-17,17,17),150,240,True,P("#4A3326",a)); c.restore()
CC5=(TEAL,BLUE,YEL,RED,SLATE,GRN)
def crowd(c,x,y,w,h,a=1):
    rr(c,x,y,w,h,min(10,w*.12),YEL,a)
@ev
def st_crowd(c,t,T):
    a=1-sm(t,T["four"]-.16,.2); r=T["ans"]
    if a>0:
        v=a*(1-sm(t,T["square"]-.2,.25))
        if v>0:
            for w in range(6):
                for q in range(15+w%2): x=20+q*74-(w%2)*37; g=min(1,max(0,(t-T["stand"]+.3)*3-abs(q-7)*.12-w*.12)); g>0 and man(c,x+20,190+w*104,1.55,CC5[(q*5+w*3)%6],v*g)
        v=a*win(t,T["square"],T["space"])
        if v>0: rr(c,360,110,400,400,14,"#22335E",v); rr(c,360,110,400,400,14,FG,v,5); topman(c,560,310,4.0,TEAL,v); arrow(c,366,560,754,560,YEL,v,8,24,True); text(c,"50 cm",560,640,76,YEL,v,900); arrow(c,810,116,810,504,YEL,v,8,24,True); text(c,"50 cm",850,336,76,YEL,v,900,"l")
        v=a*win(t,T["space"],INF)
        if v>0:
            k=sm(t,r-.05,.4); s=330; x,y=560-s/2,150; c.save(); c.clipRect(skia.Rect.MakeXYWH(x,y,s,s)); rr(c,x,y,s,s,12,YEL,v); [c.drawCircle(x+6+i%30*11,y+6+i//30*11,3.4,P(BG,.35*v)) for i in range(900)]; c.restore(); text(c,"8,300,000,000 people",560,100,72,FG,v,900)
            if k<1: text(c,"?",560,390,230,BG,v*(1-k),900); text(c,"how much space?",560,610,84,YEL,v*(1-k),900)
            if k>0: [town(c,x,480,s,v*k) for x,s in((150,2.5),(330,1.7),(790,1.8),(970,2.5))]; big(c,"one big city",560,630,112,TEAL,t,r,v)
    a=win(t,T["four"],T["tokyo"])
    if a>0:
        b=a*(1-sm(t,T["fourm"]-.2,.25))
        if b>0: rr(c,330,90,460,460,14,"#22335E",b); line(c,560,90,560,550,"#5870AD",b,4); line(c,330,320,790,320,"#5870AD",b,4); [topman(c,445+i%2*230,205+i//2*230,2.35*pop_(t,T["four"]-.05+i*.14),CC5[i],b) for i in range(4)]; text(c,"1 square meter",560,625,68,FG,b,900); text(c,"4 people",560,705,72,YEL,b*e(t,T["four"]+.5),900)
        b=a*win(t,T["fourm"],INF)
        if b>0:
            h=1-sm(t,T["eight"]-.1,.3)*.0; text(c,"1 square kilometer",560,120,64,FG,b,800); text(c,"4,000,000 people",560,215,100,YEL,b,900); line(c,120,270,1000,270,"#4A5C8C",b,4)
            g=b*e(t,T["eight"]-.05); text(c,"8,300,000,000 ÷ 4,000,000",560,400,76,FG,g,900); big(c,"≈ 2,075 km²",560,570,140,TEAL,t,T["eight"]+1.5,b); text(c,"800 square miles",560,650,52,DIM,b*e(t,T["eight"]+1.8),700)
    a=win(t,T["tokyo"],T["africa"])
    if a>0:
        K=11.2; A,B=46.84*K,45.55*K; x,y=60,70; rr(c,x,y,A,A,10,"#2D4A8F",a); rr(c,x,y,A,A,10,BLUE,a,5); g=sm(t,T["tokyo"]+.2,.45); rr(c,x+(A-B)/2,y+(A-B)/2+(1-g)*-160,B,B,8,YEL,a*g); c.save(); c.clipRect(skia.Rect.MakeXYWH(x,y,A,A)); [c.drawCircle(x+22+i%24*20.4,y+22+i//24*20.4,6,P(BG,.32*a*g)) for i in range(576) if g>.98]; c.restore()
        text(c,"Tokyo",860,190,84,BLUE,a,900); text(c,"2,194 km²",860,270,68,BLUE,a,800); text(c,"everyone",860,430,84,YEL,a*g,900); text(c,"2,075 km²",860,510,68,YEL,a*g,800); text(c,"Tokyo Metropolis",x+A/2,y+A+62,46,DIM,a,700)
    a=win(t,T["africa"],INF)
    if a>0:
        z=sm(t,T["alone"]-.25,.7); b=a*(1-z); K=.0875; X,Y=400,352   # 同一比例：1 像素 ≈ 11.4 公里
        if b>0:
            land(c,"africa",K,X,Y,"#3F7D57",b); text(c,"Africa",X-40,Y-120,76,FG,b,900); g=b*e(t,T["france"]-.05); land(c,"france",K,870,300,BLUE,g); text(c,"France",870,415,60,BLUE,g,900)
            g=b*e(t,T["all"]); s=45.55*K; x,y=870,560; c.drawRect(skia.Rect.MakeXYWH(x-s/2,y-s/2,s,s),P(YEL,g)); c.drawCircle(x,y,30+4*math.sin(t*6),P(YEL,g,5)); arrow(c,x-118,y-70,x-32,y-22,YEL,g,8,22); text(c,"everyone alive",870,655,64,YEL,g,900); text(c,"same scale",60,725,40,DIM,b,700,"l")
        b=a*z
        if b>0:
            K=.62; X,Y=400,360; land(c,"france",K,X,Y,"#2D5AA8",b); s=45.55*K; g=sm(t,T["alone"]+.5,1.6); c.save(); c.translate(X,Y); c.clipPath(_PATH["france",K],skia.ClipOp.kIntersect,True); c.translate(-X,-Y)
            for i in range(30):
                for j in range(30):
                    if (i+j)/58<=g and g>0: c.drawRect(skia.Rect.MakeXYWH(X-400+i*s+1.5,Y-400+j*s+1.5,s-3,s-3),P("#7FB0FF",.8*b))
            c.restore(); q=X-400+14*s,Y-400+13*s; c.drawRect(skia.Rect.MakeXYWH(q[0]+1.5,q[1]+1.5,s-3,s-3),P(YEL,b)); arrow(c,790,250,q[0]+s+14,q[1]+s/2-6,YEL,b,8,24); text(c,"all 8.3 billion",925,215,52,YEL,b,900); text(c,"of us",925,272,52,YEL,b,900); big(c,"× 262",915,430,118,TEAL,t,T["alone"]+1.6,b); text(c,"fits in France",915,498,46,FG,b*e(t,T["alone"]+1.8),800)
# ---------- 6 折纸 ----------
def fmt(n):
    h=2**n*1e-4; return f"{h*1000:.1f} mm" if h<.01 else f"{h*100:.1f} cm" if h<1 else f"{h:.0f} m" if h<1000 else f"{h/1000:.1f} km" if h<1e4 else f"{h/1000:,.0f} km"
def sheets(c,x,y,w,n,a=1,h=None):
    """n 层纸叠在一起，x 为中心、y 为底"""
    k=min(n,26); d=(h or k*9)/k
    for i in range(k): rr(c,x-w/2,y-(i+1)*d,w,max(1.5,d-1.6),min(3,d/3),FG if i%2 else "#D9D4C7",a)
def finger(c,x,y,s,a=1): c.save(); c.translate(x,y); c.scale(s,s); rr(c,-170,-34,330,68,34,"#F1C9A5",a); rr(c,108,-20,42,40,18,"#FBE6D2",a); [line(c,x0,-20,x0+3,20,"#D9A980",a,4) for x0 in(-40,-28)]; c.restore()
def tower(c,x,y,h,a=1):
    q=[(-.115,0),(-.095,-.3),(-.07,-.3),(-.06,-.55),(-.04,-.55),(-.03,-.76),(-.012,-.76),(0,-1),(.012,-.76),(.03,-.7),(.04,-.5),(.06,-.5),(.07,-.22),(.095,-.22),(.115,0)]; poly(c,[(x+u*h,y+v*h) for u,v in q],SLATE,a); [line(c,x-.05*h,y-k*h,x+.05*h,y-k*h,"#5870AD",a,3) for k in(.08,.15,.22,.3,.38,.46)]
def rocket(c,x,y,s,t,a=1):
    c.save(); c.translate(x,y); c.rotate(24); c.scale(s,s); poly(c,((-14,40),(0,74+10*math.sin(t*30)),(14,40)),YEL,a); q=skia.Path(); q.moveTo(0,-70); q.cubicTo(30,-40,26,10,20,40); q.lineTo(-20,40); q.cubicTo(-26,10,-30,-40,0,-70); q.close(); c.drawPath(q,P(FG,a)); c.drawCircle(0,-20,10,P(BLUE,a)); [poly(c,((d*20,14),(d*40,48),(d*18,40)),RED,a) for d in(-1,1)]; c.restore()
def fside(c,x,y,f,w0=900,h0=6,a=1):
    """侧面看折纸：f 是折了几次（小数 = 正在折）；右半边绕中线翻到左半边上面，厚度翻倍、宽度减半"""
    n=int(f); v=f-n; v=v*v*(3-2*v); w=w0/2**n; h=h0*2**n; k=min(2**n,24); m=x+w/4*v
    def slab(x1,x2,yb):
        for i in range(k): d=h/k; rr(c,x1,yb-(i+1)*d,x2-x1,max(1,d-(1.4 if d>3 else 0)),min(2.5,d/3),FG if i%2 or k==1 else "#D3CDBE",a)
    if v<=0: slab(x-w/2,x+w/2,y); return
    slab(m-w/2,m,y); c.save(); c.translate(m,y-h); c.rotate(-180*v); c.translate(-m,-(y-h)); slab(m,m+w/2,y); c.restore()
@ev
def st_fold(c,t,T):
    a=1-sm(t,T["ans"]-.06,.25)
    if a>0:
        g=a*e(t,T["q"]); D=max(.45,(T["how"]-T["fold"]+.7)/5); f=min(5,max(0,(t-T["fold"]-.15)/D)); n=int(f+.35); fside(c,560,600,f,1000,9,g); v=a*win(t,T["sheet"],T["fold"]+.1); arrow(c,1000,510,1000,582,YEL,v,8,20); arrow(c,1000,684,1000,610,YEL,v,8,20); text(c,"0.1 mm",950,476,84,YEL,v,900)
        if n>=1: text(c,f"{n} fold"+("" if n==1 else "s"),560,170,96,FG,a*(1-sm(t,T["how"]-.15,.15)),900)
        k=a*e(t,T["how"]); text(c,"42 folds",560,170,140,YEL,k,900); text(c,"how high?",560,712,92,YEL,k,900)
    a=win(t,T["ans"],T["every"])
    if a>0:   # 纸柱穿过月亮
        u=eo((t-T["ans"]-.05)/1.25); globe(c,560,900,250,t,a); y0,y1=655,30; hh=(y0+30-y1)*u; Y=lambda km:y0-(y0-150)*km/384400; rr(c,532,y0-hh,56,hh,4,FG,a); [line(c,532,yy,588,yy,"#C9C3B2",a,2) for yy in range(int(y0-hh)+6,int(y0),12)]; globe(c,560,900,250,t,a) if 0 else None; moon(c,700,150,44,a); text(c,"Moon",765,166,56,FG,a,900,"l"); text(c,"Earth",850,715,56,FG,a,900,"l"); big(c,"439,805 km",265,330,86,TEAL,t,T["ans"]+.9,a); text(c,"42 folds",265,405,60,FG,a*e(t,T["ans"]+1.1),900)
    a=win(t,T["every"],T["last"])
    if a>0:   # 每折一次高度翻倍：左边一格一格往上
        S7=[T["every"]+.25,T["seven"]+.1,T["t24"]+.35,T["t30"]+.25]; n=7*sm(t,T["every"]+.25,max(.8,T["seven"]-T["every"]-.1))+17*sm(t,T["t24"]-.35,1.15)+6*sm(t,T["t30"]-.1,.75); n=int(n+1e-3)
        for i in range(42): on=i<n; rr(c,40,694-i*16.2,110,12.5,4,(TEAL if i<n-1 else YEL) if on else CELL,a)
        text(c,"fold",640,95,54,DIM,a,800); text(c,str(n),640,235,150,FG,a,900); big(c,fmt(n),640,365,116,YEL,t,-9,a); b=a*win(t,T["every"],T["seven"]+.0); text(c,"× 2 every time",640,560,72,TEAL,b,900)
        b=a*win(t,T["seven"]+.1,T["t24"]-.15); finger(c,470,560,1.2,b); sheets(c,860,601,300,24,b,82); text(c,"a finger",470,690,56,FG,b,900); text(c,"128 layers",860,690,56,FG,b,900)
        b=a*win(t,T["t24"]+.5,T["t30"]-.05); h=300; rr(c,455,712-h,46,h,3,FG,b); [line(c,455,yy,501,yy,"#C9C3B2",b,2) for yy in range(420,712,10)]; tower(c,640,712,h*828/1678,b); text(c,"Burj Khalifa",715,650,50,FG,b,900,"l"); text(c,"828 m",715,704,46,DIM,b,800,"l");
        b=a*win(t,T["t30"]+.3,INF); c.save(); c.clipRect(skia.Rect.MakeXYWH(200,430,900,310)); globe(c,640,1080,520,t*.3,b); [c.drawCircle(230+(i*197)%860,440+(i*71)%130,2.5+i%2,P(FG,b*(.5+.4*math.sin(t*3+i)))) for i in range(16)]; c.restore(); rocket(c,640,505,.85,t,b); text(c,"space starts at 100 km",640,722,50,FG,b,900)
    a=win(t,T["last"],T["try"])
    if a>0:   # 真实比例：最后一折自己就超过半程
        K=1000/440000; x0=60; X=lambda km:x0+km*K; text(c,"41 folds",X(110000),238,54,FG,a,900); rr(c,x0,270,219902*K,110,8,FG,a); u=sm(t,T["last"]+.35,.9); rr(c,X(219902),270,max(1,219902*K*u),110,8,YEL,a*(u>0)); text(c,"the last fold",X(329800),238,54,YEL,a*e(t,T["last"]+.5),900); text(c,"219,902 km",X(110000),346,58,BG,a,900); text(c,"219,902 km",X(329800),346,58,BG,a*e(t,T["last"]+1.1),900)
        line(c,x0,520,X(384400),520,"#5870AD",a,5); globe(c,x0,520,30,t,a); moon(c,X(384400),520,18,a); text(c,"Earth",x0-28,600,46,FG,a,800,"l"); text(c,"Moon: 384,400 km",X(384400)+60,600,46,FG,a,800,"r")
    a=win(t,T["try"],INF)
    if a>0:
        g=a*(1-sm(t,T["record"]-.2,.25)); text(c,"please don't try this at home",560,330,68,FG,g,900); fside(c,560,620,min(4,max(0,(t-T["try"]-.1)/.38)),760,8,g)
        g=a*e(t,T["record"]-.1); text(c,"world record",560,150,80,FG,g,900); big(c,"12 folds",560,390,220,YEL,t,T["record"]+.3,a); text(c,"Britney Gallivan, 2002",560,520,60,TEAL,g,800); text(c,"with 1.2 km of tissue paper",560,600,50,DIM,g,700)
# ---------- 7 一副牌的顺序 ----------
F52=str(math.factorial(52)); _O=np.random.default_rng(77).permutation(52).tolist()
@ev
def st_order(c,t,T):
    a=1-sm(t,T["first"]-.16,.2); r=T["ans"]
    if a>0:
        s=sm(t,T["anyone"]-.6,.5); g=a*(1-s)
        if g>0:   # 洗牌：左右两叠交错
            u=(t-T["deck"]+.3)*1.35; p=u%1; side=int(u)%2
            for i in range(20): v=min(1,max(0,p*1.7-i*.035)); d=(-1 if (i+side)%2 else 1); x=560+d*250*(1-math.sin(math.pi/2*v)); yy=420-i*3.4-90*math.sin(math.pi*v)*(1 if v<1 else 0); pcard(c,x,yy,330,-1 if i<19 else -1,g*e(t,T["q"]+.05))
        if s>0:
            for i in range(52): v=pop_(t,T["anyone"]-.6+i*.018,.22); v>0 and pcard(c,62+(i%13)*83,95+(i//13)*122,112*v,_O[i],a*s)
            text(c,"this exact order: ever before?" if t<r else "",560,610,68,YEL,a*e(t,T["anyone"]),900)
            t>=r and stamp(c,560,620,"ALMOST CERTAINLY NEVER",70,RED,t,r+.35,-3,a)
    a=win(t,T["first"],T["mult"])
    if a>0:
        for i,(k,n) in enumerate((("first",52),("next",51),("then",50))):
            x=150+i*300; v=a*pop_(t,T[k]-.1); g=a*e(t,T[k]-.05)
            if g>0: [pcard(c,x+d*9,330-d*5,270,-1,g) for d in(-2,-1)]; pcard(c,x,330,270,_O[i],g); text(c,str(n),x,590,150,YEL,g,900); text(c,"choices" if i==0 else "",x,665,56,DIM,g,800)
            if i: text(c,"×",x-150,585,90,FG,g,900)
        text(c,"× …",872,585,90,FG,a*e(t,T["then"]+.5),900,"l")
    a=win(t,T["mult"],T["atoms"])
    if a>0:
        text(c,"52 × 51 × 50 × … × 3 × 2 × 1 =",560,80,62,FG,a,900); n=int(68*min(1,max(0,t-T["mult"]-.25)/1.7)); k=0; G=f"{int(F52):,}".split(","); f=font(82,900); cw=f.measureText("0")
        for i,q in enumerate(G):   # 每行五组，组内按位对齐
            m=min(len(q),max(0,n-k)); k+=len(q); X=78+i%5*205; yy=200+i//5*100; [text(c,q[j],X+(3-len(q)+j+.5)*cw,yy,82,YEL,a,900) for j in range(m)]; m==len(q) and i<len(G)-1 and text(c,",",X+3.2*cw,yy,82,YEL,a,900)
        text(c,f"{max(1,n)} digits",560,715,76,TEAL,a*e(t,T["mult"]+.4),900)
    a=win(t,T["atoms"],T["so"])
    if a>0:   # 三个数字的位数，一格一位
        for i,(ts,l,n,col) in enumerate(((T["atoms"]-.1,"orders of one deck",68,YEL),(T["atoms"]+.3,"atoms on Earth",51,BLUE),(T["every"],"all those shuffles",28,RED))):
            g=a*e(t,ts); y=70+i*230; m=int(n*min(1,max(0,t-ts-.1)/.8)); text(c,l,50,y,56,FG,g,900,"l"); text(c,f"{n} digits",1066,y,56,col,g,900,"r"); [rr(c,50+j*15,y+26,12,78,4,col if j<m else CELL,g*(1 if j<m else .35)) for j in range(68)]
        text(c,"everyone alive, once a second, since the Big Bang",560,690,44,DIM,a*e(t,T["every"]+.3),700)
    a=win(t,T["so"],INF)
    if a>0:
        c.save(); c.translate(560,900)
        for i in range(13): g=e(t,T["so"]+i*.06,.3); d=(i-6)*8.2*g; c.save(); c.rotate(d); pcard(c,0,-500,250,_O[39+i],a*g); c.restore()
        c.restore(); g=a*e(t,T["so"]+.9); text(c,"nobody has ever held this order",560,130,68,YEL,g,900); text(c,"(almost certainly)",560,205,50,DIM,g,700)
# ---------- 8 一杯水 ----------
def tumbler(c,x,y,w,h,f,a=1,col="#4FA3F0",dots=None,t=0,al=.78):
    """x 为中心，y 为杯底；f 为水位；dots 为杯中红点（单位方框坐标）"""
    p=skia.Path(); p.moveTo(x-w/2,y-h); p.lineTo(x-w*.4,y); p.lineTo(x+w*.4,y); p.lineTo(x+w/2,y-h); p.close(); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeXYWH(x-w/2,y-h*f,w,h*f+2),P(col,al*a)); c.drawRect(skia.Rect.MakeXYWH(x-w/2,y-h*f,w,6),P("#CBE6FF",a*(f>.01)))
    if dots is not None: [c.drawCircle(x-w/2+w*u,y-h*f*v,3.1,P(RED,a)) for u,v in dots]
    c.restore(); q=P("#DCE7FB",a,8); q.setStrokeJoin(skia.Paint.kRound_Join); k=skia.Path(); k.moveTo(x-w/2,y-h); k.lineTo(x-w*.4,y); k.lineTo(x+w*.4,y); k.lineTo(x+w/2,y-h); c.drawPath(k,q)
def h2o(c,x,y,s,a=1,deg=0,col=BLUE): c.save(); c.translate(x,y); c.rotate(deg); c.scale(s,s); [c.drawCircle(d*17,15,11,P(FG,a)) for d in(-1,1)]; c.drawCircle(0,0,19,P(col,a)); c.restore()
def _dots(n=1565):
    r=np.random.default_rng(4); L=[]
    while len(L)<n:
        u,v=r.random(2)
        if abs(u-.5)<.385+.095*v: L.append((float(u),float(.012+.976*v)))
    return L
_DOT=_dots()
def sea(c,y,t,a=1,col="#2F78C4",h=400):
    q=skia.Path(); q.moveTo(0,y+h); q.lineTo(0,y); [q.lineTo(x,y+7*math.sin(x*.016+t*2.2)+4*math.sin(x*.041-t*1.7)) for x in range(0,1131,14)]; q.lineTo(1120,y+h); q.close(); c.drawPath(q,P(col,a))
def window(c,a=1,col="#14264A"):
    """圆角窗口：里面画海和天"""
    k=skia.Path(); k.addRoundRect(skia.Rect.MakeXYWH(0,10,1110,728),36,36); c.clipPath(k,skia.ClipOp.kIntersect,True); rr(c,0,10,1110,728,36,col,a)
def _spots(n=520):
    """只落在海里的点（经纬度）"""
    r=np.random.default_rng(6); L=[]
    while len(L)<n:
        lo,la=r.uniform(-180,180),math.degrees(math.asin(r.uniform(-.9,.9)))
        if not any(((((lo-o+180)%360-180)/(w*1.15))**2+((la-b)/(h*1.12))**2)<1 for o,b,w,h in LAND): L.append((float(lo),float(la)))
    return L
_SP=_spots(); _R8=np.random.default_rng(8).random((170,3)).tolist()
@ev
def st_glass(c,t,T):
    a=1-sm(t,T["ans"]-.05,.25)
    if a>0:
        g=a*e(t,T["q"]); w=sm(t,T["which"]-.15,.45); tumbler(c,560-280*w,560,300,400,.86,g); [h2o(c,560-280*w+(-90+i%4*60)+7*math.sin(t*2+i),265+i//4*84+7*math.cos(t*1.7+i),.95,a*e(t,T["glass"]+.3+i*.04),40*math.sin(t+i)) for i in range(16) if abs(-90+i%4*60)<100-(i//4)*6]
        globe(c,840,360,200,t,a*w); text(c,"molecules",280,640,60,FG,a*w,900); text(c,"in your glass",280,700,50,DIM,a*w,800); text(c,"glasses",840,640,60,FG,a*w,900); text(c,"in all the oceans",840,700,50,DIM,a*w,800); text(c,"or",560,390,84,YEL,a*w,900);
    a=win(t,T["ans"],T["pour"])
    if a>0:
        for i,(l,s,col,ts) in enumerate((("molecules in your glass","8,360,000,000,000,000,000,000,000",TEAL,T["ans"]+.05),("glasses in all the oceans","5,340,000,000,000,000,000,000",BLUE,T["ans"]+.45))): g=a*e(t,ts); y=110+i*190; text(c,l,1070,y,54,FG,g,800,"r"); text(c,s,1070,y+78,58,col,g,900,"r")
        big(c,"× 1,565",560,620,190,YEL,t,T["times"]+.15,a)
    a=win(t,T["pour"],T["mixed"])
    if a>0:
        u=sm(t,T["pour"]+.05,.8); c.save(); window(c,a); sea(c,520,t,a); c.save(); c.translate(600,230); c.rotate(-104*u); f=.86*(1-sm(t,T["pour"]+.35,1.7)); tumbler(c,0,120,190,250,max(.0,f),a,"#4FA3F0",_DOT[:420] if f>.05 else None); c.restore()
        for i in range(170):
            r1,r2,r3=_R8[i]; q=t-T["pour"]-.42-i*.0095
            if q>0: X=468-70*min(.68,q)+(r1-.5)*44*(1+q)+(r2-.5)*520*max(0,q-.68); yy=258+(r3-.5)*26+600*q*q if q<.68 else 536+190*r3*min(1,(q-.68)*1.3); c.drawCircle(X,yy,5,P(RED,a))
        c.restore()
    a=win(t,T["mixed"]-.35,T["fill"])
    if a>0:
        globe(c,560,360,300,t*1.1,a); n=int(len(_SP)*sm(t,T["mixed"]-.2,1.1))
        for lo,la in _SP[:n]:
            d=math.radians((lo+t*1.1*14+180)%360-180); f=math.cos(d)
            if f>.05: b=math.radians(la); c.drawCircle(560+300*math.sin(d)*math.cos(b),360-300*math.sin(b),4.6,P(RED,a*min(1,.35+f)))
        text(c,"mixed into every ocean",560,728,58,YEL,a*e(t,T["mixed"]),900)
    a=win(t,T["fill"],INF)
    if a>0:
        u=sm(t,T["fill"]-.05,.9); d=sm(t,T["fill"]+.95,.6); b=a*(1-sm(t,T["about"]-.35,.4)); c.save(); window(c,b); sea(c,470,t,b); c.restore(); yy=360+250*math.sin(math.pi*min(1,u))*(1 if u<1 else 0)
        z=sm(t,T["about"]-.4,.5); tumbler(c,560-240*z,640*z+yy*(1-z)+0,190+230*z,250+320*z,.86*sm(t,T["fill"]+.35,.4),a,"#4FA3F0",_DOT[:int(1565*eo((t-T["about"]+.1)/1.4))] if t>T["about"]-.1 else None)
        n=int(1565*eo((t-T["about"]+.1)/1.4)); g=a*e(t,T["about"]-.05); text(c,f"{n:,}",840,330,170,RED,g,900); text(c,"of your old",840,420,60,FG,g,900); text(c,"molecules",840,490,60,FG,g,900); text(c,"each dot is one",840,590,46,DIM,a*e(t,T["about"]+1),700)
