"""x18, the band in the game console: square waves, a stepped triangle, noise - everything computed; 150 beats a minute, one bar = 1.6 seconds. Every place has its own chords, drums and instruments.
While somebody eats, the band plays the song of that round (words.TUNE) in its own tempo: one note for every country. Songs: In the Hall of the Mountain King (Grieg, 1875), Yankee Doodle (18th century), London Bridge, Three Blind Mice (1609), the Can-Can (Offenbach, 1858), William Tell (Rossini, 1829), Jingle Bells (Pierpont, 1857), Twinkle, Twinkle (18th century): all free for everybody
python3 chip18.py OUT.wav : a sample of every place"""
import numpy as np,math,words
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000; BAR=1.6; S16=BAR/16
def hz(m): return 440*2**((m-69)/12)
def near(pc,m): return m+((pc-m+6)%12)-6
def bp(x,a,b): return sosfilt(butter(2,(a/(SR/2),b/(SR/2)),"band",output="sos"),x)
def lp(x,a): return sosfilt(butter(2,a/(SR/2),output="sos"),x,axis=0)
def hp(x,a): return sosfilt(butter(2,a/(SR/2),"high",output="sos"),x)
def tt(d): return np.arange(int(d*SR))/SR
def pulse_(m,d,duty=.25,dec=.22,sus=.45,vib=0.,top=8200.,at=.003):
    """a square wave without aliasing: only the overtones that can be heard are added"""
    u=tt(d); f=hz(m)*(1+vib*.006*np.sin(math.tau*6*u)*np.minimum(1,u/.15)); p=math.tau*np.cumsum(f)/SR; y=np.zeros(len(u))
    for k in range(1,int(top/hz(m))+1): y+=np.cos(k*p)*(2/(k*math.pi))*math.sin(math.pi*k*duty)*math.exp(-k*hz(m)/9000)
    e=(sus+(1-sus)*np.exp(-u/dec))*np.minimum(1,u/at)*np.minimum(1,np.maximum(0,d-u)/.018); return (y*e).astype(np.float32)
def tri_(m,d,dec=.5,drive=1.5):
    u=tt(d); p=(np.cumsum(np.full(len(u),hz(m)))/SR)%1; y=4*np.abs(p-.5)-1; y=np.round(y*7.5)/7.5; y=np.tanh(lp(y,2600)*drive); return (y*(.35+.65*np.exp(-u/dec))*np.minimum(1,u/.004)*np.minimum(1,np.maximum(0,d-u)/.02)).astype(np.float32)
def bell_(m,d=.9): u=tt(d); f=hz(m); return ((np.sin(math.tau*f*u)*np.exp(-u/.30)+.42*np.sin(math.tau*f*2.0*u)*np.exp(-u/.20)+.30*np.sin(math.tau*f*3.01*u)*np.exp(-u/.10)+.16*np.sin(math.tau*f*5.4*u)*np.exp(-u/.05))*np.minimum(1,u/.002)*np.minimum(1,(d-u)/.05)).astype(np.float32)
def pad_(ms,d):
    u=tt(d); y=np.zeros(len(u))
    for m in ms:
        for dt in(-.06,.05): p=math.tau*hz(m+dt)*u; y+=sum(np.sin(k*p+k)/k for k in range(1,9))
    return (lp(y,1500)*np.minimum(1,u/.12)*np.minimum(1,np.maximum(0,d-u)/.15)/len(ms)*.5).astype(np.float32)
