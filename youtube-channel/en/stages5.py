"""第五期（8 场比赛）的题目画面，约定同 stages.py：st_xxx(c,t,T) 画在 1120×740 的方框里，T 里没有的时刻当作“永不发生”。
比赛的时间：T["cd"] 开始倒数，T["go"] 起跑，T["ans"]=T["go"]+T["w"] 第一名过线。所有位置都来自 q05/runs.json（verify.py 的真实计算），只是放慢或加快。"""
from stages import *; from stages2 import ev,win,GRN,SLATE,CELL,brace; from stages3 import eo,big,pop_; from stages4 import walker,jet,tick,cross,box,CC4,hat
R5=json.load(open(os.path.dirname(os.path.abspath(__file__))+"/q05/runs.json")); LC=(YEL,RED,BLUE)
def ball(c,x,y,r,col,ang=0,s="",a=1):
    """会滚的球：花纹转，字母不转"""
    if a<=0 or r<=0: return
    c.save(); c.translate(x,y); c.drawCircle(0,0,r,P(col,a)); c.save(); c.rotate(ang); R_=skia.Rect.MakeLTRB(-r,-r,r,r)
    for d in(0,180): q=skia.Path(); q.moveTo(0,0); q.arcTo(R_,d,90,False); q.close(); c.drawPath(q,P(BG,.34*a))
    c.restore(); c.drawCircle(0,0,r-max(1,r*.06),P(BG,.45*a,max(2,r*.12))); c.drawOval(skia.Rect.MakeLTRB(-r*.62,-r*.78,-r*.02,-r*.4),P("#FFFFFF",.35*a))
    if s: c.drawCircle(0,0,r*.66,P(col,a)); text(c,s,0,r*.4,r*1.12,BG,a,900)
    c.restore()
def ring(c,x,y,r,col,ang=0,s="",a=1,w=.24):
    if a<=0: return
    c.save(); c.translate(x,y); k=r*(1-w/2); c.drawCircle(0,0,k,P(col,a,r*w)); c.save(); c.rotate(ang)
    for d in(0,180): z=P(BG,.4*a,r*w); z.setStrokeCap(skia.Paint.kButt_Cap); c.drawArc(skia.Rect.MakeLTRB(-k,-k,k,k),d,60,False,z)
    c.restore(); s and text(c,s,0,r*.34,r*.95,col,a,900); c.restore()
def lights(c,x,y,t,T):
    """起跑灯：和倒数的滴答声对齐，起跑时全绿"""
    g,cd=T["go"],T["cd"]; a=e(t,cd-.45,.3)*(1-sm(t,g+.9,.3))
    if a<=0: return
    n=4 if g-cd>3 else 3; w=n*70+22; rr(c,x-w/2,y-40,w,80,40,"#0B1326",a); rr(c,x-w/2,y-40,w,80,40,"#4A60A0",a,4)
    for j in range(n):
        on=t>=cd+j*(g-cd)/n; col=GRN if t>=g else RED if on else "#2A3B66"; X=x+(j-(n-1)/2)*70; (on or t>=g) and c.drawCircle(X,y,34,P(col,.25*a)); c.drawCircle(X,y,25,P(col,a))
def flag(c,x,y1,y2,a=1,s=14):
    """方格终点线"""
    for i in range(int((y2-y1)/s)):
        for j in(0,1): rr(c,x+(j-1)*s,y1+i*s,s+.5,s+.5,0,FG if (i+j)%2 else "#0B1220",a)
def pul(t,t0,k=3): return math.exp(-(t-t0)*k) if t>=t0 else 0
def first(T,*k): return min([T[x] for x in k]+[T["end"]+1])
def chip(c,x,y,s,sz,col,a=1,fg=BG,al="c"):
    if a<=0: return
    w=font(sz,900).measureText(s)+sz*.9; X=x-w/2 if al=="c" else x if al=="l" else x-w; rr(c,X,y-sz*.95,w,sz*1.35,sz*.4,col,a); text(c,s,X+w/2,y,sz,fg,a,900)
def path(c,p,col,a=1,s=5,dash=None):
    if a<=0 or len(p)<2: return
    q=skia.Path(); q.moveTo(*p[0]); [q.lineTo(*z) for z in p[1:]]; k=P(col,a,s); k.setStrokeJoin(skia.Paint.kRound_Join); dash and k.setPathEffect(skia.DashPathEffect.Make(list(dash),0)); c.drawPath(q,k)
def cut(p,u):
    """折线的前 u（0–1，按点数）"""
    x=max(0,min(1,u))*(len(p)-1); i=int(x); q=list(p[:i+1]); f=x-i
    if f>0: a,b=p[i],p[i+1]; q.append((a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f))
    return q
def places(c,x,y,rows,t,w=340,a=1):
    """名次条：rows=(时刻, 名次, 说明, 颜色)"""
    for i,(t0,n,s,col) in enumerate(rows):
        g=pop_(t,t0)*a
        if g>0: X=x+i*(w+14); c.save(); c.translate(X+w/2,y+38); c.scale(min(1.08,g),min(1.08,g)); rr(c,-w/2,-38,w,76,20,"#0B1326",min(1,g)); rr(c,-w/2,-38,w,76,20,col,min(1,g),4); text(c,n,-w/2+20,17,46,col,min(1,g),900,"l"); text(c,s,w/2-20,15,min(40,40*(w-154)/max(1,font(40,800).measureText(s))),FG,min(1,g),800,"r"); c.restore()

# ---------- 1 三条轨道 ----------
K1,X1,Y1,RB,RUN=.85,84,204,30,88; LN=dict(A=(92,-70),B=(46,-35),C=(0,0)); DP=(21,-16)
TR={n:dict(t=v["t"],p=np.array(v["pts"])*K1,s=np.array(v["shape"])) for n,v in R5["tracks"].items()}
for n_,v_ in TR.items():
    v_["len"]=np.r_[0,np.cumsum(np.hypot(*np.diff(v_["p"],axis=0).T))]; q_=v_["s"][:,:2]*K1+v_["s"][:,2:]*RB; v_["rail"]=[tuple(z) for z in q_]+[(970*K1+4,330*K1+RB),(970*K1+RUN+RB+10,330*K1+RB)]
VEND=330*K1*2/(R5["cyc"]["th"]*math.sqrt(R5["cyc"]["r"])/math.sqrt(2*330))   # 终点速度（像素每单位时间），三条都一样
def on_track(n,u):
    """u：时间，1=曲线那只球到终点的时刻。返回位置和转角；过线以后在平地上慢慢停下"""
    v=TR[n]; z=max(0,u)/v["t"]; m=len(v["p"])-1
    if z<1: i=min(m-1,int(z*m)); f=z*m-i; q=v["p"][i]*(1-f)+v["p"][i+1]*f; s=v["len"][i]*(1-f)+v["len"][i+1]*f
    else: d=(RUN-14)*(1-math.exp(-VEND*(u-v["t"])/(RUN-14))); q=v["p"][-1]+(d,0); s=v["len"][-1]+d
    return X1+LN[n][0]+q[0],Y1+LN[n][1]+q[1],math.degrees(s/RB)
def rail(c,n,col,a=1,u=1,hot=0):
    v=[(X1+LN[n][0]+x,Y1+LN[n][1]+y) for x,y in cut(TR[n]["rail"],u)]
    if len(v)<2 or a<=0: return
    q=skia.Path(); q.moveTo(v[0][0]-DP[0],v[0][1]-DP[1]); [q.lineTo(x-DP[0],y-DP[1]) for x,y in v[1:]]; [q.lineTo(x+DP[0],y+DP[1]) for x,y in v[::-1]]; q.close(); c.drawPath(q,P(col,(.26+.3*hot)*a))
    path(c,[(x+DP[0],y+DP[1]) for x,y in v],col,.5*a,3); path(c,[(x-DP[0],y-DP[1]) for x,y in v],col,a,7+6*hot)
def wig(c,x,y,s,a=1):
    """牛顿：长卷发、深色外套（自己画的）"""
    c.save(); c.translate(x,y); c.scale(s,s); H="#D9D2C2"
    q=skia.Path(); q.moveTo(-74,150); q.cubicTo(-78,60,-40,44,0,44); q.cubicTo(40,44,78,60,74,150); q.close(); c.drawPath(q,P("#7A4A3A",a)); poly(c,((-16,46),(0,84),(16,46)),FG,a)
    for i in range(7): c.drawCircle(-37+3*math.sin(i*2.1),-34+i*15,17,P(H,a)); c.drawCircle(37+3*math.sin(i*2.1+1),-34+i*15,17,P(H,a))
    c.drawOval(skia.Rect.MakeLTRB(-31,-44,31,40),P("#F1C9A5",a)); c.drawOval(skia.Rect.MakeLTRB(-40,-66,40,-22),P(H,a))
    for d in(-1,1): c.drawCircle(d*12,-4,4,P(BG,a)); line(c,d*6,-15,d*18,-17,"#8A7B66",a,4)
    line(c,0,0,3,12,"#D9A37C",a,4); line(c,-8,24,8,24,"#B5654A",a,4); c.restore()
def clockf(c,x,y,r,h,a=1,col=FG):
    """钟面，h 是小时（可以带小数）"""
    c.drawCircle(x,y,r,P("#0B1326",a)); c.drawCircle(x,y,r,P(col,a,r*.1))
    for i in range(12): w=i*math.pi/6; line(c,x+math.sin(w)*r*.76,y-math.cos(w)*r*.76,x+math.sin(w)*r*.84,y-math.cos(w)*r*.84,col,a,r*.05)
    for w,l,s in((h%12*math.pi/6,.46,.1),(h%1*2*math.pi,.68,.07)): line(c,x,y,x+math.sin(w)*r*l,y-math.cos(w)*r*l,YEL,a,r*s)
    c.drawCircle(x,y,r*.08,P(YEL,a))
