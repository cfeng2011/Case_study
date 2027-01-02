"""A painting on two nails. Hung the normal way it stays on the other nail; wound red, blue, back red, back blue it falls as soon as either nail is pulled out. The string is a simulation (rope.py)."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from party import *
import rope as Rp
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e9; Z_=dict(np.load(D_+"/rope.npz")); YW=1.6; N=Rp.N; FP=60; PW,PH=Rp.PW,Rp.PH; XS,ZS=-.30,PH/2-.10
PR,PB=Q("red",.6)-.10,Q("blue",2.9)-.10; RW1,RW2=Q("pull2",2.3)-.28,Q("how",4.5)-.42; BK=.40; SW=Q("norm",8.)-.12; NO=Q("other",9.)-.62; WI=Q("wind",11.)-.30; R1,B1,R2,B2=Q("r1",12.),Q("b1",13.),Q("r2",14.5),Q("b2",16.); LF=Q("b2e",17.3); PW_=Q("any",20.)-.02; X3=Q("x3",26.)-.40; TH=Q("three",27.)
FALL=[(PR,RW1,"r",.95),(PB,RW2,"b",.95),(PW_,1e9,"b",.66)]      # pulled out at, rewound at, which nail, speed
L1=Rp.length(Z_["n0"]); L2=Rp.length(Z_["w0"])
def depth(s,wound):
    """distance of the string from the wall at arc length s"""
    if not wound: return np.full(len(s),.30)
    a,b=S0,S4; return np.interp(s,[0,a,b,b+.55,L2],[.24,.24,.24+.68,.24+.66,.24])
P_,lay_=Rp.path(*Rp.hooks(*Z_["wq"]),Rp.seqw()); s_=np.r_[0,np.cumsum(np.hypot(*np.diff(P_,axis=0).T))]; S0=float(s_[np.argmax(lay_>=1)]); S4=float(s_[np.nonzero(lay_<=4)[0][-1]])
SL=[float(s_[np.nonzero(lay_<=k)[0][-1]]) for k in(1,2,3,4)]      # the string leaves the 1st, 2nd, 3rd, 4th loop here
def tubeuv(name,L,m,r=.050,n=10):
    s=np.linspace(0,L,N); V,F=tube(np.stack([s,0*s,0*s],1),r,n); uv=[]
    for i in range(N-1):
        for q in range(n): uv+=[(s[i]*1.5+q/n,.5),(s[i]*1.5+(q+1)/n,.5),(s[i+1]*1.5+(q+1)/n,.5),(s[i+1]*1.5+q/n,.5)]
    uv+=[(0,.5)]*(2*n); return mesh(name,V,F,m,np.array(uv))
class Peg:
    def __init__(s,name,col,x,z):
        m=mat("peg"+name,col,.35,coat=.4); s.c=np.array([x,z]); p=[(.56,0),(.56,.05),(.50,.09),(.40,.10),(.40,1.16),(.385,1.215),(.34,1.25),(.0,1.27)]; s.o=[lathe("peg"+name,p,m)]; W,K=mat("pw","#FFFFFF",.2),mat("pk","#0B0E18",.15); s.e=[]
        for k in(-1,1): s.o+=[ball("pe",(k*.145,.09,1.26),.125,W,24,(1,1,.55)),ball("pp",(k*.145,.09,1.325),.062,K,16,(1,1,.5))]
        s.m=[mesh("pm%d"%i,*tube(P,.022,8),K) for i,P in enumerate(([(.13*math.sin(a),-.13-.07*math.cos(a),1.275) for a in np.linspace(-1.1,1.1,12)],[(-.09,-.18,1.275),(.09,-.18,1.275)]))]; a=np.linspace(0,math.tau,20,endpoint=False); s.m.append(mesh("pmo",*tube(np.stack([.055*np.cos(a),-.19+.07*np.sin(a),0*a+1.275],1),.03,8,True),K)); s.o+=s.m
    def pose(s,out=0.,at=None,mood=0,look=(0,0),on=True,rot=0.,sc=1.):
        """out: how far it has come out of the wall"""
        c=s.c if at is None else np.asarray(at,float); M=Matrix.Translation((c[0],YW-out,c[1]))@Matrix.Rotation(rot,4,"Y")@Matrix.Rotation(math.pi/2,4,"X")@Matrix.Scale(max(sc,1e-3),4)
        for o in s.o: o.matrix_world=M@Matrix(LOC.setdefault(o.name,o.matrix_basis.copy())); show(o,on and sc>.01)
        for i in(2,4): p=LOC[s.o[i].name]; s.o[i].matrix_world=M@Matrix.Translation((look[0]*.05,look[1]*.05,0))@p
        for i,o in enumerate(s.m): show(o,on and i==mood and sc>.01)
LOC={}
def build():
    global red,blu,grn,st,pic,fr,tip,sb
    room(wall=9.6,bg="#8A93C0",wtex="wall2",frames=False); box("wl",(0,YW+.05,3),(40,.1,30),mat("wl","#2C9C95",.95,"wallpaper",spec=.05),0,uvs=.11); lights(2300,900,key=(-7,-9,15),size=5)
    w=mat("sideb",tex="oak",rough=.45,coat=.2); sb=[box("top",(0,.25,-.10),(7.6,1.75,.20),w,.05,uvs=.18),box("body",(0,.30,-1.9),(7.2,1.5,3.4),mat("sidec","#F4EEE2",.5),.04)]
    for x in(-1.75,1.75): sb+=[box("door",(x,-.48,-1.75),(3.2,.08,2.6),mat("doorm","#E9DFCB",.5),.06),ball("kn",(x+(-.0),-.62,-1.3),.13,mat("gold","#FFC22E",.25,metal=.6),24)]
    red,blu,grn=Peg("r","#FF2F45",*Rp.CP[0]),Peg("b","#1F7BFF",*Rp.CP[1]),Peg("g","#FFC22E",0,5.6)
    tw=mat("twine",tex="twine",rough=.6,spec=.3); st=dict(n=tubeuv("sn",L1,tw),w=tubeuv("sw",L2,tw),q=tubeuv("sq",6.,tw)); tip=ball("tip",(0,0,0),.10,mat("tipm","#FFF3C0",.3,emit=2.2),24)
    G=mat("frame","#E8A21E",.32,metal=.55,coat=.3); pic=[box("canvas",(0,.02,0),(PW-.30,.08,PH-.30),mat("linen","#D8CDB8",.9),0)]; h=(PW-.34)/2; k=(PH-.34)/2
    q=mesh("mona",[(-h,-.035,-k),(h,-.035,-k),(h,-.035,k),(-h,-.035,k)],[(0,1,2,3)],mat("mona",tex="mona",rough=.55,spec=.25),[(0,.0),(1,.0),(1,1),(0,1)],smooth=False); pic.append(q)
    for z in(-1,1): pic.append(box("fr",(0,-.03,z*(PH/2-.11)),(PW,.20,.22),G,.07))
    for x in(-1,1): pic.append(box("fr",(x*(PW/2-.11),-.03,0),(.22,.20,PH),G,.07))
    for x in(-1,1):
        for z in(-1,1): pic.append(box("frc",(x*(PW/2-.11),-.035,z*(PH/2-.11)),(.27,.22,.27),G,.06))
    for x in(-1,1): pic.append(ball("hook",(x*Rp.HX,-.03,PH/2+.03),.075,mat("gold","#FFC22E",.25,metal=.6),20))
    for o in pic: LOC[o.name]=o.matrix_basis.copy()
    fr=[Friend("yellow",-2.36,.05,.53,.53,lean=.10),Friend("pink",2.36,.05,.53,.53,lean=-.10)]
def setpic(q,on=True,d=.17):
    M=Matrix.Translation((q[0],YW-d,q[1]))@Matrix.Rotation(-q[2],4,"Y")
    for o in pic: o.matrix_world=M@LOC[o.name]; show(o,on)
def setstr(k,P,dep,on=True):
    [show(o,on and j==k) for j,o in st.items()]
    if on: move(st[k],tube(np.stack([P[:,0],YW-dep,P[:,1]],1),.050,10)[0])
def snake(h,t,n=N):
    """the string stands up from the hook like a snake, its end looks around"""
    e=np.array([1.15*math.sin(1.5*t),4.35+.28*math.sin(2.7*t)]); u=np.linspace(0,1,n)[:,None]; a=np.array([h[0]-.5,h[1]+1.1]); b=e+np.array([-.9*math.cos(1.5*t),-.9]); return (1-u)**3*h+3*u*(1-u)**2*a+3*u*u*(1-u)*b+u**3*e
SLOW=.62
def at(A,i): i=min(max(i,0.),len(A)-1.001); j=int(i); return A[j]*(1-i+j)+A[j+1]*(i-j)
def pull(t,t0,side):
    """a nail comes out of the wall and flies away: depth, place, turn"""
    u=max(0.,t-t0); o=1.5*sm(t,t0-.10,.22)+5.*u; c=np.array([side*(1.12+2.6*u),5.55+1.6*u-5.5*u*u]); return o,(c if u>0 else None),-side*5*u,u<1.0
def pose(t):
    rk=dict(out=0.,mood=0); bk=dict(out=0.,mood=0); w=Z_["wq"]; ev=next((e for e in FALL if e[0]-.40<t<(e[1]+BK)),None) if t<X3+.25 else None; L_=np.linspace(0,L2,N)
    if SW<=t<WI:      # the normal way
        k=(t-NO)*FP*.85; M_=Z_["nM"]; P=Z_["n0"] if k<=0 else at(Z_["nX"],k); q=M_[0].copy() if k<=0 else at(M_,k+1); setstr("n",P,depth(np.linspace(0,L1,N),False)); setpic(q)
        if k>-.4*FP: rk["mood"]=2
        if k>0: o,c,r,on=pull(t,NO,-1); rk.update(out=o,at=c,rot=r,on=on)
    elif WI<=t<PW_-.40:      # the string is wound
        back=sm(t,WI,.42); pa=sm(t,LF,.55); pa=pa+.10*math.sin(11*(t-LF-.55))*math.exp(-5*(t-LF-.55)) if t>LF+.55 else pa; qs=np.array([XS,ZS,0.]); q=qs+(w-qs)*pa
        if t<WI+.45: q0=at(Z_["nM"],.85*(WI-NO)*FP+1); q=q0+(qs-q0)*back
        setpic(q); P,l=Rp.path(*Rp.hooks(*q),Rp.seqw()); P,l,L=Rp.even(P,l); rk["out"]=1.6*(1-sm(t,WI+.05,.35)); rk["on"]=t>WI+.03
        if t<LF:
            K=[(WI+.5,0.),(R1,.25),(R1+.95,SL[0]+.5),(B1+.05,SL[0]+.9),(B1+.95,SL[1]+.15),(R2+.25,SL[1]+.5),(R2+1.45,SL[2]+.35),(B2+.15,SL[2]+.7),(B2+1.15,SL[3]+.10),(LF-.02,L2)]; S=float(np.interp(t,[a for a,_ in K],[b for _,b in K]))*L/L2; i=S/L*(N-1); j=int(i); E=P[min(j,N-1)]+(P[min(j+1,N-1)]-P[min(j,N-1)])*(i-j); P=P.copy(); P[j+1:]=E; dp=depth(L_,True); dp[j+1:]=dp[min(j+1,N-1)]; setstr("w",P,dp,S>.02); show(tip,S>.02); tip.location=(E[0],YW-dp[min(j+1,N-1)],E[1])
        else: setstr("w",P,depth(L_,True))
    elif t<X3+.25:      # it hangs, and falls when a nail is pulled out
        q=w.copy(); P=Z_["w0"]; q[0]+=0*t
        if ev:
            tp,rw,K,v=ev; i=(t-tp)*FP*v; i=i if t<rw else min((rw-tp)*FP*v,1.15*FP)*(1-sm(t,rw,BK)); i=max(0.,i); P=at(Z_["X"+K],i); q=at(Z_["M"+K],i+1) if i>0 else q; tt=tp+i/FP/v; a,b=(rk,bk) if K=="r" else (bk,rk); a["mood"]=2; b["mood"]=2 if i<30 else 0
            if t>tp: o,c,r,on=pull(tt,tp,-1 if K=="r" else 1); a.update(out=o,at=c,rot=r,on=on)
        setstr("w",P,depth(L_,True)); setpic(q,q[1]>-3.4)
    else:
        g=sm(t,X3+.25,.35); q=np.array([0,ZS-3.2*(1-sm(t,X3+.25,.45)),0.]); setpic(q); k=sm(t,X3+.5,.6); P=snake(Rp.hooks(*q)[0],t); n_=int(k*(N-1)); P[n_+1:]=P[n_]; setstr("q",P,.24+.25*np.linspace(0,1,N),k>.02); show(tip,k>.02); tip.location=(P[-1][0],YW-.49,P[-1][1])
    if t>=X3:
        m=sm(t,X3,.45); rk.update(at=(lerp(-1.12,-1.85,m),5.55),out=0.,on=True,rot=0.,mood=1); bk.update(at=(lerp(1.12,1.85,m),5.55),out=1.6*(1-sm(t,X3+.15,.35)),on=t>X3+.13,rot=0.,mood=1)
    grn.pose(out=1.5*(1-sm(t,TH-.2,.3)),on=t>TH-.2,mood=1,look=(0,-.6),at=(0,5.55),sc=1.)
    if not(WI+.5<t<LF or t>X3+.55): show(tip,False)
    lk=lambda c: tuple(np.clip((np.array([q[0],q[1]])-c)*.45,-1,1)); red.pose(look=lk(Rp.CP[0]),**rk); blu.pose(look=lk(Rp.CP[1]),**bk)
    T_=(q[0],YW-.3,max(q[1]+.3,-1.)); fl=[(a,b,.80 if v>.9 else 1.25) for a,b,_,v in FALL]
    if WI+.5<t<LF: T_=tuple(tip.location)
    for i,f in enumerate(fr):
        h=hop(t,SW+.1+.1*i,.34,.25)+hop(t,LF+.55+.1*i,.36,.3)
        for a,b,c in fl:
            if a<t<b: h+=hop(t,a+c,.34,.42)+hop(t,a+c+.42+.1*i,.3,.2)
        f.pose(t,f.p,f.see(T_),(-.55 if any(a+.05<t<b for a,b,_ in fl) else .15 if t<SW else 1. if LF+.5<t<PW_ else .5),h,[b+.35*i for b in(2.2,5.1,7.9,10.8,13.7,16.6,19.0,22.1,24.9)],turn=(.22,-.22)[i])
    z=sm(t,WI+.1,.8)*(1-sm(t,LF,.8)); sx=-.20*(1-sm(t,SW-.2,.4)+sm(t,WI,.8)-sm(t,X3,.6)); sh_=sum(.05*math.sin(60*(t-a-c))*math.exp(-9*(t-a-c)) for a,b,c in fl if a+c<t<b); w=lerp(6.05,5.0,z); to=(sx,0,lerp(2.72,3.75,z)+sh_); camera((.35*math.sin(t*.3)+sx,-17.,to[2]+2.2),to,w)
    anchor("red",(Rp.CP[0][0],YW-1.,Rp.CP[0][1])); anchor("blue",(Rp.CP[1][0],YW-1.,Rp.CP[1][1])); anchor("pic",(float(q[0]),YW-.3,float(q[1])))
def pop_(t,a): return sm(t,a,.25)
if __name__=="__main__": build(); run(pose)
