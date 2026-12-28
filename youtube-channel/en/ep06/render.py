import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D+"/..",D+"/../../ep06"]
from enlib import *; import lib
import verify as V
E=Episode(D); at=E.at

# 示例队伍：第一名在 38 之后，且按规则确实选中
rs=np.random.default_rng(1)
while 1:
    Q=rs.permutation(100); m=Q[:37].max(); i=next((j for j in range(37,100) if Q[j]>m),99)
    if Q[i]==99 and 52<=i<=70: break
HIT=i; RB=int(Q[:37].argmax())
def door(c,x,y,s,a,col,lab=None):
    rr(c,x-34*s,y-110*s,68*s,110*s,8*s,col,a); c.drawCircle(x+20*s,y-52*s,5*s,P(BG,a))
    if lab: text(c,lab,x,y+38*s,28*s,DIM,a,600)
def hook(c,t):
    k="hook"; title(c,"100 doors, no going back",t); s=at(k,"one at a time"); pos=max(0,(t-s)*1.3) if t>s else 0
    c.save(); c.translate(-min(pos,9)*150,0)
    for i in range(24):
        x=300+i*150; d=pos-i; door(c,x,650,1.7,e(t,.1+i*.03),PANEL if d>1 else YEL if d>0 else "#5B6B8F",str(i+1))
        if d>1: line(c,x-35,500,x+35,600,RED,.8,8); line(c,x+35,500,x-35,600,RED,.8,8)
    q=e(t,at(k,"the very best"))*(1-e(t,at(k,"But there")+.5)); rr(c,1350-72,650-205,144,220,18,YEL,q,8); text(c,"the best one?",1350,415,48,YEL,q,800)
    c.restore(); text(c,"Say no, and they're gone",W/2,330,64,RED,e(t,at(k,"Say no")),800); text(c,"When do you say yes?",W/2,850,76,YEL,e(t,at(k,"So when")),900)
def dilemma(c,t):
    k="dilemma"; title(c,"Too early, or too late?",t); line(c,260,560,1660,560,DIM,1,8); a,b=at(k,"Say yes too early"),at(k,"Say yes too late")
    text(c,"Too early",430,360,90,TEAL,e(t,a),900); text(c,"nothing to compare",430,660,48,DIM,e(t,a+.5),600); text(c,"Too late",1490,360,90,RED,e(t,b),900); text(c,"the best is gone",1490,660,48,DIM,e(t,b+.5),600)
    u=e(t,a,1)*.12+e(t,b,1.2)*.76; man(c,260+1400*u,552,1.7,YEL); text(c,"Pick blindly: 1%",W/2,820,84,FG,e(t,at(k,"Pick blindly")),900)
def bars(c,t,upto,mark,a=1):
    for i in range(100):
        h=30+Q[i]*4.2; x=260+i*14; on=i<=upto; col=PANEL if not on else (YEL if i==RB and mark else DIM if i<37 else TEAL if i==HIT else "#5B6B8F"); rr(c,x,770-h,11,h,3,col,a)
def rule(c,t):
    k="rule"; title(c,"First 37: look, don't choose",t); s1=at(k,"Look at"); m=at(k,"Just remember"); s2=at(k,"Then, starting"); z=at(k,"who beats it")
    up=37*min(1,max(0,(t-s1)/(m-s1)))-1 if t<s2 else 36+(HIT-36)*min(1,(t-s2)/(z+.3-s2)); bars(c,t,int(up),t>m)
    line(c,260+37*14-1,240,260+37*14-1,800,FG,.6,3); text(c,"build the ruler",519,850,52,DIM,1,700); z2=at(k,"You were building"); line(c,260,800,260+(37*14-6)*e(t,z2,.8),800,YEL,1 if t>z2 else 0,8); text(c,"build the ruler",519,850,52,YEL,e(t,z2),700); text(c,"beats the ruler? take it",1220,850,52,TEAL,e(t,s2),700)
    if t>m: y=770-(30+Q[RB]*4.2); g=e(t,m,.8); line(c,260+RB*14,y,260+RB*14+(1660-260-RB*14)*g,y,YEL,1,4)
    if t>z+.3: text(c,"This one!",266+HIT*14,250,52,TEAL,e(t,z+.3),900)
def axes(c,ym,lab):
    x,y,w,h=300,250,1130,570
    for v in range(0,ym+1,20): yy=y+h-h*v/ym; line(c,x,yy,x+w,yy,PANEL,1,3); text(c,f"{v}%",x-22,yy+13,36,DIM,1,500,"r")
    text(c,lab,x+w/2,y+h+58,38,DIM,1,500); [text(c,str(v),x+w*v/99,y+h+40 if False else y+h+22+12,30,DIM,1,500) for v in (0,99)]
    return (lambda i:x+w*i/99),(lambda v:y+h-h*v*100/ym)