@ev
def st_tracks(c,t,T):
    go,r,w=T["go"],T["ans"],T["w"]; late=first(T,"year","newton","wheel"); a=1-sm(t,late-.16,.2); NM=dict(A="straight line",B="curve",C="steep drop")
    if a>0:
        sl=T["steep"]; dv=T["dives"]; en=first(T,"year","newton","wheel")
        if t<sl: u=(t-go)/w
        elif t<dv: u=.44*sm(t,sl+.25,max(.5,min(dv,sl+4)-sl-.3))
        else: u=.44+.62*max(0,(t-dv)/max(1,en-dv-.5))
        for i,n in enumerate("ABC"): rail(c,n,LC[i],a*(1 if t<sl or n!="C" else .3),min(1,max(0,(t-T["q"]-.05-i*.22)/.7)),max(pul(t,T["opt"][i],2),(.5+.5*math.sin(t*9))*win(t,T["last"],sl) if n=="A" else 0))
        # 起点横杆、终点方格线
        g=a*e(t,T["same"]-.2 if T["same"]<1e8 else T["q"],.3); sw=1+.8*pul(t,T["same"],3); o=1-sm(t,go-.02,.12) if t<sl else 1-sm(t,sl+.15,.2)
        x0,y0=X1+36,Y1+6; line(c,x0-20,y0+15,x0+92+20,y0-70-15,FG,g*o,8*sw)
        text(c,"START",X1-60,Y1-108,40,FG,g*(1-sm(t,go,.3)),900,"l")
        fx,fy=X1+970*K1,Y1+330*K1+RB; sw=1+.5*pul(t,T["fin"],3); g=a*e(t,T["fin"]-.2 if T["fin"]<1e8 else T["q"],.3)
        for i in range(8):
            for j in(0,1): z=i/8; X,Y=fx-21+z*134+j*13,fy+16-z*102; poly(c,((X,Y),(X+13,Y),(X+13+16.75,Y-12.75),(X+16.75,Y-12.75)),FG if (i+j)%2 else "#0B1220",g)
        X,Y=fx+113,fy-86; line(c,X,Y,X,Y-118*sw,FG,g,6); [rr(c,X-72+k%4*18,Y-118*sw+k//4*16,18.5,16.5,0,FG if (k+k//4)%2 else "#0B1220",g) for k in range(12)]
        if t>=dv: fl=Y1+330*K1; path(c,[(X1+390,fl-35),(X1+46+970*K1,fl-35)],YEL,a*e(t,dv+.1),5,(16,12)); text(c,"level of the finish",X1+560,fl-56,44,YEL,a*e(t,dv+.15),800)
        if T["last"]<=t<sl: x1,y1=X1+92+470*K1,Y1-70+160*K1; c.save(); c.translate(x1,y1); c.rotate(math.degrees(math.atan2(330,970))); chip(c,20,-58,"the shortest way",46,YEL,a*e(t,T["last"]+.35)); c.restore()
        for i,n in enumerate("ABC"):
            x,y,q=on_track(n,u); z=a*(1 if t<sl or n!="C" else .3)*min(1,pop_(t,T["three"]+i*.14)); y-=0 if t>go else 14*abs(math.sin((t-T["opt"][i])*9))*pul(t,T["opt"][i],3.5)
            if sl<=t and n!="C" and u>.02:   # 速度箭头
                x2,y2,_=on_track(n,u+.012); d=math.hypot(x2-x,y2-y); L=d*13; arrow(c,x,y,x+(x2-x)/d*(L+RB+8),y+(y2-y)/d*(L+RB+8),FG,z*(1-sm(t,dv+.1,.3)),7,18)
            ball(c,x,y,RB*(min(1.05,pop_(t,T["three"]+i*.14)) if t<go-2 else 1),LC[i],q,n,z)
        v=a*(1-sm(t,first(T,"last","steep","year","newton","wheel")-.16,.2)) if T["last"]>1e8 else a*(1-sm(t,sl-.16,.2)); places(c,26,640,[(go+w*TR[n]["t"]+.05,"1st" if n=="B" else "2nd" if n=="C" else "3rd",NM[n],LC["ABC".index(n)]) for n in "BCA"],t,346,v)
        text(c,"faster right away",X1+470,Y1-80,58,TEAL,a*win(t,sl+.5,dv),900)
    lights(c,640,66,t,T)
    a=win(t,T["year"],first(T,"newton","wheel"))
    if a>0:
        big(c,"1696",560,190,190,YEL,t,T["year"]+.05,a); text(c,"What's the fastest track?",560,280,64,FG,a*e(t,T["year"]+1.2),900); x1,y1,x2,y2=150,400,970,600; rn=np.random.default_rng(4)
        for i in range(7):
            v=a*win(t,T["year"]+1.5+i*.42,T["year"]+2.6+i*.42,.25); b,d=float(rn.uniform(-.1,1.1)),float(rn.uniform(.1,1.3)); path(c,[(x1+(x2-x1)*z,y1+(y2-y1)*(b*z*(1-z)*2.4+z**(.35+d))+(70*math.sin(z*9)*z*(1-z) if i%3==1 else 0)) for z in np.linspace(0,1,40)],CC4[i%4],v,7)
        for x,y,s in((x1,y1,"start"),(x2,y2,"finish")): c.drawCircle(x,y,20,P(FG,a)); text(c,s,x,y+72,46,FG,a,800)
    a=win(t,T["newton"],T["wheel"])
    if a>0:
        n0,n1=T["newton"],T["wheel"] if T["wheel"]<1e8 else T["end"]; u=sm(t,n0+1.9,max(1,n1-n0-3)); rr(c,80,40,430,330,20,"#0A1230",a); rr(c,80,40,430,330,20,"#7C5C86",a*(1-sm(u,.02,.3))); rr(c,80,40,430,330,20,"#6E5136",a,14)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(88,48,502,362)); [c.drawCircle(110+(i*97)%380,64+(i*61)%280,2.6,P(FG,a*min(1,u*4)*(.4+.4*math.sin(t*2+i)))) for i in range(16)]; x=120+350*u; y=250-150*math.sin(math.pi*(.15+.7*u)); c.drawCircle(x,y,38,P("#F4EFD8",a)); c.drawCircle(x+17,y-9,33,P("#0A1230",a)); c.drawCircle(x+17,y-9,33,P("#7C5C86",a*(1-sm(u,.02,.3)))); c.restore(); line(c,295,46,295,364,"#6E5136",a,9); line(c,86,205,504,205,"#6E5136",a,9)
        clockf(c,890,170,118,16+12*u,a); text(c,"4 p.m." if u<.07 else "midnight" if .62<u<.72 else "4 a.m." if u>.97 else "",890,345,54,YEL,a,900)
        wig(c,430,470,1.25,a); rr(c,60,600,1000,34,10,"#8A5F3A",a); rr(c,110,634,40,100,6,"#6E4820",a); rr(c,970,634,40,100,6,"#6E4820",a)
        poly(c,((540,598),(800,598),(840,556),(580,556)),"#F3EFE2",a); p=[(600+200*z,563+27*(2.6*z*(1-z)+z)*.62) for z in np.linspace(0,1,24)]; path(c,cut(p,u*1.02),RED,a,5); qx,qy=cut(p,u*1.02)[-1]; qx+=4*math.sin(t*13); line(c,qx,qy,qx+46,qy-86,FG,a,6); poly(c,((qx+30,qy-52),(qx+76,qy-126),(qx+58,qy-60)),FG,a)
        line(c,500,580,qx+20,qy-36,"#7A4A3A",a,22); h=96-58*u; rr(c,925,600-h,34,h,5,"#F4EFD8",a); f=1+.14*math.sin(t*17)+.08*math.sin(t*29); q=skia.Path(); q.moveTo(942,600-h-62*f); q.cubicTo(966,600-h-22,956,600-h-4,942,600-h-4); q.cubicTo(928,600-h-4,918,600-h-22,942,600-h-62*f); c.drawPath(q,P("#FFB347",a)); c.drawCircle(942,600-h-26,95,P("#FFB347",.1*a*f)); c.drawCircle(942,600-h-26,180,P("#FFB347",.05*a*f))
    a=e(t,T["wheel"]-.1,.3)
    if a>0:
        z=.98; R_=R5["cyc"]["r"]*z; th=R5["cyc"]["th"]; x0,y0=70,170; u=th*sm(t,T["wheel"]+.35,3.4); line(c,20,y0,1100,y0,"#8FA6DA",a,9); f=lambda v:(x0+R_*(v-math.sin(v)),y0+R_*(1-math.cos(v)))
        path(c,[f(v) for v in np.linspace(0,th,90)],DIM,.5*a,4,(10,14)); path(c,[f(v) for v in np.linspace(0,max(.01,u),90)],RED,a,13); X=x0+R_*u; Y=y0+R_
        c.drawCircle(X,Y,R_-3,P("#22335E",.55*a)); c.drawCircle(X,Y,R_-3,P(BLUE,a,8))
        for k in range(6): v=u+k*math.pi/3; line(c,X,Y,X-(R_-8)*math.sin(v),Y-(R_-8)*math.cos(v),BLUE if k else YEL,(.45 if k else 1)*a,5 if k else 8)
        c.drawCircle(X,Y,11,P(BLUE,a)); px,py=f(u); c.drawCircle(px,py,22,P(YEL,a)); c.drawCircle(px,py,22,P(BG,a,4)); text(c,"a rolling wheel draws it",560,110,60,FG,a*e(t,T["wheel"]+.3),900); text(c,"the fastest curve",560,690,72,RED,a*e(t,T["wheel"]+2.6),900)

# ---------- 2 落下和横着射出 ----------
G9,HT,VX=9.81,45,30; KM=8.7; YT,XA,XB=150,150,284; YG=YT+HT*KM+6; TF=math.sqrt(2*HT/G9)
def fall(tau): z=min(TF,max(0,tau)); return YT+KM*.5*G9*z*z,XB+KM*VX*z
def puff(c,x,y,t,t0,a=1):
    u=(t-t0)/.5
    if 0<=u<1: [c.drawCircle(x+d*70*eo(u),y-18*math.sin(math.pi*u)*(1+(i%2)),13*(1-u*.6),P(FG,.55*(1-u)*a)) for i,d in enumerate((-1,-.55,.5,1))]
def cannon(c,x,y,s,t,t0,a=1):
    k=pul(t,t0,7)*16; c.save(); c.translate(x-k,y); c.scale(s,s); rr(c,-96,-24,104,48,20,"#5A70A8",a); rr(c,-4,-29,18,58,6,"#8FA6DA",a); c.restore(); c.drawCircle(x-62*s,y+30*s,24*s,P("#33456F",a)); c.drawCircle(x-62*s,y+30*s,24*s,P("#8FA6DA",a,5)); u=(t-t0)/.35
    if 0<=u<1: [c.drawCircle(x+30+60*eo(u)*f,y+d*22*eo(u),20*(1-u),P(FG,.7*(1-u)*a)) for d,f in((-1,.8),(0,1.2),(1,.8))]
def satl(c,x,y,deg,a=1): c.save(); c.translate(x,y); c.rotate(deg); [rr(c,d*46-26,-13,52,26,4,BLUE,a) for d in(-1,1)]; [line(c,d*46-9+k*18,-13,d*46-9+k*18,13,BG,a,2) for d in(-1,1) for k in(0,1)]; rr(c,-17,-20,34,40,6,FG,a); c.drawCircle(0,0,8,P(YEL,a)); c.restore()
@ev
def st_drop(c,t,T):
    go,r=T["go"],T["ans"]; late=first(T,"faster","enough","never","sat"); a=1-sm(t,late-.16,.2)
    if a>0:
        sd,st=T["side"],T["stop"]; FZ=(math.sqrt(2*5/G9),math.sqrt(2*20/G9),math.sqrt(2*35/G9)); end=min(T["air"] if T["air"]<1e8 else late,late); n=0; fz=None; rp=first(T,"side","stop")
        if t<rp: tau=(t-go)*TF/T["w"]; t0=go
        elif t<st: tau=.55+.95*sm(t,sd+.1,max(.6,st-sd-.3)); t0=sd-9
        else:
            L=max(2.4,end-st-.2)/3; k=min(2,int((t-st)/L)); v=(t-st)-k*L; z0=FZ[k-1] if k else .3; tau=z0+(FZ[k]-z0)*sm(v,0,L*.42); fz=k; n=e(v,L*.42,.2); t0=st-9
            if t>st+3*L: tau=FZ[2]; n=1
        rr(c,-10,YG+22,1140,190,0,"#1F4A33",a); rr(c,-10,YG+22,1140,12,0,GRASS,a); rr(c,14,YT+30,84,YG-YT-8,4,"#33456F",a); [rr(c,24+j*34,YT+58+i*52,20,26,3,"#4A60A0",a) for i in range(7) for j in(0,1)]
        rr(c,4,YT+24,114,16,6,"#8FA6DA",a); o=sm(t,t0,.12) if t>=go else 0
        for d,x in((1,116),(-1,184)): c.save(); c.translate(x,YT+30); c.rotate(d*88*o); rr(c,0 if d>0 else -34,-6,34,12,4,FG,a); c.restore()
        rr(c,182,YT+24,76,16,6,"#8FA6DA",a); cannon(c,XB-32,YT,.78,t,t0,a)
        if t<go or tau<0: tau=0
        y,x=fall(tau); al=[a*max(e(t,T["two"],.3),0)*min(1,pop_(t,T["two"]+i*.15)) for i in(0,1)]
        if t>=r and t<rp or fz is not None:   # 每半秒留一个影子
            for k in range(1,7):
                z=k*.5
                if z<tau: Y,X=fall(z); c.drawCircle(XA,Y,27,P(YEL,.28*a,4)); c.drawCircle(X,Y,27,P(RED,.28*a,4))
        path(c,[(fall(z)[1],fall(z)[0]) for z in np.linspace(0,max(.01,tau),40)],RED,.45*a*(tau>0),4,(3,12)); path(c,[(XA,YT),(XA,max(YT+.1,y))],YEL,.45*a*(tau>0),4,(3,12))
        for i,(X,col) in enumerate(((XA,YEL),(x,RED))):
            hop=0 if t>go else 12*abs(math.sin((t-T["opt"][i])*9))*pul(t,T["opt"][i],3.5)
            ball(c,X,y-hop-(6 if y<YT+1 else 0),29,col,0 if i==0 else tau*300,"AB"[i],al[i])
        if t<go: g=a*win(t,T["shot"],T["cd"]-.2); arrow(c,XB+36,YT,XB+200,YT,RED,g,10,28); g=a*win(t,T["drops"],T["cd"]-.2); arrow(c,XA,YT+56,XA,YT+180,YEL,g,10,28)
        if fz is None and sd<=t<st:   # 往下的箭头一样长，往旁边的不影响
            v=a*e(t,sd+.3); L=G9*tau*13; arrow(c,XA,y+26,XA,y+34+L,FG,v,8,20); arrow(c,x,y+26,x,y+34+L,FG,v,8,20); arrow(c,x+28,y,x+150,y,RED,v,8,20); text(c,"same fall",(XA+x)/2+20,y+58+L*.5,50,FG,v,900)
        if fz is not None: h=HT-.5*G9*tau*tau; line(c,XA,y,x,y,FG,a*n,5); chip(c,(XA+x)/2,y+15,f"{h:.0f} m",50,FG,a*n); text(c,"same height",(XA+x)/2 if fz else x+190,y-44 if fz else y+18,54,YEL,a*n,900)
        for X in(XA,XB+KM*VX*TF): puff(c,X,YG+16,t,r,a)
        big(c,"TIE!",600,YG-90,150,TEAL,t,r+.05,a*(1-sm(t,rp-.16,.2))); chip(c,560,70,"no air in the way",50,BLUE,a*e(t,T["air"]))
    lights(c,640,66,t,T)
    a=e(t,late-.1,.3)
    if a>0:
        R_,X,Y=205,560,425; g_=min(1.0,max(.45,(T["enough"]-T["faster"])/3)); S=[T["faster"],T["faster"]+g_,T["faster"]+2*g_,T["enough"]]; [c.drawCircle((i*173)%1120,(i*97)%740,2.4,P(FG,a*(.3+.3*math.sin(t*1.7+i)))) for i in range(40)]; globe(c,X,Y,R_,2.4,a); f=lambda z:(X+z[0]*R_,Y-z[1]*R_)
        poly(c,((X-46,Y-R_+7),(X-14,Y-R_-30),(X+14,Y-R_-30),(X+46,Y-R_+7)),"#8FA6DA",a); cannon(c,X+12,Y-R_*1.16,.42,t,max([s for s in S if s<=t]+[-9]),a)
        for i,(o,s) in enumerate(zip(R5["orbit"],S)):
            if t<s: continue
            p=[f(z) for z in o["p"]]; col=(SLATE,SLATE,SLATE,YEL)[i]
            if i<3: u=min(1,(t-s)/(.75+.2*i)); path(c,cut(p,u),(FG,YEL,"#FFA94D")[i],a*(1 if t<T["enough"] else .45),5,(3,11)); q=cut(p,u)[-1]; ball(c,*q,11,(FG,YEL,"#FFA94D")[i],0,"",a); puff(c,*q,t,s+.75+.2*i,a)
            else:
                u=(t-s)/3.6; path(c,cut(p,u),TEAL,a,7); q=cut(p,u%1)[-1]; sa=e(t,T["sat"],.3); ball(c,*q,15,TEAL,0,"",a*(1-sa)); satl(c,*q,(u%1)*360,sa*a)
        text(c,"faster: lands farther away",560,80,62,FG,a*win(t,T["faster"]+.2,T["enough"]),900); text(c,"it falls, and never lands" if T["sat"]>t else "a satellite: falling forever",560,80,62,TEAL,a*e(t,T["never"]),900)

# ---------- 3 自动步道 ----------
W3=R5["walk"]; K3=17.1; X3=44; YR,YB_=330,592
def on_walk(rows,s): return float(np.interp(s,[q[0] for q in rows],[q[1] for q in rows]))
def belt(c,y,s,a=1,hot=0):
    """一条路：地板、步道（箭头随皮带走）、地板。s 是已经过去的秒数"""
    x1,x2=X3+W3["f1"]*K3,X3+(W3["f1"]+W3["b1"])*K3; rr(c,X3-30,y+4,x1-X3+30,20,4,"#4A5E92",a); rr(c,x2,y+4,X3+60*K3-x2+20,20,4,"#4A5E92",a); rr(c,x1,y,x2-x1,28,14,"#0B1326",a); c.save(); c.clipRect(skia.Rect.MakeLTRB(x1+6,y,x2-6,y+28)); d=(s*W3["w"]*K3)%46
    for i in range(-1,int((x2-x1)/46)+1): X=x1+i*46+d; path(c,[(X,y+6),(X+10,y+14),(X,y+22)],TEAL,a*(.75+.25*hot),6)
    c.restore(); rr(c,x1,y,x2-x1,28,14,TEAL,a*(.8+.2*hot),4+4*hot); rr(c,x1+14,y-64,x2-x1-28,64,10,"#9CC4F5",.13*a); line(c,x1+14,y-64,x2-14,y-64,"#9CC4F5",.6*a,7)
def shoe(c,x,y,r,u,col,a=1):
    """系鞋带的倒计时圈"""
    if a<=0: return
    c.drawCircle(x,y,r,P("#0B1326",a)); c.drawCircle(x,y,r,P("#4A60A0",a,6)); z=P(col,a,9); c.drawArc(skia.Rect.MakeLTRB(x-r,y-r,x+r,y+r),-90,-360*(1-u),False,z); k=r/40; c.save(); c.translate(x,y); c.scale(k,k); q=skia.Path(); q.moveTo(-24,-14); q.lineTo(-4,-14); q.cubicTo(2,2,24,0,26,14); q.lineTo(-24,14); q.close(); c.drawPath(q,P(FG,a)); [line(c,-4+i*7,-10+i*6,3+i*7,-14+i*5.5,RED,a,4) for i in(0,1,2)]; c.restore()
@ev
def st_walkway(c,t,T):
    go,r,w=T["go"],T["ans"],T["w"]; both=T["both"]; late=first(T,"run","floor","rest"); a=1-sm(t,late-.16,.2); fin=W3["blue"][-1][0]; k=fin/w; rd,bl=W3["red"],W3["blue"]; sh=W3["s"]
    if a>0:
        if t<both and t<T["moves"]: s=max(0,(t-go)*k); m=None
        else: b0=min(both,T["moves"]); m=max(0,(t-b0-.3)/max(1.5,min(T["so"],late)-b0-.9)); s=None
        for y,rows,col,nm,i in((YR,rd,RED,"A",0),(YB_,bl,BLUE,"B",1)):
            flag(c,X3+60*K3+6,y-126,y+24,a,12); chip(c,X3+60*K3+6,y-142,"GATE",34,FG,a*(1-sm(t,go+rd[-1][0]/k*.8,.3)) if t<first(T,"both","moves") else a)
            t1,t2=(rd[1][0],rd[2][0]) if i==0 else (bl[2][0],bl[3][0]); q=(t1+sh*min(1,m)) if m is not None else s; belt(c,y,(q if q>0 else t*2.2) if m is None else t1+sh*min(1.0,m)+max(0,m-1)*3,a,(.5+.5*math.sin(t*7))*win(t,T["moves"],T["none"]) if i else 0)
            x=on_walk(rows,q); st_=t1<=q<=t2; X=X3+x*K3; pv=0
            if t<go:   # 提问时示范停在哪里
                ph=win(t,T["red" if i==0 else "blue"],T["who"] if T["who"]<1e8 else T["cd"]-.3,.25); X=X+(X3+(rows[1][1] if i==0 else rows[2][1])*K3+(0 if i==0 else 1)*0-X)*sm(t,T["red" if i==0 else "blue"]-.05,.6)*(1-sm(t,(T["who"] if T["who"]<1e8 else T["cd"]-.3)-.1,.5)); pv=ph
            v=a*min(1,pop_(t,T["two"]+i*.18)); mv=(t>=go and not st_ and x<59.9) or (t<go and abs(X-X3)>3 and pv<.95); walker(c,X,y,1.02,2,col,v,t*13 if mv else 0); hop=0 if t>go else 10*abs(math.sin((t-T["opt"][i])*9))*pul(t,T["opt"][i],3.5); c.drawCircle(X,y-137-hop,21,P(col,v)); text(c,nm,X,y-126-hop,31,BG,v,900)
            if t<go: shoe(c,X+58,y-168,36,0,col,a*pv); shoe(c,X+58,y-168,36,0,YEL,a*win(t,T["shoe"],T["red"]) if T["shoe"]<T["red"] else 0)
            elif st_ and x<59.9: shoe(c,X+58,y-168,36,min(1,(q-t1)/sh),col,a)
            if m is not None:
                x1=X3+rows[1 if i==0 else 2][1]*K3; X2=X
                if i: brace(c,x1,max(x1+4,X2),y+52,BLUE,a*e(t,T["moves"])*(1-sm(t,T["so"]-.15,.2)),7,-14); text(c,f"+{(X2-x1)/K3:.1f} m, for free",x1+150,y+112,56,BLUE,a*e(t,T["moves"])*(1-sm(t,T["so"]-.15,.2)),900)
                else: text(c,"+0 m",x1,y+84,56,RED,a*e(t,T["none"]),900)
            g=pop_(t,go+rows[-1][0]/k)*a*(m is None); g>0 and chip(c,1085,y-178,f"{rows[-1][0]:.0f} seconds",48,col,min(1,g),BG,"r")
        g=a*win(t,T["so"],late); chip(c,X3+W3["f1"]*K3+222,YB_+90,"take your break here",48,TEAL,g); g>0 and cross(c,X3+W3["f1"]*K3-86,YR-90,64,RED,g)
    lights(c,560,62,t,T)
    a=win(t,late,T["rest"])
    if a>0:
        text(c,"Run for 10 seconds: how much time do you save?",560,78,45,FG,a,900); L=((T["floor"],"on the normal floor",11.4,YEL,175),(T["floor"],"on the walkway",7.6,TEAL,430))
        for i,(t0,s,v,col,y) in enumerate(L):
            t0=min(t0+i*.7,T["end"]); g=a*e(t,late+.15+i*.2); text(c,s,40,y+42,54,FG,g,900,"l"); u=e(t,t0,.9); rr(c,40,y+68,1040,92,20,"#22335E",g); rr(c,40,y+68,max(40,1040*v/12*u),92,20,col,g*(u>0)); text(c,f"{v*u:.1f} s",40+1040*v/12*u-24,y+136,64,BG,g*e(t,t0+.3),900,"r"); X=1000; i or walker(c,X,y+52,.62,2,col,g,t*22)
            if i: walker(c,X,y+52,.62,2,col,g,t*22)
        big(c,"The floor saves more",560,690,72,YEL,t,T["more"],a)
    a=e(t,T["rest"]-.1,.3)
    if a>0:
        y=430; x1,x2=410,1080; rr(c,-20,y+4,430,24,4,"#4A5E92",a); rr(c,x1,y,x2-x1,32,16,"#0B1326",a); c.save(); c.clipRect(skia.Rect.MakeLTRB(x1+6,y,x2-6,y+32)); d=(t*95)%46; [path(c,[(x1+i*46-46+d,y+7),(x1+i*46-36+d,y+16),(x1+i*46-46+d,y+25)],TEAL,a,6) for i in range(17)]; c.restore(); rr(c,x1,y,x2-x1,32,16,TEAL,a,5)
        X=40+((t*330)%350); walker(c,X,y,1.6,2,YEL,a,t*21); [line(c,X-62-j*8,y-150+j*40,X-110-j*8,y-150+j*40,FG,.5*a,6) for j in(0,1,2)]; X=x1+90+((t*95)%520); walker(c,X,y,1.6,2,BLUE,a,0); text(c,"z z z",X+62,y-210+6*math.sin(t*3),50,BLUE,a,900)
        big(c,"RUN",200,y+150,110,YEL,t,T["rest"]+1.2,a); text(c,"where you're slow",200,y+214,44,FG,a*e(t,T["rest"]+1.4),800); big(c,"REST",745,y+150,110,TEAL,t,T["rest"]+.05,a); text(c,"where you're fast",745,y+214,44,FG,a*e(t,T["rest"]+.3),800)

# ---------- 4 顺风逆风 ----------
W4=R5["wind"]; XH,XC=150,950
def streaks(c,x1,x2,y1,y2,t,v,a,n=16,col="#9CC4F5"):
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x1,y1,x2,y2))
    for i in range(n): L=70+(i*37)%80; X=x1-L+((i*173.3+t*v*(1+.25*((i*7)%5)/5))%(x2-x1+2*L)); Y=y1+14+((i*53.7)%(y2-y1-28)); line(c,X,Y,X+L,Y,col,.38*a,5)
    c.restore()
