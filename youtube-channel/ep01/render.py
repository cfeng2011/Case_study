"""用法: render.py video | still <秒> <out.png> | art"""
import json,sys,os,subprocess,math
import numpy as np, skia
from multiprocessing import Process
W,H,FPS=1920,1080,30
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

# ---- 时间轴 ----
D=os.path.dirname(os.path.abspath(__file__)); SC=json.load(open(D+"/script.json")); TXT=dict(SC)
AL={k:json.load(open(f"{D}/audio/{k}.json")) for k,_ in SC}
def dur(k): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{D}/audio/{k}.mp3"]))
T0={}; t=.4; LEN={}
for k,_ in SC: T0[k]=t; LEN[k]=dur(k); t+=LEN[k]+.45
TOTAL=t+2.5
def at(k,ph): return AL[k]["character_start_times_seconds"][TXT[k].index(ph)]
SUBS=[]
for k,s in SC:
    i=0
    while i<len(s):
        j=i
        while j<len(s) and s[j] not in "，。：？": j+=1
        A=AL[k]; SUBS.append((T0[k]+A["character_start_times_seconds"][i],T0[k]+A["character_end_times_seconds"][min(j,len(s)-1)],s[i:j]+("？" if j<len(s) and s[j]=="？" else ""))); i=j+1

# ---- 真实模拟数据 ----
rng=np.random.default_rng(42); N=200_000
def sim(g):
    T=np.concatenate([[0],np.cumsum(g)]); x=rng.uniform(0,T[-1],N); i=np.searchsorted(T,x,side="right"); return T[i]-x
IDX=np.unique(np.geomspace(5,N,260).astype(int))
cm=lambda w:(np.cumsum(w)/np.arange(1,N+1))[IDX-1]
M1=cm(sim(np.full(N,10.))); M2=cm(sim(rng.exponential(10,N)))
UN=np.array([4,2,21,3,8,26,2,14]); assert UN.sum()==80
X0,XW=160,1600; px=lambda m:X0+XW*m/80
EV=np.arange(0,81,10.); UE=np.concatenate([[0],np.cumsum(UN)]).astype(float)
DART=np.random.default_rng(11).uniform(0,80,40)

def title(c,s,t): text(c,s,W/2,150,60,FG,e(t,0),700)
def tl(c,ed,y,a=1,buses=True):
    line(c,X0,y,X0+XW,y,DIM,a,6)
    for m in ed:
        line(c,px(m),y-22,px(m),y+22,FG,a,5)
        if buses: bus(c,px(m),y-34,.72,YEL,a)
def s_hook(c,t):
    k="hook"; a=e(t,0)
    line(c,470,330,470,850,DIM,a,14); rr(c,250,250,440,230,24,YEL,a)
    text(c,"随机路",470,335,58,BG,a,800); text(c,"平均 10 分钟一班",470,425,46,BG,a,700)
    man(c,620,850,2,TEAL,e(t,at(k,"你随便")))
    line(c,160,852,1760,852,DIM,a,6)
    q=at(k,"五分钟"); r=at(k,"十分钟。不")
    bx=-200+ (t/LEN[k])*1500 if t<LEN[k] else 1300
    text(c,"平均要等多久？",1260,330,72,FG,e(t,at(k,"平均要等")),700)
    if t<r:
        text(c,"5 分钟",1260,600,190,FG,e(t,q,.3),800)
        if t>at(k,"但如果"): line(c,980,535,980+560*e(t,at(k,"但如果"),.5),535,RED,1,14)
    else: text(c,"10 分钟",1260,600,150+60*e(t,r,.35),YEL,1,900)
    text(c,"（发车间隔完全随机）",1260,700,44,DIM,e(t,at(k,"完全随机")),500)
    bus(c,1150,850,1.7,RED,e(t,at(k,"不是你倒霉")))
def s_reg(c,t):
    k="regular"; title(c,"准点公交：每 10 分钟一辆",t); y=560; tl(c,EV,y,e(t,.1))
    s0=at(k,"你随机"); a=e(t,s0)
    pos=10*(3+.5-.5*math.cos((t-s0)*1.5)); man(c,px(pos),y+150,1.2,TEAL,a)
    line(c,px(pos),y+185,px(40),y+185,TEAL,a,12); text(c,f"等 {40-pos:.1f} 分钟",px(35),y+255,48,TEAL,a,700)
    text(c,"0 ～ 10 分钟，平均 5 分钟",W/2,340,80,YEL,e(t,at(k,"平均五分钟")),800)
