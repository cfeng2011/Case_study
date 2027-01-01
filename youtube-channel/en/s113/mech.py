"""The machine: three gears, a crossed belt, a drum with a rope. Angles counterclockwise as seen from the front (x right, z up)."""
import math,numpy as np
M=.20; N=(10,12,10); RP=[M*n/2 for n in N]; ZG=6.05; C=[np.array([-(RP[0]+RP[1]),ZG]),np.array([0.,ZG]),np.array([RP[1]+RP[2],ZG])]; RB=.52; CD=np.array([.62,4.02]); RD=.47      # tooth size, teeth, radii, centers; belt wheels; drum
def phases(th):
    """th: how far the red wheel has been turned clockwise. Angles of the three gears and of the drum"""
    a=[-th]
    for i in(0,1): al=math.atan2(*(C[i+1]-C[i])[::-1]); a.append(al+math.pi+(math.pi-N[i]*(a[i]-al))/N[i+1])      # a tooth meets a gap
    return a,-(a[2]-_a0)      # the crossed belt turns the drum the other way
_a0=0.; _a0=phases(0.)[0][2]
def gear_outline(n,m,k=5):
    """teeth with slightly curved flanks"""
    r=m*n/2; P=[]
    for i in range(n):
        for u,d in((-.27,-1.15),(-.235,-.35),(-.20,.25),(-.115,.95),(.115,.95),(.20,.25),(.235,-.35),(.27,-1.15)): a=(i+u)/n*math.tau; P.append(((r+d*m*.92)*math.cos(a),(r+d*m*.92)*math.sin(a)))
    return P
def belt(k=40):
    """closed line of the crossed belt: points, arc length, and where it crosses"""
    c1,c2=C[2],CD; d=c2-c1; D=np.linalg.norm(d); g=math.atan2(d[1],d[0]); de=math.acos(2*RB/D); arc=lambda c,a0,a1:[c+RB*np.array([math.cos(a),math.sin(a)]) for a in np.linspace(a0,a1,k)]; A=arc(c1,g+de,g+math.tau-de); B=arc(c2,g+math.pi-de,g+math.pi+de-math.tau)
    line=lambda p,q:[p+(q-p)*u for u in np.linspace(0,1,k+2)[1:-1]]; P=np.array(A+line(A[-1],B[0])+B+line(B[-1],A[0])); X=c1+d*.5; y=np.zeros(len(P)); i0=len(A); y[i0:i0+k]=-.07*np.exp(-((np.linalg.norm(P[i0:i0+k]-X,axis=1)/.30)**2)); j0=len(A)+k+len(B); y[j0:]=.07*np.exp(-((np.linalg.norm(P[j0:]-X,axis=1)/.30)**2)); return P,y,X
if __name__=="__main__":
    for th in(0,1.): a,d=phases(th); print("red %.1f: gears"%-th,[round(q,2) for q in a],"drum",round(d,2),"| the rope hangs on the left: it gets",round(d*RD,2),"longer")
    P,y,X=belt(); print("belt length",round(float(np.linalg.norm(np.roll(P,-1,0)-P,axis=1).sum()),2),"longest step",round(float(np.linalg.norm(np.roll(P,-1,0)-P,axis=1).max()),3))
