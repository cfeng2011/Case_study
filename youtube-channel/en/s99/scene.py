"""17 unit blocks in a 5 by 5 box and in the smallest box known (Bidwell 1998; the positions come from our own search, squares.cpp). Seen from above."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
import party; party.RX=-.80
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
P=json.load(open(D_+"/p17.json")); NEAT=np.array(P["neat"]); MESS=np.array(P["messy"]); S1=P["side"]; S0=5.03; N=17; HB=.72; WW=.30; L=S0+WW+.25; FL=.06
COL=["#FF4D5E","#FFC21F","#36C275","#3D8BFF","#FF8A1F","#A66BFF","#FF7FB0","#2CC7C0"]
ORD=np.argsort(np.hypot(MESS[:,0],MESS[:,1])*-1+.3*(np.abs(MESS[:,2])>5))      # the outer ones land first, the tilted ones last
RANK=np.empty(N,int); RANK[ORD]=np.arange(N)
def build():
    global walls,bl,fr,ghost
    room(); lights(2000,560); board(13.5,9.6,mat("wal",rough=.4,tex="walnut",rep=(.5,1.),coat=.4)); oak=mat("oak",rough=.42,tex="oak",rep=(.45,1.),spec=.4,coat=.2)
    box("felt",(0,0,.02),(S0+.3,S0+.3,.06),mat("felt","#20386E",.95,sheen=.3),.01); walls=[box("wl%d"%i,(0,0,0),((L,WW,.95) if i%2==0 else (WW,L,.95)),oak,.06,3,uvs=.3) for i in range(4)]
    g=mat("ghost","#FFE14A",emit=1.2,alpha=.38); ghost=[box("gh",(-2+i%5,2-i//5,FL+.02),(.90,.90,.03),g,.01) for i in range(17,25)] if False else [box("gh",(x,y,FL+.03),(.88,.88,.03),g,.01) for x,y in [(0,-1),(1,-1),(2,-1),(-2,-2),(-1,-2),(0,-2),(1,-2),(2,-2)]]
    bl=[]
    for i in range(N):
        m=mat("blk%d"%(i%8),COL[i%8],.38,spec=.4,coat=.35,emit=.04); b=box("bk",(0,0,0),(.992,.992,HB),m,.07,4); ey=[]; kids=[b]; z=HB/2
        for x in(-.21,.21):
            w=ball("bew",(x,.08,z+.02),.155,mat("eyew","#FFFFFF",.25,coat=.5),22,(1,1,.42)); p_=ball("bep",(x,.08,z+.08),.082,mat("pupil","#0B1020",.2,coat=.6),16,(1,1,.35)); br=box("brow",(x,.255,z+.07),(.24,.055,.05),mat("browm","#1A1E33",.5),.02,2); ey.append((w,p_,br,x)); kids+=[w,p_,br]
        mo=mesh("bmo",*tube([(u*.17,-.20,z+.012) for u in np.linspace(-1,1,11)],.026,6),mat("browm")); kids.append(mo); g_=group("blk",kids); g_.rotation_mode="XYZ"; bl.append((g_,ey,mo))
    fr=[Friend("yellow",-3.0,4.55,.9,1.10,lean=-.26),Friend("mint",0.,4.9,.95,1.10),Friend("pink",3.0,4.55,.9,1.10)]
def side(t):
    """inner width of the box"""
    smaller,yes,looks=[Q(k) for k in("smaller","yes","looks")]; go=Q("go"); s=S0
    for k in(0,1):      # pushing does not help as long as five stand in a row
        u=(t-smaller-.25-.55*k)/.40
        if 0<u<1: s=S0-.03*math.sin(math.pi*u)
    a=sm(t,yes+.62,.42); return lerp(s,S1+.006,a) if t>yes else s
def place(i,t):
    yes=Q("yes"); x0,y0=NEAT[i]; x1,y1,a1=MESS[i]; a1=math.radians(a1); t0=yes+.06+.012*i; u=max(0,min(1,(t-t0)/.55)); up=3.2*math.sin(u*math.pi/2); land=yes+1.28+.085*RANK[i]; v=max(0,min(1,(t-land+.30)/.30)); z=FL+HB/2+up*(1-v*v)
    k=sm(t,yes+.30,.75); x,y,a=lerp(x0,x1,k),lerp(y0,y1,k),lerp(0,a1,k)+(0 if u<=0 or v>=1 else .12*math.sin(t*9+i)*(1-v)); w=t-land; tip=.10*math.exp(-7*w)*math.sin(26*w) if w>0 and t>yes else 0; 
    if v>=1: z+=.10*max(0,1-abs(w/.10-1)) if w<.2 else 0
    return x,y,z,a,tip,v
def grump(i,t):
    yes,looks=Q("yes"),Q("looks"); return sm(t,yes+1.35+.085*RANK[i],.35)*(1. if t>yes else 0.)
def pose(t):
    neat,smaller,yes,looks,only,since,beat,why,row5,four4,last=[Q(k) for k in("neat","smaller","yes","looks","only","since","beat","why","row5","four4","last")]; end=Q("total",30.); s=side(t); h=s/2; zc=.475
    for w,(x,y) in zip(walls,((-h+L/2,h+WW/2),(h+WW/2,h-L/2),(h-L/2,-h-WW/2),(-h-WW/2,-h+L/2))): w.location=(x,y,zc)
    sq=(S0-s)/2 if t<yes else 0
    for i,(g_,ey,mo) in enumerate(bl):
        x,y,z,a,tip,v=place(i,t); gm=grump(i,t); q=0.; 
        if t<yes: x*=s/S0; y*=1; x+=0
        if gm>.9: q=.012*math.sin(t*5.+i*2.1)      # everybody fidgets
        g_.location=(x,y,z+drop(t,-.05,2.2,.34+.02*i)); g_.rotation_euler=(tip,tip*.6,a+q*0); bk=any(abs((t+.37*i)%4.3-b)<.075 for b in(1.1,)); lk=(.5*math.sin(t*.8+i),.35*math.cos(t*.6+2*i)) if gm<.5 else (.8*math.sin(t*1.3+2.4*i),.2+.3*math.cos(t*1.7+i)); op=.12 if bk else lerp(1,.62,gm); ca,sa=math.cos(-a),math.sin(-a); zt=HB/2
        for w,p_,br,x0 in ey: w.scale=(1,op,.42); p_.scale=(1,min(1,op*1.35),.35); p_.location=(x0+.055*lk[0],.08+.045*lk[1]*op,zt+.08); br.location=(x0,.265-.075*gm,zt+.07+.02*gm); br.rotation_euler=(0,0,(-1 if x0>0 else 1)*(-.42*gm+.12*(1-gm)))
        m=lerp(1.,-.75,gm); move(mo,tube([(u*.17,-.20+.075*m*(u*u-.5),zt+.012) for u in np.linspace(-1,1,11)],.026,6)[0])
    gq=(.5+.5*math.sin((t-neat)*7))*sm(t,neat+1.9,.2)*(1-sm(t,smaller-.1,.2)) if neat else 0; [show(o,gq>.05) for o in ghost]; [setattr(o,"scale",(.6+.4*gq,)*2+(1,)) for o in ghost]
    b_=(1.2,4.3,7.7,11.1,14.6,18.2,21.9,25.6)
    for i,f in enumerate(fr):
        jy=hop(t,.50+.05*i,.40,.42)+hop(t,yes+.1+.1*i,.42,.5)+hop(t,beat+.1+.1*i,.42,.5); md=1. if t<yes or beat-.1<t<why else lerp(1.,-.35,sm(t,yes+2.2,.4)); f.pose(t,None,f.see((0,0,.5)) if t<beat or t>why else (0,-.1),md,jy,[b+.5*i for b in b_],turn=(.12,0,-.12)[i])
    camera((.25*math.sin(t*.2),-10.2,15.2),(0,.60,.25),8.0-.35*sm(t,0,4)-.35*sm(t,yes+1.,1.2)); anchor("wl",(-h,h+WW/2,.95)); anchor("wr",(h,h+WW/2,.95)); anchor("wm",(0,-h-WW,.5)); anchor("bot",(0,-h-WW-.75,.1))
if __name__=="__main__": build(); run(pose)
