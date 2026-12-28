"""第四期（统计怎么骗你）的题目画面，约定同 stages.py / stages2.py：st_xxx(c,t,T) 画在 1120×740 的方框里，T 里没有的时刻当作“永不发生”。
所有数字和模拟来自 q04/runs.json（q04/verify.py 算出并断言）；画面里出现的模拟都标了“simulation”。"""
from stages import *
from stages2 import Ev,ev,win,brace,bubble,GRN,SLATE,CELL
from stages3 import eo,big,pop_
R4=json.load(open(os.path.dirname(os.path.abspath(__file__))+"/q04/runs.json")); PUR="#AE82FF"
def box(c,x,y,w,h,s,col,a=1,sz=60,fg=BG,r=20): rr(c,x,y,w,h,r,col,a); text(c,s,x+w/2,y+h/2+sz*.35,sz,fg,a,900)
def tick(c,x,y,s,col,a=1):
    q=skia.Path(); q.moveTo(x-s*.5,y+s*.02); q.lineTo(x-s*.12,y+s*.4); q.lineTo(x+s*.55,y-s*.42); p=P(col,a,s*.24); p.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(q,p)
def cross(c,x,y,s,col,a=1): line(c,x-s*.42,y-s*.42,x+s*.42,y+s*.42,col,a,s*.24); line(c,x-s*.42,y+s*.42,x+s*.42,y-s*.42,col,a,s*.24)
# ---------- 1 腿比平均多 ----------
def walker(c,x,y,s,legs=2,col=TEAL,a=1,ph=0):
    """看得见腿的小人，(x,y) 是脚底；legs：2 两条腿，1 一条腿加一只刀锋假肢，0 坐轮椅，3 只用来划掉"""
    if a<=0: return
    c.save(); c.translate(x,y); c.scale(s,s)
    if legs==0:
        rr(c,-27,-106,40,66,18,col,a); c.drawCircle(-7,-128,17,P(col,a)); line(c,2,-88,32,-66,col,a,10); c.drawCircle(-8,-35,32,P(FG,a,7)); c.drawCircle(-8,-35,5,P(FG,a)); c.drawCircle(43,-11,9,P(FG,a,6)); q=skia.Path(); q.moveTo(-38,-98); q.lineTo(-33,-46); q.lineTo(36,-46); q.lineTo(43,-20); w=P(FG,a,7); w.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(q,w)
    else:
        c.drawCircle(0,-134,17,P(col,a)); rr(c,-21,-114,42,62,19,col,a); k=7*math.sin(ph)
        for d in(-1,1): line(c,d*19,-101,d*30-d*k*.6,-66,col,a,10)
        for i,q in enumerate({1:(-10,),2:(-10,10),3:(-15,0,15)}[legs]): line(c,q,-62,q*(1.25 if legs<3 else 2.1)+(k if i%2 else -k),-7,col,a,14 if legs<3 else 12)
        if legs==1: line(c,10,-62,11+k*.4,-42,col,a,14); q=skia.Path(); q.moveTo(11+k*.4,-38); q.cubicTo(3+k,-22,6+k,-7,25+k,-5); c.drawPath(q,P(FG,a,7))
    c.restore()
def hat(c,x,y,s,a=1): rr(c,x-26*s,y-4*s,52*s,8*s,3*s,"#0B1220",a); rr(c,x-16*s,y-38*s,32*s,38*s,4*s,"#0B1220",a); rr(c,x-16*s,y-14*s,32*s,8*s,1,YEL,a)
@ev
def st_legs(c,t,T):
    a=1-sm(t,T["three"]-.16,.2); r=T["ans"]
    if a>0:
        for i in range(7):
            v=a*e(t,T["q"]+.1+i*.1); d=1-eo((t-T["q"]-.1-i*.1)/.9); on=t>=r+.1+i*.08; walker(c,112+i*149-160*d,470,2.25,2,TEAL if on else CC4[i%4],v,t*6 if d>.02 else math.sin(t*1.3+i)*.3)
            on and arrow(c,112+i*149,148,112+i*149,92,TEAL,a*e(t,r+.1+i*.08,.25),9,22)
        g=a*e(t,T["how"]); n=int(max(0,min(7,(t-T["how"]-.2)*4)))
        [text(c,"2",112+i*149,560,74,FG,a*e(t,T["how"]+.2+i*.25,.2),900) for i in range(7)]
        text(c,"average number of legs: ?",560,680,72,YEL,g*(1-sm(t,r-.05,.15)),900); big(c,"above average",560,690,96,TEAL,t,r+.15,a)
    a=win(t,T["three"],T["avg"])
    if a>0:
        for i,(k,L,s,col) in enumerate((("three",3,"3",SLATE),("some",1,"1",TEAL),("some",0,"0",TEAL))):
            t0=T[k]+(.45 if i==2 else 0); v=a*e(t,t0); x=200+i*360; walker(c,x,520,2.9,L,col,v*(1 if i else 1-.55*sm(t,T["three"]+.9,.3)),t*2 if i<2 else 0); text(c,s,x,665,120,FG if i else RED,v,900)
        cross(c,200,320,250,RED,a*e(t,T["three"]+.9,.25))
    a=win(t,T["avg"],T["one"])
    if a>0:
        for i,(L,s) in enumerate(((2,"× 997"),(1,"× 2"),(0,"× 1"))): v=a*e(t,T["avg"]-.05+i*.14); x=(110,560,860)[i]; walker(c,x,205,1.25,L,SLATE,v); text(c,s,x+50,160,84,FG,v,900,"l")
        text(c,"example: 1,000 people",560,268,44,DIM,a*e(t,T["avg"]+.3),700); big(c,"average: 1.996 legs",560,410,108,YEL,t,T["avg"]+.55,a)
        g=a*e(t,T["avg"]+.9); X=lambda v:120+(v-1.99)/.015*880; line(c,60,590,1060,590,"#5870AD",g,8); [line(c,X(v),574,X(v),606,"#5870AD",g,6) for v in(1.99,1.995,2.0,2.005)]; [text(c,s,X(v),662,46,DIM,g,800) for v,s in((1.99,"1.99"),(2.005,"2.005"))]
        c.drawCircle(X(1.996),590,19,P(YEL,g)); text(c,"1.996",X(1.996)-10,662,54,YEL,g,900,"r"); h=a*e(t,T["you"]); c.drawCircle(X(2),590,24*pop_(t,T["you"]),P(TEAL,h)); text(c,"you: 2",X(2),548,72,TEAL,h,900); text(c,"above average",X(2)+4,665,50,TEAL,h,900)
    a=win(t,T["one"],T["bar"]) if T["bar"]-T["one"]>.5 else 0
    if a>0:   # 平均值 = 平衡点：四个点挤在左边，一个跑到最右，支点跟着跑过所有人
        g=sm(t,T["one"]+.75,.9); D=[170,215,260,305]; f=1060*g+350*(1-g); m=(sum(D)+f)/5; line(c,70,400,1090,400,FG,a,12)
        for i,x in enumerate(D): c.drawCircle(x,372,21,P(TEAL,a*e(t,T["one"]-.05+i*.07)))
        c.drawCircle(f,372-130*math.sin(math.pi*g),21 if g<.02 else 21+13*g,P(RED if g>.02 else TEAL,a*e(t,T["one"]+.25))); poly(c,((m,412),(m-46,490),(m+46,490)),YEL,a*e(t,T["one"]+.1)); text(c,"average",m,560,64,YEL,a*e(t,T["one"]+.1),900); text(c,"one extreme value",1080,250,64,RED,a*e(t,T["one"]+1.35),900,"r")
        text(c,"the balance point moves past everybody else",560,680,46,FG,a*e(t,T["one"]+1.7),800)
    a=win(t,T["bar"],INF)
    if a>0:
        rr(c,20,215,1080,440,26,"#2A1D2E",a); [rr(c,60+i*66,250,(26,34,22,30)[i%4],84,7,("#5E8C6A","#B5533C","#C9A24B","#6C7FB8")[i%4],.9*a) for i in range(12)]; rr(c,50,336,810,9,4,"#6B4A3A",a); u=eo((t-T["bar"]-.45)/1.0)
        for i in range(7): man(c,105+i*112,520,1.55,CC4[i%4],a*e(t,T["bar"]-.1+i*.03)); rr(c,133+i*112,470,20,30,4,"#F2D28B",a)
        rr(c,900,270,150,385,8,"#8C6A4A",a); x=1240-150*u if u<1 else 1090; x=1130-155*u; c.save(); c.clipRect(skia.Rect.MakeXYWH(20,215,1080,440)); man(c,x,640,3.0,YEL,a*u); hat(c,x,640-3*76,1.9,a*u); c.restore(); rr(c,40,508,820,34,8,"#8A5A3C",a); rr(c,56,540,788,100,8,"#5E3B28",a)
        text(c,"the average guest owns",560,64,54,FG,a,800); k=eo((t-T["ten"])/.9); v=50000+(10049500-50000)*k; col=YEL if t>=T["ten"] else FG
        text(c,f"${v:,.0f}",560,178,118,col,a,900); g=a*e(t,T["bar"]+1.2); text(c,"$1 billion",975,262,50,YEL,g*(1-0*k),900); big(c,"everyone else: still $50,000",560,722,66,TEAL,t,T["cent"],a)
