import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D]
from lib import *; import lib
import verify as V
E=Episode(D); at=E.at

CA,CB="#5AA9FF",YEL
def pill(c,x,y,l,col,a=1,s=1): c.drawCircle(x,y,52*s,P(col,a)); text(c,l,x,y+22*s,60*s,BG,a,900)
def stone(c,x,y,r,a=1): 
    p=skia.Path(); q=[1,.86,1.05,.9,1.02,.84,1,.92]
    for i,m in enumerate(q): th=i*math.pi/4; f=(p.moveTo if i==0 else p.lineTo); f(x+r*m*math.cos(th),y+r*m*math.sin(th))
    p.close(); c.drawPath(p,P("#A7B0C4",a))
def duel(c,y,l,r,lab,a,b,win):
    text(c,lab,W/2,y-75,44,DIM,max(a,b),600)
    for v,col,g,d in ((l,CA,a,-1),(r,CB,b,1)):
        w=6.2*v*g; x=W/2-20-w if d<0 else W/2+20; g>0 and rr(c,x,y-45,max(4,w),90,12,col,g*(1 if (d<0)==(win<0) or win==0 else .5)); text(c,f"{v}%",W/2+d*(6.2*v*g+45),y+22,62,FG,g,900,"r" if d<0 else "l")
def heads(c,t0=1): pill(c,200,230,"甲",CA,t0); pill(c,1720,230,"乙",CB,t0)
def hook(c,t):
    k="hook"; title(c,"甲和乙，谁更好？",t); heads(c,e(t,.2))
    for i,(l,ph,w) in enumerate((("小结石","小结石","甲"),("大结石","大结石","甲"),("全部加在一起","可是把","乙"))):
        a=e(t,at(k,ph)); y=370+i*170; rr(c,460,y-65,1000,130,22,PANEL,a); i<2 and stone(c,540,y,18+22*i,a); text(c,l,800,y+20,56,FG,a,700); pill(c,1330,y,w,CA if w=="甲" else CB,e(t,at(k,ph)+(1 if i<2 else at(k,"赢的却")-at(k,ph))),.85); text(c,"胜",1420,y+16,44,DIM,e(t,at(k,ph)+(1 if i<2 else at(k,"赢的却")-at(k,ph))),700)
    text(c,"BMJ, 1986",W/2,860,40,DIM,e(t,at(k,"这是一篇")),600)
def data(c,t):
    k="data"; title(c,"分开看：甲两战全胜",t); heads(c); duel(c,430,93,87,"小结石",e(t,at(k,"甲百分之九"),.7),e(t,at(k,"乙百分之八"),.7),-1 if t>at(k,"乙百分之八")+.5 else 0); duel(c,680,73,69,"大结石",e(t,at(k,"甲百分之七"),.7),e(t,at(k,"乙百分之六"),.7),-1 if t>at(k,"乙百分之六")+.5 else 0)
def total(c,t):
    k="total"; title(c,"加起来：甲却输了",t); heads(c); duel(c,470,78,83,"全部病人",e(t,at(k,"甲只剩"),.7),e(t,at(k,"乙却有"),.7),1 if t>at(k,"乙却有")+.5 else 0); text(c,"每一场都赢，总分却输",W/2,740,84,RED,e(t,at(k,"每一场")),900)
