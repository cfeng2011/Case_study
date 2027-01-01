"""x13, the pictures: level 7 the final, the door, the same race once more, ten thousand races"""
import json
from scenes13b import *
from cast import crown                                  # en/x06/cast.py
OD=json.load(open(H13+"/odds.json")); A195=np.array(OD["a195"]); CALL=np.array(OD["all"]); STEPS=np.array(OD["steps"]); CUM=np.array(OD["cum"]); CHAMP,HALF,RANK,BOBN=OD["champ"],OD["half"],OD["rank"],OD["bob"]; JP,BI=IX9["jp"],IX9["bi"]
def path7():
    """the camera of the final: smooth, always with the leader"""
    tr=TR[7]; n=tr.nf; Y=tr.a[:n,[3*i+1 for i in range(tr.n)]]; m=np.where(np.isnan(Y),-1e9,Y).max(1); L=np.minimum(np.maximum.accumulate(np.maximum(m,400.)),RM.YW+150.); k=np.arange(-66,67); g=np.exp(-.5*(k/26.)**2); g/=g.sum(); return np.clip(np.convolve(np.pad(L,66,mode="edge"),g,"valid")-170.,540.,MA[7].H-540.)
CY=path7(); DRW=300.; GRD=930.
def icon(c,kind,x,y,r,t=0.):
    """sun, cloud or rain"""
    if kind!=1: c.save(); c.translate(x-(0 if kind==0 else r*.25),y-(0 if kind==0 else r*.25)); q=r*(.62 if kind==0 else .48); c.rotate(t*20); [c.drawLine(q*1.25*math.cos(a),q*1.25*math.sin(a),q*1.6*math.cos(a),q*1.6*math.sin(a),P(GOLD,1,r*.12)) for a in [j*PI/4 for j in range(8)]]; c.drawCircle(0,0,q,P(GOLD)); c.restore()
    if kind>0: [c.drawCircle(x+r*X,y+r*Y,r*R_,P("#DCE6FF")) for X,Y,R_ in((-.42,.12,.34),(0,-.06,.44),(.42,.12,.34))]; rr(c,x-.72*r,y+.06*r,1.44*r,.42*r,.2*r,"#DCE6FF")
    if kind==1: [c.drawLine(x+r*X,y+.62*r+r*.10*math.sin(t*9+j),x+r*X-.10*r,y+.95*r+r*.10*math.sin(t*9+j),P("#4DA3FF",1,r*.13)) for j,X in enumerate((-.40,0.,.40))]
def steel(c,x,y,r,an=0.):
    """a marble without a flag"""
    c.drawCircle(x+r*.1,y+r*.22,r*1.02,P("#02040F",.35)); c.drawCircle(x,y,r,skia.Paint(AntiAlias=True,Shader=rad(x-r*.35,y-r*.42,r*1.65,(("#FFFFFF",1,0),("#AEB9DA",1,.35),("#5A678F",1,.78),("#2B3357",1,1)))))