def s_ran(c,t):
    k="random"; title(c,"现实公交：间隔忽长忽短",t); y=560; u=e(t,at(k,"会让间隔"),1.6)
    ed=EV*(1-u)+UE*u; tl(c,ed,y)
    text(c,"平均仍是 10 分钟一班",W/2,340,72,YEL,e(t,at(k,"平均还是")),800)
    for i in range(8):
        a=e(t,at(k,"只隔两") if UN[i]<5 else at(k,"要隔二十")) if (UN[i]==2 or UN[i]>20) else 0
        m=(ed[i]+ed[i+1])/2; col=TEAL if UN[i]<5 else RED
        line(c,px(ed[i])+8,y+55,px(ed[i+1])-8,y+55,col,a,10); text(c,str(UN[i])+("分" if UN[i]>5 else ""),px(m),y+125,50,col,a,700)
def s_dart(c,t):
    k="dart"; title(c,"随机到站 = 朝时间线扔飞镖",t); y=620; hi=e(t,at(k,"间隔越长"))
    for i in range(8):
        if UN[i]>12: rr(c,px(UE[i]),y-250,px(UE[i+1])-px(UE[i]),500,10,RED,.22*hi)
    tl(c,UE,y,1,False); s0=at(k,"就像往"); n=0
    for j,m in enumerate(DART):
        ts=s0+j*.085; u=max(0,min(1,(t-ts)/.3))
        if u>0:
            yy=250+(y-250)*u*u-0; L=any(UE[i]<=m<UE[i+1] and UN[i]>12 for i in range(8))
            line(c,px(m),yy-70,px(m),yy-4,RED if L and hi>.5 else TEAL,1,6); c.drawCircle(px(m),yy-74,10,P(RED if L and hi>.5 else TEAL)); n+=L and u>=1
    if hi>0: text(c,f"40 支飞镖，{n} 支扎进 3 段长间隔",W/2,330,62,YEL,e(t,at(k,"越容易")),800)
    for i in range(8): text(c,f"{UN[i]}",px((UE[i]+UE[i+1])/2),y+90,44,RED if UN[i]>12 else DIM,1,700)
def s_two(c,t):
    k="two"; title(c,"一笔最简单的账",t); y=380; w=1500; x=210
    a1=e(t,at(k,"一段两")); a2=e(t,at(k,"一段十八"))
    rr(c,x,y,w*.1-8,130,14,TEAL,a1); text(c,"2 分",x+w*.05-4,y+82,46,BG,a1,800)
    rr(c,x+w*.1,y,w*.9*a2,130,14,RED,a2); text(c,"18 分钟",x+w*.55,y+88,64,BG,a2,800)
    text(c,"平均间隔 = (2 + 18) ÷ 2 = 10 分钟",W/2,310,50,DIM,e(t,at(k,"平均正好")),600)
    p=e(t,at(k,"九成")); text(c,"10%",x+w*.05,y+215,56,TEAL,p,800); text(c,"90% 的人落在这里",x+w*.55,y+215,56,RED,p,800)
    q=at(k,"平均等待"); text(c,"10% × 1  +  90% × 9",W/2,740,64,FG,e(t,q),600)
    text(c,"= 8.2 分钟",W/2,860,110,YEL,e(t,q+.5),900)
