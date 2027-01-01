"""x15, DJ Bob's music: disco, made from sines and noise. 120 beats a minute, one bar = 2 seconds, the same beat on which the guests jump. Eight bars in A minor with an own melody; a slow dance in C at the end.
disco(seconds, L, hits, rise, roll, slow, key) with L = {layer: [(second, loudness)…]}; layers: kick clap hat bass strings chank lead arp; "open" 0…1: how far the filter is open (half closed while somebody talks)"""
import numpy as np,math
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; BAR=2.0; B=.5
CH8=[((9,0,4,7),9),((4,7,11,2),4),((5,9,0,4),5),((0,4,7,11),0),((2,5,9,0),2),((9,0,4,7),9),((11,2,5,9),11),((4,8,11,2),4)]
SLOW=[((0,4,7,11),0),((9,0,4,7),9),((5,9,0,4),5),((7,11,2,5),7)]
HOOK=[[(0,76,.4),(.5,79,.4),(1,81,.8),(2,79,.3),(2.5,76,.4),(3,74,.4),(3.5,76,.5)],[(.5,71,.4),(1,74,.4),(1.5,76,.8),(2.5,74,.4),(3,71,.7)],[(0,72,.4),(.5,76,.4),(1,77,.8),(2,76,.3),(2.5,72,.4),(3,69,.4),(3.5,72,.5)],[(.5,67,.4),(1,71,.4),(1.5,72,.4),(2,76,.8),(3,72,.7)],[(0,74,.4),(.5,77,.4),(1,81,.8),(2,77,.3),(2.5,74,.4),(3,72,.4),(3.5,74,.5)],[(.5,72,.4),(1,76,.4),(1.5,81,.8),(2.5,79,.4),(3,76,.7)],[(0,77,.4),(.5,74,.4),(1,71,.4),(1.5,74,.4),(2,77,.8),(3,81,.8)],[(0,80,.8),(1,83,.8),(2,80,.4),(2.5,76,.4),(3,71,.8)]]
def hz(m): return 440*2**((m-69)/12)
def near(pc,m): return m+((pc-m+6)%12)-6
def bp(x,a,b): return sosfilt(butter(2,(a/(SR/2),b/(SR/2)),"band",output="sos"),x)
def tt(d): return np.arange(int(d*SR))/SR
def kick_(): u=tt(.34); return (np.sin(math.tau*(49*u+95*.032*(1-np.exp(-u/.032))))*np.exp(-u/.13)*1.1+np.exp(-u/.0015)*.5).astype(np.float32)
def clap_(j=0): u=tt(.26); rg=np.random.default_rng(20+j); n=bp(rg.normal(size=len(u)),900,6500); e=sum(np.where(u>=a,np.exp(-(u-a)/.007),0) for a in(0,.011,.023))+np.where(u>=.032,np.exp(-(u-.032)/.062),0)*.9; return (n*e*.9).astype(np.float32)
def hat_(o=0,j=0): d=.28 if o else .07; u=tt(d); rg=np.random.default_rng(40+j); return (bp(rg.normal(size=len(u)),6500,15500)*np.exp(-u/(.085 if o else .016))*np.minimum(1,(d-u)/.02).clip(0)*.9).astype(np.float32)
def bass_(m,d=.20): u=tt(d+.05); f=hz(m); y=sum(np.sin(math.tau*f*k*u+k*.4)*a*np.exp(-u/(.5/k**.6)) for k,a in((1,1.),(2,.62),(3,.42),(4,.24),(5,.16),(6,.10),(7,.06))); y+=np.sin(math.tau*f*.5*u)*.18; return (np.tanh(y*1.25)*.72*np.minimum(1,u/.003)*np.where(u>d,np.exp(-(u-d)/.012),1)).astype(np.float32)
def string_(m,d):
    u=tt(d); f=hz(m); y=sum(sum(np.sin(math.tau*f*k*(1+c)*u+k*2.1+c*900)/k**1.35 for k in range(1,8) if f*k<9000) for c in(-.0032,.0,.0036)); return (y*np.sin(np.minimum(1,np.minimum(u/.10,(d-u)/.16).clip(0))*math.pi/2)**2*(1+.06*np.sin(math.tau*5.6*u))*.30).astype(np.float32)