def there(m,legs):
    """飞了 m 分钟以后：位置 0–1、是否在回程"""
    o,b=legs; return (max(0,m)/o,False) if m<o else (max(0,1-(m-o)/b),True)
def fly(c,x,y,s,back,col,a=1):
    c.save(); c.translate(x,y); c.scale(-1 if back else 1,1); jet(c,0,0,s,0,col,a); c.restore()
@ev
def st_wind(c,t,T):
    go,r,w=T["go"],T["ans"],T["w"]; k=120/w; nv=T["never"]; a=1-sm(t,nv-.16,.2); L=((255,W4["still"],YEL,"A" if 0 else "no wind",1),(560,W4["wind"],BLUE,"wind",0))
    if a>0:
        ck=T["clock"]; f1,f2=T["forty"],T["hurts"]
        for i,(y,legs,col,nm,o) in enumerate(L):
            rr(c,0,y-140,1120,196,26,"#16264E" if i==0 else "#1B3566",a); rr(c,0,y-140,1120,196,26,"#3A4C7A",a,3); i and streaks(c,4,1116,y-136,y+52,t,420,a*max(.55,win(t,T["wind"],T["cd"]))); house(c,74,y+40,.88,a); town(c,1052,y+40,.82,a); path(c,[(XH,y-42),(XC,y-42)],FG,.3*a,4,(4,14))
            if t<go: m=0 if i==0 else 20*win(t,T["wind"],T["who"] if T["who"]<1e8 else T["cd"]-.3,.5) if t<T["front"] else 0 if t>(T["who"] if T["who"]<1e8 else T["cd"]-.3)+.6 else 160-60*win(t,T["front"]-2,T["who"] if T["who"]<1e8 else T["cd"]-.3,.5)
            elif t<ck: m=(t-go)*k
            else:   # 重放：顺风 40 分钟、逆风 2 小时
                h=f2 if f2<1e8 else f1+2.2; e_=first(T,"longer","never"); m=legs[0]*min(1,max(0,(t-f1)/max(.8,h-f1-.2))) if t<h else legs[0]+legs[1]*min(1,(t-h)/max(1,e_-h-.2)) if i else 0
                if i==0: m=min(120,max(0,(t-f1)/max(1,e_-f1-.4)*(legs[0]+legs[1])*1.0)) if t<h else min(120,40+(t-h)/max(1,e_-h-.2)*120) if t>=h else 0
                if i==0: m=min(120,L[1][1][0]*min(1,max(0,(t-f1)/max(.8,h-f1-.2)))) if t<h else min(120,40+120*(t-h)/max(1,e_-h-.2))
            u,bk=there(m,legs); bk=bk or m>=sum(legs)-.01; X=XH+(XC-XH)*u; g=a*min(1,pop_(t,T["two"]+i*.18)); hop=0 if t>go else 12*abs(math.sin((t-T["opt"][1-i])*9))*pul(t,T["opt"][1-i],3.5); fly(c,X,y-44+4*math.sin(t*2.6+i)-hop,1.4,bk,col,g)
            if i and t<go:   # 介绍风：去的时候在背后推，回来时迎面吹
                g=a*win(t,T["wind"]+.3,T["front"]); [arrow(c,X-250-j*0,y-84+j*42,X-120,y-84+j*42,TEAL,g,9,24) for j in(0,1,2)]; g=a*win(t,T["front"]+.2,T["who"] if T["who"]<1e8 else T["cd"]-.3); [arrow(c,X-250,y-84+j*42,X-120,y-84+j*42,RED,g,9,24) for j in(0,1,2)]
            text(c,nm,560,y-98,46,col,a*(1-sm(t,ck-.16,.2)),900)
            if t>=ck:   # 时间条
                v=a*e(t,ck); x0,W_=XH-30,760; q1=min(m,legs[0]); q2=max(0,m-legs[0]); z=W_/160; rr(c,x0,y+66,W_,44,10,"#22335E",v); rr(c,x0,y+66,q1*z,44,0,TEAL,v*(q1>0)); q2>0 and rr(c,x0+q1*z,y+66,q2*z,44,0,RED if i else "#7FA0D8",v)
                hm=lambda q:f"{q:.0f} min" if q<60 else f"{int(q//60)} h {int(q%60):02d}" if q%60>=1 else f"{int(q//60)} h"; text(c,hm(m),x0+W_+24,y+104,48,FG,v,900,"l")
                if q1*z>90: text(c,hm(q1) if q1>=legs[0]-.5 else "",x0+q1*z/2,y+101,36,BG,v,900)
                if q2*z>90: text(c,hm(q2) if q2>=legs[1]-.5 else "",x0+q1*z+q2*z/2,y+101,36,BG,v,900)
                if i and m>=159: pu=.5+.5*math.sin(t*8); rr(c,x0+40*z-4,y+62,120*z+8,52,10,RED,a*pu*win(t,T["longer"],nv),6)
        for i,y in((0,255),(1,560)): g=pop_(t,go+sum(L[i][1])/k)*a*(1-sm(t,first(T,"feels","clock")-.16,.2)); g>0 and chip(c,300,y+2,"home first!" if i==0 else "home at last",50,L[i][2],min(1,g),BG,"l")
        g=a*win(t,T["feels"],ck); y=560
        if g>0: arrow(c,330,y-6,480,y-6,TEAL,g,14,34); text(c,"+",300,y+12,70,TEAL,g,900); arrow(c,790,y-6,640,y-6,RED,g,14,34); text(c,"−",820,y+12,70,RED,g,900); text(c,"= 0 ?",935,y+14,64,FG,g*e(t,T["feels"]+.9),900)
        g=a*win(t,T["slow"],nv); chip(c,560,560-86,"way back: only half as fast",46,RED,g)
    lights(c,560,58,t,T)
    a=e(t,nv-.1,.3)
    if a>0:
        rr(c,0,110,1120,420,30,"#1B3566",a); streaks(c,4,1116,116,524,t,1150,a,34); house(c,86,500,1.15,a); town(c,1020,500,1.1,a); X=640+7*math.sin(t*21)+10*math.sin(t*1.3); fly(c,X,300+5*math.sin(t*27),2.5,True,BLUE,a); [line(c,X+165+j*10,280+j*26,X+230+18*math.sin(t*30+j)+j*10,280+j*26,FG,.6*a,7) for j in range(3)]
        text(c,"wind as fast as the plane",560,76,60,FG,a,900); big(c,"speed: 0",560,650,120,RED,t,nv+.9,a)

