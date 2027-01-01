"""x20, the music: a detective's jazz trio (walking bass, brushes, vibraphone) in the hall, and in every room a tune from the country whose flag is the fake. The walk from door to door is the Promenade from "Pictures at an Exhibition" (Mussorgsky, 1874), each time played on the instrument of the next room. Everything is computed.
Old tunes: Mexican hat dance (19th century), Danish anthem (Kroyer, 1835), The Irish Washerwoman (traditional), Icelandic anthem (Sveinbjornsson, 1874), Turkish March (Mozart, 1783); the tango, the calypso, the punta and the quadrille are new.
python3 noir20.py OUT.wav : every tune one after the other"""
import sys,os,math; _h=os.path.dirname(os.path.abspath(__file__)); sys.path+=[_h+"/../"+k for k in("x14","x15","x16","x17","x18","x19")]
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
import swing14 as SW4
from swing14 import horn_,bass_,piano_,vibes_,ride_,chick_,snap_
from disco15 import string_,kick_,hat_
from quiz16 import organ_,pizz_,timp_
from hoedown17 import ks,chop_,fiddle_,fife_,stomp_,snare_
from chip18 import shake_,rim_,tom_,crash_,boom_
SR=48000; PI=math.pi
def hz(m): return 440*2**((m-69)/12)
def near(pc,m): return m+((pc-m+6)%12)-6
def bp(x,a,b): return sosfilt(butter(2,(a/(SR/2),b/(SR/2)),"band",output="sos"),x)
def lp(x,a): return sosfilt(butter(2,a/(SR/2),output="sos"),x,axis=0)
def tt(d): return np.arange(int(d*SR))/SR
def nz(n,s=0): return np.random.default_rng(s).normal(size=n)
# --- instruments -------------------------------------------------------------------------------------------------------------------
def acc_(m,d,trem=.07):
    """an accordion: two reeds that are not quite in tune, one an octave higher"""
    u=tt(d+.04); y=np.zeros(len(u))
    for dt,g in((-trem,1.),(trem,1.),(12.03,.45)): f=hz(m+dt); y+=g*sum(np.sin(math.tau*k*f*u+k*k)/k**.85 for k in range(1,int(min(18,6500/f))+1))
    return (bp(y,180,5200)*np.minimum(1,u/.022)*np.minimum(1,np.maximum(0,d+.03-u)/.03)).astype(np.float32)
def bando_(m,d):
    """a bandoneon: sharper start, nasal"""
    u=tt(d+.05); f=hz(m)*(1+.0025*np.sin(math.tau*5.2*u)*np.minimum(1,u/.3)); p=math.tau*np.cumsum(f)/SR; y=sum(np.sin(k*p+k*k*.7)*a for k,a in((1,.55),(2,1.),(3,.75),(4,.8),(5,.5),(6,.42),(7,.34),(8,.22),(9,.16),(10,.12),(12,.07)) if k*hz(m)<8000)+.6*sum(np.sin(k*p*2.004+k)/k for k in range(1,6)); return (bp(y,200,5600)*(.72+.5*np.exp(-u/.06))*np.minimum(1,u/.010)*np.minimum(1,np.maximum(0,d+.03-u)/.04)).astype(np.float32)
def pan_(m,d=.75):
    """a steel drum: the octave rings up a moment later than the note"""
    u=tt(d); f=hz(m)*(1+.006*np.exp(-u/.020)); p=math.tau*np.cumsum(f)/SR; y=np.sin(p)*np.exp(-u/.30)+.72*np.sin(2.003*p+.6)*np.exp(-u/.22)*np.minimum(1,u/.012)+.34*np.sin(3.01*p)*np.exp(-u/.10)+.22*np.sin(4.02*p)*np.exp(-u/.07)+.10*np.sin(6.2*p)*np.exp(-u/.03)+bp(nz(len(u),int(m)),1200,5200)*np.exp(-u/.004)*.30
    return (y*np.minimum(1,u/.0015)*np.minimum(1,(d-u)/.08).clip(0)).astype(np.float32)
def conch_(m,d):
    """somebody blows into a big shell"""
    u=tt(d+.12); f=hz(m)*(1-.07*np.exp(-u/.055))*(1+.004*np.sin(math.tau*4.6*u)); p=math.tau*np.cumsum(f)/SR; y=sum(np.sin(k*p+k)*a for k,a in((1,1.),(2,.62),(3,.40),(4,.20),(5,.12),(6,.07)))+bp(nz(len(u),9),300,1500)*.16; return (lp(y,1700)*np.minimum(1,u/.075)*np.minimum(1,np.maximum(0,d+.1-u)/.12)).astype(np.float32)