def chank_(m,d=.075,j=0): u=tt(d+.03); f=hz(m); rg=np.random.default_rng(60+j); y=sum(np.sin(math.tau*f*k*u+k)*(1/k**.9)*np.exp(-u/(.10/k**.5)) for k in range(1,8) if f*k<8000)+bp(rg.normal(size=len(u)),1800,6000)*np.exp(-u/.008)*.9; return (y*np.minimum(1,u/.001)*np.where(u>d,np.exp(-(u-d)/.008),1)*.6).astype(np.float32)
def lead_(m,d): u=tt(d+.12); f=hz(m)*(1+.0035*np.sin(math.tau*5.4*u)*np.minimum(1,u/.25)); p=math.tau*np.cumsum(f)/SR; y=sum(np.sin(p*k+k*.5)*(1/k**1.05) for k in(1,2,3,5,7))+.5*np.sin(p*2.006); return (y*np.minimum(1,u/.012)*np.where(u>d,np.exp(-(u-d)/.04),1)*(.75+.25*np.exp(-u/.10))*.42).astype(np.float32)
def arp_(m,d=.16): u=tt(d); f=hz(m); return ((np.sin(math.tau*f*u)+.45*np.sin(math.tau*2.005*f*u)*np.exp(-u/.05)+.16*np.sin(math.tau*3*f*u))*np.exp(-u/.07)*np.minimum(1,u/.002)*.7).astype(np.float32)
def epiano_(m,d=1.6): u=tt(d); f=hz(m); y=np.sin(math.tau*f*u+1.1*np.exp(-u/.35)*np.sin(math.tau*f*u))*np.exp(-u/.95)+.16*np.sin(math.tau*6.98*f*u)*np.exp(-u/.05); return (y*(1+.10*np.sin(math.tau*4.6*u))*np.minimum(1,u/.004)*np.minimum(1,(d-u)/.15).clip(0)*.6).astype(np.float32)
def crash_(): u=tt(2.4); rg=np.random.default_rng(5); y=sum(np.sin(math.tau*f*u+rg.uniform(0,6))*np.exp(-u/t) for f,t in zip(rg.uniform(2600,12500,30),rg.uniform(.3,1.1,30)))/16+bp(rg.normal(size=len(u)),4200,14000)*np.exp(-u/.42)*.9; return (y*np.minimum(1,(2.4-u)/.3)).astype(np.float32)
def snare_(j=0): u=tt(.14); rg=np.random.default_rng(80+j); return (bp(rg.normal(size=len(u)),1300,8500)*np.exp(-u/.04)*1.2+np.sin(math.tau*190*u)*np.exp(-u/.03)*.5).astype(np.float32)
def chord(t,slow=lambda t:False,key=lambda t:0):
    b=int((t+1e-6)/BAR); C,r=SLOW[b%4] if slow(t) else CH8[b%8]; k=key(t); return tuple((c+k)%12 for c in C),(r+k)%12
