"""x17, the barn band: banjo, fiddle, mandolin, upright bass, brushes, all computed from noise and sines (the plucked strings are short loops of noise: Karplus and Strong, 1983); 120 beats a minute, one bar = 2 seconds.
Styles: "hoe" = an own hoedown in G, 16 bars; "waltz" = Home on the Range (Daniel Kelley, 1873, public domain); "fife" = Yankee Doodle (18th century) with fife and drum; "road" = an own boogie; "tense" = a dark vamp in E minor
band(seconds, L, hits, rise, roll, style, key, fan) with L = {layer: [(second, loudness)…]}; layers: drums bass banjo lead fiddle chop think pulse; "open" 0…1: the filter (half closed while somebody talks)"""
import numpy as np,math
from scipy.signal import butter,sosfilt,lfilter,fftconvolve
SR=48000; BAR=2.0; B=.5
def hz(m): return 440*2**((m-69)/12)
def near(pc,m): return m+((pc-m+6)%12)-6
def bp(x,a,b): return sosfilt(butter(2,(a/(SR/2),b/(SR/2)),"band",output="sos"),x)
def hp(x,a): return sosfilt(butter(2,a/(SR/2),"high",output="sos"),x)
def lp(x,a): return sosfilt(butter(2,a/(SR/2),output="sos"),x)
def tt(d): return np.arange(int(d*SR))/SR
def ks(f,d,t60,b=.3,pos=.15,seed=0):
    """a plucked string: noise runs around in a loop as long as one swing and gets softer"""
    T=SR/f; D=T-b; N=int(D); s=D-N; g=10**(-3*T/SR/t60); a=np.zeros(N+3); a[0]=1; a[N:N+3]-=np.convolve([1-s,s],[1-b,b])*g; n=int(d*SR); e=np.random.default_rng(seed*97+int(f*10)).uniform(-1,1,int(T)+1); e=e-np.roll(e,max(1,int(pos*T))); x=np.zeros(n); m=min(n,len(e)); x[:m]=e[:m]; y=lfilter([1.],a,x); y=hp(y,min(90,f*.6)); y/=max(1e-6,np.abs(y).max()); u=tt(d); return y*np.minimum(1,(d-u)/.03)
def banjo_(m,d=.62,seed=0): f=hz(m); y=ks(f,d,.62*(260/f)**.35,.16,.11,seed); y=y*.42+bp(y,190,400)*.45+bp(y,420,980)*.85+bp(y,1900,4200)*.75; u=tt(d); y+=bp(np.random.default_rng(seed+5).normal(size=len(u)),600,2600)*np.exp(-u/.006)*.30; return (y/np.abs(y).max()).astype(np.float32)
def chop_(ms,j=0): d=.13; u=tt(d); y=sum(ks(hz(m)*(1+.002*k),d,.085,.20,.14,j+3*k) for m in ms for k in(0,1)); y=bp(y,500,5200)+bp(np.random.default_rng(60+j).normal(size=len(u)),1500,6500)*np.exp(-u/.012)*1.1; y*=np.exp(-u/.05); return (y/np.abs(y).max()).astype(np.float32)
def strum_(ms,d=1.1,seed=0,gap=.016):
    n=int((d+gap*len(ms)+.05)*SR); y=np.zeros(n,np.float32)
    for i,m in enumerate(ms): z=banjo_(m,d,seed+i); k=int(i*gap*SR); y[k:k+len(z)]+=z
    return y/np.abs(y).max()