# ---------- 5 球和圈 ----------
def ramp(c,P0,P1,L,n,a=1,run=130):
    """斜的坡道，n 条道；L 是相邻两条道的错位"""
    if a<=0: return
    f=lambda x,y,k:(x+L[0]*k,y+L[1]*k); b=n-.5; A,B,C_=P0,P1,(P1[0]+run,P1[1]); top=[f(*A,-.5),f(*B,-.5),f(*C_,-.5),f(*C_,b),f(*B,b),f(*A,b)]; lo=max(B[1]+64,0)
    poly(c,(f(*A,-.5),f(*B,-.5),f(*C_,-.5),(C_[0]-L[0]*.5,lo),(A[0]-L[0]*.5,lo)),"#16234A",a); poly(c,top,"#2C4079",a); path(c,[f(*A,-.5),f(*B,-.5),f(*C_,-.5)],"#8FA6DA",a,6); path(c,[f(*A,b),f(*B,b),f(*C_,b)],"#5870AD",a,4); line(c,*f(*A,-.5),*f(*A,b),"#8FA6DA",a,6)
    for k in range(1,n): path(c,[f(*A,k-.5),f(*B,k-.5),f(*C_,k-.5)],"#8FA6DA",.4*a,3,(12,12))
    for i in range(n*4):   # 终点方格线
        for j in(0,1): X,Y=f(*B,-.5+i/4); poly(c,((X+j*13,Y),(X+13+j*13,Y),(X+13+j*13+L[0]/4,Y+L[1]/4),(X+j*13+L[0]/4,Y+L[1]/4)),FG if (i+j)%2 else "#0B1220",a)