CC4=(SLATE,BLUE,RED,GRN)
# ---------- 2 跌一半再涨一半 ----------
def pile(c,x,y,w,n,a=1,col=YEL,h=46,label=True):
    """n 叠钞票（每叠 10 美元），可以有半叠"""
    for i in range(math.ceil(n-1e-6)): k=min(1,n-i); yy=y-(i+1)*(h+4)+4+(1-k)*h; rr(c,x,yy,w,h*k,8,col,a); k==1 and label and (rr(c,x+w/2-34,yy+7,68,h-14,(h-14)/2,BG,.22*a))
@ev
def st_half(c,t,T):
    a=1-sm(t,T["start"]-.16,.2); r=T["ans"]
    if a>0:
        X=[60,130,180,235,290,350,400]; Yy=[205,192,214,198,210,196,205]; u=eo((t-T["q"]-.1)/1.0); pts=list(zip(X,Yy)); line(c,60,205,1060,205,"#4A5C8C",.9*a,3); line(c,60,475,1060,475,"#4A5C8C",.5*a,3)
        q=skia.Path(); q.moveTo(*pts[0]); [q.lineTo(*z) for z in pts[1:max(2,int(u*7+.01))]]; w=P(FG,a,12); w.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(q,w); text(c,"$100",60,150,72,FG,a,900,"l")
        g=sm(t,T["fall"]+.2,.7); g>0 and line(c,400,205,400+190*g,205+270*g,RED,a,13); text(c,"−50%",410,400,92,RED,a*e(t,T["fall"]+.6),900,"r")
        g=sm(t,T["rise"]+.2,.7); R=t>=r; m=sm(t,r-.05,.5); y1=340; ye=(300+70*math.sin(t*3.4))*(1-m)+y1*m; g>0 and line(c,590,475,590+270*g,475+(ye-475)*g,GRN,a,13); text(c,"+50%",790,560,92,GRN,a*e(t,T["rise"]+.6),900)
        h=a*e(t,T["where"]); c.drawCircle(935,ye,62*pop_(t,T["where"]),P(YEL if not R else TEAL,h*(1-m))); text(c,"?",935,ye+34,96,BG,h*(1-m),900); text(c,"now",935,680,66,YEL,h*(1-m),900); big(c,"$75",970,y1+34,120,TEAL,t,r,a); text(c,"25% down",930,690,84,TEAL,a*e(t,r+.3),900)
    a=win(t,T["start"],T["same"])
    if a>0:
        l,f,wn,so=T["lose"],T["fifty"],T["win"],T["so"]; x,y,w=70,650,300; line(c,40,y+6,430,y+6,"#5870AD",a,6); pile(c,x,y,w,5,a); g=sm(t,l+.1,.6)
        o=a*(1-sm(t,l+.75,.4)); c.save(); c.translate(560*g,120*g*g-250); pile(c,x,y,w,5,o,RED if t>l else YEL); c.restore(); line(c,40,150,430,150,DIM,a*e(t,l+.4),3); text(c,"$100",230,120,60,FG if t<l+.4 else DIM,a,900)
        k=sm(t,T["t25"]-.25,.5); k>0 and (c.save(),c.translate(0,-250-190*(1-k)),pile(c,x,y,w,2.5,a*min(1,k*3),GRN),c.restore()); g=a*win(t,T["of"],T["t25"]+.1); rr(c,x-14,y-250-2,w+28,128,14,GRN,g,7)
        big(c,"$100",780,170,130,FG,t,T["start"],a*(1-sm(t,l,.2))); text(c,"lose 50% of $100",780,130,62,RED,a*win(t,l+.2,wn),900); text(c,"− $50",780,240,120,RED,a*win(t,l+.35,wn),900); big(c,"$50 left",780,430,110,FG,t,f,a*(1-sm(t,wn-.1,.2)))
        text(c,"win 50% of $50",780,130,62,GRN,a*win(t,wn,so),900); text(c,"= half of what's left",780,215,54,FG,a*win(t,T["of"]+.2,so),800); big(c,"+ $25",780,380,130,GRN,t,T["t25"],a*(1-sm(t,so-.1,.2))); big(c,"$75",780,360,230,TEAL,t,so+.5,a); text(c,"not $100",780,470,72,DIM,a*e(t,so+.9),900)
    a=win(t,T["same"],T["back"]) if T["back"]-T["same"]>.5 else 0
    if a>0:
        for i,(x,s,n,l,d,col,k) in enumerate(((90,460,"$100","50% of it","$50",RED,0),(720,325,"$50","50% of it","$25",GRN,.35))):
            v=a*e(t,T["same"]-.05+k); y=560; rr(c,x,y-s,s,s,18,YEL,v); rr(c,x,y-s/2,s,s/2,18,col,v*e(t,T["same"]+.35+k)); text(c,n,x+s/2,y-s*.67,96 if i==0 else 78,BG,v,900); text(c,d,x+s/2,y-s*.16,96 if i==0 else 78,BG,v*e(t,T["same"]+.35+k),900)
        text(c,"same 50%, smaller pile",560,682,76,FG,a*e(t,T["same"]+.9),900)
    a=win(t,T["back"],T["ask"])
    if a>0:
        x,y,w=90,650,300; line(c,60,y+6,430,y+6,"#5870AD",a,6); pile(c,x,y,w,5,a); g=sm(t,T["back"]+.7,.8); [rr(c,x,y-(6+i)*50+4,w,46,8,GRN,a*min(1,max(0,g*5-i))) for i in range(5)]; line(c,60,146,430,146,DIM,a,3); text(c,"$100",240,118,60,DIM,a,900)
        text(c,"from $50 to $100",780,250,68,FG,a*e(t,T["back"]+.3),900); big(c,"+ 100%",780,430,190,GRN,t,T["back"]+1.35,a)
    a=win(t,T["ask"],INF)
    if a>0:
        for i,(s,col,y) in enumerate((("PROFITS UP 50%!",GRN,140),("PRICES DOWN 20%!",RED,290),("RISK DOUBLED!",YEL,440))): v=a*e(t,T["ask"]-.05+i*.22); c.save(); c.translate(560,y); c.rotate((-3,2,-2)[i]); rr(c,-430,-62,860,118,12,"#F3EFE2",v*(1-.55*sm(t,T["what"]-.1,.2))); text(c,s,0,28,78,BG,v*(1-.4*sm(t,T["what"]-.1,.2)),900); c.restore()
        big(c,"percent of WHAT?",560,668,114,YEL,t,T["what"],a)
