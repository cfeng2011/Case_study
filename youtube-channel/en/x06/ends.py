"""x06, part 5: the opening (pick your country) and the ending (fifty thousand battles)"""
from rounds import *
import copy
ST=json.load(open(D+"/stats.json" if os.path.exists(D+"/stats.json") else W6+"stats.json")); TOT=ST["total"]; RANK=sorted(range(N_),key=lambda i:-TOT[i])
class Clip:
    """a stretch of a battle outside of its round: film seconds a…b show the battle from second s0 on"""
    def __init__(s,rk,a,b,s0,v=1.,who=None,prey=None,w=900,e=.42,sky=5,wide=None,az=None):
        r=copy.copy(run(rk)); r.ev=[copy.copy(q) for q in r.ev]; s.sc=Scene(r,Sky(sky)); s.r=r; s.a,s.b=a,b; s.sc.clock([a-1,a,b],[max(0,s0-v),s0,s0+(b-a)*v]); s.who,s.prey,s.w,s.e,s.wide,s.az=who,prey,w,e,wide,az; s.n=int(rk[1])
    def draw(s,c,t,**k):
        st=s.sc.st(t); A,_=s.sc.state(t,st); u=(t-s.a)/(s.b-s.a)
        if s.who is not None:
            p=A[s.who]; x,y=p[0],p[1]
            if s.prey is not None and A[s.prey,3]>=0: x,y=x+.4*(A[s.prey,0]-x),y+.4*(A[s.prey,1]-y)
            az=math.atan2(-p[0],-p[1]) if s.az is None else s.az; cam=Cam(x,y,s.w,s.e,az)
        if s.wide: w0,w1,e0,e1,a0,a1=s.wide; z=float(sm(u,0,1)); W_=Cam(0,0,math.exp(math.log(w0)*(1-z)+math.log(w1)*z),e0+(e1-e0)*z,a0+(a1-a0)*z); cam=W_
        s.sc.draw(c,t,cam,tint=TINT[s.n],**k)
