"""x16, pictures 1: the first coin, the rules, the first quiz, the wall of flags, rounds 2 to 10 (one flag = one million people)"""
from show16 import *
def card16(c,x,y,w,h,k,tx,col,f):
    """a card of the rules: picture on top, words below"""
    if k<=0: return
    c.save(); c.translate(x,y); c.scale(k,k); rr(c,-w/2+6,-h/2+12,w,h,40,"#02040F",.5); rr(c,-w/2,-h/2,w,h,40,mixk("#0A0628",col,.34),1); rr(c,-w/2,-h/2,w,h,40,col,1,6.); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2+4,-h/2+4,w-8,h-150),36,36),skia.ClipOp.kIntersect,True); f(c); c.restore(); L=tx.split("|"); sz=min(56,*[fit(l,56,900,w-50) for l in L]); [text(c,l,0,h/2-132+sz*(.95+1.14*i)+(0 if len(L)>1 else 24),sz,"#FFFFFF",1,900) for i,l in enumerate(L)]; c.restore()
class SceneA(Show16):
    def setup(s):
        super().setup(); B=s.board
        B(1,AT["o3"],st("rule")[0],s.b_you); B(2,AT["a2"],st("r3")[0]+.1,s.b_cal); B(3,AT["a4"],st("r4")[0]+9,s.b_nap); B(5,AT["a5"],1e9,lambda s_,c,t,a,b: s.b_row(c,t,a,(3,4,5),"H","THREE TAILS IN A ROW!")); B(6,AT["a7"],1e9,s.b_mem); B(10,AT["a9"],st("ten")[0],b_out,r=10,foot="194 COUNTRIES LEFT",title="THE FIRST COUNTRY IS OUT!"); B(10,st("ten")[0]+.05,1e9,s.b_ten)
    b_you=staticmethod(lambda s,c,t,a,b: b_big(s,c,t,a,b,((("YOU SAID HEADS?"),78,"#8FC0FF",-215,a),("YOU'RE EATEN!",100,"#FF5A6E",-105,W("o3","Then this",-.05)),("… AND SO ARE",46,"#B9B4F0",42,AT["o4"]-.05),("4,089,103,028",92,"#FFFFFF",128,AT["o4"]),("OTHER PEOPLE!",60,"#FFFFFF",222,W("o4","other",-.03)))))
    b_cal=staticmethod(lambda s,c,t,a,b: (head(c,t,a,"2,044,536,743 PEOPLE LEFT",col=GOLD),calendar(c,0,38,540,"1928",pop(t,W("a2","the year",-.10),.25,.25),-4+1.5*math.sin(t*2))))
    b_nap=staticmethod(lambda s,c,t,a,b: (head(c,t,a,"1,022,278,488 PEOPLE LEFT",col=GOLD),c.save(),c.translate(0,196+(1-min(1.,max(0.,(t-W("a4","Like",-.1))/.22)))*560),napoleon(c,0,0,270,t),c.restore(),labf(c,"LIKE IN THE YEAR 1808",0,276,50,"#FFFFFF",pop(t,W("a4","time of",-.05),.2,.3))))
    b_mem=staticmethod(lambda s,c,t,a,b: (head(c,t,W("a7","A coin",-.05),"A COIN CAN'T REMEMBER",col=GOLD,sz=58),t>=W("a7","A coin",-.1) and thinkcoin(c,-70,110,150*pop(t,W("a7","A coin",-.1),.22,.25),t),labf(c,"IT'S ALWAYS 50 : 50",0,312,52,"#FFFFFF",pop(t,E_("a7","remember",.0),.2,.3))))
    b_ten=staticmethod(lambda s,c,t,a,b: b_big(s,c,t,a,b,(("ARE YOU STILL IN?",66,"#9CF0C6",-205,a),("THEN YOU'RE",50,"#B9B4F0",-75,W("a10","Then you",-.03)),("1 IN 1,024",128,"#FFFFFF",35,W("a10","one in",-.03)),("TEN RIGHT GUESSES IN A ROW",44,GOLD,170,E_("a10","thousand",.12)))) if t<AT["a12"]-.06 else b_big(s,c,t,a,b,(("EACH FLAG IS STILL",58,"#FFC48F",-150,AT["a12"]-.02),("1,000,000",134,"#FFFFFF",-20,W("a12","one million",-.03)),("PEOPLE!",92,"#FFFFFF",112,W("a12","people",-.03)))))
    def b_row(s,c,t,a,rs,ghost,tx,foot=None,y=-10.): head(c,t,a,tx,sz=56,col=GOLD); patternrow(c,t,a,rs,ghost,y=y,R=62. if len(rs)<6 else 54.,gap=140. if len(rs)<6 else 112.); foot and labf(c,foot,0,300,fit(foot,46,900,640),"#FFFFFF",pop(t,a+.5,.2,.3))
    # --- the first coin ------------------------------------------------------------------------------------------------------
    def do_hook(s,c,t,a,b):
        s.stage(c,t,strip_=True); e=AT["o2"]+.12
        for tx,t0,x,col,r in(("HEADS",.02,370,"#CFE2FF",-5),("or",W("o1","or",-.04),960,"#FFFFFF",0),("TAILS?",W("o1","tails",-.05),1550,"#FFE0C2",5)): big(c,tx,x,500 if tx!="or" else 590,(210 if tx!="or" else 130) if tx!="TAILS?" else 190,t,t0,e+.25,col,900,.16,r,out=26)
    def do_rule(s,c,t,a,b):
        sunburst(c,960,540,t); labf(c,"THE RULES",960,86,84,GOLD,pop(t,a+.05,.2,.3)); w,h,y=560,800,590
        def one(c): flock(c,s.m0*1.,np.arange(195),*s.places("rulegrid",lambda: tuple(np.array(v) for v in zip(*[gridf(list(range(195)),(-262,-380,262,20),0,.10)[i] for i in range(195)]))),0.,0,False); coin(c,0,140,92,PI*2*((t*1.1)%1),1.,.3)
        def two(c): u=(t*1.0)%1; bob(c,40,-95,104,t,gulp=1.05*max(0.,math.sin(t*6.283))**.5 if u<.5 else 0.,look=(-.9,-.3),brow=.6,lid=.06); [flock(c,s.m0,np.array([IX9[q]]),np.array([-330+370*v**1.5]),np.array([dy+(-60-dy)*v**1.5]),np.array([120*(1-.8*v)]),np.array([3*v]),1,True) for q,dy,v in(("br",70,u),("jp",130,(u+.33)%1),("de",20,(u+.66)%1))]; crs(c,0,140,70)
        def three(c): q=CC9[int(t*9)%195]; guest16(c,q,0,40,250,2 if t>W("o5","until",.3) else 0,t,dance=.7); crown(c,0,-170+6*math.sin(t*5),130); [c.drawCircle(-250+500*((i*.618)%1),-380+((i*.37+t*.35)%1)*420,6,P(DISCO_[i%5],.8)) for i in range(26)]
        for x,t0,tx,col,f in((350,W("o5","Everybody",-.06),"EVERYBODY ON|EARTH GUESSES",HC,one),(960,W("o5","If you",-.06),"WRONG =|EATEN!","#FF4D5E",two),(1570,W("o5","And we go",-.06),"UNTIL 1 PERSON|IS LEFT",GOLD,three)): card16(c,x,y,w,h,pop(t,t0,.24,.18),tx,col,f)
    def pair16(s,c,t,gx=1510.,mx=1776.,y=1052.,h=285.,look=(-.9,.3),**k):
        """Bob, Gut and Math on the right of a question"""
        G,M=lips(t,"G"),lips(t,"M"); bob(c,1640,300,128,t,look=(-.7,-.35),say=lips(t,"B"),lid=.12); s.bow(c,1640,300+150,70); gk=dict(say=G,mood=1.,look=look,arms=.5*(G>.25)); gk.update(k); gut(c,gx,y,h*(1+.03*(G>.05)),t,**gk); mth(c,mx,y,h*(1+.03*(M>.05)),t,say=M,mood=.8,look=look,point=.8*(M>.2 and t%4<2.4)); s.sayf(c,t,"G",1600,gx+10,y-h*.93,38,18,x0=1360,x1=1906)
    def do_quiz1(s,c,t,a,b): sunburst(c,1640,300,t); s.pair16(c,t); s.quiz(c,t,a,b,"o6",[("HOW MANY ROUNDS UNTIL","How many"),("1 PERSON IS LEFT?","rounds")],("33","1,000","1 MILLION"),("A: thirty","B: one","Or C"),0,"open","d8",box=(60,80,1310,960))
    def do_wall(s,c,t,a,b):
        """all 195 flags with their names: pick one"""
        sunburst(c,960,540,t,w=.02); G=s.places("wall16",lambda: gridf(ALPH9,(14,112,1906,1074),.24,.14)); u=W("o8","Which of",-.1); tx="WHICH FLAG WILL BE THE LAST ONE?" if t>=u else "CHEER FOR YOUR COUNTRY!"; labf(c,tx,960,58,70,GOLD if t>=u else "#FFFFFF",pop(t,u if t>=u else a+.1,.2,.25))
        for j,i in enumerate(ALPH9):
            x,y,w=G[i]; d=a+.05+.45*((x+y*.6)/2500); k=pop(t,d,.2,.25)
            if k<=0: continue
            z=k*(1+.05*max(0.,math.sin(t*5-(x+y)*.006))**8); c.save(); c.translate(x,y); c.scale(z,z); cardf(c,CC9[i],0,0,w); f=fit(UP9[i],w*.19,900,w*1.16); text(c,UP9[i],0,w*.375+w*.205,f,"#FFFFFF",1,900); c.restore()
    # --- rounds 2 to 10 ------------------------------------------------------------------------------------------------------
    def do_r2(s,c,t,a,b): s.stage(c,t); q=AT["a1"]; q<=t<FL[2][0] and labf(c,"ROUND 2",960,600,92,"#FFFFFF",pop(t,q,.2,.3)*min(1.,max(0.,(FL[2][0]-t)/.12)))
    def do_r3(s,c,t,a,b): s.stage(c,t)
    do_r4=do_r5=do_r6=do_r7=do_r8=do_r9=do_r10=do_r3
    def do_ten(s,c,t,a,b): s.stage(c,t,hk=dict(gk_=dict(mood=-.5,shock=.8) if t>=AT["a13"]-.3 else {}))
DISCO_=["#FF5A6E","#FFD22E","#39D98A","#4D94FF","#B06CFF"]
