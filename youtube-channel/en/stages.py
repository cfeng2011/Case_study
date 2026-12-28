"""题目画面库：每题一个 st_xxx(c,t,T)，画在 1120×740 的方框里（左上角为原点），横版问答长片和竖版短视频共用。
t 与 T 里的各个时刻在同一条时间轴上（整段视频的秒数）；T["ans"] 之前是提问，之后是解释。"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from enlib import *
from lib import sm,strike
BW,BH=1120,740; BLUE,ROPE,GRASS="#5AA9FF","#E0A868","#3C9A5F"; INF=1e9
def win(t,a,b=INF,d=.3): return e(t,a,d)*(1-e(t,b-d,d))
def rot(c,x,y,deg,s=1): c.save(); c.translate(x,y); c.rotate(deg); c.scale(s,s)
def poly(c,pts,col,a=1):
    p=skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; p.close(); c.drawPath(p,P(col,a))
def arrow(c,x1,y1,x2,y2,col,a=1,s=7,h=20,both=False):
    if a<=0: return
    th=math.atan2(y2-y1,x2-x1); line(c,x1,y1,x2,y2,col,a,s)
    for X,Y,q in ((x2,y2,th),)+(((x1,y1,th+math.pi),) if both else ()):
        for d in(.5,-.5): line(c,X,Y,X-h*math.cos(q+d),Y-h*math.sin(q+d),col,a,s)
# ---------- 小物件 ----------
def cat(c,x,y,s,t,a=1):
    O,K="#F2A65A","#C97C35"; c.save(); c.translate(x,y); c.scale(s,s)
    p=skia.Path(); p.moveTo(-84,-78); w=12*math.sin(t*5); p.cubicTo(-130,-80,-120,-140+w,-150,-138+w); c.drawPath(p,P(O,a,15))
    for i,q in enumerate((-66,-42,42,66)): line(c,q,-46,q+15*math.sin(t*9+i*2.1),-8,K if i%2 else O,a,17)
    rr(c,-94,-104,180,64,31,O,a); [line(c,q,-101,q-4,-78,K,a,8) for q in(-50,-22,6)]
    poly(c,((78,-120),(80,-156),(104,-132)),O,a); poly(c,((106,-134),(130,-154),(134,-116)),O,a); c.drawCircle(106,-104,35,P(O,a)); c.drawCircle(118,-110,5.5,P(BG,a)); c.drawCircle(139,-98,4.5,P(BG,a)); line(c,122,-92,136,-94,BG,a,3); c.restore()
LAND=[(-100,50,27,16),(-97,38,19,11),(-108,63,30,9),(-88,18,7,6),(-60,-8,15,15),(-65,-30,8,15),(18,14,20,15),(25,-12,12,17),(14,50,15,8),(68,54,38,15),(100,36,27,13),(79,21,8,10),(105,15,7,9),(134,-25,15,10),(-42,72,11,8)]
def globe(c,x,y,r,t,a=1):
    c.save(); q=skia.Path(); q.addCircle(x,y,r); c.clipPath(q,skia.ClipOp.kIntersect,True); c.drawCircle(x,y,r,P("#2F78C4",a))
    for lo,la,w,h in LAND:
        d=math.radians((lo+t*14+180)%360-180); f=math.cos(d)
        if f>-.15: la_=math.radians(la); X=x+r*math.sin(d)*math.cos(la_); Y=y-r*math.sin(la_); W_=max(.02,f)*r*math.radians(w)*max(.35,math.cos(la_)); H_=r*math.radians(h); c.drawOval(skia.Rect.MakeLTRB(X-W_,Y-H_,X+W_,Y+H_),P("#4FB56E",a))
    c.drawOval(skia.Rect.MakeLTRB(x-r*.5,y+r*.9,x+r*.5,y+r*1.2),P(FG,a)); c.drawOval(skia.Rect.MakeLTRB(x-r*.4,y-r*1.15,x+r*.4,y-r*.93),P(FG,a))
    p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial(skia.Point(x-r*.35,y-r*.4),r*1.55,[skia.Color(255,255,255,int(34*a)),skia.Color(0,0,0,0),skia.Color(4,8,20,int(165*a))],[0,.45,1])); c.drawCircle(x,y,r,p); c.restore()
def ropec(c,x,y,r,a=1,w=13):
    c.drawCircle(x,y,r,P(ROPE,a,w)); p=P("#A9713A",a,w); p.setStrokeCap(skia.Paint.kButt_Cap); p.setPathEffect(skia.DashPathEffect.Make([5,17],0)); c.drawCircle(x,y,r,p)
def ropel(c,x1,x2,y,a=1,w=16):
    line(c,x1,y,x2,y,ROPE,a,w); p=P("#A9713A",a,w); p.setStrokeCap(skia.Paint.kButt_Cap); p.setPathEffect(skia.DashPathEffect.Make([6,20],0)); c.drawLine(x1,y,x2,y,p)
def potato(c,x,y,s,k,a=1):
    r=np.random.default_rng(k); c.save(); c.translate(x,y); c.rotate(float(r.uniform(-40,40))); c.scale(s,s); w,h=r.uniform(40,50),r.uniform(28,34)
    c.drawOval(skia.Rect.MakeLTRB(-w,-h,w,h),P(("#C9965A","#BD884B","#D3A369")[k%3],a)); c.drawOval(skia.Rect.MakeLTRB(-w*.8,-h*.86,w*.35,h*.1),P("#E2B87F",.35*a))
    for _ in range(4): c.drawCircle(float(r.uniform(-w*.6,w*.6)),float(r.uniform(-h*.5,h*.5)),3.2,P("#7F5729",a))
    c.restore()
def sun(c,x,y,r,t,a=1):
    for i in range(12): th=i*math.pi/6+t*.35; line(c,x+math.cos(th)*r*1.28,y+math.sin(th)*r*1.28,x+math.cos(th)*r*(1.62+.1*math.sin(t*4+i)),y+math.sin(th)*r*(1.62+.1*math.sin(t*4+i)),YEL,a,10)
    c.drawCircle(x,y,r,P(YEL,a))
def car(c,x,y,s,col=RED,a=1,flip=False,t=0):
    c.save(); c.translate(x,y); c.scale(-s if flip else s,s); poly(c,((-46,-44),(-26,-78),(26,-78),(50,-44)),col,a); poly(c,((-34,-46),(-20,-70),(-3,-70),(-3,-46)),"#BFE3FF",a); poly(c,((5,-46),(5,-70),(22,-70),(37,-46)),"#BFE3FF",a)
    rr(c,-78,-50,158,36,13,col,a); rr(c,66,-42,14,11,4,YEL,a)
    for k in(-42,44): c.drawCircle(k,-12,17,P("#0B1220",a)); c.drawCircle(k,-12,7,P(FG,a))
    c.restore()
def house(c,x,y,s,a=1): c.save(); c.translate(x,y); c.scale(s,s); rr(c,-46,-62,92,62,4,FG,a); poly(c,((-60,-58),(0,-112),(60,-58)),RED,a); rr(c,-12,-36,24,36,3,"#8A5F2F",a); rr(c,-38,-50,18,16,2,BLUE,a); rr(c,20,-50,18,16,2,BLUE,a); c.restore()
def town(c,x,y,s,a=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    for X,w,h,col in((-66,40,96,"#8FA3CF"),(-22,46,140,"#B7C5E8"),(28,40,80,"#7E92C0")):
        rr(c,X,-h,w,h,3,col,a)
        for i in range(int(h//24)):
            for j in range(2): rr(c,X+8+j*(w-24),-h+10+i*23,9,11,1,YEL if (i+j)%3 else "#3A4B77",a)
    c.restore()
def goat(c,x,y,s,a=1):
    c.save(); c.translate(x,y); c.scale(s,s); H="#B08D57"
    for d in(-1,1):
        p=skia.Path(); p.moveTo(d*16,-46); p.cubicTo(d*22,-84,d*46,-92,d*52,-70); c.drawPath(p,P(H,a,11)); c.save(); c.translate(d*44,-26); c.rotate(d*22); c.drawOval(skia.Rect.MakeLTRB(-24,-10,24,10),P("#D9D4C7",a)); c.restore()
    poly(c,((-14,54),(0,96),(14,54)),"#D9D4C7",a); c.drawOval(skia.Rect.MakeLTRB(-36,-56,36,40),P(FG,a)); c.drawOval(skia.Rect.MakeLTRB(-23,8,23,62),P("#E9DFCB",a))
    for d in(-1,1): c.drawCircle(d*17,-14,7.5,P(YEL,a)); rr(c,d*17-6,-16,12,4,1,BG,a); c.drawCircle(d*8,38,3.6,P("#6B5A45",a))
    line(c,-9,50,9,50,"#6B5A45",a,4); c.restore()
PIP={1:((0,0),),2:((-1,-1),(1,1)),3:((-1,-1),(0,0),(1,1)),4:((-1,-1),(1,-1),(-1,1),(1,1)),5:((-1,-1),(1,-1),(0,0),(-1,1),(1,1)),6:((-1,-1),(1,-1),(-1,0),(1,0),(-1,1),(1,1))}
def die(c,x,y,s,n,a=1,deg=0,col=FG,pc=BG):
    c.save(); c.translate(x,y); c.rotate(deg); rr(c,-s/2,-s/2,s,s,s*.2,col,a); [c.drawCircle(px*s*.27,py*s*.27,s*.092,P(pc,a)) for px,py in PIP[n]]; c.restore()
def dollar(c,x,y,r,a=1): c.drawCircle(x,y,r,P(YEL,a)); text(c,"$",x,y+r*.5,r*1.4,BG,a,900)
def stamp(c,x,y,s,sz,col,t,t0,deg=-10,al=1):
    g=1+.4*(1-sm(t,t0,.2)); a=al*e(t,t0,.18)
    if a<=0: return
    c.save(); c.translate(x,y); c.rotate(deg); c.scale(g,g); w=font(sz,900).measureText(s); rr(c,-w/2-34,-sz*.78,w+68,sz*1.16,18,BG,.82*a); rr(c,-w/2-34,-sz*.78,w+68,sz*1.16,18,col,a,10); text(c,s,0,sz*.18,sz,col,a,900); c.restore()
def panel(c,x,y,w,h,a=1,r=24): rr(c,x,y,w,h,r,"#0B1326",.55*a); rr(c,x,y,w,h,r,"#3A4C7A",.7*a,3)

# ---------- 1 绳子绕地球 ----------
def st_rope(c,t,T):
    if t<T["ans"]+.55:
        u=sm(t,T["ans"],.55); z=1+7*u*u; a=1-sm(t,T["ans"]+.15,.4); g=9+27*sm(t,T["lift"],1.1); r=235
        c.save(); c.translate(560,395); c.scale(z,z); c.translate(-560,-395+235*0); globe(c,560,395,r,t,a); ropec(c,560,395,r+g,a)
        q=sm(t,T["add"]+.1,1.2); p=win(t,T["add"],T["lift"]+.5)
        if p>0: x=1010+(745-1010)*q; y=660+(585-660)*q; line(c,x-52,y+22,x+52,y-22,ROPE,p,14)
        text(c,"+1 meter",955,700,58,YEL,win(t,T["add"]+.1,T["ans"]),900)
        h=win(t,T["how"],T["ans"])
        if h>0: arrow(c,560,395-r-2,560,395-r-g+6,YEL,h,6,10,True); text(c,"?",650,395-r-2,104+7*math.sin(t*6),YEL,h,900); text(c,"gap",560,118-r*.0,1,YEL,0)
        c.restore()
    a=win(t,T["ans"]+.25,T["why"])
    if a>0:   # 贴近地面看
        c.save(); c.clipRect(skia.Rect.MakeXYWH(0,40,BW,690)); rr(c,0,600,BW,140,0,GRASS,a); rr(c,0,600,BW,10,0,"#5CC485",a)
        for i in range(28): x=20+i*40+9*math.sin(i*7.3); poly(c,((x-7,601),(x+4*math.sin(t*2+i),579-(i*37%9)),(x+7,601)),"#5CC485",a)
        ropel(c,-20,BW+20,405,a); arrow(c,150,420,150,594,YEL,a,8,20,True); text(c,"16 cm",180,505,74,YEL,a,900,"l"); text(c,"6 inches",182,560,46,FG,a,700,"l"); cat(c,-190+1520*max(0,min(1,(t-T["cat"]+.7)/5.6)),603,1.1,t,a); c.restore()
    a=win(t,T["why"],T["ball"])
    if a>0:   # 算式
        g=46*sm(t,T["plus"],.9); globe(c,240,365,152,t,a); ropec(c,240,365,152+8+g,a,12); line(c,240,365,392,365,FG,a,6); text(c,"radius",312,350,36,FG,a,700)
        if g>1: line(c,392,365,392+g,365,YEL,a,9); text(c,"gap",458,379,44,YEL,a*sm(t,T["plus"]+.4,.4),900,"l")
        text(c,"rope = 2π × radius",830,210,52,FG,a*e(t,T["form"]),800); text(c,"rope + 1 m",830,330,52,YEL,a*e(t,T["plus"]),800); text(c,"= 2π × (radius + gap)",830,400,52,FG,a*e(t,T["plus"]+.5),800)
        text(c,"gap = 1 m ÷ 2π",830,530,52,YEL,a*e(t,T["by"]),800); text(c,"≈ 16 cm",830,650,112,TEAL,a*e(t,T["six"]),900)
    a=e(t,T["ball"],.3)
    if a>0:   # 网球和地球，间隙一样
        G=165; panel(c,20,60,520,600,a); panel(c,580,60,520,600,a); b=sm(t,T["ballm"],.9)
        c.drawCircle(280,350,38,P("#D7EE3F",a)); q=P(FG,a,4); c.drawArc(skia.Rect.MakeXYWH(214,312,76,76),-50,100,False,q); c.drawArc(skia.Rect.MakeXYWH(270,312,76,76),130,100,False,q); ropec(c,280,350,46+(G-8)*b,a,12)
        arrow(c,280,350-42,280,350-38-G+12,YEL,a*sm(t,T["ballm"]+.7,.3),7,18,True); text(c,"16 cm",375,262,50,YEL,a*sm(t,T["ballm"]+.8,.3),900); text(c,"tennis ball",280,628,50,FG,a,800)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(590,70,500,490)); c.drawCircle(840,2000,1490,P("#2F78C4",a)); [c.drawOval(skia.Rect.MakeXYWH(X,Y,w,h),P("#4FB56E",a)) for X,Y,w,h in((560,500,190,110),(800,528,150,60),(960,505,200,90))]; ropec(c,840,2000,1490+8+(G-8)*b,a,12); c.restore(); arrow(c,840,506,840,2000-1490-G+12,YEL,a*sm(t,T["ballm"]+.7,.3),7,18,True); text(c,"16 cm",935,446,50,YEL,a*sm(t,T["ballm"]+.8,.3),900); text(c,"the whole Earth",840,628,50,FG,a,800)
        text(c,"=",560,395,120,YEL,sm(t,T["same"],.3),900)
# ---------- 2 土豆 ----------
PO=[(x,y) for y,r in((0,7),(-46,6),(-90,5),(-132,4),(-170,2)) for x in [(i-(r-1)/2)*78 for i in range(r)]]
def st_potato(c,t,T):
    a=1-sm(t,T["look"]-.3,.3); r=T["ans"]
    if a>0:
        dry=sm(t,T["sun"],2.5); q=e(t,T["sun"],.6); sun(c,930+260*(1-q),150-60*(1-q),70,t,a*q)
        for i,(x,y) in enumerate(PO): g=max(0,min(1,(t-T["q"]-i*.05)/.4)); k=1-sm(t,r+.1+(23-i)*.045,.35) if i>12 else 1; g>0 and k>.02 and potato(c,400+x,452+y-420*(1-g*g),(.98-.1*dry)*k,i,a*min(1,g*3))
        rr(c,90,470,620,96,12,"#8A5F2F",a); [rr(c,90,470+j*50,620,42,8,"#A97840",a) for j in(0,1)]; rr(c,60,572,680,26,8,"#8FA3CF",a); rr(c,250,598,300,96,14,"#31456F",a); v=f"{int(100*min(1,max(0,(t-T['q']-.3)/1.4)))} kg" if t<T["how"] else "? kg" if t<r else "50 kg"; t>=r and rr(c,250,598,300,96,14,TEAL,a); j=1+.22*max(0,math.sin((t-r)*8))*math.exp(-(t-r)*3) if t>=r else 1; text(c,v,400,668+(j-1)*30,64*j,BG if t>=r else YEL,a,900)
        w="99%" if t<T["to98"] else "98%"; text(c,w,925,430,150,BLUE,a*e(t,T["w99"]),900); text(c,"water",925,500,60,BLUE,a*e(t,T["w99"]),800)
        if t>T["to98"]: rr(c,742,296,366,234,26,YEL,a*win(t,T["to98"],T["to98"]+1.2),6)
    b=e(t,T["look"]-.12,.4)
    if b>0:
        n=100-50*sm(t,T["dry"]+.3,max(1.5,T["fifty"]-T["dry"]-.6)); N=int(math.ceil(n-1e-6)); g=62; hl=e(t,T["look"]+.45)
        for i in range(100):   # 从上往下蒸发；左下角是不含水的 1 公斤
            r,q=divmod(i,10); x,y=40+q*g,60+r*g; solid=i==90; k=i if i<90 else i-1; gone=(100-n)-k if not solid else -1
            if gone>=1: rr(c,x+3,y+3,g-6,g-6,10,"#33456F",.35*b,2); continue
            o=1-max(0,min(1,gone)); rr(c,x+3,y+3-18*(1-o),g-6,g-6,10,"#B9803F" if solid else "#3F8FE0",b*o)
            if not solid: c.drawCircle(x+g*.38,y+g*.36-18*(1-o),5,P("#A9D3FF",.8*b*o))
        if hl>0: rr(c,40-3,60+9*g-3,g+6,g+6,14,YEL,hl*b,8+3*math.sin(t*7)); text(c,"the dry part: 1 kg",45,735,44,YEL,hl*b,800,"l")
        text(c,"water",900,130,52,DIM,b,700); text(c,f"{(n-1)/n*100:.1f}%",900,250,124,BLUE,b,900); text(c,"weight",900,390,52,DIM,b,700); text(c,f"{n:.0f} kg",900,510,124,FG if n>50.5 else YEL,b,900); text(c,"half is gone",900,620,60,RED,e(t,T["half"]),900)
# ---------- 3 平均速度 ----------
def st_speed(c,t,T):
    Y=250; q=1-win(t,T["thou"],INF,.3)*0; line(c,60,Y,1060,Y,"#4A5C8C",1,26); p=P(FG,.7,4); p.setPathEffect(skia.DashPathEffect.Make([26,22],0)); c.drawLine(70,Y,1050,Y,p); house(c,110,Y-22,1.15); town(c,1015,Y-22,1.0)
    if t<T["say"]:
        go,bk=T["go"],T["back"]; x=255+595*sm(t,go,max(1.2,min(2.6,bk-go-.3))); fl=False
        if t>bk: x=850-330*sm(t,bk,1.7); fl=True
        car(c,x,Y-8,1.15,RED,1,fl); rr(c,x-95,Y-190,190,70,16,"#0B1326",.8); text(c,"? mph" if fl else "30 mph",x,Y-138,52,YEL if fl else FG,1,900)
        text(c,"whole trip: average 60 mph",560,470,66,YEL,e(t,T["avg"]),900); stamp(c,560,640,"IMPOSSIBLE",112,RED,t,T["ans"]+.12,-5,1-sm(t,T["say"]-.2,.18))
    else:
        a=1-sm(t,T["thou"]-.25,.3); text(c,"30 miles",560,Y+72,50,DIM,a*e(t,T["say"]),800) if t<T["sixty"] else text(c,"there and back: 60 miles",560,Y+72,50,FG,a,800)
        x=255+595*sm(t,T["took"],2.2)
        if t<T["thou"]: car(c,x,Y-8,1.15,RED)
        if a>0:
            h=e(t,T["hour"]); text(c,"time for the whole trip, at 60 mph",110,410,42,DIM,a*h,700,"l"); rr(c,110,430,900*sm(t,T["hour"],.7),72,12,TEAL,a*h); text(c,"1 hour",560,484,54,BG,a*sm(t,T["hour"]+.5,.3),900)
            k=e(t,T["took"]); text(c,"driving there, at 30 mph",110,566,42,DIM,a*k,700,"l"); rr(c,110,586,900,72,12,"#33456F",.6*a*k,3); rr(c,110,586,max(1,900*sm(t,T["took"],2.2)),72,12,RED,a*k); text(c,"1 hour",560,640,54,BG,a*sm(t,T["took"]+1.8,.3),900); text(c,"left for the way back: 0 minutes",560,728,52,RED,a*e(t,T["zero"]),900)
        b=e(t,T["thou"])
        if b>0:
            u=max(0,min(1,(t-T["thou"]-.35)/.75)); x=850-595*u
            if 0<u<1: [line(c,x+110+30*i,Y-80+22*i,x+330+40*i,Y-80+22*i,YEL,.7,7) for i in range(4)]
            car(c,x,Y-8,1.15,RED,1,True); text(c,"1,000 mph",560,Y-125,64,YEL,b,900); text(c,"average for the whole trip",560,450,54,DIM,b,700); text(c,"58 mph",560,620,170,RED,e(t,T["fifty8"]),900)
# ---------- 4 两家医院 ----------
def _year():
    k=0
    while 1:   # 选一个“典型年份”：小医院 55 天、大医院 25 天，等于长期平均
        r=np.random.default_rng(k); s,b=r.binomial(15,.5,365),r.binomial(45,.5,365); k+=1
        if (s>=10).sum()==55 and (b>=28).sum()==25: return s/15*100,b/45*100
_YR=[]
def st_hospital(c,t,T):
    a=1-sm(t,T["ans"]+.15,.35)
    if a>0:
        for j,(x,w,h,cols,n,g,ts,lab) in enumerate(((40,560,400,9,45,56,T["q"]+.1,"45 births a day"),(720,340,250,5,15,56,T["small"],"15 births a day"))):
            v=a*e(t,ts); y=600-h; rr(c,x,y,w,h,18,"#22335E",v); rr(c,x,y,w,h,18,"#5870AD",v,4); rr(c,x+w/2-34,y-58,68,68,14,BLUE,v); text(c,"H",x+w/2,y-5,54,FG,v,900)
            r=np.random.default_rng(j*1000+int(max(0,t-ts)/.75)); o=r.random(n)<.5; m=n//cols
            for i in range(n): c.drawCircle(x+w/2+(i%cols-(cols-1)/2)*g,y+h/2+(i//cols-(m-1)/2)*g-24,18,P(TEAL if o[i] else YEL,v))
            z=o.mean()*100; text(c,f"{z:.0f}% boys",x+w/2,y+h-22,46,RED if z>60 else FG,v,900); text(c,lab,x+w/2,655,46,FG,v,800)
        k=a*e(t,T["small"]+.6); c.drawCircle(395,712,15,P(TEAL,k)); text(c,"boy",422,727,42,DIM,k,700,"l"); c.drawCircle(560,712,15,P(YEL,k)); text(c,"girl",587,727,42,DIM,k,700,"l")
    b=e(t,T["ans"]+.35,.4)
    if b>0:
        if not _YR: _YR.append(_year())
        t0=T["ans"]+.55; n=int(365*min(1,max(0,t-t0)/max(3,T["sim"]+3.4-t0))); r=np.random.default_rng(5); J=r.uniform(-7,7,(2,365))
        for j,(v,lab,col) in enumerate(zip(_YR[0],("small hospital","big hospital"),(TEAL,BLUE))):
            y0=60+j*350; h=280; Y=lambda q:y0+h-h*(q-10)/80; panel(c,20,y0-14,1080,h+28,b,18); hi=(j==0 and T["swing"]<t<T["close"]) or (j==1 and T["close"]<t<T["study"])
            if hi: s=v.std(); rr(c,30,Y(50+2*s),860,Y(50-2*s)-Y(50+2*s),10,YEL,.16)
            for i in range(n): q=v[i]>60; c.drawCircle(40+i*2.3,Y(v[i])+J[j,i],7 if q else 4,P(RED if q else col,b*(1 if q else .75)))
            pp=P(RED,.9*b,4); pp.setPathEffect(skia.DashPathEffect.Make([16,12],0)); c.drawLine(30,Y(62.3),890,Y(62.3),pp); rr(c,752,Y(62.3)-46,136,40,10,"#0B1326",.85*b); text(c,"60% boys",820,Y(62.3)-15,30,RED,b,800); rr(c,28,y0-8,font(40,800).measureText(lab)+26,48,12,"#0B1326",.9*b); text(c,lab,40,y0+30,40,FG,b,800,"l")
            text(c,str(int((v[:n]>60).sum())),1000,y0+150,120,RED,b,900); text(c,"days",1000,y0+205,46,RED,b,800)
# ---------- 5 飞机座位 ----------
def _board():
    k=0
    while 1:
        r=np.random.default_rng(k); k+=1; s=int(r.integers(100)); free=[True]*100; free[s]=False; S=[(s,True)]
        for i in range(1,99):
            j=i if free[i] else int(r.choice([q for q in range(100) if free[q]])); free[j]=False; S.append((j,j!=i))
        if 20<s<70 and 4<=sum(q for _,q in S)<=6: return S
_BD=[]; _PS=[]
SX=lambda i:78+(i//4)*40.2; SY=lambda i:(292,342,424,474)[i%4]
def st_plane(c,t,T):
    if not _BD: _BD.append(_board()); _PS.append(json.load(open(os.path.dirname(os.path.abspath(__file__))+"/plane_runs.json")))   # 真实模拟的结果，见 plane_sim.py
    S=_BD[0]; sim=win(t,T["sim"]-.1,T["trick"]); f=1-sim; after=t>=T["trick"]-.1
    if f>0:
        poly(c,((400,215),(560,40),(640,40),(560,215)),"#2B3E70",f); poly(c,((400,525),(560,715),(640,715),(560,525)),"#2B3E70",f); rr(c,14,205,1092,325,162,"#D9E1F5",f); rr(c,30,221,1060,293,146,"#22335E",f)
        n=0 if t<T["first"] else 1 if t<T["rest"] else int(1+98*min(1,(t-T["rest"])/max(1,T["last"]-T["rest"]-.2)))
        own={j:q for j,q in S[:n]}
        if not after:
            m=22 if t<T["rest"] else 22-int(21*(n-1)/98); sh=min(1,max(0,t-T["q"])/1.2)
            for i in range(m-1,-1,-1):
                if i==0 and t>T["first"]+.5: continue
                x=60+i*44+900*(1-sm(t,T["q"],1.3)); x<1100 and man(c,x,728+3*math.sin(t*9+i),.95,RED if i==0 and t>T["first"]-.1 else BLUE,f*win(t,T["q"],T["last"]+.2))
        for i in range(100):
            x,y=SX(i),SY(i); two=i in(0,99)
            if after: col,al=("#4A5C8C",.9); v=e(t,T["two"]); al=1 if two else .9; col=BG if two and v>.1 else col
            else: col,al=((RED if own[i] else TEAL),1) if i in own else ("#3A4C7A",.75)
            rr(c,x-16,y-18,32,36,8,col,f*al)
            if after and two: rr(c,x-20,y-22,40,44,10,YEL if i==99 else TEAL,f*e(t,T["two"])*(.65+.35*math.sin(t*7+i)),6)
        if not after:
            if t>T["first"]: j=S[0][0]; g=win(t,T["first"],T["rest"]+.6); x,y=SX(j),SY(j); arrow(c,x,y-150,x,y-30,RED,g,9,24); text(c,"first person: random seat",min(760,max(360,x)),y-168,46,RED,g,900) if y>300 else text(c,"first person: random seat",min(760,max(360,x)),y-168,46,RED,g,900)
            g=win(t,T["last"],T["sim"]+.2); rr(c,SX(99)-16,SY(99)-18,32,36,8,BG,f*(1 if t>T["last"]-.9 else 0)); text(c,"?",SX(99),SY(99)+13,36,YEL,f*(1 if t>T["last"]-.9 else 0),900); rr(c,SX(99)-21,SY(99)-23,42,46,10,YEL,g,7); arrow(c,SX(99),SY(99)+140,SX(99),SY(99)+32,YEL,g,9,24); text(c,"last person's seat: free?" if t<T["ans"] else "free half the time",1100,SY(99)+190,50 if t<T["ans"] else 62,YEL if t<T["ans"] else TEAL,g,900,"r")
        else:
            g=e(t,T["two"]+.2); arrow(c,SX(0),130,SX(0),SY(0)-34,TEAL,g,9,24); text(c,"first person's seat",40,110,50,TEAL,g,900,"l"); arrow(c,SX(99),640,SX(99),SY(99)+34,YEL,g,9,24); text(c,"their own seat",1100,695,50,YEL,g,900,"r")
            g=win(t,T["any"],T["pick"]); i=57; rr(c,SX(i)-20,SY(i)-22,40,44,10,RED,g,6); text(c,"empty?",30,640,48,RED,g,900,"l"); text(c,"its owner would sit there",30,697,46,RED,g,800,"l")
            text(c,"picked equally often",30,690,52,FG,win(t,T["pick"]+.8,T["so"]),900,"l"); text(c,"50 / 50",60,700,120,YEL,e(t,T["so"]),900,"l")
    if sim>0:
        L=_PS[0]["own"]; n=max(1,int(len(L)*min(1,(t-T["sim"])/max(1,min(3.4,T["trick"]-T["sim"]-.95))))); v=L[n-1]; m=_PS[0]["flights"][n-1]
        text(c,f"{m:,} flights",560,150,72,FG,sim,900)
        for j,(l,q,col) in enumerate((("their own seat",v,YEL),("first person's seat",1-v,TEAL))): y=270+j*200; text(c,l,60,y,50,FG,sim,800,"l"); rr(c,60,y+24,1000,84,14,"#33456F",.6*sim); rr(c,60,y+24,1000*q,84,14,col,sim); text(c,f"{q*100:.1f}%",60+1000*q-20,y+86,60,BG,sim,900,"r")
# ---------- 6 传一美元 ----------
def _cash(H=24):
    k=0
    while 1:   # 选一个接近长期平均的房间：最富 10 人约 33%，最穷 50 人约 15%
        r=np.random.default_rng(100+k); k+=1; m=np.full(100,100); O=[m.copy()]; I=np.arange(100)
        for s in range(1,3600*H+1):
            g=m>0; to=(I+r.integers(1,100,100))%100; m=m-g; m=m+np.bincount(to[g],minlength=100)
            if s%360==0: O.append(m.copy())
        z=np.sort(m)[::-1]/1e4
        if abs(z[:10].sum()-.33)<.006 and abs(z[50:].sum()-.15)<.006: return np.array(O,float)
_MO=[]
def cash():
    if not _MO:
        f=os.environ.get("WORK","/tmp")+"/gvm_cash.npy"
        try: _MO.append(np.load(f))
        except Exception: _MO.append(_cash()); np.save(f,_MO[0])
    return _MO[0]
def st_money(c,t,T):
    M=cash(); K=1.0; Y=650; u=0 if t<T["luck"] else (len(M)-1)*min(1,(t-T["luck"])/max(2,T["after"]-T["luck"]+.4)); i=int(u); m=M[i]+(M[min(i+1,len(M)-1)]-M[i])*(u-i); so=sm(t,T["after"]+.3,1.1) if t>T["after"] else 0
    rk=np.argsort(np.argsort(-M[-1])) if so>0 else np.arange(100); top=e(t,T["after"]+1.1); po=e(t,T["poor"])
    line(c,50,Y+4,1070,Y+4,DIM,1,4)
    for j in range(100):
        x=56+10.2*(j+(rk[j]-j)*so); h=max(2,m[j]*K); col=YEL if so>0 and rk[j]<10 and top>.3 else RED if so>0 and rk[j]>=50 and po>.3 else TEAL; rr(c,x,Y-h,8,h,3,col,1)
    if t<T["luck"]:
        text(c,"$100 each",560,450,96,FG,win(t,T["each"]+.3,T["sec"]+.2),900); text(c,"100 people, $100 each",560,712,46,DIM,win(t,T["sec"]+.3,T["luck"]),800); g=win(t,T["sec"],T["luck"]+.4)
        if g>0:
            for j in range(26):
                p=(t*1.25+j*.137)%1; r=np.random.default_rng(j*97+int(t*1.25+j*.137)); x1,x2=r.uniform(60,1060,2); dollar(c,x1+(x2-x1)*p,Y-105-4*p*(1-p)*(150+120*r.random()),15,g*min(1,8*p,8*(1-p)))
            text(c,"every second: $1 to someone random",560,170,52,YEL,g,900)
        text(c,"after 24 hours?",560,250,64,FG,win(t,T["day"],T["ans"]+.2),900)
    else: text(c,f"hour {min(24,int(24*u/(len(M)-1)))}",1060,120,72,FG,1-so*.0,900,"r")
    wy=e(t,T.get("ways",INF)); text(c,"everyone equal: 1 way",1060,330,46,FG,wy,800,"r"); text(c,"any other split: 10",990,392,46,FG,wy,800,"r"); text(c,"240",994,372,30,FG,wy,800,"l");
    text(c,"richest 10: 33% of the money",185,250,50,YEL,top,900,"l"); text(c,"poorest 50: 15%",1060,480,50,RED,po,900,"r")
# ---------- 7 主持人摔倒 ----------
def gdoor(c,x,y,n,op,a=1,inside=None,pick=0,t=0):
    w,h=230,400; rr(c,x-12,y-12,w+24,h+16,10,"#7A5A33",a); rr(c,x,y,w,h,4,"#0A1020",a)
    if op>0 and inside:
        c.save(); c.clipRect(skia.Rect.MakeXYWH(x,y,w,h)); inside(c,x+w/2,y+h*.62); c.restore()
    k=1-.86*op; poly(c,((x,y),(x+w*k,y+34*op),(x+w*k,y+h+(-34)*op*0),(x,y+h)),"#C0803D" if n!=3 else "#B5742F",a);
    if op<.5: rr(c,x+26,y+30,(w-52)*k,140,8,"#A96E31",a); rr(c,x+26,y+200,(w-52)*k,160,8,"#A96E31",a); c.drawCircle(x+w*k-22,y+205,10,P(YEL,a)); text(c,str(n),x+w*k/2,y+128,100,FG,a*(1-2*op),900)
    if pick>0: rr(c,x-24,y-24,w+48,h+40,18,YEL,pick*a,9)
def host(c,x,y,deg,s=2.9,a=1):
    rot(c,x,y,deg,s); man(c,0,0,1,BLUE,a); poly(c,((-3,-44),(-13,-50),(-13,-38)),RED,a); poly(c,((3,-44),(13,-50),(13,-38)),RED,a); rr(c,-17,-86,34,7,2,BG,a); rr(c,-11,-104,22,20,3,BG,a); c.restore()
DX=(70,445,820)
def st_monty(c,t,T):
    a=1-sm(t,T["know"]-.25,.3); G=lambda c,x,y:goat(c,x,y,1.25); C=lambda c,x,y:car(c,x,y+20,1.15,RED)
    if a>0 or win(t,T["know"],T["fell"]+.1)>0:
        classic=t>=T["know"]-.05; a=a if not classic else win(t,T["know"],T["fell"]+.05); op=sm(t,T["open"]-.1,.45) if not classic else sm(t,T["goat2"],.6)
        for i in range(3): v=e(t,T["q"]+.15+i*.15)*a if not classic else a; gdoor(c,DX[i],150,i+1,op if i==2 else 0,v,G if i==2 else None,e(t,T["pick"]) if i==0 else 0,t)
        g=win(t,T.get("hide",INF),T["pick"]+.1) if not classic else 0
        if g>0:
            z=(t-T["hide"])/.55; n=int(z); pr=((0,1,2),(1,0,2),(1,2,0),(2,1,0),(2,0,1),(0,2,1)); A,B=pr[n%6],pr[(n+1)%6]; w=sm(z-n,.25,.6)
            for i in range(3): x=DX[A[i]]+115+(DX[B[i]]-DX[A[i]])*w; y=668-38*math.sin(math.pi*w)*(A[i]!=B[i]); car(c,x,y+44,.95,RED,g) if i==0 else goat(c,x,y-4,.72,g)
        text(c,"your pick",185,640,54,YEL,a*e(t,T["pick"]),900)
        if not classic:
            q=max(0,min(1,(t-T["trip"]-.25)/.75)); x=630+160*q; d=0 if q<=0 else 78*q*q; g=e(t,T["trip"]-.3)
            host(c,x if t<T["open"]+.5 else x-60*sm(t,T["open"]+.5,.5),580,d if t<T["open"]+.5 else 78+12*sm(t,T["open"]+.5,.4),2.6,a*g)
            text(c,"oops!",700,110,80,RED,a*win(t,T["trip"]+.7,T["trip"]+2.1),900); g=a*e(t,T["sw"]); arrow(c,300,90,445,90,YEL,g,11,30) if 0 else None; text(c,"switch?",560,640,70,YEL,g*(1-sm(t,T["ans"]-.05,.15)),900); [text(c,"50%",x,y,96*(1+.2*max(0,math.sin((t-T["ans"])*8))*math.exp(-(t-T["ans"])*3)),TEAL,a*e(t,T["ans"]+.05,.2),900) for x,y in((185,740),(560,740))] if t>=T["ans"] else 0
        else:
            host(c,715,580,0,2.6,a); k=a*e(t,T["host"]); c.drawCircle(760,310,9,P(FG,k)); c.drawCircle(748,270,14,P(FG,k)); rr(c,610,70,230,160,50,FG,k); car(c,725,190,1.0,RED,k); text(c,"knows",725,112,38,BG,k,800)
            g=a*e(t,T["clue"]); rr(c,150,660,820,66,12,"#33456F",g); rr(c,150,660,820*2/3*sm(t,T["clue"],.8),66,12,TEAL,g); text(c,"switching wins: 2 in 3",150+820/3,709,44,BG,g,900)
    b=e(t,T["fell"],.3)
    if b>0:
        s=win(t,T["fell"],T["games"]+.1)
        if s>0:
            gdoor(c,445,150,3,sm(t,T["fell"],.4),s,C if t>T["could"] else (lambda c,x,y:text(c,"?",x,y,150,YEL,1,900))); text(c,"could have been the car",560,650,60,RED,s*e(t,T["could"]),900)
        g=e(t,T["games"])
        if g>0:
            text(c,"300,000 games, each square = 1,000",560,95,46,DIM,g,700)
            for j,(col,l1,l2,ts) in enumerate(((RED,"car revealed","game over",T["third"]),(TEAL,"staying","wins",T["rest"]+.4),(YEL,"switching","wins",T["rest"]+1.2))):
                x=30+j*370; h=e(t,ts);
                for i in range(100): rr(c,x+(i%10)*32,140+(i//10)*32,28,28,6,col if t>ts+i*.006 else "#33456F",g*(1 if t>ts+i*.006 else .6))
                text(c,l1,x+160,530,54,col,h,900); text(c,l2,x+160,592,54,col,h,900); text(c,"about 100,000",x+160,660,44,FG,h,800)
            text(c,"same doors, different host",560,732,50,FG,e(t,T["look"]),900)
# ---------- 8 骰子 ----------
def _games(n=26):
    r=np.random.default_rng(12); O=[]
    while len(O)<n:
        g=[]
        while not g or g[-1]!=6: g.append(int(r.integers(1,7)))
        if len(g)<=11: O.append(g)
    return O
_GM=_games()
def st_dice(c,t,T):
    a=1-sm(t,T["gut"]-.2,.22)
    if a>0:
        w=1-sm(t,T["roll"]-.1,.3); w>0 and die(c,560,330-26*abs(math.sin((t-T["q"])*4)),250,int(np.random.default_rng(int((t-T["q"])*4)).integers(1,7)),w*e(t,T["q"]),11*math.sin((t-T["q"])*5))
        for i,n in enumerate((4,2,2,6)):
            t0=T["roll"]+.15+i*.62; u=(t-t0)/.42
            if u<0: continue
            f=n if u>=1 else int(np.random.default_rng(int(t*18)+i).integers(1,7)); x=175+i*257; y=330-90*(1-min(1,u))*abs(math.cos(min(1,u)*4.7)); die(c,x,y,190,f,a,0 if u>=1 else 240*(1-u)); g=a*e(t,T["back"]+.2+i*.16); rr(c,x-108,330-108,216,216,44,TEAL,g,9); text(c,"even",x,500,56,TEAL,g,900)
        text(c,"average number of rolls = "+("?" if t<T["ans"] else "1.5"),560,650,68,YEL if t<T["ans"] else TEAL,a*e(t,T["how"]),900)
    a=win(t,T["gut"]-.16,T["play"])
    if a>0:
        for i,n in enumerate((2,4,6)): die(c,290+i*270,250,200,n,a*e(t,T["gut"]-.1+i*.3),0,FG if n!=6 else YEL)
        text(c,"1 in 3 is a six",560,480,72,FG,a*e(t,T["chance"]),900); text(c,"so: 3 rolls?",560,620,96,YEL,a*e(t,T["three"]),900); strike(c,330,790,588,t,T["play"]-.75,RED,14)
    a=win(t,T["play"],T["surv"])
    if a>0:
        c.save(); c.clipRect(skia.Rect.MakeXYWH(0,20,BW,700)); v=max(0,t-T["play"])*1.45; rh=88
        for j,g in enumerate(_GM):
            y=640-(v-j)*rh
            if not -60<y<800: continue
            odd=[k for k,n in enumerate(g) if n%2]; age=(v-j)/1.45; dead=bool(odd) and age>1.0; al=a*(.22 if dead else 1)*min(1,max(0,age/.25)); shown=min(len(g),int(age/.09)+1)
            for k in range(shown): die(c,85+k*84,y,70,g[k],al,0,RED if g[k]%2 and age>.55 else (TEAL if not odd and age>.9 else FG))
            if dead: line(c,40,y,40+84*len(g)+6,y,RED,.8*a*min(1,(age-1)/.3),8)
            elif not odd and age>.9: text(c,f"kept: {len(g)} roll"+("s" if len(g)>1 else ""),85+84*len(g)+0,y+18,50,TEAL,a,900,"l")
        c.restore()
    b=e(t,T["surv"],.35)
    if b>0:
        text(c,"games that were all even",560,90,56,FG,b,900)
        for i,(l,p) in enumerate((("1 roll",66.7),("2 rolls",22.2),("3 rolls",7.4),("4 or more",3.7))):
            g=sm(t,T["surv"]+.2+i*.15,.8); x=100+i*245; h=360*p/66.7*g; hot=i==0 and t>T["two"]; rr(c,x,540-h,185,max(4,h),14,YEL if hot else TEAL,b); text(c,f"{p:.0f}%",x+92,522-h,60,YEL if hot else FG,b*g,900); text(c,l,x+92,596,44,DIM,b,800)
        g=win(t,T["two"]+.2,T["avg"]-.1); text(c,"a six on the very first roll",330,235,50,YEL,g,900,"l"); arrow(c,410,262,300,330,YEL,g,8,22)
        text(c,"average: 1.5 rolls",560,706,92,YEL,e(t,T["avg"]),900)
