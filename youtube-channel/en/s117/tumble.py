"""Regular shapes on a board that tilts slowly and is too sticky for sliding. Each one turns about its front corner; when the next side hits the board it loses speed (angular momentum about the new corner is kept)."""
import math,numpy as np
G=9.0; L=6.2; N=(0,12,8,6,4,3); AREA=.90      # pull; length of the board; sides (0 = round); same area = same weight
def radius(n): return math.sqrt(AREA/math.pi) if n==0 else math.sqrt(2*AREA/(n*math.sin(2*math.pi/n)))
def side(n): return 2*radius(n)*math.sin(math.pi/n)
class Tilt:
    """angle of the board against time, through knots (time, degrees), without jerks"""
    def __init__(s,K):
        h=1/600; t=np.arange(0,K[-1][0]+8,h); a=np.interp(t,[k[0] for k in K],[k[1] for k in K]); n=int(.5/h)|1; a=np.convolve(np.pad(a,n//2,mode="edge"),np.ones(n)/n,"valid"); s.t,s.a=t,np.radians(a)
    def __call__(s,t): return float(np.interp(t,s.t,s.a))
    def when(s,deg): return float(np.interp(math.radians(deg),s.a,s.t))
class Tumble:
    """place of the middle along the board (0 = low end), its height above the board, angle turned, against time"""
    def __init__(s,n,tilt,T=40.,start=5.35):
        h=1/1200; s.h=h; R=radius(n); m=int(T/h); A=np.interp(np.arange(m)*h,tilt.t,tilt.a); O=np.zeros((m,3)); s.hit=[]; s.n,s.R=n,R; s.go=None; s.end=None
        if n==0:
            x,v=-start,0.
            for i in range(m):
                if x<-R: v+=2/3*G*math.sin(A[i])*h; x+=v*h; s.go=s.go or (i*h if v>.05 else None)
                if x>=-R and s.end is None: x=-R; s.end=i*h; s.hit.append((i*h,v)); s.vend=v
                if s.end: u=i*h-s.end; x=-R-.10*s.vend/3*abs(math.sin(9*u))*math.exp(-4*u)
                O[i]=(x,R,(x+start)/R)
        else:
            a=side(n); k=int((start-a/2)/a); p=-k*a; hb=math.pi/n; I=.5*(1-2/3*math.sin(hb)**2); loss=max(0.,(I+math.cos(2*hb))/(I+1)); b,w=-hb,0.; turned=0; s.a=a
            for i in range(m):
                if s.end is None:
                    acc=G/R*math.sin(b+A[i])/(1+I)
                    if b>-hb or acc>0:
                        s.go=s.go or i*h; w+=acc*h; b+=w*h
                        if b>=hb: s.hit.append((i*h,w*R)); turned+=1; p+=a; w*=loss; b=-hb; s.end=i*h if p>=-1e-6 else None; b=-hb
                        if b<-hb: b,w=-hb,0.
                O[i]=(p+R*math.sin(b),R*math.cos(b),b+hb+turned*2*hb)
        s.O=O
    def __call__(s,t): i=max(0.,min(len(s.O)-1.001,t/s.h)); k=int(i); u=i-k; return s.O[k]*(1-u)+s.O[k+1]*u
def plan(q):
    """q: function that gives the times of the words"""
    c=q("c0",13.); return Tilt([(0,0),(1.1,0),(3.4,17),(c-6.6,31),(c-.25,60),(c+1.6,66),(c+30,66)])
def clock(q,go):
    """film time to run time: as it is, then back to the moment before the triangle goes over (at the run time go), and slowly through it"""
    a=q("mid_",20.6); b=q("over",22.5)+.15; K=[(0,0),(a-.75,a-.75),(a-.10,go-1.05),(b,go+.10),(b+.9,go+.75),(b+30,go+29.85)]; return lambda t: float(np.interp(t,[k[0] for k in K],[k[1] for k in K]))
if __name__=="__main__":
    T=plan(lambda k,d=0.:d)
    for n in N: u=Tumble(n,T); print(f"{n or 'round'} sides: R {u.R:.2f}, starts at {u.go:.2f} s, {math.degrees(T(u.go)):.1f} degrees (180/n = {180/n if n else 0:.1f}), down at {u.end:.2f} s, hits {len(u.hit)}, first speeds {[round(v,2) for _,v in u.hit[:4]]}, last {[round(v,2) for _,v in u.hit[-2:]]}")
