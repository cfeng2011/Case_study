"""x14, the band in the diner: walking bass, ride cymbal, snaps, piano, vibraphone and a small horn section, all made from sines and noise. 133 beats a minute, swung; a 12-bar blues in F, a sneaky four-bar vamp in D minor when somebody is cheating, two bars of reggae for Jamaica.
band(seconds, L, mode, key) with L = {layer: [(second, loudness)…]}; layers: bass ride snap keys vibes drums skank; hits [(second, loudness)], rise and roll [(from, to, loudness)]"""
import numpy as np,math
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; BAR=1.8; B=BAR/4; SW=2/3
BLUES=[((5,9,0,3),5),((10,2,5,8),10),((5,9,0,3),5),((5,9,0,3),5),((10,2,5,8),10),((11,2,5,8),11),((5,9,0,3),5),((2,6,9,0),2),((7,10,2,5),7),((0,4,7,10),0),((5,9,0,3),5),((0,4,7,10),0)]
SNEAK=[((2,5,9,11),2),((2,5,9,0),2),((10,2,5,8),10),((9,1,4,7),9)]
def bp(x,a,b): return sosfilt(butter(2,(a/(SR/2),b/(SR/2)),"band",output="sos"),x)
def hz(m): return 440*2**((m-69)/12)
def near(pc,m): return m+((pc-m+6)%12)-6
def bass_(m,d=.44,seed=0):
    u=np.arange(int(d*SR))/SR; f=hz(m); rg=np.random.default_rng(seed); y=sum(np.sin(math.tau*f*k*(1+.00012*k*k)*u+k*.7)*a*np.exp(-u/(.62/k**.75)) for k,a in((1,.9),(2,.85),(3,.55),(4,.34),(5,.22),(6,.13),(7,.08),(8,.05))); y+=bp(rg.normal(size=len(u)),900,2600)*np.exp(-u/.006)*.35; return (y*np.minimum(1,u/.004)*np.minimum(1,(d-u)/.05).clip(0)).astype(np.float32)
def piano_(m,d=.3,g=1.):
    u=np.arange(int((d+.12)*SR))/SR; f=hz(m); y=sum(np.sin(math.tau*f*k*math.sqrt(1+.00035*k*k)*u+k*1.3)*(1/k**1.15)*np.exp(-u/(.95/k**.8)) for k in range(1,9) if f*k<9000); return (y*np.minimum(1,u/.003)*np.where(u>d,np.exp(-(u-d)/.03),1)*g).astype(np.float32)
def vibes_(m,d=1.1):
    u=np.arange(int(d*SR))/SR; f=hz(m); y=(np.sin(math.tau*f*u)*np.exp(-u/.55)+.34*np.sin(math.tau*3.99*f*u)*np.exp(-u/.09)+.10*np.sin(math.tau*9.2*f*u)*np.exp(-u/.03))*(1+.22*np.sin(math.tau*5.2*u)); return (y*np.minimum(1,u/.002)*np.minimum(1,(d-u)/.08).clip(0)).astype(np.float32)
def horn_(m,d=.32,fall=False,seed=0):
    u=np.arange(int(d*SR))/SR; f=hz(m)*(1+.018*np.exp(-u/.02)*-1)*(2**(-np.maximum(0,u-d*.55)/d*.9) if fall else 1)*(1+.003*np.sin(math.tau*5.5*u+seed)); p=np.cumsum(f)/SR; b=np.minimum(1,u/.05)*.75+.25; y=sum(np.sin(math.tau*k*p+k*seed)*(1/k**.75)*np.exp(-k*.13/b) for k in range(1,15) if hz(m)*k<12000); e=np.minimum(1,u/.014)*np.minimum(1,(d-u)/.06).clip(0)*(.55+.45*np.exp(-u/.09)); return (y*e).astype(np.float32)
