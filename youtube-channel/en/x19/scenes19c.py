"""x19, third part: the kitchen sponge, the way into all stomachs, the table, good-bye"""
from scenes19b import *
RHO=.26; WY=36.; WR=58.                  # inside a ball of radius 100: the next one has radius 26, its middle is 36 below the middle, the window has radius 58
NL=[10,9,8,7,6,5,4,3,2,1]                # who sits inside whom
BIGN={10:"54 BILLION",9:"533 MILLION",8:"151 MILLION",7:"42 MILLION",6:"26 MILLION",5:"3.6 MILLION",4:"2.1 MILLION",3:"132,000",2:"61,345",1:"9,950"}
def earth19(c,x,y,r,t,a=1.):
    """a small smiling Earth"""
    c.save(); c.translate(x,y); c.scale(r/100,r/100); c.drawCircle(0,0,112,P("#7CC8FF",.22*a)); c.save(); c.clipPath(skia.Path().addCircle(0,0,100),skia.ClipOp.kIntersect,True); c.drawRect(skia.Rect.MakeLTRB(-100,-100,100,100),rg_(-35,-45,190,"#6FD0FF","#2B86E0","#123F96")); c.save(); c.translate(-((t*22)%260)+20,0)
    for k in(0,260): [el(c,X+k,Y,rx,ry,col) for X,Y,rx,ry,col in((-60,-38,46,30,"#5CC46A"),(-40,20,24,40,"#4FB45E"),(40,-50,38,24,"#5CC46A"),(46,10,30,46,"#4FB45E"),(110,-30,52,34,"#5CC46A"),(130,40,24,16,"#4FB45E"),(0,86,120,20,"#FFFFFF"),(0,-96,120,18,"#FFFFFF"))]
    c.restore(); c.restore(); c.drawCircle(0,0,100,P("#0B1030",.8*a,5)); [(c.drawCircle(X,-12,15,P("#FFFFFF",a)),c.drawCircle(X+2,-11,8,P("#12162E",a))) for X in(-24,24)]; qd(c,[(-20,18),(0,34),(20,18)],"#12162E",5,a); c.restore()
def flesh(c,x,y,r,t,k=0):
    """the inside of a stomach"""
    c.drawCircle(x,y,r,rg_(x,y-r*.2,r*1.25,"#E8607A","#A02245","#4A0B22")); [c.drawCircle(x,y,r*q,P("#FF9AAE",.16,r*.05)) for q in(.94,.80,.66,.52)]; [qd(c,[(x+r*math.cos(w),y+r*math.sin(w)),(x+r*.86*math.cos(w+.06*math.sin(t*2+i)),y+r*.86*math.sin(w+.06*math.sin(t*2+i))),(x+r*.72*math.cos(w),y+r*.72*math.sin(w))],"#FFB3C0",r*.03,.35) for i,w in enumerate([j*PI/9+k for j in range(18)])]
def finger(c,x,y,h):
    """a finger that points to a small cube"""
    c.save(); c.translate(x,y); c.scale(h/100,h/100); c.drawPath(skia.Path().moveTo(-24,130).lineTo(-24,24).quadTo(-24,-2,0,-2).quadTo(24,-2,24,24).lineTo(24,130).close(),lg(-24,0,24,0,"#FFD9B8","#E9A97C")); c.drawPath(skia.Path().moveTo(-15,26).quadTo(-15,5,0,5).quadTo(15,5,15,26).quadTo(0,34,-15,26).close(),P("#FFF0E6")); [qd(c,[(-17,y_),(0,y_+5),(17,y_)],"#C9855A",2.4,.7) for y_ in(64,72)]; c.restore()
def cube19(c,x,y,a,t=0.):
    """one cubic centimeter of sponge; the middle of its foot at x,y"""
    d=a*.36; F=[(x-a/2,y),(x+a/2,y),(x+a/2,y-a),(x-a/2,y-a)]; pol(c,F,"#F4C542"); pol(c,[(x-a/2,y-a),(x+a/2,y-a),(x+a/2+d,y-a-d*.7),(x-a/2+d,y-a-d*.7)],"#FFE58A"); pol(c,[(x+a/2,y),(x+a/2,y-a),(x+a/2+d,y-a-d*.7),(x+a/2+d,y-d*.7)],"#C98E20"); [el(c,x+(u-.5)*a*.86,y-v*a*.9-a*.05,r*a,r*a*.8,"#9A6A16") for u,v,r in rnd(1907,16,(0,1),(0,1),(.03,.085))]
