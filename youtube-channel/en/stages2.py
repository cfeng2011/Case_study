"""第二期（8 个赌局）的题目画面，约定同 stages.py：st_xxx(c,t,T) 画在 1120×740 的方框里。T 里没有的时刻当作“永不发生”。
计数器和比例都来自 q02/runs.json（verify.py 的真实模拟）。"""
import functools
from stages import *
RUN=json.load(open(os.path.dirname(os.path.abspath(__file__))+"/q02/runs.json")); GRN,SLATE,CELL="#57C785","#8FA6DA","#33456F"
class Ev(dict): __missing__=lambda s,k:INF
def ev(f): return functools.wraps(f)(lambda c,t,T:f(c,t,Ev(T)))
def win(t,a,b=INF,d=.3): return e(t,a-.1,d)*(1-sm(t,b-.16,.2))      # 前后两段交叉淡化，中间不留空
def tally(c,t,t0,dur,R,l1,l2,unit,a=1,c1=TEAL,c2=YEL):
    """真实模拟的累计比例：计数器加两条横杠"""
    n=max(1,int(len(R["p"])*min(1,max(0,t-t0)/dur))); p=R["p"][n-1]; text(c,f"{R['n'][n-1]:,} {unit}",560,120,76,FG,a,900)
    for i,(l,v,col) in enumerate(((l1,p,c1),(l2,1-p,c2))): y=240+i*220; text(c,l,60,y,56,FG,a,800,"l"); rr(c,60,y+28,1000,96,20,"#22335E",a); rr(c,60,y+28,max(40,1000*v),96,20,col,a); text(c,f"{v*100:.1f}%",60+1000*v-24,y+96,60,BG,a,900,"r")
def coin(c,x,y,r,s,a=1,k=1):
    c.save(); c.translate(x,y); c.scale(1,max(.07,abs(k))); c.drawCircle(0,0,r,P(YEL if s=="H" else SLATE,a)); c.drawCircle(0,0,r*.83,P(BG,.3*a,max(1.5,r*.08))); text(c,s,0,r*.43,r*1.2,BG,a,900); c.restore()
def toss(c,x,y,r,s,u,a=1,h=70,n=5):
    """u 0→1：抛起、翻转，最后露出 s"""
    if u<=0: return
    k=math.cos(n*math.pi*(1-min(1,u))); coin(c,x,y-4*h*u*(1-u) if u<1 else y,r,s if k>0 else "HT"[s=="H"],a*min(1,u*6),k)
def brace(c,x1,x2,y,col,a=1,s=7,d=18):
    """水平括号；d>0 开口朝下"""
    if a>0: line(c,x1,y,x2,y,col,a,s); line(c,x1,y,x1,y+d,col,a,s); line(c,x2,y,x2,y+d,col,a,s)
def bubble(c,x,y,w,h,s,a,tail,sz=46,col=FG):
    if a<=0: return
    rr(c,x,y,w,h,30,col,a); poly(c,((tail-20,y+h-3),(tail+22,y+h-3),(tail,y+h+38)),col,a); text(c,s,x+w/2,y+h/2+sz*.35,sz,BG,a,800)
# ---------- 1 三张卡 ----------
def face(c,x,y,w,h,col,a=1,k=1):
    w=max(5,w*abs(k)); rr(c,x-w/2,y-h/2,w,h,min(24,w/2),col,a); rr(c,x-w*.42,y-h*.44,w*.84,h*.88,min(16,w/3),"#FFFFFF",.3*a,4)
def bag(c,x,y,a,dy=0):
    p=skia.Path(); p.moveTo(-70,-150); p.cubicTo(-250,-20,-210,170,-120,175); p.lineTo(120,175); p.cubicTo(210,170,250,-20,70,-150); p.close(); c.save(); c.translate(x,y); c.drawPath(p,P("#9A6B3A",a)); rr(c,-92,-196,184,58,22,"#B98549",a); rr(c,-80,-152,160,16,8,"#6E4820",a); text(c,"?",0,70,150,"#6E4820",a,900); c.restore()
@ev
def st_cards(c,t,T):
    a=1-sm(t,T["feel"]-.16,.2); CC=((RED,RED),(BLUE,BLUE),(RED,BLUE))
    if a>0:
        m=sm(t,T["pull"]-.3,.55); b=a*win(t,T["pull"]-.55,T["see"]-.05); o=sm(t,T["table"]-.1,.5)
        for i in range(3):
            v=a*e(t,T["q"]+.1+i*.13)*(1-sm(t,T["pull"]+.05,.2)); on=T[("rr","bb","rb")[i]]
            if v<=0: continue
            x=190+i*370; k=math.cos((t-on)*2.4) if t>on else 1; col=CELL if t<on else CC[i][0 if k>0 else 1]; face(c,x+(560-x)*m,300+110*m,230*(1-.7*m),320*(1-.7*m),col,v,k); text(c,("red / red","blue / blue","red / blue")[i],x,545,50,FG,v*e(t,on)*(1-m),800)
        bag(c,560+13*math.sin(t*24)*win(t,T["pull"]+.25,T["table"],.15),430,b)
        if o>0:
            x=560+(300-560)*o; y=330-150*math.sin(math.pi*min(1,o)); face(c,x,y+20,290*(.4+.6*o),400*(.4+.6*o),RED,a*min(1,o*3)); text(c,"you see red",300,620,52,FG,a*e(t,T["see"]),800)
        g=a*e(t,T["see"]+.5); q=e(t,T["ans"],.25)
        if g>0 and q<1: rr(c,675,150,290,400,24,SLATE,g*(1-q)*(.75+.25*math.sin(t*5)),7); text(c,"?",820,425,220,SLATE,g*(1-q),900)
        if g>0: text(c,"the other side",820,620,52,FG,g,800)
        text(c,"I bet $10: it's red, too",560,712,60,YEL,a*win(t,T["bet"],T["ans"]+.2),900)
        for i in range(3): z=e(t,T["ans"]+.12+i*.16,.3); face(c,655+i*165,350,140*z,200*z,(RED,RED,BLUE)[i],a*z)
        text(c,"red 2 out of 3 times",560,712,60,TEAL,a*e(t,T["ans"]+.7),900)
    a=win(t,T["feel"],T["sides"])
    if a>0:
        for i,(x,(p,q)) in enumerate(((285,(RED,RED)),(835,(RED,BLUE)))): v=a*e(t,T["feel"]-.08+i*.2); face(c,x-88,270,160,230,p,v); face(c,x+88,270,160,230,q,v); text(c,("the all-red card","the mixed card")[i],x,455,50,FG,v,800)
        text(c,"half / half?",560,630,104,YEL,a*e(t,T["feel"]+.6),900); strike(c,285,835,594,t,T["dont"],RED,16)
    a=win(t,T["sides"],T["mil"])
    if a>0:
        for i,x in enumerate((230,560,890)):
            m=1-sm(t,T["two3"]-.35,.4); face(c,x,195+155*m,175+75*m,225+95*m,RED,a*e(t,T["sides"]+i*.12)); text(c,str(i+1),x,240+170*m,130+55*m,BG,a*e(t,T["three"]+i*.18),900); g=sm(t,T["two3"]+.1+i*.22,.35); arrow(c,x,322,x,372,FG,a*g,8,18); face(c,x,500,175,225,CC[2 if i==2 else 0][1] if g>.5 else RED,a*(g>0),1 if g>=1 else math.cos(math.pi*(1-g)))
            if i<2: rr(c,x-102,373,204,254,34,TEAL,a*e(t,T["so"]),9)
        k=a*e(t,T["two3"]); brace(c,143,647,62,DIM,k); text(c,"the all-red card",395,40,44,FG,k,800); text(c,"the mixed card",890,40,44,FG,k,800); text(c,"the other side: red, red, blue",560,712,54,YEL,a*e(t,T["so"]),900)
    a=e(t,T["mil"]-.1,.3)
    if a>0: tally(c,t,T["mil"]+.1,max(1,min(2.2,T["end"]-T["mil"]-1.3)),RUN["cards"],"the other side is red","the other side is blue","draws",a,RED,BLUE)