def card(c,x,y,w,h,k,a=1.,bg="#0A1030"): rr(c,x,y,w,h,34,bg,.93*a); rr(c,x,y,w,h,34,k,a,5)
class SceneC(SceneB):
    def ranking(s,c,t):
        """the final: who is where, and how far it still is"""
        S_=s.S7(t); o=rank7(S_); tr=TR[7]; R,_,_,_=tr.at(S_); kb=tr.kb; R=R.copy(); text(c,"THE RACE",1632,372,30,"#9FB0FF",.9,900); X=1876.; y0,y1=GY+12,GY+GH-22; Y_=lambda y: y0+(y1-y0)*min(1.,max(0.,y/RM.YW)); c.drawLine(X,y0,X,y1,P("#6E7BC8",.7,8)); [c.drawRect(skia.Rect.MakeXYWH(X-20+10*i,y1+6+(i%2)*8,10,8),P("#FFFFFF")) for i in range(4)]; [c.drawRect(skia.Rect.MakeXYWH(X-20+10*i,y1+6+((i+1)%2)*8,10,8),P("#0A0E26")) for i in range(4)]
        for p in range(6): text(c,str(p+1),1386,GY+(p+.5)*57+13,36,"#6E7BC8",1,900)
        for i,p in sorted(o.items(),key=lambda q:-q[1]):
            cc=tr.ids[i]; y=GY+(p+.5)*57; out=t>=DIE[cc]; k=GOLD if p<.5 and not out else "#9FB0FF"; rr(c,1410,y-25,430,50,14,dark(k,.70),.95); rr(c,1410,y-25,430,50,14,k,.35 if out else .9,2.5); small(c,cc,1440,y,20,0.,.35 if out else 1.); text(c,UP9[cc],1474,y+12,fit(UP9[cc],34,900,250 if out else 350),"#8A93B8" if out else "#FFFFFF",1,900,"l"); out and text(c,"EATEN",1828,y+11,26,RED,1,900,"r")
            if not out and R[i,1]==R[i,1]: small(c,cc,X,Y_(float(R[i,1])),13)
        if len(kb) and S_>TGO and float(kb[0][1])>0: c.drawCircle(X,Y_(float(kb[0][1])),16,P("#FFB25A")); c.drawCircle(X,Y_(float(kb[0][1])),12,P("#000000")); [c.drawCircle(X+z*5,Y_(float(kb[0][1]))-2,3.2,P("#FFFFFF")) for z in(-1,1)]
    # ---- level 7 ------------------------------------------------------------------------------------------------------------------
    def do_final(s,c,t,a,b,k):
        def draw():
            S_=sec(7,t); g0=GO["7"]; f=S_*60; i=int(min(len(CY)-2,max(0,f))); u=min(1.,max(0.,f-i)); cy=CY[i]*(1-u)+CY[i+1]*u; c.save(); c.translate(0,540-cy); R,kb=s.chamber(c,7,S_,t,tags=range(195),trail=True,f0=34); kb and s.shout(c,t,7,S_,kb); c.restore()
            w0=W("g1","and Bob",-.05); v=ease((t-w0)/.35)*(1-ease((t-W("g1","Only the",.5))/.4)); v>0 and bob(c,660,-330+390*v,RB(189),t,look=(0,-.9),gulp=.5+.3*math.sin(t*5),brow=.7,hot=1.3)
            s.title(c,t,7,a,W("g1","It's a long",-.05)); big(c,"ONLY THE FIRST ONE GETS OUT",660,560,76,t,W("g1","Only the",-.05),AT["g2"],"#FFFFFF",out=20); big(c,"GO!",660,600,320,t,g0-.03,g0+.7,GREEN,out=54); y=112
            for k_,tx,col,d in(("g3","JAPAN LEADS!",GOLD,1.6),("g4","DOMINICAN REP. LEADS!",GOLD,1.9),("g5","GREECE LEADS!",GOLD,1.9),("g7","I CAN SMELL YOU.","#FFC98A",1.7),("g9","UPHILL!","#FFFFFF",1.5),("g11","JAPAN FALLS THROUGH!",GREEN,2.1),("g12","JAPAN!!!",GREEN,2.4)): big(c,tx,660,y,fit(tx,112,900,1180),t,AT[k_]-.05,AT[k_]+d,col,out=26)
            big(c,"MALI IS GONE!",660,y,104,t,AT["g8"]-.05,W("g8","rkiye",-.16),RED,out=26); big(c,"TÜRKIYE IS GONE!",660,y,104,t,W("g8","rkiye",-.15),Z_("g8")+.5,RED,out=26)
        s.level(c,t,7,a,b+9,draw,mini=1-ease((t-W("g1","and Bob",-.05))/.3))
    def do_win(s,c,t,a,b,k):
        """out in the sun; then Bob in the door"""
        c.drawRect(skia.Rect.MakeWH(1920,1080),lin(0,0,0,1080,(("#3FA9F5",0),("#A9E0FF",.62),("#E9F9FF",1)))); c.save(); c.translate(1640,150); c.rotate(t*6); [c.drawPath(poly([(0,0),(900*math.cos(j*PI/8-.06),900*math.sin(j*PI/8-.06)),(900*math.cos(j*PI/8+.06),900*math.sin(j*PI/8+.06))]),P("#FFFFFF",.13)) for j in range(16)]; c.restore(); c.drawCircle(1640,150,88,skia.Paint(AntiAlias=True,Shader=rad(1630,140,96,(("#FFFBE0",1,0),("#FFD84A",1,1)))))
        for j,(x,y,q) in enumerate(((1150,150,.9),(1830,330,.7),(140,210,.8))): X=(x+t*9*(1+j*.3))%2200-120; [c.drawCircle(X+q*dx,y+q*dy,q*r_,P("#FFFFFF",.9)) for dx,dy,r_ in((-70,8,42),(-20,-18,58),(40,-8,50),(86,14,34))]; rr(c,X-106*q,y+4*q,222*q,44*q,22*q,"#FFFFFF",.9)
        for y,h,k_,ph in((760,90,"#7CCB6E",.4),(820,70,"#5DB85A",2.)): p=skia.Path().moveTo(0,1080); [p.lineTo(x,y+h*math.sin(x*.0032+ph)) for x in range(0,1961,40)]; p.lineTo(1960,1080).close(); c.drawPath(p,P(k_))
        tF=W("h2","Now he",-.05); tB=W("h2","He ate",-.05); tM=AT["h2"]-.05; sh=(6*math.sin(t*47)*max(0.,math.sin((t-tF)*6.)) if t>tF else 0.); X=600.+sh; w=DRW; H_=430.
        # the tower
        c.drawRect(skia.Rect.MakeLTRB(X-360,-10,X+360,GRD),lin(X-360,0,X+360,0,(("#1A2358",0),("#3C4AA0",.35),("#2C3885",.7),("#141B48",1)))); [c.drawLine(X-360,y,X+360,y,P("#0B1030",.55,5)) for y in(60,210,360)]; [bolt(c,X+q*330,y,11,"#9FB0FF") for y in range(40,920,85) for q in(-1,1)]
        arch=skia.Path().moveTo(X-w/2,GRD).lineTo(X-w/2,GRD-H_+w/2).arcTo(skia.Rect.MakeLTRB(X-w/2,GRD-H_,X+w/2,GRD-H_+w),180,180,False).lineTo(X+w/2,GRD).close(); c.drawPath(arch,P("#FFD24A",1,34)); c.drawPath(arch,P("#0B1030",.5,8)); c.save(); c.clipPath(arch,skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeLTRB(X-w,GRD-H_,X+w,GRD),skia.Paint(Shader=rad(X,GRD-200,330,(("#3A1348",1,0),("#0A0620",1,1)))))
        if t>tM: u=ease((t-tM)/.5); v=ease((t-tB)/.5); R=(90+(RB(194)-90)*v)*(1+.03*math.sin((t-tF)*6)*(t>tF)); bob(c,X-sh*.4,GRD-205+(1-u)*300,R,t,look=(.7,.05) if t<tF else (.9*math.sin(t*2.1),.2),say=lips(t,"B"),gulp=.45*(tB<t<tB+1.2)*abs(math.sin(t*11)),brow=.5 if t<tF else -.6,hot=1.2)
        c.restore(); c.drawPath(arch,P("#FFE9A0",1,6)); rr(c,X-130,GRD-H_-112,260,84,16,"#0B1030"); rr(c,X-130,GRD-H_-112,260,84,16,GREEN,1,5); text(c,"EXIT",X,GRD-H_-48,64,GREEN,1,900)
        if t>tF: [(c.save(),c.translate(X+q*(w/2+18+230*v_),GRD-H_*(.25+.13*j)+900*v_*v_-260*v_),c.rotate(300*v_),rr(c,-17,-11,34,22,4,"#FFD24A"),c.restore()) for q in(-1,1) for j in range(5) for v_ in[(t-tF-.05*j)] if 0<v_<1.3]
        c.drawRect(skia.Rect.MakeLTRB(0,GRD,1920,1080),lin(0,GRD,0,1080,(("#58B84F",0),("#2F8F3E",1)))); [c.drawLine(x,GRD+4,x+6*math.sin(t*2+x),GRD-16-9*math.sin(x*1.7),P("#58B84F",1,5)) for x in range(6,1920,17)]
        # Japan is free
        t0=a+.12; u=t-t0; x=600+(1180-600)*min(1.,max(0.,u)/1.0); R=96.; yG=GRD-R+14
        if u>0:
            y=yG-(330*4*u*(1-u) if u<1 else 120*abs(math.sin((u-1)*5.2))*(.35+.65*math.exp(-.35*(u-1)))); c.drawOval(skia.Rect.MakeXYWH(x-R*.8,GRD+4,R*1.6,24),P("#0B3014",.35)); ball(c,JP,x,y,R,t,say=.5,mood=1.2,look=(.2,.3),roll=(u*6.283 if u<1 else 0.)); cu=pop(t,t0+1.05,.3,.4); cu>0 and crown(c,x,y-R*.82,R*1.25*cu)
        s.duo(c,t,1480.,1760.,1052.,270.,cards=False,gk_=dict(look=(-.8,.1),cheer=1. if t<tM else 0.),mk_=dict(look=(-.8,.1),cheer=1. if t<tM else 0.)); confetti13(c,t,t0,190,5)
        big(c,"JAPAN ESCAPES!",1428,210,106,t,a+.35,tM,"#FFFFFF",out=34); big(c,"1 OUT OF 195",1428,335,100,t,W("h1","One out",-.05),tM,GOLD,out=28); big(c,"194 COUNTRIES LATER",1428,220,78,t,tB,tF,"#FFC98A",out=26)
        if t>=tF and t<AT["h3"]:
            big(c,"TOO BIG FOR THE DOOR!",1428,220,74,t,tF,AT["h3"],RED,out=24)
        big(c,"I'M NOT FAT.",1428,210,112,t,AT["h3"]-.05,b,"#FFC98A",out=32); big(c,"I'M MASSIVE.",1428,345,118,t,W("h3","massive",-.25),b,"#FFC98A",out=34)
    # ---- the same race once more --------------------------------------------------------------------------------------------------
    def do_same(s,c,t,a,b,k):
        s.sky(c,t); t2=AT["i2"]-.05; tm=W("i2","All the",-.05); t3=AT["i3"]-.05; tx=W("i3","I only",-.05)
        if t<tm:
            c.drawOval(skia.Rect.MakeXYWH(960-420,800,840,90),P("#FFE9A0",.16)); rr(c,790,690,340,190,20,"#3C4AA0"); rr(c,790,690,340,26,13,"#9FB0FF"); text(c,"1",960,830,130,GOLD,1,900,out=18); R=150; y=548-8*abs(math.sin(t*3.2)); ball(c,JP,960,y,R,t,mood=1.2); crown(c,960,y-R*.82,R*1.2); big(c,"THE BEST COUNTRY IN THE WORLD?",960,150,104,t,a+.15,t2,GOLD,out=28); big(c,"OR THE LUCKIEST?",960,150,132,t,t2,tm,"#FFFFFF",out=32); s.duo(c,t,330.,1590.,1050.,330.,cards=False)
        elif t<t3:
            L=[JP,IX9["va"],IX9["in"],IX9["us"],IX9["nr"]]; rr(c,180,668,1560,26,12,"#6E7BC8")
            for j,i in enumerate(L):
                x=960+(j-2)*310; u=pop(t,tm+.07*j,.22,.2); v=ease((t-tm-.75-.10*j)/.25); y=668-118
                if u<=0: continue
                c.save(); c.translate(x,y); c.scale(u,u); (ball(c,i,0,0,118,t,mood=.8) if v<1 else None); v>0 and (c.saveLayerAlpha(skia.Rect.MakeLTRB(-170,-170,170,170),int(255*v)),steel(c,0,0,118),c.restore()); c.restore(); text(c,UP9[i],x,752,fit(UP9[i],40,900,290),"#FFFFFF",u,900)
            big(c,"ALL MARBLES ARE THE SAME",960,190,120,t,tm,t3,"#FFFFFF",out=30); big(c,"SAME SIZE     SAME WEIGHT     SAME BOUNCE",960,900,64,t,W("i2","exactly",-.05),t3,GOLD,out=16)
        else:
            z=.60; c.save(); c.translate(70,200); rr(c,-8,-8,TW*z+16,700+16,26,"#4A58A8"); c.clipRect(skia.Rect.MakeWH(TW*z,700)); c.scale(z*1.22,z*1.22); c.translate(-119,0); c.save(); c.clipRect(skia.Rect.MakeWH(TW,1080)); R,_=s.chamber(c,1,2.45,t,mark={1} if t>=tx else None); c.restore(); c.restore(); q=z*1.22; mx,my=70+(float(R[1,0])-119)*q,200+float(R[1,1])*q
            big(c,"THE SAME RACE AGAIN",960,128,112,t,t3,tx,"#FFFFFF",out=28); big(c,"1 MARBLE IS MOVED",960,128,112,t,tx,b,GOLD,out=28); u=pop(t,tx+.35,.35,.1)
            if u>0:
                CX_,CY_,R_=1440.,570.,350.*u; c.drawLine(mx,my,CX_-R_*.94,CY_-R_*.2,P(GOLD,.8,5)); c.drawLine(mx,my,CX_-R_*.6,CY_+R_*.78,P(GOLD,.8,5)); ringmark(c,mx,my,24,t,GOLD,1,6); c.drawCircle(CX_,CY_,R_,P("#0A1030")); c.save(); p=skia.Path().addCircle(CX_,CY_,R_); c.clipPath(p,skia.ClipOp.kIntersect,True); c.translate(CX_,CY_); c.scale(u,u)
                for i in range(-2,3):
                    for j in range(-2,3):
                        if (i,j)!=(0,0): X,Y=(i+.5*(j%2))*392.,j*339.; c.drawCircle(X,Y,190,skia.Paint(AntiAlias=True,Shader=rad(X-60,Y-74,296,(("#3B4A86",1,0),("#1B2450",1,1)))))
                c.drawCircle(0,0,190,skia.Paint(AntiAlias=True,Shader=rad(-64,-80,310,(("#DDE6FF",1,0),("#7F90C8",1,.55),("#3A4886",1,1))))); text(c,"1 ATOM",0,-52,74,"#FFFFFF",1,900,out=14); v=ease((t-W("i3","by less",-.05))/.4); v>0 and (arrow(c,-44,46,-44+88*v,46,RED,17),text(c,"THE MOVE",0,122,50,"#FFFFFF",v,900,out=11)); c.restore(); c.drawCircle(CX_,CY_,R_,P(GOLD,1,10))
            big(c,"BY LESS THAN 1 ATOM",1440,1012,70,t,W("i3","by less",-.05),b,"#FFFFFF",out=18)
    def do_split(s,c,t,a,b,k):
        s.sky(c,t); S_=sec(1,t,"x"); g0=GO["x"]; z=.70; RA=TR[1].at(S_)[0].copy(); RB_=AGAIN[0].at(S_)[0].copy(); d=np.nan_to_num(np.hypot(RA[:,0]-RB_[:,0],RA[:,1]-RB_[:,1]),nan=99.); D_={int(i) for i in np.flatnonzero(d>6.)}; n=len(D_); tw3=W("i4","And a few",-.05)
        for j,(M,x0,tt,col) in enumerate(((MA,24.,"THE FIRST RACE","#FFFFFF"),(MB,972.,"THE SAME RACE, 1 MARBLE MOVED",GOLD))): rr(c,x0-7,134,TW*z+14,756+14,24,"#4A58A8"); c.save(); c.translate(x0,141); c.clipRect(skia.Rect.MakeWH(TW*z,756)); c.scale(z,z); s.cam(c,t,[(0,660,540,1.),(g0-1.1,660,540,1.),(g0-.1,660,262,2.15),(tw3-.1,660,300,2.15),(tw3+1.1,660,540,1.)]); s.chamber(c,1,S_,t,M,mark=D_ if n<60 else None); c.restore(); c.restore(); text(c,tt,x0+462,104,fit(tt,62,900,900),col,1,900,out=16)
        q=max(0.,S_-TGO); card(c,330,922,1260,136,GOLD if n else "#8FA2FF"); text(c,str(n),470,1024,110 if n<100 else 96,RED if n else "#FFFFFF",1,900); text(c,"MARBLES ARE SOMEWHERE ELSE" if n!=1 else "MARBLE IS SOMEWHERE ELSE",600,1006,46,"#FFFFFF",1,900,"l"); text(c,f"{q:.1f} s",1562,1046 if 0 else 1006,40,"#9FB0FF",1,900,"r") if t>g0 else None
        n==0 and big(c,"NO DIFFERENCE",960,620,110,t,W("i4","you can't",-.05),W("i4","Then one",-.1),"#FFFFFF",out=28); big(c,"LEFT INSTEAD OF RIGHT",960,830,92,t,W("i4","goes left",-.05),W("i4","It bumps",-.06),GOLD,out=24); big(c,"BUMP!",960,830,120,t,W("i4","It bumps",-.05),tw3-.1,RED,out=28); big(c,"GO!",960,520,260,t,g0-.03,g0+.55,GREEN,out=46)
    def do_chaos(s,c,t,a,b,k):
        s.sky(c,t); tb=W("i5","And Burundi",-.05); t6=AT["i6"]-.05; tw_=W("i6","the weather",-.35)
        if t<t6:
            for x0,i,tt,sub,ta,ok in((90,JP,"THE FIRST RACE","WINNER: JAPAN",a+.05,1),(980,BI,"1 MARBLE MOVED","WINNER: BURUNDI",tb,1)):
                u=pop(t,a+.05,.22,.1); c.save(); c.translate(x0+425,560); c.scale(u,u); c.translate(-425,-400); card(c,0,0,850,800,GOLD if x0>500 else "#8FA2FF"); text(c,tt,425,86,62,GOLD if x0>500 else "#FFFFFF",1,900)
                if x0<500 or t>=tb: v=pop(t,a+.15 if x0<500 else tb,.25,.3); ball(c,i,425,360,150*v,t,mood=1.1); crown(c,425,360-150*.82*v,180*v); text(c,sub,425,620,fit(sub,72,900,780),"#FFFFFF",v,900)
                if x0>500 and t>=a+.45: v=pop(t,a+.45,.25,.2); q=ease((t-tb)/.3); X,Y,R=425+(0-0)*q,360+(300+50)*q*1.0,150*(1-.62*q); (t<tb) and (small(c,JP,425,360,150*v,0.,.55),cross(c,425,360,95*v,1.,20),text(c,"OUT IN LEVEL 4",425,620,76,RED,v,900)); t>=tb and (small(c,JP,210,722,40,0.,.6),cross(c,210,722,26,1.,7),text(c,"JAPAN: OUT IN LEVEL 4",270,738,42,"#FF8A94",1,900,"l"))
                c.restore()
        else:
            big(c,"THAT'S CHAOS",960,170,170,t,t6,b,GOLD,out=40); day=int(max(0.,(t-tw_)/.055)); rg=np.random.default_rng(5); base=[0,0,2,1,2,0,1]
            for j in range(30):
                u=pop(t,t6+.25+.018*j,.18,.2); x=215+(j%10)*166; y=390+(j//10)*236
                if u<=0: continue
                sure=max(0.,1-j/13.); card_=mixc("#2A3A86","#131A44",1-sure); c.save(); c.translate(x,y); c.scale(u,u); rr(c,-74,-100,148,206,20,card_); rr(c,-74,-100,148,206,20,"#8FA2FF",.5,2.5); text(c,"TODAY" if j==0 else f"DAY {j+1}",0,-66,26,"#C9D3FF",1,900)
                if j<7: icon(c,base[j],0,16,48,t)
                elif j<14: icon(c,int((math.sin(j*12.9+math.floor(t*(j-4)*.9)*7.7)*43758.5)%3),0,16,48,t)
                else: text(c,"?",0,56,120,"#8FA2FF" if j<29 else RED,1,900)
                c.restore()
    # ---- ten thousand races -------------------------------------------------------------------------------------------------------
    def do_quizl(s,c,t,a,b,k):
        s.sky(c,t); th=W("j1","How many",-.1); big(c,"195 COUNTRIES",725,420,150,t,W("j1","One hundred",-.05),th,"#FFFFFF",out=36); big(c,"195 RACES",725,620,150,t,W("j1","one hundred",-.05),th,GOLD,out=36)
        if t>=th: s.quiz(c,t,a if t<a else th-.1,b,"j1",[("HOW MANY COUNTRIES","How many"),("NEVER WIN?","never win")],("NONE","ABOUT 20","OVER 60"),("A: none","B: about","Or C"),2,"luck","j2",box=(70,80,1310,960))
        s.duo(c,t,1520.,1765.,1066.,270.,cards=False); bob(c,1640.,300.,92.,t,look=(-.6,.3))
    def do_first195(s,c,t,a,b,k):
        """every country in the column of its number of wins"""
        s.sky(c,t); m=int(A195.max()); ROW=9; L=[[i for i in ALPH9 if A195[i]==v] for v in range(m+1)]; nc=[max(1,-(-len(q)//ROW)) for q in L]; gap=74.; d=min(64.,(1840-gap*m)/sum(nc)); x=960-(d*sum(nc)+gap*m)/2; y1=905.; tt=AT["j3"]-.05; t<AT["j4"]-.05 and text(c,"195 RACES: WHO WON HOW OFTEN?",960,118,82,GOLD,1,900,out=20)
        for v,q in enumerate(L):
            w=nc[v]*d; hot=v>=int(A195.max())-1 and t>tt; cold=v==0; col=RED if cold else GOLD if hot else "#8FA2FF"; u0=a+.10+.22*v
            for j,i in enumerate(q): u=min(1.,max(0.,(t-u0-.008*j)/.35)); X=x+(j//ROW+.5)*d; Y=y1-(j%ROW+.5)*d; u>0 and small(c,i,X,Y-900*(1-u)**2,d*.46*(1.12+.10*math.sin(t*9+i) if hot else 1),0.,.42 if cold and t>u0+1. else 1.)
            f=pop(t,u0+.3,.2,.1); rr(c,x-8,y1+6,w+16,8,4,col,min(1,f)); text(c,"NEVER" if v==0 else f"{v}x",x+w/2,y1+78,min(70,max(44,w*.5)),col,min(1,f),900,out=14); text(c,str(len(q)),x+w/2,y1-min(ROW,len(q))*d-22,min(84,40+w*.16),"#FFFFFF",min(1,f),900,out=14); x+=w+gap
        big(c,"LUCK DOESN'T TAKE TURNS",960,122,104,t,AT["j4"]-.05,b,"#FFFFFF",out=26)
    def count(s,t,t0,t1): """how many races are finished"""; u=min(1.,max(0.,(t-t0)/(t1-t0))); return float(195*(OD["n"]/195)**(u*u*(3-2*u)))
    def do_tenk(s,c,t,a,b,k):
        """the numbers run"""
        s.sky(c,t); n=s.count(t,a+.15,W("k1","Now everybody",.1)); q=min(len(STEPS)-1,int(np.searchsorted(STEPS,n))); p=max(0,q-1); u=0. if q==p else (n-STEPS[p])/max(1,STEPS[q]-STEPS[p]); N_=CUM[p]+(CUM[q]-CUM[p])*min(1.,max(0.,u)); text(c,f"{int(round(n)):,} RACES",960,122,120,GOLD,1,900,out=28); d=114.; x0=960-15*124/2
        for j,i in enumerate(ALPH9): x=x0+(j%15+.5)*124; y=202+(j//15)*65; v=int(N_[i]); small(c,i,x-28,y,24,0.,.35 if v==0 else 1.); text(c,str(v),x+4,y+13,36,"#FFFFFF" if v else "#6E7BC8",1,900,"l")
        big(c,"EVERYBODY WINS: ABOUT 50 TIMES",960,1040 if 0 else 560,92,t,W("k1","About",-.05),b,GREEN,out=26)
    def hist(s):
        """all countries piled up by their number of wins"""
        lo=int(CALL.min())//3*3; hi=int(CALL.max()); nb=(hi-lo)//3+1; B=[[] for _ in range(nb)]; [B[(int(CALL[i])-lo)//3].append(i) for i in sorted(range(195),key=lambda i:(CALL[i],i))]; m=max(map(len,B)); d=min(1560/nb/2.08,700/(-(-m//2))); return lo,nb,B,m,d
    def do_curve(s,c,t,a,b,k):
        s.sky(c,t); lo,nb,B,m,d=s.places("hist",s.hist); w=min(118.,1560/nb); x0=800-w*nb/2 if 0 else 60.; y1=985.; tb=W("k2","it's the bell",-.05); t3=AT["k3"]-.05; t5=AT["k5"]-.05; t6=AT["k6"]-.05; cx=lambda q:x0+(q+.5)*w; POS={}
        text(c,f"{OD['n']:,} RACES: WHO WON HOW OFTEN?",960,86,66,GOLD,1,900,out=18); c.drawLine(x0,y1+4,x0+w*nb,y1+4,P("#8FA2FF",1,6))
        for q,L in enumerate(B):
            text(c,f"{lo+3*q}-{lo+3*q+2}",cx(q),y1+46,min(30,w*.30),"#9FB0FF",1,900)
            for j,i in enumerate(L): t0=a+.12+.016*j+.010*((i*7)%11); u=min(1.,max(0.,(t-t0)/.42)); Y=y1-(j//2+.5)*d; X=cx(q)+((j%2)-.5)*d*(1 if j^1<len(L) else 0); POS[i]=(X,Y); u>0 and small(c,i,X,Y-1000*(1-u*u),d*.47)
        # the bell of level 1
        v=ease((t-tb)/.9)
        if v>0:
            M=CALL.mean(); S=CALL.std(); xs=np.linspace(-.5,nb-.5,140); ys=195*3*np.exp(-.5*(((lo+3*xs+1)-M)/S)**2)/(S*2.5066); pts=[(float(cx(p)),float(y1-y*d/2)) for p,y in zip(xs,ys)]; n=max(2,int(len(pts)*v)); c.drawPath(poly(pts[:n]),P("#050818",.8,20)); c.drawPath(poly(pts[:n]),P(GOLD,1,10))
        u=pop(t,tb-.1,.25,.1)*(1-ease((t-t3+.1)/.25))
        if u>0: c.save(); c.translate(1640,370); c.scale(u,u); z=.36; rr(c,-TW*z/2-8,-1080*z/2-8,TW*z+16,1080*z+16,20,GOLD); c.save(); c.translate(-TW*z/2,-1080*z/2); c.clipRect(skia.Rect.MakeWH(TW*z,1080*z)); c.scale(z,z); s.chamber(c,1,99.,t); c.restore(); text(c,"LEVEL 1",0,-1080*z/2-26,54,"#FFFFFF",1,900,out=14); c.restore()
        if t>t3:
            X,Y=POS[CHAMP]; ringmark(c,X,Y,d*.62,t,GOLD,1,6); u=pop(t,t3,.25,.2)*(1-ease((t-t6+.1)/.2)); c.save(); c.translate(1590,316); c.scale(max(.001,u),max(.001,u)); u>0 and (card(c,-300,-200,600,400,GOLD),text(c,"CHAMPION",0,-140,46,GOLD,1,900),small(c,CHAMP,0,4,68),crown(c,0,4-68*.84,84),text(c,UP9[CHAMP],0,126,fit(UP9[CHAMP],60,900,540),"#FFFFFF",1,900),text(c,f"{int(CALL[CHAMP])} WINS",0,182,50,GOLD,1,900)); c.restore()
        if t5<t<t6:
            tq=W("k5","And in",-.05)
            for j,(tt,rk,nn,ta) in enumerate(((("RACES 1 - 5,000" if (np.array(OD["h1"])==OD["h1"][HALF]).sum()==1 else "RACES 1 - 5,000 (TIED)"),1,OD["h1"][HALF],W("k5","After",-.05)),("RACES 5,001 - 10,000",RANK,OD["h2"][HALF],tq))):
                u=pop(t,ta,.25,.12); k_=GREEN if j==0 else RED
                if u>0: c.save(); c.translate(1590,622+j*190); c.scale(u,u); card(c,-300,-84,600,168,k_); small(c,HALF,-222,8,52); text(c,tt,45,-38,32,"#C9D3FF",1,900); text(c,UP9[HALF],-146,38,fit(UP9[HALF],44,900,186),"#FFFFFF",1,900,"l"); text(c,f"#{rk}",272,50,84 if rk<100 else 76,k_,1,900,"r"); c.restore()
        if t>t6: u=ease((t-t6)/.35); bob(c,1590,360-500*(1-u),150,t,look=(-.3,.2),say=lips(t,"B"),brow=.3); big(c,"WHEN NOBODY GETS OUT:",1590,690,45,t,W("k7","You win",-.05),b,"#FFFFFF",out=14); big(c,f"{BOBN} WINS",1590,800,112,t,W("k7","That's",-.05),b,"#FFC98A",out=28)
        s.duo(c,t,1440.,1770.,1072.,150.,cards=False) if 0 else None
    def do_table(s,c,t,a,b,k):
        """everybody's number, in three pages"""
        h=(b-a)/3; pg=min(2,int((t-a)/h)); L=ALPH9[pg*65:pg*65+65]; p0=a+pg*h; c.drawRect(skia.Rect.MakeWH(1920,1080),P("#0B1030")); text(c,"WINS IN 10,000 RACES",40,72,60,GOLD,1,900,"l"); text(c,f"PAUSE!  PAGE {pg+1} OF 3",1880,70,48,"#FFFFFF" if math.sin(t*6)>-.4 else GOLD,1,900,"r")
        for j,i in enumerate(L):
            q,r=divmod(j,13); x=24+q*376; y=102+r*74.5; u=min(1.,max(0.,(t-p0-.004*j)/.15)); v=int(CALL[i]); hot=i==CHAMP; rr(c,x,y,366,66,16,"#5A4206" if hot else "#18225A",u); small(c,i,x+38,y+33,26,0.,u); text(c,UP9[i],x+74,y+45,fit(UP9[i],33,800,216),"#FFFFFF",u,800,"l"); text(c,str(v),x+352,y+47,40,GOLD,u,900,"r")
    def do_last(s,c,t,a,b,k):
        s.sky(c,t); t3=AT["l3"]-.05; t4=AT["l4"]-.05; t5=W("l5","Subscribe",-.05); tr_=W("l2","and I'll",-.05)
        if t<t3:
            u=pop(t,a+.05,.25,.12); c.save(); c.translate(960,380); c.scale(u,u); rr(c,-700,-170,1400,340,60,"#FFFFFF"); c.drawPath(poly([(-380,160),(-460,262),(-250,160)]),P("#FFFFFF")); n=int(max(0.,(t-a-.35)/.06)); tt="My country is"; text(c,tt[:n],-610,-20,92,"#15204A",1,800,"l"); n>len(tt) and [small(c,IX9[q],140+j*112,-52+10*math.sin(t*7+j),48) for j,q in enumerate(("in","ph","br","ng","us")[:max(1,int((t-a-1.2)/.22))])]; text(c,"Which race did it win first?",-610,104,76,"#5A6AA8",1 if t>tr_ else 0,800,"l"); c.restore(); big(c,"WRITE IT IN THE COMMENTS",960,690,104,t,a+.5,t3,GOLD,out=28)
        elif t<t4+.0:
            big(c,"WHO CHASES THEM NEXT?",960,170,130,t,t3,t4,GOLD,out=34)
            for j,(tt,x) in enumerate((("A SNAKE?",380),("A FLOOD?",960),("A ROBOT?",1540))):
                u=pop(t,t3+.25+.28*j,.25,.25)
                if u<=0: continue
                c.save(); c.translate(x,500); c.scale(u,u); card(c,-250,-230,500,500,"#8FA2FF"); q=P("#050818",1); w_=t*3
                if j==0: p=skia.Path().moveTo(-170,110); [p.lineTo(-170+i*8,60+50*math.sin(i*.28+w_)) for i in range(38)]; c.drawPath(p,P("#48D07A",1,54)); X,Y=-170+37*8,60+50*math.sin(37*.28+w_); c.drawCircle(X+14,Y-6,48,P("#48D07A")); [(c.drawCircle(X+14+z*18,Y-24,14,P("#FFFFFF")),c.drawCircle(X+18+z*18,Y-22,7,P("#050818"))) for z in(-1,1)]; c.drawLine(X+60,Y+8,X+96,Y+8+6*math.sin(t*12),P(RED,1,8))
                elif j==1: [c.drawPath((lambda p:(p.moveTo(-226,210),[p.lineTo(-226+i*12,y_+26*math.sin(i*.42+w_*q_)) for i in range(39)],p.lineTo(230,210),p.close(),p)[-1])(skia.Path()),P(k_,.95)) for y_,k_,q_ in((-40,"#2F6BE0",1.),(40,"#4DA3FF",-1.3),(110,"#9AD4FF",1.6))]
                else: rr(c,-120,-110,240,200,30,"#AEB9DA"); rr(c,-150,104,300,110,26,"#7F8CB8"); c.drawLine(0,-110,0,-160,P("#AEB9DA",1,12)); c.drawCircle(0,-166,17,P(RED,.6+.4*math.sin(t*8))); [(c.drawCircle(z*52,-36,34,P("#050818")),c.drawCircle(z*52+8*math.sin(t*2),-36,16,P(RED))) for z in(-1,1)]; [rr(c,-80+i*34,34,26,26,4,"#FFFFFF") for i in range(5)]
                text(c,tt,0,-166+420,60 if 0 else 0.1,"#FFFFFF",0,900); c.restore(); text(c,tt,x,856,70,"#FFFFFF",min(1,u),900,out=18)
            s.duo(c,t,250.,1690.,1072.,190.,cards=False)
        else:
            u=ease((t-t4)/.35); R=120+70*u; bob(c,960,430,R,t,look=(0,-.1),say=lips(t,"B"),smile=1.,tools=1. if t<t5 else 0.,brow=.4,hot=1.2); big(c,"I'M STILL HUNGRY.",960,800,110,t,t4+.25,t5,"#FFC98A",out=28); s.duo(c,t,300.,1620.,1060.,290.,cards=False)
            if t>t5: v=pop(t,t5,.3,.25); c.save(); c.translate(960,790); c.scale(v,v); rr(c,-330,-82,660,164,42,"#FFFFFF"); rr(c,-320,-72,640,144,36,"#FF2D46"); text(c,"SUBSCRIBE",0,34,96,"#FFFFFF",1,900); c.restore(); big(c,"WE NEED A BIGGER DOOR",960,980,76,t,W("l5","We need",-.05),b+1,GOLD,out=20)