def down(P0,P1,L,k,r,u,run=70):
    """坡道上的位置：u 是时间，1=到终点；返回球心和转角（度）"""
    dx,dy=P1[0]-P0[0],P1[1]-P0[1]; D_=math.hypot(dx,dy); v=2*D_
    if u<1: s=D_*max(0,u)**2; x,y=P0[0]+dx*s/D_+r*dy/D_,P0[1]+dy*s/D_-r*dx/D_
    else: d=run*(1-math.exp(-v*(u-1)/run)); s=D_+d; x,y=P1[0]+d+r*dy/D_*max(0,1-d/20),P1[1]-r
    return x+L[0]*k,y+L[1]*k,math.degrees(s/r)
@ev
def st_roll(c,t,T):
    go,r,w=T["go"],T["ans"],T["w"]; o1=first(T,"out","spin","strange","size","marble"); a=1-sm(t,o1-.16,.2); P0,P1,L=(96,262),(890,540),(74,-58)
    if a>0:
        ramp(c,P0,P1,L,2,a); u=(t-go)/w
        for k,r_,nm,i,t0,z in((1,46,"B",1,T["ball"],1),(0,46,"A",0,T["ring"],R5["ring"])):
            x,y,q=down(P0,P1,L,k,r_,u/z); g=a*min(1,pop_(t,t0)); hop=0 if t>go else 14*abs(math.sin((t-T["opt"][i])*9))*pul(t,T["opt"][i],3.5); (ball if i else ring)(c,x,y-hop,r_*max(.05,min(1.06,pop_(t,t0)) if t<go-1 else 1),LC[i],q,nm,g)
        g=a*win(t,T["same"],T["cd"]-.2); text(c,"same weight, same size",700,150,56,FG,g,900); places(c,170,660,[(go+w+.05,"1st","ball",LC[1]),(go+w*R5["ring"]+.05,"2nd","ring",LC[0])],t,380,a)
    lights(c,640,66,t,T)
    st=first(T,"strange","size","marble"); a=win(t,first(T,"out","spin") if first(T,"out","spin")<st else INF,st)
    if a>0:
        t0=first(T,"out","spin"); q=(t-t0)*70; R_=138
        for X,i in((285,0),(835,1)):
            g=a*e(t,t0+i*.15); (ring if i==0 else ball)(c,X,190,R_,LC[i],q,"",g); f=e(t,t0+.35,.5)
            pts=[(R_*.88*math.cos(j*math.pi/12),R_*.88*math.sin(j*math.pi/12)) for j in range(24)] if i==0 else [(R_*.9*math.sqrt((j+.5)/24)*math.cos(j*2.4),R_*.9*math.sqrt((j+.5)/24)*math.sin(j*2.4)) for j in range(24)]
            c.save(); c.translate(X,190); c.rotate(q); [c.drawCircle(x,y,10*f,P(FG,g)) for x,y in pts]; [c.drawCircle(x,y,10*f,P(BG,g,3)) for x,y in pts]; c.restore(); text(c,("weight outside","weight everywhere")[i],X,396,56,FG,g,900)
            v=a*e(t,T["spin"]+i*.2); W_=490; s_=(.5,2/7)[i]*e(t,T["spin"]+.2+i*.2,.8); x=X-W_/2; rr(c,x,480,W_,92,18,TEAL,v); c.save(); c.clipRect(skia.Rect.MakeXYWH(x,480,W_*s_,92)); rr(c,x,480,W_,92,18,"#B58CFF",v); c.restore(); z=e(t,T["spin"]+.7+i*.2); text(c,f"{(.5,2/7)[i]:.0%}",x+W_*(.5,2/7)[i]/2,544,54,BG,v*z,900); text(c,f"{1-(.5,2/7)[i]:.0%}",x+W_*(1+(.5,2/7)[i])/2,544,54,BG,v*z,900)
        v=a*e(t,T["spin"]); 
        for x,s_,col,g in((60,"energy for spinning","#B58CFF",v),(640,"for moving forward",TEAL,a*e(t,T["fwd"] if T["fwd"]<1e8 else T["spin"]+.6))): c.drawCircle(x,652,19,P(col,g)); text(c,s_,x+34,668,48,FG,g,800,"l")
    a=e(t,st-.1,.3)
    if a>0:
        P0,P1,L=(84,360),(820,600),(64,-50); ramp(c,P0,P1,L,4,a,110); m0=T["marble"]; d=max(1.6,min(2.5,T["both"]-m0-.15)); u=(t-m0-.05)/d if t>m0 else 0
        for k,r_,f,col,nm in((3,56,1,YEL,"big ring"),(2,50,0,RED,"bowling ball"),(1,30,1,YEL,"small ring"),(0,17,0,RED,"marble")):
            x,y,q=down(P0,P1,L,k,r_,u/(R5["ring"] if f else 1),40+k*8); g=a*min(1,pop_(t,st+.1+(3-k)*.12)); hot=(not f)*(.5+.5*math.sin(t*9))*win(t,T["both"],INF); hot>0 and c.drawCircle(x,y,r_+13,P(TEAL,g*hot,7)); (ring if f else ball)(c,x,y,r_,col,q,"",g)
            if k==2 and u<.02: c.save(); c.translate(x,y); [c.drawCircle(dx,dy,5,P(BG,g)) for dx,dy in((-8,-14),(8,-14),(0,2))]; c.restore()
        g=a*win(t,st+.2,m0); text(c,"marble, 5 grams",250,590,54,FG,g,900); arrow(c,150,535,98,384,FG,g,6,18); g=a*win(t,st+.45,m0); text(c,"bowling ball, 6 kilos",720,150,54,FG,g,900); arrow(c,440,140,284,214,FG,g,6,18)
        big(c,"same time!",800,250,96,TEAL,t,m0+d+.05,a*(1-sm(t,T["both"]-.1,.2))); big(c,"balls beat rings, always",590,110,84,TEAL,t,T["both"]+.05,a)

