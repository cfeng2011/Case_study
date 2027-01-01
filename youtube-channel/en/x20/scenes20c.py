"""x20, scenes: who did it, the music in the nine rooms, and the flag that has been hanging in the hall the whole time."""
from scenes20b import *
TUNE20={1:"MEXICAN HAT DANCE",2:"TANGO",3:"STEEL DRUMS",4:"PUNTA",5:"ITS NATIONAL ANTHEM",6:"AN IRISH JIG",7:"JING PING",8:"ITS NATIONAL ANTHEM",9:"THE TURKISH MARCH"}
SNIP=1.20      # every tune is played again that long
def snip0(): return Z_("m8")+.25
def us49v(c,w,h):
    """the flag of the United States from 4 July 1959 to 4 July 1960, sharp at any size (drawn into -w/2…w/2)"""
    c.save(); c.translate(-w/2,-h/2); c.scale(w/741.,h/390.); rc(c,0,0,741,390,"#B31942"); [rc(c,0,30*i+30,741,30*i+60,"#FFFFFF") for i in range(0,12,2)]; rc(c,0,0,296.4,210,"#0A3161"); p=P("#FFFFFF"); dx,dy=296.4/15.,210/8.
    for r in range(7):
        for k in range(7): c.drawPath(star20(dx*(1+2*k+(r%2)),dy*(r+1),12.),p)
    c.restore()