class SceneC(SceneB):
    def setup(s):
        super().setup(); a,b=st("duel"); T=T_["EAT"]["r11"][2]; s.R11=Run(10,["cn","in"],[(T[0],"cn"),(T[1],"in")],a,st("zero")[1],None,None,340.,start=-RK["cn"]-1.18*RT[10])
    def king(s,c,q,x,R,t,**k):
        ball(c,IX9[q],x,G-R,R,t,mood=k.pop("mood",1.),look=k.pop("look",(-.9,.2)),**k); crown(c,x,G-2*R-4,R*.98,1.,4*math.sin(t*2.4+(q=="in")))
    # --- 11 the sponge -----------------------------------------------------------------------------------------------------------------
    def do_hello(s,c,t,a,b):
        draw(c,10,200+t*3,t); u=ease((t-AT["o1"]+.85)/.9); x=-160+620*u; R=74.; lp=lips(t,"L"); jolly=abs(math.sin(t*4))*.05; gr=min(1.,(t-a)/.35); Rc=186*pop(t,a+.05,.25,.1); Ri=Rc*RK["in"]/RK["cn"]; sad=-.2 if t>AT["o2"] else 1.
        Rc>4 and (s.king(c,"in",1640,Ri,t,look=(-.9,.35)),s.king(c,"cn",1180,Rc,t,look=(-.9,.4)))
        if u>0: [c.drawCircle(x-70-26*i,G-8-7*math.sin(t*5+i),9+3*(i%3),P("#FFFFFF",.8*(1-.16*i))) for i in range(6)]; c.drawOval(skia.Rect.MakeLTRB(x-.6*R,G-4,x+.6*R,G+8),P("#02040F",.3)); thing(c,10,x,G-R*(1+jolly),R,t,say=lp,look=(.9,-.3) if t>AT["o2"] else (.4,-.1),rot=6*math.sin(t*6)*(1-u))
        big(c,"ROUND 11",880,48,40,t,a+.1,b,GOLD,out=9); big(c,"ONE KITCHEN SPONGE",880,124,88,t,W("o2","An old",-.05),b,"#FFFFFF",out=16); s.medals(c,t,10); s.saynum(c,t,"L",690,x+.62*R,G-2*R-26,50,18); s.dash(c,t,2,[]); s.crew(c,t,gk_=dict(shock=.6,look=(.9,.2)) if t<AT["o2"] else dict(mood=.6))
    SW={}
    def swarm(s,k):
        """a picture full of bacteria that are too small to count"""
        if k not in s.SW:
            f=surf(1600,1000); g=f.getCanvas(); g.clear(0); m,r=((5200,8.5),(15000,5.2),(38000,3.1))[k]; x=np.random.default_rng(1950+k).uniform(0,1,(m,4)); CO=[mixk(q,"#0B1030",z) for q in("#7CE08A","#FF9AC2","#8BC8FF","#FFD45E","#C69BFF") for z in(0.,.10)]
            for j,(u,v,w,z) in enumerate(x): g.save(); g.translate(1600*u,1000*v); g.rotate(360*w); rr_=r*(.75+.5*z); rr(g,-rr_*1.1,-rr_*.6,2.2*rr_,1.2*rr_,rr_*.6,"#5B3608",.55); rr(g,-rr_,-rr_*.5,2*rr_,rr_,rr_*.5,CO[j%10]); k==0 and (g.drawCircle(.15*rr_,0,.17*rr_,P("#12162E")),g.drawCircle(.60*rr_,0,.17*rr_,P("#12162E"))); g.restore()
            s.SW[k]=f.makeImageSnapshot()
        return s.SW[k]
    def do_germs(s,c,t,a,b):
        """through the microscope: the bacteria double and double"""
        z0=W("o3","Scientists",-.15); z1=W("o3","In a piece",-.1); z2=W("o3","fifty",-.1); z3=AT["o4"]-.15; dive=ease((t-W("o3","But",-.1))/max(.3,z0-W("o3","But",-.1)))
        if t<z0:
            R=74*math.exp(math.log(30)*dive); fx,fy=460-.42*74,G-74+.52*74; xs=fx+(960-fx)*dive+.42*R; ys=fy+(470-fy)*dive-.52*R; draw(c,10,200+t*3,t); s.king(c,"in",1640,186*RK["in"]/RK["cn"],t,look=(-.9,.35)); s.king(c,"cn",1180,186,t,look=(-.9,.4)); thing(c,10,xs,ys,R,t,say=0.,look=(.2,.2)); big(c,"ONE SPONGE",880,124,92,t,AT["o3"]-.1,z0,"#FFFFFF",out=16); big(c,"LOOK CLOSER!",960,470,150,t,W("o3","look",-.1),z0,GOLD,out=22); s.crew(c,t); return
        c.drawRect(skia.Rect.MakeWH(1920,1080),rg_(960,470,1150,"#FFE58A","#E3A92E","#7A4E0E")); q=(t-z0)
        for i,(w,d,r) in enumerate(rnd(1911,46,(0,6.283),(0,1),(.5,1.))): k=((d+q*.035)%1.); D_=120+1250*k*k; rr_=26+150*k*k*r; X,Y=960+D_*math.cos(w),470+D_*.72*math.sin(w); el(c,X,Y,rr_,rr_*.72,"#8E5C12",.55); el(c,X+rr_*.10,Y+rr_*.10,rr_*.80,rr_*.56,"#5B3608",.7)
        u=(t-z0)/(z2+.15-z0); D2=35.652*min(1.,max(0.,u))**2; dbl=min(10.,D2); N=2**dbl; n=min(1024,math.ceil(N-1e-6)); sc=1/math.sqrt(N/1.); rg=(165+440*dbl/10)*sc; far=ease((D2-10)/5.)      # what you see is what the number says, until there are too many to draw
        for i in reversed(range(n)):
            born=math.log2(i+1) if i else 0.; g=(min(1.,(dbl-born)*3+.15) if i else 1.)*(1-.45*far); w=i*2.39996; d=rg*1.62*math.sqrt(i+.0); X,Y=960+1.18*d*math.cos(w)+rg*.10*math.sin(t*5+i),452+.84*d*math.sin(w)+rg*.08*math.cos(t*6+i); r=rg*.80*g
            if not(-60<X<1980 and -60<Y<1140) or r<1.2: continue
            if r>13: germ(c,X,Y,r,t,i,1.,(i*47)%360 if r<60 else 20*math.sin(t*2))
            else: col=("#7CE08A","#FF9AC2","#8BC8FF","#FFD45E","#C69BFF")[i%5]; c.save(); c.translate(X,Y); c.rotate((i*47)%360+14*math.sin(t*4+i)); box(c,-r*1.1,-.55*r,2.2*r,1.1*r,mixk(col,"#0B1030",.3),1,r*.55); box(c,-r,-.5*r,2*r,.92*r,col,1,r*.46); c.drawCircle(.15*r,-.05*r,.16*r,P("#12162E")); c.drawCircle(.60*r,-.05*r,.16*r,P("#12162E")); c.restore()
        for k_,(a_,w_) in enumerate(((10.,4.),(14.,5.),(19.,6.))):      # thousands, then millions
            q_=ease((D2-a_)/w_)
            if q_>0: im=s.swarm(k_); z_=1.25-.25*ease((D2-a_)/(w_+3)); c.save(); c.translate(960,452); c.scale(z_,z_); c.drawImageRect(im,skia.Rect.MakeXYWH(-1200,-750,2400,1500),SM,skia.Paint(Alphaf=q_)); c.restore()
        cnt=54000000000 if u>=1 else int(2**D2+1e-6); wd=430+27*len(f"{cnt:,}"); 
        if t<z3: rr(c,960-wd/2,30,wd,150,34,"#0A1030",.88); text(c,f"{cnt:,}",960,120,92,GOLD if u>=1 else "#FFFFFF",1,900); text(c,"BACTERIA" if cnt>1 else "BACTERIUM",960,163,36,"#C9F7D2",1,900)
        k=pop(t,z1,.25,.15); 
        if k>0 and t<z3: c.save(); c.translate(330,470); c.scale(k,k); rr(c,-270,-230,540,460,34,"#0A1030",.90); rr(c,-270,-230,540,460,34,"#FFFFFF",.35,3); finger(c,-96,-40,150); cube19(c,98,72,104,t); labf(c,"1 cm³",112,112,50,"#FFFFFF",1.); text(c,"AS SMALL AS YOUR FINGERTIP",0,-176,29,GOLD,1,900); c.restore()
        if t>=z3:
            v=ease((t-z3)/.3); c.drawRect(skia.Rect.MakeWH(1920,1080),P("#070C26",.80*v)); text(c,"54 BILLION BACTERIA",960,160,104,GOLD,v,900,out=16); text(c,"=",960,262,90,"#FFFFFF",v,900); zz=W("o4","six",-.25)
            for i in range(7): g=pop(t,zz+.13*i,.22,.25); R=118.; X=196+i*256; g>0 and (c.save(),c.clipRect(skia.Rect.MakeLTRB(X-150,300,X+(150 if i<6 else .077*R),760)) if i==6 else c.save(),earth19(c,X,500,R*g,t+i*.7),c.restore())
            big(c,"6.5 x EVERYBODY ON EARTH",960,750,84,t,W("o4","all people",-.15),b,"#FFFFFF",out=15)
        s.talk(c,t,card=False)
    def do_duel(s,c,t,a,b):
        r=s.R11; z=ease((t-a-.10)/1.15); C,px=r.view(t); E=r._a(r.E,t); T1=r.ch[0][0]
        if z<1:
            draw(c,10,200+t*3,t); xc,xi=EX+(r.x["cn"]-C)*px,EX+(r.x["in"]-C)*px; Rc,Ri=r.r["cn"]*px,r.r["in"]*px; f=ease((t-a-.3)/.5); R=74*math.exp(math.log(340/74)*z); x=460+(EX+(E-C)*px-460)*z
            for q,x0,x1,R0,R1 in(("in",1640,xi,186*RK["in"]/RK["cn"],Ri),("cn",1180,xc,186.,Rc)): RR=math.exp(math.log(R0)+(math.log(R1)-math.log(R0))*z); X=x0+(x1-x0)*z; ball(c,IX9[q],X,G-RR,RR,t,fear=f,mood=1-1.6*f,look=(-.9,-.5*f),say=.6*f); f<.5 and crown(c,X,G-2*RR-4-260*f*f,RR*.98,1-2*f,40*f)
            c.drawOval(skia.Rect.MakeLTRB(x-.6*R,G-4,x+.6*R,G+8),P("#02040F",.3)); thing(c,10,x,G-R,R,t,say=lips(t,"L"),look=(.8,.3),sx=1+.05*math.sin(t*26)*(1-z),sy=1-.05*math.sin(t*26)*(1-z)); xe,y=x,G-R
        else:
            N_,B_=words.knock(); q0=T1-B_; L=[(q0+q,m) for q,m in N_]; lk=[t-q for q,_ in L if 0<=t-q<.5]; e_=math.exp(-9*lk[-1])*math.cos(22*lk[-1]) if lk else 0.
            xe,y,R=s.stage(c,t,r,area=False,land=10,eater=dict(sx=1+.06*e_,sy=1-.08*e_)); D_=(0.,1.,1.5,2.,3.)
            for i,(q,m) in enumerate(L):      # "Shave and a Haircut": five notes over the sponge, then two bites
                g=pop(t,q,.16,.25)*(1-ease((t-T1-.02)/.12))
                if g>0: k=1+.35*math.exp(-8*(t-q)); X,Y=1100+560*D_[i]/3.,540-24*(m-67); c.save(); c.translate(X,Y); c.scale(1.35*g*k,1.35*g*k); c.rotate(8*math.sin(t*9+i)); z=i in(1,2); [(c.drawOval(skia.Rect.MakeLTRB(-25,-18,25,18),P(col,1,w) if w else P(col)),c.drawLine(22,-4,22,-92,P(col,1,10+w)),z and c.drawLine(22,-90,50,-62,P(col,1,10+w))) for col,w in(("#0A1030",12),(GOLD,0))]; c.restore()
        s.title(c,t,10,a,a+.05,b); s.medals(c,t,10); s.saynum(c,t,"L",1290,xe+.86*R,max(440.,y-.25*R),54,22,x0=980.); s.dash(c,t,2,r.ch); s.crew(c,t,gk_=dict(shock=.8,mood=-.6) if t>a+.5 else {})
    def do_zero(s,c,t,a,b):
        r=s.R11; xe,y,R=s.stage(c,t,r,names=False,area=False,land=10,eater=dict(look=(.5,-.1))); n_=W("o6","Nobody",-.1); big(c,"0 COUNTRIES LEFT",1440,410,90,t,n_,b,RED,out=17,rot=-3); bu=(t-n_-1.15)
        0<bu<1.2 and s.burp(c,xe+R*.9,y+R*.1,bu); s.medals(c,t,10); s.combo(c,t,r); s.dash(c,t,2,r.ch); s.crew(c,t,gk_=dict(mood=-1.,shock=1.))
    def burp(s,c,x,y,u): a=min(1.,(1.2-u)*3); [c.drawCircle(x+220*u*v+30*i,y-60*u*w,18+26*u*v,P("#D8F5C0",.5*a)) for i,(v,w) in enumerate(rnd(1913,7,(.4,1.),(-1,1.)))]; text(c,"BURP!",x+120+120*u,y-70*u,76,"#FFFFFF",a,900,out=12)
    # --- inside --------------------------------------------------------------------------------------------------------------------------
    def window(s,c,k,x,y,R,t,u,op=1.):
        """what can be seen through the window of thing NL[k] (its middle at x,y, its radius R): the countries it ate, and the next crowd"""
        n=NL[k]; wx,wy=x,y+WY*R/100; r=WR*R/100*op
        if r<2: return
        c.save(); r<2400 and c.clipPath(skia.Path().addCircle(wx,wy,r),skia.ClipOp.kIntersect,True); rf=WR*R/100
        if rf<5200: flesh(c,wx,wy,rf*1.02,t,k)
        else: c.drawRect(skia.Rect.MakeWH(1920,1080),P("#A02245"))
        M=MEAL[n]; L=M[::max(1,len(M)//13)][:13]; m=len(L)
        for i,q in enumerate(L):
            w=i*2*PI/max(1,m)+t*.5*(1 if k%2 else -1)+k; d=(44 if m>3 else 43)*R/100; b=(7.4 if m>8 else 9.)*R/100*(.86+.28*((i*7)%5)/4); X,Y=wx+d*math.cos(w),wy+d*math.sin(w)+.015*R*math.sin(t*3+i)
            if b>1.6 and -b<X<1920+b and -b<Y<1080+b: ball(c,IX9[q],X,Y,min(b,900.),t,mood=.9,look=(.5*math.sin(t*2+i),-.3),fear=0.,face_=1 if b>9 else 0)
        if k+1<len(NL): Ra=RHO*R; s.level(c,k+1,wx,wy,Ra,t,u)
        else: Ra=RHO*R; s.smallones(c,wx,wy,Ra,t)
        c.restore()
        if r<2400: c.drawCircle(wx,wy,r,P("#0B1030",1,.085*R)); c.drawCircle(wx,wy,r,P("#C9D2E4",1,.055*R)); c.drawCircle(wx,wy,r,P("#FFFFFF",.8,.015*R)); R>60 and [c.drawCircle(wx+r*math.cos(w),wy+r*math.sin(w),.022*R,P("#5A6178")) for w in [j*PI/4+PI/8 for j in range(8)]]
    def level(s,c,k,x,y,R,t,u):
        if R<5: return
        R<2600 and thing(c,NL[k],x,y,R,t,0.,look=(.3*math.sin(t*1.3+k),.3),mood=1.); s.window(c,k,x,y,R,t,u)
    def smallones(s,c,x,y,r,t):
        """in the stomach of the ship: the Vatican and our channel"""
        ball(c,IX9["va"],x+.15*r,y-.02*r,.62*r,t,mood=1.,look=(0,-.4)); thing(c,0,x-.72*r,y+.35*r,.20*r,t,look=(.9,0))
    def do_dark(s,c,t,a,b):
        draw(c,10,260,t); p3=W("p3","Let's",-.15); op=ease((t-p3-.25)/.55); R=330.; x,y=960.,G-R; talk=lips(t,"X"); bu=.03*talk*math.sin(t*38); dim=ease((t-a)/.5)*.34; c.drawRect(skia.Rect.MakeWH(1920,1080),P("#0A0F36",dim*(1-op*.5))); c.drawOval(skia.Rect.MakeLTRB(x-.6*R,G-5,x+.6*R,G+10),P("#02040F",.35)); thing(c,10,x,y,R,t,0.,look=(0,.9) if talk>0 or t>AT["p2"] else (.5,.2),sx=1+bu,sy=1-bu,mood=1. if t<AT["p1"] else -.3,fear=.4*(AT["p1"]<t<p3))
        if talking(t,"X",0.,.15) and op<=0: wx,wy=x,y+WY*R/100; [c.drawCircle(wx,wy,60+((t*210+80*i)%240),P("#FFFFFF",.55*(1-((t*210+80*i)%240)/240),6)) for i in range(3)]; s.saynum(c,t,"X",1560,wx+150,wy-20,58,16)
        if t>p3: s.window(c,0,x,y,R,t,0.,op)
        big(c,"0 COUNTRIES LEFT",960,70,60,t,a-1,AT["p1"]-.1,RED,out=12); big(c,"WHO SAID THAT?",960,80,84,t,W("p2","Who",-.05),p3,"#FFFFFF",out=15); big(c,"X-RAY!",960,80,96,t,p3+.1,b,GOLD,out=16); s.talk(c,t,card=False)
    def do_zoom(s,c,t,a,b):
        """ten stomachs, one inside the other"""
        d=b-a; v=(t-a)/d; v_=v-.5*(1-.0)*math.sin(2*PI*v)/(2*PI)*.9; u=9.72*max(0.,min(1.,v_)); R0=330.; Sx,Sy=960.,(G-R0)+WY/(1-RHO)*R0/100; k0=max(0,int(u)-1); k=k0
        draw(c,10,260,t); c.drawRect(skia.Rect.MakeWH(1920,1080),P("#0A0F36",.17))
        R=R0*RHO**(k-u); y=Sy-WY/(1-RHO)*R/100; s.level(c,k,Sx,y,R,t,u); j=min(9,int(u+.38)); n=NL[j]; g=u+.38-j; z=min(1.,g/.10) if j else 1.; f=1+.25*max(0.,1-g/.16)
        c.drawRect(skia.Rect.MakeLTRB(0,0,1920,196),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,196)],[C4("#050820",.85),C4("#050820",0.)]))); c.save(); c.translate(960,104); c.scale(f,f); text(c,BIGN[n],0,0,92,GOLD,1,900,out=16); c.restore(); text(c,TH[n][1],960,160,46,"#FFFFFF",1,900,out=10)
    def belly(s,c,t):
        """the stomach of the ship: red walls, a floor, a little light"""
        c.drawRect(skia.Rect.MakeWH(1920,1080),rg_(960,380,1250,"#F07A8E","#B22E52","#3F0A20")); [c.drawPath(skia.Path().moveTo(x,-20).cubicTo(x+110*sg,250,x+110*sg,560,x-20*sg,G+20),P("#FF9FB0",.30,40)) for x,sg in((90,1),(360,1),(640,1),(1280,-1),(1560,-1),(1830,-1))]; [c.drawCircle(x,(y-t*30*v)%900-40,r,P("#FFD0D8",.25)) for x,y,v,r in rnd(1917,22,(0,1920),(0,900),(.5,1.2),(5,18))]
        c.drawPath(skia.Path().moveTo(-10,G).quadTo(480,G-16,960,G).quadTo(1440,G+14,1930,G).lineTo(1930,1090).lineTo(-10,1090).close(),lg(0,G,0,1080,"#8A1C3C","#3F0A20")); c.drawRect(skia.Rect.MakeLTRB(0,G,1920,G+4),P("#FFB3C0",.5))
    def do_belly(s,c,t,a,b):
        s.belly(c,t); Rv=150.; k=Rv/RK["va"]; Rt=RK["tv"]*k; r0=RT[0]*k; xt,xv=1560.,900.; ball(c,IX9["tv"],xt,G-Rt,Rt,t,mood=1.,look=(-.8,.5)); lp=lips(t,"X"); hop=12*abs(math.sin(t*7))*(lp>0); ball(c,IX9["va"],xv,G-Rv-hop,Rv,t,mood=1.,look=(-.5,-.5) if t<AT["p5"]-.1 else (-.9,.8),say=lp); s.label(c,"va",xv,G-hop,Rv,1.,False); text(c,"TUVALU",1600,G-90,60,"#FFFFFF",1,900,out=11); x0=640.; thing(c,0,x0,G-r0,r0,t,look=(.9,0))
        big(c,"INSIDE THE SHIP",600,110,84,t,a+.1,b,"#FFFFFF",out=15); g=pop(t,AT["p5"]-.45,.25,.1)
        if g>0: lx,ly,lr=330.,470.,170.*g+1; loupe(c,lx,ly,lr,x0,G-r0,r0+14); thing(c,0,lx,ly+30,116*g,t,say=lips(t,"U"),look=(.9,-.2)); rim(c,lx,ly,lr)
        s.saynum(c,t,"X",xv+30,xv+60,G-2*Rv-64,56,18); s.saynum(c,t,"U",700,470,330,52,20,x0=430.); s.talk(c,t,card=False)
    def do_bite(s,c,t,a,b):
        s.belly(c,t); Rv=236.; k=Rv/RK["va"]; xv=1270.; z0=W("q1","it needs",-.1); z1=Z_("q1")-.15; u=ease((t-z0)/(z1-z0)); sub=3+515*u**1.6; sub=int(round(sub)) if t<z1 else 518; R=math.sqrt(sub/PI)*k; x=xv-2*math.sqrt(R*Rv)*1.02-4; pl=talking(t,"X",.1,.4) is not None; f=ease((t-z1+.3)/.4); m=0.
        if t>z1: m=.35+.75*abs(math.sin((t-z1)*3.2)); x-=14*abs(math.sin((t-z1)*3.2))
        ball(c,IX9["va"],xv+4*math.sin(t*50)*f,G-Rv,Rv,t,mood=1-1.8*f,fear=f,look=(-1,.2-.1*f),say=lips(t,"X")); s.label(c,"va",xv,G,Rv,1.,False); text(c,"517 PEOPLE",xv,G+44,40,"#FFFFFF",1,900,out=8); thing(c,0,x,G-R,R,t,m=m,look=(.95,-.1),say=lips(t,"U")); 
        pk=1+.12*math.exp(-8*max(0.,t-z1))*(t>z1); c.save(); c.translate(x if R>90 else max(x,420.),G-2*R-84-.18*R); c.scale(pk,pk); text(c,f"{sub}",0,0,96,GOLD,1,900,out=16); text(c,"SUBSCRIBERS",0,44,38,"#FFFFFF",1,900,out=8); c.restore()
        big(c,"THE VATICAN: 517 PEOPLE",1290,96,64,t,a+.1,z0,"#FFFFFF",out=13); q=W("q2","Subscribe",-.12); g=pop(t,q,.25,.25)
        if g>0: pr=.07*math.exp(-9*max(0.,t-q-.5))*(t>q+.5); c.save(); c.translate(300,420); c.scale(g*(1-pr),g*(1-pr)); rr(c,-265,-56,530,120,60,"#0A1030",.35); rr(c,-265,-64,530,120,60,"#E8303C" if t<q+.5 else "#2FA04A"); rr(c,-265,-64,530,120,60,"#FFFFFF",1,7); text(c,"SUBSCRIBE" if t<q+.5 else "ONE MORE BITE!",0,18,64 if t<q+.5 else 52,"#FFFFFF",1,900); c.restore(); cu=ease((t-q)/.45); X,Y=620-170*cu,700-250*cu; c.save(); c.translate(X,Y); c.rotate(-14); c.scale(1.25,1.25); pol(c,[(0,0),(0,62),(15,48),(25,72),(36,67),(26,44),(46,43)],"#FFFFFF"); pol(c,[(0,0),(0,62),(15,48),(25,72),(36,67),(26,44),(46,43)],"#10142E",1,4); c.restore()
        s.saynum(c,t,"X",1600,xv+.5*Rv,G-2*Rv-40,56,18); s.talk(c,t,card=False,gk_=dict(cheer=.9) if t>q else {})
    # --- the end ------------------------------------------------------------------------------------------------------------------
    def do_table(s,c,t,a,b):
        rays(c,t,960,500,"#0E1A52","#122163"); big(c,"WHO ATE YOUR COUNTRY?",960,44,58,t,a+.05,b,GOLD,out=12); CO=["#5B6B9E","#2F7FC4","#B5483A","#2E8F4E","#B03AA0","#5B7A7E","#6A3FD0","#C2604A","#3E9E9E","#B98A12","#A8761E"]
        for m,i in enumerate(ALPH9):
            cc,rw=m%13,m//13; x=78+cc*146.5; y=108+rw*48.; u=pop(t,a+.03*rw+.008*cc,.18,.15)
            if u<=0: continue
            q=CC9[i]; n=D18.WHO[q]; rr(c,x-71,y-21,142,42,9,CO[n],.62*min(1.,u)); cardf(c,q,x-49,y,38*u,1.,sh=False,h=27*u); nm=SHORT9.get(NM9[i],NM9[i]); z=min(16.5,70/(tw(nm,100,700)/100)); text(c,nm,x-26+min(70.,tw(nm,z,700))/2,y+5.5,z,"#FFFFFF",min(1.,u),700); thing(c,n,x+56,y,12.5*u,t,0.,hats=False)
        if not talking(t,"M",.02,.32) and t>AT["s1"]:
            for n in range(1,11): j=n-1; X=392+(j%5)*306; Y=906+(j//5)*92; u=pop(t,Z_("s1")+.34+.03*j,.2,.2); nm=TH[n][1].replace("ONE ",""); z=min(25.,222/(tw(nm,100,800)/100)); u>0 and (thing(c,n,X+24,Y,27*u,t,0.,hats=False),text(c,nm,X+62+tw(nm,z,800)/2,Y-3,z,"#FFFFFF",1,800),text(c,f"ate {len(MEAL[n])}",X+62+tw(f"ate {len(MEAL[n])}",22,800)/2,Y+25,22,GOLD,1,800))
        s.talk(c,t,card=False)
    def do_bye(s,c,t,a,b):
        draw(c,9,400+t*12,t); z1=W("s2","And",-.1); z2=W("s2","Tell",-.1); big(c,"WHO ATE YOUR COUNTRY?",960,86,92,t,a+.05,z1,"#FFFFFF",out=16); big(c,"WHICH CROWD SHOULD COME NEXT?",960,86,84,t,z1,b,GOLD,out=16); lp=lips(t,"U"); jump=46*abs(math.sin(t*5))*(t>AT["s3"]-.1); xp=990.; thing(c,0,xp,G-150-jump,150,t,say=lp,look=(-.6*math.cos(t),.1),m=0.); gut(c,620,G+6,330,t,say=lips(t,"G"),mood=1.,look=(.9,.1),cheer=.8,arms=.3); mth(c,1390,G+6,330,t,say=lips(t,"M"),look=(-.6,.1),point=.9 if t>z2 and t<Z_("s2")+.3 else 0.)
        for i,(x,nm) in enumerate(((1700,"?"),(1846,"?"),(120,"?"),(290,"?"))): u=pop(t,z1+.3+.15*i,.25,.3); R=(66,56,62,74)[i]; u>0 and (c.drawCircle(x,G-R-10*abs(math.sin(t*4+i)),R*u,P("#0D1030")),c.drawCircle(x,G-R-10*abs(math.sin(t*4+i)),R*u,P("#FFFFFF",.35,3)),text(c,nm,x,G-R*.62-10*abs(math.sin(t*4+i)),R*1.15*u,GOLD,1,900))
        s.saynum(c,t,"M",1330,1370,G-318,44,24); s.saynum(c,t,"U",xp+40,xp+20,G-326-jump*.5,48,18); u=pop(t,z2,.25,.2); u>0 and (c.save(),c.translate(960,958),c.scale(u,u),rr(c,-470,-56,940,112,56,"#FFFFFF"),text(c,"WRITE YOUR COUNTRY IN THE COMMENTS",0,16,40,"#15204A",1,900),c.restore())
