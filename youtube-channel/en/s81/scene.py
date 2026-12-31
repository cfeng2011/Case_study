"""A crate for 8 x 5 cans takes 41: every second row loses a can and moves half a can over, the rows sink into the gaps, a ninth row fits."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
K=1.08; C0=np.array([0.,-.22]); HT=1.18; Z0=.16; R3=math.sqrt(3)/2; YW=5.42
W=lambda x,y,z=0.:np.array([C0[0]+x*K,C0[1]+y*K,Z0+z])
_can={}
def can(name,col,lid):
    """soda can of diameter 1 (times K), standing on z=0"""
    if col not in _can:
        a=lathe("body",[(0,.01),(.34,.01),(.42,.07),(.485,.17),(.488,.24),(.488,.92),(.47,1.00),(.43,1.07),(.41,1.10)],mat("can"+col,col,.28,metal=.25,spec=.6,coat=.5,emit=.06),40); b=lathe("lid",[(.405,1.085),(.425,1.115),(.43,1.14),(.41,1.155),(.385,1.13),(.375,1.075),(0,1.075)],mat("lid"+lid,lid,.30,metal=.55,spec=.7,emit=.08),40); c=box("tab",(.0,.05,1.095),(.17,.30,.03),mat("tab","#F3F6FA",.3,metal=.6),.012,2); d=ball("hole",(0,-.19,1.078),.10,mat("lhole","#5A6678",.5),16,(1.25,.8,.08)); _can[col]=[o.data for o in(a,b,c,d)],[tuple(o.location) for o in(a,b,c,d)],[tuple(o.scale) for o in(a,b,c,d)]; [bpy.data.objects.remove(o) for o in(a,b,c,d)]
    D,L,S_=_can[col]; O=[]
    for q,l,s in zip(D,L,S_): o=put(bpy.data.objects.new(name,q)); o.location=l; o.scale=s; O.append(o)
    g=group("G"+name,O); g.scale=(K*.985,K*.985,K*1.03); return g
def build():
    global key,fill,G,gold,fr,bar,strip,bang
    room(wall=11.4); key,fill=lights(3000,840,size=5); board(10.2,14.2); wd=mat("crate","#E8B978",.55,"oak",(.5,1.),spec=.3); w,l,h,th=5*K+.04,8*K+.04,.86,.22; x,y=C0
    box("base",(x,y,.08),(w+2*th,l+2*th,.15),wd,.03); [box("cw",(x+sx*(w/2+th/2),y,.08+h/2),(th,l+2*th,h),wd,.05,uvs=.2) for sx in(-1,1)]; [box("cw",(x,y+sy*(l/2+th/2),.08+h/2),(w,th,h),wd,.05,uvs=.2) for sy in(-1,1)]
    G={}
    for r in range(8):
        for c in range(5): G[r,c]=can(f"c{r}{c}",*(("#E5383B","#FFB3AE") if r%2==0 else ("#1D7FD6","#A9D6FF")))
    gold=can("gold","#FFB703","#FFE28A"); bar=box("bar",(0,0,0),(5*K-.1,.30,.62),mat("walb",rough=.45,tex="walnut",rep=(.5,1.),coat=.3),.06); strip=box("strip",(0,0,0),(5*K-.10,.90*K,.05),mat("stripm","#FFE14A",.5,alpha=.55,emit=2.2),.02)
    fr=[Friend("yellow",-2.75,8.3,.35,1.2),Friend("pink",2.75,8.3,.35,1.2,lean=-.28)]
def arc(p,q,u,h): m=np.asarray(p)*(1-u)+np.asarray(q)*u; return m+np.array([0,0,h*math.sin(math.pi*u)])
def pose(t):
    full,eight,five,fit,yes,take,shift,push,sink,sudd,four,extra,n41,hundred,fm=[Q(k) for k in("full","eight","five","fit","yes","take","shift","push","sink","sudd","four","extra","n41","hundred","fm")]; end=Q("total",32.); cd=Q("cd")
    cp=sm(t,push+.10,1.25); WT=[-2.3,-1.15,1.15,2.3]; Y9=3.5-8*R3; jig=lambda r,c:.02*math.sin(30*t+r*2+c)*(1 if push+.1<t<push+1.3 else 0); wave=lambda x,y:max(0,.30*math.sin(math.pi*min(1,max(0,(t-n41-.10-.045*(3.5-y+x+2))/.38))))
    for (r,c),g in G.items():
        x,y=c-2.,3.5-r; k=r//2; fl=max(0,1-(t+.12*0)/.35)*0
        if r%2 and c==4:
            u=sm(t,take+.35+.20*k,.62); v=sm(t,four+.02+.17*k,.58); p=arc(W(x,y),(WT[k]*1.02,YW,.02),u,1.6)
            if v>0: p=arc((WT[k]*1.02,YW,.02),W((-2.,-1.,1.,2.)[k],Y9),v,2.1)
            if v>=1: p=p+[0,0,wave((-2.,-1.,1.,2.)[k],Y9)]
        else:
            u=sm(t,shift+.10+.12*k,.45) if r%2 else 0.; x=x+.5*u; y=y+(3.5-R3*r-y)*cp; b=.10*max(0,math.sin(math.pi*min(1,max(0,(t-eight-.05-.09*r)/.3)))); p=W(x+jig(r,c)*.0,y,b+wave(x,y))
        g.location=tuple(p); g.rotation_euler=(0,0,.7*math.sin(r*3.1+c*1.7))
    # the extra can: waits, tries twice, waits, comes last
    H0=np.array([0.,YW,.02]); tr=sm(t,fit+.1,.5)*(1-sm(t,yes+.0,.45)); cx=.0; dy=0.
    if tr>0:
        top=W(0.,0.,HT*K*1.03+.02); u=(t-fit-.6); bz=1.0*abs(math.cos(u*4.6))*(1 if u>0 else 1); p=H0*(1-tr)+(top+np.array([.6*math.sin(t*1.7)*(t>cd),.4*math.cos(t*1.3)*(t>cd),bz]))*tr
    else: p=H0
    v=sm(t,extra+.12,.62)
    if v>0: p=arc(H0,W(0.,Y9),v,2.3)
    if v>=1: p=p+[0,0,wave(0,Y9)]
    gold.location=tuple(p); gold.rotation_euler=(.12*math.sin(t*7)*tr,0,.3)
    # wooden bar pushes the rows up
    y7=3.5-7+(3.5-R3*7-(3.5-7))*cp; bi=sm(t,push-.45,.5); bo=sm(t,push+1.45,.4); on=bi>0 and bo<1; show(bar,on); q=W(0,y7-.5); bar.location=(q[0],q[1]-.17-.0*bo,Z0+.36+3.2*(1-bi)+3.2*bo)
    s_=sm(t,sudd+.35,.3)*(1-sm(t,four+.5,.4)); show(strip,s_>.02); q=W(0,Y9+.0); strip.location=(q[0],q[1],Z0+.03+.02*math.sin(t*8)); strip.scale=(s_ if s_>.02 else .02,1,1)
    b_=(1.5,3.9,6.8,10.1,13.7,17.4,20.8,24.6,28.1,31.7); tg=tuple(p) if t<take or t>extra else tuple(W(1.,0.)); jy=lambda i:hop(t,extra+.85+.1*i,.42,.6)+hop(t,n41+.3+.1*i,.42,.5)+hop(t,fm+.1*i,.42,.5)
    for i,f in enumerate(fr): f.at=np.array([*f.p]); f.pose(t,None,f.see(tg),1.-.8*(sm(t,fit+.7,.3)*(1-sm(t,yes+.1,.3))),jy(i),[b+.4*i for b in b_],turn=(.22,-.22)[i])
    camera((.3*math.sin(t*.25),-13.0,21.4),(0,.62,-.1),9.55-.35*sm(t,0,4)-.35*sm(t,sink,1.5)*(1-sm(t,n41,1.)))
    for r in range(8): y=3.5-r+(3.5-R3*r-(3.5-r))*cp; anchor(f"r{r}",tuple(W(-2.5,y,1.0)+np.array([-.42,0,0])))
    anchor("r8",tuple(W(-2.5,Y9,1.0)+np.array([-.42,0,0]))); anchor("gold",tuple(np.asarray(p)+np.array([0,0,2.0]))); anchor("mid",tuple(W(0,0,1.2)))
if __name__=="__main__": build(); run(pose)