def skin_(k="lo"):
    """a hand drum: lo = the palm in the middle, op = open, sl = slap"""
    u=tt(.42); f,t,n,a=dict(lo=(74,.16,.25,26),op=(168,.11,.35,40),hi=(236,.085,.45,55),sl=(330,.045,1.3,70))[k]; return ((np.sin(math.tau*(f*u+a*.02*(1-np.exp(-u/.02))))+.38*np.sin(math.tau*1.59*f*u)*np.exp(-u/.05))*np.exp(-u/t)+bp(nz(len(u),int(f)),500,4200)*np.exp(-u/.010)*n*.6).astype(np.float32)
def scrape_(d=.11,up=1): u=tt(d); r=np.sin(math.tau*(150+60*up*u/d)*u)>.55; return (bp(nz(len(u),31)*r,1700,9000)*np.sin(np.pi*u/d)**.7).astype(np.float32)
def boum_(m=38): u=tt(.34); f=hz(m)*(1+.25*np.exp(-u/.035)); p=math.tau*np.cumsum(f)/SR; return ((np.sin(p)+.45*np.sin(2*p)+.20*np.sin(3*p))*np.exp(-u/.14)*np.minimum(1,u/.008)+bp(nz(len(u),12),120,700)*np.exp(-u/.03)*.35).astype(np.float32)
def bodh_(a=1): u=tt(.30); f=(86 if a else 118); return ((np.sin(math.tau*(f*u+30*.03*(1-np.exp(-u/.03))))+.4*np.sin(math.tau*1.58*f*u)*np.exp(-u/.04))*np.exp(-u/(.13 if a else .075))+bp(nz(len(u),13),300,2600)*np.exp(-u/.006)*.5).astype(np.float32)
def cym_(d=.9): u=tt(d); rg=np.random.default_rng(6); return ((bp(rg.normal(size=len(u)),3200,13000)*np.exp(-u/.22)*.7+sum(np.sin(math.tau*f*u)*np.exp(-u/.25) for f in rg.uniform(2400,9500,16))/18)*np.minimum(1,u/.002)).astype(np.float32)
def tria_(): u=tt(.8); return (sum(np.sin(math.tau*f*u+f)*a for f,a in((4180,1.),(5320,.6),(7110,.5),(9400,.3)))*np.exp(-u/.22)*np.minimum(1,u/.001)).astype(np.float32)
def cast_(): u=tt(.07); return (bp(nz(len(u),17),1300,4200)*np.exp(-u/.009)+np.sin(math.tau*1480*u)*np.exp(-u/.008)*.8).astype(np.float32)
def choir_(m,d):
    u=tt(d+.15); y=np.zeros(len(u)); rg=np.random.default_rng(int(m))
    for i in range(4):
        f0=hz(m)*(1+rg.uniform(-.004,.004)); f=f0*(1+.005*np.sin(math.tau*rg.uniform(4.8,5.8)*u+rg.uniform(0,6))); p=math.tau*np.cumsum(f)/SR
        for k in range(1,int(min(22,4200/f0))+1): F=k*f0; a=sum(g/(1+((F-c)/w)**2) for c,g,w in((560,1.,160),(980,.7,170),(2600,.16,260))); y+=a*np.sin(k*p+rg.uniform(0,6))
    return (y*np.minimum(1,u/.10)*np.minimum(1,np.maximum(0,d+.14-u)/.14)).astype(np.float32)