def s_sim(c,t):
    k="sim"; sw=at(k,"更怪"); 
    if t<sw:
        title(c,"模拟 200,000 个乘客",t); x,y,w,h=300,240,1130,600; Y=lambda v:y+h-h*v/16
        for v in(0,5,10,15): line(c,x,Y(v),x+w,Y(v),PANEL,1,3); text(c,str(v),x-25,Y(v)+14,38,DIM,1,500,"r")
        text(c,"平均等待（分钟）",x-60,y-20,34,DIM,1,500,"l"); text(c,"乘客人数（对数刻度）→",x+w,y+h+50,34,DIM,1,500,"r")
        n=max(2,int(len(IDX)*min(1,max(0,t-.4)/(at(k,"平均等五")+.2))))
        X=lambda i:x+w*math.log(IDX[i]/5)/math.log(N/5)
        for M,col,lab,ph in((M1,TEAL,"准点  5 分钟","平均等五"),(M2,RED,"随机  10 分钟","平均等十")):
            p=skia.Path(); p.moveTo(X(0),Y(M[0])); [p.lineTo(X(i),Y(M[i])) for i in range(1,n)]; pp=P(col,1,8); pp.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(p,pp)
            text(c,lab,x+w+25,Y(M[-1])+16,50,col,e(t,at(k,ph)),800,"l")
        text(c,"真实公交在这之间",x+w+25,Y(7.5)+12,36,DIM,e(t,at(k,"真实的")),500,"l")
    else:
        u=t-sw; title(c,"乘客碰上的间隔",u)
        for i,(l,v,col,t1) in enumerate((("站牌上的平均间隔",10,DIM,0),("乘客碰上的平均间隔",20,YEL,at(k,"碰上")-sw))):
            yy=330+i*250; g=e(u,t1,.9); text(c,l,260,yy,48,FG,e(u,t1),600,"l"); rr(c,260,yy+30,max(1,1150*v/20*g),110,14,col,min(1,g*3)); text(c,f"{v} 分钟",290+1150*v/20*g,yy+108,66,col,g,800,"l")