def ride_(acc,seed):
    u=np.arange(int(.55*SR))/SR; rg=np.random.default_rng(seed); y=sum(np.sin(math.tau*f*u+rg.uniform(0,6))*a*np.exp(-u/t) for f,a,t in zip(rg.uniform(3100,10500,18),rg.uniform(.3,1,18),rg.uniform(.08,.36,18)))/7; y+=bp(rg.normal(size=len(u)),5200,11500)*np.exp(-u/.10)*.9; y+=np.sin(math.tau*3380*u)*np.exp(-u/.05)*.5*acc; return (y*np.minimum(1,u/.001)*np.minimum(1,(.55-u)/.1)).astype(np.float32)
def chick_(): u=np.arange(int(.07*SR))/SR; return (bp(np.random.default_rng(3).normal(size=len(u)),5500,11000)*np.exp(-u/.014)*1.6).astype(np.float32)
def snap_(seed=1):
    u=np.arange(int(.16*SR))/SR; rg=np.random.default_rng(seed); w=rg.normal(size=len(u)); e=sum(np.where(u>=a,np.exp(-(u-a)/d),0)*g for a,d,g in((0,.002,.45),(.007,.011,1.),(.019,.03,.18))); return (bp(w,1500,3800)*e*3.2).astype(np.float32)
def brush_(d=.40): u=np.arange(int(d*SR))/SR; return (bp(np.random.default_rng(8).normal(size=len(u)),2200,7500)*np.sin(np.pi*u/d)**1.5*.55).astype(np.float32)
def kick_(): u=np.arange(int(.30*SR))/SR; return (np.sin(math.tau*(52*u+44*.05*(1-np.exp(-u/.05))))*np.exp(-u/.09)).astype(np.float32)
def snare_(seed=0): u=np.arange(int(.13*SR))/SR; rg=np.random.default_rng(seed); return (bp(rg.normal(size=len(u)),1400,8200)*np.exp(-u/.035)*1.3+np.sin(math.tau*196*u)*np.exp(-u/.03)*.5).astype(np.float32)
def crash_(): u=np.arange(int(2.2*SR))/SR; rg=np.random.default_rng(5); y=sum(np.sin(math.tau*f*u+rg.uniform(0,6))*np.exp(-u/t) for f,t in zip(rg.uniform(2200,11500,30),rg.uniform(.3,1.1,30)))/16+bp(rg.normal(size=len(u)),3800,12500)*np.exp(-u/.38)*.9; return (y*np.minimum(1,(2.2-u)/.3)).astype(np.float32)
# small phrases on the blues scale (F Ab Bb B C Eb, now and then an A): (beat, note, length)
RIFF=[[(0,72),(SW,75),(1,77),(2+SW,75),(3,72),(4+SW,70),(5,72),(5+SW,68),(6,65)],[(SW,65),(1,68),(1+SW,70),(2,71),(2+SW,72),(3+SW,75),(5,72),(5+SW,70),(6,68),(6+SW,65)],[(0,77),(SW,77),(1+SW,75),(2+SW,72),(4,70),(4+SW,72),(5+SW,69),(6+SW,65)],[(2,72),(2+1/3,70),(2+SW,68),(3,65),(5,63),(5+SW,65)],[(0,65),(1,69),(2,72),(3,75),(3+SW,77),(5,75),(5+SW,74),(6,72)]]
SNK=[(0,38),(1,41),(2,43),(2+SW,44),(3,45)]; SNK2=[(0,38),(1,36),(2,35),(2+SW,34),(3,33)]
COMP=[[(0,.14),(1+SW,.20)],[(SW,.14),(2+SW,.24)],[(1+SW,.14),(3,.12)],[(SW,.30),(2,.12),(3+SW,.14)]]
def chord(t,mode,key):
    """((pitch classes of the chord), its root) at second t"""
    b=int((t+1e-6)/BAR); C,r=(SNEAK[b%4] if mode(t)=="sneak" else BLUES[b%12]); k=key(t); return tuple((c+k)%12 for c in C),(r+k)%12
