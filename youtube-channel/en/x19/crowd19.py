"""x19, the band is a crowd: feet stomp, hands clap, people whistle and sing - everything computed; 150 beats a minute, one bar = 1.6 seconds. Every place has its own chords, rhythm and instrument.
While somebody eats, the instrument of the place plays the song of that round (words.TUNE), one note for every country: the horn of a ship, a recorder in the school, the organ of the ball park, trumpets on the beach, a koto in Tokyo, a game console, scooter horns, a toy piano, an orchestra
python3 crowd19.py OUT.wav : a sample of every place and every song"""
import sys,os,math; _h=os.path.dirname(os.path.abspath(__file__)); sys.path+=[_h+"/../"+k for k in("x14","x15","x16","x17","x18")]
import numpy as np,words
from scipy.signal import butter,sosfilt,fftconvolve
from swing14 import horn_
from disco15 import string_,kick_,hat_
from quiz16 import organ_,xylo_,pizz_,fbass_,timp_
from hoedown17 import ks,chop_,strum_,fife_,stomp_,snare_
from chip18 import pulse_,tri_,bell_,shake_,rim_,tom_,crash_,boom_
SR=48000; BAR=1.6; S16=BAR/16
def hz(m): return 440*2**((m-69)/12)
def near(pc,m): return m+((pc-m+6)%12)-6
def bp(x,a,b): return sosfilt(butter(2,(a/(SR/2),b/(SR/2)),"band",output="sos"),x)
def lp(x,a): return sosfilt(butter(2,a/(SR/2),output="sos"),x,axis=0)
def tt(d): return np.arange(int(d*SR))/SR
# --- people ---------------------------------------------------------------------------------------------------------------------
FO=dict(ah=((740,1.,95),(1180,.62,110),(2600,.34,170),(3400,.20,210)),oo=((330,1.,75),(810,.34,95),(2300,.07,170)),oh=((480,1.,85),(880,.62,100),(2500,.12,170)),hm=((260,1.,90),(1100,.05,200),(2200,.03,200)))
def voice_(m,d,v="ah",n=4,at=.05,dec=9.,seed=0):
    """some people sing the same note, never quite together"""
    u=tt(d+.06); rg=np.random.default_rng(100+seed+int(m)); y=np.zeros(len(u))
    for i in range(n):
        f=hz(m)*(1+rg.normal()*.0045)*(1+.0075*np.sin(math.tau*(5.2+rg.uniform(-.5,.5))*u+rg.uniform(0,6))*np.minimum(1,u/.25))*(1-.025*np.exp(-u/.03)); p=math.tau*np.cumsum(f)/SR; q=rg.uniform(.94,1.07)
        for k in range(1,int(min(30,5200/hz(m)))+1):
            a=sum(g/(1+((k*hz(m)-c*q)/(w*1.7))**2) for c,g,w in FO[v])/k**.30
            if a>.012: y+=a*np.sin(k*p+rg.uniform(0,6))
    y+=bp(rg.normal(size=len(u)),900,5200)*.10*np.abs(y).max()*np.exp(-u/.02); return (y*np.minimum(1,u/at)*np.exp(-u/dec)*np.minimum(1,np.maximum(0,d+.05-u)/.05)).astype(np.float32)
def pa_(m,v="ah"): return voice_(m,.15,v,4,.006,.085,7)
def claps_(j=0,n=7):
    u=tt(.30); y=np.zeros(len(u)); rg=np.random.default_rng(70+j)
    for a in np.sort(np.abs(rg.normal(0,.010,n))): i=int(a*SR); c=rg.uniform(1100,2100); y[i:]+=(bp(rg.normal(size=len(u)),c*.62,c*1.75)*np.exp(-u/rg.uniform(.007,.017)))[:len(u)-i]*rg.uniform(.6,1.)
    return (y+bp(rg.normal(size=len(u)),700,3200)*np.exp(-u/.06)*.10).astype(np.float32)
def stomps_(j=0):
    y=np.zeros(int(.42*SR)); rg=np.random.default_rng(90+j); z=stomp_()
    for a in np.sort(np.abs(rg.normal(0,.008,4))): i=int(a*SR); m=min(len(z),len(y)-i); y[i:i+m]+=z[:m]*rg.uniform(.5,1.)
    return y.astype(np.float32)
