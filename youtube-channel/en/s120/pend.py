"""Ten pendulums that meet again: in T seconds number k makes N0+k full swings. Same start angle for all, so the exact (large) swing has the same shape for every length."""
import numpy as np,math
N0,NK,T,TH0=16,10,20.,math.radians(34)
def shape(n=4000):
    """one full swing from the left, exact pendulum, as a table over 0..1"""
    dt=1e-3; a,w=-TH0,0.; A=[a]
    f=lambda a:-math.sin(a)
    while True:      # RK4 until it is back at rest on the left
        k1=(w,f(a)); k2=(w+dt/2*k1[1],f(a+dt/2*k1[0])); k3=(w+dt/2*k2[1],f(a+dt/2*k2[0])); k4=(w+dt*k3[1],f(a+dt*k3[0])); a2=a+dt/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); w2=w+dt/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
        if w<0<=w2 and len(A)>10: break
        a,w=a2,w2; A.append(a)
    A.append(-TH0); return np.interp(np.linspace(0,1,n+1),np.linspace(0,1,len(A)),A),len(A)*dt
TAB,PER=shape()
def angle(k,t):
    """angle of pendulum k, t seconds after the start (negative: left)"""
    if t<=0 or t>=T: return -TH0
    u=(t*(N0+k)/T)%1.; return float(np.interp(u*(len(TAB)-1),np.arange(len(TAB)),TAB))
def length(k,L0): return L0*(N0/(N0+k))**2      # period goes with the square root of the length
if __name__=="__main__":
    print("exact period / small-swing period:",round(PER/2/math.pi,4),"formula:",round(1+TH0**2/16+11*TH0**4/3072,4))
    for t in(0,5,20/3,10,20): print(round(t,2),[round(math.degrees(angle(k,t-1e-9 if t==20 else t))) for k in range(NK)])
    print("real lengths in cm:",[round(100*9.81*(T/(N0+k)/PER)**2,1) for k in range(NK)])