def ub_(m,d=.50): f=hz(m); u=tt(d); y=ks(f,d,.85,.5,.28,1)*.75+sum(np.sin(math.tau*f*k*u+k*.5)*a*np.exp(-u/t) for k,a,t in((1,.72,.30),(2,.62,.24),(3,.40,.17),(4,.22,.11),(5,.12,.08)))+bp(np.random.default_rng(3).normal(size=len(u)),300,1500)*np.exp(-u/.008)*.20; return (np.tanh(y*1.2)*np.minimum(1,(d-u)/.05)).astype(np.float32)
def fiddle_(m,d,slide=1,seed=0,trem=0):
    u=tt(d+.05); f=hz(m)*(1+.0062*np.sin(math.tau*5.7*u+seed)*np.minimum(1,u/.30))*(1-.030*slide*np.exp(-u/.028)); p=math.tau*np.cumsum(f)/SR; y=sum(np.sin(k*p+.3*k*k)/k**.92 for k in range(1,int(min(30,11000/hz(m)))+1)); y=y*.16+bp(y,390,640)*.34+bp(y,900,1400)*.42+bp(y,2200,3700)*.60+bp(np.random.default_rng(seed).normal(size=len(u)),1700,6500)*.035; e=np.minimum(1,u/.030)*np.minimum(1,np.maximum(0,(d+.04-u))/.05)*(.80+.20*np.exp(-u/.10)); return (y*e*(1-.55*trem*(.5+.5*np.sin(math.tau*13*u)))*.62).astype(np.float32)
def fife_(m,d,j=0): u=tt(d+.03); f=hz(m)*(1+.004*np.sin(math.tau*5.2*u)*np.minimum(1,u/.2))*(1+.010*np.exp(-u/.012)); p=math.tau*np.cumsum(f)/SR; y=np.sin(p)+.30*np.sin(2*p)+.10*np.sin(3*p)+bp(np.random.default_rng(j).normal(size=len(u)),hz(m)*.9,min(15000,hz(m)*3))*(.05+.45*np.exp(-u/.012)); return (y*np.minimum(1,u/.010)*np.minimum(1,np.maximum(0,d+.02-u)/.03)*.55).astype(np.float32)
def twang_(m,d=.45,seed=0): f=hz(m); u=tt(d); y=ks(f,d,1.5,.30,.07,seed); y=np.tanh(y*2.4)*.6+bp(y,1600,3600)*.4; return (y*(1-.35*(.5+.5*np.sin(math.tau*6.2*u)))).astype(np.float32)
def brush_(j=0,d=.06): u=tt(d); return (bp(np.random.default_rng(20+j).normal(size=len(u)),1700,9000)*np.minimum(1,u/.004)*np.exp(-u/.018)*.8).astype(np.float32)
def kick_(): u=tt(.28); return (np.sin(math.tau*(54*u+60*.04*(1-np.exp(-u/.04))))*np.exp(-u/.10)+bp(np.random.default_rng(1).normal(size=len(u)),60,500)*np.exp(-u/.02)*.5).astype(np.float32)
def snare_(j=0,s=1.): u=tt(.16); rg=np.random.default_rng(80+j); return (bp(rg.normal(size=len(u)),1500,9000)*np.exp(-u/(.030+.018*s))*1.1+(np.sin(math.tau*205*u)+.6*np.sin(math.tau*331*u))*np.exp(-u/.028)*.45).astype(np.float32)
def clap_(j=0):
    u=tt(.16); y=np.zeros(len(u)); rg=np.random.default_rng(7+j)
    for a in(0,.009,.019): i=int(a*SR); y[i:]+=bp(rg.normal(size=len(u)),800,3600)[:len(u)-i]*np.exp(-u[:len(u)-i]/(.006 if a<.015 else .035))
    return (y*.9).astype(np.float32)