class Ends:
    def ready(s):
        o1=AT["o1"]; eat=W("o1","eats",.18); cut=W("o1","And one",-.10); only=W("o2","Only",-.10); s.t_pick=W("o2","So pick",-.12); s.t_duo=AT["o4"]-.12
        r2=run("r2"); ev=next(e for e in r2.ev if e.a==I["br"] and e.b==I["au"]); v=.62; A0=r2.at(1.2)[I["ru"]]
        s.cl=[Clip("r2",0.,cut,.55,1.,sky=6,wide=(1350,2520,.24,.60,-.95,-.55)),Clip("r2",cut,only,ev.t-(eat-cut)*v,v,I["br"],I["au"],980,.40,6)]
        d=(s.t_pick-only)/3; 
        for j,(rk,a,b,w) in enumerate((("r3","in","ng",1000),("r4","us","de",900),("r5","va","nr",950))):
            ev=next(e for e in run(rk).ev if e.a==I[a] and e.b==I[b]); q=only+d*j; s.cl.append(Clip(rk,q,q+d,ev.t-.42*d-.10,1.,I[a],I[b],w,.42,4+j))
        s.pt=None
    def grid(s,c,t,a):
        """all 195 to choose from"""
        cw,ch=1920/15,930/13; 
        for n,i in enumerate(ABC):
            x,y=(n%15+.5)*cw,138+(n//15+.5)*ch; u=(t-a-.012*(n%15)-.02*(n//15))/.22
            if u<=0: continue
            k=min(1.,u); k*=1+.3*math.sin(k*PI); it=CC[i]=="it" and t>=W("o3","Italy"); z=1.+(.55*float(sm(t,W("o3","Italy"),.2)) if it else 0); 
            if it: s._it=(x,y,z); continue
            rflag(c,i,x,y-9,58*k,40*k,1.,5); text(c,SN[i],x,y+27,fit(SN[i],17,700,cw-8),"#E8EEFF",min(1.,u),700)
        if t>=W("o3","Italy") and getattr(s,"_it",None): x,y,z=s._it; i=I["it"]; w=10*math.sin(t*9); c.drawCircle(x,y,72*z,P(INK,.75)); rflag(c,i,x,y-9,64*z,45*z,1.,6); text(c,"Italy",x,y+42*z-6,26*z,GOLD,1,900); c.drawCircle(x,y,78*z+w*.3,P(GOLD,1,7))
    def opening(s,c,t):
        for q in s.cl:
            if q.a<=t<q.b:
                j=s.cl.index(q); q.sc.zones=(); q.draw(c,t,top=8 if j==0 else 2,names=34)
                if j==0:
                    a,b=W("o1","One"),W("o1","One",0.,1) if "One" in LINE["o1"][3][5:] else 0; z=W("o1","planets",-.05)
                    for t0,t1,n_,tx,col in((a-.05,W("o1","planets",-1.15),"195","COUNTRIES","#FFFFFF"),(W("o1","planets",-1.15),q.b,"195","PLANETS",GOLD)):
                        if t0<=t<t1+.0: u=min(1.,(t-t0)/.2); k=u*(1+.25*math.sin(u*PI)); c.save(); c.translate(960,235); c.scale(k,k); text(c,n_,0,0,200,col,1,900,out=14); text(c,tx,0,98,92,"#FFFFFF",1,900,out=10); c.restore()
                elif j==1:
                    big(c,"BIGGER EATS SMALLER",960,150,92,t,W("o1","the bigger"),q.b,"#FFFFFF"); e=W("o1","eats",.18); big(c,"CHOMP!",1330,330,120,t,e,e+1.,GOLD,rot=-8)
                else:
                    if j>2: pass
                    k=min(1.,(t-s.cl[2].a)/.2); c.save(); c.translate(960,175); c.scale(k,k); text(c,"ONLY ONE SURVIVES",0,0,104,"#FFFFFF",1,900,out=10); c.restore()
                return
        a=s.t_pick
        if t<s.t_duo:
            if not hasattr(s,"_bg"): s._bg=Sky(9)
            s._bg.draw(c,t,t*12,("#070B2C","#101B52","#1C2F80")); s.grid(c,t,a); b=AT["o3"]; rr(c,0,0,1920,124,0,INK,.55); text(c,"PICK YOUR COUNTRY!",960,88,78,GOLD,1,900); q=min(1.,max(0.,(t-Z_("o2"))/(b-Z_("o2")))); rr(c,0,118,1920*(1-q),9,0,RED,1.)
            if t>=b-.25: u=float(sm(t,b-.25,.35)); h=560; gut(c,1610+700*(1-u),1120,h,t,say=lips(t,"G"),cheer=1.,jump=.07*abs(math.sin(t*9)),look=(-1.,.4)); bubble(c,"Italy!|They have pizza!" if t>=W("o3","They") else "Italy!",1440+700*(1-u),560,58,side=-1)
        else:
            if not hasattr(s,"_bg"): s._bg=Sky(9)
            s._bg.draw(c,t,t*12,("#070B2C","#101B52","#1C2F80")); u=float(sm(t,s.t_duo,.35)); m=float(sm(t,W("o4","I'm Math",-.25),.35)); out=float(sm(t,TS["i1"]-.25,.25)); h=620
            gut(c,300+190*u-(0 if u>=1 else 0),1010,h-60*(1-u),t,say=lips(t,"G"),look=(.9,.25),arms=.9*(lips(t,"G")>.15),cheer=1. if t>AT["o5"] else 0.,jump=.07*abs(math.sin(t*9)) if t>AT["o5"] else 0.); text(c,"GUT",490,1066,64,"#FB8A34",u,900); 
            if m>0: mth(c,1430+700*(1-m),1010,h,t,say=lips(t,"M"),look=(-.9,.3),point=1. if t>=W("o4","I play") else 0.); text(c,"MATH",1430,1066,64,"#5AA0FF",m,900)
            k0=W("o4","That's"); 
            if t<W("o4","I'm Math"): bubble(c,"?!",640,330,70,1.,min(1.,max(0.,(t-W("o4","never"))/.2)))
            k1=W("o4","ten thousand",-.1)
            if t>=W("o4","I play"): n=int(10000*float(sm(t,W("o4","I play"),1.5))); rr(c,720,150,480,190,30,INK,.7); text(c,f"{n:,}",960,258,110,GOLD,1,900); text(c,"battles per round",960,314,42,"#FFFFFF",1,800)
    # ---------------------------------------------------------------- the ending
    def dots(s,c,t,x0,y0,w,a=1.):
        """10,000 battles of round five as dots, colored by the winner"""
        F=ST["five"]; n=len(F); cols=125; d=w/cols; r=d*.40
        if not hasattr(s,"_dt"):
            cn={}; [cn.__setitem__(i,cn.get(i,0)+1) for i in F]; s._cn=cn; tp=sorted(cn,key=lambda i:-cn[i]); s._dt={i:vivid()[i] if cn[i]>150 else "#5B6A9E" for i in cn}; q=surf(2500,1600); g=q.getCanvas(); g.clear(0); k=2500/w; g.scale(k,k)
            for j,i in enumerate(F): i!=I["it"] and g.drawCircle((j%cols+.5)*d,(j//cols+.5)*d,r,P(s._dt[i],.9 if cn[i]>150 else .55))
            s._di=q.makeImageSnapshot()
        c.drawImageRect(s._di,skia.Rect.MakeXYWH(x0,y0,w,w*.64),SP,skia.Paint(Alphaf=a)); return d
    def point(s,c,tx,x,y,a):
        """a name with a line to a dot"""
        w=tw(tx,42,800); up=y>420; X=min(1640-w/2,max(700,x+(190 if x<1100 else -190))); Y=y+(-150 if up else 190); c.drawLine(x+(X-x)*.16,y+(Y-y)*.22,X,Y-14,P(GOLD,a,5)); rr(c,X-w/2-22,Y-44,w+44,62,24,INK,.92*a); rr(c,X-w/2-22,Y-44,w+44,62,24,GOLD,a,3); text(c,tx,X,Y+2,42,GOLD,a,800)
    def ending(s,c,t):
        if not hasattr(s,"_bg"): s._bg=Sky(9)
        s._bg.draw(c,t,t*12,("#070B2C","#101B52","#1C2F80")); AT_=AT
        t2=W("k2","I played",-.1); t4=AT["k4"]-.15; t5=AT["k5"]-.2; t6=AT["k6"]-.1; t9=W("k9","Here's",-.25); h=470
        def frame_(x,y,w,rot=0.,a=1.):      # the battle that was shown, as a photo
            if s.pt is None: q=surf(960,540); g=q.getCanvas(); g.scale(.5,.5); s.winner(g,TS["end"]-.05,5); s.pt=q.makeImageSnapshot()
            hh=w*9/16; c.save(); c.translate(x,y); c.rotate(rot); rr(c,-w/2-w*.025,-hh/2-w*.025,w*1.05,hh+w*.05,w*.02,"#FFFFFF",a); c.drawImageRect(s.pt,skia.Rect.MakeXYWH(-w/2,-hh/2,w,hh),SP,skia.Paint(Alphaf=a)); c.restore()
        if t<t4:
            u=float(sm(t,TS["end"],.45)); z=float(sm(t,t2,.7)); x0,y0,w=520,96,1180; d=0
            if z>0: d=s.dots(c,t,x0,y0,w,z)
            j=ST["shown5"]; px,py=x0+(j%125+.5)*w/125,y0+(j//125+.5)*w/125; one=float(sm(t,W("k2","And I",-.1),.5)); tx,ty,tw_=1060,420,920
            w1=(1920*(1-u)+tw_*u)*(1-z)+14*z; x=(960*(1-u)+tx*u)*(1-z)+px*z; y=(540*(1-u)+ty*u)*(1-z)+py*z
            if z<1: frame_(x,y,w1,-3*u*(1-z),1.)
            if z<.5 and t>=W("k1","I picked"): big(c,"PICKED!",1380,170,110,t,W("k1","I picked"),t2,RED,rot=8)
            if z>0:
                g=float(sm(t,W("k2","Italy"),.4)); F=ST["five"]; it=[q for q,i in enumerate(F) if i==I["it"]]
                for q in it: X,Y=x0+(q%125+.5)*d,y0+(q//125+.5)*d; c.drawCircle(X,Y,d*(.42+.9*g*(1+.18*math.sin(t*6+q))),P(GREEN,g)); c.drawCircle(X,Y,d*(.42+1.5*g),P("#FFFFFF",g,2.5))
                if one>0: c.drawCircle(px,py,d*3.2+6*math.sin(t*7),P(GOLD,one,7)); s.point(c,"the one you saw",px,py,one)
                y1=912; L=[(i,s._cn[i]) for i in sorted(s._cn,key=lambda i:-s._cn[i])[:5]]; X=x0
                for i,n in L: tx1=f"{SN[i]} {n:,}"; c.drawCircle(X+12,y1-10,11,P(s._dt[i],z)); text(c,tx1,X+30,y1,27,"#FFFFFF",z,800,"l"); X+=tw(tx1,27,800)+62
                if g>0: rr(c,x0,y1+34,560,86,24,INK,.8*g); chip(c,I["it"],x0+48,y1+77,28,g); text(c,f"Italy won {len(it)} of 10,000",x0+92,y1+91,40,GREEN,g,900,"l")
            mth(c,235,1060,h+40,t,say=lips(t,"M"),look=(.9,.3),point=1. if t>t2 else 0.,shock=.6 if t<W("k1","I have") else 0.)
            if t>=AT["k3"]-.3: q=float(sm(t,AT["k3"]-.3,.3)); gut(c,1740+400*(1-q),1060,h-60,t,say=lips(t,"G"),mood=-1.,brow=-.9,look=(-.9,.2)); q>=1 and bubble(c,"So... I'm not|a genius?",1640,690,46,side=-1)
        elif t<t5:
            u=float(sm(t,t4,.35)); mth(c,330,1050,620,t,say=lips(t,"M"),look=(.9,.4),point=1.); gut(c,1690,1060,400,t,say=0.,mood=-.3,brow=-.3,look=(-1.,.4)); big(c,"ONE EXAMPLE",1090,210,130,t,W("k4","only",-.1),t5,"#FFFFFF"); big(c,"PROVES NOTHING",1090,350,130,t,W("k4","make anybody",-.1),t5,RED); q=W("k4","ask:",-.05); big(c,"Always ask:",1090,560,70,t,q,t5,CYAN,800); big(c,"HOW MANY DID YOU TRY?",1090,690,100,t,W("k4","how many",-.05),t5,GOLD)
        elif t<t9:
            n=f"{ST['battles']:,}"; text(c,n,960,130,120,GOLD,1,900); text(c,"BATTLES",960,196,54,"#FFFFFF",1,900); mx=TOT[RANK[0]]
            for j in range(5):
                i=RANK[j]; t0=W("k5",("And the champion","Number two","Number three","Number four","Number five")[j]); y=322+j*124; u=min(1.,max(0.,(t-t0)/.25))
                if u<=0: continue
                g=float(sm(t,t0+.1,.8)); wd=1180*TOT[i]/mx*g; rr(c,390,y-44,1240,88,22,INK,.55*u); rr(c,390,y-44,max(60.,wd),88,22,vivid()[i],.85*u); chip(c,i,330,y,46,u); text(c,f"{j+1}",232,y+24,70,GOLD if j==0 else "#C8D2F5",u,900); text(c,SN[i],416,y+17,48,"#FFFFFF",u,900,"l",out=7); text(c,f"{int(TOT[i]*g):,}",1610,y+17,48,GOLD,u,900,"r",out=7)
                if j==0 and g>.5: crown(c,330,y-38,70,g,-6)
            if t>=t6:
                u=min(1.,(t-t6)/.25); rr(c,560,930,800,120,30,INK,.85*u); q=float(sm(t,AT["k7"]-.05,.25)); chip(c,I["it"],640,990,40,u); text(c,f"{RANK.index(I['it'])+1}.  Italy",706,1008,54,"#FFFFFF",u,900,"l"); text(c,f"{TOT[I['it']]} wins",1320,1008,54,GOLD,u*q,900,"r")
            gut(c,100,1080,290,t,say=lips(t,"G"),look=(.9,.5),cheer=1. if "k8" in AT and AT["k8"]<=t<Z_("k8")+.3 else 0.,jump=.08*abs(math.sin(t*9)) if AT["k8"]<=t<Z_("k8")+.3 else 0.); mth(c,1810,1080,330,t,say=lips(t,"M"),look=(-.9,.4))
            if talking(t,"G"): bubble(c,LINE[talking(t,"G")][3],190,720,44)
        else:
            s.table(c,t,t9)
    def table(s,c,t,t0):
        """wins of every country in all 50,000 battles, in the order of the alphabet"""
        u=min(1.,(t-t0)/.3); rr(c,0,0,1920,1080,0,INK,.55*u); text(c,f"HOW MANY OF THE {ST['battles']:,} BATTLES DID YOUR COUNTRY WIN?",960,58,46,GOLD,u,900); rows=25; cw=1900/8; ch=(1068-80)/rows; hot=set(RANK[:3])
        for n,i in enumerate(ABC):
            x,y=10+n//rows*cw,80+(n%rows+.5)*ch; g=min(1.,max(0.,(t-t0-.012*(n%rows)-.03*(n//rows))/.2))
            if g<=0: continue
            w_=f"{TOT[i]:,}"; f=fit(SN[i],23,800,cw-58-tw(w_,24,900)-14); i in hot and rr(c,x+2,y-ch*.46,cw-8,ch*.92,8,"#FFC83D",.20*g); rflag(c,i,x+24,y,32,23,g); text(c,SN[i],x+47,y+8,f,"#FFFFFF",g,800,"l"); text(c,w_,x+cw-12,y+9,24,GOLD,g,900,"r")
