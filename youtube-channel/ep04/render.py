import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D]
from lib import *; import lib
import verify as V
E=Episode(D); at=E.at
def dots(c,x,y,cols,n,r,g,col,a=1,prog=1):
    p=P(col,a)
    for i in range(int(n*prog)): c.drawCircle(x+(i%cols)*g,y+(i//cols)*g,r,p)
def card(c,x,y,a,res="阳性",col=RED):
    rr(c,x-190,y-130,380,260,24,FG,a); text(c,"检测结果",x,y-55,42,"#5B6B8F",a,700); text(c,res,x,y+65,110,col,a,900)
def hook(c,t):
    k="hook"; title(c,"阳性 = 得病？",t); dots(c,150,270,40,1000,5,17,DIM,e(t,.2)); 
    a=e(t,at(k,"有一个人得")); c.drawCircle(150+23*17,270+12*17,13,P(RED,a)); text(c,"1000 人里 1 人得病",482,770,46,DIM,a,700)
    text(c,"检测判对：99%",1330,300,64,TEAL,e(t,at(k,"判对的机会")),800); z=at(k,"你的结果"); q=at(k,"直觉说"); f=at(k,"实际上")
    if t<q: card(c,1330,530,e(t,z)); text(c,"真得病的概率？",1330,760,64,FG,e(t,at(k,"你真的")),800)
    elif t<f: text(c,"99%",1330,620,240,FG,1,900)
    else: text(c,"9%",1330,640,300,YEL,e(t,f),900)
def count(c,t):
    k="count"; title(c,"假设 100,000 人来检测",t); a=e(t,at(k,"假设有")); dots(c,170,250,90,2700,5,17.6,DIM,a,min(1,max(0,t-at(k,"假设有"))/1.5)); 
    text(c,"（示意图，每点约 37 人）",W/2,805,34,DIM,a,500); s,w=e(t,at(k,"有一百人")),e(t,at(k,"有九万"))
    if s>0 or w>0:
        rr(c,330,330,1260,330,30,BG,.94*max(s,w)); text(c,"得病",640,430,54,RED,s,700); text(c,"100",640,580,130,RED,s,900); text(c,"没病",1240,430,54,TEAL,w,700); text(c,"99,900",1240,580,130,TEAL,w,900)
def pos(c,t):
    k="pos"; title(c,"谁会拿到阳性？",t); a,b=at(k,"检测能"),at(k,"也有百分"); z=at(k,"是九百")
    text(c,"100 个病人",170,280,50,RED,e(t,.1),700,"l"); dots(c,185,330,25,100,11,30,"#5B6B8F",e(t,.1)); dots(c,185,330,25,99,11,30,RED,e(t,a),e(t,a,1)); text(c,"99 个阳性",1130,390,84,RED,e(t,a+.4),900,"l")
    w=at(k,"可没病"); text(c,"99,900 个没病的人",170,540,50,TEAL,e(t,w),700,"l"); rr(c,170,570,900,250,16,TEAL,.35*e(t,w)); rr(c,170,570,9+0*t,250,3,YEL,e(t,b)); text(c,"← 误报 1%",200,710,50,YEL,e(t,b),800,"l")
    text(c,"99,900 × 1%",1130,640,56,DIM,e(t,at(k,"九万九千九百的")),600,"l"); text(c,"999 个误报",1130,755,84,YEL,e(t,z),900,"l")
def ratio(c,t):
    k="ratio"; title(c,"所有拿到阳性的人",t); a,b=at(k,"九十九个"),at(k,"九百九十九"); f=e(t,at(k,"大约只"))
    for i in range(1098):
        s=i%11==5 if False else i<99; g=a if s else b; u=e(t,g+(i%99)*.006)
        if u>0: c.drawCircle(165+(i//18)*17.6,250+(i%18)*30,7,P(RED if s else YEL,u*(1 if s else 1-.45*f)))
    text(c,"99 真病人",1300,370,66,RED,e(t,a),900,"l"); text(c,"999 虚惊一场",1300,470,66,YEL,e(t,b),900,"l"); text(c,"1/11",1300,690,170,FG,f,900,"l"); text(c,"≈ 9%",1300,825,80,DIM,f,800,"l")
def why(c,t):
    k="why"; title(c,"不是检测不准，是健康人太多",t); s=at(k,"很小的"); m=at(k,"乘上"); z=at(k,"就淹没")
    for i,(l1,l2,l3,w,col,t0) in enumerate((("99,900 人","× 1%","999",1110,YEL,s),("100 人","× 99%","99",110,RED,z))):
        y=330+i*270; text(c,l1,190,y+75,60,FG,e(t,t0),800,"l"); text(c,l2,505,y+75,60,DIM,e(t,t0+.5 if i else m-.4),700,"l"); g=e(t,(t0+.8) if i else m+.5,.8); rr(c,740,y,max(1,w*.8*g),110,12,col,min(1,3*g)); text(c,l3,765+w*.8*g,y+80,76,col,g,900,"l")
def retest(c,t):
    k="retest"; title(c,"再测一次",t); a,b=at(k,"连续两次"),at(k,"患病的概率"); 
    for i,(l,v,col,ts) in enumerate((("测之前",.1,DIM,.3),("一次阳性",9,YEL,at(k,"再测一次")),("两次阳性",91,TEAL,b+.3))):
        x=480+i*480; g=e(t,ts,.8); h=max(4,480*v/100*g); rr(c,x-120,790-h,240,h,12,col,min(1,3*g)); text(c,f"{v}%",x,760-h,84,col,g,900); text(c,l,x,860,48,FG,e(t,ts),700)
    text(c,"前提：两次误差互相独立",700,290,42,DIM,e(t,at(k,"如果两次")),600)
def care(c,t):
    k="care"; title(c,"起点不同，结论就不同",t); a,b=at(k,"有症状"),at(k,"起点"); 
    text(c,"随机普查",560,340,56,DIM,e(t,.2),700); text(c,"起点 1/1000",560,440,76,FG,e(t,.2),900); text(c,"有症状 / 高危人群",1360,340,56,DIM,e(t,a),700); text(c,"起点更高",1360,440,76,YEL,e(t,b),900); line(c,W/2,270,W/2,480,PANEL,1,5)
    z=at(k,"去找医生"); rr(c,460,600,1000,190,30,TEAL,e(t,z)); text(c,"拿到阳性，找医生复查",W/2,720,80,BG,e(t,z),900)
def end(c,t):
    k="end"; text(c,"“准确率 99%”",W/2,370,100,FG,e(t,.1),900); a=at(k,"这件事"); text(c,"先问：这件事有多罕见？",W/2,600,110,YEL,e(t,a),900)
def thumb(c):
    text(c,"99%准的检测",50,170,115,FG,1,900,"l"); text(c,"说你病了",50,320,115,FG,1,900,"l"); text(c,"真病？",50,570,130,DIM,1,900,"l"); text(c,"9%",440,650,260,YEL,1,900,"l"); c.save(); c.rotate(8,1060,330); card(c,1075,250,1); c.restore()
E.cli(dict(hook=hook,count=count,pos=pos,ratio=ratio,why=why,retest=retest,care=care,end=end),thumb)