def stomp_(): u=tt(.34); return (np.sin(math.tau*(62*u+38*.05*(1-np.exp(-u/.05))))*np.exp(-u/.11)+bp(np.random.default_rng(9).normal(size=len(u)),90,900)*np.exp(-u/.030)*1.1).astype(np.float32)
def timp_(m=40,d=1.1): u=tt(d); f=hz(m)*(1+.05*np.exp(-u/.03)); p=math.tau*np.cumsum(f)/SR; return ((np.sin(p)+.5*np.sin(1.5*p)*np.exp(-u/.25)+.28*np.sin(1.98*p)*np.exp(-u/.18))*np.exp(-u/.38)+bp(np.random.default_rng(4).normal(size=len(u)),90,700)*np.exp(-u/.03)*1.2).astype(np.float32)
def crash_(): u=tt(1.9); rg=np.random.default_rng(5); y=sum(np.sin(math.tau*f*u+rg.uniform(0,6))*np.exp(-u/t) for f,t in zip(rg.uniform(2400,11500,30),rg.uniform(.25,.9,30)))/16+bp(rg.normal(size=len(u)),3000,13000)*np.exp(-u/.45)*.5; return (y*np.minimum(1,u/.002)).astype(np.float32)
# chords as (root, third, fifth, colour) and the bass note
CH={"G":((7,11,2,7),7),"C":((0,4,7,0),0),"D":((2,6,9,0),2),"Em":((4,7,11,4),4),"Am":((9,0,4,9),9),"B7":((11,3,6,9),11),"A7":((9,1,4,7),9),"Cm":((0,3,7,0),0),"G7":((7,11,2,5),7),"C7":((0,4,7,10),0),"D7":((2,6,9,0),2),"A":((9,1,4,9),9)}
HOE="G G C G G Em D G C C G G C Am D D".split(); DARK="Em C Am B7".split(); BOOG="G7 G7 C7 G7 D7 G7 G7 C7 G7 D7 G7 G7".split(); WALZ="G G C Cm G A7 D D7 G G7 C Cm G D7 G G".split(); FIFE="G D G D G C D G C G C G C C D G".split()      # waltz and fife: two chords a bar
GN=dict(ub_=.52,kick_=.55,banjo_=2.3,fiddle_=2.0,chop_=1.9,brush_=1.5,snare_=1.15,fife_=1.35,twang_=3.0,timp_=.6)      # balance of the band
TUNE=[[(0,74,.5),(.5,71,.5),(1,67,.5),(1.5,69,.5),(2,71,1),(3,74,.5),(3.5,76,.5)],[(0,74,.5),(.5,71,.5),(1,69,.5),(1.5,67,.5),(2,69,1),(3,62,.5),(3.5,64,.5)],[(0,67,.5),(.5,64,.5),(1,67,.5),(1.5,69,.5),(2,72,1),(3,76,.5),(3.5,74,.5)],[(0,71,.5),(.5,74,.5),(1,71,.5),(1.5,69,.5),(2,67,1.5),(3.5,71,.5)],
 [(0,74,.5),(.5,71,.5),(1,67,.5),(1.5,69,.5),(2,71,1),(3,74,.5),(3.5,76,.5)],[(0,76,.5),(.5,74,.5),(1,71,.5),(1.5,74,.5),(2,76,1),(3,79,.5),(3.5,76,.5)],[(0,74,.5),(.5,72,.5),(1,69,.5),(1.5,66,.5),(2,69,.5),(2.5,72,.5),(3,74,.5),(3.5,72,.5)],[(0,71,.5),(.5,69,.5),(1,67,1),(2,79,.5),(2.5,74,.5),(3,67,1)],
 [(0,76,1),(1,79,.5),(1.5,76,.5),(2,72,1),(3,76,.5),(3.5,79,.5)],[(0,81,.5),(.5,79,.5),(1,76,.5),(1.5,72,.5),(2,76,2)],[(0,74,1),(1,79,.5),(1.5,74,.5),(2,71,1),(3,74,.5),(3.5,79,.5)],[(0,81,.5),(.5,79,.5),(1,74,.5),(1.5,71,.5),(2,74,2)],
 [(0,76,.5),(.5,76,.5),(1,79,.5),(1.5,76,.5),(2,72,.5),(2.5,76,.5),(3,79,.5),(3.5,81,.5)],[(0,84,.5),(.5,83,.5),(1,81,.5),(1.5,79,.5),(2,76,1),(3,72,1)],[(0,74,.5),(.5,78,.5),(1,81,.5),(1.5,78,.5),(2,74,.5),(2.5,78,.5),(3,81,.5),(3.5,84,.5)],[(0,86,1),(1,81,.5),(1.5,78,.5),(2,74,.5),(2.5,76,.5),(3,78,.5),(3.5,81,.5)]]