def kick_(): u=tt(.22); return (np.sin(math.tau*(50*u+95*.030*(1-np.exp(-u/.030))))*np.exp(-u/.085)+bp(np.random.default_rng(1).normal(size=len(u)),800,5000)*np.exp(-u/.004)*.25).astype(np.float32)
def snare_(j=0): u=tt(.15); rg=np.random.default_rng(80+j); z=np.repeat(rg.normal(size=len(u)//5+1),5)[:len(u)]; return (bp(z,900,8500)*np.exp(-u/.045)*.9+np.sin(math.tau*(190*u+60*.02*(1-np.exp(-u/.02))))*np.exp(-u/.03)*.6).astype(np.float32)
def hat_(d=.045): u=tt(d); return (hp(np.random.default_rng(7).normal(size=len(u)),6500)*np.exp(-u/(d*.30))*.6).astype(np.float32)
def shake_(j=0): u=tt(.06); return (bp(np.random.default_rng(30+j).normal(size=len(u)),4200,11000)*np.sin(np.pi*u/.06)**2*.6).astype(np.float32)
def tom_(f=110.): u=tt(.30); return (np.sin(math.tau*(f*u+f*.5*.04*(1-np.exp(-u/.04))))*np.exp(-u/.10)+bp(np.random.default_rng(int(f)).normal(size=len(u)),200,2500)*np.exp(-u/.010)*.35).astype(np.float32)
def rim_(): u=tt(.06); return ((np.sin(math.tau*1700*u)+.7*np.sin(math.tau*2450*u))*np.exp(-u/.009)).astype(np.float32)
def clap_(j=0):
    u=tt(.16); y=np.zeros(len(u)); rg=np.random.default_rng(7+j)
    for a in(0,.009,.019): i=int(a*SR); y[i:]+=bp(rg.normal(size=len(u)),800,3800)[:len(u)-i]*np.exp(-u[:len(u)-i]/(.006 if a<.015 else .035))
    return (y*.9).astype(np.float32)
def sleigh_(): u=tt(.16); rg=np.random.default_rng(3); return (sum(np.sin(math.tau*f*u+rg.uniform(0,6))*np.exp(-u/t) for f,t in zip(rg.uniform(4200,9800,16),rg.uniform(.02,.07,16)))/7*np.minimum(1,u/.003)).astype(np.float32)
def crash_(): u=tt(1.5); rg=np.random.default_rng(5); return ((bp(rg.normal(size=len(u)),3000,12500)*np.exp(-u/.38)*.6+sum(np.sin(math.tau*f*u)*np.exp(-u/.35) for f in rg.uniform(2400,9500,18))/22)*np.minimum(1,u/.002)).astype(np.float32)
def boom_(): u=tt(.7); return (np.sin(math.tau*(38*u+70*.06*(1-np.exp(-u/.06))))*np.exp(-u/.22)).astype(np.float32)
GN=dict(tri_=.50,kick_=.50,snare_=1.25,hat_=1.5,shake_=1.5,rim_=1.3,clap_=1.3,sleigh_=1.5,tom_=.85,bell_=1.75,pulse_=3.1,pad_=1.6)
Q=dict(M=(0,4,7),m=(0,3,7),D=(0,4,7,10),d=(0,3,6))
#     place: (tonic, four chords (steps above the tonic, kind), drums, instrument of the broken chords, bass)
PL=dict(menu=(0,((0,"M"),(7,"M"),(9,"m"),(5,"M")),"light","p25","eight"),c1=(0,((0,"M"),(5,"M"),(9,"m"),(7,"M")),"light","p25","eight"),c2=(5,((0,"M"),(7,"D"),(7,"D"),(0,"M")),"polka","p12","oom"),c3=(2,((0,"m"),(5,"M"),(0,"m"),(7,"m")),"half","bell","long"),
c4=(9,((0,"m"),(10,"M"),(8,"M"),(7,"M")),"four","p25","eight"),c5=(0,((0,"M"),(0,"D"),(5,"M"),(7,"D")),"shuffle","p50","oom"),c6=(7,((0,"M"),(4,"m"),(5,"M"),(5,"m")),"half","bell","long"),quiz=(2,((0,"m"),(5,"m"),(0,"m"),(7,"M")),"tick","p12","stac"),c7=(2,((0,"m"),(8,"M"),(3,"M"),(10,"M")),"four","p25","octave"),
c8=(7,((0,"M"),(10,"M"),(5,"M"),(0,"M")),"gallop","p50","gallop"),c9=(0,((0,"M"),(9,"m"),(2,"m"),(7,"D")),"sleigh","bell","oom"),c10=(9,((0,"m"),(8,"M"),(3,"M"),(10,"M")),"four","p25","octave"),vote=(4,((0,"m"),(8,"M"),(5,"m"),(7,"M")),"tick","p12","stac"),c11=(4,((0,"m"),(0,"m"),(5,"m"),(7,"M")),"jungle","p12","eight"),
c12=(2,((0,"M"),(1,"M"),(0,"M"),(10,"m")),"desert","p12","long"),c13=(11,((0,"m"),(8,"M"),(5,"m"),(7,"M")),"epic","p25","octave"),space=(0,((0,"M"),(5,"M"),(2,"m"),(7,"M")),"none","bell","long"),end=(0,((0,"M"),(7,"M"),(9,"m"),(5,"M")),"four","p25","octave"))
DR=dict(light=dict(k="x.......x..x....",s="....x.......x...",h="x.x.x.x.x.x.x.x."),polka=dict(k="x...x...x...x...",s="..x...x...x...x.",h="................"),half=dict(k="x.........x.....",r="........x.......",q="..x...x...x...x."),four=dict(k="x...x...x...x...",c="....x.......x...",h="..x...x...x...x.",q="x.xxx.xxx.xxx.xx"),shuffle=dict(k="x.......x.......",s="....x.......x...",h="x..xx..xx..xx..x"),
tick=dict(r="x...x...x...x...",q="..x...x...x...x."),gallop=dict(k="x...x...x...x...",s="..xx..xx..xx..xx",h="................"),sleigh=dict(k="x.......x.......",r="....x.......x...",j="x.x.x.x.x.x.x.x."),jungle=dict(t="x..x..x.x..x.x..",u="..x..x...x....xx",q="x.x.x.x.x.x.x.x."),desert=dict(t="x......xx.......",r="...x.x....x.x.x.",q="..x...x...x...x."),epic=dict(k="x.....x.x.......",s="........x.......",t="............x.xx",h="x...x...x...x..."),none={})
TC=dict(hook=((0,9,"m"),(4,11,"M"),(6,10,"M"),(8,9,"m"),(12,0,"M")),r1=((0,0,"M"),),r2=((0,0,"M"),),r3=((0,2,"m"),),r4a=((0,9,"m"),),r4b=((0,11,"M"),(2,10,"M")),r4c=((0,4,"M"),(1.5,9,"m")),r5=((0,0,"M"),(3,7,"M")),r6=((0,0,"M"),(2.5,7,"M")),r7=tuple((2*i,*z) for i,z in enumerate([(0,"M"),(7,"D"),(0,"M"),(0,"M"),(7,"D"),(7,"D"),(0,"M"),(7,"D"),(0,"M"),(7,"D"),(0,"M"),(0,"M"),(7,"D"),(7,"D"),(0,"M"),(0,"M")])),
r8=tuple((4*i+j,*z) for i,p in enumerate([((0,0,"M"),),((0,0,"M"),(2,7,"D")),((0,0,"M"),),((0,5,"M"),(2,0,"M")),((0,0,"M"),),((0,0,"M"),(2,7,"D")),((0,0,"M"),(2,7,"D"),(3,0,"M"))]) for j,*z in p),r9=((0,0,"M"),),r10=((0,9,"m"),(4,11,"M"),(6,10,"M"),(8,9,"m")),r11=((0,0,"M"),(2,9,"m")),r12=((0,9,"m"),(1,4,"M")),r13=((0,9,"m"),(1.75,5,"M")),r14=((0,0,"M"),))
def chord(t,place):
    K,C,*_=PL[place(t+.011)]; r,q=C[int((t+.011)/BAR)%4]; return tuple((K+r+z)%12 for z in Q[q]),(K+r)%12
def note(t,m,place): C,_=chord(t,place); return hz(min((near(c,m) for c in C),key=lambda z:abs(z-m)))
def band(total,L,place,eats,hits=(),rise=(),roll=(),fan=()):
    """place(t): name in PL; eats: [(name of the song, second of its first note)]; L: loudness of the layers drums bass arp lead pad think pulse open"""
    n=int(total*SR)+4*SR; x=np.zeros((n,2),np.float32); memo={}; lv=lambda k,t: float(np.interp(t,[a for a,_ in L.get(k,[(0,0)])],[g for _,g in L.get(k,[(0,0)])])); rg=np.random.default_rng(17)
    def add(t,y,g,pan=0.):
        i=int(round(t*SR)); m=min(len(y),n-i)
        if m>0 and g>1e-3 and i>=0: x[i:i+m,0]+=y[:m]*g*math.sqrt((1-pan)/2)*1.414; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+pan)/2)*1.414
    def get(f,*a):
        if (f,a) not in memo: memo[f,a]=f(*a)*GN.get(f.__name__,1.)
        return memo[f,a]
    duty=dict(p12=.125,p25=.25,p50=.5)
    for b in range(int(total/BAR)+1):
        t0=b*BAR; pl=place(t0+.02); K,CH,dr,ins,bs=PL[pl]; C,r=chord(t0,place); v=lambda l,j: lv(l,t0+j*S16+.001); last=b%4==3; D=DR[dr]; R=near(r,40); R=R+12 if R<37 else R; f5=near((r+7)%12,R+5)
        for k,f,g,p in(("k",(kick_,),.62,0.),("s",(snare_,0),.34,.08),("c",(clap_,1),.24,-.1),("h",(hat_,),.16,.25),("q",(shake_,0),.15,-.3),("r",(rim_,),.16,.3),("j",(sleigh_,),.26,.2),("t",(tom_,98.),.42,-.25),("u",(tom_,147.),.30,.3)):
            for j,z in enumerate(D.get(k,"")):
                if z=="x": tj=j*S16+(S16*.34 if dr=="shuffle" and j%2 else 0); add(t0+tj,get(*f),v("drums",j)*g*(1. if j%4==0 or k not in "hq" else .7),p)
        if last and dr not in("none","tick","half"): [add(t0+j*S16,get(snare_,j%3),v("drums",j)*(.14+.05*(j-11)),.1) for j in(12,13,14,15)]
        if bs=="eight": [add(t0+j*S16,get(tri_,int(R if j%8<6 else f5),.17),v("bass",j)*(.50 if j%4==0 else .36)) for j in range(0,16,2)]
        elif bs=="oom": [add(t0+j*S16,get(tri_,int(R if j%8==0 else f5),.24),v("bass",j)*.50) for j in(0,4,8,12)]
        elif bs=="long": [add(t0+j*S16,get(tri_,int(m),.72),v("bass",j)*.46) for j,m in((0,R),(8,f5))]
        elif bs=="stac": [add(t0+j*S16,get(tri_,int(m),.11),v("bass",j)*.46) for j,m in((0,R),(6,R),(8,f5),(14,R))]
        elif bs=="octave": [add(t0+j*S16,get(tri_,int(R+(12 if j%4==2 else 0)),.15),v("bass",j)*(.50 if j%4==0 else .38)) for j in range(0,16,2)]
        elif bs=="gallop": [add(t0+j*S16,get(tri_,int(R if j<12 else f5),.10),v("bass",j)*(.50 if j%4==0 else .36)) for j in range(16) if j%4!=1]
        V=[near(c,m) for c,m in zip(C,(67,71,74))]; arp=[V[0],V[1],V[2],V[0]+12,V[2],V[1]]
        for j in range(16):
            g=v("arp",j)
            if g<=0: continue
            m=int(arp[j%6]+(12 if ins=="bell" else 0)); a=.17 if j%4==0 else .11
            if ins=="bell": j%2==0 and add(t0+j*S16,get(bell_,m,.9),g*a*1.25,(-.35,.35)[j//2%2])
            elif dr in("polka","shuffle"): j%4==2 and [add(t0+j*S16,get(pulse_,int(z),.10,duty[ins],.06,.3),g*.13,(-.3,0.,.3)[i]) for i,z in enumerate(V)]
            else: add(t0+j*S16,get(pulse_,m,.10,duty[ins],.06,.25),g*a,(-.35,.35)[j%2])
        g=v("lead",0); W=[near(c,m) for c,m in zip(C,(76,79,84))]; PH=(((0,2,3),(3,1,1),(4,2,2),(6,1,3),(8,0,3),(11,1,2),(14,2,2)),((0,1,4),(4,0,2),(6,1,2),(8,2,6),(14,1,2)))[b%2]
        for j,k,d in PH:
            g=v("lead",j); g>0 and (add(t0+j*S16,get(pulse_,int(W[k]),d*S16*.92,.25,.20,.55,1.),g*.20,.12),add(t0+(j+1.5)*S16,get(pulse_,int(W[k]),d*S16*.8,.125,.15,.4,1.),g*.07,-.4))
        g=v("pad",0); g>0 and add(t0,get(pad_,tuple(int(near(c,m)) for c,m in zip(C,(60,64,67))),BAR-.01),g*.20)
        for j in range(0,16,2):
            g=v("think",j)
            if g>0: m=(V[0]-12,V[2]-12,V[0],V[1],V[2],V[1],V[0],V[2]-12)[j//2]; add(t0+j*S16,get(pulse_,int(m),.09,.125,.05,.2),g*.26,(-.2,.2)[j//2%2]); j%8==0 and add(t0+j*S16,get(tri_,int(R),.13),g*.44)
        for j in range(0,16,2): g=v("pulse",j); g>0 and add(t0+j*S16,get(tri_,int(R),.10),g*(.44 if j%4==0 else .28))
    for nm,a,*g_ in eats:      # the songs: bass, chords behind the beat, drums; the melody belongs to the bites
        bpm,tx=words.TUNE[nm]; N,B=words.run(tx); q=60/bpm; CC=TC[nm]; fast=nm in("r7","r8"); g=g_[0] if g_ else 1.
        ch=lambda b: [z for z in CC if z[0]<=b+1e-6][-1]; oc=12 if sum(m for _,m in N)/len(N)<66.5 else 0      # the whole song goes up, never single notes
        for i in range(int(math.ceil(B))):
            _,r,k=ch(i); R=near(r,41); R=R+12 if R<38 else R; f5=near((r+7)%12,R+5); t=a+i*q; add(t,get(tri_,int(R if i%2==0 else f5),min(.3,q*.8)),.54*g); add(t,get(kick_,),.60*g)
            if i+.5<B: V=[near((r+z)%12,m) for z,m in zip(Q[k],(64,67,71))]; [add(t+q/2,get(pulse_,int(m),.085,.25,.05,.25),.13*g,(-.35,0.,.35)[j]) for j,m in enumerate(V)]; add(t+q/2,get(snare_,i%3),(.26 if fast else .18)*g,.1)
            if fast: [add(t+q*h,get(hat_,),.15*g,.25) for h in(.25,.75)]
        for j,(b,m) in enumerate(N):
            d=(N[j+1][0]-b if j+1<len(N) else B-b)*q; h=m+oc; z=min(.5,max(.07,d*.88)); add(a+b*q,get(pulse_,int(h),round(z,2),.25,.16,.5,.6),.34*g,.05); add(a+b*q,get(pulse_,int(h+12),round(z,2),.5,.08,.25),.10*g,-.2); add(a+b*q,get(tri_,int(h-12),round(z,2)),.20*g)
        b,m=N[-1]; add(a+b*q,crash_(),.20*g); add(a+b*q,boom_(),.5*g)
    t=np.arange(n)/SR; low=lp(x,1100).astype(np.float32); op=np.interp(t,[a for a,_ in L.get("open",[(0,1)])],[g for _,g in L.get("open",[(0,1)])]).astype(np.float32)[:,None]; x=(x*op+low*(1-op)*1.10).astype(np.float32)
    for a,z,g in rise: m=int((z-a)*SR); u=np.arange(m)/m; i=int(a*SR); s_=np.sin(math.tau*np.cumsum(220*2**(np.floor(u*24)/12))/SR); s_=np.sign(s_)*.35+s_*.3; x[i:i+m]+=(lp(s_,5200)*u**1.5*g)[:,None].astype(np.float32)
    for a,z,g in roll:
        tq=a; j=0
        while tq<z: u=(tq-a)/(z-a); add(tq,get(snare_,j%3),g*(.06+.28*u**1.5),.12*(-1)**j); tq+=.05; j+=1
    for a,*h in hits:
        g=h[0]; C,r=chord(a+.02,place); add(a,boom_(),g*.62); add(a,crash_(),g*.26,.2); add(a,get(clap_,1),g*.28,-.2); add(a,get(tri_,int(near(r,45)),.4),g*.5); [add(a,get(pulse_,int(near(c,m)),.32,.25,.12,.4),g*.20,p) for c,m,p in zip(C,(67,71,76),(-.4,.4,0.))]
    for a,g,ks in fan:      # a fanfare: steps above middle C
        for j,(b,ms,d) in enumerate(ks): [(add(a+b,get(pulse_,int(60+m),round(d,2),.25,.2,.6,1.),g*.24,(-.35,.35,0.)[i%3]),add(a+b,get(pulse_,int(72+m),round(d,2),.125,.15,.4,1.),g*.08,(.3,-.3,0.)[i%3])) for i,m in enumerate(ms)]; add(a+b,get(tri_,int(36+ms[0]%12+(12 if ms[0]%12<2 else 0)),round(d,2)),g*.5); add(a+b,get(snare_,j%3),g*.22)
    ir=np.random.default_rng(77).normal(size=(int(.5*SR),2)).astype(np.float32)*np.exp(-np.arange(int(.5*SR))/SR/.10)[:,None].astype(np.float32); ir=sosfilt(butter(2,(300/(SR/2),5200/(SR/2)),"band",output="sos"),ir,axis=0); ir/=np.sqrt((ir**2).sum(0)); w=np.stack([fftconvolve(x[:,i],ir[:,i])[:n] for i in(0,1)],1).astype(np.float32); return x+w*.13
def save(f,y):
    import wave; w=wave.open(f,"wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes()); w.close()
if __name__=="__main__":
    import sys; P_=list(PL); z=4*BAR; F=[(0,1.)]; y=band(z*len(P_),dict(drums=F,bass=F,arp=F,lead=[(0,.8)],pad=[(0,.5)],think=[(0,0)],pulse=[(0,0)],open=F),lambda t:P_[min(len(P_)-1,int(t/z))],[])[:int(z*len(P_)*SR)]
    print("loudness of every place:",{p:round(20*math.log10(float(np.sqrt((y[int(i*z*SR):int((i+1)*z*SR)]**2).mean()))+1e-9),1) for i,p in enumerate(P_)}); e=np.abs(np.fft.rfft(y.mean(1)))**2; f=np.fft.rfftfreq(len(y),1/SR); print("energy:",{f"{a}-{b}":round(float(e[(f>=a)&(f<b)].sum()/e.sum()),3) for a,b in((20,120),(120,300),(300,800),(800,2000),(2000,5000),(5000,16000))})
    T=[(k,2*i*6.+.3) for i,k in enumerate(words.TUNE)]; q=band(12.*len(T),{},lambda t:"menu",T); print("songs:",{k:round(20*math.log10(float(np.sqrt((q[int(a*SR):int((a+words.notes(k)[1])*SR)]**2).mean()))+1e-9),1) for k,a in T}); save(sys.argv[1],np.tanh(y/np.sqrt((y**2).mean())*.12*2)/2)