# ---------- 6 碗 ----------
RC,CX_,YB6=150,516,560; DV=(58,-45); R6=32
def cyc(f): return CX_+RC*(f+math.sin(f)),YB6-RC*(1-math.cos(f))
def bowl(c,col,a=1,n=2,r=R6,hot=0):
    """半管：里面是等时曲线（倒过来的摆线）"""
    F=np.linspace(-math.pi,math.pi,90); E_=[(cyc(f)[0]+r*math.sin(f/2),cyc(f)[1]+r*math.cos(f/2)) for f in F]; dx,dy=DV[0]*(n-.45),DV[1]*(n-.45); fx,fy=-DV[0]*.55,-DV[1]*.55
    q=skia.Path(); q.moveTo(E_[0][0]+fx,E_[0][1]+fy); [q.lineTo(x+fx,y+fy) for x,y in E_[1:]]; [q.lineTo(x+dx,y+dy) for x,y in E_[::-1]]; q.close(); c.drawPath(q,P(col,(.26+.2*hot)*a)); path(c,[(x+dx,y+dy) for x,y in E_],col,.55*a,4); path(c,[(x+fx,y+fy) for x,y in E_],col,a,8+7*hot)
    for z in(0,-1): line(c,E_[z][0]+fx,E_[z][1]+fy,E_[z][0]+dx,E_[z][1]+dy,col,a,5)
def swing(s0,tau):
    """s0：到底部的路程比例（1=碗边），tau：时间，1=到底部。返回 f 和转角"""
    s=s0*math.cos(math.pi/2*tau); return -2*math.asin(max(-1,min(1,s))),math.degrees(4*RC*(s0-s)/R6)
