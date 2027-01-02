"""A square cake for seven: equal lengths of the edge, cuts to the middle. Every piece is made of triangles with the same height, so all are equal, with a corner or without."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
A=2.18; C0=np.array([0.,-.75]); TOP=1.50; S0=.22; IN=(A-.11)/A; NP=7
def edge(s):
    """point on the rim, s counts sides from the front left corner"""
    s=s%4; k=int(s); u=(s-k)*2*A-A; return np.array([(u,-A),(A,u),(-u,A),(-A,-u)][k])
def rim_s(p):
    q=np.asarray(p,float); q=q/np.abs(q).max()*A; x,y=q; return ((x+A)/(2*A) if y<=-A+1e-9 else 1+(y+A)/(2*A) if x>=A-1e-9 else 2+(A-x)/(2*A) if y>=A-1e-9 else 3+(A-y)/(2*A))%4
def rim(s0,s1): return [edge(s0)]+[edge(k) for k in range(math.floor(s0)+1,math.ceil(s1)) if s0<k<s1]+[edge(s1)]
def marks(n,s0=S0): return [s0+4*i/n for i in range(n+1)]
def build():
    global PC,key,fill,ln,ln7,mk,kn,fr,walk,trail,CEN,hl,eb,wr,pl
    room(wall=10.4); key,fill=lights(3000,820,size=5); board(10.4,11.6); pl=prism("plate",[(C0[0]+x*(A+.42),C0[1]+y*(A+.42)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))],0,.10,mat("china","#FFFFFF",.18,spec=.6,coat=.5),None,.18,.04)
    sp=mat("sponge",rough=.9,tex="sponge",rep=(1.,1.),spec=.15); cr=mat("cream","#FFF7EC",.55,spec=.3); fo=mat("frost","#7A3E22",.34,spec=.45,coat=.35); cs=("#FF4B5C","#FFD23F","#4FC3F7","#7ED957","#FFFFFF"); sm_=[mat("spr"+c,c,.4,emit=.12) for c in cs]; rg=np.random.default_rng(5); PC=[]; CEN=[]; M=marks(NP); SP=[]
    while len(SP)<210:
        p=(rg.random(2)*2-1)*(A-.14)
        if all(np.hypot(*(p-q[:2]))>.17 for q in SP): SP.append((*p,rg.random()*math.pi,int(rg.random()*5)))
    for i in range(NP):
        E_=rim(M[i],M[i+1]); I_=[q*IN for q in E_]; O=[(0.,0.)]+[tuple(q) for q in E_]; J=[(0.,0.)]+[tuple(q) for q in I_]; strip=[tuple(q) for q in E_]+[tuple(q) for q in I_[::-1]]; L=[]
        for nm,poly,z0,z1,m in(("s1",J,.10,.56,sp),("c1",J,.56,.66,cr),("s2",J,.66,1.10,sp),("c2",J,1.10,1.18,cr),("fs",strip,.10,1.20,fo),("ft",O,1.18,TOP,fo)): L.append(prism(nm,poly,z0,z1,m,None,.5,.02 if nm in("ft",) else 0))
        V=[];F=[];MI=[]
        for x,y,a,c in SP:
            s=(rim_s((x,y))-S0)%4
            if not(M[i]-S0<s<M[i+1]-S0): continue
            d=[abs(x*e_[1]-y*e_[0])/np.hypot(*e_) for e_ in(E_[0],E_[-1])]
            if min(d)<.10: continue
            v,f=tube([(x-.09*math.cos(a),y-.09*math.sin(a),TOP+.018),(x+.09*math.cos(a),y+.09*math.sin(a),TOP+.018)],.034,7); o=len(V); V+=[tuple(q) for q in v]; F+=[tuple(o+j for j in g) for g in f]; MI+=[c]*len(f)
        L.append(mesh("sprk",V,F,sm_,None,MI)); PC.append(group(f"P{i}",L)); ar=0; ce=np.zeros(2)
        for a_,b_ in zip(E_[:-1],E_[1:]): w=abs(a_[0]*b_[1]-a_[1]*b_[0])/2; ar+=w; ce+=(a_+b_)/3*w
        CEN.append(ce/ar); print("piece",i,"corner" if len(E_)>2 else "flat","area share",round(ar/(4*A*A),5),"edge",round((M[i+1]-M[i])*2*A,4))
    V=[];F=[];MI=[]
    for x,y,a,c in SP: v,f=tube([(x-.09*math.cos(a),y-.09*math.sin(a),TOP+.018),(x+.09*math.cos(a),y+.09*math.sin(a),TOP+.018)],.034,7); o=len(V); V+=[tuple(q) for q in v]; F+=[tuple(o+j for j in g) for g in f]; MI+=[c]*len(f)
    global whole; whole=[prism("whole",[(x*A,y*A) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))],.10,TOP,fo,None,.5,.05),mesh("sprw",V,F,sm_,None,MI)]
    g=mat("glow","#FFE14A",emit=8.); r=mat("glowr","#FF5A4B",emit=5.); ln=[mesh(f"l{i}",*tube([(0,0,0),(1,0,0)],.045,8),g) for i in range(23)]; wr=[mesh(f"w{i}",*tube([(0,0,TOP+.05),(*(edge(rim_s((math.cos(-1.2+i*math.tau/7),math.sin(-1.2+i*math.tau/7))))),TOP+.05)],.04,8),r) for i in range(7)]; hl=[mesh(f"h{i}",*tube([(0,0,TOP+.06),(*p,TOP+.06)],.055,8),g) for i,p in enumerate(((0,-A),(A,0),(0,A),(-A,0)))]
    col=("#FF4B5C","#FFB01F","#7ED957","#33C7FF","#6F7BFF","#FF6AD5","#FFE14A"); eb=[mesh(f"e{i}",*tube([(*(q*1.012),TOP+.02) for q in rim(M[i]+.015,M[i+1]-.015)],.085,10),mat("eb"+col[i],col[i],.4,emit=.45)) for i in range(NP)]
    for o in(*ln,*wr,*hl,*eb): o.location=(C0[0],C0[1],0)
    mk=[group(f"m{i}",[lathe("ps",[(0,0),(.035,0),(.035,.42),(0,.42)],mat("steel","#DCE4EE",.35,metal=.75),10),ball("ph",(0,0,.50),.14,mat("pinr","#E5302F",.3,coat=.7),20)]) for i in range(7)]; trail=mesh("trail",*tube(np.zeros((90,3))+np.linspace(0,1,90)[:,None],.045,8),g); walk=ball("walk",(0,0,0),.20,mat("walkm","#FFE14A",.3,emit=5.),24); kn=Knife(3.05,.52)
    fr=[Friend(n,x,y,z,.86,lean=l) for n,x,y,z,l in(("yellow",0,5.6,.2,.30),("green",-3.0,5.0,.2,.28),("purple",3.0,5.0,.2,-.28),("pink",-3.95,1.6,.35,.28),("mint",3.95,1.6,.35,-.28),("orange",-3.95,-2.4,.35,.28),("red",3.95,-2.4,.35,-.28))]
def pose(t):
    can,seven,frost,dont,meas,walk_,split,cutt,some,dont2,equal,height,same,so,works,five,nine,tw,just=[Q(k) for k in("can","seven","frost","dont","meas","walk_","split","cutt","some","dont2","equal","height","same","so","works","five","nine","tw","just")]; end=Q("total",36.); M=marks(NP)
    TC=cutt+.30; DC=.235; EC=TC+7*DC; out=sm(t,EC+.05,.45)*(1-sm(t,height-.35,.4)); at=lambda x,y,z=0.:(C0[0]+x,C0[1]+y,z)
    for i,g in enumerate(PC):
        c=CEN[i]; n=c/np.linalg.norm(c); cor=len(rim(M[i],M[i+1]))>2; h=(hop(t,some+.25+.11*i,.42,.55) if cor else hop(t,dont2+.05+.07*i,.42,.55))+hop(t,equal+.1+.05*i,.40,.35); p=n*(.42*out)+n*.012; g.location=at(p[0],p[1],h)
    uncut=t<EC+.04 or t>height-.02
    for o in whole: o.location=at(0,0,drop(t,-.05,2.6,.40)); show(o,uncut)
    for g in PC: [show(o,not uncut) for o in g.children]
    # wrong: equal angles; then the walk around the rim with a pin at every seventh
    for i,o in enumerate(wr): show(o,dont+.05+.04*i<t<meas-.02)
    w0,w1=walk_+.05,split+.75; u=sm(t,w0,w1-w0); on=w0<t<w1+.3; show(walk,w0-.2<t<w1+.05); q=edge(S0+4*u); walk.location=at(q[0],q[1],TOP+.12+.08*abs(math.sin(t*16))); show(trail,w0<t<TC+.1)
    if w0<t<TC+.1: s=np.linspace(S0,S0+4*max(u,.004),90); P_=np.array([(*edge(x),TOP+.03) for x in s]); move(trail,tube(P_,.045,8)[0]); trail.location=at(0,0)
    for i,g in enumerate(mk): s_=S0+4*i/7; v=sm(t,w0+(w1-w0)*INV(i/7)+.02,.25)*(1-sm(t,EC+.0,.25)); q=edge(s_); g.location=at(q[0]*.985,q[1]*.985,TOP-.10+2.2*(1-v)); [show(o,v>.02) for o in g.children]
    # seven quick cuts, tip of the knife in the middle
    for i,o in enumerate(ln):
        if t<height-.3: v=sm(t,TC+DC*i+DC*.35,.10) if i<7 else 0; q=edge(S0+4*i/7) if i<7 else (0,0); on=v>.02 and t<EC+.1
        else:
            N,t0=(5,five-.08) if t<nine-.08 else (9,nine-.08) if t<tw-.08 else (23,tw-.08); v=sm(t,t0+.012*i,.22) if i<N else 0; q=edge(S0+4*i/N) if i<N else (0,0); on=v>.02 and t>five-.08
        show(o,on)
        if on: e_=np.array(q); move(o,tube([(e_[0],e_[1],TOP+.05),(e_[0]*(1-v)+.0,e_[1]*(1-v),TOP+.05)],.04,8)[0])
    if TC-.45<t<EC+.45:
        i=max(0,min(6,int((t-TC)/DC))); v=max(0,min(1,(t-TC-DC*i)/DC)); a=lambda j:math.atan2(*edge(S0+4*(j%7)/7)[::-1]); a0,a1=a(i),a(min(6,i+1)); d=(a1-a0+math.pi)%math.tau-math.pi; an=a0+d*sm(v,.62,.38); L=np.hypot(*edge(S0+4*i/7)); z=.16+(TOP+.75)*abs(1-math.sin(math.pi*min(1,v*1.15)))**1.2 if t<EC else .2+6*sm(t,EC,.4); z+=5*(1-sm(t,TC-.42,.42)); u_=np.array([math.cos(an),math.sin(an)]); kn.pose(at(*(u_*3.05),z),(0,0,an+math.pi),True)
    else: kn.pose((0,0,-60),on=False)
    for i,o in enumerate(hl): show(o,height+.05+.06*i<t<works-.05)
    for i,o in enumerate(eb): show(o,same+.0+.07*i<t<works-.05)
    b_=(1.5,3.9,6.8,10.1,13.7,17.4,20.8,24.6,28.1,31.7,34.8); tg=tuple(np.array(walk.location)) if w0<t<w1 else at(0,0,1.)
    for i,f in enumerate(fr): jy=hop(t,.36+.03*i,.40,.42)+hop(t,seven+.10+.08*i,.40,.5)+hop(t,equal+.25+.06*i,.42,.5)+hop(t,just+.5+.06*i,.42,.55); f.at=np.array([*f.p]); f.pose(t,None,f.see(tg),1.-1.3*sm(t,dont+.1,.3)*(1-sm(t,meas+.1,.3)),jy,[b+.27*i%1.7 for b in b_],turn=(0,.15,-.15,.35,-.35,.35,-.35)[i])
    z=sm(t,meas,.9)*(1-sm(t,works-.2,.9)); camera((.3*math.sin(t*.25),-13.2,20.6),(0,.42-.55*z,.0),10.1-.35*sm(t,0,4)-1.9*z); anchor("cen",at(0,0,TOP))
    for i in range(7): c=CEN[i]; n=c/np.linalg.norm(c); p=c*1.12+n*.42*out; anchor(f"n{i}",at(p[0],p[1],TOP+.1)); q=edge(S0+4*(i+.5)/7); anchor(f"e{i}",at(q[0]*1.20,q[1]*1.20,TOP+.1)); q=edge(S0+4*i/7); anchor(f"m{i}",at(q[0],q[1],TOP+.75))
    for i,p in enumerate(((0,-A),(A,0),(0,A),(-A,0))): anchor(f"h{i}",at(p[0]*.52,p[1]*.52,TOP+.1))
def INV(v):
    a,b=0.,1.
    for _ in range(30): m=(a+b)/2; a,b=(m,b) if m*m*(3-2*m)<v else (a,m)
    return (a+b)/2
if __name__=="__main__": build(); run(pose)
