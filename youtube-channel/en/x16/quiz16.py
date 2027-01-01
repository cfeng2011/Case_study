"""x16, the studio band of Bob's quiz show, made from sines and noise: 120 beats a minute, one bar = 2 seconds; the coin always lands on a beat. An own tune of eight bars in F with brass, organ and xylophone; a dark vamp in D minor when it gets serious; pizzicato while the viewer thinks.
band(seconds, L, hits, rise, roll, mode, key) with L = {layer: [(second, loudness)…]}; layers: drums hat bass organ brass xylo think pulse; "open" 0…1: the filter (half closed while somebody talks)"""
import sys,os; _h=os.path.dirname(os.path.abspath(__file__)); sys.path+=[_h+"/../x14",_h+"/../x15"]
import numpy as np,math
from scipy.signal import butter,sosfilt,fftconvolve
from disco15 import string_,crash_,snare_,kick_,hat_,bp,hz,near,tt
from swing14 import horn_,bass_ as ubass_
SR=48000; BAR=2.0; B=.5
SHOW=[((5,9,0,2),5),((2,5,9,0),2),((7,10,2,5),7),((0,4,7,10),0),((5,9,0,2),5),((2,6,9,0),2),((7,10,2,5),7),((0,4,10,2),0)]
TENSE=[((2,5,9,4),2),((10,2,5,9),10),((7,10,2,4),7),((9,1,4,7),9)]
TUNE=[[(0,77,.4),(.5,81,.4),(1,84,.4),(1.5,81,.4),(2,86,.8),(3,84,.8)],[(0,81,.4),(.5,77,.4),(1,74,.8),(2,77,.4),(2.5,81,.4),(3,74,.8)],[(0,82,.4),(.5,79,.4),(1,74,.4),(1.5,79,.4),(2,82,.8),(3,86,.8)],[(0,84,.8),(1,79,.4),(1.5,76,.4),(2,82,.4),(2.5,79,.4),(3,76,.8)],[(0,77,.4),(.5,81,.4),(1,84,.4),(1.5,81,.4),(2,89,.8),(3,86,.8)],[(0,84,.4),(.5,81,.4),(1,78,.8),(2,84,.4),(2.5,81,.4),(3,78,.8)],[(0,82,.4),(.5,86,.4),(1,82,.4),(1.5,79,.4),(2,82,.8),(3,86,.8)],[(0,88,.4),(.5,84,.4),(1,82,.4),(1.5,79,.4),(2,76,.4),(2.5,79,.4),(3,84,.8)]]
STAB=[[(.5,.16,0),(1.5,.16,0),(2.5,.34,0)],[(0,.5,1),(3.5,.16,0)],[(.5,.16,0),(1.5,.16,0),(3,.16,0),(3.5,.16,0)],[(0,.26,0),(1.5,.5,1)]]
PIZ=[[(0,62),(.75,69),(1.5,65),(2,62),(2.75,70),(3.5,69)],[(0,58),(.75,65),(1.5,62),(2.25,70),(3,69),(3.5,65)],[(0,55),(.75,62),(1.5,58),(2,67),(2.75,70),(3.5,64)],[(0,57),(.75,64),(1.5,61),(2,67),(2.5,64),(3,69),(3.5,73)]]
def organ_(m,d=.16): u=tt(d+.04); f=hz(m); y=sum(np.sin(math.tau*f*k*u+k)*a for k,a in((.5,.5),(1,1.),(1.5,.55),(2,.6),(3,.25),(4,.3),(6,.12),(8,.12)) if f*k<9000); return (y*(1+.12*np.sin(math.tau*6.7*u))*np.minimum(1,u/.004)*np.where(u>d,np.exp(-(u-d)/.010),1)*.26).astype(np.float32)
def xylo_(m,d=.5): u=tt(d); f=hz(m); return ((np.sin(math.tau*f*u)*np.exp(-u/.13)+.55*np.sin(math.tau*3.01*f*u)*np.exp(-u/.045)+.22*np.sin(math.tau*6.1*f*u)*np.exp(-u/.016)+bp(np.random.default_rng(int(m)).normal(size=len(u)),1800,6500)*np.exp(-u/.003)*.35)*np.minimum(1,u/.001)*.8).astype(np.float32)
def pizz_(m,d=.35): u=tt(d); f=hz(m); y=sum(np.sin(math.tau*f*k*(1+.0002*k*k)*u+k*.9)*(1/k**1.1)*np.exp(-u/(.17/k**.7)) for k in range(1,9) if f*k<8000)+bp(np.random.default_rng(3).normal(size=len(u)),700,2600)*np.exp(-u/.005)*.4; return (y*np.minimum(1,u/.0015)*.62).astype(np.float32)
def fbass_(m,d=.20): u=tt(d+.05); f=hz(m); y=sum(np.sin(math.tau*f*k*u+k*.4)*a*np.exp(-u/(.42/k**.7)) for k,a in((1,1.),(2,.72),(3,.50),(4,.30),(5,.18),(6,.11))); return (np.tanh(y*1.3)*.70*np.minimum(1,u/.003)*np.where(u>d,np.exp(-(u-d)/.012),1)).astype(np.float32)
def timp_(m=38,d=1.1): u=tt(d); f=hz(m)*(1+.05*np.exp(-u/.03)); p=math.tau*np.cumsum(f)/SR; return ((np.sin(p)+.5*np.sin(1.5*p)*np.exp(-u/.25)+.28*np.sin(1.98*p)*np.exp(-u/.18))*np.exp(-u/.38)+bp(np.random.default_rng(4).normal(size=len(u)),90,700)*np.exp(-u/.03)*1.2).astype(np.float32)
def chord(t,mode=lambda t:"show",key=lambda t:0):
    b=int((t+1e-6)/BAR); C,r=TENSE[b%4] if mode(t)=="tense" else SHOW[b%8]; k=key(t); return tuple((c+k)%12 for c in C),(r+k)%12