def slot(f,k): x,y=cyc(f); return x+DV[0]*k,y+DV[1]*k
@ev
def st_bowl(c,t,T):
    go,r,w=T["go"],T["ans"],T["w"]; hu=T["huy"]; a=1-sm(t,hu-.16,.2); S0=(.99,.33); any_=T["any"]; on=T["only"]; o1=T["one1"]
    if a>0:
        n=2 if t<any_ else 6; g=e(t,T["bowl"]-.3,.4) if T["bowl"]<1e8 else 1; bowl(c,"#8FA6DA",a*g,2,R6,.0+(.5+.5*math.sin(t*6))*win(t,on,o1)); bx,by=slot(0,0); X=CX_+DV[0]*1.75; Y=YB6+R6+DV[1]*1.5; line(c,X,Y,X,Y-150,FG,a*g,6); [rr(c,X+k%4*17,Y-150+k//4*15,17.5,15.5,0,FG if (k+k//4)%2 else "#0B1220",a*g) for k in range(12)]
        for i in range(8): z=-.5+i*.25; poly(c,((CX_-7+DV[0]*z,YB6+R6+DV[1]*z),(CX_+7+DV[0]*z,YB6+R6+DV[1]*z),(CX_+7+DV[0]*(z+.25),YB6+R6+DV[1]*(z+.25)),(CX_-7+DV[0]*(z+.25),YB6+R6+DV[1]*(z+.25))),FG if i%2 else "#0B1220",a*g)
        fr=first(T,"far","steep","any")
        if t<any_ and t<on:
            hold=max(.95,min(3.2,fr-r-.1))
            if t<fr: tau=(t-go)/w if t<r else 1 if t<r+hold else 1+(t-r-hold)/w
            elif t<T["steep"]: tau=0
            else: tau=min(1,max(0,(t-T["steep"]-1.0)/max(1.2,min(T["cancel"],any_)-T["steep"]-.8)))*1.0
            for i,(s0,k,nm,t0) in enumerate(((S0[0],1,"A",T["rim"]),(S0[1],0,"B",T["low"]))):
                f,q=swing(s0,max(0,tau)); x,y=slot(f,k); v=a*min(1,pop_(t,t0)); hop=0 if t>go else 12*abs(math.sin((t-T["opt"][i])*9))*pul(t,T["opt"][i],3.5)
                if fr<=t:   # 路程和速度都正好是 3 倍
                    f0,_=swing(s0,0); path(c,[(slot(z,k)[0]+R6*math.sin(z/2),slot(z,k)[1]+R6*math.cos(z/2)) for z in np.linspace(f0,0,40)],LC[i],a*.85*e(t,fr+.1+i*.3),11)
                    if tau>.03: V=170*s0*math.sin(math.pi/2*tau); h=f/2; arrow(c,x+math.cos(h)*R6,y-math.sin(h)*R6,x+math.cos(h)*(R6+V+8),y-math.sin(h)*(R6+V+8),FG,a*(1-sm(t,T["cancel"]+.3,.3)),8,18)
                ball(c,x,y-hop,R6,LC[i],q,nm,v)
            text(c,"the high one",slot(swing(.99,0)[0],1)[0]+54,slot(swing(.99,0)[0],1)[1]-26,46,YEL,a*win(t,T["rim"],T["cd"]-.2),800,"l"); text(c,"the low one",slot(swing(.33,0)[0],0)[0]-30,slot(swing(.33,0)[0],0)[1]+118,46,RED,a*win(t,T["low"],T["cd"]-.2),800)
            big(c,"TIE!",CX_+30,YB6-232,170,TEAL,t,r+.05,a*(1-sm(t,fr-.16,.2))); big(c,"3 times as far",620,130,80,FG,t,fr+.7,a*(1-sm(t,T["steep"]-.12,.2))); big(c,"3 times as fast",620,130,80,FG,t,T["steep"]+1.4,a*(1-sm(t,min(T["cancel"],any_)-.12,.2))); big(c,"same time",620,130,96,TEAL,t,T["cancel"]+.3,a*(1-sm(t,any_-.12,.2)))
        elif t<on+.4:
            v=a*(1-sm(t,on-.05,.22)); t1=min(on,T["end"])-.55; t0=max(any_+.35,t1-2.5); tau=max(0,(t-t0)/(t1-t0)); tau=tau if tau<1 else 1 if t<t1+.6 else 1
            for i in range(6): f,q=swing((.99,.82,.65,.48,.32,.16)[i],tau); x,y=slot(f,1.25-i*.3); ball(c,x,y,R6*.92,(YEL,RED,BLUE,GRN,"#B58CFF",FG)[i],q,"",v*min(1,pop_(t,any_-.05+i*.05)))
            big(c,"all at once!",620,130,96,TEAL,t,t1,v)
        text(c,"one special shape",CX_+30,150,76,YEL,a*win(t,on+.35,T["seen"]),900); text(c,"seen it before?",CX_+30,150,76,YEL,a*win(t,T["seen"]+.1,o1),900)
        if t>=o1-.1:
            v=a*e(t,o1); F=np.linspace(-math.pi,R5["cyc"]["th"]-math.pi,80); path(c,cut([(cyc(f)[0]+R6*math.sin(f/2)-DV[0]*.55,cyc(f)[1]+R6*math.cos(f/2)-DV[1]*.55) for f in F],e(t,o1,1.1)),RED,v,16); u=max(0,(t-o1-.5)/1.7)%1.35; m=len(TR["B"]["p"])-1; f_=u if u<1 else 1; p=TR["B"]["p"][int(f_*m)]/K1/R5["cyc"]["r"]*RC; ball(c,CX_-math.pi*RC+p[0]-DV[0]*.55,YB6-2*RC+p[1]-DV[1]*.55,R6,RED,f_*700,"B",v*e(t,o1+.4)); big(c,"the winner of race 1",CX_+40,150,84,RED,t,o1+.05,a)
    lights(c,560,66,t,T)
    a=e(t,hu-.1,.3)
    if a>0:   # 惠更斯：摆线夹板让摆的周期和幅度无关
        X,Y,A=290,96,82; rr(c,20,20,540,640,26,"#4A3420",a); rr(c,38,38,504,604,18,"#1A1410",a); s=.72*math.cos((t-hu)*2.6); th=2*math.asin(abs(s)); d=1 if s>0 else -1
        for q in(-1,1): z=[(X+q*A*(v-math.sin(v)),Y+A*(1-math.cos(v))) for v in np.linspace(0,math.pi*.93,40)]; g=skia.Path(); g.moveTo(X,Y); [g.lineTo(*p) for p in z]; g.lineTo(z[-1][0],Y-12); g.lineTo(X,Y-12); g.close(); c.drawPath(g,P("#B98549",a)); path(c,z,"#F2C66B",a,5)
        W_=[(X+d*A*(v-math.sin(v)),Y+A*(1-math.cos(v))) for v in np.linspace(0,th,24)]; bx,by=X+d*A*(th+math.sin(th)),Y+A*(3+math.cos(th)); path(c,W_+[(bx,by)],FG,a,5); c.save(); c.clipRect(skia.Rect.MakeLTRB(38,38,542,642)); path(c,[(X+A*(v+math.sin(v)),Y+A*(3+math.cos(v))) for v in np.linspace(-2.3,2.3,60)],RED,.5*a,5,(4,14)); c.restore(); c.drawCircle(bx,by,44,P(YEL,a)); c.drawCircle(bx,by,44,P("#8A5F2F",a,6)); c.drawCircle(bx,by,14,P("#8A5F2F",a))
        clockf(c,838,190,142,10+(t-hu)*.35,a); text(c,"Christiaan",838,426,64,YEL,a*e(t,hu+.15),900); text(c,"Huygens, 1659",838,496,64,YEL,a*e(t,hu+.25),900); text(c,"big or small swing:",838,596,48,FG,a*e(t,T["clock"]),800); text(c,"always the same time",838,654,48,TEAL,a*e(t,T["clock"]+.2),900)

# ---------- 7 救生员 ----------
G7=R5["guard"]; K7=10.4; GX,GY=92,664; SH=GY-G7["a"]*K7; SW=(GX+G7["X"]*K7,SH-G7["b"]*K7); SAND="#D8B878"; WAT="#1E63A8"
def beach(c,t,a=1,sh=SH,h=740):
    c.save(); q=skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(0,0,1120,h),30,30)); c.clipPath(q,skia.ClipOp.kIntersect,True); rr(c,0,0,1120,h,0,WAT,a); [path(c,[(x,40+i*52+6*math.sin(x*.03+t*1.6+i*2)) for x in range(-20+(i*211)%700,-20+(i*211)%700+170,12)],"#5FA5E0",.4*a,5) for i in range(int(sh//52))]
    S_=[(x,sh+7*math.sin(x*.017+t*.9)+4*math.sin(x*.041-t*1.3)) for x in range(-10,1140,14)]; poly(c,S_+[(1140,h+10),(-10,h+10)],SAND,a); path(c,S_,FG,.85*a,9); r=np.random.default_rng(7); [c.drawCircle(float(x),float(y),2.4,P("#B89455",a)) for x,y in zip(r.uniform(10,1110,70),r.uniform(sh+34,h-8,70))]; c.restore()
def swimmer(c,x,y,t,a=1):
    for d in(-1,1): w=math.sin(t*9)*8; line(c,x+d*16,y+4,x+d*34,y-30+d*w,"#F1C9A5",a,10)
    c.drawCircle(x,y,21,P("#F1C9A5",a)); c.drawArc(skia.Rect.MakeLTRB(x-21,y-21,x+21,y+21),180,180,True,P("#7A4A3A",a)); [c.drawOval(skia.Rect.MakeLTRB(x-w,y+14-w*.12,x+w,y+14+w*.3),P(FG,.5*a*(1-z),4)) for z in((t*.7)%1,(t*.7+.5)%1) for w in(24+34*z,)]
def guard(n,u):
    """u：真实秒数。返回位置、是否在水里、是否到了"""
    x,T_=G7["paths"][n]; d1=math.hypot(x,G7["a"]); t1=d1/G7["vr"]; d2=math.hypot(G7["X"]-x,G7["b"]); t2=d2/G7["vs"]
    if u<t1: z=max(0,u)/t1; return GX+x*z*K7,GY-G7["a"]*z*K7,False,False
    z=min(1,(u-t1)/t2); z_=min(z,1-2.6/d2); return GX+(x+(G7["X"]-x)*z_)*K7,SH-G7["b"]*z_*K7,True,z>=1
def gway(n): return [(GX,GY),(GX+G7["paths"][n][0]*K7,SH),SW]
def corgi(c,x,y,s,t,a=1,run=1,wet=0):
    """埃尔维斯，威尔士柯基"""
    c.save(); c.translate(x,y); c.scale(s,s); O_,W_="#E39A4B","#FFF6E6"; k=math.sin(t*20)*run
    if not wet:
        for q,d in((-52,1),(-34,-1),(40,-1),(58,1)): line(c,q,-26,q+k*d*17,-3,O_ if d>0 else "#C27F35",a,15); c.drawCircle(q+k*d*17+3,-4,8,P(W_,a))
    rr(c,-78,-72,156,54,27,O_,a); rr(c,-46,-36,110,20,10,W_,a); c.drawCircle(-82,-58,13,P(O_,a)); line(c,-84,-60,-98,-72+7*math.sin(t*17),O_,a,12)
    poly(c,((62,-112),(60,-154),(88,-122)),O_,a); poly(c,((92,-122),(116,-152),(116,-108)),O_,a); c.drawCircle(88,-94,33,P(O_,a)); c.drawOval(skia.Rect.MakeLTRB(94,-100,134,-74),P(W_,a)); rr(c,66,-74,36,26,12,W_,a); c.drawCircle(131,-92,7,P(BG,a)); c.drawCircle(98,-102,5.5,P(BG,a)); path(c,[(112,-77),(120,-73),(126,-78)],BG,a,4); poly(c,((112,-75),(124,-75),(118,-56)),"#FF8A8A",a*(run>0)); rr(c,64,-62,34,11,5,RED,a); c.drawCircle(84,-49,7,P(YEL,a)); c.restore()
    if wet: [c.drawOval(skia.Rect.MakeLTRB(x-(70+z*40)*s,y-(34+z*6)*s,x+(90+z*40)*s,y-(10-z*14)*s),P(FG,.6*a*(1-z),4)) for z in((t*.9)%1,(t*.9+.5)%1)]; rr(c,x-90*s,y-26*s,190*s,34*s,10*s,WAT,.75*a)
@ev
def st_guard(c,t,T):
    go,r,w=T["go"],T["ans"],T["w"]; k=G7["paths"]["C"][1]/w; late=first(T,"light","dog","prof"); a=1-sm(t,late-.16,.2)
    if a>0:
        beach(c,t,a); ex=first(T,"swim","run","bend")
        for i,n in enumerate("ABC"):
            p=gway(n); g=a*e(t,T["opt"][i]-.1,.3); hot=(n=="C")*e(t,T["bend"]) if t>=ex else 0; path(c,[p[0],p[2]] if n=="A" else p,LC[i],g*(.9 if t<ex or n=="C" else .35),6+9*hot,None if hot>.5 else (15,13))
        s=(t-go)*k
        for i,n in enumerate("ABC"):
            x,y,wet,fin=guard(n,s if t>=go else 0); v=a*min(1,pop_(t,T["three"]+i*.14)); off=((-40,24),(40,24),(0,-34))[i] if t<go+.3 else ((-40,40),(34,58),(0,0))[i] if fin else (0,0); z=1-sm(t,go,.3) if t<go+.3 else 1; hop=0 if t>go else 12*abs(math.sin((t-T["opt"][i])*9))*pul(t,T["opt"][i],3.5); x+=off[0]*z; y+=off[1]*z-hop
            if wet and not fin: [c.drawCircle(x-14*j-6,y+9*j+(6 if j%2 else -6),9-2*j,P(FG,.5*v)) for j in(1,2,3)]
            c.drawCircle(x,y,33,P(BG,.5*v)); ball(c,x,y,30,LC[i],0,n,v)
        x,y=SW; swimmer(c,x+18,y-14,t,a*e(t,T["help"],.3)); g=a*win(t,T["help"]+.1,T["three"]); chip(c,x-120,y+20,"HELP!",50,FG,g,RED)
        g=a*win(t,T["twice"],min(T["cd"]-.3,max(T["opt"][0]-.1,T["twice"]+2.2))); chip(c,560,SH+82,"running: fast",50,YEL,g); chip(c,480,SH-120,"swimming: half as fast",50,FG,g*e(t,T["twice"]+.9))
        places_=[("1st",n,tt,LC[i]) for n,tt,i in(("C",G7["paths"]["C"][1],2),("B",G7["paths"]["B"][1],1),("A",G7["paths"]["A"][1],0))]
        for j,(q,n,tt,col) in enumerate(places_): g=pop_(t,go+tt/k+.05)*a*(1-sm(t,ex-.16,.2)); g>0 and chip(c,820,SH+112+j*0+j*62,f"{('1st','2nd','3rd')[j]}  {n}  {tt:.0f} s",46,col,min(1,g),BG,"l")
        for n,i,t0,z,l,X,Y in(("A",0,T["swim"],1,"70 m of swimming",330,150),("B",1,T["run"],0,"92 m of running",800,SH+190)):
            g=a*win(t,t0,min(T["bend"],late)); p=gway(n); p=[p[0],(p[0][0]+(p[2][0]-p[0][0])*.345,SH),p[2]] if n=="A" else p; g>0 and (path(c,p[z:z+2],LC[i],g,17),chip(c,X,Y,l,54,LC[i],g))
        g=a*e(t,T["bend"]+.5); z=(t*1.1)%1; x=GX+G7["paths"]["C"][0]*K7; c.drawCircle(x,SH,24+44*z,P(FG,g*(1-z),8)); c.drawCircle(x,SH,20,P(FG,g,8)); chip(c,x-250,SH+110,"the bend",56,LC[2],g)
    lights(c,420,60,t,T)
    a=win(t,T["light"],first(T,"dog","prof"))
    if a>0:   # 光从空气进水：折射角按真实的折射率 1.33
        Y=330; rr(c,0,Y,1120,410,0,WAT,.85*a); path(c,[(x,Y+5*math.sin(x*.02+t*2)) for x in range(0,1121,14)],"#9CC4F5",a,7); th=math.radians(56); t2=math.asin(math.sin(th)/1.33); X0,Y0=560-(Y-70)*math.tan(th),70; L1,L2=(Y-Y0)/math.cos(th),360/math.cos(t2); t0=T["water"] if T["water"]<1e8 else T["light"]+.5; u=min(1,max(0,(t-T["light"]-.35)/max(.6,t0-T["light"]-.2))); v=e(t,t0+.25,.9)
        p1=(X0+(560-X0)*u,Y0+(Y-Y0)*u); [path(c,[(X0,Y0),p1],"#FFE27A",a*q,s_) for q,s_ in((.18,44),(.35,24),(1,9))]
        if v>0: p2=(560+360*math.tan(t2)*v,Y+360*v); [path(c,[(560,Y),p2],"#FFE27A",a*q,s_) for q,s_ in((.18,44),(.35,24),(1,9))]; path(c,[(560,Y),(560+360*math.tan(th),Y+360)],FG,.55*a*v,5,(8,16)); z=(t*1.1)%1; c.drawCircle(560,Y,22+40*z,P(FG,a*(1-z),7))
        c.save(); c.translate(X0,Y0); c.rotate(math.degrees(math.atan2(Y-Y0,560-X0))); rr(c,-120,-24,100,48,12,"#5A70A8",a); poly(c,((-26,-24),(10,-40),(10,40),(-26,24)),"#8FA6DA",a); c.restore(); text(c,"air",1000,Y-60,64,FG,a,900); text(c,"water",250,Y+190,64,FG,a,900); chip(c,770,120,"light takes the fastest way",46,"#FFE27A",a*e(t,t0+1.2))
    a=win(t,T["dog"],T["prof"] if T["prof"]<1e8 else INF)
    if a>0: beach(c,t,a,470); g=eo((t-T["dog"])/.7); corgi(c,560-700*(1-g),610,2.6,t,a,1 if g<1 else .0+.25); big(c,"Elvis",560,150,150,YEL,t,T["dog"]+.6,a)
    a=e(t,T["prof"]-.1,.3)
    if a>0:   # 真实比例：他跑 6.4 m/s，游 0.91 m/s，所以几乎跑到球的正对面才下水
        sh=500; beach(c,t,a,sh); x0,bx,by=190,960,190; dd=(sh-by)*.144; ex=bx-dd; tp=T["prof"]+.7; fl=min(1,max(0,(t-tp)/.9)); th_=T["throws"] if T["throws"]<1e8 else tp+1.4; te=max(th_+1.0,min(T["almost"]+.9,T["end"]-.5)); u=min(1,max(0,(t-tp-1.0)/max(1.2,te-tp-1.0))); ru=.66
        walker(c,96,sh+178,1.55,2,"#B58CFF",a,0); hat(c,96,sh+178-228,1.35,a); path(c,[(x0,sh+30),(ex,sh+8),(bx,by)],TEAL,a*e(t,T["almost"] if T["almost"]<1e8 else th_),8,(14,12))
        X=x0+(ex-x0)*min(1,u/ru) if u<ru else ex+(bx-ex-26)*(u-ru)/(1-ru); Y=sh+66 if u<ru else sh+30+(by+40-sh-30)*(u-ru)/(1-ru); corgi(c,X-20,Y,.92 if u<ru else .8,t,a,1 if 0<u<1 else 0,u>=ru+.02)
        px,py=(130+(bx-130)*fl,sh-40+(by-sh+40)*fl-190*math.sin(math.pi*fl)); ball(c,px,py+(4*math.sin(t*3) if fl>=1 else 0),19,"#D7F25A",t*300 if fl<1 else 0,"",a); 0<(t-tp-.9)<.6 and [c.drawCircle(bx,by,20+90*(t-tp-.9)*j,P(FG,a*(1-(t-tp-.9)/.6),6)) for j in(1,2)]
        chip(c,300,120,"35 throws",58,FG,a*e(t,th_)); chip(c,640,sh+205,"almost perfect!",80,TEAL,a*e(t,T["almost"]+.15,.25))

# ---------- 8 登机 ----------
B8=R5["board"]; PX,PW=196,74; SY=(-112,-76,-40,40,76,112)
B0_,B1_=max(((b-a,a,b) for a,b in B8["order"]["stow"] if 32<a<140))[1:]   # 一次特别慢的放行李：全部的人都得等
def fuse(c,yc,a=1):
    q=skia.Path(); q.moveTo(170,yc-138); q.lineTo(1050,yc-138); q.cubicTo(1110,yc-138,1128,yc-70,1128,yc); q.cubicTo(1128,yc+70,1110,yc+138,1050,yc+138); q.lineTo(170,yc+138); q.cubicTo(60,yc+130,6,yc+60,6,yc); q.cubicTo(6,yc-60,60,yc-130,170,yc-138); q.close(); c.drawPath(q,P("#22335E",a)); c.drawPath(q,P("#8FA6DA",a,6)); rr(c,120,yc-20,930,40,8,"#16234A",a)
    for d in(-1,1): poly(c,((44,yc+d*20),(74,yc+d*66),(90,yc+d*58),(64,yc+d*16)),"#9CC4F5",.6*a)
def people(c,yc,key,m,col,a=1,mode=0,lim=99):
    """m：模拟里的秒数。mode 1：把堵着的人标红，把正在放行李的人标黄"""
    d=B8[key]; busy=0; X=lambda k:PX+k*PW; stuck=0
    for (row,s) in d["seat"]: rr(c,X(row)-19,yc+SY[s]-15,38,30,8,"#33456F",a)
    n_in=sum(v[0]<=m for v in d["ev"])
    for i,((row,s),v,(b0,b1)) in enumerate(zip(d["seat"],d["ev"],d["stow"])):
        if v[0]>m:
            j=i-n_in
            if j<3: c.drawCircle(X(-1)-6-j*34,yc,13,P("#C9D3EE",a*(1-.25*j)))
            continue
        if m>=b1: rr(c,X(row)-19,yc+SY[s]-15,38,30,8,"#7F95CC" if mode else col,a); c.drawCircle(X(row),yc+SY[s],10,P(BG,.45*a)); continue
        k=max(j for j,z in enumerate(v) if z<=m); u=min(1,(m-v[k])/1.2); x=X(k-1)+PW*u if k else X(-1)-6+(PW+6)*u
        if m>=b0: busy+=1; q=math.sin((m-b0)*5)*3; c.drawCircle(x,yc,14,P(YEL if mode else FG,a)); rr(c,x-15,yc-46+q-(0 if s<3 else 0),30,24,5,"#FFA94D",a); mode and c.drawCircle(x,yc,21,P(YEL,.8*a,5))
        else: w_=mode and k<len(v)-1 and m-v[k]>1.5; stuck+=bool(w_); c.drawCircle(x,yc,13,P(RED if w_ else "#C9D3EE",a))
    return busy,stuck
@ev
def st_board(c,t,T):
    go,r,w=T["go"],T["ans"],T["w"]; k=B8["rand"]["end"]/w; o1=first(T,"same","bag","spread","phys","six"); a=1-sm(t,o1-.16,.2); mm=lambda s:f"{int(s//60)}:{int(s%60):02d}"
    if a>0:
        for i,(yc,key,nm) in enumerate(((184,"order","perfect order"),(530,"rand","random"))):
            g=a*e(t,T["two"]-.2+i*.15); d=B8[key]; m=(t-go)*k if t>=go else -1; hot=pul(t,T["opt"][i],2.5); fuse(c,yc,g)
            if t<go:
                t0=T["perfect" if i==0 else "random"]; n=min(72,max(0,(t-t0-.1)*30)); people(c,yc,key,-1,LC[i],g); v=g*win(t,t0,T["cd"]-.2)
                for j,(row,s) in enumerate(d["seat"]):   # 演示入座的先后
                    if j<n: rr(c,PX+row*PW-19,yc+SY[s]-15,38,30,8,LC[i],v)
            else: people(c,yc,key,min(m,d["end"]+1),LC[i],g)
            text(c,f"{'AB'[i]}: {nm}",40,yc-152,48,LC[i],g,900,"l"); hot>.03 and rr(c,0,yc-144,1134,288,120,LC[i],hot*g,8)
            t>=go-.1 and text(c,mm(min(max(0,m),d["end"])),1090,yc-152,56,FG if m<d["end"] else LC[i],g,900,"r"); g2=pop_(t,go+d["end"]/k); g2>0 and chip(c,580,yc+18,"everybody sits!",60,TEAL if i else LC[0],min(1,g2)*a)
    lights(c,620,705,t,T)
    a=win(t,first(T,"same","bag"),first(T,"spread","phys","six"))
    if a>0:
        t0=first(T,"same","bag"); bg=T["bag"] if T["bag"]<1e8 else t0; en_=first(T,"spread","phys","six"); m=B0_-4.2*(bg+.5-t) if t<bg+.5 else B0_+(B1_-B0_-.2)*min(1,(t-bg-.5)/max(1,en_-bg-.7)); c.save(); c.clipRect(skia.Rect.MakeLTRB(-27,120,1140,680)); z=1.42; c.translate(1120-1134*z,385-184*z); c.scale(z,z); fuse(c,184,a); people(c,184,"order",m,LC[0],a,1); c.restore(); text(c,"everybody wants to go to the back",560,100,60,FG,a*win(t,t0+.1,T["bag"]),900); g=a*e(t,T["bag"]); text(c,"one packs,",290,100,66,YEL,g,900); text(c,"everybody waits",760,100,66,RED,g*e(t,T["bag"]+1.0),900)
    a=win(t,T["spread"],first(T,"phys","six"))
    if a>0: oc=T["once"] if T["once"]<1e8 else T["spread"]+1.5; m=133+(t-oc-.6)*3; fuse(c,375,a); n,_=people(c,375,"rand",m,LC[1],a,1); text(c,"spread out all over the plane",560,120,62,FG,a*win(t,T["spread"]+.1,T["once"]),900); g=a*e(t,T["once"]); text(c,"packing at the same time:",470,120,58,YEL,g,900); text(c,str(n),930,132,110,YEL,g,900)
    a=e(t,first(T,"phys","six")-.1,.3)
    if a>0:
        text(c,"The test: 72 real people",560,66,60,FG,a,900); fs=T["faster"]
        for i,(s,v,col,t0) in enumerate((("perfect order",371,LC[0],T["six"]),("random",284,LC[1],T["less"]),("window first",253,TEAL,T["wnd"]))):
            y=110+i*104; g=a*(e(t,T["phys"]+.2+i*.15) if i<2 else e(t,fs)); u=e(t,t0+(0 if i<2 else .2),1.0); rr(c,30,y,1060,84,18,"#22335E",g); rr(c,30,y,max(36,1060*v/400*u),84,18,col,g*(u>0)); text(c,s if i<2 or t>=T["wnd"] else "?",52,y+58,46,BG if u>.4 else FG,g,900,"l"); text(c,mm(v*u),30+1060*v/400*u-20,y+61,58,BG,g*e(t,t0+.45),900,"r")
        g=a*e(t,T["phys"]+.3); c.save(); c.translate(90,470); c.scale(.84,.84); fuse(c,140,g); S_=((0,5,T["wnd"],TEAL),(1,4,T["mid"],YEL),(2,3,T["aisle"],RED))
        for row in range(12):
            for p,q,t0,col in S_:
                for s in(p,q): X=PX+row*PW; rr(c,X-19,140+SY[s]-15,38,30,8,"#33456F",g); v=pop_(t,t0+((row*7+s*5)%12)*.05); v>0 and rr(c,X-19*v,140+SY[s]-15*v,38*v,30*v,8,col,g)
        c.restore()