T3=1/3.; HOME=[[(0,62),(1,67),(2,69)],[(0,71,2),(2,67,.5),(2.5,66,.5)],[(0,64),(1,72),(2,72)],[(0,72,2),(2,72,.5),(2.5,72,.5)],[(0,74),(1,67),(2,67)],[(0,67),(1,66),(2,67)],[(0,69,3)],[(0,69,2),(2,62)],[(0,62),(1,67),(2,69)],[(0,71,2),(2,67,.5),(2.5,66,.5)],[(0,64),(1,72),(2,72)],[(0,72,2),(2,72,.5),(2.5,72,.5)],[(0,71),(1,69),(2,67)],[(0,66),(1,67),(2,69)],[(0,67,3)],[(0,67,2)]]
YANK=[(67,67,69,71),(67,71,69,62),(67,67,69,71),(67,None,66,None),(67,67,69,71),(72,71,69,67),(66,62,64,66),(67,None,67,None),(64,None,66,64),(62,64,66,67),(62,None,64,62),(60,59,62,None),(64,None,66,64),(62,64,66,67),(64,62,67,66),(67,None,67,None)]
RIFF=[[(0,67),(.5,67),(1,70),(1.5,71),(2.5,74),(3,71),(3.5,67)],[(0,67),(.5,67),(1,70),(1.5,71),(2,77),(2.5,76),(3,74),(3.5,71)]]
PAT=("3251325132513231","3251235132513521")      # the five strings of the banjo, rolled by three fingers
def strings(C): D3=near(C[0],51); return {"5":67,"1":near(C[2],63),"2":near(C[1],59),"3":near(C[0],55),"4":D3 if D3<55 else D3-12}
def chordname(t,style,t0=0.):
    b=int((t+1e-6)/BAR); s=style(t); u=int((t+1e-6)/(BAR/2)); q=int((t0+1e-6)/(BAR/2))
    return DARK[b%4] if s=="tense" else BOOG[(b-q//2)%12] if s=="road" else WALZ[(u-q)%16] if s=="waltz" else FIFE[(u-q)%16] if s=="fife" else HOE[b%16]
def chord(t,style,key,start=lambda t:0.): C,r=CH[chordname(t,style,start(t))]; k=key(t); return tuple((c+k)%12 for c in C),(r+k)%12
def note(t,m,style,key,start=lambda t:0.): C,_=chord(t,style,key,start); return hz(min((near(c,m) for c in C),key=lambda z:abs(z-m)))
def band(total,L,hits=(),rise=(),roll=(),style=lambda t:"hoe",key=lambda t:0,fan=(),start=lambda t:0.):
    """start(t): the second when the style at t began (for the songs)"""
    n=int(total*SR)+4*SR; x=np.zeros((n,2),np.float32); memo={}; rg=np.random.default_rng(17); lv=lambda k,t: float(np.interp(t,[a for a,_ in L.get(k,[(0,0)])],[g for _,g in L.get(k,[(0,0)])]))
    def add(t,y,g,pan=0.):
        i=int(round(t*SR)); m=min(len(y),n-i)
        if m>0 and g>1e-3 and i>=0: x[i:i+m,0]+=y[:m]*g*math.sqrt((1-pan)/2)*1.414; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+pan)/2)*1.414
    def get(f,*a):
        if (f,a) not in memo: memo[f,a]=f(*a)*GN.get(f.__name__,1.)
        return memo[f,a]
    for b in range(int(total/BAR)+1):
        t0=b*BAR; S=style(t0+.01); k=key(t0+.01); ts=start(t0+.01); C,r=chord(t0+.01,style,key,start); C2,r2=chord(t0+BAR+.01,style,key,start); last=b%4==3; lo=near(r,40); lo=lo+12 if lo<36 else lo; v=lambda l,q: lv(l,t0+q*B)
        V=[near(C[0],67),near(C[1],71),near(C[2],74)]
        if S=="hoe":
            for q,a in((0,.9),(2,.8),(3.5,.35 if b%2 else 0.)): add(t0+q*B,get(kick_),v("drums",q)*a*.50)
            for j in range(16): q=j/4; a=(.16,.09,.20,.12,.62,.10,.22,.14)[j%8]; add(t0+q*B,get(brush_,j%5),v("drums",q)*a*.62,.18)
            if last: [add(t0+q*B,get(snare_,j),v("drums",q)*a*.5,.1) for j,(q,a) in enumerate(((3,.25),(3.25,.30),(3.5,.42),(3.75,.55)))]
            [add(t0+q*B,get(clap_,int(q)),v("drums",q)*.20*(v("lead",q)>.6),-.2) for q in(1,3)]
            f5=near(C[2],lo+(7 if lo<40 else -5)); nx=near(r2,lo); [add(t0+q*B,get(ub_,int(m),d),v("bass",q)*a*.52) for q,m,a,d in((0,lo,1.,.62),(1.5,lo,.35,.25),(2,f5,.95,.62),(3,nx+(-2 if nx>=lo else 2),.55 if last or r2!=r else 0.,.40))]
            [add(t0+q*B,get(chop_,tuple(V),int(q)),v("chop",q)*.36,-.38) for q in(1,3)]
            # banjo: the tune on the strong notes, the roll between them
            Z=strings([c for c in C]); M=TUNE[b%16]; A=b%16<8; on={int(round(q*4)):m for q,m,_ in M}
            for j,c in enumerate(PAT[b%2]):
                q=j/4; g=v("banjo",q); ld=v("lead",q)
                if g<=0: continue
                if j in on and A and ld>.3: add(t0+q*B,get(banjo_,on[j]+k,.62,j%3),g*ld*.52,.22)
                else: add(t0+q*B,get(banjo_,int(Z[c]+(k if c=="5" else 0)),.50,j%3),g*(.30 if j%4==0 else .22),.28)
            for q,m,d in M:
                g=v("fiddle",q)
                if g>0 and (not A): add(t0+q*B,get(fiddle_,m+k,d*B*.96,1,m%3),g*.34,-.15); add(t0+q*B,get(fiddle_,int(near(min(C,key=lambda c:abs(near(c,m+k-4)-(m+k-4))),m+k-4)),d*B*.96,1,1),g*.17,-.30)
            g=v("fiddle",0)
            if A and g>0: [add(t0+q*B,get(fiddle_,int(near(C[1],71)) if b%2 else int(near(C[2],74)),d,1,2),g*.15*a,-.25) for q,d,a in((0,.9,1.),(2,.22,.9),(2.5,.22,.7),(3,.45,1.))]
        elif S=="tense":
            [add(t0+q*B,get(kick_),v("drums",q)*a*.50) for q,a in((0,.9),(.5,.5),(2,.9),(2.5,.5))]; [add(t0+q*B,get(ub_,int(near(r,40)),.42),v("bass",q)*a*.46) for q,a in((0,1.),(.75,.4),(1.5,.7),(2,.9),(2.75,.4),(3.5,.7))]
            for j in range(16):
                q=j/4; g=v("banjo",q)
                if g>0: m=(near(C[0],52),near(C[2],59),near(C[1],55),near(C[2],59))[j%4]; add(t0+q*B,get(banjo_,int(m),.5,j%3),g*(.34 if j%4==0 else .20),.25)
            g=v("fiddle",0); g>0 and [add(t0,get(fiddle_,int(near(c,m)),BAR-.05,0,i,1),g*.15,p) for i,(c,m,p) in enumerate(((C[0],64,-.4),(C[1],67,.4),(C[2],71,0.)))]
        elif S=="road":
            R=near(r,43); R=R-12 if R>47 else R; dg=((0,0,4,4,7,7,9,9),(10,10,9,9,7,7,4,4))[b%2]; [add(t0+j*.25,get(ub_,int(R+d),.30),v("bass",j/2)*(.60 if j%2==0 else .44)*.85) for j,d in enumerate(dg)]
            [add(t0+q*B,get(kick_),v("drums",q)*a*.55) for q,a in((0,1.),(1.5,.5),(2,.9),(2.5,.6))]; [add(t0+q*B,get(snare_,int(q)),v("drums",q)*.44,.05) for q in(1,3)]; [add(t0+j*.25,get(brush_,j%5,.05),v("drums",j/2)*(.16 if j%2 else .24),.3) for j in range(8)]
            if last: [add(t0+q*B,get(snare_,j),v("drums",q)*a*.5,.1) for j,(q,a) in enumerate(((3,.3),(3.25,.35),(3.5,.45),(3.75,.6)))]
            [add(t0+q*B,get(chop_,tuple(V),int(q*2)),v("chop",q)*.24,-.4) for q in(.5,1.5,2.5,3.5)]; d=(r-7-k)%12; d=d-12 if d>6 else d
            for q,m in RIFF[b%2]: g=v("lead",q); g>0 and (add(t0+q*B,get(twang_,int(m+d+k),.42,1),g*.34,.25),add(t0+q*B,get(twang_,int(m+d+k-12),.42,2),g*.15,.10))
        elif S=="waltz":
            for h in range(2):
                a0=t0+h; C_,r_=chord(a0+.01,style,key,start); lo_=near(r_,40); lo_=lo_+12 if lo_<36 else lo_; u=int(round(a0-ts)); g=lambda l,q: lv(l,a0+q*T3); add(a0,get(ub_,int(lo_ if u%2==0 else near(C_[2],lo_+5)),.60),g("bass",0)*.52); V_=[near(C_[0],67),near(C_[1],71),near(C_[2],74)]
                [(add(a0+q*T3,get(chop_,tuple(V_),q),g("chop",q)*.24,-.38),add(a0+q*T3,get(brush_,q),g("drums",q)*.26,.2)) for q in(1,2)]; add(a0,get(kick_),g("drums",0)*.34)
                for q,m in((0,near(C_[0],55)),(1,near(C_[1],59)),(1.5,near(C_[2],62)),(2,near(C_[1],59)),(2.5,near(C_[2],62))): add(a0+q*T3,get(banjo_,int(m),.6,int(q*2)%3),g("banjo",q)*.24,.28)
                for q,m,*d in (HOME[u] if 0<=u<16 else ()): d=(d[0] if d else 1)*T3; z=g("lead",q); add(a0+q*T3,get(fiddle_,m+k,d*.97,1,m%3),z*.36,-.12); add(a0+q*T3,get(fiddle_,int(near(min(C_,key=lambda c:abs(near(c,m+k-4)-(m+k-4))),m+k-4)),d*.97,1,1),z*.17,-.3)
        elif S=="fife":
            for h in range(2):
                a0=t0+h; C_,r_=chord(a0+.01,style,key,start); lo_=near(r_,40); lo_=lo_+12 if lo_<36 else lo_; u=int(round(a0-ts)); g=lambda l,q: lv(l,a0+q*.25); [add(a0+q*.25,get(ub_,int(m),.40),g("bass",q)*.46) for q,m in((0,lo_),(2,near(C_[2],lo_+5)))]; [add(a0+q*.25,get(timp_,int(lo_),.5),g("drums",q)*.16) for q in(0,2)]
                for j,a in enumerate((.9,.0,.35,.35,.75,.0,.40,.50) if u%4!=3 else (.9,.35,.4,.45,.8,.5,.6,.7)): a and add(a0+j*.125,get(snare_,j%4,.4),g("drums",j/2)*a*.30,.12)
                for q,m in enumerate(YANK[u] if 0<=u<16 else ()):
                    if m is None: continue
                    d=.25*(2 if q<3 and YANK[u][q+1] is None else 1); z=g("lead",q); add(a0+q*.25,get(fife_,m+12+k,d*.90,m%3),z*.30,.12); add(a0+q*.25,get(banjo_,m+k,.40,q%3),z*.30,-.25)
        g=lv("think",t0+.05)
        if g>0:
            W=((0,55),(.5,62),(1,67),(1.5,62),(2,58),(2.5,64),(3,70),(3.5,64)) if b%2==0 else ((0,54),(.5,60),(1,66),(1.5,60),(2,57),(2.5,63),(3,69),(3.5,72))
            for q,m in W: add(t0+q*B,get(banjo_,m+k,.55,1),g*.34,(-.25,.25)[int(q*2)%2])
            [add(t0+q*B,get(ub_,int(near((7+k)%12,43)),.35),g*.34) for q in(0,2)]
        for j in range(8): g=lv("pulse",t0+j*.25); g>0 and add(t0+j*.25,get(ub_,int(near((4+k)%12,40)),.22),g*(.44 if j%4==0 else .28))
    t=np.arange(n)/SR; low=lp_(x,900); op=np.interp(t,[a for a,_ in L.get("open",[(0,1)])],[g for _,g in L.get("open",[(0,1)])]).astype(np.float32)[:,None]; x=(x*op+low*(1-op)*1.10).astype(np.float32)
    for a,z,g in rise: m=int((z-a)*SR); u=np.arange(m)/m; i=int(a*SR); f=np.convolve(rg.normal(size=m),np.ones(10)/10,"same")*u**2.2*g; s_=np.sin(math.tau*np.cumsum(196*2**(u*1.9))/SR)*u**2*g*.16; x[i:i+m]+=(f+s_)[:,None].astype(np.float32)
    for a,z,g in roll:
        tq=a; j=0
        while tq<z: u=(tq-a)/(z-a); add(tq,get(snare_,j%4,.3),g*(.06+.30*u**1.5)*(1 if j%2 else .85),.12*(-1)**j); tq+=.0625; j+=1
    Q=lambda f,*a: f(*a)*GN.get(f.__name__,1.)
    for a,*h in hits:      # the whole band at once
        g=h[0]; C,r=chord(a+.02,style,key,start); R=near(r,43); add(a,stomp_(),g*.55); add(a,clap_(1),g*.30,-.2); add(a,crash_(),g*(h[1] if len(h)>1 else .30)*.5,.25); add(a,Q(strum_,(int(near(C[0],55)),int(near(C[1],59)),int(near(C[2],62)),int(near(C[0],67)),int(near(C[1],71))),1.1),g*.50,.1); add(a,Q(ub_,int(near(r,40)),.8),g*.50); [add(a,Q(fiddle_,int(near(c,m)),.55,1,i),g*.14,p) for i,(c,m,p) in enumerate(((C[0],67,-.4),(C[1],71,.3),(C[2],74,0.)))]
    for a,g in fan:      # the winner: two bars for everybody
        k=key(a+.02)
        for q,ms,d in((0,(67,71,74),.22),(.5,(67,71,74),.22),(1,(67,71,74),.45),(2,(72,76,79),.45),(3,(74,78,81),.45),(4,(74,79,83),1.7)): [(add(a+q*B,Q(fiddle_,m+k,d,1,i),g*.24,(-.4,.0,.4)[i]),add(a+q*B,Q(fiddle_,m+k+12,d,1,i+2),g*.10,(.3,-.3,.1)[i])) for i,m in enumerate(ms)]; add(a+q*B,Q(strum_,tuple(m+k-12 for m in ms)+(ms[0]+k,),.9),g*.42,.15); add(a+q*B,stomp_(),g*.5); add(a+q*B,clap_(2),g*.3,-.2)
        [add(a+2.0+.125*j,Q(banjo_,(67,71,74,79,83,79,74,71)[j%8]+k,.5,j%3),g*.36,.25) for j in range(14)]; add(a+2.,crash_(),g*.32,.2); add(a,crash_(),g*.25,.2)
    # the barn: a short room
    ir=np.random.default_rng(77).normal(size=(int(.55*SR),2)).astype(np.float32)*np.exp(-np.arange(int(.55*SR))/SR/.12)[:,None].astype(np.float32); ir=sosfilt(butter(2,(250/(SR/2),6000/(SR/2)),"band",output="sos"),ir,axis=0); ir/=np.sqrt((ir**2).sum(0)); w=np.stack([fftconvolve(x[:,i],ir[:,i])[:n] for i in(0,1)],1).astype(np.float32); return x+w*.16
def lp_(x,a): return sosfilt(butter(2,a/(SR/2),output="sos"),x,axis=0).astype(np.float32)
if __name__=="__main__":
    import sys,wave; out=sys.argv[1]; z=int(float(sys.argv[2])) if len(sys.argv)>2 else 88; ST=[(0,"hoe"),(32,"waltz"),(48,"fife"),(64,"road"),(76,"tense"),(84,"hoe")]; sty=lambda t:[s for a,s in ST if a<=t+1e-6][-1]; sta=lambda t:float([a for a,s in ST if a<=t+1e-6][-1]); F=[(0,1.)]
    y=band(z,dict(drums=F,bass=F,banjo=F,lead=F,fiddle=F,chop=F,think=[(0,0)],pulse=[(0,0)],open=F),[(0,.6),(32,.4),(64,.6)],[],[(47,48,.6)],sty,lambda t:0,[(84,1.)],sta)[:z*SR]; y=np.tanh(y/np.sqrt((y**2).mean())*.12*2)/2; w=wave.open(out,"wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes()); w.close(); print(out,round(float(np.sqrt((y**2).mean())),3))
