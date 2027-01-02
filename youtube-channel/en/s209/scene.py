"""A cake that never dries out (Nature, 20 December 1906): two parallel cuts through the middle, take the slab out, push the rest together; the next day turn it by a quarter and do it again. Cake A is cut in the usual way: its two open faces dry."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
R=2.05; RI=R-.12; W=.48; ZB=.46; TOP=1.90; A0,A1=math.radians(-122),math.radians(-58); SP=("#FF4B5C","#FFD23F","#4FC3F7","#7ED957","#FFFFFF")
def disc(r,n=180): a=(np.arange(n)+.5)/n*math.tau; return [(r*math.cos(q),r*math.sin(q)) for q in a]
def clip(P,a,b,c):
    """the part of a polygon with a x + b y <= c"""
    o=[]
    for (x0,y0),(x1,y1) in zip(P,P[1:]+P[:1]):
        d0,d1=a*x0+b*y0-c,a*x1+b*y1-c
        if d0<=0: o.append((x0,y0))
        if (d0<0)!=(d1<0) and abs(d0-d1)>1e-12: u=d0/(d0-d1); o.append((x0+(x1-x0)*u,y0+(y1-y0)*u))
    return o
def arc(P,r):
    """the points of a polygon on the circle with radius r, in order"""
    on=[abs(math.hypot(*p)-r)<r*2e-3 for p in P]; n=len(P); k=next(i for i in range(n) if on[i] and not on[i-1]); o=[]
    while on[k%n]: o.append(P[k%n]); k+=1
    return o
def piece(name,O,I,ring_=True):
    """layers of one piece: O its outline on the frosting, I on the sponge"""
    fo=mat("frost","#FFAFC2",.42,spec=.4,coat=.25); sp=mat("sponge",rough=.9,tex="sponge",rep=(1.,1.),spec=.15); ja=mat("jam","#E8324A",.30,spec=.5,coat=.5); L=[prism(name,I,z0,z1,m,None,.5,0) for z0,z1,m in((ZB,.96,sp),(.96,1.07,ja),(1.07,1.60,sp))]+[prism(name,O,1.60,TOP,fo,None,.5,.045)]
    if ring_: a,b=arc(O,R),arc(I,RI); L.append(prism(name,a+b[::-1],ZB,1.62,fo,None,.5,0)); L+=[mesh("cord",*tube([(x*1.008,y*1.008,z) for x,y in a],.058,8),mat("cordm","#FFFFFF",.5,coat=.2)) for z in(ZB+.06,1.60)]
    return L
def deco(P,ch):
    V,F,MI=[],[],[]
    for x,y,a,c in P: v,f=tube([(x-.09*math.cos(a),y-.09*math.sin(a),TOP+.018),(x+.09*math.cos(a),y+.09*math.sin(a),TOP+.018)],.034,7); o=len(V); V+=[tuple(q) for q in v]; F+=[tuple(o+j for j in g) for g in f]; MI+=[c]*len(f)
    L=[mesh("sprk",V,F,[mat("spr"+c,c,.4,emit=.12) for c in SP],None,MI)] if V else []
    for x,y in ch: L+=[lathe("dol",[(0,TOP-.02),(.27,TOP-.02),(.25,TOP+.07),(.14,TOP+.15),(0,TOP+.17)],mat("cordm","#FFFFFF",.5,coat=.2),28),ball("chy",(0,0,TOP+.27),.165,mat("cherry","#D9142B",.18,spec=.7,coat=.9),28)]; L[-2].location=(x,y,0); L[-1].location=(x,y,TOP+.27)
    return L
def sprinkles(bad,ch,n=120,seed=5):
    rg=np.random.default_rng(seed); P=[]
    while len(P)<n:
        r,a=(R-.16)*math.sqrt(rg.random()),rg.random()*math.tau; x,y=r*math.cos(a),r*math.sin(a)
        if not bad(x,y) and all(math.hypot(x-p[0],y-p[1])>.16 for p in P) and all(math.hypot(x-u,y-v)>.36 for u,v in ch): P.append((x,y,rg.random()*math.pi,int(rg.random()*5)))
    return P
def stand(): return lathe("stand",[(0,0),(1.05,0),(1.0,.06),(.42,.16),(.36,.26),(.60,.36),(2.48,.38),(2.55,.43),(2.55,.48),(2.46,.47),(2.38,ZB-.004),(0,ZB-.004)],mat("china","#FFFFFF",.18,spec=.6,coat=.5),96)
def build():
    global GA,GB,wA,pA,wB,pB,dry,kn,fr,page,crum
    room(wall=10.4); lights(3000,820,size=5); board(10.4,9.6)
    # cake A: a slice of 64 degrees comes out
    chA=[(1.50*math.cos(a),1.50*math.sin(a)) for a in np.arange(8)*math.tau/8-math.pi/2]; cutd=lambda x,y:min(abs(x*math.sin(q)-y*math.cos(q)) if x*math.cos(q)+y*math.sin(q)>0 else 9 for q in(A0,A1))<.11; SA=sprinkles(cutd,chA); inw=lambda x,y:A0<(math.atan2(y,x)+math.pi/2)%math.tau-math.pi/2<A1 if False else A0<math.atan2(y,x)<A1
    sec=lambda r,a,b,n: [(0.,0.)]+[(r*math.cos(q),r*math.sin(q)) for q in np.linspace(a,b,n)]
    wA=group("wA",piece("wa",disc(R),disc(RI),False)+[prism("wr",disc(R),ZB,1.62,mat("frost"),None,.5,0),*[ring("cordw",R*1.008,.058,mat("cordm","#FFFFFF",.5,coat=.2),120,8) for _ in(0,1)]]+deco(SA,chA)); pA=[group("pa1",piece("s",sec(R,A0,A1,26),sec(RI,A0,A1,26))+deco([p for p in SA if inw(*p[:2])],[p for p in chA if inw(*p)])),group("pa2",piece("r",sec(R,A1,A0+math.tau,110),sec(RI,A1,A0+math.tau,110))+deco([p for p in SA if not inw(*p[:2])],[p for p in chA if not inw(*p)]))]
    dm=mat("dry",rough=.95,tex="dry",alpha=0.,spec=.1); dry=[]
    for a,s in((A0,1),(A1,-1)): u=np.array([math.cos(a),math.sin(a),0]); n=np.array([-math.sin(a),math.cos(a),0])*s*.014; V=[u*.02+n+[0,0,ZB+.02],u*(RI+.02)+n+[0,0,ZB+.02],u*(RI+.02)+n+[0,0,1.60],u*.02+n+[0,0,1.60]]; dry.append(mesh("dry",V,[(0,1,2,3)],dm,[(0,0),(.9,0),(.9,.55),(0,.55)],smooth=False))
    rg=np.random.default_rng(3); crum=[ball("cr",(0,0,-40),.035+.03*rg.random(),mat("crmb","#8A5A2E",.95),8) for _ in range(16)]
    for i,o in enumerate(crum): a=(A0,A1)[i%2]+(1 if i%2==0 else -1)*(.10+.25*rg.random()); q=.5+1.9*rg.random(); o["at"]=(q*math.cos(a),q*math.sin(a),ZB+.03)
    [setattr(o,"location",(0,0,z)) for g in(wA,) for o,z in zip([q for q in g.children if q.name.startswith("cordw")],(ZB+.06,1.60))]; GA=group("GA",[wA,*pA,*dry,stand(),*crum])
    # cake B: nine pieces of a grid
    chB=[(1.50*math.cos(a+k*math.pi/2),1.50*math.sin(a+k*math.pi/2)) for k in range(4) for a in(math.radians(29),math.radians(61))]; SB=sprinkles(lambda x,y:min(abs(abs(x)-W),abs(abs(y)-W))<.11,chB,120,8); pB={}; E=((-9,-W),(-W,W),(W,9)); side=lambda v:0 if abs(v)<W else 1 if v>0 else -1
    for i in(-1,0,1):
        for j in(-1,0,1):
            P=[disc(R),disc(RI)]
            for k in(0,1):
                for a,b,c in((1,0,E[i+1][1]),(-1,0,-E[i+1][0]),(0,1,E[j+1][1]),(0,-1,-E[j+1][0])): P[k]=clip(P[k],a,b,c)
            pB[i,j]=group("pb",piece("b",P[0],P[1],(i,j)!=(0,0))+deco([p for p in SB if (side(p[0]),side(p[1]))==(i,j)],[p for p in chB if (side(p[0]),side(p[1]))==(i,j)]))
    wB=group("wB",piece("wb",disc(R),disc(RI),False)+[prism("wr",disc(R),ZB,1.62,mat("frost"),None,.5,0),*[ring("cordw",R*1.008,.058,mat("cordm","#FFFFFF",.5,coat=.2),120,8) for _ in(0,1)]]+deco(SB,chB)); [setattr(o,"location",(0,0,z)) for g in(wB,) for o,z in zip([q for q in g.children if q.name.startswith("cordw")],(ZB+.06,1.60))]; GB=group("GB",[wB,stand(),*pB.values()])
    kn=Knife(5.3,.72); page=box("page",(0,0,0),(3.0,.05,3.98),mat("pgs","#E9DDBC",.9),.01); f=mesh("pgf",[(-1.5,-.03,-1.99),(1.5,-.03,-1.99),(1.5,-.03,1.99),(-1.5,-.03,1.99)],[(0,1,2,3)],mat("pgt",rough=.85,tex="nature06"),[(0,0),(1,0),(1,1),(0,1)],smooth=False); page=group("pgg",[page,f]); page.scale=(1.17,)*3
    fr=[Friend("yellow",0,4.6,1.45,1.30)]
def vis(g,on): [show(o,on) for o in g.children_recursive if o.type!="EMPTY"]
def chop(t,t0,d=.20): u=(t-t0)/d; return 0 if u<-1.4 or u>1 else 1+u/1.4 if u<0 else 1-u
def pose(t):
    alone,day,how,dries,notl,every,two,cuts,mid,take,push,closed,tomo,turnit,again,trick,nature,y06=[Q(k) for k in("alone","day","how","dries","notl","every","two","cuts","mid","take","push","closed","tomo","turnit","again","trick","nature","y06")]
    kn.pose((0,0,-60),on=False); sw=cuts-.50
    # the usual way
    onA=t<sw+.55; GA.location=(-9.5*sm(t,sw,.5),0,drop(t,-.06,2.6,.36)); k1,k2=notl-.12,notl+.28; cutA=t>=k1; vis(wA,onA and not cutA); out=sm(t,k2+.12,.55); eat=sm(t,every-.15,.35)
    for i,g in enumerate(pA): vis(g,onA and cutA and(i or eat<.98))
    pA[0].location=(0,-1.9*out,.9*math.sin(math.pi*out)*.4); pA[0].scale=(max(1-eat,.01),)*3
    u=sm(t,every+.1,1.5); mat("dry").node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value=.96*u; [show(o,onA and u>.01) for o in dry]
    for i,o in enumerate(crum): a=sm(t,every+.35+.07*i,.22); x,y,z=o["at"]; show(o,onA and a>.02); o.location=(x*.92,y*.92,z+1.0*(1-a*a))
    for i,(k,a) in enumerate(((k1,A0),(k2,A1))):
        h=chop(t,k)
        if h>0: kn.pose(((R+.75)*math.cos(a),(R+.75)*math.sin(a),ZB+.04+3.2*(1-h)),(0,0,a+math.pi),True)
    [anchor("o%d"%i,(1.15*math.cos(a)*.98,1.15*math.sin(a)*.98,1.05)) for i,a in enumerate((A0,A1))]
    # the trick
    onB=t>sw; GB.location=(9.5*(1-sm(t,sw+.06,.5)),0,0); GB.rotation_euler=(0,0,math.pi/2*sm(t,turnit-.12,.55)); c1,c2=cuts+.30,cuts+.78; d1,d2=again+.16,again+.52; w1=t>=c1; vis(wB,onB and not w1)
    p1=sm(t,push-.06,.34); p2=sm(t,d2+.60,.34); g1=.035*(sm(t,c1,.1))*(1-p1); g2=.035*(sm(t,c2,.1))*(1-p1); l1=sm(t,take-.12,.55); m1=sm(t,take+.38,.42); l2=sm(t,d2+.17,.42); m2=sm(t,d2+.50,.34)
    for (i,j),g in pB.items():
        x=-i*W*p1+(-g1 if i<0 else g2 if i>0 else 0); y=-j*W*p2; z=0.; s=1.; on=onB and w1; ro=0.
        if i==0: z=2.3*l1; s=1-m1; x,y=0,2.2*m1; z+=.4*m1; on=on and m1<.97; ro=1.15*sm(l1,.68,.32)
        elif j==0: z=2.1*l2; s=1-m2; on=on and m2<.97; ro=1.15*sm(l2,.68,.32); x,y=x*math.cos(ro)+3.0*m2,x*math.sin(ro)       # in the frame of the turned cake +x is the back
        g.location=(x,y,z); g.rotation_euler=(0,0,ro); g.scale=(max(s,.01),)*3; vis(g,on)
    for k,x in((c1,-W),(c2,W),(d1,-W),(d2,W)):
        h=chop(t,k)
        if h>0: kn.pose((x,-3.1,ZB+.04+3.4*(1-h)),(0,0,math.pi/2),True)
    anchor("top",(0,0,TOP+.3)); anchor("seam",(0,-R*.5,TOP))
    # the page from 1906
    a=sm(t,trick+.25,.5); [show(o,a>.01) for o in page.children]; page.location=(0,2.35,2.80+5.5*(1-a)+.03*math.sin(t*1.6)); page.rotation_euler=(math.radians(-22),0,.05*math.sin(t*1.1))
    sad=sm(t,every,.3)*(1-sm(t,sw,.4)); mood=lerp(1. if not how<t<notl+.3 else .25,-.8,sad); bl=(1.3,4.4,8.3,12.6,16.0,19.8,23.0); look=(0,-.5,1.3) if t<trick+.3 else (0,1.5,3.)
    fr[0].pose(t,None,fr[0].see(look),mood,hop(t,take+.62,.42,.5)+hop(t,closed+.05,.42,.55)+hop(t,d2+.7,.42,.45)+hop(t,alone-.1,.4,.35),bl,on=not(a>.6))
    el=math.radians(34-2*sm(t,how,2.)-6*sm(t,trick,.6)); T=np.array([0,0,1.25+.65*sm(t,trick,.6)]); D=22.; camera(tuple(T+D*np.array([.03*math.sin(t*.45),-math.cos(el),math.sin(el)])),tuple(T),6.9-.35*sm(t,0,3.)+.35*sm(t,trick,.6))
if __name__=="__main__": build(); run(pose)