def note(t,m,mode=lambda t:"show",key=lambda t:0): C,_=chord(t,mode,key); return hz(min((near(c,m) for c in C),key=lambda z:abs(z-m)))
def band(total,L,hits=(),rise=(),roll=(),mode=lambda t:"show",key=lambda t:0,fan=()):
    """fan: [(second, loudness)]: a fanfare of two bars"""
    n=int(total*SR)+4*SR; x=np.zeros((n,2),np.float32); memo={}; rg=np.random.default_rng(16); lv=lambda k,t: float(np.interp(t,[a for a,_ in L.get(k,[(0,0)])],[g for _,g in L.get(k,[(0,0)])]))
    def add(t,y,g,pan=0.):
        i=int(t*SR); m=min(len(y),n-i)
        if m>0 and g>1e-3 and i>=0: x[i:i+m,0]+=y[:m]*g*math.sqrt((1-pan)/2)*1.414; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+pan)/2)*1.414
    def get(f,*a):
        if (f,a) not in memo: memo[f,a]=f(*a)
        return memo[f,a]
    for b in range(int(total/BAR)+1):
        t0=b*BAR; md=mode(t0+.01); T_=md=="tense"; C,r=chord(t0+.01,mode,key); C2,r2=chord(t0+BAR+.01,mode,key); k=key(t0+.01); last=b%4==3
        if T_: KP,SP_=((0,.9),(2.5,.55)),((2,.8),)
        else: KP,SP_=((0,1.),(1.5,.6),(2,.8),(3.5,.5) if b%2 else (2.75,.45)),((1,.9),(3,1.))
        for q,a in KP: g=lv("drums",t0+q*B); add(t0+q*B,get(kick_),g*a*.58)
        for j,(q,a) in enumerate(SP_): g=lv("drums",t0+q*B); add(t0+q*B,get(snare_,j),g*a*.42,.05)
        if last and not T_: [add(t0+q*B,get(snare_,j),lv("drums",t0+q*B)*a,.1) for j,(q,a) in enumerate(((2.5,.16),(3.25,.18),(3.5,.24),(3.75,.28)))]
        for j in range(8): q=j*.5; g=lv("hat",t0+q*B); add(t0+q*B,get(hat_,1 if (j==7 and last) else 0,j%4),g*(.20 if j%2 else .13),.3)
        for j in range(16): j%2 and add(t0+j*.125,get(hat_,0,4+j%4),lv("hat",t0+j*.125)*.055,-.35)
        lo=near(r,41); lo=lo-12 if lo>46 else lo; lo=lo+12 if lo<34 else lo; nx=near(r2,lo)
        P=[(q*.5,lo,.62 if q%4==0 else .42) for q in range(8)] if T_ else [(0,lo,1.),(.75,lo,.55),(1,near(C[1],lo+4),.8),(1.5,lo+12,.6),(2,near(C[2],lo+7),.95),(2.75,near(C[2],lo+7),.5),(3,near(C[1],lo+4) if b%2 else near(C[2],lo+5),.8),(3.5,nx+(1 if (b//2)%2 else -1),.7)]
        for q,m,a in P: g=lv("bass",t0+q*B); g>0 and add(t0+q*B,get(fbass_,int(m),.19 if not T_ else .15),g*a*.47)
        V=[near(C[0],60+k%5),near(C[1],64),near(C[2],67),near(C[3],70)]
        for j,ch in enumerate("..x...x...x..xx." if not T_ else "x......x........"[:16]):
            g=lv("organ",t0+j*.125)
            if g>0 and ch=="x": [add(t0+j*.125,get(organ_,int(m),.11 if not T_ else .30),g*.15,-.35) for m in V]
        g=lv("organ",t0+.3); T_ and g>0 and [add(t0,get(string_,int(near(c,57+5*i)),BAR+.15),g*.15,p) for i,(c,p) in enumerate(zip(C,(-.5,.5,-.2,.2)))]
        for q,d,f in(STAB[b%4] if not T_ else [(0,.5,0)] if b%2==0 else []):
            g=lv("brass",t0+q*B); g>0 and [add(t0+q*B+.003*i,get(horn_,int(near(c,65+4*i)),max(.2,d),bool(f),i),g*.105,(-.3,.1,.35,0)[i]) for i,c in enumerate(C)]
        if not T_:
            for q,m,d in TUNE[b%8]: g=lv("xylo",t0+q*B); g>0 and (add(t0+q*B,get(xylo_,int(m+k)),g*.36,.2),add(t0+q*B,get(xylo_,int(m+k-12)),g*.15,.05))
        g=lv("think",t0+.05)
        if g>0:
            for q,m in PIZ[b%4]: add(t0+q*B,get(pizz_,int(near(chord(t0+q*B,lambda _:"tense",key)[0][int(q*2)%3],m+k))),g*.42,(-.25,.25)[int(q*4)%2])
        for j in range(8): g=lv("pulse",t0+j*.25); g>0 and add(t0+j*.25,get(fbass_,int(near((2+k)%12,38)),.12),g*(.40 if j%4==0 else .26))
    t=np.arange(n)/SR; lo=sosfilt(butter(2,900/(SR/2),output="sos"),x,axis=0); op=np.interp(t,[a for a,_ in L.get("open",[(0,1)])],[g for _,g in L.get("open",[(0,1)])]).astype(np.float32)[:,None]; x=(x*op+lo.astype(np.float32)*(1-op)*1.12).astype(np.float32)
    for a,z,g in rise: m=int((z-a)*SR); u=np.arange(m)/m; i=int(a*SR); f=np.convolve(rg.normal(size=m),np.ones(10)/10,"same")*u**2.2*g; s_=np.sin(math.tau*np.cumsum(196*2**(u*1.9))/SR)*u**2*g*.16; x[i:i+m]+=(f+s_)[:,None].astype(np.float32)
    for a,z,g in roll:
        tq=a; j=0
        while tq<z: u=(tq-a)/(z-a); add(tq,get(snare_,j%4),g*(.06+.34*u**1.5)*(1 if j%2 else .85),.12*(-1)**j); j%4==0 and add(tq,get(timp_,38 if j%8 else 36,.5),g*(.05+.20*u**1.3),0.); tq+=.0625; j+=1
    for a,g,*m_ in hits:      # (second, loudness, how much brass and cymbal: less while Bob calls)
        m_=m_[0] if m_ else 1.
        C,r=chord(a+.02,mode,key); add(a,get(kick_),g*.9); add(a,get(crash_),g*.26*m_,.2); add(a,get(timp_,int(near(r,38))),g*.55); add(a,get(fbass_,int(near(r,38)),.4),g*.5); [add(a+.003*j,get(horn_,int(near(c,m)),.42,False,j),g*.20*m_,p) for j,(c,m,p) in enumerate(((C[0],60,-.4),(C[1],65,.1),(C[2],69,.4),(C[0],77,-.1)))]
    for a,g in fan:      # da-da-da-daaa: triplets up the chord, then two long chords
        k=key(a)
        for j,(q,M,d) in enumerate(((0,(65,69,72),.14),(.333,(65,69,72),.14),(.667,(65,69,72),.14),(1,(69,72,77),.42),(2,(65,69,72),.14),(2.333,(69,72,77),.14),(2.667,(72,77,81),.14),(3,(74,77,82),.42),(4,(76,79,84),.42),(5,(77,81,89),1.5))): [add(a+q*B,get(horn_,m+k,d+.06,False,i),g*.26,(-.35,.35,0)[i]) for i,m in enumerate(M)]; add(a+q*B,get(snare_,j%4),g*.18); q in(1,3,5) and (add(a+q*B,get(timp_,41+k if q!=3 else 36+k),g*.6),add(a+q*B,get(crash_),g*.18,.2))
    u=tt(1.0); ir=np.random.default_rng(2).normal(size=(len(u),2))*np.exp(-u/.17)[:,None]; ir=sosfilt(butter(2,(300/(SR/2),6500/(SR/2)),"band",output="sos"),ir,axis=0); ir[:int(.012*SR)]=0; ir/=np.sqrt((ir**2).sum(0)); w=np.stack([fftconvolve(x[:,j],ir[:,j])[:n] for j in(0,1)],1); x=x+.15*w.astype(np.float32); x=x[:int(total*SR)]; f=int(1.0*SR); x[-f:]*=np.linspace(1,0,f)[:,None].astype(np.float32); return x
if __name__=="__main__":
    import wave,time; z=time.time(); ON=lambda a,b=1e9,g=1.: [(0,0),(max(0,a-.01),0),(a,g),(b,g),(b+.01,0)]
    L=dict(drums=ON(0),bass=ON(0),hat=ON(2),organ=ON(4),brass=ON(8),xylo=ON(16,48),think=ON(64,72),pulse=ON(60,64),open=[(0,1),(1e9,1)]); y=band(74.,L,[(16.,1.)],[(14,16,.3)],[(60.,64.,.8)],lambda t:"tense" if t>=48 else "show",lambda t:0 if t<32 else 1,[(72.,1.)]); print(round(time.time()-z,1),"s",np.sqrt((y**2).mean()),np.abs(y).max()); y=y/np.abs(y).max()*.9; w=wave.open(sys.argv[1],"wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype("<i2").tobytes()); w.close()