def snap_(j=0): u=tt(.12); rg=np.random.default_rng(50+j); return ((bp(rg.normal(size=len(u)),1700,3300)*np.exp(-u/.012)+np.sin(math.tau*2250*u)*np.exp(-u/.010)*.5)*np.minimum(1,u/.0008)).astype(np.float32)
def hey_(j=0):
    """everybody shouts Hey"""
    d=.34; u=tt(d); y=np.zeros(len(u)); rg=np.random.default_rng(60+j)
    for i in range(14):
        b=rg.uniform(0,.03); f0=rg.choice((118,150,215,262))*rg.uniform(.94,1.08); f=f0*(1.16-.50*np.clip((u-b)/d,0,1)); p=math.tau*np.cumsum(f)/SR; w=np.clip((u-b)/.16,0,1)
        for k in range(1,int(4600/f0)): F=k*f0; a0=sum(g/(1+((F-c)/(w_*1.8))**2) for c,g,w_ in((560,1.,90),(1750,.62,140),(2500,.30,180))); a1=sum(g/(1+((F-c)/(w_*1.8))**2) for c,g,w_ in((340,1.,80),(2150,.55,150),(2900,.3,190))); y+=(a0*(1-w)+a1*w)*np.sin(k*p+rg.uniform(0,6))*(u>=b)/k**.25
    return (y*np.minimum(1,u/.012)*np.minimum(1,np.maximum(0,d-u)/.12)).astype(np.float32)
def whis_(m,d,j=0):
    u=tt(d+.05); rg=np.random.default_rng(40+j); y=np.zeros(len(u))
    for i in range(2): f=hz(m)*(1+.006*np.sin(math.tau*(5.4+.5*i)*u+i)*np.minimum(1,u/.18))*(1-.05*np.exp(-u/.022))*(1+.002*i); y+=np.sin(math.tau*np.cumsum(f)/SR)
    n=bp(rg.normal(size=len(u)),hz(m)*.85,min(16000,hz(m)*1.2)); return ((y*.5+n*.10)*np.minimum(1,u/.022)*np.minimum(1,np.maximum(0,d+.04-u)/.04)).astype(np.float32)
# --- instruments of the places ------------------------------------------------------------------------------------------------------
def acc_(m,d):
    u=tt(d+.04); y=np.zeros(len(u))
    for dt,g in((-.07,1.),(.07,1.),(12.03,.45)): f=hz(m+dt); y+=g*sum(np.sin(math.tau*k*f*u+k*k)/k**.85 for k in range(1,int(min(18,6500/f))+1))
    return (bp(y,180,5200)*np.minimum(1,u/.022)*np.minimum(1,np.maximum(0,d+.03-u)/.03)).astype(np.float32)
def koto_(m,d=1.1): f=hz(m); u=tt(d); y=lp(ks(f,d,1.5*(300/f)**.4,.30,.10,3),3600); return (y+bp(np.random.default_rng(4).normal(size=len(u)),1500,5200)*np.exp(-u/.004)*.25).astype(np.float32)
def gam_(m,d=.9): u=tt(d); f=hz(m); return (sum(a*np.sin(math.tau*f*r*(1+.0016*s)*u)*np.exp(-u/t) for r,a,t in((1,1.,.42),(2.76,.42,.16),(5.40,.22,.06),(8.9,.08,.03)) for s in(-1,1))*np.minimum(1,u/.0015)).astype(np.float32)
def toy_(m,d=.7): u=tt(d); f=hz(m); return ((sum(a*np.sin(math.tau*f*r*u+r)*np.exp(-u/t) for r,a,t in((1,1.,.30),(2.02,.35,.16),(3.92,.50,.09),(6.8,.22,.04)))+bp(np.random.default_rng(int(m)).normal(size=len(u)),900,4200)*np.exp(-u/.004)*.55)*np.minimum(1,u/.001)).astype(np.float32)
def ship_(m,d):
    u=tt(d+.12); y=np.zeros(len(u))
    for dt,g in((-12.05,1.),(-11.95,.9),(-24.,.75),(-4.95,.40)): f=hz(m+dt)*(1-.05*np.exp(-u/.05)); p=math.tau*np.cumsum(f)/SR; y+=g*sum(np.sin(k*p+k)/k**.9 for k in range(1,18))
    return (lp(y,1500)*np.minimum(1,u/.07)*np.minimum(1,np.maximum(0,d+.1-u)/.10)).astype(np.float32)
