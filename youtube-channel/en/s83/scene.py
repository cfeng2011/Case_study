"""Nine pegs touched by one string with four straight lines that leave the square, and with three lines because the pegs are thick."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
A=1.92; O_=np.array([-2.78,-2.95]); RK=.25; HZ=.86; W=lambda p,z=HZ:np.array([O_[0]+p[0]*A,O_[1]+p[1]*A,z])
m_=.24; YT=1+1/(2*m_); YB=1-1/(2*m_)
WRONG=[(0,0),(0,2),(2,2),(2,0),(0,0)]; FOUR=[(0,0),(0,3),(3,0),(0,0),(2.32,2.32)]; THREE=[(-m_*1.25,-.25),(m_*(YT-1),YT),(1-m_*(YB-1),YB),(2+m_*1.25,2.25)]
PEG=[(i,j) for j in range(3) for i in range(3)]
def build():
    global key,fill,peg,lit,stems,rope,rope2,tip,pin,fr
    room(wall=11.2); key,fill=lights(2900,820,size=5); board(9.8,13.2); wd=mat("pegw","#FBF3E2",.45,spec=.4,coat=.3); hi=mat("pegy","#FF9E00",.35,spec=.5,coat=.4,emit=.28); st=mat("wal",rough=.4,tex="walnut",rep=(.5,1.),coat=.4); r=RK*A; peg=[];lit=[];stems=[]
    box("plate",(O_[0]+A,O_[1]+A,.04),(2*A+1.7,2*A+1.7,.10),mat("mint","#8FD3C4",.8,sheen=.1),.05)
    K_=[(0,.42),(r*.72,.42),(r*.97,.50),(r,.60),(r*.95,.70),(r*.78,.765),(r*.4,.785),(0,.79)]
    for p in PEG:
        x,y,_=W(p); a=lathe("stem",[(0,0),(.22,0),(.18,.12),(.17,.46),(0,.46)],st,24); a.location=(x,y,.04); b=lathe("knob",K_,wd,40); b.location=(x,y,.04); c=lathe("knoby",[(q*1.015,z+.004*(z>.6)) for q,z in K_],hi,40); c.location=(x,y,.04); peg.append(b); lit.append(c); stems.append(a)
    rope=mesh("rope",*tube(np.zeros((80,3))+np.linspace(0,1,80)[:,None],.075,10),mat("rope","#E5302F",.55,spec=.4,sheen=.3,emit=.10)); rope2=mesh("ropew",*tube(np.zeros((80,3))+np.linspace(0,1,80)[:,None],.075,10),mat("ropew","#3E6FE0",.55,spec=.4,sheen=.3,emit=.10)); tip=ball("tip",(0,0,0),.17,mat("tipm","#FFE14A",.3,emit=5.),24)
    pin=[group(f"pin{i}",[lathe("ps",[(0,0),(.05,0),(.05,.66),(0,.66)],mat("steel","#DCE4EE",.35,metal=.75),12),ball("ph",(0,0,.80),.19,mat("pinr","#E5302F",.3,coat=.7),24)]) for i in range(2)]
    fr=[Friend("yellow",-2.75,8.0,.35,1.2),Friend("pink",2.75,8.0,.35,1.2,lean=-.28)]
def along(P,K,t):
    """string along corners P, corner i reached at time K[i]: points so far, the end"""
    X=[W(P[0])]
    for i in range(1,len(P)):
        a,b=W(P[i-1]),W(P[i]); u=sm(t,K[i-1][1],K[i][0]-K[i-1][1])
        if u<=0: break
        X.append(a+(b-a)*u)
        if u<1: break
    return np.array(X)
def rope_mesh(o,X,on):
    show(o,on and len(X)>1)
    if on and len(X)>1:
        L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))]); s=np.linspace(0,L[-1],80-len(X)); s=np.sort(np.concatenate([s,L])); s[1:]=np.maximum(s[1:],s[:-1]+1e-4); P_=np.stack([np.interp(s,L,X[:,j]) for j in range(3)],1); V=tube(P_,.075,10)[0]; move(o,V)
def touched(X,p,r):
    q=W(p); 
    for i in range(1,len(X)):
        a,b=X[i-1],X[i]; d=b-a; n=d@d; u=max(0,min(1,((q-a)@d)/n)) if n>1e-9 else 0
        if np.linalg.norm(a+d*u-q)<=r+.002: return True
    return False
def pose(t):
    nine,one,can,stay,miss,dont,start,past,down,nxt,back,up,alln,nobody,thick,three=[Q(k) for k in("nine","one","can","stay","miss","dont","start","past","down","nxt","back","up","alln","nobody","thick","three")]; end=Q("total",30.); cd,go=Q("cd"),Q("go")
    k0=cd-.35; dw=.62; KW=[(k0,k0)]+[(k0+dw*(i+1),k0+dw*(i+1)+.03) for i in range(4)]
    K4=[(start+.25,past-.05),(past+.72,down-.05),(nxt+.62,back-.10),(back+.60,up-.08),(up+.80,99)]
    K3=[(thick+.35,thick+.40),(thick+1.25,thick+1.32),(thick+2.12,thick+2.19),(thick+2.95,99)]
    X=None; w_on=k0<t<dont+.35; X=along(WRONG,KW,t) if w_on else None; fade=sm(t,dont+.05,.3)
    if w_on and fade>0: X=X.copy(); X[:,2]+=6*fade*fade
    rope_mesh(rope2,X if w_on else np.zeros((1,3)),w_on); on4=start+.1<t<thick+.05; on3=t>=thick+.35; Y=along(FOUR,K4,t) if on4 else along(THREE,K3,t) if on3 else None; rope_mesh(rope,Y if Y is not None else np.zeros((1,3)),Y is not None)
    Z=X if w_on and fade==0 else Y; show(tip,Z is not None and not(w_on and t>KW[-1][0]+.1) and t<(K4[-1][0]+.2 if on4 else K3[-1][0]+.2 if on3 else 99)); 
    if Z is not None: tip.location=tuple(Z[-1]+np.array([0,0,.10]))
    n=0
    for i,p in enumerate(PEG):
        on=Z is not None and touched(Z,p,(RK*A if on3 else .05)); n+=on; show(lit[i],on); show(peg[i],not on); j=.05*math.sin(t*38)*math.exp(-3*(t-miss)) if t>miss and p==(1,1) and t<dont+.6 else 0; z_=.04+drop(t,-.05,2.2,.32+.035*i); [setattr(o,"location",(W(p)[0]+j,W(p)[1],z_)) for o in(peg[i],lit[i])]; stems[i].location.z=z_
    for i,(c,t0) in enumerate(((FOUR[1],past+.15),(FOUR[2],nxt+.05))): u=sm(t,t0,.3)*(1-sm(t,thick-.1,.3)); g=pin[i]; g.location=tuple(W(c,0.)+np.array([0,0,5*(1-u)])); [show(o,u>.01) for o in g.children]
    b_=(1.5,3.9,6.8,10.1,13.7,17.4,20.8,24.6,28.1,31.7); tg=tuple(Z[-1]) if Z is not None else tuple(W((1,1))); jy=lambda i:hop(t,alln+.15+.1*i,.42,.6)+hop(t,K3[-1][0]+.15+.1*i,.42,.6)
    for i,f in enumerate(fr): f.at=np.array([*f.p]); f.pose(t,None,f.see(tg),1.-1.7*(sm(t,miss,.25)*(1-sm(t,start-.1,.3))),jy(i),[b+.4*i for b in b_],turn=(.22,-.22)[i])
    z=sm(t,thick-.1,.8); q=1-sm(t,dont+.1,.9); cx=-.86*q; camera((cx+.3*math.sin(t*.25),-13.2+.2*q,21.0),(cx,.55-.55*z+.25*q,-.1),9.0-.25*sm(t,0,4)+.65*z-1.0*q)
    [anchor(f"p{i}",tuple(W(p,1.1))) for i,p in enumerate(PEG)]; F=[np.array(q) for q in FOUR]; [anchor(f"l{i}",tuple(W(F[i]*(1-u)+F[i+1]*u,1.1))) for i,u in enumerate((.86,.30,.17,.80))]; T_=[np.array(q) for q in THREE]; [anchor(f"m{i}",tuple(W(T_[i]*(1-u)+T_[i+1]*u,1.1))) for i,u in enumerate((.80,.5,.42))]
if __name__=="__main__": build(); run(pose)
