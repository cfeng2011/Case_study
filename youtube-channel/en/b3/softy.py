"""Friends made of jelly: the skin comes from soft.py, eyes, mouth and hat sit on it."""
from party import *
import soft as SO
def _bary(d):
    """triangle and weights of the point of the ball in the direction d"""
    d=np.asarray(d,float); d=d/np.linalg.norm(d); A,B,C=(SO.VS[SO.FS[:,i]] for i in range(3)); M=np.stack([A,B,C],2); w=np.linalg.solve(M,np.repeat(d[None,:,None],len(M),0))[:,:,0]; i=int(np.argmax(w.min(1))); u=np.clip(w[i],0,1); return SO.FS[i],u/u.sum()
class Softy:
    def __init__(s,name,r):
        s.n,s.r=name,r; k=s.k=r/1.18; s.o=mesh("soft",SO.VS*r,[tuple(int(i) for i in f) for f in SO.FS],mat("skin"+name,SKIN[name],.34,spec=.4,coat=.35,emit=.06)); m=s.o.modifiers.new("s","SUBSURF"); m.levels=m.render_levels=1
        s.eb=[_bary((d,-1.02,.18)) for d in(-.42,.42)]; s.e=[(ball("eye",(0,0,0),.29*k,mat("eyew","#FFFFFF",.25,coat=.5)),ball("pup",(0,0,0),.165*k,mat("pupil","#0B1020",.2,coat=.6))) for _ in(0,1)]; s.mb={}; s.m=mesh("mouth",*tube([(i*.01,0,0) for i in range(15)],.05*k,8),mat("mouth","#5A1626",.4))
        br=ring("brim",1.1,.17,mat("wool","#FFFFFF",1.,sheen=.4)); br.location.z=.46; c=mat("cap"+CAPS[name],CAPS[name],.9,sheen=.3); s.hat=group("capg",[lathe("cone",[(1.12,.42),(1.05,.66),(.86,1.0),(.62,1.35),(.38,1.72),(.16,2.1),(.02,2.28)],c),br,ball("pom",(0,0,2.36),.27,mat("wool"))]); s.hat.scale=(k,k,k); s.tb=_bary((0,.42,.91)); s.h0=None
    def mouth(s,mood):
        q=round(mood*10)/10
        if q not in s.mb: s.mb[q]=[_bary((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e))) for a,e in((u*.34,-.36-.15*q*(1-u*u)+.05*q) for u in np.linspace(-1,1,15))]
        return s.mb[q]
    def parts(s): return [s.o,s.m]+[o for p in s.e for o in p]+list(s.hat.children)
    def pose(s,X,look=(0,-.3),mood=1.,closed=0.,on=True,plate=None,hat=True):
        """X: points of the skin; plate: (height of the top, free turn) where the hat gets caught"""
        [show(o,on) for o in s.parts()]
        if not on: return
        move(s.o,X); a,b,c=(X[SO.FS[:,i]] for i in range(3)); fn=np.cross(b-a,c-a); N=np.zeros_like(X); [np.add.at(N,SO.FS[:,i],fn) for i in range(3)]; N/=np.linalg.norm(N,axis=1)[:,None]+1e-12; at=lambda q: ((q[1][:,None]*X[q[0]]).sum(0),(lambda n:n/np.linalg.norm(n))((q[1][:,None]*N[q[0]]).sum(0))); k=s.k
        for (ew,pu),q in zip(s.e,s.eb):
            p,n=at(q); f=p-n*.085*k; u=np.array([0,0,1.])-n*n[2]; u/=np.linalg.norm(u)+1e-9; r_=np.cross(u,n); r_=r_ if r_[0]>0 else -r_; ew.location=f; pu.location=f+n*.17*k+r_*look[0]*.09*k+u*(look[1]*.05+.02)*k; [setattr(o,"scale",(1,1,max(.06,1-closed))) for o in(ew,pu)]
        move(s.m,tube([p+n*.01 for p,n in(at(q) for q in s.mouth(mood))],.05*k,8)[0])
        p,n=at(s.tb); rest=Vector((0,.42,.91)).normalized(); R=rest.rotation_difference(Vector(n)).to_matrix()@Matrix.Rotation(-.50,3,"X"); o=Vector(p)-Vector(n)*s.r*.985; M=R
        if plate is not None:
            zmin=plate+.17*k-.46*k      # lowest place of the hat's origin: the brim lies on the plate
            if o.z<zmin+.25*k: w=min(1,max(0,(zmin+.25*k-o.z)/(.5*k))); w=w*w*(3-2*w); q=R.to_quaternion().slerp(Matrix.Identity(3).to_quaternion(),w); M=q.to_matrix(); o=Vector((o.x*(1-w),o.y*(1-w),max(o.z,zmin)))
        s.hat.location=o; s.hat.rotation_euler=M.to_euler(); [show(q,on and hat) for q in s.hat.children]