def swish_(d=.42): u=tt(d); return (bp(nz(len(u),8),2200,8200)*np.sin(np.pi*u/d)**1.4).astype(np.float32)
def unit(y):
    k=int(.05*SR); e=np.convolve(np.pad(y.astype(np.float64),(0,k))**2,np.ones(k)/k,"valid") if len(y)<8*k else np.array([(y[i:i+k]**2).mean() for i in range(0,len(y)-k,k//4)]); return (y/max(1e-6,math.sqrt(float(e.max())))).astype(np.float32)
I20=dict(acc=acc_,bando=bando_,pan=lambda m,d: pan_(m,.75),pan_l=lambda m,d: pan_(m,1.1),conch=conch_,tpt=lambda m,d: horn_(m,d+.05,False,int(m)%5),str=string_,choir=choir_,org=organ_,pizz=lambda m,d: pizz_(m),gtr=lambda m,d: chop_((m,),m%3),fid=lambda m,d: fiddle_(m,d),fife=fife_,bass=lambda m,d: bass_(m,max(.2,d)),piano=piano_,vib=lambda m,d: vibes_(m,max(.5,d)),stac=lambda m,d: string_(m,max(.12,d))+.35*pizz_(m,max(.12,d))[:len(string_(m,max(.12,d)))])
D20_=dict(k=kick_,S=stomp_,h=hat_,q=shake_,r=rim_,t=lambda: tom_(98.),s=snare_,crash=crash_,boom=boom_,timp=lambda m=38: timp_(m),lo=lambda: skin_("lo"),op=lambda: skin_("op"),hi=lambda: skin_("hi"),sl=lambda: skin_("sl"),scr=scrape_,scr2=lambda: scrape_(.07,-1),boum=boum_,bo1=lambda: bodh_(1),bo0=lambda: bodh_(0),cym=cym_,tri=tria_,cas=cast_,snap=snap_,swish=swish_,ride=lambda a=0: ride_(a,3),chick=chick_)
MEMO={}
def get(nm,*a):
    if (nm,a) not in MEMO: MEMO[nm,a]=unit(I20[nm](int(a[0]),round(max(.06,a[1]),2))) if nm in I20 else unit(D20_[nm](*a))
    return MEMO[nm,a]
# --- how tunes are written ---------------------------------------------------------------------------------------------------------
N7=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def num(n): return N7[n[0]]+n.count("#")-n[1:].count("b")+12*(int(n[-1])+1)
def run(tx):
    """"A4:1.5" = note and beats, a note without a number lasts as long as the one before, - = silence: [(beat, note, length)], all beats"""
    b=0.; L=[]; d=1.
    for w in tx.split():
        if w=="|": continue
        n,_,q=w.partition(":"); d=float(q) if q else d
        if n!="-": L.append((round(b,4),num(n),d))
        b+=d
    return L,b
QU={"":(0,4,7),"m":(0,3,7),"7":(0,4,7,10),"m7":(0,3,7,10),"m6":(0,3,7,9),"d":(0,3,6)}
def cho(s):
    k=2 if len(s)>1 and s[1] in "#b" else 1; r=(N7[s[0]]+(s[1:2]=="#")-(s[1:2]=="b"))%12; return r,QU[s[k:]]
def low(r): m=near(r,40); return m+12 if m<37 else m
def abc(tx,key):
    """jig notation: letters with sharps from the key, one letter = one eighth; capital = octave of middle C"""
    L=[]; b=0; i=0; acc={}; tx=tx.replace(" ","")
    while i<len(tx):
        c=tx[i]
        if c=="|": acc={}; i+=1; continue
        s=None
        if c in "^_=": s={"^":1,"_":-1,"=":0}[c]; i+=1; c=tx[i]
        i+=1
        if c=="z": n=None
        else:
            o=5 if c.islower() else 4; 
            while i<len(tx) and tx[i] in ",'": o+=1 if tx[i]=="'" else -1; i+=1
            if s is not None: acc[c]=s
            n=N7[c.upper()]+12*(o+1)+acc.get(c,1 if c.upper() in key else 0)
        d=1
        if i<len(tx) and tx[i].isdigit(): d=int(tx[i]); i+=1
        if n is not None: L.append((b,n,d))
        b+=d
    return L,b
# every tune returns (events, length): event = (second, instrument, arguments, loudness, left…right)
def hat(e=.162):
    """Mexico: trumpets in thirds, guitars"""
    N,B=abc("d^c|d=B_B=BGF|GD2zB,C|DEFGAB|cA2zcB|cA_A=AF=F|FD2zdc|dedcBA|G2","F"); O=[]; CH="G G G D7 D7 D7 D7 G".split()
    for b,m,d in N: O+=[(b*e,"tpt",(m,d*e*.9),.105,-.15),(b*e,"tpt",(m-(3 if m%12 in(2,9,0,5) else 4),d*e*.9),.045,.35),(b*e,"fid",(m+12,d*e*.9),.022,-.4)]
    for j,k in enumerate(CH):
        r,q=cho(k); R=low(r); a=(2+6*j)*e
        for h,m in((0,R),(3,R+(7 if R<43 else -5))): O+=[(a+h*e,"pizz",(m,.3),.105,0.),(a+h*e,"k",(),.040,0.)] if not(j==7 and h==3) else []
        for h in((1,2,4,5) if j<7 else ()): O+=[(a+h*e+.006*i,"gtr",(near((r+z)%12,62+4*i),.1),.030,(-.3,0.,.3)[i%3]) for i,z in enumerate(q[:3])]; O+=[(a+h*e,"q",(),.016,.3)]
    return O,(2+6*7+2)*e
def tango(q=.395):
    """Argentina: bandoneon, strings, piano"""
    N,B=run("A4:.5 C5 E5:1 D#5:.5 E5 C5:1 | A4:.5 C5 E5:1 F5:.5 E5 C5:1 | B4:.5 D5 G#5:1 F5:.5 E5 D5:1 | B4:.5 D5 F5:1 E5:.5 D5 B4:1 | D5:.5 F5 A5:1 G5:.5 F5 E5 D5 | C5:.5 E5 A5:1 G5:.5 F5 E5 C5 | B4:.5 C5 D5 E5 F5 E5 D5 B4 | A4:1 E5:.5 - A4:1 -"); CH="Am Am E7 E7 Dm Am E7 Am".split(); O=[]
    for b,m,d in N: O+=[(b*q,"bando",(m,d*q*(.92 if d>.6 else .70)),.100,-.12),(b*q,"bando",(m-12,d*q*.7),.030,-.3)]
    for j,k in enumerate(CH):
        r,c=cho(k); R=low(r); a=4*j*q; F=R+(7 if R<43 else -5); last=j==7
        for h in((0,1,2,3) if j not in(4,5,6) else (0,1.5,3)) if not last else (0,1,2): O+=[(a+h*q,"bass",(R if h in(0,2,1.5) else F,.22),.100,0.)]+[(a+h*q,"stac",(near((r+z)%12,(57,62,66)[i%3]),.13),.034,(.35,.1,-.2)[i%3]) for i,z in enumerate(c[:3])]+[(a+h*q,"piano",(near((r+c[1])%12,52),.12),.028,.2)]
        if not last: O+=[(a+3.75*q,"str",(near(r,57)-1,.10),.020,.3),(a+2*q,"str",(near((r+c[2])%12,79),1.9*q),.016,.45)]; O+=[(a+h*q,"cas",(),.018,.35) for h in(1.5,1.75,2,3,3.5)]
    return O,(4*7+2.6)*q
def calypso(q=.357):
    """Trinidad and Tobago: steel drums"""
    N,B=run("E5:.5 G5 - G5 A5 G5 E5 C5 | F5:.5 A5 - A5 C6 A5 F5:1 | D5:.5 F5 - F5 G5 F5 D5 B4 | C5:.5 E5 G5:1 E5:.5 D5 C5:1 | G5:.5 G5 - E5 G5 A5 G5:1 | A5:.5 A5 - F5 A5 C6 A5:1 | B5:.5 A5 G5 F5 E5 D5 C5 B4 | C5:.5 E5 G5 C6:1.5 -:1"); CH="C F G7 C C F G7 C".split(); SC=(0,2,4,5,7,9,11); O=[]
    def th(m): k=m%12; return m-((k-SC[(SC.index(k)-2)%7])%12) if k in SC else m-4
    for b,m,d in N:
        O+=[(b*q,"pan",(m,.7),.155,-.1),(b*q,"pan",(th(m),.7),.040,.25)]
        if d>=1: O+=[((b+.5+.25*i)*q*1.,"pan",(m,.7),.040,-.1) for i in range(int(d*4)-3)]
    for j,k in enumerate(CH):
        r,c=cho(k); R=low(r); a=4*j*q
        for h,m in((0,R),(1.5,R+(7 if R<43 else -5)),(3,R)): O+=[(a+h*q,"bass",(m,.3),.105,0.)]
        for h in(.5,1,2,2.5,3.5): O+=[(a+h*q,"pan",(near((r+z)%12,(55,60,64)[i%3]),.7),.017,(-.4,0.,.4)[i%3]) for i,z in enumerate(c[:3])]
        O+=[(a+h*.5*q,"q",(),.022 if h%2 else .013,.3) for h in range(8)]; O+=[(a+h*q,"tri",(),.012 if h%1 else .018,-.4) for h in(0,.75,1,1.75,2,2.5,3,3.5)]; O+=[(a+h*q,"k",(),.065,0.) for h in(0,2)]; O+=[(a+h*q,g,(),.040,.2) for h,g in((1,"op"),(1.5,"op"),(3,"hi"),(3.5,"op"))]
    return O,(4*7+3)*q
def punta(L=15.6):
    """Honduras: two drums, rattles and the shell of a sea snail"""
    b=.40; O=[]; n=int(L/b); rg=np.random.default_rng(5); CALL=[(0,57,1.3),(4,57,.5),(5,62,1.5),(8,57,.5),(8.75,57,.5),(9.5,62,2.),(13,64,.5),(13.75,62,.5),(14.5,57,1.8),(18,57,.5),(19,62,1.5),(22,64,.5),(22.75,62,.5),(23.5,57,2.),(27,57,.5),(27.75,57,.5),(28.5,62,2.4),(32,64,.5),(32.75,62,.5),(33.5,57,2.4)]
    for i in range(n):
        a=i*b; O+=[(a,"lo",(),.080,0.),(a+b*.5,"op",(),.060,-.15),(a+b*.75,"op",(),.050,-.15),(a,"k",(),.030,0.)]; O+=[(a+b*.25*h,"q",(),(.042,.020,.030,.020)[h],(.35,-.35)[h%2]) for h in range(4)]
        if i>=2: O+=[(a+b*h,("sl" if rg.random()<.4 else "hi"),(),float(rg.uniform(.060,.105)),.28) for h in(1/3,2/3,0,.5) if rg.random()<(.62 if i%4 else .9)]
        if i%8==7: O+=[(a+b*h/6,"hi" if h%2 else "sl",(),.050+.006*h,.28) for h in range(6)]
    O+=[(x*b,"conch",(m,d*b),.105,-.2) for x,m,d in CALL if x*b<L-.8]; return [z for z in O if z[0]<L-.05],L
DK="D4:.5 | A4:1.5 A4:.5 F#4:1 D4:1 | B4:3 -:.5 D4:.5 | D5:1.5 D5:.5 C#5:1 B4:1 | B4:1 A4:1 -:1 A4:1 | C#4:1.5 C#4:.5 D4:1 E4:1 | F#4:1 G#4:1 A4:1 B4:1 | A4:2 G#4:2 | A4:3"
def auto(N,B,pool,step,first=0.):
    """the chord of every half bar: the one that holds most of the melody"""
    O=[]; b=first
    while b<B-1e-6:
        W=[(m%12,min(B,x+d,b+step)-max(x,b)) for x,m,d in N if x<b+step and x+d>b]; O.append((b,max(pool,key=lambda k: sum(w for p,w in W if (p-cho(k)[0])%12 in cho(k)[1])-.04*pool.index(k)))); b+=step
    return O
def dannebrog(q=.445):
    """Denmark: its anthem, brass and strings"""
    N,B=run(DK); O=[]; CH=[(.5,"D"),(4.5,"G"),(8.5,"Bm"),(10.5,"Em"),(12.5,"D"),(16.5,"A7"),(18.5,"D"),(20.5,"D"),(21.5,"E7"),(22.5,"A"),(24.5,"D"),(26.5,"E7"),(28.5,"A")]
    for b,m,d in N: O+=[(b*q,"tpt",(m,d*q*.95),.090,-.15),(b*q,"str",(m+12,d*q),.034,.3),(b*q,"str",(m,d*q),.030,-.4)]
    for (b,k),(e,_) in zip(CH,CH[1:]+[(31.5,"")]): r,c=cho(k); R=low(r); O+=[(b*q,"str",(R,(e-b)*q*.97),.040,0.),(b*q,"bass",(R,.5),.060,0.)]+[(b*q,"tpt",(near((r+z)%12,(55,59,62)[i%3]),(e-b)*q*.95),.022,(.45,-.35,.2)[i%3]) for i,z in enumerate(c[:3])]; O+=[(b*q,"timp",(int(near(r,40)),),.060,.1)]
    O+=[((.5+i)*q,"s",(),.018 if i%4 else .028,.2) for i in range(31)]; return O,31.4*q
JIG="dc|BGGDGG|BGBdcB|cAAEAA|cAcedc|BGGDGG|BGBdcB|cBcAdc|BGGGdc|BGGDGG|BGBBAG|AFFDFF|AFAAGF|EGGDGG|CGGB,GG|cBcAdc|BGGG2"
def jig(e=.1655):
    """Ireland: The Irish Washerwoman, fiddle, whistle, frame drum"""
    N,B=abc(JIG,"F"); CH="G G Am D7 G G D7 G G G D7 D7 C G D7 G".split(); O=[]
    for b,m,d in N: O+=[(b*e,"fid",(m,d*e*.92),.100 if (b-2)%3==0 else .084,-.12)]; O+=[(b*e,"fife",(m+12,d*e*.85),.040,.3)] if b>=50 else []
    for j,k in enumerate(CH):
        r,c=cho(k); R=low(r); a=(2+6*j)*e
        for h in(0,3): O+=[(a+h*e,"bass",(R if h==0 else R+(7 if R<43 else -5),.22),.090,0.)]+[(a+h*e,"acc",(near((r+z)%12,(60,64,67)[i%3]),.16),.020,(.4,.1,-.3)[i%3]) for i,z in enumerate(c[:3])]
        O+=[(a+h*e,"bo1" if h in(0,3) else "bo0",(),(.080,.030,.050,.070,.030,.055)[h],.1) for h in range(6)]
        for h in(2,5): O+=[(a+h*e+.005*i,"gtr",(near((r+z)%12,62+4*i),.1),.020,(-.3,0.,.3)[i%3]) for i,z in enumerate(c[:3])]
        j>=8 and O.extend([(a+h*e,"r",(),.018,.35) for h in(0,2,3,5)])
    return O,B*e
def jing(q=.495):
    """Dominica: accordion, scraper, the boom pipe and a small drum"""
    N,B=run("E5:.5 G5 E5 C5 | E5:.5 G5 C6:1 | B5:.5 A5 G5 F5 | E5:.5 D5 C5:1 | E5:.5 G5 E5 C5 | F5:.5 A5 C6:1 | B5:.5 G5 A5 B5 | C6:1 -:1 | A5:.5 C6 A5 F5 | G5:.5 C6 G5 E5 | F5:.5 D5 G5 F5 | E5:.5 G5 C5:1 | A5:.5 C6 A5 F5 | G5:.5 C6 G5 E5 | D5:.5 G5 F5 D5 | C5:1 C6:.5 -"); CH="C C G7 C C F G7 C F C G7 C F C G7 C".split(); O=[]
    for b,m,d in N:
        O+=[(b*q,"acc",(m,d*q*.86),.100,-.12),(b*q,"acc",(m-(3 if m%12 in(2,9,11,4) else 4),d*q*.8),.030,.25)]
        if d<=.5 and int(b*2)%4==1: O+=[((b+.25)*q,"acc",(m+2 if m%12 in(0,2,5,7,9) else m+1,.09),.050,-.12)]
    for j,k in enumerate(CH):
        r,c=cho(k); R=low(r); a=2*j*q; F=R+(7 if R<43 else -5)
        O+=[(a,"boum",(R,),.115,0.),(a+.75*q,"boum",(R,),.060,0.),(a+q,"boum",(F,),.105,0.),(a+1.5*q,"boum",(F,),.070,0.)]; O+=[(a+h*.25*q,"scr" if h%4 in(0,) else "scr2",(),(.034,.012,.026,.018)[h%4],.32) for h in range(8)]; O+=[(a+h*q,g,(),v,-.25) for h,g,v in((0,"op",.050),(.5,"hi",.040),(.75,"hi",.028),(1,"op",.050),(1.5,"sl",.050))]
        for h in(.5,1.5): O+=[(a+h*q,"acc",(near((r+z)%12,(60,64,67)[i%3]),.11),.018,(.4,.1,-.3)[i%3]) for i,z in enumerate(c[:3])]
    return O,(2*15+1.6)*q
IS="Bb3:1 | Eb4:1 F4:1 G4:1 -:.5 F4:.5 | Eb4:1 F4:1 D4:1 -:.5 Bb4:.5 | C5:.5 D5:.5 Eb5:.5 Bb4:.5 Ab4:1 G4:.5 Eb4:.5 | G4:.5 F4:.5 Eb4:.5 F4:.5 G4:1 -:.5 Bb4:.5 | Bb4:1 Ab4:.5 G4:.5 G4:1 F4:.5 Eb4:.5 | D4:.5 Eb4:.5 F4:.5 G4:.5 Ab4:.5 -:.5 F5:.5 Eb5:.5 | D5:1 C5:.5 Bb4:.5 F4:1 Bb4:.5 A4:.5 | Bb4:2"
def island(q=.625):
    """Iceland: its anthem, a choir and strings"""
    N,B=run(IS); CH=auto(N,B,["Eb","Bb","Ab","Cm","Fm","Gm"],1.,1.); O=[]
    for b,m,d in N: O+=[(b*q,"choir",(m,d*q),.095,-.1),(b*q,"str",(m+12,d*q),.040,.3),(b*q,"str",(m,d*q),.030,-.35)]
    O+=[(0,"str",(46,q),.030,0.)]
    for b,k in CH: r,c=cho(k); R=low(r); O+=[(b*q,"str",(R,q*.98),.045,0.),(b*q,"bass",(R,.5),.060,0.)]+[(b*q,"org",(near((r+z)%12,(55,58,62)[i%3]),q*.97),.014,(.4,-.4,.1)[i%3]) for i,z in enumerate(c[:3])]
    O+=[((1+4*i)*q,"timp",(39,),.050,.1) for i in range(8)]+[((29+.25*i)*q,"timp",(39,),.014+.004*i,.1) for i in range(12)]+[(1*q,"cym",(),.010,.3),(17*q,"cym",(),.022,.3),(33*q-2*q,"cym",(),.030,.3)]; return O,B*q
TA="B4:.25 A4 G#4 A4 | C5:.5 -:.5 D5:.25 C5 B4 C5 | E5:.5 -:.5 F5:.25 E5 D#5 E5 | B5:.25 A5 G#5 A5 B5 A5 G#5 A5 | "
MARCH=TA+"C6:1 A5:.5 C6:.5 | B5:.5 A5 G5 A5 | B5:.5 A5 G5 A5 | B5:.5 A5 G5 F#5 | E5:1 E5:.5 F5 | G5:.5 G5 A5:.25 G5 F5 E5 | D5:1 E5:.5 F5 | G5:.5 G5 A5:.25 G5 F5 E5 | D5:1 C5:.5 D5 | E5:.5 E5 F5:.25 E5 D5 C5 | B4:1 C5:.5 D5 | E5:.5 E5 F5:.25 E5 D5 C5 | B4:1 "+TA+"C6:1 A5:.5 B5 | C6:.5 B5 A5 G#5 | A5:.5 E5 F5 D5 | C5:1 B4:1 | A4:1 "
REF="A5:.5 B5 | C#6:1 A5:.5 B5 | C#6:.5 B5 A5 G#5 | F#5:.5 G#5 A5 B5 | G#5:.5 E5 A5 B5 | C#6:1 A5:.5 B5 | C#6:.5 B5 A5 G#5 | F#5:.5 B5 G#5 E5 | A5:1 "
def march(T=34.4,acc=1.52):
    """Turkiye: Mozart's Turkish March, faster and faster, with the big drum and the cymbals of a janissary band at the end"""
    N,B=run(MARCH+REF+REF+"A5:1"); W=1/np.linspace(1.,acc,2001); G_=np.concatenate([[0],np.cumsum((W[1:]+W[:-1])/2)]); G_=G_/G_[-1]*T; tm=lambda b: float(np.interp(b/B*2000,np.arange(2001),G_)); O=[]
    CH=[(1,"Am"),(3,"Am"),(5,"Am"),(7,"Am"),(9,"Am"),(11,"Em"),(13,"Em"),(14,"B7"),(15,"Em"),(17,"C"),(19,"G"),(21,"C"),(23,"G"),(25,"Am"),(27,"E"),(29,"Am"),(31,"E"),(33,"Am"),(35,"Am"),(37,"Am"),(39,"Am"),(41,"Am"),(42,"E7"),(43,"Am"),(44,"Dm"),(45,"Am"),(46,"E7"),(47,"Am")]
    for h in(49,65): CH+=[(h,"A"),(h+2,"A"),(h+3,"E"),(h+4,"D"),(h+6,"E"),(h+8,"A"),(h+10,"A"),(h+11,"E"),(h+12,"D"),(h+13,"E7"),(h+14,"A")]
    at=lambda b: [k for x,k in CH if x<=b+1e-6][-1]
    for b,m,d in N:
        a=tm(b); z=tm(b+d)-a; f=b>=48; O+=[(a,"piano",(m,z*.92),.100,-.1),(a,"fife",(m+12 if m<84 else m,z*.85),.034 if not f else .060,.3)]; O+=[(a,"piano",(m-12,z*.92),.075,-.1),(a,"tpt",(m-12,z*.85),.045,.2)] if f else []
    for i in range(1,int(B)):
        a=tm(i); h=tm(i+.5); r,c=cho(at(i)); R=low(r); f=i>=48; odd=i%2==1; O+=[(a,"stac",(R,.14),.085 if odd else .05,0.)]
        for q in(a,h) if not odd else (h,): O+=[(q,"stac",(near((r+z)%12,(57,60,64)[j%3]),.11),.026,(.35,0.,-.35)[j%3]) for j,z in enumerate(c[:3])]
        if i>=32 or odd: O+=[(a,"k",(),(.05 if i<32 else .075 if i<48 else .115)*(1. if odd else .6),0.)]
        if i>=16: O+=[(a,"tri",(),.016,.4)]
        if i>=32: O+=[(a,"cym",(),.014 if not f else .030,.25)] if odd else [(a,"s",(),.030 if not f else .050,.1),(h,"s",(),.020 if not f else .034,.1)]
    O+=[(tm(B-1),"crash",(),.045,.2)]; return O,T
ROOMS20={1:hat,2:tango,3:calypso,4:punta,5:dannebrog,6:jig,7:jing,8:island,9:march}
SOLO={1:"tpt",2:"bando",3:"pan",4:"conch",5:"str",6:"fid",7:"acc",8:"choir",9:"fife"}
BED={1:"pizz",2:"bass",3:"bass",4:"lo",5:"timp",6:"acc",7:"boum",8:"org",9:"stac"}
def prom(n,T=1.95,tail=True):
    """the walk to room n: six notes of the Promenade"""
    N,B=run("G4:1 F4 Bb4 C5:.5 F5 D5:1"); q=T/B; O=[]; up=12 if n in(3,9,6) else 0; H=["Gm","F","Bb","F","Bb"]
    for b,m,d in N: O+=[(b*q,SOLO[n],(m+up,d*q*.95),.105,-.1),(b*q,"tpt",(m,d*q*.95),.030,.2)]
    for i,k in enumerate(H): r,c=cho(k); O+=[(i*q,"pizz",(low(r),.3),.085,0.)]+[(i*q,"stac",(near((r+z)%12,(55,58,62)[j]),.18),.018,(.3,0.,-.3)[j]) for j,z in enumerate(c[:3])]+[(i*q,"S",(),.034,0.)]
    return O,T
WALK=[(38,41,43,44),(45,43,41,40),(38,36,35,34),(33,37,40,43)]; WAL2=[(43,46,50,49),(48,46,43,44),(45,49,52,51),(50,48,45,44)]
LICK=[[(0,74,1.),(1.67,77,.5),(2,76,.5),(2.67,74,.4),(3,69,1.2)],[(1,68,.5),(1.67,69,.6),(3,72,.5),(3.67,70,.6)],[(0,69,.6),(.67,72,.5),(1,74,1.2),(3,77,.4),(3.67,76,.5)],[(0,73,1.),(1.67,70,.5),(2,69,.6),(3.67,65,.4)]]
def noir(T,q=.50,k0=0):
    """the detective's trio: T seconds"""
    O=[]; i=0
    while i*q<T-.02:
        j,h=divmod(i,4); s=(k0+j)%8; a=i*q; B4=(WALK if s<4 else WAL2)[s%4]; O+=[(a,"bass",(B4[h],q*1.02),.110,0.)]
        if h in(1,3): O+=[(a,"chick",(),.018,.3),(a,"snap",(),.030,-.35)]
        O+=[(a,"ride",(h%2,),.016,.35),(a,"swish",(),.014,-.2)]; h in(1,3) and O.append((a+q*.667,"ride",(0,),.011,.35))
        if h==0: O+=[(a+b*q,"vib",(m+(0 if s<4 else 5),d),.058,.25) for b,m,d in LICK[(s*3+k0)%4] if a+b*q<T]; r,c=((2,(0,3,9)),(2,(0,3,9)),(10,(0,4,9)),(9,(4,7,10)),(7,(0,3,9)),(0,(4,7,10)),(5,(0,4,9)),(9,(4,7,10)))[s]; O+=[(a+b*q,"piano",(near((r+z)%12,(53,57,60)[u]),.14),.020,(.1,.3,.45)[u]) for b in((1.667,) if s%2 else (.667,3.)) for u,z in enumerate(c)]
        i+=1
    return O,T
BR=[[(0,62,.3),(.667,65,.25),(1,69,.5),(2.667,68,.25),(3,69,.5)],[(.667,65,.25),(1,69,.3),(1.667,72,.5),(3,69,.3)],[(0,70,.3),(.667,69,.25),(1,67,.3),(1.667,65,.6),(3,62,.4)],[(0,61,.5),(1,64,.3),(1.667,67,.3),(2,70,.3),(2.667,69,.8)]]
def brass(T,q=.50,k0=0,g=.060):
    """three horns over the trio"""
    O=[]
    for j in range(int(T/q/4)+1):
        for b,m,d in BR[(k0+j)%4]:
            a=(4*j+b)*q
            if a<T-.1: O+=[(a,"tpt",(m+u,d*q*1.6),g*v,p) for u,v,p in((0,1.,-.2),(-5 if (m%12) in(9,2,4) else -3,.55,.35),(-12,.6,.1))]
    for i in range(int(T/q)): O+=[(i*q,"k",(),.055 if i%2==0 else .030,0.)]+([(i*q,"s",(),.034,.15)] if i%2 else [])
    return O,T
def sting(k=0):
    """da-da-DAAA: brass and timpani"""
    return [(0.,"tpt",(62,.14),.060,-.2),(0.,"tpt",(50,.14),.060,.2),(.16,"tpt",(62,.14),.060,-.2),(.16,"tpt",(50,.14),.060,.2)]+[(.32,"tpt",(m,1.1),.070,p) for m,p in((50,0.),(57,.3),(62,-.3),(65,.1),(68 if k==0 else 69,-.1))]+[(.32,"timp",(38,),.13,0.),(.32,"cym",(),.030,.2),(.32,"bass",(38,1.),.12,0.)]
def cut(E,a,b):
    """the part of a tune between the seconds a and b; long notes end at b"""
    O=[]
    for t,i,ar,g,p in E:
        if a-1e-6<=t<b-.03: O.append((t-a,i,(ar[0],round(min(ar[1],b-t-.02),3)) if i in I20 else ar,g,p))
    return O
# the nine tunes again, 1.2 seconds each: (tune with its own tempo, first second)
def snips(L=1.2):
    F={1:hat(L/8),2:tango(L/4),3:calypso(L/4),4:punta(8.),5:dannebrog(L/3.5),6:jig(L/8),7:jing(L/4),8:island(L/4),9:march(.30*81,1.)}; return {n:cut(f[0],0.,L) for n,f in F.items()}
def render(total,lanes):
    """lanes: [(events with absolute seconds, [(second, loudness)…])]: sum with a small room"""
    n=int(total*SR)+2*SR; X=np.zeros((n,2),np.float32)
    for E,V in lanes:
        x=np.zeros((n,2),np.float32)
        for t,ins,a,g,p in E:
            i=int(round(t*SR)); 
            if not 0<=i<n: continue
            y=get(ins,*a); m=min(len(y),n-i); x[i:i+m,0]+=y[:m]*g*math.sqrt((1-p)/2)*1.414; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+p)/2)*1.414
        X+=x*np.interp(np.arange(n)/SR,[a for a,_ in V],[v for _,v in V]).astype(np.float32)[:,None]
    ir=np.random.default_rng(77).normal(size=(int(1.1*SR),2)).astype(np.float32)*np.exp(-np.arange(int(1.1*SR))/SR/.24)[:,None].astype(np.float32); ir=sosfilt(butter(2,(260/(SR/2),4800/(SR/2)),"band",output="sos"),ir,axis=0); ir/=np.sqrt((ir**2).sum(0)); w=np.stack([fftconvolve(X[:,i],ir[:,i])[:n] for i in(0,1)],1).astype(np.float32); return X+w*.20
def save(f,y):
    import wave; w=wave.open(f,"wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes()); w.close()
if __name__=="__main__":
    t=0.; E=[]; M=[]
    for n in range(1,10):
        for f in(lambda: prom(n),ROOMS20[n]): O,L=f(); E+=[(t+z[0],*z[1:]) for z in O]; M.append((n,round(t,2),round(L,2))); t+=L+(.05 if f is not ROOMS20[n] else .5)
    O,L=noir(16.); E+=[(t+z[0],*z[1:]) for z in O]; M.append(("noir",round(t,2),L)); t+=L+1; y=render(t,[(E,[(0,1.)])]); print(M); r=float(np.sqrt((y**2).mean())); print("rms",round(r,4),"peak",round(float(abs(y).max()),3)); save(sys.argv[1],y*.09/r)
