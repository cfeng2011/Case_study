"""Throw a ball horizontally from the height of the Space Station (400 km), no air: where does it go?
path(mph) gives time in s, angle around the Earth in radians and distance from the center in Earth radii, until it lands, is back, or is far away"""
import math
MU=398600.4; RE=6371.; H0=400.; MPH=1.609344/3600
def path(mph,far=5.,dt=1.):
    x,y=0.,RE+H0; vx,vy=mph*MPH,0.; T=[0.]; A=[0.]; R=[y/RE]; t=0.; turn=0.; old=0.
    def acc(x,y): r=math.hypot(x,y); k=-MU/r**3; return k*x,k*y
    while True:
        k1=(vx,vy,*acc(x,y)); k2=(vx+dt/2*k1[2],vy+dt/2*k1[3],*acc(x+dt/2*k1[0],y+dt/2*k1[1])); k3=(vx+dt/2*k2[2],vy+dt/2*k2[3],*acc(x+dt/2*k2[0],y+dt/2*k2[1])); k4=(vx+dt*k3[2],vy+dt*k3[3],*acc(x+dt*k3[0],y+dt*k3[1]))
        x,y,vx,vy=[q+dt/6*(a+2*b+2*c+d) for q,a,b,c,d in zip((x,y,vx,vy),k1,k2,k3,k4)]; t+=dt; r=math.hypot(x,y); a=math.atan2(x,y); turn+=(a-old+math.pi)%(2*math.pi)-math.pi; old=a; T.append(t); A.append(turn); R.append(r/RE)
        if r<=RE: return "lands",T,A,R
        if turn>=2*math.pi: return "back",T,A,R
        if r>far*RE: return "gone",T,A,R
if __name__=="__main__":
    print("circle at 400 km: %.0f mph, never back: %.0f mph"%(math.sqrt(MU/(RE+H0))/MPH,math.sqrt(2*MU/(RE+H0))/MPH))
    for v in(6000,12000,15000,16000,16500,16800,16900,17000,17150,17500,25000): w,T,A,R=path(v); print(f"{v:6} mph = {v*1.609344:7,.0f} km/h: {w:5} after {T[-1]/60:6.1f} min, {A[-1]*RE:8,.0f} km along the ground ({math.degrees(A[-1]):.0f} deg), lowest {(min(R)-1)*RE:5.0f} km")