def note(t,m,mode,key): C,_=chord(t,mode,key); return hz(min((near(c,m) for c in C),key=lambda z:abs(z-m)))
def band(total,L,hits=(),mode=lambda t:"blues",key=lambda t:0,rise=(),roll=()):
    n=int(total*SR)+3*SR; x=np.zeros((n,2),np.float32); memo={}; rg=np.random.default_rng(14)
    lv=lambda k,t: float(np.interp(t,[a for a,_ in L.get(k,[(0,0)])],[g for _,g in L.get(k,[(0,0)])]))
    def add(t,y,g,pan=0.):
        i=int(t*SR); m=min(len(y),n-i)
        if m>0 and g>1e-3 and i>=0: x[i:i+m,0]+=y[:m]*g*math.sqrt((1-pan)/2)*1.414; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+pan)/2)*1.414
    def get(f,*a):
        if (f,a) not in memo: memo[f,a]=f(*a)
        return memo[f,a]
    last=41
    for b in range(int(total/BAR)+1):
        t0=b*BAR; md=mode(t0+.01); C,r=chord(t0+.01,mode,key); C2,r2=chord(t0+BAR+.01,mode,key); k=key(t0+.01); sneak=md=="sneak"; sk=lv("skank",t0+.05)>.05
        if sneak: P=[(q,m+k) for q,m in(SNK if b%2==0 else SNK2)]
        else:
            a=near(r,min(44,max(33,last))); a=a if 29<=a<=47 else a+12 if a<29 else a-12; up=1 if a<40 else -1; c3=near(C[1],a+4*up); c5=near(C[2],a+7*up); c7=near(C[3],a+10*up); nx=near(r2,c5 if b%2 else c3); P=[(0,a),(1,c3 if b%2==0 else c5),(2,c5 if b%2==0 else near((r+9)%12,c5)),(3,nx+(1 if (b//2)%2 else -1))]; last=nx
            if b%4==3: P.append((3+SW,P[3][1]))
        for q,m in P:
            g=lv("bass",t0+q*B)
            if g>0: add(t0+q*B+rg.uniform(-.004,.006),get(bass_,int(m),.40 if not sneak else .24),g*(.43 if q in(0,2) else .39 if q==int(q) else .25))
        for q,a in((0,.55),(1,1.),(1+SW,.55),(2,.6),(3,1.),(3+SW,.6)): g=lv("ride",t0+q*B); g>0 and add(t0+q*B+rg.uniform(-.003,.003),get(ride_,int(a>.9),int(q*3)%4),g*a*.28,.35)
        for q in(1,3):
            g=lv("ride",t0+q*B); g>0 and add(t0+q*B,get(chick_),g*.22,-.25); g=lv("snap",t0+q*B); g>0 and add(t0+q*B,get(snap_,1+q//2),g*.52,-.15 if q==1 else .2)
        g=lv("drums",t0+.05)
        if g>0: [add(t0+q*B,get(kick_),g*(.50 if q%2==0 else .28)) for q in range(4)]; [add(t0+q*B-.12,get(brush_),g*.16,(-.4,.4)[q%2]) for q in range(4)]; [add(t0+q*B,get(snare_,j),g*a,.1) for j,(q,a) in enumerate((((1,.16),(3,.16),(3+SW,.10)) if b%4!=3 else ((1,.16),(2+SW,.14),(3,.20),(3+1/3,.14),(3+SW,.22))))]
        V=sorted(near(c,60+k%3) for c in C[1:])+[near((r+2)%12,67)]      # without the root: the bass has it
        for q,d in(COMP[(b*5+b//3)%4] if not sneak else ([(1+SW,.10)] if b%2 else [(3+SW,.12)])):
            g=lv("keys",t0+q*B)
            for j,m in enumerate(V): g>0 and add(t0+q*B+.004*j,get(piano_,int(m),d),g*.17,-.45+.15*j)
        if b%2==0 and not sk:
            R=RIFF[(b//2*3+b//12)%5] if not sneak else [(0,62),(1,65),(1+SW,64),(2+SW,62),(4+SW,69),(5,68),(5+SW,69)]; rest=(b//2)%3==2 and not sneak
            for q,m in R:
                g=lv("vibes",t0+q*B)
                if g>0 and not rest: add(t0+q*B,get(vibes_,int(m+k)),g*.30,.25)
        for q in range(8):      # reggae: the chord between the beats
            g=lv("skank",t0+(q+.5)*B/1.) if q<4 else 0.
            if g>0: [add(t0+(q+.5)*B,get(piano_,int(near(c,69)),.07),g*.30,.3) for c in(r,(r+4)%12,(r+7)%12)]; add(t0+(q+.5)*B,get(chick_),g*.14,-.2)
        if sk: g=lv("skank",t0+.05); [add(t0+q*B,get(bass_,int(near((r+o)%12,40)),.34),g*a) for q,o,a in((0,0,.46),(1.5,7,.30),(2,4,.40),(3,0,.40),(3.5,7,.27))]; add(t0+2*B,get(kick_),g*.9); add(t0+2*B,get(snap_,2),g*.35)
    for a,z,g in rise: m=int((z-a)*SR); u=np.arange(m)/m; i=int(a*SR); f=np.convolve(rg.normal(size=m),np.ones(14)/14,"same")*u**2.2*g; s_=np.sin(math.tau*np.cumsum(110*2**(u*2.2))/SR)*u**2*g*.22; x[i:i+m]+=(f+s_)[:,None].astype(np.float32)
    for a,z,g in roll:
        t=a; j=0
        while t<z: u=(t-a)/(z-a); add(t,get(snare_,j%4),g*(.12+.55*u**1.6)*(1 if j%2 else .85),.12*(-1)**j); t+=.047; j+=1
    for a,g in hits:
        C,r=chord(a+.02,mode,key); add(a,get(kick_),g*1.1); add(a,get(crash_),g*.34,.2); add(a,get(bass_,int(near(r,38)),.44),g*.8); [add(a+.003*j,get(horn_,int(near(c,m)),.34,True,j),g*.13,p) for j,(c,m,p) in enumerate(((C[0],60,-.4),(C[1],65,.1),(C[2],68,.4),(C[3],72,-.1),(C[0],77,.2)))]
    u=np.arange(int(.9*SR))/SR; ir=np.random.default_rng(2).normal(size=(len(u),2))*np.exp(-u/.16)[:,None]; ir=sosfilt(butter(2,5200/(SR/2),output="sos"),ir,axis=0); ir[:int(.012*SR)]=0; ir/=np.sqrt((ir**2).sum(0)); w=np.stack([fftconvolve(x[:,j],ir[:,j])[:n] for j in(0,1)],1); x=x+.20*w.astype(np.float32); x=x[:int(total*SR)]; f=int(1.2*SR); x[-f:]*=np.linspace(1,0,f)[:,None].astype(np.float32); return x
if __name__=="__main__":
    import sys,wave,time; z=time.time(); L=dict(bass=[(0,1)],ride=[(0,0),(3.5,0),(3.6,1)],snap=[(0,1)],keys=[(0,0),(7.1,0),(7.2,1)],vibes=[(0,0),(7.1,0),(7.2,1)],drums=[(0,0),(14.3,0),(14.4,1)],skank=[(0,0),(43.19,0),(43.2,1),(50.3,1),(50.4,0)]); L={k:([p for a,g in v for p in((a,g),)]) for k,v in L.items()}; y=band(64.,L,[(14.4,1.),(43.2,1.)],lambda t:"sneak" if 28.8<=t<43.2 else "blues",lambda t:0,[(12.6,14.4,.3)],[(41.4,43.2,.8)]); print(round(time.time()-z,1),"s",np.sqrt((y**2).mean()),np.abs(y).max()); y=y/np.abs(y).max()*.9; w=wave.open(sys.argv[1],"wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype("<i2").tobytes()); w.close()