# ---------- 3 飞机上的弹孔 ----------
_B=R4["bomb"]; _SH=_B["shape"]
def plane(c,x,y,s,a=1,col="#41568C",eng="#5A70A8",glass="#9CC4F5",t=None):
    """俯视的轰炸机，形状就是模拟用的多边形；(x,y) 是左上角，原图 1000×700"""
    if a<=0: return
    c.save(); c.translate(x,y); c.scale(s,s); c.saveLayerAlpha(None,int(255*min(1,a))) if a<1 else None
    def pg(p,k,w=12): q=skia.Path(); q.moveTo(*p[0]); [q.lineTo(*z) for z in p[1:]]; q.close(); c.drawPath(q,P(k)); z=P(k,1,w); z.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(q,z)
    [pg(p,col) for p in _SH["wings"]+_SH["tails"]]; pg(_SH["fus"],col,16)
    for ex,ey,w,h in _SH["eng"]:
        rr(c,ex,ey,w,h,22,eng); 
        if t is not None: c.drawOval(skia.Rect.MakeLTRB(ex+w/2-52,ey-9,ex+w/2+52,ey+5),P(FG,.22)); line(c,ex+w/2-46*math.cos(t*31),ey-2,ex+w/2+46*math.cos(t*31),ey-2,FG,.7,5)
    rr(c,486,60,28,62,13,glass); rr(c,489,300,22,30,9,glass,.8); c.drawCircle(500,24,11,P(glass,.9)); a<1 and c.restore(); c.restore()
def holes(c,x,y,s,H,col,a=1,r=9):
    for hx,hy in H: c.drawCircle(x+hx*s,y+hy*s,r,P("#0B1220",a)); c.drawCircle(x+hx*s,y+hy*s,r*.72,P(col,a))
def shield(c,x,y,s,col,a=1,ink=BG,q="+"):
    if a<=0: return
    c.save(); c.translate(x,y); c.scale(s,s); p=skia.Path(); p.moveTo(0,-60); p.cubicTo(22,-44,36,-42,52,-42); p.cubicTo(54,10,34,44,0,64); p.cubicTo(-34,44,-54,10,-52,-42); p.cubicTo(-36,-42,-22,-44,0,-60); p.close(); c.drawPath(p,P(col,a)); c.drawPath(p,P(BG,a,5)); text(c,q,0,26,78,ink,a,900); c.restore()
def _part(x,y): return "eng" if any(a<=x<=a+w and b<=y<=b+h for a,b,w,h in _SH["eng"]) else "tail" if y>560 else "body" if 465<x<535 else "wings"
_BK=[(x,y) for x,y,E,l in _B["all"] if not l]; _LS=[(x,y) for x,y,E,l in _B["all"] if l]
@ev
def st_bomber(c,t,T):
    X0,Y0,K=60,6,1.0
    a=1-sm(t,T["but"]-.16,.2); r=T["ans"]
    if a>0:
        u=eo((t-T["q"]-.05)/1.2); y=Y0+500*(1-u)*(1 if u<1 else 0)+3*math.sin(t*1.7); plane(c,X0,y,K,a*min(1,u*2),t=t)
        for p,k in (("wings","wings"),("body","body"),("tail","tail"),("eng","eng")):
            H=[z for z in _BK if _part(*z)==p]; n=sum(t>T[k]-.05+i*.55/max(1,len(H)) for i in range(len(H))); holes(c,X0,y,K,H[:n],YEL,a)
        g=a*e(t,T["eng"]-.05)*(1-sm(t,r-.05,.15)); [rr(c,X0+x-9,y+yy-9,w+18,h+18,28,FG,g*(.6+.4*math.sin(t*6)),5) for x,yy,w,h in _SH["eng"]]
        [shield(c,X0+x+w/2,y+yy+h/2,1.15*pop_(t,r+.05+i*.1),TEAL,a*(1-sm(t,T["avoid"]-.1,.25))) for i,(x,yy,w,h) in enumerate(_SH["eng"])]
        h=a*e(t,T["avoid"]); n=int(len(_LS)*min(1,max(0,t-T["avoid"])/1.0)); holes(c,X0,y,K,_LS[:n],RED,h)
        text(c,"armor?",1110,650,84,YEL,a*e(t,T["armor"])*(1-sm(t,r-.05,.15)),900,"r"); text(c,"armor here",1112,650,60,TEAL,a*win(t,r+.1,T["avoid"]-.05),900,"r"); text(c,"every hit",1110,650,80,RED,h,900,"r"); text(c,"simulation",40,700,40,DIM,a*e(t,T["home"]),700,"l")
    a=win(t,T["but"],T["miss"])
    if a>0:
        f=T["but"]+.75
        for i,l in enumerate(_B["lost"]):
            x,y=14+i%10*110,14+i//10*61; v=a*e(t,T["but"]-.1+i*.004); g=sm(t,f+(i*37%100)*.007,.55) if l else 0
            if g<1: c.save(); c.translate(x+39,y+27+190*g*g); c.rotate((38 if i%2 else -38)*g); plane(c,-39,-27,.078,v*(1-g),RED if g>0 else "#8FA6DA",RED if g>0 else "#8FA6DA"); c.restore()
        n=sum(_B["lost"]); big(c,f"{_B['n']-n} came home",300,690,84,TEAL,t,f+.75,a); big(c,f"{n} did not",840,690,84,RED,t,f+.95,a)
    a=win(t,T["miss"],T["wald"])
    if a>0:
        k=.53
        for i,(H,col,s,x,q) in enumerate(((_BK,YEL,"what you see",12,TEAL),(_LS,RED,"what's missing",578,RED))): v=a*e(t,T["miss"]-.1+i*.3); plane(c,x,120,k,v,"#41568C" if i==0 else "#4B3A55","#5A70A8" if i==0 else "#6B4A66"); holes(c,x,120,k,H,col,v,6.2); text(c,s,x+265,70,62,col,v,900)
        [rr(c,578+(x-9)*k,120+(yy-9)*k,(w+18)*k,(h+18)*k,16,FG,a*win(t,T["miss"]+.7,T["hole"])*(.6+.4*math.sin(t*6)),4) for x,yy,w,h in _SH["eng"]]
        g=a*e(t,T["hole"]); arrow(c,150,590,210,470,YEL,g,8,22); text(c,"a hole here means:",30,650,54,FG,g,800,"l"); text(c,"it can take this hit",30,718,62,YEL,a*e(t,T["hole"]+.5),900,"l")
    a=win(t,T["wald"],T["every"]) if T["every"]-T["wald"]>.5 else 0
    if a>0:
        c.save(); c.translate(560,340); z=1+.018*(t-T["wald"]); c.scale(z,z); c.rotate(-2.5+.35*(t-T["wald"])); rr(c,-430,-300,860,610,8,"#F1EAD6",a); text(c,"MEMORANDUM",0,-215,50,"#8A7F66",a,800); line(c,-370,-185,370,-185,"#8A7F66",a,3)
        for i,s in enumerate(("A Method of Estimating","Plane Vulnerability","Based on Damage","of Survivors")): text(c,s,0,-100+i*78,66,BG,a*e(t,T["wald"]+.05+i*.1),900)
        text(c,"Abraham Wald, 1943",0,258,54,"#6B6350",a*e(t,T["wald"]+.5),800); c.restore()
    a=win(t,T["every"],INF)
    if a>0:
        b=sm(t,T["others"]-.1,.4)
        for i in range(48):
            q,w=i%12,i//12; x,y=70+q*89,190+w*138; star=(q,w)==(5,1); v=a*e(t,T["every"]-.05+(abs(q-5)+abs(w-2))*.05); on=star and t>=T["drop"]; man(c,x,y,1.4,YEL if on else SLATE,v*(1 if star or t<T["drop"] else .5))
        g=a*pop_(t,T["book"]-.15)*(1); 
        if g>0: c.save(); c.translate(560,350); c.scale(g,g); c.rotate(-4); rr(c,-190,-255,380,510,14,"#C9423A",1); rr(c,-190,-255,30,510,10,"#97302A",1); [text(c,s,14,-150+j*70,z,"#FFE9B0",1,900) for j,(s,z) in enumerate((("DROP OUT,",62),("GET RICH",66)))]; man(c,14,120,2.0,YEL); hat(c,14,120-2*78,1.25); text(c,"BESTSELLER",14,205,46,FG,1,900); c.restore()
        text(c,"no book, no story",560,715,72,FG,a*e(t,T["others"]+.1),900)
