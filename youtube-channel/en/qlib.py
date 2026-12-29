"""问答长片引擎（1920×1080）：左边画面（stages.py），右边问题、三个选项、倒数、答案、结论。
脚本段落固定为 intro, q1, a1, q2, a2 … end；qN 里用 “A, … B, … C, …” 报选项，aN 以 “It's X.” 开头。"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from stages import *; import lib
RX,RW=1235,625; GRN_="#57C785"
def pop(t,t0,d=.38):
    u=(t-t0)/d; return 0 if u<=0 else 1 if u>=1 else 1+2.70158*(u-1)**3+1.70158*(u-1)**2
def wrap(s,sz,w,mx):
    L=[""]; f=font(sz,w)
    for x in s.split():
        if L[-1] and f.measureText(L[-1]+" "+x)>mx: L.append(x)
        else: L[-1]=(L[-1]+" "+x).strip()
    return L
def fit(s,sz,w,mx): m=font(sz,w).measureText(s); return sz if m<=mx else sz*mx/m
class Quiz(lib.Episode):
    CD=4.4
    def __init__(s,d,Q,brand_out="end"):
        """Q：每题 dict(st 画面函数, name 短名, ask 右侧问题, opts 三个选项, ans 正确序号, take 结论, take_at 结论出现的念词, ev {事件: (q|a, 念词[, 偏移])}；比赛题另加 win：第一名从起跑到过线的秒数)"""
        s.Q=Q; s.PAUSE={f"q{i+1}":s.CD+(q["win"]+.15 if "win" in q else 0) for i,q in enumerate(Q)}; super().__init__(d); s.SFX=[]
        for i,q in enumerate(Q,1):
            k=lambda z:f"{z}{i}"; T={n:s.t0[k(v[0])]+s.at(k(v[0]),v[1])+(v[2] if len(v)>2 else 0) for n,v in q["ev"].items()}; x=s.txt[k("q")]
            T["ans"]=s.t0[k("a")]+.3; T["opt"]=[s.t0[k("q")]+s.al[k("q")][0][x.rindex(o)] for o in(" A, "," B, "," C, ")]; T["cd"]=s.t0[k("q")]+s.al[k("q")][1][-1]+.15; T["q"]=s.t0[k("q")]; T["end"]=s.t0[f"q{i+1}" if i<len(Q) else "end"]; T["take"]=s.t0[k("a")]+s.at(k("a"),q["take_at"]); q["T"]=T
            if "win" in q: T["w"]=q["win"]; T["go"]=T["cd"]+s.CD-.1; T["ans"]=T["go"]+q["win"]; s.SFX+=[(T["go"],"go"),(T["go"],f"roll{q['win']}")]   # 比赛题：倒数完起跑，第一名过线的那一刻揭晓，旁白随后才说答案
            s.SFX+=[(T["q"]-.2,"whoosh"),(T["ans"],"ding")]+[(o,"pop") for o in T["opt"]]+[(T["cd"]+j*((T["go"]-T["cd"]) if "win" in q else s.CD-.35)/4,"tick") for j in range(4)]
        s.SFX.append((s.t0["end"]-.2,"whoosh"))
    def frame(s,c,t):
        c.clear(skia.Color(0x10,0x18,0x2B)) if s.plain else backdrop(c,t,1920,1080); k=[q for q,_ in s.sc if t>=s.t0[q]-.1 or q==s.sc[0][0]][-1]
        if k=="intro": s.intro(c,t)
        elif k=="end":
            u=t-s.t0["end"]; z=s.at("end",CUE); s.end=u>=z; (outro(c,u-z) if u>=z else s.score(c,u))
        else: s.quiz(c,t,int(k[1:]))
        for a,b,x in s.subs:
            if a<=t<b+.12: tw=font(46,600).measureText(x); rr(c,960-tw/2-28,944,tw+56,78,16,"#000000",.5); text(c,x,960,999,46,FG,1,600); break
        if k!="end": text(c,"Gut vs Math",1860,1045,28,DIM,.7,700,"r")
    def quiz(s,c,t,i):
        q=s.Q[i-1]; T=q["T"]; a=min(e(t,T["q"]-.1,.3),1-e(t,T["end"]-.4,.28)); lay=a<1 and not s.plain
        if lay: c.saveLayerAlpha(None,int(255*a))
        c.drawCircle(108,86,42,P(YEL)); text(c,str(i),108,105,54,BG,1,900); text(c,q["name"],172,106,56,FG,1,900,"l"); n=len(s.Q)
        for j in range(n): x=1845-(n-1-j)*46; done=j<i-1 or (j==i-1 and t>T["ans"]); c.drawCircle(x,86,13,P(TEAL if done else YEL if j==i-1 else "#33456F")); j==i-1 and c.drawCircle(x,86,20,P(YEL,.8,4))
        c.save(); c.translate(60,160); c.scale(1.0,1.0); q["st"](c,t,T); c.restore()
        # 右侧
        z=fit(q["ask"],58,900,RW); L=[q["ask"]] if z>=50 else wrap(q["ask"],58,900,RW); z=z if z>=50 else 58; y0=235
        for j,x in enumerate(L): text(c,x,RX,y0+j*70,z,FG,e(t,T["q"]+.2+j*.08),900,"l")
        y1=y0+len(L)*70-10; r=T["ans"]; go=sm(t,r+2.2,.5)
        for j,o in enumerate(q["opts"]):
            g=pop(t,T["opt"][j]); ok=j==q["ans"]
            if g<=0: continue
            y=y1+j*130; y=y+(y1-y)*go if ok else y; al=1 if ok or t<r else (.28*(1-sm(t,r+1.7,.4))+(1-sm(t,r,.3))*.72); hot=ok and t>=r
            if al<=.01: continue
            z=1+.06*max(0,math.sin((t-r)*9))*math.exp(-(t-r)*3) if hot else 1; c.save(); c.translate(RX+RW/2,y+55); c.scale(g*z,g*z); c.translate(-RX-RW/2,-y-55)
            rr(c,RX,y,RW,110,22,TEAL if hot else "#22335E",al); hot or rr(c,RX,y,RW,110,22,"#5870AD",al,3); c.drawCircle(RX+62,y+55,34,P(BG if hot else YEL,al)); text(c,"ABC"[j],RX+62,y+71,46,TEAL if hot else BG,al,900); text(c,o,RX+118,y+73,fit(o,52,800,RW-140),BG if hot else FG,al,800,"l"); c.restore()
        u=(t-T["cd"])/((T["go"]-T["cd"]) if "go" in T else s.CD-.35)
        if 0<=u<(1 if "go" in T else 1.05): y=y1+410; w=max(0,1-u); rr(c,RX,y,RW,26,13,"#22335E"); rr(c,RX,y,max(26,RW*w),26,13,YEL if w>.25 else RED); text(c,"Go with your gut",RX+RW/2,y+82,48,YEL,.75+.25*math.sin(t*8),800)
        g=win(t,T.get("go",1e9)+.06,T.get("go",1e9)+1.05,.12); g>0 and text(c,"GO!",RX+RW/2,y1+470,130,GRN_,g,900)
        x=f"Said {'ABC'[q['ans']]}? +1 point"; text(c,x,RX+RW/2,y1+445,54,YEL,win(t,r+.3,r+2.2,.25),900); text(c,x,RX+RW/2,y1+205,54,YEL,win(t,r+2.65,T["take"]-.05,.25) if T["take"]>r+4 else 0,900)
        for j,x in enumerate(wrap(q["take"],60,900,RW)): text(c,x,RX,y1+215+j*74,60,YEL,e(t,T["take"]+j*.1),900,"l")
        if lay: c.restore()
    # 开场八宫格和结尾计分：每期只改这几项
    HEAD,SUB,SUBCUE,ROWS="8 questions","Pick A, B or C. Keep score.","pick an answer",()
    icon=staticmethod(lambda c,i,t:None)
    def intro(s,c,t):
        u=t-s.t0["intro"]; L=s.al["intro"][1][-1]; z=1+.05*max(0,min(1,u/L)); c.save(); c.translate(960,540); c.scale(z,z); c.translate(-960,-540)
        text(c,s.HEAD,960,150,fit(s.HEAD,112,900,1700),FG,1,900); text(c,s.SUB,960,232,58,YEL,e(u,s.at("intro",s.SUBCUE)-.2),800)
        for i in range(8):
            x,y=300+(i%4)*440,415+(i//4)*310; g=pop(t,-.3 if i==0 else .05+i*.24)
            if g>0: c.save(); c.translate(x,y); c.scale(g,g); rr(c,-190,-130,380,260,26,"#1A2850"); rr(c,-190,-130,380,260,26,"#4A60A0",.9,3); s.icon(c,i,t); text(c,str(i+1),-160,-86,42,YEL,1,900); c.restore()
        c.restore()
    def score(s,c,u):
        k="end"; text(c,"How did your gut do?",960,190,100,FG,e(u,0),900)
        for j,(n,x,ph,col) in enumerate(s.ROWS):
            g=e(u,s.at(k,ph)); y=300+j*165; rr(c,300,y,1320,135,26,"#1A2850",g); text(c,n,430,y+92,84,col,g,900); text(c,x,590,y+88,fit(x,60,800,990),FG,g,800,"l")
        text(c,"Your score? Tell me in the comments.",960,880,64,YEL,e(u,s.at(k,"Tell me")),900)
    def cli(s,thumb): super().cli({},thumb)