def crowd(c,x,n1,a1,a2,col):
    for i in range(350):
        big=i>=n1; px=x+(i%25)*28; py=300+(i//25)*32; a=a2 if big else a1; c.drawCircle(px,py,11 if big else 5.5,P(RED if big else TEAL,a))
def why(c,t):
    k="why"; title(c,"谁在治难治的病人？",t); a,b=at(k,"而甲的"),at(k,"乙的三百"); f,g=at(k,"有二百六"),at(k,"只有八十"); crowd(c,210,87,e(t,a),e(t,f),CA); crowd(c,1040,270,e(t,b),e(t,g),CB); pill(c,130,310,"甲",CA,e(t,a),.8); pill(c,1810,310,"乙",CB,e(t,b),.8)
    text(c,"263 个大结石",546,850,64,RED,e(t,f),900); text(c,"80 个大结石",1376,850,64,RED,e(t,g),900); text(c,"每个点一位病人，大红点是大结石",W/2,225,36,DIM,e(t,a),500)
def school(c,t):
    k="school"; title(c,"两位老师，比平均分",t)
    for j,(x,col,ph,sc) in enumerate(((560,CA,"一位带的多是基础",(38,45,42,50,40,85,47,44)),(1360,CB,"一位带的多是尖子",(85,92,88,45,90,94,86,89)))):
        a=e(t,at(k,ph)); man(c,x,440,2.2,col,a)
        for i,s in enumerate(sc): h=s*2.6; rr(c,x-270+i*68,770-h,48,h,8,RED if s<60 else TEAL,e(t,at(k,ph)+.2+i*.07))
        line(c,x-290,770,x+290,770,DIM,a,4)
    text(c,"红：基础差   绿：尖子生（示意）",W/2,840,40,DIM,e(t,at(k,"一位带的多是尖子")),600)
def fix(c,t):
    k="fix"; title(c,"让两边面对同样的病人",t); heads(c); a=e(t,at(k,"假如大小")); text(c,"大小结石各占一半",W/2,290,54,TEAL,a,800); [stone(c,W/2-420+d*840,275,18+24*d,a) for d in (0,1)]; duel(c,530,83,78,"调整后的成功率",e(t,at(k,"甲大约"),.7),e(t,at(k,"乙大约"),.7),-1 if t>at(k,"乙大约")+.5 else 0); text(c,"甲又赢了",W/2,780,90,CA,e(t,at(k,"胜负")),900)
def care(c,t):
    k="care"; title(c,"该不该分组？",t); a,b=at(k,"是不是既"),at(k,"又影响了")
    def nd(x,y,l,col,g): rr(c,x-190,y-60,380,120,24,col,g); text(c,l,x,y+20,54,BG,g,800)
    def arrow(x1,y1,x2,y2,g):
        if g<=0: return
        X,Y=x1+(x2-x1)*g,y1+(y2-y1)*g; line(c,x1,y1,X,Y,FG,1,8); th=math.atan2(y2-y1,x2-x1); [line(c,X,Y,X-34*math.cos(th+d),Y-34*math.sin(th+d),FG,1,8) for d in (.5,-.5)]
    nd(960,340,"结石大小",RED,e(t,at(k,"要看你"))); nd(480,680,"怎么选",CA,e(t,at(k,"要看你")+.2)); nd(1440,680,"结果",YEL,e(t,at(k,"要看你")+.4)); arrow(840,410,560,605,e(t,a)); arrow(1080,410,1360,605,e(t,b)); arrow(690,680,1235,680,.999*e(t,at(k,"要看你")+.6)); text(c,"数字不会告诉你因果",W/2,860,60,YEL,e(t,at(k,"数字自己")),800)
def end(c,t):
    k="end"; text(c,"78%  vs  83%",W/2,390,130,FG,e(t,.1),900); text(c,"比的是同一群人吗？",W/2,620,110,YEL,e(t,at(k,"两边比的")),900)
def thumb(c):
    text(c,"每组都赢",55,190,150,FG,1,900,"l"); text(c,"总分却输？",55,390,150,YEL,1,900,"l")
    pill(c,140,570,"甲",CA,1,1.4); text(c,"78%",240,615,130,CA,1,900,"l"); pill(c,740,570,"乙",CB,1,1.4); text(c,"83%",840,615,130,CB,1,900,"l"); stone(c,1010,190,40); stone(c,1130,170,75)
E.cli(dict(hook=hook,data=data,total=total,why=why,school=school,fix=fix,care=care,end=end),thumb)