# ---------- 4 肾结石的两种疗法 ----------
_ST=(("small stones",(81,87),(234,270)),("large stones",(192,263),(55,80)),("everyone",(273,350),(289,350)))
@ev
def st_stones(c,t,T):
    a=1-sm(t,T["how"]-.16,.2); r=T["ans"]
    if a>0:
        for i,(s,col) in enumerate((("Blue",BLUE),("Yellow",YEL))): v=a*e(t,T["two"]-.05+i*.15); box(c,430+i*350,20,320,100,s,col,v,68)
        for j,(s,B,Y) in enumerate(_ST):
            y=150+j*196; k=("small","large","all")[j]; v=a*e(t,T[k]-.05); s0=T[("s","l","t")[j]]; w0=T[("s1","l1","t1")[j]]; num=t>=s0
            if j==2: line(c,30,y-12,1090,y-12,"#5870AD",v,5)
            text(c,s if j<2 else "all patients",395,y+104,54 if j<2 else 58,FG,v,900,"r")
            for i,(n,d) in enumerate((B,Y)):
                x=430+i*350; wn=(i==0)==(j<2); hot=wn and t>=w0; rr(c,x,y+8,320,160,20,(BLUE,YEL)[i] if hot else "#22335E",v); hot or rr(c,x,y+8,320,160,20,(BLUE,YEL)[i],v*.7,4)
                if num: p=100*n/d; big(c,f"{p:.0f}%",x+160,y+124,110,BG if hot else FG,t,s0+.15+i*.75,a)
                elif j<2: wn and t>=T[k]+.3 and (tick(c,x+58,y+88,56*pop_(t,T[k]+.3),GRN,v),text(c,"better",x+200,y+108,60,FG,v*e(t,T[k]+.3),900))
                else: text(c,"?",x+160,y+128,120,YEL if t>=T["which"] else FG,v*(1 if t<r else 0),900); t>=r and i==1 and (tick(c,x+54,y+88,56*pop_(t,r),TEAL,v),text(c,"better!",x+198,y+107,58,TEAL,v*e(t,r),900))
    a=win(t,T["how"],T["name"])
    if a>0:
        for i,(s,col,sm_,lg) in enumerate((("Blue",BLUE,87,263),("Yellow",YEL,270,80))):
            x=30+i*570; box(c,x,10,500,84,s+": 350 patients",col,a*e(t,T["how"]-.05+i*.12),46); g=a*e(t,T["how"]+.1+i*.12)
            for k in range(350):
                q,w=k%25,k//25; L=k<lg; hh=e(t,T["hard" if L else "easy"],.3) if t>=T["hard"] else 0; X,Y=x+14+q*19.7,122+w*33+8; v=g*(1 if t<T["hard"] else (.35+.65*hh) if L or t>=T["easy"] else .35)
                if L: c.drawCircle(X,Y,9,P(RED,v))
                else: c.drawCircle(X,Y,5,P(GRN,v))
            text(c,f"{lg} hard cases",x+250,655,62,RED,a*e(t,T["hard"]+.1),900); text(c,f"{sm_} easy ones",x+250,727,62,GRN,a*e(t,T["easy"]+.1),900)
    a=win(t,T["name"],INF)
    if a>0:
        text(c,"Simpson's paradox",560,150,110,YEL,a,900)
        for i,(l,b,y) in enumerate((("small",93,87),("large",73,69),("together",78,83))): v=a*e(t,T["name"]+.35+i*.3); yy=260+i*158; text(c,l,330,yy+80,66,FG,v,900,"r"); box(c,370,yy,320,124,f"{b}%",BLUE if b>y else "#22335E",v,84,BG if b>y else DIM); box(c,720,yy,320,124,f"{y}%",YEL if y>b else "#22335E",v,84,BG if y>b else DIM)
# ---------- 5 二十颗糖丸 ----------
HUE=("#FF6B5E","#FFC83D","#57C785","#5AA9FF","#AE82FF","#FF9BD2","#3FD0B6","#F59E4C","#9BD25F","#7C93D6")
def pill(c,x,y,s,col,a=1,deg=-32):
    if a<=0: return
    c.save(); c.translate(x,y); c.rotate(deg); c.scale(s,s); rr(c,-50,-22,100,44,22,FG,a); c.save(); c.clipRect(skia.Rect.MakeLTRB(-54,-30,0,30)); rr(c,-50,-22,100,44,22,col,a); c.restore(); rr(c,-36,-14,66,9,4.5,"#FFFFFF",.4*a); c.restore()
