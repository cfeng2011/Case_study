"""A marble race: Track = walls, pegs, motors, seesaws, belts, fans, portals and doors that count; race.cpp lets the marbles run, the result is kept in $WORK/race.
y points down, pixels and seconds. tr=Track("name"); tr.wall((0,0),(500,80)); tr.door(400,500,900,N=90); tr.run(balls,T=60); tr.at(t) -> marbles (n,3), motors, shifts, doors"""
import os,sys,math,hashlib,subprocess,numpy as np
DR=os.path.dirname(os.path.abspath(__file__)); WR=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work")+"/race/"; os.makedirs(WR,exist_ok=True); FPSR=60
def _exe():
    quick=bool(os.environ.get("LAST")) and not os.environ.get("EXACT"); exe,src=WR+("race_fast" if quick else "race"),DR+("/race_fast.cpp" if quick else "/race.cpp"); O=["-fno-math-errno","-fno-trapping-math","-fassociative-math","-freciprocal-math","-fno-signed-zeros","-ffp-contract=fast"] if quick else []
    if not os.path.exists(exe) or os.path.getmtime(exe)<os.path.getmtime(src): subprocess.check_call(["g++","-O3","-march=native",*O,"-w","-o",exe+f".{os.getpid()}",src]); os.rename(exe+f".{os.getpid()}",exe)
    return exe
