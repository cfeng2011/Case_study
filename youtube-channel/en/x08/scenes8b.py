"""x08, part 4: the last three, all games at once, the countries that hide in others"""
from scenes8a import *
def nf(x): return f"{int(round(x)):,}"
TRI={"cl":(729.,270.),"ma":(330.,800.),"pe":(1128.,800.)}; EDGE={"C":("cl","ma"),"E":("cl","pe"),"R":("ma","pe")}
class SceneB(SceneA):
    def edge(s,l): a,b=[TRI[k] for k in EDGE[l]]; return (a[0]+b[0])/2,(a[1]+b[1])/2+(0 if l!="R" else 30)
    def do_three(s,c,t,a,b,al_):
        s.strip(c,t); te={"C":W("f2","share a C",-.15),"E":W("f2","share an E",-.15),"R":W("f2","share an R",-.15)}; w={"C":W("f3","C: ",-.05),"E":W("f3","E: ",-.05),"R":W("f3","R: ",-.05)}; wn={"C":"pe","E":"ma","R":"cl"}; t4=AT["f4"]-.1; now=next((l for l in "REC" if w[l]<=t<w[l]+(1.35 if l!="R" else t4-w["R"])),None); foc=next((l for l in "REC" if te[l]-.9<=t<te[l]+1.1),None)
        for l,(p,q) in EDGE.items():
            u=float(sm(t,te[l],.35)); A_,B_=TRI[p],TRI[q]
            if u>0: on=l in(now,foc); c.drawLine(*A_,*B_,P(VC_(l),(.95 if on else .35)*u,14 if on else 8))
        for k,(x,y) in TRI.items():
            i=IX[k]; out=now and k in EDGE[now]; win=now and wn[now]==k; h="".join(l for l in te if k in EDGE[l] and t>=te[l]); h=(now if out else "" if win else h) if now else h; R=112*(1.12 if win else .92 if out else 1.); planet(c,i,x,y,R,t,a+.1,.35 if out else 1.,mood=1. if win else -.8 if out else .7,fear=.6 if out else 0.); m=wide(UP[i])*72; word(c,UP[i],x-m/2,y+R+78,72*pop(t,a+.15),h,"#FFFFFF" if not win else GOLD,RED,.45 if out else 1.); win and crown(c,x,y-R*.9,120*pop(t,w[now]),rot=-6); out and cross(c,x,y,70,1.,16.)
            if t>=t4: p_={"cl":"25%","ma":"33%","pe":"33%"}[k]; z=pop(t,W("f4","chance" if k!="cl" else "one in",-.05)); tag(c,p_,*{"cl":(1010.,215.),"ma":(150.,655.),"pe":(1300.,655.)}[k],72,INK,min(1.,z),bg=RED if k=="cl" else "#DCE6FF",w=900)
        for l in te:
            u=pop(t,te[l],.25,.5); x,y=s.edge(l)
            if u>0: lball(c,l,x,y,(66 if l!=now else 96)*u*(1+.04*math.sin(t*6)*(l==now)),turn(.18*math.sin(t*2+ord(l)),.08*math.sin(t*1.6)))
        t>=t4 and big(c,"BOB: 9%",1290,1010,52,t,W("f4","one in",.2),b,ORG); s.column(c,t); s.says(c,t)
    def do_win(s,c,t,a,b,al_):
        s.strip(c,t); mo=s.mouth(t); t1=AT["f9"]-.05; e=float(sm(t,t1,.5)); s.topball(c,t,"R",a)
        for k in("pe","ma"): i=IX[k]; x,y=TRI[k]; f=72.; train(c,i,(x,y,112.,x-wide(UP[i])*f/2,y+190,f),t,MEAL["r"]["T"][i],mo,"R")
        i=IX["cl"]; x,y=TRI["cl"]; x,y=x,y+(520-y)*e; R=112+150*e; t>=t1 and [c.drawCircle(x,y,R*(1.1+.9*q),P(GOLD,.5*(1-q)**2,12*(1-q)+1)) for q in(((t-t1)*.8)%1,((t-t1)*.8+.5)%1)]; planet(c,i,x,y,R,t,-9.,mood=1.,look=(.2*math.sin(t*2),.2),say=.6*abs(math.sin(t*6))*(t1<t<t1+2.5)); word(c,UP[i],x-wide(UP[i])*(72+50*e)/2,y+R+78+30*e,72+50*e,"",GOLD if e>.5 else "#FFFFFF"); e>0 and crown(c,x,y-R*.90,250*pop(t,t1+.2),rot=-5); crumbs(c,t,mo); big(c,"1 IN 4",1180,400,92,t,W("f9","Nobody"),W("f9","And Chile"),CYAN,rot=5); s.column(c,t); s.says(c,t); confetti(c,t,t1,1.,5)
    # --- all games ------------------------------------------------------------------------
    def both(s,c,t,**k): s.duo(c,t,1.,255.,1670.,1050.,410.,cards=False,**k); s.says(c,t,330.,600.,40,17,1)
    def do_lesson(s,c,t,a,b,al_):
        f=IX["fj"]; t2=AT["l2"]; tb=W("l2","best",-.05); tl=W("l2","even a",-.05); tj=W("l2","So you",-.05); planet(c,f,960,330,150,t,a+.15,mood=1. if t>=tb else -.8,fear=.5*(t<tb)); word(c,"FIJI",960-wide("FIJI")*92/2,590,92*pop(t,a+.2),"J" if t<tb else ""); t<tb and cross(c,960,330,110,pop(t,W("l1","gone",-.05))>.5,20.); tag(c,"OUT AFTER 4 BALLS",960,660,48,"#FFFFFF",fade(t,W("l1","gone",-.05),tb),bg=RED); t>=tb and (crown(c,960,330-150*.9,190*pop(t,tb),rot=-6),tag(c,"BEST PICK OF ALL 195",960,660,52,INK,fade(t,tb,tl),bg=GOLD)); big(c,"EVEN A GOOD BET",960,705,92,t,tl,b); big(c,"CAN LOSE",960,820,136,t,W("l2","can lose",-.05),b,GOLD); big(c,"1 GAME PROVES NOTHING",960,960,70,t,tj,b,CYAN); s.both(c,t)
    def do_orders(s,c,t,a,b,al_):
        L=list(A8.ABC26); t3=W("l3","There are",-.1); t5=W("l5","It doesn't",-.05); t6=W("l5","It only",-.05); t7=W("l5","And that's",-.05); e=float(sm(t,t5-.25,.4)); u=1-e
        if u>0:
            k=int((t-a)*9); rg=np.random.default_rng(k); o=list(rg.permutation(L)); z=134.; X=960-6*z
            for j,l in enumerate(o): lball(c,l,X+(j%13)*z,135+(j//13)*z,60*pop(t,a+.01*j),None,u)
            n=min(27,int(27*max(0.,(t-t3)/1.5))+1) if t>=t3 else 0; D_="403,291,461,126,605,635,584,000,000"; d=0; o_=""
            for ch in D_:
                if d<n: o_+=ch
                d+=ch.isdigit()
            if n: text(c,o_ if n<27 else D_,960-tw(D_,98,900)/2,500,98,GOLD,u,900,"l"); big(c,"DIFFERENT ORDERS",960,610,84,t,W("l3","septillion",-.1),b) if u>.5 else None
        if e>0:      # the trick: two orders, the same letters are left
            R_=[("XYBJ",W("l5","which order",-.35)),("JBYX",W("l5","letters came",-.15))]; sim=lotto(22,44,16.)
            for r,(q,t0) in enumerate(R_):
                y=235+190*r
                for j,l in enumerate(q): z=pop(t,t0+.09*j); z>0 and lball(c,l,330+118*j,y,50*z,turn(.15*math.sin(t*2+j)),e)
                t>=t0+.35 and arrow(c,800,y,940,330+(y-330)*.35,"#FFFFFF",9,e)
            machine(c,t,sim,1e6+t,[l for l in L if l not in "XYBJ"],None,cx=1180,cy=330,R=190,a=e,tube=False) if 0 else s.mini(c,t,sim,[l for l in L if l not in "XYBJ"],1180,330,190,e); big(c,"SAME 22 LETTERS INSIDE",960,625,62,t,t6,b,CYAN); big(c,nf(2**26),960,770,150,t,t7,b,GOLD); big(c,"CASES",960,890,80,t,t7+.1,b)
        s.both(c,t) if t<t5-.1 else (s.duo(c,t,1.,250.,1680.,1050.,330.,cards=False),s.says(c,t,330.,700.,40,22,1))
    def mini(s,c,t,sim,letters,cx,cy,R,a):
        """the machine, running on without a draw"""
        A,w,ts=sim; f=(t*60)%(len(A)-400); i=int(f); u=f-i; B=A[i]*(1-u)+A[i+1]*u; c.drawCircle(cx,cy,R,skia.Paint(AntiAlias=True,Shader=rad(cx-R*.2,cy-R*.3,R*1.35,(("#3A4FB8",.5*a,0),("#16206A",.62*a,.6),("#0A0F3A",.8*a,1)))))
        for j in np.argsort(-B[:,1]): x,y,z=[float(v) for v in B[j,:3]]; lball(c,letters[j%len(letters)],cx+x*R,cy-z*R,.150*R*(1-.10*y),qmat(B[j,3:]).T@VW,a,1.-.22*max(0.,y))
        c.drawCircle(cx,cy,R,P("#DDF0FF",.85*a,5)); q=P("#FFFFFF",.34*a,R*.075); q.setMaskFilter(blur(R*.022)); c.drawArc(skia.Rect.MakeLTRB(cx-R*.84,cy-R*.84,cx+R*.84,cy+R*.84),198,58,False,q)
    def do_bars(s,c,t,a,b,al_):
        w=A8.EX["lottery"]["win"]; nob=A8.EX["lottery"]["nobody"]; O=sorted(w,key=w.get,reverse=True); tb=AT["l8"]-.02; sh=[("fj",W("l6","Fiji",-.05)),("tg",W("l6","Togo",-.05)),("pe",W("l6","Peru",-.05)),("ye",W("l6","Peru",.5)),("gr",W("l6","Peru",.7)),("ma",W("l6","Peru",.9)),("cl",W("l6","And Chile",-.05))]; k=1-.0*float(sm(t,tb-.25,.4)); e=float(sm(t,tb-.35,.4)); full=1120*(.107/nob)*1.0; sc_=(820/.1072)*(1-e)+(1120/nob)*e; big(c,"WHO WINS HOW OFTEN?",860,90,84,t,a+.05,1e9,"#FFFFFF"); big(c,"ALL GAMES, CHECKED",860,172,44,t,a+.25,1e9,CYAN)
        for j,(q,t0) in enumerate(sh):
            y=262+98*j+98*e; u=float(sm(t,t0,.45)); i=IX[q]; f=46.
            if t<t0: continue
            rk=O.index(q)+1; L=max(6.,w[q]*sc_*u); X=545.; text(c,f"{rk}.",150,y+17,48,GOLD if rk<4 else "#AFC0FF",1,900,"r"); ball(c,i,205,y,44*pop(t,t0),t,1.,1); word(c,UP[i],270,y+16,f); rr(c,X,y-32,L,64,16,vivid()[i] if q not in("fj",) else "#4CC3E8",.95); rr(c,X,y-32,L,64,16,"#FFFFFF",.35,2.5); text(c,f"{w[q]*100*u:.1f}%" if q!="cl" else "1 in 114",X+L+20,y+19,52,"#FFFFFF",1,900,"l")
        if t>=tb: y=262; u=float(sm(t,tb,.5)); L=nob*sc_*u; bob(c,205,y,40*pop(t,tb),t,say=lips(t,"B"),look=(.6,.1),glow=0.); text(c,"BOB",290,y+18,54,ORG,1,900,"l"); rr(c,545,y-40,L,80,18,ORG,1.); rr(c,545,y-40,L,80,18,"#FFFFFF",.5,3.); text(c,f"{nob*100*u:.0f}%",545+L-24,y+26,70,INK,1,900,"r"); tag(c,"THE LAST ONES ARE EATEN TOGETHER",800,1036,46,"#FFFFFF",fade(t,W("l9","the last",-.05),b))
        s.duo(c,t,1.,1560.,1800.,1060.,250.,cards=False); s.says(c,t)
    # --- never ----------------------------------------------------------------------------
    def do_zero(s,c,t,a,b,al_):
        L=sorted(ids(A8.ZERO),key=RK.get); Z=s.places("zero",lambda: grid(L,20,1446,250,1066,fcap=22.,fq=.18)); q=W("z1","exactly",-.05); t0=W("z1","Eighty",-.05); big(c,"NOW IT GETS",729,470,130,t,AT["z1"]-.05,t0-.1); big(c,"STRANGE",729,650,190,t,W("z1","strange",-.1),t0-.1,CYAN,rot=-3); big(c,"84 COUNTRIES",560,90,104,t,t0,1e9,"#FFFFFF"); big(c,"0%",1180,120,210,t,W("z1","zero",-.08),1e9,RED,rot=5); text(c,"NEVER WIN",560,205,62,CYAN,pop(t,W("z1","never",-.05))>.3,900)
        for j,i in enumerate(L): x,y,R,tx_,ty,f=Z[i]; u=pop(t,t0+.010*j,.22,.3); u>0 and (ball(c,i,x,y,R*u,t,1.,R>24,mood=-.9*float(sm(t,q,.3))+.6*(1-float(sm(t,q,.3))),fear=0.),word(c,UP[i],tx_,ty,f,a=min(1.,u)))
        x,y,R=s.COL[0],250.,92.; s.drawbob(c,t,x,y,R); s.duo(c,t,cards=False); s.says(c,t)
    def do_mali(s,c,t,a,b,al_):
        k="z3"; so,ml=IX["so"],IX["ml"]; z=150.; X=[729+(j-3)*z for j in range(7)]; th=W(k,"hiding",-.1); tm=W(k,"Mali",-.10); t4=AT["z4"]-.1; e=float(sm(t,th,.45)); d=float(sm(t,tm-.15,.4)); planet(c,so,729,235,100,t,a+.05,mood=.7-1.6*float(sm(t,t4,.3)),fear=.5*float(sm(t,t4+.6,.3)))
        HT=[("M",W("z4","Every ball",.15)),("A",W("z4","Every ball",.62)),("L",W("z4","Every ball",1.09)),("I",W("z4","Every ball",1.56))]; now=[l for l,q in HT if q+.28<=t<q+.75]
        for j,ch in enumerate("SOMALIA"):
            mid=2<=j<=5; u=pop(t,a+.10+.04*j); hot=ch in now; x=X[j]+(0 if mid else (-34 if j<2 else 34)*e); u>0 and tile(c,ch,x+(4*math.sin(t*60) if hot else 0),430,z*u,"#FFFFFF" if mid or e<.5 else "#8C98C8",RED if hot else "#1E8F5A" if mid and e>.5 else "#26305F",1. if mid else 1-.55*e)
            if mid and d>0: y=430+340*d; tile(c,ch,X[j]-75*0+(4*math.sin(t*60) if hot else 0),y,z*(1-.0*d),"#FFFFFF",RED if hot else "#1E8F5A",d)
        planet(c,ml,1290,770,92,t,tm+.15,mood=1.,fear=.4*bool(now))
        for l,q in HT:
            u=(t-q)/.28
            if 0<u<1.5:
                j="SOMALIA".index(l); v=min(1.,u); 
                for y in(430,770): lball(c,l,1560+(X[j]-1560)*v,600+(y-600)*v,46,turn(t*5),1-max(0.,u-1)*2)
        tn=W("z4","never",-.05); big(c,"SOMALIA CAN NEVER BE THE LAST ONE",729,985,58,t,W("z4","So Somalia",-.05),b,"#FFFFFF"); t>=tn and cross(c,729,235,92,1.,18.); big(c,"THERE'S MALI INSIDE!",729,985,64,t,tm+.1,AT["z4"],GREEN); s.column(c,t); s.says(c,t)
    def hide(s,c,t,big_,small_,t0,t1,cy=330.,z=None,gap=235.,pw=1.):
        """a big name on squares; the small names take their letters from it. small_: [(country, second)]"""
        i=IX[big_]; nm=UP[i]; J=[j for j,ch in enumerate(nm)]; z=z or min(150.,1180/len(nm)); X=[729+60+(j-(len(nm)-1)/2)*z for j in J]; al_=fade(t,t0,t1,.14,.14)
        if al_<=0: return
        use=set()
        for k,ts in small_:
            if t>=ts-.1: use|={pl(ch) for ch in UP[IX[k]]}
        for j,ch in enumerate(nm):
            u=pop(t,t0+.02*j); ch!=" " and u>0 and tile(c,ch,X[j],cy,z*u,"#FFFFFF","#1E8F5A" if pl(ch) in use else "#26305F",al_)
        c.save(); ball(c,i,X[0]-z*.5-92,cy,76*pop(t,t0),t,al_,1); c.restore(); n=len(small_)
        for r,(k,ts) in enumerate(small_):
            q=UP[IX[k]]; y=cy+(300 if n==1 else 205+185*r); zs=min(z*1.05,150. if n==1 else 128.); xs=[729+60+(j-(len(q)-1)/2)*zs for j in range(len(q))]; cnt={}
            for j,ch in enumerate(q):
                P_=[m for m,h in enumerate(nm) if pl(h)==pl(ch)]; m=P_[cnt.get(ch,0)%len(P_)]; cnt[ch]=cnt.get(ch,0)+1; u=(t-(ts-.14)-.035*j)/.34
                if u<=0: continue
                e=float(sm(min(1.,u),0,1.)); x=X[m]+(xs[j]-X[m])*e; Y=cy+(y-cy)*e-60*math.sin(PI*e); tile(c,ch,x,Y,z+(zs-z)*e,"#FFFFFF","#1E8F5A",al_,rot=20*math.sin(PI*e)*(1 if j%2 else -1))
            ball(c,IX[k],xs[0]-zs*.5-84,y,68*pop(t,ts+.12),t,al_,1)
    def do_hidden(s,c,t,a,b,al_):
        k="z5"; m="z6"; q=[W(m,"Portugal",-.1),W(m,"Germany",-.1),W(m,"Pakistan",-.1),W(m,"And inside",-.1)]; s.hide(c,t,"ro",[("om",W(k,"Oman"))],a,W(k,"Inside Nig",-.1)); s.hide(c,t,"ng",[("ne",W(k,"Niger.") if "Niger." in LINE[k][3] else W(k,"Niger",0.,1))],W(k,"Inside Nig",-.1),AT[m]-.1)
        t0=AT[m]-.1; fade(t,t0,q[0])>0 and (big(c,"ANY ORDER",729,430,130,t,t0+.18,q[0],GOLD),big(c,"USE THEM TWICE",729,610,100,t,W(m,"twice",-.3),q[0],CYAN)); s.hide(c,t,"pt",[("tg",W(m,"Togo"))],q[0],q[1]); s.hide(c,t,"de",[("ye",W(m,"Yemen"))],q[1],q[2]); s.hide(c,t,"pk",[("es",W(m,"Spain"))],q[2],q[3]); s.hide(c,t,"us",[("in",W(m,"India")),("sd",W(m,"Sudan")),("tn",W(m,"Tunisia"))],q[3],b+.2,cy=270.); s.column(c,t); s.says(c,t)
    def do_aus(s,c,t,a,b,al_):
        s.hide(c,t,"au",[("at",AT["z8"]+.05)],a,b+.2); big(c,"SAME COUNTRY!",729,880,92,t,W("z9","same",-.05),AT["z10"],ORG,rot=-3); big(c,"NO.",729,880,130,t,AT["z10"]+.05,b,RED); s.column(c,t); s.says(c,t)
    def do_congo(s,c,t,a,b,al_):
        i=IX["cd"]; G=ids(A8.INSIDE["cd"]); t0=W("z11","the Democratic",-.05); t1=W("z11","Seventy",-.1); L=("DEMOCRATIC","REPUBLIC OF","THE CONGO"); z=78.; cy=600.
        def spots():
            o=[]; 
            for r in range(10):
                for q in range(15): x=75+q*94.; y=168+r*97.; (abs(x-729)>475 or abs(y-cy)>195) and o.append((x,y))
            o.sort(key=lambda p:math.hypot((p[0]-729)/1.3,p[1]-cy)); return o[:len(G)]
        P_=s.places("congo",spots)
        for j,(k,(x,y)) in enumerate(zip(sorted(G,key=lambda i:(i*37)%101),P_)):
            u=(t-t1-.022*j)/.5
            if u>0: e=1-(1-min(1.,u))**3; c.save(); small(c,k,729+(x-729)*e,cy+(y-cy)*e-80*math.sin(PI*min(1.,u)),42*min(1.,.3+e),.3*math.sin(t+j)); c.restore()
        for r,l in enumerate(L): tiles(c,t,l,729,cy-95+95*r,z,t0+.12*r,bg="#1E8F5A" if t>=t1 else "#26305F")
        n=int(min(74,max(0,(t-t1)/.022))); n and (rr(c,729-190,cy+150,380,120,30,GOLD,1.),text(c,str(n),729-60,cy+242,104,INK,1,900),text(c,"INSIDE",729+92,cy+236,52,INK,1,900)); s.column(c,t); s.says(c,t)
    def do_list(s,c,t,a,b,al_):
        L=sorted(ids(A8.ZERO),key=RK.get); k=5; r=17; cw,ch=1870/k,905/r; lit={"Mali","Niger","Oman","Togo"}; big(c,"WHO'S HIDING IN YOUR COUNTRY?",960,62,76,t,a+.02,1e9,GOLD)
        for j,i in enumerate(L):
            q,w_=divmod(j,r); x=25+q*cw; y=140+w_*ch+ch/2; u=pop(t,a+.10+.004*j,.2,.2)
            if u<=0: continue
            I=A8.INSIDE[CC[i]]; I=sorted(I,key=lambda m:(-(A8.plain(A8.NM[m]) in A8.plain(NM[i])),-len(A8.LS[m]),A8.NM[m])); g=IX[I[0]]; f=23.; small(c,i,x+22,y,20*u); z=min(f,172/wide(UP[i])); word(c,UP[i],x+48,y+z*.36,z); X=x+48+max(118.,min(172.,wide(UP[i])*z))+12; text(c,"<",X+2,y+9,26,GREEN,1,900); small(c,g,X+34,y,17*u); more=len(I)-1; nm=UP[g]+(f" +{more}" if more else ""); zz=min(f*.94,(x+cw-X-64)/wide(nm)); word(c,nm,X+56,y+zz*.36,zz,"",GREEN)
        u=t-Z_("z13"); u>0 and tag(c,"PAUSE HERE",960,1040,46,INK,1.,bg=GOLD)
VC_=lambda l: "#FF5A62" if l in VOW else GOLD