def note(t,m,slow=lambda t:False,key=lambda t:0): C,_=chord(t,slow,key); return hz(min((near(c,m) for c in C),key=lambda z:abs(z-m)))
def disco(total,L,hits=(),rise=(),roll=(),slow=lambda t:False,key=lambda t:0):
    n=int(total*SR)+4*SR; dry=np.zeros((n,2),np.float32); pump=np.zeros((n,2),np.float32); memo={}; rg=np.random.default_rng(15); lv=lambda k,t: float(np.interp(t,[a for a,_ in L.get(k,[(0,0)])],[g for _,g in L.get(k,[(0,0)])]))
    def add(x,t,y,g,pan=0.):
        i=int(t*SR); m=min(len(y),n-i)
        if m>0 and g>1e-3 and i>=0: x[i:i+m,0]+=y[:m]*g*math.sqrt((1-pan)/2)*1.414; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+pan)/2)*1.414
    def get(f,*a):
        if (f,a) not in memo: memo[f,a]=f(*a)
        return memo[f,a]
    for b in range(int(total/BAR)+1):
        t0=b*BAR; sl=slow(t0+.05); C,r=chord(t0+.01,slow,key); k=key(t0+.01); last=b%4==3
        if sl:      # the slow dance
            g=lv("slow",t0+.3); V=[near(C[0],52),near(C[2],57),near(C[1],64),near(C[3],67),near(C[2],69),near(C[1],64)]
            if g>0: [add(pump,t0+j*BAR/6,get(epiano_,int(m),1.5),g*(.34 if j in(0,3) else .24),(-.3,.3,-.15,.25,.4,-.25)[j]) for j,m in enumerate(V)]; add(dry,t0,get(bass_,int(near(r,38)),.8),g*.42); [add(pump,t0,get(string_,int(near(c,62)),BAR+.25),g*.13,p) for c,p in zip(C,(-.5,.5,-.2,.2))]; add(dry,t0+BAR/2,get(snare_,1),g*.07); [add(pump,t0+q*BAR/6,get(epiano_,int(m),1.3),g*.20,.1) for q,m in((0,79),(3,76),(4,79),(5,81))] if b%2==0 else [add(pump,t0+q*BAR/6,get(epiano_,int(m),1.3),g*.20,.1) for q,m in((0,84),(3,83),(4,81),(5,79))]
            continue
        for q in range(4):
            t=t0+q*B; g=lv("kick",t); add(dry,t,get(kick_),g*.62); g=lv("clap",t); q%2 and add(dry,t,get(clap_,q//2),g*.36,.05); g=lv("hat",t); add(dry,t+.25,get(hat_,1,q),g*.24,.25); [add(dry,t+x,get(hat_,0,j+q),g*a,.3-.5*(j%2)) for j,(x,a) in enumerate(((0,.13),(.125,.07),(.375,.10)))]
        if last: g=lv("clap",t0+1.8); [add(dry,t0+x,get(snare_,j),g*a) for j,(x,a) in enumerate(((1.625,.18),(1.75,.20),(1.875,.28)))]
        lo=near(r,40); lo=lo-12 if lo>45 else lo; lo=lo+12 if lo<33 else lo; nx=chord(t0+BAR+.01,slow,key)[1]; P=[(0,lo),(.5,lo+12),(1,lo),(1.5,lo+12),(2,near(C[2],lo+5)),(2.5,near(C[2],lo+5)+12 if b%2 else lo+12),(3,lo),(3.5,near((nx-1)%12,lo+3) if b%2 else lo+12)]
        for q,m in P: g=lv("bass",t0+q*B); g>0 and add(dry,t0+q*B,get(bass_,int(m),.17),g*(.50 if q==int(q) else .36))
        g=lv("strings",t0+.3)
        if g>0: V=[near(C[0],64),near(C[1],67),near(C[2],71),near(C[3],74)]; [add(pump,t0,get(string_,int(m),BAR+.12),g*.17,p) for m,p in zip(V,(-.55,.55,-.2,.25))]; b%2==1 and [add(pump,t0+1.5+x,get(string_,int(near(C[i],83)),.24),g*.15,.2) for x,i in((0,0),(.25,1))]
        for j,ch in enumerate("x..x.xx.x.x..xx." if b%2==0 else "x.xx..x.x..x.xx."):
            g=lv("chank",t0+j*.125)
            if g>0 and ch=="x": [add(dry,t0+j*.125,get(chank_,int(near(c,66)),.06 if j%4 else .09,i),g*.13*(1. if j%4 else 1.25),-.4) for i,c in enumerate(C[1:])]
            g=lv("arp",t0+j*.125); g>0 and add(pump,t0+j*.125,get(arp_,int(near(C[(j*3)%4],76+(j%3)*5))),g*.20,.5*math.sin(j*1.9))
        for q,m,d in HOOK[b%8]: g=lv("lead",t0+q*B); g>0 and add(pump,t0+q*B,get(lead_,int(m+k),d*B*.92),g*.21,.06)
    # the strings duck with every kick, like on a real dance floor
    t=np.arange(n)/SR; u=(t%B)/B; kk=np.interp(t,[a for a,_ in L.get("kick",[(0,0)])],[g for _,g in L.get("kick",[(0,0)])]); x=dry+pump*(1-.48*kk*np.exp(-u/.30))[:,None].astype(np.float32)
    lo=sosfilt(butter(2,780/(SR/2),output="sos"),x,axis=0); op=np.interp(t,[a for a,_ in L.get("open",[(0,1)])],[g for _,g in L.get("open",[(0,1)])]).astype(np.float32)[:,None]; x=(x*op+lo.astype(np.float32)*(1-op)*1.15).astype(np.float32)
    for a,z,g in rise: m=int((z-a)*SR); u=np.arange(m)/m; i=int(a*SR); f=np.convolve(rg.normal(size=m),np.ones(10)/10,"same")*u**2.2*g; s_=np.sin(math.tau*np.cumsum(220*2**(u*2.2))/SR)*u**2*g*.18; x[i:i+m]+=(f+s_)[:,None].astype(np.float32)
    for a,z,g in roll:
        t=a; j=0
        while t<z: u=(t-a)/(z-a); add(x,t,get(snare_,j%4),g*(.10+.50*u**1.6)*(1 if j%2 else .85),.12*(-1)**j); t+=.0625 if z-t>1. else .0417; j+=1
    for a,g in hits:
        C,r=chord(a+.02,slow,key); add(x,a,get(kick_),g*1.0); add(x,a,get(crash_),g*.30,.2); add(x,a,get(bass_,int(near(r,38)),.5),g*.6); [add(x,a+.002*j,get(string_,int(near(c,m)),.55),g*.20,p) for j,(c,m,p) in enumerate(((C[0],64,-.4),(C[1],67,.1),(C[2],71,.4),(C[3],76,-.1)))]
    u=tt(1.1); ir=np.random.default_rng(2).normal(size=(len(u),2))*np.exp(-u/.20)[:,None]; ir=sosfilt(butter(2,(300/(SR/2),6500/(SR/2)),"band",output="sos"),ir,axis=0); ir[:int(.015*SR)]=0; ir/=np.sqrt((ir**2).sum(0)); w=np.stack([fftconvolve(x[:,j],ir[:,j])[:n] for j in(0,1)],1); x=x+.16*w.astype(np.float32); x=x[:int(total*SR)]; f=int(1.0*SR); x[-f:]*=np.linspace(1,0,f)[:,None].astype(np.float32); return x
if __name__=="__main__":
    import sys,wave,time; z=time.time(); ON=lambda a,b=1e9,g=1.: [(0,0),(max(0,a-.01),0),(a,g),(b,g),(b+.01,0)]
    L=dict(kick=ON(0),bass=ON(2),hat=ON(4),clap=ON(4),strings=ON(8),chank=ON(8),lead=ON(16,32),arp=ON(32,40),open=[(0,1),(40,1),(40.5,.1),(46,.1),(48,1)]); y=disco(64.,L,[(16.,1.)],[(14,16,.3)],[(46.,48.,.8)],lambda t: t>=56); print(round(time.time()-z,1),"s",np.sqrt((y**2).mean()),np.abs(y).max()); y=y/np.abs(y).max()*.9; w=wave.open(sys.argv[1],"wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype("<i2").tobytes()); w.close()