class Track:
    def __init__(s,name,W=1320.,G=2000.,eb=.25): s.name,s.W,s.G,s.eb=name,W,G,eb; s.S=[]; s.P=[]; s.H=[]; s.Z=[]; s.O=[]; s.D=[]; s.K=[]; s.look=[]      # look: what the painter needs (kind, data)
    def wall(s,*pts,th=9.,e=.2,mu=.30,belt=0.,t0=-9.,t1=1e9,move=(0,0,1,0),kind="w"):
        k=len(s.S); [s.S.append((*a,*b,th,e,mu,belt,t0,t1,*move)) for a,b in zip(pts,pts[1:])]; s.look.append((kind,dict(pts=list(pts),th=th,belt=belt,move=move,i=k,t0=t0,t1=t1))); return k
    def arc(s,cx,cy,r,a0,a1,n=0,**k): n=n or max(3,int(abs(a1-a0)*r/26)); return s.wall(*[(cx+r*math.cos(a0+(a1-a0)*i/n),cy+r*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)],**k)
    def peg(s,x,y,r=8.,e=.35,kick=0.,kind="p"): s.P.append((x,y,r,e,kick)); s.look.append((kind,dict(x=x,y=y,r=r,kick=kick)))
    def rotor(s,x,y,arms,om=2.,a=0.,th=9.,amp=0.,per=1.,ph=0.,e=.2,mu=.35,hub=16.,kind="r"):
        """arms: [(length, angle)] from the middle, or [(x1,y1,x2,y2)]"""
        A=[(0.,0.,q[0]*math.cos(q[1]),q[0]*math.sin(q[1]),th,0.) if len(q)==2 else (*q[:4],th,0.) for q in arms]; s.H.append(((x,y,a,0.,om,amp,per,ph,-1e9,1e9,0.,e,mu,-9.),A)); s.look.append((kind,dict(i=len(s.H)-1,x=x,y=y,arms=A,hub=hub))); return len(s.H)-1
    def seesaw(s,x,y,arms,I=2e5,lim=.45,damp=1.2,a=0.,th=9.,e=.1,mu=.35,hub=14.,spring=0.,kind="s"):
        """arms like rotor, or (x1,y1,x2,y2,L): hangs at the end of the beam, L from the middle, and stays level"""
        A=[(0.,0.,q[0]*math.cos(q[1]),q[0]*math.sin(q[1]),th,0.) if len(q)==2 else (*q[:4],th,q[4] if len(q)>4 else 0.) for q in arms]; s.H.append(((x,y,a,I,0.,spring,1.,0.,-lim,lim,damp,e,mu,-9.),A)); s.look.append((kind,dict(i=len(s.H)-1,x=x,y=y,arms=A,hub=hub))); return len(s.H)-1
    def fan(s,x1,y1,x2,y2,ax=0.,ay=-3000.,drag=0.,t0=-9.,t1=1e9,kind="f"): s.Z.append((x1,y1,x2,y2,ax,ay,drag,t0,t1)); s.look.append((kind,dict(box=(x1,y1,x2,y2),ax=ax,ay=ay,t0=t0,t1=t1)))
    def portal(s,x,y,r,X,Y,vx=0.,vy=0.): s.O.append((x,y,r,X,Y,vx,vy)); s.look.append(("o",dict(x=x,y=y,r=r,X=X,Y=Y)))
    def door(s,x1,x2,y,N=0,tOpen=-9.,tClose=1e9,th=10.,y2=None,kind="d"): s.D.append((x1,y,x2,y if y2 is None else y2,th,tOpen,tClose,N)); s.look.append((kind,dict(i=len(s.D)-1,x1=x1,x2=x2,y=y,y2=y if y2 is None else y2,N=N,th=th))); return len(s.D)-1
    def bob(s,t0,x,y,vy,vx=160.,R0=90.,grow=.02,A=9000.,range_=3.2,ylim=5000.): s.K.append((t0,x,y,vy,vx,R0,grow,A,range_,ylim))
    def text(s,balls,T,bot,sub,extra):
        f=lambda q:" ".join(f"{v:.5g}" if abs(v)>=1e6 else f"{v:.4f}" for v in q); L=[f"T {T:.3f} {FPSR} {sub} {s.G} {bot} {s.eb} {extra}"]+["S "+f(q) for q in s.S]+["P "+f(q) for q in s.P]
        for h,A in s.H: L.append("H "+f(h)); L+=["A "+f(a) for a in A]
        return "\n".join(L+["Z "+f(q) for q in s.Z]+["O "+f(q) for q in s.O]+[f"D {f(q[:7])} {q[7]}" for q in s.D]+["K "+f(q) for q in s.K]+["B "+" ".join(repr(float(v)) for v in b) for b in balls])+"\n"
    def run(s,balls,T=60.,bot=6000.,sub=12,extra=3.,keep=True):
        """balls: (r, x, y, vx, vy, second)"""
        txt=s.text(balls,T,bot,sub,extra); exe=_exe(); h=hashlib.md5((txt+open(DR+"/race.cpp").read()).encode()).hexdigest()[:12]; f=f"{WR}{s.name}_{h}"
        keep=keep and not os.environ.get("LAST")
        if not keep or not os.path.exists(f+".npz"):
            p=f"{WR}{s.name}.{os.getpid()}"; open(p+".in","w").write(txt); subprocess.check_call([exe,p+".in",p+".bin",p+".hit",p+".pass"]); hd=np.fromfile(p+".bin",np.int32,5); a=np.fromfile(p+".bin",np.float32,offset=20); n,nh,ns,nd,nk=map(int,hd); a=a.reshape(-1,3*n+nh+2*ns+2*nd+4*nk); ps=[l.split() for l in open(p+".pass")]; ht=[l.split() for l in open(p+".hit")]
            d=dict(a=a,hd=hd,ps=np.array([(int(q[1]),int(q[2]),float(q[3]),float(q[4])) for q in ps if q[0]=="pass"]).reshape(-1,4),cl=np.array([(int(q[1]),float(q[2])) for q in ps if q[0]=="close"]).reshape(-1,2),pt=np.array([(int(q[1]),int(q[2]),float(q[3])) for q in ps if q[0]=="port"]).reshape(-1,3),ea=np.array([(int(q[2]),*map(float,q[3:6])) for q in ps if q[0]=="eat"]).reshape(-1,4),ht=np.array([(float(q[0]),float(q[1]),float(q[2]),float(q[3]),"bwk".index(q[4])) for q in ht]).reshape(-1,5)); [os.remove(p+e) for e in(".in",".bin",".hit",".pass")]
            if keep: np.savez(f+f".{os.getpid()}.npz",**d); os.rename(f+f".{os.getpid()}.npz",f+".npz")
        else: z=np.load(f+".npz"); d={k:z[k] for k in z.files}
        s.a=d["a"]; s.hd=d["hd"]; s.ps=d["ps"]; s.cl=d["cl"]; s.pt=d["pt"]; s.ea=d["ea"]; s.ht=d["ht"]; s.n=int(s.hd[0]); s.nf=len(s.a); s.T=s.nf/FPSR; s.r=np.array([b[0] for b in balls]); s.balls=balls; return s
    def at(s,t):
        q=min(s.nf-1.,max(0.,t*FPSR)); i=int(q); j=min(s.nf-1,i+1); k=q-i; n,nh,ns,nd,nk=map(int,s.hd); A,B=s.a[i],s.a[j]; P=A[:3*n].reshape(n,3); Q=B[:3*n].reshape(n,3); R=P*(1-k)+Q*k; jump=np.abs(P[:,:2]-Q[:,:2]).max(1)>120; R[jump]=P[jump]; bad=np.isnan(R[:,0]); R[bad]=P[bad]; h=A[3*n:3*n+nh]*(1-k)+B[3*n:3*n+nh]*k; m=A[3*n+nh:3*n+nh+2*ns].reshape(-1,2)*(1-k)+B[3*n+nh:3*n+nh+2*ns].reshape(-1,2)*k; d=A[3*n+nh+2*ns:3*n+nh+2*ns+2*nd].reshape(-1,2); z=3*n+nh+2*ns+2*nd; s.kb=(A[z:]*(1-k)+B[z:]*k).reshape(-1,4); return R,h,m,d
    def passed(s,door=-1): D=len(s.D)-1 if door<0 else door; return [(int(q[1]),float(q[2])) for q in s.ps if q[0]==D]
    def closed(s,door=-1): D=len(s.D)-1 if door<0 else door; return next((float(q[1]) for q in s.cl if q[0]==D),None)