# ---------- 2 连续六次 ----------
def runs(f,L=6):
    o=[]; i=0
    while i<len(f):
        j=i
        while j<len(f) and f[j]==f[i]: j+=1
        if j-i>=L: o.append((i,j-1))
        i=j
    return o
@functools.lru_cache(None)
def flips(n,w,most,cnt):
    """一串真实随机的抛掷；挑一串连续段不跨行的，方便圈出来"""
    for k in range(5*n,20000):
        f=np.random.default_rng(k).integers(0,2,n).tolist(); r=runs(f)
        if len(r)==cnt and max(b-a+1 for a,b in r)==most and all(a//w==b//w for a,b in r): return f,r
@functools.lru_cache(None)
def faked(n):
    """人编出来的样子：爱换边，从不连续五次"""
    r=np.random.default_rng(4); f=[0]
    while len(f)<n: f.append(1-f[-1] if f[-4:]==[f[-1]]*4 or r.random()<.6 else f[-1])
    return f
@ev
def st_run(c,t,T):
    F,R=flips(100,20,7,2); X=lambda i:47+i%20*54; Y=lambda i:225+i//20*88; big={i:T[("look","look2")[j]] for j,(a,b) in enumerate(R) for i in range(a,b+1)}; a=1-sm(t,T["rare"]-.16,.2)
    if a>0:
        toss(c,560,330,120,"H",((t-T["q"])%1.1)/.9,a*(1-sm(t,T["flip"]-.1,.2)),110)
        for i in range(100):
            u=(t-T["flip"]-.05-i*.016)/.45; r0=T["ans"]+i%20*.02+i//20*.05
            if u<=0: continue
            if u<1: toss(c,X(i),Y(i),24,"HT"[i*7%3%2],u,a,40)
            elif t<r0: p=1.7+(i*37%17)/9; z=t/p+i*.37; n=int(z); f=(z-n)*p/.42; g=lambda m:"HT"[((i*7919+m*104729+i*m*31)*2654435761>>13)&1]; k=math.cos(math.pi*min(1,f)) if f<1 else 1; coin(c,X(i),Y(i),24,g(n) if f>=.5 else g(n-1),a,k)
            else: toss(c,X(i),Y(i),24,"HT"[F[i]],min(1,(t-r0)/.3) or .01,a*(1-.74*sm(t,T["look"]-.15,.3)*(1-(i in big and sm(t,big[i]-.15,.2)))),10,2)
        g=a*e(t,T["six"])
        for i in range(6): g>0 and toss(c,275+i*76,88,33,"H",(t-T["six"]-i*.09)/.35,g,30)
        text(c,"in a row?",735,108,62,YEL,g,900,"l")
        for p,z in R: q=a*pop(t,big[p],.3); m=(X(p)+X(z))/2; rr(c,X(p)-31,Y(p)-35,X(z)-X(p)+62,70,35,TEAL,min(1,q),7); q>0 and (rr(c,m-128,Y(p)-88,256,56,16,TEAL,min(1,q)),text(c,f"{z-p+1} in a row",m,Y(p)-46,44,BG,min(1,q),900))
        text(c,"80.7% of all tries have one",560,700,56,FG,a*e(t,T["look2"]+.5),800)
    a=win(t,T["rare"],T["hundred"])
    if a>0:
        for i in range(6): t0=T["rare"]-.12+i*.22; toss(c,145+i*166,260,70,"H",(t-t0)/.45,a,90); text(c,"any" if i==0 else "½",145+i*166,410,60,DIM if i==0 else YEL,a*e(t,t0+.45),900)
        text(c,"1 chance in 32",560,590,110,FG,a*e(t,T["odds"]),900)
    a=win(t,T["hundred"],T["prof"])
    if a>0:
        u=sm(t,T["hundred"]+.35,max(1.2,T["prof"]-T["hundred"]-1.2)); w=int(round(94*min(1,max(0,(t-T["hundred"]-.35)/max(1.2,T["prof"]-T["hundred"]-1.3))))); 
        for i in range(100): on=w<=i<w+6; hit=any(p<=i<=z and w+5>=z-(z-p-5) and w>=p for p,z in R); coin(c,X(i),Y(i),24,"HT"[F[i]],a*(1 if on or hit else .3)); (on or hit) and c.drawCircle(X(i),Y(i),29,P(TEAL if hit else YEL,a,6))
        text(c,f"starting place {w+1} of 95",560,108,76,YEL,a,900)
    a=e(t,T["prof"]-.1,.3)
    if a>0:
        G,Q=flips(200,20,7,3); K=faked(200); g=a*win(t,T["prof"],T["coin"]+.1)
        if g>0: man(c,190,600,3.4,BLUE,g); bubble(c,40,120,640,150,"Homework: 200 coin flips",g*e(t,T["prof"]+.25,.25),200,44); [man(c,560+i*125,600,1.9,(TEAL,YEL,RED,TEAL,YEL)[i],g*e(t,T["prof"]+.35+i*.08)) for i in range(5)]
        text(c,"Theodore Hill, Georgia Tech (New York Times, 1998)",560,732,32,DIM,a,600)
        for j,(f,ttl,on) in enumerate(((G,"really flipped",T["coin"]),(K,"made up",T["made"]))):
            v=a*e(t,on); x0=20+j*560; panel(c,x0,110,520,510,v); text(c,ttl,x0+260,82,62,FG,v,900); hl={i for p,z in Q for i in range(p,z+1)} if j==0 else ()
            for i in range(200):
                g=min(1,max(0,(t-on-.1-i*.006)/.15)); L=t>T["none"]
                if g>0: c.drawCircle(x0+27+i%20*24.5,150+i//20*47.5,(10.5 if not (L and i in hl) else 12.5)*g,P(YEL if f[i]==0 else SLATE,v*(1 if not L or i in hl else .4)))
            for p,z in (Q if j==0 else ()): rr(c,x0+27+p%20*24.5-18,150+p//20*47.5-20,(z-p)*24.5+36,40,20,TEAL,v*e(t,T["none"]),6)
        text(c,"streaks",280,682,54,TEAL,a*e(t,T["none"]),900); text(c,"no streak of 6",840,682,54,RED,a*e(t,T["none"]+.35),900); stamp(c,840,385,"FAKE",150,RED,t,T["fake"])
# ---------- 3 抽名字 ----------
NM=("Ann","Ben","Cleo","Dan","Eva","Finn","Gus","Hana","Ida","Joe"); PC=(RED,"#FFA24D",YEL,"#B9D94A",GRN,TEAL,BLUE,"#8C8CFF","#D585F0","#F58BB5")
@functools.lru_cache(None)
def draws(n,k): p=np.random.default_rng(700+n+k).permutation(n); return p.tolist(),np.nonzero(p==np.arange(n))[0].tolist()
def hat(c,x,y,s,a=1):
    """倒放的礼帽，口朝上；(x,y) 是帽口中心"""
    c.save(); c.translate(x,y); c.scale(s,s); poly(c,((-80,0),(80,0),(68,128),(-68,128)),"#3B4A7A",a); poly(c,((-79,14),(79,14),(76,44),(-76,44)),RED,a); c.drawOval(skia.Rect.MakeLTRB(-134,-24,134,24),P("#4A5C94",a)); c.drawOval(skia.Rect.MakeLTRB(-82,-14,82,14),P("#0B1326",a)); c.restore()
def crowd(c,t,t0,per,a,y0=95,col="#5870AD"):
    """一千个人，一轮一轮重新抽；抽到自己的亮起来"""
    k=max(0,int((t-t0)/per)); u=(t-t0)-k*per; m=draws(1000,k)[1]
    for i in range(1000): i in m or c.drawCircle(36+i%50*21.4,y0+i//50*25,7,P(col,a))
    for i in m: g=pop(u,.12,.3); x,y=36+i%50*21.4,y0+i//50*25; c.drawCircle(x,y,7+9*g,P(YEL,a)); c.drawCircle(x,y,30*g,P(YEL,.8*a*(1-.5*sm(u,.5,.5)),5))
    return len(m)
def pop(t,t0,d=.38):
    u=(t-t0)/d; return 0 if u<=0 else 1 if u>=1 else 1+2.70158*(u-1)**3+1.70158*(u-1)**2
@ev
def st_names(c,t,T):
    a=1-sm(t,T["thou"]-.16,.2)
    if a>0:
        per=2.0; t1=T["draw"]; K=max(0,int((T["win"]-.3-t1)/per)); tt=min(t,t1+K*per+per-.25); hat(c,560,95,1.1,a*e(t,T["q"]+.1)); k=max(0,int((tt-t1)/per)); u=tt-t1-k*per; p,own=draws(10,k+6)
        for i in range(10):
            x=62+i*110.6; v=a*e(t,T["q"]+.15+i*.05); man(c,x,640,1.55,PC[i],v); text(c,NM[i],x,690,38,PC[i],v,900)
            if t<t1: g=sm(t,T["put"]+.1+i*.06,.5); q=1-sm(t,T["put"]+.5+i*.06,.15); x1,y1=x+(560-x)*g,455+(95-455)*g-60*math.sin(math.pi*g); s=v*q
            else: g=sm(u,.04*i,.5); x1,y1=560+(x-560)*g,95+(455-95)*g-60*math.sin(math.pi*g); s=v*min(1,g*5)*(1-sm(u,per-.2,.18))
            j=i if t<t1 else p[i]; hot=t>=t1 and i in own and u>.6
            if s>0: rr(c,x1-50,y1-34,100,66,10,FG,s); text(c,NM[j],x1,y1+15,38,"#1B2742",s,900); rr(c,x1-50,y1+22,100,10,3,PC[j],s); hot and rr(c,x1-57,y1-41,114,80,14,TEAL,s*e(u,.6,.2),8)
        if t>t1: g=a*win(u,.75,per-.05,.15); text(c,"own name!" if own else "no match",920,150,66,TEAL if own else DIM,g,900)
        text(c,"I win:",130,150,56,FG,a*e(t,T["win"]),800,"l"); text(c,"63%",130,250,110,YEL,a*e(t,T["win"]+.15),900,"l")
    a=win(t,T["thou"],T["cancel"])
    if a>0:
        n=crowd(c,t,T["thou"]+.2 if t<T["ans"] else T["ans"]+.1,1.25,a) if t>=T["ans"] else 0
        if t<T["ans"]: [c.drawCircle(36+i%50*21.4,95+i//50*25,7+2.6*max(0,math.sin(t*2.6-(i%50+i//50)*.16)),P("#5870AD",a*min(1,max(0,(t-T["thou"]-.1-i*.0006)/.2)))) for i in range(1000)]; text(c,"1,000 people: still 63%?",560,690,72,YEL,a*e(t,T["thou"]+.5),900)
        else:
            q=1-e(t,T["less"]-.4,.25); text(c,f"own name: {n}",560,690,76,YEL,a*q,900); text(c,"each person: 100× less likely",560,648,58,RED,a*e(t,T["less"]),900); text(c,"but 100× more people",560,722,58,TEAL,a*e(t,T["more"]),900)
    a=win(t,T["cancel"],T["nobody"])
    if a>0:
        for j,(ttl,eq) in enumerate((("10 people","10 × 1/10"),("1,000 people","1,000 × 1/1,000"))):
            v=a*e(t,T["cancel"]+j*.25); x=20+j*560; panel(c,x,40,520,650,v); text(c,ttl,x+260,120,62,FG,v,900); text(c,eq,x+260,540,56,DIM,v,800); text(c,"= 1 match",x+260,640,84,YEL,v*e(t,T["cancel"]+.7+j*.2),900)
            if j==0: [man(c,x+92+i%5*84,270+i//5*130,1.35,YEL if i==6 else "#5870AD",v) for i in range(10)]
            else: [c.drawCircle(x+28+i%40*11.9,175+i//40*12.2,3.6,P("#5870AD",v)) for i in range(1000) if i!=613]; x1,y1=x+28+613%40*11.9,175+613//40*12.2; c.drawCircle(x1,y1,9,P(YEL,v)); c.drawCircle(x1,y1,24+3*math.sin(t*5),P(YEL,v,5))
    a=e(t,T["nobody"]-.1,.3)
    if a>0:
        for i,l in enumerate(("10 people","100 people","1,000 people")):
            y=80+i*165; g=sm(t,T["nobody"]+.1+i*.15,.7); text(c,l,40,y,52,FG,a,800,"l"); rr(c,40,y+20,1040,84,18,CELL,a); rr(c,40,y+20,max(36,1040*.632*g),84,18,TEAL,a); text(c,"63% somebody",70,y+79,48,BG,a*g,900,"l"); text(c,"37% nobody",1055,y+79,48,FG,a*g,900,"r")
        text(c,"1 / e ≈ 37%",560,650,100,YEL,a*e(t,T["thirty7"]),900)
# ---------- 4 怪骰子 ----------
ED=((RED,(4,4,4,4,0,0)),(BLUE,(3,)*6),(GRN,(6,6,2,2,2,2)),(YEL,(5,5,5,1,1,1)))
def ndie(c,x,y,s,n,col,a=1,deg=0):
    if a>0: c.save(); c.translate(x,y); c.rotate(deg); rr(c,-s/2,-s/2,s,s,s*.2,col,a); text(c,str(n),0,s*.3,s*.84,BG,a,900); c.restore()
def rolling(i,t,v=2.4): k=int(t*v+i*.31); u=(t*v+i*.31)%1; return ED[i][1][int(np.random.default_rng(k*7+i).integers(6))],(1-min(1,u*2.4))*(24 if k%2 else -24)
@ev
def st_efron(c,t,T):
    a=1-sm(t,T["beat"]-.16,.2)
    if a>0:
        sel=-1
        if t>=T["pick"]: sel=(0,1,3,2)[min(3,int((t-T["pick"])/.42))]
        me=t>=T["then"]+.35; du=e(t,T["roll"]-.1,.3)
        for i,(col,F) in enumerate(ED):
            x=145+i*276.5; g=pop(t,(T["show"] if "pre" in T else T["q"]+.25)+i*.22); n,d=rolling(i,t,2.4 if t<T["roll"] else 1.6); on=i==sel or (me and i==1); v=a*(1-.75*du*(not on))
            if g<=0: continue
            c.save(); c.translate(x,185); c.scale(g,g); ndie(c,0,0,180,n,col,v,d); c.restore()
            for k in range(6): X,Y=x-68+k%3*68,360+k//3*68; rr(c,X-30,Y-30,60,60,12,col,.9*v*e(t,T["show"]+.1+i*.16)); text(c,str(F[k]),X,Y+17,48,BG,v*e(t,T["show"]+.1+i*.16),900)
            if i==sel: rr(c,x-126,62,252,410,34,FG,a,8); text(c,"you",x,545,62,FG,a,900)
            if me and i==1: rr(c,x-126,62,252,410,34,TEAL,a*e(t,T["then"]+.35,.2),8); text(c,"me",x,545,62,TEAL,a*e(t,T["then"]+.35,.2),900)
        text(c,"higher number wins",560,680,72,YEL,a*e(t,T["high"]),900)
    a=win(t,T["beat"],T["gates"])
    if a>0:
        Q=((230,150),(890,150),(890,575),(230,575)); K=(T["r"],T["b"],T["g"],T["y"])
        for i,(x,y) in enumerate(Q):
            n,d=rolling(i,t,1.5); ndie(c,x,y,190,n,ED[i][0],a*e(t,T["beat"]+.1+i*.1),d*.5); text(c," ".join(map(str,ED[i][1])),x,y+138,40,ED[i][0],a*e(t,T["beat"]+.3),800)
            j=(i+1)%4; X,Y=Q[j]; g=sm(t,K[i],.45); q=a*(g>0)
            if i%2==0: s=1 if X>x else -1; x1,x2=x+s*125,X-s*125; arrow(c,x1,y,x1+(x2-x1)*g,y,ED[i][0],q,13,34); text(c,"beats it 2 in 3",560,y-32 if i==0 else y+70,50,ED[i][0],a*e(t,K[i]+.25),900)
            else: s=1 if Y>y else -1; y1,y2=(y+165,Y-115) if s>0 else (y-115,Y+165); arrow(c,x,y1,x,y1+(y2-y1)*g,ED[i][0],q,13,34); text(c,"2 in 3",x+(98 if s>0 else -98),(y1+y2)/2+18,50,ED[i][0],a*e(t,K[i]+.25),900)
        text(c,"There is no",560,345,68,FG,a*e(t,T["best"]),900); text(c,"best one",560,425,68,FG,a*e(t,T["best"]),900)
    a=max(e(t,T["gates"]-.1,.3),win(t,T["pre"],T["show"]))
    if a>0:
        for x,l,col,on in ((250,"Warren Buffett",YEL,0),(870,"Bill Gates",TEAL,0)): man(c,x,590,3.3,col,a); text(c,l,x,660,52,FG,a,900)
        for i in range(4): n,d=rolling(i,t,1.3); ndie(c,470+i%2*180,430+i//2*130,100,n if t<T["look"] else ED[i][1][0],ED[i][0],a,d*.4)
        bubble(c,60,110,420,130,"You pick first.",e(t,T["tried"],.25),250,54); bubble(c,620,110,470,130,"No, you pick first.",e(t,T["told"],.25),870,52); text(c,"as told by Bill Gates (Quanta Magazine, 2023)",560,728,34,DIM,a,600)
# ---------- 5 圣彼得堡 ----------
def prizes(c,t,a,cue,x0=48,extra=None,y0=62,h=104):
    """奖金表：第 k 行是 k-1 次反面加一次正面"""
    for k in range(5):
        v=a*e(t,cue[k],.35); y=y0+k*h
        if v<=0: continue
        rr(c,8,y-46,700 if extra else 660,92,20,"#1A2850",v)
        for j in range(k+1): toss(c,x0+10+j*62,y,27,"H" if j==k else "T",min(1,(t-cue[k]-j*.05)/.3) or .01,v,20)
        if extra: extra(k,y,v)
        else: text(c,f"${2**(k+1)}",630,y+24,68,YEL,v,900,"r")
@ev
def st_petersburg(c,t,T):
    a=1-sm(t,T["ans"]-.05,.3)
    if a>0:
        cue=[T["one"],T["two"],T["three"],T["dbl"],T["dbl"]+.4]; w=win(t,T["q"],T["one"]+.05); w>0 and toss(c,560,330,130,"H",((t-T["flip"])%1.3)/1.1 if t>T["flip"] else 1,a*w,150,7)
        prizes(c,t,a,cue); text(c,"… and so on",330,612,54,DIM,a*e(t,T["dbl"]+.8),800)
        g=a*e(t,T["ticket"],.35)
        if g>0: c.save(); c.translate(900,185); c.rotate(-6); rr(c,-165,-88,330,176,22,YEL,g); [c.drawCircle(sx*165,0,24,P("#141F3C",g)) for sx in(-1,1)]; text(c,"TICKET",0,-30,44,BG,g,900); text(c,"$25",0,62,104,BG,g,900); c.restore()
        g=a*e(t,T["paper"]); text(c,"average prize",900,400,54,FG,g,800); text(c,"∞",900,570,240,YEL,g*(.8+.2*math.sin(t*4)),900); text(c,"profit?",900,690,76,FG,a*e(t,T["how"]),900)
    a=win(t,T["ans"],T["where"])
    if a>0:
        L=(2,4,2,8,2,4,2,2,16,2,4,2,32,8,2,4)      # 16 局的典型分布：8 局 $2、4 局 $4、2 局 $8、1 局 $16、1 局 $32 以上
        text(c,"16 typical games",560,82,68,FG,a,900)
        for i,m in enumerate(L):
            g=pop(t,T["ans"]+.15+i*.05); x=78+i%8*138; y=205+i//8*165
            if g<=0: continue
            w=m==32; hot=(m==2 and T["half"]<=t<T["profit"]) or (w and t>=T["profit"]); dim=(t>=T["half"] and not hot) and not (w and t<T["profit"]); c.save(); c.translate(x,y); c.scale(g,g); rr(c,-62,-70,124,140,20,TEAL if w else RED if hot else "#3A2F4C",a*(.45 if dim else 1)); text(c,f"${m}"+("+" if w else ""),0,20,52 if w else 60,BG if w or hot else RED,a*(.55 if dim else 1),900); c.restore()
        text(c,"half of them pay $2",560,560,64,RED,a*win(t,T["half"]+.2,T["profit"]),900); g=a*e(t,T["profit"])
        for i in range(4): g>0 and toss(c,235+i*112,560,46,"T",(t-T["four"]-i*.16)/.35,g,60)
        text(c,"…",675,575,90,FG,g*e(t,T["four"]+.6),900); text(c,"1 in 16",735,585,84,TEAL,g*e(t,T["four"]+.75),900,"l"); text(c,"you paid $25",560,690,54,DIM,a*e(t,T["ans"]+.9),800)
    a=win(t,T["where"],T["rich"])
    if a>0:
        def row(k,y,v): text(c,f"1/{2**(k+1)} × ${2**(k+1)}",690,y+17,48,DIM,v,800,"r"); g=v*e(t,T["line"]+.15+k*.28); text(c,"= $1",745,y+21,62,YEL,g,900,"l")
        prizes(c,t,a,[T["where"]+.1+k*.1 for k in range(5)],30,row); g=a*e(t,T["never"]); text(c,"…",330,620,80,DIM,a,900); text(c,"…",800,620,80,YEL,g,900); text(c,"$1 + $1 + $1 + $1 + … = ∞",560,712,70,YEL,g,900)
    a=e(t,T["rich"]-.1,.3)
    if a>0:
        g=win(t,T["rich"],T["million"]+.05); text(c,"my money",560,300,84,FG,g,900); text(c,"≠ ∞",560,480,190,YEL,g*e(t,T["rich"]+.3),900); g=a*e(t,T["million"]); text(c,"the most I can pay:",40,90,52,FG,g,800,"l"); text(c,"$1,000,000",1080,96,88,FG,g,900,"r")
        for i in range(21): g=pop(t,T["stops"]+.05+i*.06,.25); g>0 and dollar(c,170+i%7*130,195+i//7*112,46*g,a)
        text(c,"worth about",20,600,50,FG,a*e(t,T["worth"]),800,"l"); text(c,"$21",338,612,120,TEAL,a*e(t,T["worth"]+.3),900,"l"); g=a*e(t,T["paid"]); text(c,"you paid",610,600,50,FG,g,800,"l"); text(c,"$25",1080,612,120,RED,g,900,"r")
# ---------- 6 六和八，对两个七 ----------
_RL=np.random.default_rng(61).integers(1,7,(400,2)).tolist()
def two(c,t,x,y,s,a,v=1.25,gap=1.22):
    k=int(t*v); u=(t*v)%1; p=_RL[k%400]
    for i in(0,1): die(c,x+(i-.5)*s*gap,y-46*abs(math.sin(min(1,u*2.2)*math.pi)),s,p[i] if u>.4 else int(np.random.default_rng(int(t*16)*2+i).integers(1,7)),a,(1-min(1,u*2.2))*(150 if i else -150))
    return sum(p),e(u,.42,.2)
@ev
def st_sixeight(c,t,T):
    WY=lambda k:6-abs(k-7); BX=lambda k:110+(k-2)*90
    a=1-sm(t,T["games"]-.16,.2)
    if a>0:
        h=e(t,T["seven"],.5); g=a*(1-h)*e(t,T["q"]+.05)
        if g>0: s,v=two(c,t,560,195,170,g); text(c,f"= {s}",800,232,120,FG,g*v,900,"l")
        go=sm(t,T["start"],.7); hist=a*h
        if hist>0:
            hs,v=two(c,t,150,95,88,hist*(1-sm(t,T["start"]-.1,.3)),1.25,1.2); hs=hs if v>0 and t<T["ans"] else 0; text(c,f"= {hs}",275,118,62,FG,hist*v*(t<T["ans"]),900,"l")
            for k in range(2,13):
                hh=WY(k)*31; mine=k in(6,8); v=hist*(1 if k==7 or mine else 1-.85*go); x=BX(k)-(75*go if k==6 else 0); y=345-hh
                if k==8 and go>0: x+=(BX(6)-75-BX(8))*go; y-=WY(6)*31*go
                pulse=1+.05*max(0,math.sin((t-T["seven"])*6))*(k==7)*(t<T["ans"]); col=YEL if k==7 else TEAL if mine and t>T["ans"] else "#D5DFFA" if k==hs and go==0 else SLATE; rr(c,x-36*pulse,y,72*pulse,hh,10,col,v)
                if not(k==8 and go>.5): text(c,str(k) if not(k==6 and go>.5) else "6 or 8",BX(k)-(75*go if k==6 else 0),392,44,col if k==7 or mine else DIM,v,900)
                if k==7 or mine: text(c,str(WY(k)),x,y+52,46,BG,hist*e(t,T["ans"]+.3)*(1-go),900)
            q=hist*sm(t,T["start"]+.45,.3); n1=min(10,int(max(0,t-T["start"]-.7)/.17)); n2=min(6,int(max(0,t-T["six"]-.1)/.15)); x1=BX(6)-75; x2=BX(7)
            for i in range(10): y=345-(i+1)*31; rr(c,x1-36,y+2,72,27,6,"#0E5C50" if i>=n1 else TEAL,q); rr(c,x1-36,y+2,72,27,6,BG,q*.5,3)
            for i in range(6): y=345-(i+1)*31; rr(c,x2-36,y+2,72,27,6,"#7A6120" if i>=n2 else YEL,q); rr(c,x2-36,y+2,72,27,6,BG,q*.5,3)
            text(c,f"{n1} ways" if n1!=1 else "1 way",BX(6)-130,130,68,TEAL,q*(n1>0),900,"r"); text(c,f"{n2} ways" if n2!=1 else "1 way",BX(7)+55,215,68,YEL,q*(n2>0),900,"l")
        for j,(l,n,on,col) in enumerate((("You need",(7,7),T["you"],YEL),("I need",(6,8),T["me"],TEAL))):
            v=a*e(t,on); x=20+j*560; panel(c,x,440,520,285,v); text(c,l,x+260,505,56,col,v,900)
            for i,m in enumerate(n): g=pop(t,on+.2+i*.2); c.save(); c.translate(x+165+i*190,620); c.scale(max(.01,g),max(.01,g)); rr(c,-72,-72,144,144,26,col,v); text(c,str(m),0,40,112,BG,v,900); c.restore()
    a=win(t,T["games"],T["edge"]) if T["edge"]-T["games"]>1 else 0
    if a>0: tally(c,t,T["games"]+.1,max(1.2,min(3.4,T["edge"]-T["games"]-.9)),RUN["six8"],"I win","you win","games",a)
    a=e(t,T["edge"]-.1,.3)
    if a>0:
        text(c,"what the house keeps, per $100 bet",560,90,56,FG,a,800)
        for i,(l,v,col,on) in enumerate((("this bet","$9.10",TEAL,T["edge"]+.2),("roulette, two zeros","$5.30",SLATE,T["roul"]),("roulette, one zero","$2.70",SLATE,T["roul"]+.25))):
            y=175+i*185; g=sm(t,on,.6); w=float(v[1:])/9.1*820; text(c,l,60,y+20,54,FG,a*e(t,on),800,"l"); rr(c,60,y+42,max(30,w*g),84,18,col,a*(g>0)); text(c,v,60+w*g+24,y+106,64,col,a*g,900,"l")
# ---------- 7 抛三次的图案 ----------
def trio(c,x,y,r,s,a=1,gap=2.25): [coin(c,x+(i-1)*r*gap,y,r,q,a) for i,q in enumerate(s)] if a>0 else 0
_TP="THTTHTHTTTHTHTTHTHTTTHTHTTHT"      # 提问时滚过的硬币：谁都还没赢
@ev
def st_penney(c,t,T):
    a=1-sm(t,T["only"]-.16,.2)
    if a>0:
        for l,s,on,y,col in(("You win:","HHH",T["you"],120,YEL),("I win:","THH",T["me"],290,TEAL)):
            v=a*e(t,on); text(c,l,60,y+22,64,col,v,900,"l"); [toss(c,480+i*135,y,56,q,(t-on-.35-i*.36)/.35,v,50) for i,q in enumerate(s)]
        text(c,"each one: 1 in 8, in any three flips",560,420,48,DIM,a*e(t,T["both"]),700); v=a*e(t,T["q"]+.1); n=(t-T["q"]-.2)/.72; k=int(max(0,n)); c.save(); c.translate(0,-255*(1-sm(t,T["you"]-.3,.5))); rr(c,0,498,BW,150,30,"#0B1326",.6*v); c.clipRect(skia.Rect.MakeXYWH(0,400,BW,340))
        if t<T["ans"]:
            for i in range(max(0,k-10),k+1): x=1040-(n-i-1)*112 if i<k else 1040; x=1040-max(0,n-i-.55)*112; toss(c,x,573,46,_TP[i%len(_TP)],min(1,(n-i)/.5),v,60)
        else:
            text(c,"I win 7 times out of 8",560,596,72,TEAL,a*e(t,T["ans"]+.2),900)
        c.restore()
    a=win(t,T["only"],T["tails"])
    if a>0:
        text(c,"the first three flips:",560,90,60,FG,a*e(t,T["only"]+.08),800); A8=[x+y+z for x in"HT" for y in"HT" for z in"HT"]
        for i,s in enumerate(A8):
            v=a*e(t,T["only"]+.15+i*.08); x=165+i%4*264; y=245+i//4*190; q=e(t,T["eight"],.3); i==0 and rr(c,x-122,y-62,244,124,30,YEL,v*q,8); trio(c,x,y,33,s,v*(1 if i==0 else 1-.65*q))
        text(c,"you: 1 in 8",560,655,96,YEL,a*e(t,T["eight"]),900)
    a=win(t,T["tails"],T["every"])
    if a>0:
        Q="HTTHTTHHH"; X=lambda i:92+i*117; y=330; tm=[T["l1"],T["l2"],T["l3"]]; q=e(t,T["done"],.3)
        for i,s in enumerate(Q): toss(c,X(i),y,50,s,(t-T["tails"]+.16-i*.1)/.35,a*(1 if i<8 else 1-.72*q),60)
        g=a*e(t,T["tails"]+1.1); brace(c,X(6)-52,X(8)+52,235,YEL,g); text(c,"your three heads",X(7),205,52,YEL,g,900); v=a*e(t,T["right"],.3)*(1-e(t,T["l1"],.2)); arrow(c,X(5),475,X(5),398,FG,v,11,26); text(c,"always a T",X(5),530,54,FG,v,900)
        for j in range(3): c.drawCircle(X(5+j),y,60,P(TEAL,a*e(t,tm[j],.15),9))
        g=a*e(t,T["l3"]+.25); brace(c,X(5)-52,X(7)+52,430,TEAL,g,7,-18); text(c,"I'm done",X(6),497,64,TEAL,g,900); text(c,"never flipped",X(8)+48,560,42,DIM,a*q,800,"r")
    a=e(t,T["every"]-.1,.3)
    if a>0:
        for j in(0,1): x=40+j*550; text(c,"you",x+90,70,50,YEL,a,900); text(c,"me",x+300,70,50,TEAL,a,900); text(c,"I win",x+455,70,50,FG,a,900)
        for i,(p,b,w) in enumerate(RUN["best"]):
            x=40+i//4*550; y=170+i%4*150; v=a*e(t,T["every"]+.25+i*.13); rr(c,x-20,y-60,540,120,22,"#1A2850",v); u=(t-T["every"]-1.9)/.55; rr(c,x-20,y-60,540,120,22,TEAL,v*(0<=u and int(u)%8==i),7); trio(c,x+90,y,27,p,v); trio(c,x+300,y,27,b,v); text(c,w,x+460,y+22,58,TEAL,v,900)
# ---------- 8 什么时候喊“现在” ----------
def suit(c,x,y,s,k,a=1):
    col=("#E5484D","#E5484D","#1B2742","#1B2742")[k]; p=skia.Path()
    if k==0: p.moveTo(0,.52*s); p.cubicTo(-.95*s,-.12*s,-.42*s,-.82*s,0,-.26*s); p.cubicTo(.42*s,-.82*s,.95*s,-.12*s,0,.52*s)
    elif k==1: p.moveTo(0,-.58*s); p.lineTo(.42*s,0); p.lineTo(0,.58*s); p.lineTo(-.42*s,0); p.close()
    c.save(); c.translate(x,y)
    if k==2: p.moveTo(0,-.55*s); p.cubicTo(.95*s,.1*s,.42*s,.66*s,.06*s,.24*s); p.lineTo(.18*s,.56*s); p.lineTo(-.18*s,.56*s); p.lineTo(-.06*s,.24*s); p.cubicTo(-.42*s,.66*s,-.95*s,.1*s,0,-.55*s)
    if k==3: [c.drawCircle(u*s,v*s,.25*s,P(col,a)) for u,v in((0,-.28),(-.27,.1),(.27,.1))]; p.moveTo(0,-.1*s); p.lineTo(.17*s,.55*s); p.lineTo(-.17*s,.55*s); p.close()
    c.drawPath(p,P(col,a)); c.restore()
RK="A 2 3 4 5 6 7 8 9 10 J Q K".split()
def pcard(c,x,y,h,n,a=1,k=1):
    """n 0–51 为正面，-1 为背面；k 为水平压扁"""
    w=h*.71; c.save(); c.translate(x,y); c.scale(max(.05,abs(k)),1)
    if n<0: rr(c,-w/2,-h/2,w,h,h*.09,"#3E62B8",a); rr(c,-w*.4,-h*.43,w*.8,h*.86,h*.06,"#9DB6F0",.7*a,max(2,h*.02))
    else: rr(c,-w/2,-h/2,w,h,h*.09,"#FBF8F0",a); text(c,RK[n%13],-w*.27,-h*.2,h*.27,("#E5484D","#1B2742")[n//26],a,900); suit(c,w*.05,h*.14,h*.42,n//13,a)
    c.restore()
_DK=np.random.default_rng(8).permutation(52).tolist()
def _lead():
    """挑一副典型的牌：先落后几张，十来张之后剩余红才第一次比黑多"""
    for k in range(999):
        d=np.random.default_rng(k).permutation(52)<26; L=np.cumsum(np.where(d,-1,1)); m=int(np.argmax(L>=1))
        if L[m]==1 and m in(12,14) and L[:m].min()==-3 and np.count_nonzero(L[:m]==0)>=2: return d
_LD=_lead()
def lock(c,x,y,s,a): c.drawArc(skia.Rect.MakeXYWH(x-s*.34,y-s*.95,s*.68,s*.9),180,180,False,P(YEL,a,s*.16)); rr(c,x-s*.55,y-s*.5,s*1.1,s*.9,s*.16,YEL,a); c.drawCircle(x,y-s*.1,s*.13,P(BG,a))
@ev
def st_deck(c,t,T):
    a=1-sm(t,T["wait"]-.16,.2)
    if a>0:
        n=min(24,max(0,(t-T["turn"])/max(.4,(T["cd"]+3.4-T["turn"])/24))); k=int(n); L=26-sum(1 for q in _DK[:k] if q<26); B=26-(k-(26-L)); v=a*e(t,T["q"]+.05)
        for i in range(5): pcard(c,125-i*5,300-i*5,250,-1,v)
        for i in range(k+(k<24)):
            u=min(1,(n-i)/.75)
            if u<=0: continue
            u=u*u*(3-2*u); x,y=315+i%8*105,215+i//8*150; pcard(c,105+(x-105)*u,280+(y-280)*u,136+(250-136)*(1-u),_DK[i] if u>.5 else -1,v,math.cos(math.pi*u) if u<1 else 1)
        text(c,f"red left: {L}",300,95,54,RED,a*e(t,T["turn"]),900,"l"); text(c,f"black left: {B}",1085,95,54,FG,a*e(t,T["turn"]),900,"r")
        g=pop(t,T["now"]); bubble(c,20,15,205,105,"Now!",a*min(1,g),120,60,YEL); text(c,"next card red: you win",560,690,70,YEL,a*win(t,T["red"],T["ans"]+.3),900); text(c,"always 50%",560,690,84,TEAL,a*e(t,T["ans"]+.3),900)
    a=win(t,T["wait"],T["neat"]) if T["neat"]-T["wait"]>1 else 0
    if a>0:
        k=1-sm(t,T["never"]-.2,.3)
        if k>0:   # 剩余红减剩余黑的走势
            D=_LD; led=[0]; [led.append(led[-1]+(-1 if q else 1)) for q in D]; m=next(i for i,q in enumerate(led) if q>=1); n=min(m,int((t-T["wait"]-.2)/.16)); Y=lambda q:360-q*58; X=lambda i:80+i*62; line(c,60,Y(0),1090,Y(0),DIM,a*k,4); rr(c,60,Y(0)-250,1030,248,0,TEAL,.10*a*k); text(c,"more red left",85,170,50,TEAL,a*k,800,"l"); text(c,"more black left",85,612,50,DIM,a*k,800,"l")
            for i in range(max(0,n)): line(c,X(i),Y(led[i]),X(i+1),Y(led[i+1]),YEL,a*k,10)
            n>=0 and c.drawCircle(X(max(0,n)),Y(led[max(0,n)]),17,P(YEL,a*k)); g=a*k*(n>=m)*e(t,T["wait"]+.2+m*.16); bubble(c,X(m)-60,Y(1)-170,190,95,"Now!",g,X(m),56,YEL); text(c,"red 51.9% of the time",560,712,68,TEAL,a*k*e(t,T["small"]),900)
        k=e(t,T["never"],.3)
        if k>0:
            for i in range(27): g=pop(t,T["never"]+.05+i*.03,.25); bad=i==16; x,y=130+i%9*107.5,120+i//9*150; q=bad and t>T["comes"]; c.save(); c.translate(x,y); c.scale(max(.01,g),max(.01,g)); pcard(c,5,4,118,-1,a*k); pcard(c,0,0,118,-1,a*k); q and (rr(c,-54,-68,108,136,16,RED,a*k*e(t,T["comes"]),9),line(c,-28,-28,28,28,RED,a*k,13),line(c,28,-28,-28,28,RED,a*k,13)); c.restore()
            text(c,"1 deck in 27: you never get to say it",560,570,56,RED,a*k*e(t,T["comes"]),900); text(c,"26/27 × 51.9% = 50%",560,690,88,YEL,a*k*e(t,min(T["eats"],T["comes"]+1.2)),900)
    a=win(t,T["neat"],T["ten"])
    if a>0:
        for i in range(12): x=72+i*88.7; first,last=i==0,i==11; pcard(c,x,330,112,-1,a*e(t,T["neat"]+.1+i*.04)*(1 if first or last or t<T["next"] else .4)); first and rr(c,x-50,264,100,132,18,YEL,a*e(t,T["next"]),8); last and rr(c,x-50,264,100,132,18,TEAL,a*e(t,T["last"]-.2),8)
        text(c,"next card",22,232,54,YEL,a*e(t,T["next"]),900,"l"); text(c,"last card",1098,232,54,TEAL,a*e(t,T["last"]-.2),900,"r"); text(c,"same chance of being red",560,130,68,FG,a*e(t,T["last"]-.1),900)
        g=sm(t,T["really"]+.2,.7); arrow(c,72,440,72+(1047-72)*g,440,TEAL,a*(g>0),12,30); text(c,"your bet is on this one",1098,530,64,TEAL,a*e(t,T["really"]+.4),900,"r"); g=a*e(t,T["fixed"]); lock(c,1047,345,62,g); text(c,"fixed since the shuffle",1098,640,64,YEL,g,900,"r")
    a=e(t,T["ten"]-.1,.3)
    if a>0:
        for i,(l,p) in enumerate(RUN["red"]): y=48+i*68; on=T["ten"]+.15+i*min(.42,max(.17,(T["end"]-T["ten"]-3)/11)); g=sm(t,on,.6); v=a*e(t,on,.25); text(c,l,390,y+17,46,FG,v,800,"r"); rr(c,415,y-23,560,46,12,"#22335E",v); rr(c,415,y-23,max(12,560*p*g),46,12,TEAL,v); text(c,f"{p*100:.0f}%",1085,y+18,50,TEAL,v*g,900,"r")
        line(c,695,16,695,690,YEL,a*.8,5); stamp(c,560,370,"FAIR",190,YEL,t,T["fair"])