def s_class(c,t):
    k="class"; title(c,"检查悖论",t); a=e(t,at(k,"一所学校")); ask=e(t,at(k,"可你去问"),1)
    for (x,cols,n,l,ph) in((250,15,90,"90 人的班","一个九十"),(1290,5,10,"10 人的班","一个十人")):
        b=e(t,at(k,ph)); rr(c,x-50,230,cols*62+50,440,24,PANEL,a)
        for i in range(n): c.drawCircle(x+6+(i%cols)*62,290+(i//cols)*58,19,P(RED if n==90 and ask>i/90 else TEAL if n==90 else YEL,b))
        text(c,l,x-19+cols*31,735,48,FG,b,700)
    v=at(k,"平均答案"); text(c,"学校说：平均 50 人",560,860,60,DIM,e(t,at(k,"平均每班")),700)
    text(c,"学生说：平均 82 人",1360,860,68,YEL,e(t,v),900)
def s_end(c,t):
    k="end"; s2=at(k,"这里是"); f=1-e(t,s2,.4)
    if f>0:
        y=560; text(c,"不是你倒霉",W/2,280,90,FG,e(t,at(k,"别怀疑"))*f,800)
        tl(c,UE,y,f); i=5; g=e(t,at(k,"你只是"))
        rr(c,px(UE[i]),y+30,px(UE[i+1])-px(UE[i]),190,14,RED,.3*g*f); man(c,px(50),y+200,1.6,TEAL,e(t,.2)*f)
    if t>s2:
        a=e(t,s2+.2); logo(c,W/2,400,1.5,a); text(c,"反直觉实验室",W/2,700,120,FG,a,900); text(c,"用代码，验证你的直觉",W/2,790,50,DIM,a,500)
def logo(c,x,y,s,a=1):
    c.save(); c.translate(x,y); c.scale(s,s); c.drawCircle(0,0,120,P(YEL,a))
    p=skia.Path(); p.moveTo(-20,-72); p.lineTo(-20,-22); p.lineTo(-64,52); p.quadTo(-72,72,-48,72); p.lineTo(48,72); p.quadTo(72,72,64,52); p.lineTo(20,-22); p.lineTo(20,-72); p.close()
    c.drawPath(p,P(BG,a)); line(c,-32,-74,32,-74,BG,a,13); text(c,"?",0,56,86,YEL,a,900); c.restore()
F=dict(hook=s_hook,regular=s_reg,random=s_ran,dart=s_dart,two=s_two,sim=s_sim,**{"class":s_class},end=s_end)
KS=[k for k,_ in SC]
def frame(c,t):
    c.clear(skia.Color(0x10,0x18,0x2B)); k=KS[0]
    for q in KS:
        if t>=T0[q]-.1: k=q
    F[k](c,max(0,t-T0[k]))
    for a,b,s in SUBS:
        if a<=t<b+.12: 
            tw=font(48,600).measureText(s); rr(c,W/2-tw/2-28,940,tw+56,80,16,"#000000",.45); text(c,s,W/2,997,48,FG,1,600); break
    if t<TOTAL-3: text(c,"反直觉实验室",1870,55,30,DIM,.8,600,"r")
def surf(w=W,h=H): return skia.Surface.MakeRasterN32Premul(w,h)
def png(s,f): s.makeImageSnapshot().save(f,skia.kPNG)
def chunk(i,a,b,out):
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgra","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-threads","1","-pix_fmt","yuv420p",f"{out}/c{i}.mp4"],stdin=subprocess.PIPE)
    s=surf()
    for n in range(a,b): frame(s.getCanvas(),n/FPS); p.stdin.write(s.makeImageSnapshot().tobytes())
    p.stdin.close(); assert p.wait()==0
def music(f):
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
def video():
    out=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); os.makedirs(out,exist_ok=True)
    n=int(TOTAL*FPS); K=12; b=[n*i//K for i in range(K+1)]
    from multiprocessing import Pool
    with Pool(4) as p: p.starmap(chunk,[(i,b[i],b[i+1],out) for i in range(K)])
    open(out+"/l.txt","w").write("".join(f"file c{i}.mp4\n" for i in range(K))); music(out+"/m.wav")
    inp=[]; fl=""
    for i,k in enumerate(KS): inp+=["-i",f"{D}/audio/{k}.mp3"]; fl+=f"[{i+2}:a]aresample=44100,adelay={int(T0[k]*1000)}:all=1[a{i}];"
    fl+="".join(f"[a{i}]" for i in range(len(KS)))+f"amix={len(KS)}:normalize=0,apad[v];[1:a]volume=0.10[m];[v][m]amix=2:normalize=0,loudnorm=I=-14:TP=-1.5,aresample=48000[o]"
    subprocess.check_call(["ffmpeg","-v","error","-y","-f","concat","-i",out+"/l.txt","-i",out+"/m.wav",*inp,"-filter_complex",fl,"-map","0:v","-map","[o]","-c:v","copy","-c:a","aac","-b:a","192k","-t",str(TOTAL),"-movflags","+faststart",D+"/ep01.mp4"])
    ts=lambda s:f"{int(s//3600):02}:{int(s//60%60):02}:{int(s%60):02},{int(s*1000%1000):03}"
    open(D+"/ep01.zh.srt","w").write("\n".join(f"{i+1}\n{ts(a)} --> {ts(b)}\n{s}\n" for i,(a,b,s) in enumerate(SUBS)))
def art():
    B=D+"/../brand"; os.makedirs(B,exist_ok=True)
    s=surf(800,800); c=s.getCanvas(); c.clear(skia.Color(0x10,0x18,0x2B)); logo(c,400,400,2.7); png(s,B+"/avatar.png")
    s=surf(2560,1440); c=s.getCanvas(); c.clear(skia.Color(0x10,0x18,0x2B))
    m=np.cumsum(np.random.default_rng(3).exponential(150,40))
    for x in m: 
        if x<2560: line(c,x,1010,x,1050,DIM,.6,5)
    line(c,0,1030,2560,1030,DIM,.6,5); logo(c,790,720,1.15); text(c,"反直觉实验室",970,730,130,FG,1,900,"l"); text(c,"用代码，验证你的直觉",975,815,54,DIM,1,500,"l"); png(s,B+"/banner.png")
    s=surf(1280,720); c=s.getCanvas(); c.clear(skia.Color(0x10,0x18,0x2B))
    text(c,"10分钟一班",60,170,120,FG,1,900,"l"); text(c,"为什么总等",60,330,120,FG,1,900,"l"); text(c,"10分钟？",60,540,205,YEL,1,900,"l")
    line(c,0,650,1280,650,DIM,1,8); bus(c,1110,650,2.1,RED); man(c,900,650,1.7); png(s,D+"/thumbnail.png")
if __name__=="__main__":
    m=sys.argv[1]
    if m=="video": video()
    elif m=="art": art()
    else:
        fs=sys.argv[3:]; s=surf()
        for a in sys.argv[2].split(","): frame(s.getCanvas(),float(a)); s.makeImageSnapshot().resize(960,540).save(f"{sys.argv[3]}/s{float(a):06.1f}.png",skia.kPNG)
        print({k:round(v,1) for k,v in T0.items()},TOTAL)