INI=[NM20[i][0] for i in range(1,10)]; assert "".join(INI)=="MATHDIDIT",INI
class Scene20C(Scene20B):
    def nine(s,c,t,lit=(),fade_=0.):
        """the whole list; lit: how bright the first letters are"""
        s.corkb(c)
        for i in range(9):
            Y=238+i*83; tx=NM20[i+1]; a=1-fade_; text(c,f"{i+1}",330,Y,46,"#8A6A3E",a,800,"r"); f=min(66,fit(tx,66,900,760)); w0=tw(tx[0],f,900); l=lit[i] if lit else 0.
            text(c,tx[1:],372+w0,Y,f,"#17223F",a*(1-.45*l),900,"l"); l<1.5 and text(c,tx[0],372,Y,f*(1+.0*l),mixk("#17223F","#E0283C",min(1.,l)),1. if l else a,900,"l"); a>0 and (c.save(),c.translate(1270,Y-22),framef(c,FAKE[i+1]+"_f",0,0,50,None,glass=0.,a=a),cross(c,0,0,18,a,7.),c.restore())
    def do_board(s,c,t,a,b):
        s.nine(c,t); G=lips(t,"G"); j=.07*abs(math.sin(t*9))*(G>.05); gut(c,1640,1068,330,t,say=G,mood=.8,look=(-.8,.5),arms=.95*(G>.1),jump=j); cap(c,1640,1068,330,t,j); k=ease((t-AT["m2"]+.6)/.45)
        if k>0: bob(c,1660+500*(1-k),300,140,t,look=(-.9,-.3),say=lips(t,"B"),smile=1.)
        q=talking(t,"G",.02,.28); s.talk(c,t,1,sz=46,mx=18,who="B",B=(1640.,440.,0))
        if q: P2=s.places(("say",q),lambda: thoughts(q)); j_=max(0,sum(t>=p[0]-.06 for p in P2)-1); t0,tx=P2[j_]; bubf(c,wrapf(tx,18),1620,1640,690,46,1.,min(1.,max(0.,(t-t0+.06)/.14)),"#4A1E08","#FFE2BF")
    def do_read(s,c,t,a,b):
        st_=.25; d=.30; lit=[min(1.,max(0.,(t-a-st_-i*d)/.14)) for i in range(9)]; tf=a+st_+9*d+.25; u=ease((t-tf)/.7); fl=u>0
        s.nine(c,t,[1.6 if fl else l for l in lit],fade_=.0); u>0 and dark(c,.86*u); tx="MATH DID IT"; sz=250.; X=960-tw(tx,sz,900)/2; pos=[]
        for ch in tx: pos.append((X+tw(ch,sz,900)/2,ch)) if ch!=" " else None; X+=tw(ch,sz,900)
        for i in range(9):
            l=lit[i]; Y=238+i*83; f=min(66,fit(NM20[i+1],66,900,760)); w0=tw(INI[i],f,900); x0=372+w0/2; p=1+.55*math.sin(min(1.,max(0.,(t-a-st_-i*d)/.30))*PI)
            if not fl and l>0: r=50*(1+.5*(1-l)); c.drawCircle(x0,Y-22,r,P("#FFD23F",.55*l)); c.drawCircle(x0,Y-22,r,P("#E0283C",l,6)); text(c,INI[i],x0,Y-22+f*p*.35,f*p,"#E0283C",1,900)
            if fl: v=ease((t-tf-i*.045)/.62); x=x0+(pos[i][0]-x0)*v; y=(Y-22)+(520-Y+22)*v-150*math.sin(PI*v); z=f+(sz-f)*v; labf(c,INI[i],x,y,z,mixk("#E0283C","#FFC83D",v),1.)
        tb=tf+1.05
        if t>=tb: g=t-tb; c.drawCircle(960,520,200+1500*g,P(GOLD,max(0.,.6*(1-g/.5)),22)); 
        k=ease((t-AT["m3"]+.35)/.3); k>0 and (gut(c,300,1075+330*(1-k),330,t,say=lips(t,"G"),mood=.3,shock=1.,look=(.6,.5),arms=.95),cap(c,300,1075+330*(1-k),330,t),s.talk(c,t,1,sz=60,who="G",G=(490.,905.,1)))
    def do_guilty(s,c,t,a,b):
        t6=W("m6","I said",-.05); t7=AT["m7"]-.10; s.hallpic(c); s.names(c,t,9); dark(c,.84,[(960,760,470,.80)]); z=ease((t-a)/.35); h=560.; M=lips(t,"M"); up=sm(t,a+.45,.35)*(1-sm(t,AT["m5"]-.1,.35)); j=.05*abs(math.sin(t*8))*(t<Z_("m4")); x=960
        c.drawOval(skia.Rect.MakeXYWH(x-230,1000,460,60),P("#000000",.5)); mth(c,x,1040,h,t,say=M,mood=1.,look=(0,.1),arms=max(.75*(t<Z_("m4")),.55*(M>.2)),jump=j); deer(c,x,1040,h,t,j,lift=.32*up,rot=26*up); confetti(c,t,a+.5,1.,7,120) if t<AT["m5"]+1. else None
        G=lips(t,"G"); gut(c,250,1068,340,t,say=G,mood=-.2 if t<Z_("m6") else .6,brow=-.5 if t<Z_("m6") else .1,look=(.8,.3),arms=.8*(G>.1),shock=.5*(t<AT["m4"]+1)); cap(c,250,1068,340,t); bob(c,1700,930,112,t,look=(-.8,.3),smile=1.)
        labf(c,"MATH DID IT",960,128,118,GOLD,1.) if t<t6-.15 else None
        k=fade(t,t6-.1,t7,.25,.25)
        if k>0:      # the scene of the line-up again: every word was true
            r0=W("b8","one of us",-.25); r1=Z_("b8") if False else W("b8","Find all",-.1); tt=min(r1,r0+(t-t6)); c.save(); c.translate(330,96-60*(1-k)); w=1260*.62; c.drawRect(skia.Rect.MakeXYWH(-12+230,-12,w+24,w*9/16+24),P("#FFFFFF",k)); c.translate(230,0); c.clipRect(skia.Rect.MakeWH(w,w*9/16)); c.saveLayerAlpha(None,int(255*k)); c.scale(w/1920,w/1920); s.do_trio(c,tt,*st("trio")); c.restore(); c.restore()
            m,q=divmod(int(r0),60); rr(c,572,112-60*(1-k),236,58,12,"#E0283C",k); text(c,f"REPLAY {m}:{q:02d}",690,152-60*(1-k),34,"#FFFFFF",k,900); big(c,"“SO, ONE OF US DID IT.”",960,596,64,t,t6+.15,t7,"#FFFFFF"); tk=W("m6","one of us",.3); k2=pop(t,tk,.25,.4); k2>0 and labf(c,"TRUE!",1330,300,110*k2,GREEN,1.,a=k)
        if t>=t7: big(c,"GUESS FIRST.",960,170,150,t,W("m7","guess first",-.05),1e9,ORG); big(c,"THEN CHECK!",960,330,150,t,W("m7","then check",-.05),1e9,BLUE); big(c,"Even when it’s Math who says it.",960,452,56,t,W("m7","Even",-.05),1e9,"#FFFFFF",800)
        if t<t7: s.talk(c,t,1,sz=48,G=(450.,905.,1),M=(1200.,690.,1),who="GM",mx=19)
    def do_music(s,c,t,a,b):
        s.hallpic(c); dark(c,.90); t0=snip0(); i=int((t-t0)//SNIP)+1 if t>=t0 else 0; on=ease((t-W("m8","The music",-.15))/.4)
        text(c,"THE MUSIC WAS A HINT!" if on>0 else "ONE MORE HINT …",960,92,72,GOLD,1,900)
        for n in range(1,10):
            x=960+((n-1)%3-1)*590; y=262+((n-1)//3)*276; k=pop(t,t0+(n-1)*SNIP-.04,.24,.3); now=n==i and t<t0+9*SNIP; p=(1+.05*abs(math.sin((t-t0)*10))) if now else 1.; q=FAKE[n]; h=min(150.,300./asp(q)); w=h*asp(q)
            rr(c,x-278,y-124,556,258,20,"#1A2650" if not now else "#2C3F86",.92); rr(c,x-278,y-124,556,258,20,GOLD if now else "#FFFFFF",.95 if now else .16,5 if now else 2); text(c,f"{n}",x-246,y-76,40,GOLD if k else "#FFFFFF",1. if k else .4,900)
            if k<=0: text(c,"?",x,y+50,140,"#FFFFFF",.18,900); continue
            c.save(); c.translate(x,y-22); c.scale(k*p,k*p); framef(c,q,0,0,h,None,glass=0.); c.restore(); text(c,TUNE20[n],x,y+112,fit(TUNE20[n],40,900,510),"#FFFFFF" if not now else GOLD,1,900); now and notes20(c,t,t0+(n-1)*SNIP,t0+n*SNIP,x,y+20,240,9,190,54,n)
        for v,x,f in(("M",1790,mth),("G",130,gut)):
            l=lips(t,v); e_=v=="G"; j=.06*abs(math.sin(t*10))*(t0<=t<t0+9*SNIP); 
            if (t<t0 and v=="M") or (v=="G" and t>=AT["m9"]-.3): u=ease((t-AT["m9"]+.3)/.25) if e_ else 1-ease((t-t0+.3)/.3); f(c,x,1075+300*(1-u),270,t,say=l,mood=.8,look=(.6 if e_ else -.6,.4),arms=.9*(l>.1),shock=.9*e_,jump=j); (cap if e_ else deer)(c,x,1075+300*(1-u),270,t,j)
        k=ease((t-AT["m10"]+.4)/.3); k>0 and bob(c,1730,880+350*(1-k),130,t,look=(-.5,.2),say=lips(t,"B"),brow=-.4,smile=-.2,lid=.35); s.talk(c,t,1,sz=54,G=(290.,930.,1),M=(1640.,930.,-1),B=(1520.,900.,-1))
    # ------------------------------------------------ the tenth flag
    def trio3(s,c,t,q=1.,gk={},mk={},bk={},k=1.):
        """Gut, Math and Bob in the hall; q goes to 0: they leave the picture; k: Bob comes in"""
        d=430*(1-q); gut(c,240,1068+d,310,t,**dict(dict(say=lips(t,"G"),mood=1.,look=(.5,.5)),**gk)); cap(c,240,1068+d,310,t,gk.get("jump",0.)); mth(c,1130,1068+d,300,t,**dict(dict(say=lips(t,"M"),mood=.9,look=(-.4,.3)),**mk)); deer(c,1130,1068+d,300,t); k>0 and bob(c,1650+480*(1-k),690+d*1.3,140,t,**dict(dict(look=(-.85,1.),say=lips(t,"B"),smile=.9),**bk))
    def do_closed(s,c,t,a,b):
        tc=W("n1","Case closed",-.05); on=t<Z_("n1"); s.hall(c,t,9); s.trio3(c,t,1.,dict(cheer=.9*on,jump=.08*abs(math.sin(t*9))*on),dict(look=(.5,.5) if t>AT["n2"] else (-.4,.3),arms=.5*on),{},ease((t-AT["n2"]+.55)/.45))
        t<AT["n2"]-.35 and stamp(c,"CASE CLOSED!",960,470,150,t,tc,GREEN,-7.,AT["n2"]-.35); s.talk(c,t,1,sz=46,mx=16 if t>AT["n2"]-.3 else 20,who="GB",G=(425.,960.,1),B=(1650.,856.,0)); confetti(c,t,tc,1.,11,130) if t<AT["n2"]+.5 else None
    def tenth(s,c,t,z,cx,cy,a=1.,talk=True):
        """the camera goes to the flag in the hall: z times larger, cx, cy comes to the middle"""
        c.save(); c.translate(960,540); c.scale(z,z); c.translate(-cx,-cy); s.hall(c,t,9); framef(c,"us49",*FLG,"UNITED STATES",21.,fl=us49v); c.restore()
    def do_that(s,c,t,a,b):
        t4=AT["n4"]; ty=W("n4","It was the real",-.1); t5=W("n5","So, what",-.1); u=sm(t,AT["n3"]+.75,1.4); v=sm(t,ty+.3,3.2); w=sm(t,t5,1.6); z=math.exp(u*math.log(2.05)+v*math.log(1.16)+w*math.log(1.62)); x0=max(960/z,min(1920-960/z,960.)); cx=960+(FLG[0]-960)*u-118*w; cy=540+(FLG[1]+22-540)*ease(u)-52*w; cy=max(540/z-0.,cy) if z*cy>=540 else 540/z; cx=max(960/z,min(1920-960/z,cx)); s.tenth(c,t,z,cx,cy)
        q=1-sm(t,AT["n3"]+.75,.6)
        if q>0: s.trio3(c,t,q,dict(mood=.2,shock=.8,look=(.5,.9)),dict(mood=.2,shock=.7,look=(-.1,.9))); s.talk(c,t,1,sz=52,mx=18,who="M",M=(985.,930.,-1),keys=("n4","n5")) if q>=1 else None
        k=fade(t,W("n4","It's not a fake",-.05),ty,.15,.2); k>0 and (labf(c,"NOT A FAKE",960,988,100,GREEN,1.,a=k)); k=fade(t,ty,t5-.05,.15,.2)
        if k>0: rr(c,960-620,918,1240,130,26,"#0A1030",.86*k); text(c,"THE REAL ONE, FOR EXACTLY ONE YEAR",960,976,48,"#FFFFFF",k,900); text(c,"July 4, 1959 – July 4, 1960",960,1028,42,GOLD,k,800)
        k=sm(t,t5,.3); k>0 and (rr(c,960-560,880,1120,150,30,"#0A1030",.84*k),text(c,"WHAT IS DIFFERENT?",960,948,76,GOLD,k,900),text(c,"Tell us in the comments!",960,1005,42,"#FFFFFF",k*min(1.,max(0.,(t-W("n5","Tell us",-.05))/.2)),800))
    def do_bye(s,c,t,a,b):
        z=2.05*1.16*1.62*(1+.06*ease((t-a)/(b-a))); cx=max(960/z,960.-118); cy=max(540/z,FLG[1]+22-52); s.tenth(c,t,z,cx,cy); rr(c,960-560,880,1120,150,30,"#0A1030",.84); text(c,"WHAT IS DIFFERENT?",960,948,76,GOLD,1,900); text(c,"Tell us in the comments!",960,1005,42,"#FFFFFF",1,800)
        k=ease((t-AT["n6"]+.45)/.4); B=lips(t,"B"); te=W("n6","Or I eat",.1); bob(c,1560+460*(1-k),520,190,t,look=(-.9,.2),say=B,gulp=.9*fade(t,te+.9,1e9,.3,.3),brow=.7*(t>te),smile=1.,tools=ease((t-te)/.3)); s.talk(c,t,1,sz=54,who="B",B=(1545.,700.,0))
