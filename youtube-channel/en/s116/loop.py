"""A ramp and a loop without friction. The rider is a point (the center of the ball): it slides along the way, leaves it when the track would have to pull (N < 0), flies, hits the loop, and comes to rest."""
import math,numpy as np
R,r=1.62,.36; RHO=R-r; G=8.2; AL=math.radians(54); XC=.95; FLAT=.30; RB=1.15; EXIT=2.75; TOPH=3.95; D=.56; ZF=.30      # loop (surface) and rider; pull; ramp angle; middle of the loop; level piece; rounding at the foot; exit; height of the ramp; sideways shift; height of the level track
class Path:
    """way of the center: x, z (0 = level part), y, direction psi, curvature, against the length q"""
    def __init__(s):
        h=.002; s.h=h; P=[]; x,z=0.,0.; n1=int(FLAT/h); arc=RB*AL; L=(TOPH-RB*(1-math.cos(AL)))/math.sin(AL); S_=[(L,-AL,0.),(arc,-AL,1/RB),(FLAT,0.,0.),(2*math.pi*RHO,0.,1/RHO),(EXIT,2*math.pi,0.)]
        for l,a0,k in S_:
            m=int(round(l/h)); hh=l/m
            for i in range(m): a=a0+k*hh*(i+.5); P.append((x,z,a0+k*hh*i,k,hh)); x+=math.cos(a)*hh; z+=math.sin(a)*hh
        P.append((x,z,2*math.pi,0.,0.)); A=np.array(P); s.q=np.concatenate([[0],np.cumsum(A[:-1,4])]); s.x,s.z,s.a,s.k=A[:,0],A[:,1],A[:,2],A[:,3]; s.ql=(L+arc+FLAT,L+arc+FLAT+2*math.pi*RHO); i=int(np.searchsorted(s.q,s.ql[0])); s.x+=XC-s.x[i]; s.z-=s.z[i]; s.qe=float(s.q[-1]); u=np.clip((s.q-s.ql[0])/(s.ql[1]-s.ql[0]),0,1); s.y=D-2*D*u
    def at(s,q): return tuple(float(np.interp(q,s.q,v)) for v in(s.x,s.y,s.z,s.a,s.k))
    def start(s,pct): h=pct/100*2*RHO; return float(np.interp(-h,-s.z[:int(np.searchsorted(s.q,s.ql[0]))],s.q[:int(np.searchsorted(s.q,s.ql[0]))]))
PATH=Path()
def run(pct,T=6.,fps=600):
    """positions against time: (x, y, z, turn, state, speed); state 0 on the track, 1 in the air, 2 after the fall"""
    p=PATH; h=1/fps; q=p.start(pct); v=0.; st=0; O=[]; sp=0.; hit=[]; off=None; cyc=None; done=None
    X=Z=VX=VZ=0.; tu=p.at(q)[3]; y=p.at(q)[1]; crash=False; loopin=p.ql[0]
    for i in range(int(T*fps)):
        t=i*h
        if st!=1:
            x,y_,z,a,k=p.at(q); g=-G*math.sin(a); v+=g*h
            if crash: v-=math.copysign(min(abs(v),(1.9+.9*abs(v))*h),v)
            q+=v*h
            if q>=p.qe-r: q=p.qe-r; v=-.25*v; (hit.append((t,.5)) if abs(v)>.15 else None)
            x,y_,z,a,k=p.at(q); N=v*v*k+G*math.cos(a); y+= (y_-y)*min(1,h*9) if crash else y_-y; tu+=((a-tu+math.pi)%(2*math.pi)-math.pi)*min(1,h*(7 if crash else 1e9))
            if N<0 and p.ql[0]<q<p.ql[1] and not crash: st=1; X,Z=x,z; VX,VZ=v*math.cos(a),v*math.sin(a); sp=v*k; off=(t,a)
            if done is None and q>=p.ql[1]: done=t
            O.append((x,y,z,tu,2 if crash else 0,v))
        else:
            VZ-=G*h; X+=VX*h; Z+=VZ*h; tu+=sp*.75*h; dx,dz=X-XC,Z-RHO; d=math.hypot(dx,dz)
            if d>RHO:      # hits the loop from inside
                nx,nz=dx/d,dz/d; vn=VX*nx+VZ*nz; tx,tz=-nz,nx; vt=VX*tx+VZ*tz; X,Z=XC+nx*RHO,RHO+nz*RHO
                if vn>0:
                    hit.append((t,vn)); vn2=-.40*vn; vt*=.72; crash=True; VX,VZ=vn2*nx+vt*tx,vn2*nz+vt*tz; sp*=.3
                    if abs(vn2)<.75: ph=math.atan2(nz,nx)+math.pi/2; ph=ph if ph>=0 else ph+2*math.pi; ph=ph if off[1]>0 and ph>.0 else ph; st=2; q=p.ql[0]+ph*RHO if ph<math.pi*.5 else p.ql[0]+ph*RHO; v=vt
            ph=(math.atan2(Z-RHO,X-XC)+math.pi/2)%(2*math.pi); yl=p.at(p.ql[0]+ph*RHO)[1]; y+=(yl-y)*h*(1.5 if not crash else 4); O.append((X,y,Z,tu,1,math.hypot(VX,VZ)))
    return dict(P=np.array(O),fps=fps,hit=hit,off=off,done=done,pct=pct)
def top_time(R_):
    """when the rider is upside down at the very top"""
    P=R_["P"]; return float(np.argmax(P[:,3]>=math.pi))/R_["fps"]
def replay(R_,f0,f1,f2,f3):
    """slow second showing: film times and the run times that belong to them (start on the ramp, before the top, after the top, out of the loop)"""
    t=top_time(R_); return [(f0,.55),(f1,t-.16),(f2,t+.16),(f3,R_["done"]+.25),(f3+1.2,R_["done"]+1.5)]
def at(R_,t):
    P=R_["P"]; i=max(0.,min(len(P)-1.001,t*R_["fps"])); k=int(i); u=i-k; A=P[k]*(1-u)+P[k+1]*u; A[4]=P[k][4]; return A
if __name__=="__main__":
    print("heights of the center: loop top",round(2*RHO,2),"ramp top",round(PATH.z[0],2),"ramp from x",round(PATH.x[0],2),"to exit",round(PATH.x[-1],2))
    for c in(50,80,100,115,120,125.3,130):
        R_=run(c); off=R_["off"]; P=R_["P"]; print(f"{c}%: start x {P[0][0]:.2f} z {P[0][2]:.2f} |","leaves at %.2f s, angle %.0f"%(off[0],math.degrees(off[1])) if off else "stays on","| hits",[(round(a,2),round(b,1)) for a,b in R_["hit"][:5]],"| around at",R_["done"] and round(R_["done"],2),"| end x %.2f z %.2f v %.2f"%(P[int(3.2*600)][0],P[int(3.2*600)][2],P[int(3.2*600)][5]),"| lowest speed in the loop",round(min((v for x,y,z,a,s_,v in P[::4] if z>1.9*RHO),default=0),2))