def curve(c,M,X,Y,n,col):
    p=skia.Path(); p.moveTo(X(0),Y(M[0])); [p.lineTo(X(i),Y(M[i])) for i in range(1,max(2,n))]; q=P(col,1,8); q.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(p,q)
def sweep(c,t):
    k="sweep"; title(c,"Every cutoff, 100,000 games each",t); X,Y=axes(c,40,"how many you look at first"); s=at(k,"I tried")+.2; n=int(100*min(1,max(0,(t-s)/5))); n>1 and curve(c,V.BEST,X,Y,n,TEAL); z=at(k,"the peak"); a=e(t,z)
    line(c,X(37),Y(.371),X(37),Y(0),YEL,a,4); c.drawCircle(X(37),Y(.371),16,P(YEL,a)); text(c,"look at 37",1470,360,64,YEL,a,900,"l"); text(c,"win 37%",1470,450,58,TEAL,e(t,at(k,"Also about")),900,"l")
def cost(c,t):
    k="cost"; title(c,"The worst case",t); a=at(k,"If the very best"); b=at(k,"stuck with"); w=1400; rr(c,260,430,w*.37-5,150,14,DIM,e(t,.2)); rr(c,260+w*.37,430,w*.63,150,14,PANEL,e(t,.2)); text(c,"first 37: never chosen",260+w*.185,640,42,DIM,e(t,.2),600); text(c,"the other 63",260+w*.685,640,42,DIM,e(t,.2),600)
    man(c,560,565,1.7,YEL,e(t,a)); text(c,"the best was here",560,390,50,YEL,e(t,a),800); man(c,1620,565,1.7,RED,e(t,b)); text(c,"stuck with the last",1520,390,50,RED,e(t,b),800); nb=at(k,"nobody after"); [(line(c,792+i*56-13,492,792+i*56+13,518,RED,1,7),line(c,792+i*56+13,492,792+i*56-13,518,RED,1,7)) for i in range(int(14*min(1,max(0,t-nb)/(b-nb))))]; text(c,"37%",W/2,840,150,RED,e(t,at(k,"Thirty-seven percent, again")),900)
def relax(c,t):
    k="relax"; title(c,"New goal: anyone in the top ten",t); X,Y=axes(c,100,"how many you look at first"); curve(c,V.BEST,X,Y,100,DIM); s=at(k,"Say anyone"); n=int(100*min(1,max(0,(t-s)/1.8))); n>1 and curve(c,V.TOP,X,Y,n,YEL); z=e(t,at(k,"about fifteen")); line(c,X(15),Y(V.TOP[15]),X(15),Y(0),TEAL,z,4); c.drawCircle(X(15),Y(V.TOP[15]),16,P(TEAL,z)); text(c,"look at 15",1470,400,64,TEAL,z,900,"l"); text(c,"win 82%",1470,490,58,YEL,e(t,at(k,"your success")),900,"l"); text(c,"gray: only the best",1470,700,36,DIM,1,500,"l")
def end(c,t):
    k="end"; b=at(k,"Settling"); text(c,"The best",560,380,100,RED,e(t,.1),900); text(c,"look at 37 · win 37%",560,480,50,DIM,e(t,.4),600); text(c,"Great",1360,380,100,TEAL,e(t,b),900); text(c,"look at 15 · win 82%",1360,480,50,DIM,e(t,b+.4),600); line(c,W/2,280,W/2,520,PANEL,1,4)
    for i in range(18): door(c,260+i*82,800,1.05,e(t,.3+i*.03),TEAL if i==3 else RED if i==7 else PANEL)
def thumb(c):
    text(c,"1 out of 100.",55,170,135,FG,1,900,"l"); text(c,"When do you stop?",55,320,115,FG,1,900,"l"); text(c,"37%",55,620,215,YEL,1,900,"l"); [door(c,730+i*92,640,1.25,1,YEL if i==3 else "#5B6B8F") for i in range(6)]
E.snd("rule",at("rule","who beats it")+.3,"ding"); E.snd("sweep",at("sweep","the peak"),"ding"); E.snd("relax",at("relax","your success"),"ding")
E.cli(dict(hook=hook,dilemma=dilemma,rule=rule,sweep=sweep,cost=cost,relax=relax,end=end),thumb)