def cube(c,x,y,s,a=1,deg=0): c.save(); c.translate(x,y); c.rotate(deg); rr(c,-s/2,-s/2,s,s,s*.14,"#FFFFFF",a); rr(c,-s/2,s*.22,s,s*.28,s*.12,"#CFD8EE",a); [c.drawCircle(((i*37)%11/11-.45)*s*.8,((i*53)%13/13-.5)*s*.6,s*.03,P("#AEBBD8",a)) for i in range(9)]; c.restore()
def paper(c,x,y,w,h,name,a=1,deg=0):
    """报纸头版的底子；接着在同一坐标系里画（原点在中心）"""
    c.save(); c.translate(x,y); c.rotate(deg); rr(c,-w/2+10,-h/2+12,w,h,6,"#000000",.35*a); rr(c,-w/2,-h/2,w,h,6,"#F3EFE2",a); text(c,name,0,-h/2+62,46,BG,a,900); line(c,-w/2+30,-h/2+82,w/2-30,-h/2+82,BG,a,4)
def column(c,x,y,w,n,a=1): [rr(c,x,y+i*22,w*(1 if i<n-1 else .6),9,4,"#C3BCA9",a) for i in range(n)]
@ev
def st_pills(c,t,T):
    XY=[(140+i%5*210,88+i//5*140) for i in range(20)]
    a=1-sm(t,T["safe"]-.16,.2); r=T["ans"]
    if a>0:
        for i,(x,y) in enumerate(XY):
            v=a*pop_(t,T["q"]+.1+i*.035); s=sm(t,T["sugar"]+.35+i*.03,.3); m=win(t,T["sugar"],T["false"]+.1+i*.03) if t<T["false"]+.9 else 0; z=s*m if t>T["sugar"] else 0
            if t<r: pill(c,x,y,1.28,HUE[i%10],v*(1-z)); z>0 and cube(c,x,y,86*(.6+.4*z),a*z,(i*31)%24-12)
            else: hot=i==12; k=1+.22*max(0,math.sin((t-r)*9))*math.exp(-(t-r)*1.6) if hot else 1; hot and c.drawCircle(x,y,88*k,P(RED,a*.35*(1+math.sin(t*9))/2+.15*a)); pill(c,x,y,1.28*k,HUE[i%10] if hot else "#4A5C8C",a*(1 if hot else .75))
        text(c,'"makes you smarter"',560,690,70,FG,a*win(t,T["test"]+.3,T["sugar"]),800); text(c,"all of them: just sugar",560,690,76,FG,a*win(t,T["sugar"]+.3,T["false"]),900); text(c,"each test: 5% false alarm",560,690,72,RED,a*win(t,T["false"],T["how"]),900); text(c,"at least one false alarm?",560,690,76,YEL,a*win(t,T["how"],r+.05),900); big(c,'it "works"!',560,690,96,RED,t,r+.15,a)
    a=win(t,T["safe"],T["now"]) if T["now"]-T["safe"]>.5 else 0
    if a>0:
        text(c,"one test",560,60,66,FG,a,900)
        for i in range(100): red=i in(23,38,57,71,94); v=a*e(t,T["safe"]-.05+i*.006); X,Y=196+i%20*38.5,130+i//20*72; c.drawCircle(X,Y,15 if not red else 15+5*win(t,T["quiet"]+.4,INF),P(RED if red and t>T["quiet"]-.1 else CELL if t<T["quiet"]-.1 else "#5870AD",v))
        text(c,"95 quiet",270,610,84,SLATE,a*e(t,T["quiet"]),900); text(c,"5 false alarms",790,610,84,RED,a*e(t,T["quiet"]+.5),900)
    a=win(t,T["now"],T["so"])
    if a>0:   # 全部安静的概率：每多测一次乘 0.95
        text(c,"chance that ALL tests stay quiet",560,54,58,FG,a,900); n=1+19*min(1,max(0,t-T["now"]-.35)/max(1,T["t36"]-T["now"]-.5)); line(c,40,560,1080,560,"#5870AD",a,5)
        for i in range(20):
            on=i<int(n+1e-6); p=.95**(i+1); h=440*p; x=48+i*51.6; last=i==19 and t>=T["t36"]-.1; rr(c,x,560-h,42,h,8,TEAL if last else SLATE,a*(1 if on else 0)); pill(c,x+21,600,.42,HUE[i%10],a*(1 if on else .3))
        k=int(n+1e-6); text(c,f"{k} test{'s' if k>1 else ''}: {95*.95**(k-1):.0f}%",560,708,84,YEL if t<T["t36"] else TEAL,a,900)
        g=a*e(t,T["t36"]+.55); rr(c,360,96,720,92,20,BG,.85*g); text(c,"64%: at least one alarm",720,164,62,RED,g,900)
    a=win(t,T["so"],T["head"])
    if a>0:
        for i,(x,y) in enumerate(XY):
            hot=i==12; u=e(t,T["lucky"],.35); yy=y-26*abs(math.sin((t-T["lucky"])*5))*u if hot else y; hot and c.drawCircle(x,yy,96*u,P(YEL,.28*a)); pill(c,x,yy,1.28*(1+.35*u if hot else 1),HUE[i%10] if hot or u<.5 else "#4A5C8C",a*(1 if hot else 1-.45*u))
        text(c,"pure luck",560,690,96,YEL,a*e(t,T["lucky"]+.1),900)
    a=win(t,T["head"],INF)
    if a>0:
        o=sm(t,T["other"]-.15,.5); x=560-255*o; paper(c,x,330,560,600,"THE DAILY NEWS",a*e(t,T["head"]-.05),-2.5); text(c,"SMART PILL",0,-128,84,BG,a,900); text(c,"WORKS!",0,-30,110,"#C9423A",a,900); pill(c,-120,110,1.9,HUE[2],a,-25); column(c,20,50,220,6,a); column(c,-240,212,480,3,a); c.restore()
        if o>0:
            for i in range(19): v=a*e(t,T["other"]+.35+i*.03,.25); pill(c,690+i%5*92,140+i//5*92,.78,"#4A5C8C",v*.85)
            [text(c,q,870,yy,62,DIM,a*e(t,T["other"]+.5),900) for q,yy in(("19 others:",560),("no headline",640))]
# ---------- 6 表扬和训斥 ----------
def jet(c,x,y,s,deg=0,col=FG,a=1):
    c.save(); c.translate(x,y); c.rotate(deg); c.scale(s,s); rr(c,-46,-11,92,22,11,col,a); poly(c,((46,-11),(66,2),(46,11)),col,a); poly(c,((-44,-8),(-58,-36),(-34,-8)),col,a); poly(c,((6,0),(-26,30),(-8,2)),"#9FB4E6",a); rr(c,14,-15,22,12,6,BLUE,a); c.restore()
def flight(c,x,y,w,good,u,col,a=1):
    """一次飞行：好的是一个干净的大圈，差的歪歪扭扭；u 0→1"""
    if a<=0 or u<=0: return
    def f(z):
        if good: th=2*math.pi*min(1,max(0,(z-.3)/.4)); return x+w*(z if z<.3 else .3+(z-.7) if z>.7 else .3)+(.21*w*math.sin(th) if .3<z<.7 else 0)+w*.2*(z>.7)*0,y-.21*w*(1-math.cos(th))*(.3<z<.7)
        return x+w*.6*z,y-70+62*math.sin(z*11)*math.exp(-z*.2)+26*math.sin(z*23+1)
    n=max(2,int(60*u)); q=skia.Path(); q.moveTo(*f(0)); [q.lineTo(*f(u*i/n)) for i in range(1,n+1)]; k=P(col,.75*a,7); k.setPathEffect(skia.DashPathEffect.Make([16,13],0)); c.drawPath(q,k); (x1,y1),(x2,y2)=f(max(0,u-.015)),f(u); jet(c,x2,y2,.9,math.degrees(math.atan2(y2-y1,x2-x1)),col,a)
_D=R4["dice"]
def _stack(V):
    n={}; out=[]
    for v in V: out.append((v,n.get(v,0))); n[v]=n.get(v,0)+1
    return out
_SA,_SB=_stack(_D["a"]),_stack(_D["b"])
@ev
def st_praise(c,t,T):
    a=1-sm(t,T["perfect"]-.16,.2); r=T["ans"]
    if a>0:
        dim=1-.6*sm(t,r,.3)
        for i,(k,s,col,y,good) in enumerate((("praise","Perfect!",TEAL,300,True),("yell","TERRIBLE!",RED,640,False))):
            v=a*dim*e(t,T["q"]+.15 if i==0 else T["yell"]-.5); b=a*dim*pop_(t,T[k]); man(c,82,y,1.9,SLATE,v); b>0 and bubble(c,14,y-262,300,100,s,min(1,b),88,49,col)
            flight(c,340,y-10,430,good,eo((t-(T["q"]+.3 if i==0 else T["yell"]-.5))/1.5),FG,v); n=T[k]+1.0; g=a*dim*e(t,n); arrow(c,672,y-60,738,y-60,DIM,g,8,20); flight(c,765,y-10,430,not good,eo((t-n-.1)/1.3),RED if good else GRN,g); text(c,"next time: worse" if good else "next time: better",880,y+52,54,RED if good else GRN,a*dim*e(t,n+.4),900)
        stamp(c,560,370,"PROVES NOTHING",104,YEL,t,r+.1,-5,a)
    a=win(t,T["perfect"],T["dice"])
    if a>0:   # 技术不变，运气每次重抽
        Y=590; line(c,40,Y,1080,Y,"#5870AD",a,6); S0=270; line(c,40,Y-S0,1080,Y-S0,DIM,.6*a,3)
        for i,(k,x,L,col) in enumerate((("perfect",70,150,GRN),("gone",300,16,GRN),("terrible",620,-150,RED),("too",850,-16,RED))):
            g=eo((t-T[k])/.5); v=a*min(1,g*3)
            if g<=0: continue
            rr(c,x,Y-S0*g,200,S0*g,10,SLATE,v); text(c,"skill",x+100,Y-60,62,BG,v*g,900); l=eo((t-T[k]-.45)/.5)
            if L>0: rr(c,x,Y-S0-L*l,200,L*l,8,col,v*(l>0)); L>99 and text(c,"luck",x+100,Y-S0-L/2+20,62,BG,v*l,900)
            else: rr(c,x,Y-S0,200,-L*l,8,"#1A2442",v*(l>0)); l>0 and rr(c,x+3,Y-S0+3,194,max(1,-L*l-6),8,col,v*l,6); -L>99 and [text(c,z,x+100,Y-S0-L/2+dy,54,col,v*l,900) for z,dy in(("bad",-6),("luck",46))]
            text(c,("first","next","first","next")[i],x+100,Y+62,54,FG if i%2==0 else YEL,v,800)
        for x,s,k,col in((285,"worse","gone",RED),(835,"better","too",GRN)): text(c,s,x,100,84,col,a*e(t,T[k]+.7),900)
    a=win(t,T["dice"],T["word"])
    if a>0:
        u=sm(t,T["again"]+.1,1.0); X=lambda v:92+(v-2)*93.6; line(c,40,640,1080,640,"#5870AD",a,5); [text(c,str(v),X(v),700,50,DIM,a,800) for v in range(2,13)]; B,Wt=set(_D["best"]),set(_D["worst"])
        for i in range(100):
            (v1,h1),(v2,h2)=_SA[i],_SB[i]; y1,y2=618-h1*25.5,618-h2*25.5; k=min(1,max(0,(t-T["dice"]-.1-i*.012)/.4)); x=X(v1)+(X(v2)-X(v1))*u; y=y1+(y2-y1)*u-120*math.sin(math.pi*u)*(.5+.5*((i*37)%10)/10); y=y-(1-eo(k))*160; b,w=i in B and t>=T["best"],i in Wt and t>=T["worst"]; c.drawCircle(x,y,12.5 if not(b or w) else 14,P(TEAL if b else RED if w else "#5870AD",a*k))
        m=lambda V,I:sum(V[i] for i in I)/len(I); A1,B1,A2,B2=m(_D["a"],_D["best"]),m(_D["b"],_D["best"]),m(_D["a"],_D["worst"]),m(_D["b"],_D["worst"])
        g=a*e(t,T["best"]); text(c,"ten best",1080,60,54,TEAL,g,900,"r"); text(c,f"{A1:.1f}"+(f" → {B1:.1f}" if t>=T["bw"] else ""),1080,142,88,TEAL,g,900,"r"); g=a*e(t,T["worst"]); text(c,"ten worst",40,60,54,RED,g,900,"l"); text(c,f"{A2:.1f}"+(f" → {B2:.1f}" if t>=T["wb"] else ""),40,142,88,RED,g,900,"l")
    a=win(t,T["word"],INF)
    if a>0:
        for i,(x,n) in enumerate(((350,6),(770,1))): v=a*pop_(t,T["word"]-.1+i*.12); d=5*math.sin(t*3+i*2); die(c,x,400,250,n,v,d); c.save(); c.translate(x,400); c.rotate(d); c.drawArc(skia.Rect.MakeLTRB(-150,-205,150,95),185,170,False,P(RED,v,20)); rr(c,-176,-60,52,130,24,RED,v); rr(c,124,-60,52,130,24,RED,v); c.restore()
        text(c,"dice don't listen",560,680,92,YEL,a*e(t,T["word"]+.3),900)
# ---------- 7 五十个选民 ----------
_M={k:{tuple(z):i for i,g in enumerate(v) for z in g} for k,v in R4["maps"].items()}
def cells(c,x0,y0,s,a=1,dim=None,app=None):
    """10×5 个选民，上面两行紫；dim(x,y) 返回这一格的亮度，app(i) 是每格出现的程度"""
    for y in range(5):
        for x in range(10): k=app(x+y*10) if app else 1; v=a*min(1,k)*(dim(x,y) if dim else 1); X,Y=x0+x*s,y0+y*s; z=s*.42*min(1.1,k); rr(c,X+s/2-z,Y+s/2-z,2*z,2*z,s*.13,PUR if y<2 else YEL,v); man(c,X+s/2,Y+s*.79,s/150,BG,.5*v)
def cuts(c,x0,y0,s,m,a=1,k=.16):
    """选区边界"""
    if a<=0: return
    M_=_M[m]; q=skia.Path(); L=lambda x1,y1,x2,y2:(q.moveTo(x0+x1*s,y0+y1*s),q.lineTo(x0+x2*s,y0+y2*s))
    for (x,y),i in M_.items():
        if M_.get((x+1,y),-1)!=i: L(x+1,y,x+1,y+1)
        if M_.get((x,y+1),-1)!=i: L(x,y+1,x+1,y+1)
        if x==0: L(0,y,0,y+1)
        if y==0: L(x,0,x+1,0)
    c.drawPath(q,P(BG,a,s*(k+.07))); c.drawPath(q,P(FG,a,s*k))
def votes(c,t,x0,y0,s,m): cells(c,x0,y0,s); cuts(c,x0,y0,s,m)
def seats(c,t,m,t0,a,y=488,order=(0,1,2,3,4)):
    """每个选区一块牌子：赢家的颜色和比分"""
    for j,i in enumerate(order):
        p=sum(1 for (x,yy),k in _M[m].items() if k==i and yy<2); w=PUR if p>5 else YEL; T0=t0[i] if isinstance(t0,(list,tuple)) else t0+j*.1; g=pop_(t,T0); x=120+j*180; g>0 and (c.save(),c.translate(x+80,y+50),c.scale(g,g),box(c,-80,-50,160,100,f"{max(p,10-p)} : {min(p,10-p)}",w,a,60),c.restore())
def total(c,p,a,y=690): text(c,f"purple {p}",330,y,88,PUR,a,900); text(c,f"yellow {5-p}",790,y,88,YEL,a,900)
def salamander(c,x,y,s,a=1):
    """1812 年漫画的意思：一个选区长得像蝾螈，自己画的，不是原画"""
    c.save(); c.translate(x,y); c.scale(s,s); q=skia.Path(); q.moveTo(-150,60); q.cubicTo(-120,-40,-60,-70,0,-60); q.cubicTo(60,-50,70,-110,120,-120); q.cubicTo(170,-128,190,-92,168,-70); q.cubicTo(140,-50,120,-40,104,-6); q.cubicTo(84,40,30,40,-20,36); q.cubicTo(-70,34,-96,60,-110,96); q.cubicTo(-124,130,-190,140,-214,104); q.cubicTo(-190,112,-160,100,-150,60); q.close()
    I="#5B4A2E"
    for x1,y1,x2,y2,d in((-60,26,-84,84,1),(48,30,70,88,1),(-40,-60,-62,-112,-1),(40,-60,30,-116,-1)):
        line(c,x1,y1,x2,y2,I,a,20); [line(c,x2,y2,x2+k*17,y2+d*24,I,a,7) for k in(-1,0,1)]
    c.drawPath(q,P("#A9B87A",a)); w=P(I,a,8); w.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(q,w); [line(c,x1,y1,x2,y2,I,.55*a,4) for x1,y1,x2,y2 in((-96,-26,-70,42),(-36,-60,-24,36),(30,-58,26,40),(84,-94,96,8))]; c.drawCircle(150,-96,8,P(I,a)); line(c,176,-76,214,-66,"#C9423A",a,6); line(c,214,-66,230,-76,"#C9423A",a,5); line(c,214,-66,228,-54,"#C9423A",a,5); c.restore()
@ev
def st_votes(c,t,T):
    s,x0,y0=88,120,20; r=T["ans"]; W0=T["gerry"]
    a=1-sm(t,W0-.16,.2)
    if a>0:
        ap=lambda i:pop_(t,(T["thirty"] if i>=20 else T["twenty"])-.05+(i-20 if i>=20 else i)*.018) if t<T["split"] else 1
        if t<T["split"]-.05:
            for i in range(50): k=pop_(t,T["q"]+.05+i*.012); X,Y=x0+i%10*s,y0+i//10*s; k>0 and rr(c,X+s/2-s*.44*min(1.1,k),Y+s/2-s*.44*min(1.1,k),s*.88*min(1.1,k),s*.88*min(1.1,k),s*.15,CELL,a)
        L,Wn,pk,W1=T["lose"],T["winn"],T["pack"],T["watch"]; f=sm(t,pk,.3)*(1-sm(t,Wn-.1,.25)); g=sm(t,Wn-.1,.25)*(1-sm(t,T["nobody"]-.1,.25))
        cells(c,x0,y0,s,a,(lambda x,y:1-.78*(f if _M["purple"][(x,y)]<3 else g)) if f+g>0 else None,ap); q0=a*(1-sm(t,T["rows"]-.1,.2))
        text(c,"30 yellow",330,650,92,YEL,q0*win(t,T["thirty"],T["split"]),900); text(c,"20 purple",790,650,92,PUR,q0*win(t,T["twenty"],T["split"]),900)
        for j in range(5): k=pop_(t,T["split"]+.1+j*.12)*(1-sm(t,T["rows"]-.1,.15)); k>0 and (rr(c,120+j*180,488,160*min(1,k),100,20,"#22335E",q0),rr(c,120+j*180,488,160*min(1,k),100,20,"#5870AD",q0,4),text(c,"?" if t<r else "",200+j*180,558,64,FG,q0,900))
        text(c,"5 districts, 10 voters each",560,690,68,FG,q0*win(t,T["split"]+.2,T["how"]-.1),900); text(c,"purple wins how many?",560,690,76,PUR,q0*win(t,T["how"]+.12,r+.05),900); big(c,"purple wins 3 of 5",560,690,92,PUR,t,r+.05,q0)
        for m,k0,k1,p,ts in (("rows",T["rows"],T["cols"],2,T["r2"]),("cols",T["cols"],T["watch"],0,T["c0"])):
            v=a*win(t,k0+.1,k1+.15); cuts(c,x0,y0,s,m,v); v>0 and (seats(c,t,m,ts-.35,v),total(c,p,v*e(t,ts+.1)))
        v=a*win(t,W1+.15,INF)
        if v>0:
            lx=1+.45*math.sin((t-T["lines"])*8)*e(t,T["lines"]) if t>=T["lines"] else 1; cuts(c,x0,y0,s,"purple",v*sm(t,W1+.2,.6),.16*lx); seats(c,t,"purple",[Wn+.1,Wn+.25,Wn+.4,L+.1,L+.35],v); total(c,3,v*win(t,Wn+.5,T["nobody"])); text(c,"packed with yellow",560,690,80,YEL,v*win(t,pk+.1,L+.0),900)
            text(c,"same votes",300,690,84,FG,v*e(t,T["nobody"]),900); text(c,"new lines",820,690,84,TEAL,v*e(t,T["lines"]),900)
    a=win(t,W0,INF)
    if a>0:
        paper(c,560,315,900,600,"BOSTON, 1812",a,-1.5); salamander(c,-10,42,1.18,a*e(t,T["shape"]-.1)); text(c,"Governor Gerry's new district",0,-158,48,"#6B6350",a*e(t,W0+.4),800); big(c,"THE GERRY-MANDER",0,266,78,"#C9423A",t,T["name"]+.7,a); c.restore()
        g=a*e(t,T["name"]+.9); text(c,"Gerry + salamander",560,705,64,YEL,g,900)
# ---------- 8 朋友的朋友更多 ----------
_N=R4["net"]; _NB=[[] for _ in _N["deg"]]; [(_NB[p].append(q),_NB[q].append(p)) for p,q in _N["edges"]]
_YOU=max((i for i,d in enumerate(_N["deg"]) if d==3),key=lambda i:sum(_N["deg"][j] for j in _NB[i])); _FR=sorted(_NB[_YOU],key=lambda j:-_N["deg"][j])
def head(c,x,y,r,col,a=1): c.drawCircle(x,y,r,P(col,a)); c.drawCircle(x,y-r*.22,r*.3,P(BG,.75*a)); c.drawArc(skia.Rect.MakeLTRB(x-r*.52,y+r*.14,x+r*.52,y+r*1.05),180,180,True,P(BG,.75*a))
def friends(c,x,y,w,h,a,rows,title,t,t0):
    """一张好友名单"""
    rr(c,x,y,w,h,26,"#0B1326",a); rr(c,x,y,w,h,26,"#5870AD",a,5); text(c,title,x+w/2,y+66,50,FG,a,900)
    for i,(n,col) in enumerate(rows): v=a*e(t,t0+i*.14); yy=y+130+i*88; head(c,x+62,yy,31,col,v); rr(c,x+112,yy-9,w-326,18,9,CELL,v); text(c,f"{n:,}",x+w-30,yy+20,56,col,v,900,"r")
@ev
def st_friends(c,t,T):
    a=1-sm(t,T["ans"]-.06,.25)
    if a>0:
        P1=[(690,110),(800,340),(690,560)]; g=a*e(t,T["q"]+.1)
        for i,j in enumerate(_FR):
            x,y=P1[i]; u=eo((t-T["count"]-.1-i*.18)/.4); n=_N["deg"][j]
            if u>0: line(c,210,370,210+(x-210)*u,370+(y-370)*u,"#5870AD",a,7)
            v=eo((t-T["then"]-.1-i*.3)/.6)
            if v>0:
                for k in range(n-1): th=-1.9+3.8*(k+.5)/(n-1); X,Y=x+math.cos(th)*138*v,y+math.sin(th)*108*v; line(c,x,y,X,Y,"#4A5C8C",a*v,3); c.drawCircle(X,Y,11,P(SLATE,a*v))
        for i,j in enumerate(_FR): u=pop_(t,T["count"]+.35+i*.18); x,y=P1[i]; u>0 and head(c,x,y,56*u,BLUE,a); t>T["fb"] and c.drawCircle(x,y,65+4*math.sin(t*5-i*1.4),P(YEL,a*(.5+.5*math.sin(t*5-i*1.4)),6)); v=pop_(t,T["then"]+.3+i*.3); v>0 and box(c,x-52,y+40,104,70,str(_N["deg"][j]),YEL,a*min(1,v),56,BG,18)
        head(c,210,370,88,TEAL,g); text(c,"you",210,520,64,TEAL,g,900); w=pop_(t,T["count"]+.9); w>0 and box(c,158,232,104,76,"3",TEAL,a*min(1,w),62,BG,18)
        text(c,"how often is it like this?",340,730,56,YEL,a*e(t,T["fb"]+.2),900)
    a=win(t,T["ans"],T["who"])
    if a>0:
        for i in range(100): q,w=i%20,i//20; v=a*e(t,T["ans"]-.05+q*.02); man(c,55+q*53,190+w*98,1.0,TEAL if i<93 else YEL,v)
        text(c,"721 million users (2011)",560,80,60,FG,a*win(t,T["res"]+.2,T["sounds"]),800); big(c,"93 out of 100",560,700,100,TEAL,t,T["ans"]+.15,a*(1-sm(t,T["sounds"]-.05,.15))); text(c,"almost everyone below average?",560,690,66,YEL,a*e(t,T["sounds"]),900)
    a=win(t,T["who"],T["thou"])
    if a>0: friends(c,340,40,440,620,a,[(1300,YEL),(840,YEL),(12,SLATE),(1000,YEL),(620,YEL)],"your friends",t,T["who"]+.2)
    a=win(t,T["thou"],T["every"])
    if a>0:
        head(c,150,190,92,YEL,a); text(c,"1,000",150,350,70,YEL,a,900); text(c,"friends",150,405,48,YEL,a,800)
        for i in range(90): v=a*e(t,T["thou"]+.35+i*.013,.2); X,Y=340+i%15*49,40+i//15*62; rr(c,X,Y,40,52,7,"#22335E",v); rr(c,X,Y,40,52,7,"#5870AD",v,2); c.drawCircle(X+20,Y+19,9,P(YEL,v)); rr(c,X+8,Y+36,24,6,3,"#5870AD",v)
        text(c,"on 1,000 lists",1070,458,60,YEL,a*e(t,T["thou"]+1.1),900,"r"); g=a*e(t,T["three"]); head(c,150,565,62,SLATE,g); text(c,"3 friends",150,690,56,SLATE,g,900)
        for i in range(3): v=a*pop_(t,T["three"]+.5+i*.14); X=340+i*110; v>0 and (rr(c,X,515,80,104,12,"#22335E",v),rr(c,X,515,80,104,12,"#5870AD",v,4),c.drawCircle(X+40,553,18,P(SLATE,v)),rr(c,X+16,588,48,10,5,"#5870AD",v))
        text(c,"on 3 lists",1070,590,60,SLATE,a*e(t,T["three"]+.9),900,"r")
    a=win(t,T["every"],T["no"])
    if a>0:
        for i in range(3): friends(c,14+i*370,40,350,620,a*e(t,T["every"]-.1+i*.15),[[(1000,YEL),(840,YEL),(620,YEL),(3,SLATE),(1300,YEL)],[(1300,YEL),(1000,YEL),(9,SLATE),(760,YEL),(840,YEL)],[(620,YEL),(1300,YEL),(1000,YEL),(910,YEL),(12,SLATE)]][i],"your list" if i==1 and t>=T["yours"] else "a list",t,T["every"]+.1+i*.15)
        g=a*e(t,T["yours"]); rr(c,376,32,366,636,30,YEL,g,9); text(c,"yours, too",560,724,60,YEL,g,900)
    a=win(t,T["no"],INF)
    if a>0:
        Z=[(70+u*980,40+v*520) for u,v in _N["xy"]]; [line(c,*Z[p],*Z[q],"#4A5C8C",a*e(t,T["no"]),4) for p,q in _N["edges"]]
        for i,(x,y) in enumerate(Z): d=_N["deg"][i]; c.drawCircle(x,y,(9+3.6*math.sqrt(d)*1.6)*pop_(t,T["no"]-.05+i*.012),P(TEAL if _N["less"][i] else YEL,a))
        text(c,f"{sum(_N['less'])} of {len(_N['less'])}: fewer friends than their friends",560,640,50,TEAL,a*win(t,T["no"]+.3,T["just"]),900); big(c,"it's just math",560,700,104,YEL,t,T["just"],a)