def beep_(m,d):
    """a scooter honks"""
    u=tt(d+.03); y=np.zeros(len(u))
    for dt,g in((0.,1.),(.12,.8),(3.95,.35)): f=hz(m+dt)*(1-.06*np.exp(-u/.012)); p=math.tau*np.cumsum(f)/SR; y+=g*sum(np.sin(k*p+k*.7)*((1.,.9,1.1,.8,.7,.5,.4,.3,.2)[k-1]) for k in range(1,10) if hz(m)*k<9000)
    return (bp(y,420,4600)*np.minimum(1,u/.006)*np.minimum(1,np.maximum(0,d+.02-u)/.02)).astype(np.float32)
def tpt_(m,d): return horn_(m,d+.05,False,int(m)%5)
def stac_(m,d=.16): return string_(m,max(.13,d))+.35*pizz_(m,max(.13,d))[:len(string_(m,max(.13,d)))]
def rec_(m,d): return fife_(m,d)
def pad_(ms,d,v="oo"):
    L=[voice_(m,d,v,3,.16,9.,i) for i,m in enumerate(ms)]; return (sum(L)/len(L)).astype(np.float32)
def unit(y):
    """every sound gets the same loudness: its loudest 50 thousandths of a second"""
    k=int(.05*SR); e=np.convolve(np.pad(y.astype(np.float64),(0,k))**2,np.ones(k)/k,"valid") if len(y)<8*k else np.array([(y[i:i+k]**2).mean() for i in range(0,len(y)-k,k//4)]); return (y/max(1e-6,math.sqrt(float(e.max())))).astype(np.float32)
Q=dict(M=(0,4,7),m=(0,3,7),D=(0,4,7,10),d=(0,3,6))
#     place: (tonic, four chords (steps above the tonic, kind), rhythm, broken chords, bass, melody)
PL=dict(menu=(0,((0,"M"),(7,"M"),(9,"m"),(5,"M")),"clap","pa","eight","whis"),c1=(0,((0,"M"),(9,"m"),(5,"M"),(7,"M")),"half","bell","long","ooh"),c2=(5,((0,"M"),(7,"D"),(7,"D"),(0,"M")),"shanty","acc","oom","acc"),c3=(0,((0,"M"),(5,"M"),(7,"D"),(0,"M")),"kids","xylo","oom","rec"),
c4=(0,((0,"M"),(0,"D"),(5,"M"),(7,"D")),"stadium","org","eight","org"),c5=(5,((0,"M"),(0,"M"),(7,"D"),(7,"D")),"latin","gtr","latin","tpt"),c6=(9,((0,"m"),(8,"M"),(5,"m"),(7,"m")),"half","koto","long","rec"),quiz=(2,((0,"m"),(5,"m"),(0,"m"),(7,"M")),"tick","pizz","stac","pizz"),c7=(9,((0,"m"),(8,"M"),(3,"M"),(10,"M")),"chip","p25","octave","p25"),
c8=(0,((0,"M"),(9,"m"),(2,"m"),(7,"D")),"gam","gam","eight","whis"),c9=(9,((0,"m"),(3,"M"),(10,"M"),(7,"M")),"bounce","toy","oom","toy"),vote=(4,((0,"m"),(8,"M"),(5,"m"),(7,"M")),"tick","pizz","stac","pizz"),c10=(0,((0,"m"),(8,"M"),(5,"m"),(7,"M")),"epic","str","octave","str"),
kit=(0,((0,"M"),(5,"M"),(2,"m"),(7,"M")),"soft","pizz","long","ooh"),low=(0,((0,"m"),(8,"M"),(5,"m"),(7,"M")),"none","bell","long","ooh"),end=(0,((0,"M"),(7,"M"),(9,"m"),(5,"M")),"clap","pa","octave","whis"))
DR=dict(clap=dict(S="x...x...x...x...",c="....x.......x...",n="..x...x...x...x.",q="x.xxx.xxx.xxx.xx"),half=dict(S="x.........x.....",r="........x.......",q="..x...x...x...x."),shanty=dict(S="x.......x.......",c="....x.......x...",q="..x...x...x...x."),kids=dict(k="x.......x.......",c="....x.......x.x.",r="x..x..x..x..x.x."),
stadium=dict(S="x.x.....x.x.....",c="....x.......x...",v="............x..."),latin=dict(k="x...x...x...x...",c="....x.......x...",q="x.xxx.xxx.xxx.xx",r="x..x..x...x.x..."),tick=dict(r="x...x...x...x...",q="..x...x...x...x."),chip=dict(k="x...x...x...x...",s="....x.......x...",h="..x...x...x...x."),gam=dict(S="x.....x.x.......",c="....x.......x...",q="x.x.x.x.x.x.x.x."),
bounce=dict(S="x.......x..x....",c="....x.......x...",n="..x...x...x...x."),epic=dict(k="x.....x.x.......",s="........x.......",t="............x.xx",q="x...x...x...x..."),soft=dict(n="....x.......x...",q="..x...x...x...x."),none={})
#       song: chords (beat, step above C, kind)
TC=dict(hook=((0,9,"m"),(4,11,"M"),(6,10,"M"),(8,9,"m")),r2=((0,0,"M"),),r3=((0,0,"M"),(2,5,"M"),(3,0,"M")),r4=((0,0,"M"),(3,7,"D")),r5=((0,5,"M"),(6.75,0,"D"),(14.4,5,"M")),r6=((0,9,"m"),(7,5,"M"),(8.4,9,"m")),r7=((0,9,"m"),(1,2,"m"),(2,9,"m"),(3,4,"M"),(4,9,"m"),(7,4,"M"),(8,2,"D"),(9,0,"D"),(10,2,"D"),(11,4,"M"),(12,9,"m"),(16,2,"m"),(17,4,"M"),(17.7,9,"m")),
r8=((0,0,"M"),(1,7,"D"),(2,0,"M"),(5,7,"D"),(6,0,"M"),(8,5,"M"),(9,7,"D"),(10,0,"M")),r9=((0,9,"m"),(9,4,"m"),(10.4,9,"m")),r10a=((0,0,"m"),),r10b=((0,0,"m"),),r11=((0,7,"D"),(1,0,"M")))
# who plays the melody: (instrument, steps higher, loudness)
LEAD=dict(hook=(("pizz",-12,.9),("pizz",0,.8),("bsn",0,.55)),r2=(("ship",0,1.5),),r3=(("rec",12,.62),("xylo",12,.62)),r4=(("org",0,.95),("org",12,.45)),r5=(("tpt",7,1.05),("tpt3",7,.55)),r6=(("koto",0,1.15),("koto",-12,.45)),r7=(("p25",0,.95),("p12",12,.28)),r8=(("beep",12,.92),("gam",24,.35)),r9=(("toy",12,.95),("xylo",12,.50)),r10a=(("str",0,.9),("str",-12,1.),("tpt",-12,.55),("str",12,.40)),r10b=(("str",0,.9),("str",-12,1.),("tpt",-12,.55),("str",12,.40)),r11=(("tpt",0,.9),("pizz",-12,1.),("acc",0,.4)))
SCALE={"r5":(5,7,9,10,0,2,4)}
def third(nm,m):
    """two steps lower in the scale of the song"""
    L=SCALE[nm]; k=m%12
    if k not in L: return m-3
    w=L[(L.index(k)-2)%7]; return m-((k-w)%12)
def INS(nm,m,d):
    """one note of an instrument, always equally loud"""
    m=int(m); z=round(max(.06,d),2)
    return unit({"pa":lambda:pa_(m),"bell":lambda:bell_(m,.9),"acc":lambda:acc_(m,z),"xylo":lambda:xylo_(m),"org":lambda:organ_(m,z),"gtr":lambda:chop_((m,),m%3),"koto":lambda:koto_(m,1.1),"pizz":lambda:pizz_(m),"p25":lambda:pulse_(m,z,.25,.16,.5,.6),"p12":lambda:pulse_(m,z,.125,.10,.35),"gam":lambda:gam_(m),"toy":lambda:toy_(m),"str":lambda:stac_(m,z),"whis":lambda:whis_(m,z),"ooh":lambda:voice_(m,z,"oo",4,.06),"rec":lambda:rec_(m,z),
    "tpt":lambda:tpt_(m,z),"ship":lambda:ship_(m,z),"beep":lambda:beep_(m,min(z,.34)),"bsn":lambda:lp(pulse_(m,z,.30,.25,.6),1500).astype(np.float32),"tri":lambda:tri_(m,z),"bass":lambda:fbass_(m,z)}[nm]())
def chord(t,place):
    K,C,*_=PL[place(t+.011)]; r,q=C[int((t+.011)/BAR)%4]; return tuple((K+r+z)%12 for z in Q[q]),(K+r)%12
def note(t,m,place): C,_=chord(t,place); return hz(min((near(c,m) for c in C),key=lambda z:abs(z-m)))
DRUM=dict(k=(kick_,()),S=(stomps_,(0,)),c=(claps_,(1,)),n=(snap_,(0,)),h=(hat_,()),q=(shake_,(0,)),r=(rim_,()),t=(tom_,(98.,)),v=(hey_,(0,)),s=(snare_,(0,)),crash=(crash_,()),boom=(boom_,()),timp=(timp_,(36,)))
MEMO={}
def get(nm,*a):
    if (nm,a) not in MEMO: MEMO[nm,a]=unit(DRUM[nm][0](*DRUM[nm][1])) if nm in DRUM and not a else unit(DRUM[nm][0](*a)) if nm in DRUM else unit(pad_(*a)) if nm=="pad" else INS(nm,*a)
    return MEMO[nm,a]
def accomp(nm,N,B):
    """the band behind a song: (beat, instrument, arguments, loudness, left or right)"""
    CC=TC[nm]; ch=lambda b:[z for z in CC if z[0]<=b+1e-6][-1]; O=[]
    def root(b): _,r,k=ch(b); R=near(r,40); R=R+12 if R<37 else R; return R,near((r+7)%12,R+5),[near((r+z)%12,m) for z,m in zip(Q[k],(62,66,70))]
    def bass(b,d=.24,five=False,g=.095,ins="bass"): R,f,_=root(b); O.append((b,ins,(int(f if five else R),d),g,0.))
    def chords(b,ins,d=.10,g=.030): _,_,V=root(b); [O.append((b,ins,(int(m),d),g,(-.35,0.,.35)[j])) for j,m in enumerate(V)]
    def dr(b,k,g,p=0.,*a): O.append((b,k,a,g,p))
    n=int(math.ceil(B-1e-6))
    if nm=="hook":
        for i in range(n): bass(i,.20,i%2==1,.085,"pizz"); dr(i,"S",.060+.045*i/n); i+.5<B and (chords(i+.5,"str",.13,.016+.014*i/n),dr(i+.5,"c",.018+.030*i/n,.1))
    elif nm=="r3":
        for i in range(n): bass(i,.24,i%2==1); dr(i,"k",.070); dr(i,"c",.040,.1) if i%2 else None; i+.5<B and chords(i+.5,"toy",.2,.020)
    elif nm=="r4":      # a waltz: one step is half a beat here
        for i in range(int(B*2)):
            b=i*.5
            if i%3==0: bass(b,.26,i%6==3); dr(b,"S",.075)
            else: chords(b,"org",.12,.022); dr(b,"c",.040 if i%3==2 else .028,.1)
    elif nm=="r5":
        for i in range(int(B)): b=.75+i; bass(b,.26,i%2==1); dr(b,"k",.075); b+.5<B and (chords(b+.5,"gtr",.12,.034),dr(b+.5,"c",.046,.1)); [dr(b+h,"q",.014,.3) for h in(.25,.75) if b+h<B]
    elif nm=="r6":
        for b in(0,2,4,5,6,7,8,8.5): bass(b,1.1,False,.055,"koto"); dr(b,"r",.020,.3)
    elif nm=="r7":
        for i in range(n): bass(i,.11,False,.085,"tri"); bass(i+.5,.11,True,.070,"tri") if i+.5<B else None; dr(i,"k",.080); i+.5<B and (chords(i+.5,"p25",.08,.020),dr(i+.5,"s",.050,.1)); [dr(i+h,"h",.014,.25) for h in(.25,.75) if i+h<B]
    elif nm=="r8":
        for i in range(n): bass(i,.22,i%2==1); dr(i,"S",.075); dr(i,"c",.040,.1) if i%2 else None; (chords(i+.67,"gtr",.1,.026),chords(i+.33,"gtr",.1,.016),dr(i+.67,"q",.016,.3)) if i+.67<B else None
    elif nm=="r9":
        for i in range(1,n): bass(i,.20,i%2==0); dr(i,"k",.085); dr(i,"crash",.016,.2) if i%2 else None; [chords(i+h,"str",.13,.018) for h in((.5,) if i%2 else (.25,.5,.75)) if i+h<B]; dr(i,"n",.030,-.3)
    elif nm in("r10a","r10b"):
        for b,m in N: O.append((b,"timp",(int(near(m%12,40)),),.13,0.))
    elif nm=="r11":
        for i in(0,1): bass(i,.26,False,.13); chords(i,"str",.2,.034); dr(i,"k",.12); dr(i,"c",.07,.1)
    return O
def song(add,nm,a,g=1.,end=True):
    bpm,tx=words.TUNE[nm]; N,B=words.run(tx); q=60/bpm
    for b,ins,ar,k,p in accomp(nm,N,B): add(a+b*q,get(ins,*ar),k*g,p)
    for j,(b,m) in enumerate(N):
        d=((N[j+1][0] if j+1<len(N) else B)-b)*q*(.90 if nm not in("r2","r10a","r10b") else .97)
        for i,(ins,up,k) in enumerate(LEAD[nm]): add(a+b*q,get("tpt" if ins=="tpt3" else ins,int((third(nm,m) if ins=="tpt3" else m)+up),round(min(1.4,max(.07,d)),2)),.118*k*g,(.05,-.25,.25,0.)[i])
    if end and nm not in("r2","r10a"): b=N[-1][0]; add(a+b*q,get("crash"),.040*g); add(a+b*q,get("boom"),.11*g)
def band(total,L,place,eats,hits=(),rise=(),roll=(),fan=(),extra=()):
    """place(t): name in PL; eats: [(name of the song, second of its first note, loudness)]; L: loudness of the layers drums bass arp lead pad think pulse open; extra: [(second, instrument, arguments, loudness, left or right)]"""
    n=int(total*SR)+4*SR; x=np.zeros((n,2),np.float32); lv=lambda k,t: float(np.interp(t,[a for a,_ in L.get(k,[(0,0)])],[g for _,g in L.get(k,[(0,0)])]))
    def add(t,y,g,pan=0.):
        i=int(round(t*SR)); m=min(len(y),n-i)
        if m>0 and g>1e-4 and i>=0: x[i:i+m,0]+=y[:m]*g*math.sqrt((1-pan)/2)*1.414; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+pan)/2)*1.414
    DG=dict(k=(.095,0.),S=(.095,0.),c=(.060,-.1),n=(.030,.3),h=(.014,.25),q=(.015,-.3),r=(.024,.3),t=(.060,-.25),v=(.034,0.),s=(.045,.08))
    for b in range(int(total/BAR)+1):
        t0=b*BAR; pl=place(t0+.02); K,CH,dr,ins,bs,ld=PL[pl]; C,r=chord(t0,place); v=lambda l,j: lv(l,t0+j*S16+.001); D=DR[dr]; R=near(r,40); R=R+12 if R<37 else R; f5=near((r+7)%12,R+5); bi="tri" if pl=="c7" else "bass"
        for k,pat in D.items():
            if k=="v" and b%2==0: continue
            for j,z in enumerate(pat):
                if z=="x": g=v("drums",j); g>0 and add(t0+j*S16,get(k),g*DG[k][0]*(1. if j%4==0 or k not in "hq" else .7),DG[k][1])
        if b%4==3 and dr not in("none","tick","half","soft"): [add(t0+j*S16,get("c",j%3),v("drums",j)*(.022+.009*(j-11)),.1) for j in(12,13,14,15)]
        BS=dict(eight=[(j,R if j%8<6 else f5,.17,.080 if j%4==0 else .060) for j in range(0,16,2)],oom=[(j,R if j%8==0 else f5,.24,.080) for j in(0,4,8,12)],long=[(0,R,.72,.072),(8,f5,.72,.072)],stac=[(0,R,.11,.072),(6,R,.11,.072),(8,f5,.11,.072),(14,R,.11,.072)],octave=[(j,R+(12 if j%4==2 else 0),.15,.080 if j%4==0 else .060) for j in range(0,16,2)],latin=[(0,R,.30,.080),(6,f5,.18,.072),(8,R+12,.22,.072),(12,f5,.22,.072)])[bs]
        for j,m,d,g in BS: q=v("bass",j); q>0 and add(t0+j*S16,get(bi,int(m),d),q*g)
        V=[near(c,m) for c,m in zip(C,(64,68,71))]; A=[V[0],V[1],V[2],V[0]+12,V[2],V[1]]
        for j in range(16):
            g=v("arp",j)
            if g<=0: continue
            m=int(A[j%6]); w=(-.35,.35)[j%2]; a=.030 if j%4==0 else .020
            if ins in("acc","org"): j%4==2 and [add(t0+j*S16,get(ins,int(z),.12),g*.020,(-.3,0.,.3)[i]) for i,z in enumerate(V)]
            elif ins=="gtr": j in(2,6,7,10,14,15) and [add(t0+j*S16+.008*i,get(ins,int(z),.1),g*(.024 if j%4==2 else .014),(-.3,0.,.3)[i]) for i,z in enumerate(V)]
            elif ins=="str": j%2==0 and [add(t0+j*S16,get(ins,int(z)-(12 if i==0 else 0),.14),g*(.022 if j%4==0 else .014),(-.3,0.,.3)[i]) for i,z in enumerate(V)]
            elif ins=="pa": j in(0,3,6,8,11,14) and [add(t0+j*S16,get(ins,int(z),.1),g*.019,(-.4,0.,.4)[i]) for i,z in enumerate(V)]
            elif ins in("bell","koto"): j%2==0 and add(t0+j*S16,get(ins,m+(12 if ins=="bell" else 0),.9),g*a*1.05,(-.35,.35)[j//2%2])
            elif ins in("toy","xylo"): j%2==0 and add(t0+j*S16,get(ins,m+12,.3),g*a*.95,w)
            else: add(t0+j*S16,get(ins,m,.10),g*a*.85,w)
        W=[near(c,m) for c,m in zip(C,(72,76,79))]; PH=(((0,2,3),(3,1,1),(4,2,2),(6,1,3),(8,0,3),(11,1,2),(14,2,2)),((0,1,4),(4,0,2),(6,1,2),(8,2,6),(14,1,2)))[b%2]
        for j,k,d in PH: g=v("lead",j); g>0 and add(t0+j*S16,get(ld,int(W[k])+(12 if ld in("whis","rec","toy") else 0),round(d*S16*.92,2)),g*.040,.12)
        g=v("pad",0); g>0 and add(t0,get("pad",tuple(int(near(c,m)) for c,m in zip(C,(57,61,64))),BAR-.01),g*.042)
        for j in range(0,16,2):
            g=v("think",j)
            if g>0: m=(V[0]-12,V[2]-12,V[0],V[1],V[2],V[1],V[0],V[2]-12)[j//2]; add(t0+j*S16,get("pizz",int(m),.2),g*.052,(-.2,.2)[j//2%2]); j%8==0 and add(t0+j*S16,get("bass",int(R),.13),g*.070)
            g=v("pulse",j); g>0 and add(t0+j*S16,get("bass",int(R),.10),g*(.080 if j%4==0 else .050))
    for nm,a,*g_ in eats: song(add,nm,a,g_[0] if g_ else 1.)
    for a,ins,ar,g,p in extra: add(a,get(ins,*ar),g,p)
    t=np.arange(n)/SR; low=lp(x,1100).astype(np.float32); op=np.interp(t,[a for a,_ in L.get("open",[(0,1)])],[g for _,g in L.get("open",[(0,1)])]).astype(np.float32)[:,None]; x=(x*op+low*(1-op)*1.10).astype(np.float32)
    for a,z,g in rise:
        m=int((z-a)*SR); u=np.arange(m)/m; i=int(a*SR); y=np.zeros(m)
        for f0 in(196.,246.9,293.7): p=math.tau*np.cumsum(f0*2**(u*1.0))/SR; y+=sum(sum(G/(1+((k*f0*1.5-c)/(w*2.))**2) for c,G,w in FO["ah"])*np.sin(k*p+k) for k in range(1,14))
        x[i:i+m]+=(unit(y)*u**1.5*g)[:,None].astype(np.float32)
    for a,z,g in roll:
        tq=a; j=0
        while tq<z: u=(tq-a)/(z-a); add(tq,get("c",j%3),g*(.012+.060*u**1.5),.12*(-1)**j); add(tq,get("S",j%2),g*.05*u**1.5); tq+=.066; j+=1
    for a,*h in hits: g=h[0]; C,r=chord(a+.02,place); add(a,get("boom"),g*.15); add(a,get("S",1),g*.10); add(a,get("crash"),g*.045,.2); add(a,get("c",2),g*.085,-.2); add(a,get("bass",int(near(r,45)),.4),g*.10); [add(a,get("pa",int(near(c,m)),.1),g*.045,p) for c,m,p in zip(C,(60,64,69),(-.4,.4,0.))]
    for a,g,KS in fan:      # a fanfare: steps above middle C; trumpets and everybody sings
        for j,(b,ms,d) in enumerate(KS): [(add(a+b,get("tpt",int(60+m),round(d,2)),g*.060,(-.35,.35,0.)[i%3]),add(a+b,get("vo",int(60+m),round(d,2)),g*.055,(.35,-.35,0.)[i%3])) for i,m in enumerate(ms)]; add(a+b,get("bass",int(36+ms[0]%12+(12 if ms[0]%12<2 else 0)),round(min(d,.5),2)),g*.10); add(a+b,get("S",1),g*.09); add(a+b,get("c",j%3),g*.060)
    ir=np.random.default_rng(77).normal(size=(int(.7*SR),2)).astype(np.float32)*np.exp(-np.arange(int(.7*SR))/SR/.14)[:,None].astype(np.float32); ir=sosfilt(butter(2,(300/(SR/2),5200/(SR/2)),"band",output="sos"),ir,axis=0); ir/=np.sqrt((ir**2).sum(0)); w=np.stack([fftconvolve(x[:,i],ir[:,i])[:n] for i in(0,1)],1).astype(np.float32); return x+w*.16
DRUM["vo"]=(lambda m,d: voice_(m,d,"ah",5,.03),())
def save(f,y):
    import wave; w=wave.open(f,"wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes()); w.close()
if __name__=="__main__":
    P_=list(PL); z=4*BAR; F=[(0,1.)]; y=band(z*len(P_),dict(drums=F,bass=F,arp=F,lead=[(0,.8)],pad=[(0,.5)],think=[(0,0)],pulse=[(0,0)],open=F),lambda t:P_[min(len(P_)-1,int(t/z))],[])[:int(z*len(P_)*SR)]
    print("loudness of every place:",{p:round(20*math.log10(float(np.sqrt((y[int(i*z*SR):int((i+1)*z*SR)]**2).mean()))+1e-9),1) for i,p in enumerate(P_)}); e=np.abs(np.fft.rfft(y.mean(1)))**2; f=np.fft.rfftfreq(len(y),1/SR); print("energy:",{f"{a}-{b}":round(float(e[(f>=a)&(f<b)].sum()/e.sum()),3) for a,b in((20,120),(120,300),(300,800),(800,2000),(2000,5000),(5000,16000))})
    T=[]; a=.3
    for k in words.TUNE: T.append((k,a)); a+=words.notes(k)[1]+1.
    q=band(a+1,{},lambda t:"menu",T)
    print("songs:",{k:round(20*math.log10(float(np.sqrt((q[int(a*SR):int((a+words.notes(k)[1])*SR)]**2).mean()))+1e-9),1) for k,a in T}); save(sys.argv[1],np.tanh(np.concatenate([y,q])/np.sqrt((y**2).mean())*.12*2)/2)
