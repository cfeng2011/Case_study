"""x21, the music: every box has a famous old tune that fits the place, it gets faster while the box fills and ends with its last note when nothing fits any more. All tunes are in the public domain, all arrangements are new and computed (instruments of x20/noir20.py plus mandolin, balalaika, celesta, kalimba, marimba, whistle).
Opening: Can-Can (Offenbach, 1858) | Italy: Neapolitan tarantella, Funiculi funicula (Denza, 1880) | Texas: The Yellow Rose of Texas (1858) | Greenland: Dance of the Sugar Plum Fairy (Tchaikovsky, 1892) | race: Waltzing Matilda (1895), Yankee Doodle (18th century), William Tell (Rossini, 1829) | Russia: Korobeiniki (1861) | Africa: a new tune for kalimba, marimba and hand drums | rocket: Also sprach Zarathustra (Strauss, 1896) | Moon: Moonlight Sonata (Beethoven, 1801) | Atlantic: Drunken Sailor (shanty, before 1839) | Mars: Mars, the Bringer of War (Holst, 1916) | Pacific: In the Hall of the Mountain King (Grieg, 1875) | Bob: Toccata in D minor (Bach) | Earth: Ode to Joy (Beethoven, 1824)
python3 music21.py OUT.wav: every tune one after the other"""
import sys,os,math; HM=os.path.dirname(os.path.abspath(__file__)); sys.path.append(HM+"/../x20")
import numpy as np, noir20 as NP
from noir20 import run,abc,cho,low,near,hz,tt,nz,bp,lp,cut,render,SR,I20,D20_
from hoedown17 import ks,banjo_
from chip18 import sleigh_
PI=math.pi
# --- more instruments ------------------------------------------------------------------------------------------------------------------
def trem(m,d,rate,t60,b,pos,det=.0016,at=0.):
    """a plucked double string, struck again and again as long as the note lasts"""
    f=hz(m); n=int((d+.30)*SR); y=np.zeros(n); k=max(1,int(round(d*rate))) if d>.26 else 1; p=ks(f,.42,t60,b,pos,1)[:int(.42*SR)]+ks(f*(1+det),.42,t60,b,pos,2)[:int(.42*SR)]; p2=ks(f,.42,t60,b,pos+.05,3)[:int(.42*SR)]+ks(f*(1-det),.42,t60,b,pos,4)[:int(.42*SR)]
    for i in range(k): a=int(i/rate*SR) if k>1 else 0; z=(p if i%2==0 else p2)*(1. if i==0 else .62+.12*(i%2)); m_=min(len(z),n-a); y[a:a+m_]+=z[:m_]
    u=np.arange(n)/SR; return (bp(y,170,7500)*np.minimum(1,np.maximum(0,d+.26-u)/.22)).astype(np.float32)
def mando_(m,d): return trem(m,d,13.5,.34,.22,.12)
def bala_(m,d): return trem(m,d,11.,.24,.14,.20,.0022)
def cel_(m,d=.8): u=tt(1.0); f=hz(m); return ((np.sin(math.tau*f*u)*np.exp(-u/.34)+.30*np.sin(math.tau*4*f*u+.4)*np.exp(-u/.10)+.16*np.sin(math.tau*2.01*f*u)*np.exp(-u/.20)+.07*np.sin(math.tau*9.3*f*u)*np.exp(-u/.02))*np.minimum(1,u/.0015)*np.minimum(1,(1.-u)/.1)).astype(np.float32)
def kal_(m,d=.6): u=tt(.75); f=hz(m); return ((np.sin(math.tau*f*u)+.22*np.sin(math.tau*2*f*u)*np.exp(-u/.12))*np.exp(-u/.24)+.20*np.sin(math.tau*5.4*f*u)*np.exp(-u/.030)+bp(nz(len(u),int(m)),700,2600)*np.exp(-u/.006)*.35).astype(np.float32)*np.minimum(1,(.75-u)/.08).astype(np.float32)
def mrb_(m,d=.4): u=tt(.55); f=hz(m); return ((np.sin(math.tau*f*u)*np.exp(-u/.15)+.34*np.sin(math.tau*3.93*f*u)*np.exp(-u/.045)+.10*np.sin(math.tau*9.2*f*u)*np.exp(-u/.012))*np.minimum(1,u/.001)+bp(nz(len(u),7),300,1500)*np.exp(-u/.004)*.25).astype(np.float32)
def whis_(m,d): u=tt(d+.06); f=hz(m)*(1+.011*np.sin(math.tau*5.6*u)*np.minimum(1,u/.15))*(1-.05*np.exp(-u/.03)); p=math.tau*np.cumsum(f)/SR; return ((np.sin(p)+.05*np.sin(2*p)+bp(nz(len(u),5),hz(m)*.8,hz(m)*1.3)*.05)*np.minimum(1,u/.025)*np.minimum(1,np.maximum(0,d+.05-u)/.05)).astype(np.float32)
def leg_(m,d=.1): y=NP.string_(m,.10); u=np.arange(len(y))/SR; return (y*.8+bp(nz(len(y),9),500,3000)*np.exp(-u/.006)*.5+np.sin(math.tau*hz(m)*u)*np.exp(-u/.05)*.5).astype(np.float32)
def shiv_(m,d): y=NP.string_(m,d); u=np.arange(len(y))/SR; return (y*(.35+.65*np.abs(np.sin(PI*9.5*u)))).astype(np.float32)
I20.update(mando=mando_,bala=bala_,cel=cel_,kal=kal_,mrb=mrb_,whis=whis_,leg=leg_,shiv=shiv_,banjo=lambda m,d: banjo_(m,max(.3,min(.62,d))))
D20_.update(jin=sleigh_)
# --- the arranger ------------------------------------------------------------------------------------------------------------------------
def warp(B,T,acc=1.):
    """beat → second: B beats in T seconds, the tempo grows evenly by the factor acc"""
    W=1/np.linspace(1.,acc,2001); G=np.concatenate([[0],np.cumsum((W[1:]+W[:-1])/2)]); G=G/G[-1]*T; X=np.linspace(0,B,2001); return lambda b: float(np.interp(b,X,G)) if b<=B else T+(b-B)*float(G[-1]-G[-2])/(B/2000)
def har(tx,step=1.): L=tx.split(); return lambda b: L[int(b/step+1e-6)%len(L)]
def arr(N,B,H,T,acc,m,lead,pat,cen=(56,60,64)):
    """melody N + chords H → events. lead: [(instrument, shift, loudness, left…right, share of the length)] or a function of the beat; pat(bar, 0…1): [(beat in the bar, role, instrument, loudness, left…right, beats)], role b = root, f = fifth, c = chord, h = high chord, a number = that chord tone, d = drum"""
    tm=warp(B,T,acc); O=[]
    for b,n,d in N:
        if b>=B-1e-6: continue
        a=tm(b); z=max(.05,tm(min(B,b+d))-a)
        for ins,tr,g,p,l in (lead(b) if callable(lead) else lead): O.append((a,ins,(n+tr,max(.06,z*l)),g,p))
    for i in range(int(math.ceil(B/m-1e-9))):
        for h,role,ins,g,p,l in pat(i,i*m/B):
            b=i*m+h
            if b>=B-1e-6 or g<=0: continue
            a=tm(b); z=max(.05,(tm(min(B,b+l))-a)*.92)
            if role=="d": O.append((a,ins,(),g,p)); continue
            r,q=cho(H(b)); R=low(r)
            if role=="b": O.append((a,ins,(R,z),g,p))
            elif role=="o": O.append((a,ins,(R-12 if R>40 else R,z),g,p))
            elif role=="f": O.append((a,ins,(R+(7 if R<43 else -5),z),g,p))
            elif role in("c","h"): O+=[(a+.004*j,ins,(near((r+v)%12,cen[j]+(12 if role=="h" else 0)),z),g,max(-.9,min(.9,p+(.35,0.,-.35)[j]))) for j,v in enumerate(q[:3])]
            else: O.append((a,ins,(near((r+q[role%len(q)])%12,64+12*(role//len(q))),z),g,p))
    return O
def rep(f,n): return [x for i in range(n) for x in f(i)]
def hit(ch,top=None,g=1.,d=1.1,ins=("tpt","str")):
    """the last chord of a tune"""
    r,q=cho(ch); R=low(r); O=[(0.,"bass",(R,.9),.12*g,0.),(0.,"timp",(near(r,40),),.10*g,0.),(0.,"k",(),.10*g,0.),(0.,"crash",(),.045*g,.2)]
    for j,v in enumerate(q[:3]): O+=[(0.,ins[0],(near((r+v)%12,(58,62,67)[j]),d),.05*g,(.4,-.3,.1)[j]),(0.,ins[1],(near((r+v)%12,(70,74,79)[j]),d),.035*g,(-.4,.3,0.)[j])]
    if top: O.append((0.,ins[0],(top,d),.09*g,-.1))
    return O
# --- the tunes ------------------------------------------------------------------------------------------------------------------------------
def six(L): return [(b/3,n,d/3) for b,n,d in L]
def up(L,k): return [(b,n+k,d) for b,n,d in L]
CAN=run("C4:2 | D4:.5 F4 E4 D4 | G4:1 G4 | G4:.5 A4 E4 F4 | D4:1 D4 | D4:.5 F4 E4 D4 | C4 C5 B4 A4 | G4 F4 E4 D4 | C4:2 | D4:.5 F4 E4 D4 | G4:1 G4 | G4:.5 A4 E4 F4 | D4:1 D4 | D4:.5 F4 E4 D4 | C4:1 G4:1")[0]; CANH="D A7 D D A7 A7 D A7 D A7 D D A7 A7 D A7"
def cancan(T,acc=1.12,soft=False,B=30):
    N=up(CAN,14); H=har(CANH,2.)
    if soft: return arr(up(CAN,14),B,H,T,1.,2,[("pizz",0,.075,-.1,.5),("vib",0,.035,.2,.9)],lambda i,u: [(0,"b","bass",.085,0.,.5),(1,"f","bass",.070,0.,.5),(.5,"c","gtr",.022,.2,.2),(1.5,"c","gtr",.022,.2,.2),(.5,"d","chick",.014,.3,0),(1.5,"d","chick",.014,.3,0)])
    return arr(N,B,H,T,acc,2,[("tpt",0,.085,-.15,.85),("fid",0,.050,.3,.9),("fife",12,.045,.35,.8),("str",-12,.030,-.4,.9)],lambda i,u: [(0,"b","bass",.11,0.,.6),(1,"f","bass",.095,0.,.6),(.5,"c","stac",.030,.1,.3),(1.5,"c","stac",.030,.1,.3),(0,"d","k",.085,0.,0),(1,"d","k",.060,0.,0),(.5,"d","s",.045,.1,0),(1.5,"d","s",.045,.1,0),(0,"d","cym",.020 if i%2==0 else .0,.3,0)]+[(1.75,"d","s",.020,.1,0)])
TARA=six(abc("a2ae2e|a2ae2e|edef2f|fgfe3|efed2d|dedc2c|cdcB2d|c2BA3","")[0]); TARH="Am Am Dm Am Dm Am E7 Am"
def tarantella(T,q=.40):
    """as many whole bars as there is room for; the last one ends at T"""
    B=max(2,round(T/q/2)*2); N=[(b+16*i,n,d) for i in range(4) for b,n,d in TARA]; return arr(N,B,har(TARH,2.),T,1.,2,[("mando",0,.090,-.15,.9)],lambda i,u: [(0,"b","pizz",.095,0.,.5),(1,"f","pizz",.080,0.,.5)]+[(x,"c","gtr",.024,.25,.2) for x in(1/3,2/3,4/3,5/3)]+[(x/3,"d","q",(.022,.010,.014)[x%3],.35,0) for x in range(6)])
FUN=six(abc("f3ez2|f3ez2|g2fe2g|f6|f3ez2|g2fe2g|d2BB2B|B2BB2B|B2BB2B|B2BB2B|g6|g2ag2e|d2BB2c|d2cB2A","F")[0]); FUNH="D7 D7 D7 D7 D7 D7 G G G G C C G D7"
def funiculi(T,acc=1.5):
    def pat(i,u): s=1 if i>=6 else .7; return [(0,"b","bass",.11,0.,.5),(1,"f","bass",.095,0.,.5),(0,"d","k",.060*s,0.,0),(1,"d","k",.045*s,0.,0)]+[(x,"c","gtr",.030,.25,.2) for x in(1/3,2/3,4/3,5/3)]+[(x/3,"d","q",(.034,.014,.022)[x%3]*s,.35,0) for x in range(6)]+([(x,"c","acc",.016,-.3,.25) for x in(2/3,5/3)]+[(0,"d","cym",.022,.3,0),(1,"d","s",.030,.1,0)] if i>=6 else [])
    return arr(FUN,28,har(FUNH,2.),T,acc,2,lambda b: [("mando",0,.095,-.2,.95),("acc",-12,.055,.2,.9)]+([("tpt",0,.050,.1,.8),("choir",-12,.045,-.1,.95)] if b>=12 else []),pat)
YEL=run("F#4:.5 A4 A4:.75 A4:.25 | B4:.5 A4:1 G4:.5 | F#4:.5 A4 D5:.75 E5:.25 | F#5:1.5 A4:.5 | A4:.5 F#5 F#5:.75 F#5:.25 | F#5:.5 E5:1 D5:.5 | C#5:.5 D5 E5:.75 F#5:.25 | E5:1.5 A4:.25 G4 | F#4:.5 A4 A4:.75 A4:.25 | B4:.5 A4:1 G4:.5 | F#4:.5 A4 D5:.75 E5:.25 | F#5:1.5 B4:.5 | B4:.5 G5 G5:.75 G5:.25 | G5:.5 F#5:1 E5:.5 | D5:.5 A4 F#5:.75 E5:.25")[0]; YELH="D G D D D D A A7 D G D D G D A7"
def rose(T,acc=1.35,soft=False):
    roll=lambda g: [(x*.25,(2,0,1,2,3,0,1,2)[x],"banjo",g*(1.25 if x%4==0 else 1.),-.35,.5) for x in range(8)]
    if soft: B=max(2,round(T/.42/2)*2); return arr([(b,n+12,d) for b,n,d in YEL if b>=B-8],B,har("D D D A7",2.),T,1.,2,[("whis",0,.045,.1,.95)],lambda i,u: [(0,"b","pizz",.10,0.,.6),(1,"f","pizz",.08,0.,.6),(.5,"c","gtr",.028,.3,.2),(1.5,"c","gtr",.028,.3,.2)]+roll(.022))
    return arr(YEL,30,har(YELH,2.),T,acc,2,lambda b: [("fid",0,.095,-.1,.92)]+([("fid",-5 if False else 12,.040,.3,.9)] if b>=16 else []),lambda i,u: [(0,"b","bass",.115,0.,.6),(1,"f","bass",.10,0.,.6),(.5,"c","gtr",.045,.3,.2),(1.5,"c","gtr",.045,.3,.2),(0,"d","k",.070,0.,0),(.5,"d","s",.030,.1,0),(1.5,"d","s",.034,.1,0),(1,"d","k",.040,0.,0)]+[(x*.25,"d","s",.010,.1,0) for x in(1,3,5,7)]+roll(.042))
P1="-:.5 G6:.25 E6 G6:.5 F#6 | D#6:.5 E6 D6:.25 D6 D6:.5 | C#6:.25 C#6 C#6:.5 C6:.25 C6 C6:.5 | B5:.25 E6 C6 E6 B5:.5 -:.5 | -:.5 G5:.25 E5 G5:.5 F#5 | C6:.5 B5 G6:.25 G6 G6:.5 | F#6:.25 F#6 F#6:.5 E6:.25 E6 E6:.5 | D#6:.25 F#6 E6 F#6 D#6:.5 -:.5"
P2="-:.5 B5:.5 B5:.5 A5 | F#5:.5 G5 G#5:.25 G#5 G#5:.5 | G5:.25 G5 G5:.5 F#5:.25 F#5 F#5:.5 | -:.25 G5 - - -:1 | -:.5 C5:.5 C5 C5 | F#5:.5 G5 C#6:.25 C#6 C#6:.5 | D6:.25 D6 D6:.5 A#5:.25 A#5 A#5:.5 | B5:.25 - A#5 - B5:.5 -"
P3="-:.5 E5:.25 G5 E5:.5 E5 | C5:.5 C#5 F5:.25 F5 F5:.5 | E5:.25 E5 E5:.5 D#5:.25 D#5 D#5:.5 | E5:.25 B4 E5 C5 E5:.5 - | -:.5 E4:.25 G4 E4:.5 D#4 | A4:.5 G4 A#5:.25 A#5 A#5:.5 | G#5:.25 G#5 G#5:.5 F#5:.25 F#5 F#5:.5 | F#5:.25 D#5 F#5 F#4 F#5:.5 -"
def plum(T,acc=1.45,intro=False):
    if intro: B=max(2,round(T/.62/2)*2); return arr([],B,har("Em",2.),T,1.,2,[],lambda i,u: [(0,"b","pizz",.10,0.,.4),(.5,"c","pizz",.045,.2,.4),(1,"f","pizz",.08,0.,.4),(1.5,"c","pizz",.045,.2,.4),(.5,"d","jin",.012,.4,0),(1.5,"d","jin",.012,.4,0)])
    O=[]; 
    for tx,g,p in((P1,.120,-.05),(P2,.050,.25),(P3,.045,-.35)): O+=arr(run(tx)[0],16,har("Em"),T,acc,2,[("cel",0,g,p,1.)],lambda i,u: [])
    O+=arr(run("-:1.5 B3:.125 A3 G3 F#3 | -:6 -:1.5 B3:.125 A3 G3 A3")[0] and [(b,n,d) for b,n,d in [(7.5+.1*i,(59,57,55,54,52)[i],.2) for i in range(5)]+[(15.4+.12*i,(59,57,54,51,47)[i],.2) for i in range(5)]],16,har("Em"),T,acc,2,[("bando",-12,.050,.3,1.)],lambda i,u: [(0,"b","pizz",.11,0.,.4),(.5,"c","pizz",.050,.2,.4),(1,"f","pizz",.09,0.,.4),(1.5,"c","pizz",.050,.2,.4)]+[(x*.5,"d","jin",(.030,.016)[x%2]*(.6+.6*u),.4,0) for x in range(4)]+([(0,"d","k",.035,0.,0),(1,"d","tri",.012,-.4,0)] if i>=4 else [])); return O
MAT=run("G4:1 G4:.5 G4 G4:1 E4:1 | C5:1 C5:.5 C5 B4:1 A4:1 | G4:1 G4:.5 G4 A4:1 G4:.5 G4 | G4:1 F4:.5 E4 D4:1 G4")[0]; YAN=run("C5:1 C5 D5 E5 | C5 E5 D5 G4 | C5 C5 D5 E5 | C5:2 B4:2")[0]
def gallop(i,u,g=1.): return [(0,"b","bass",.10*g,0.,.5),(1,"f","bass",.085*g,0.,.5),(.5,"c","stac",.030*g,.1,.25),(1.5,"c","stac",.030*g,.1,.25),(0,"d","k",.070*g,0.,0),(1,"d","k",.050*g,0.,0)]+[(x+h,"d","r",.022*g*(1.3 if h==0 else 1.),.3,0) for x in(0,1) for h in(0,.5,.75)]
def matilda(q=.27,bars=2,g=1.): B=4*bars; return arr(MAT,B,har("C F C G7",4.),B*q,1.,4,[("acc",0,.10*g,-.45,.85),("acc",-12,.035*g,-.45,.8)],lambda i,u: [(x,"b" if x%2==0 else "f","pizz",.07*g,0.,.5) for x in range(4)]+[(x+.5,"c","gtr",.022*g,-.2,.2) for x in range(4)])
def yankee(q=.27,bars=2,g=1.): B=4*bars; return arr(YAN,B,har("C G7 C G7",4.),B*q,1.,4,[("fife",12,.085*g,.45,.8),("fid",0,.045*g,.45,.8)],lambda i,u: [(x,"b" if x%2==0 else "f","pizz",.07*g,0.,.5) for x in range(4)]+[(x*.5,"d","s",(.034,.014,.022,.014)[x%4]*g,.2,0) for x in range(8)])
GAL="G4:.25 G4 G4:.5 G4:.25 G4 G4:.5 G4:.25 G4 C5:.5 D5 E5"; GA2="G4:.25 G4 G4:.5 G4:.25 G4 G4:.5 C5:.25 E5 D5:.5 B4 G4"; GA4="C5:.25 E5 G5:1.25 F5:.25 E5 D5 C5:.5 E5 C5"; GAF="C5:.25 E5 G5:.5 F5:.25 E5 D5:.5 C5:.25 E5 C5:.5 G4:.5 G4:.5"
TELL=run(" ".join([GAL,GA2,GAL,GA4,GAL,GA2,GAF]))[0]; TELH="C C C G7 C C C G7 C C C G7 C G7"
def tell(T,acc=1.35): return arr(TELL,28,har(TELH,2.),T,acc,2,lambda b: [("tpt",0,.095,-.15,.75),("fid",12,.040,.3,.8)]+([("str",0,.040,-.4,.8),("fife",12,.035,.4,.7)] if b>=12 else []),lambda i,u: gallop(i,u,1.15)+[(.5,"d","s",.040,.1,0),(1.5,"d","s",.040,.1,0),(0,"d","cym",.026*(i%2==0),.3,0),(0,"d","timp",.045*(i%4==0),0.,0)])
KOR=run("E5:1 B4:.5 C5 D5:1 C5:.5 B4 | A4:1 A4:.5 C5 E5:1 D5:.5 C5 | B4:1.5 C5:.5 D5:1 E5 | C5:1 A4 A4:2 | -:.5 D5:1 F5:.5 A5:1 G5:.5 F5 | E5:1.5 C5:.5 E5:1 D5:.5 C5 | B4:1 B4:.5 C5 D5:1 E5 | C5:1 A4")[0]; KORH="E7 E7 Am Am E7 E7 Am Am Dm Dm Am Am E7 E7 Am Am"
def tetra(T,acc=1.8):
    def pat(i,u): s=.75+.5*u; return [(x,"b" if x%2==0 else "f","bass",.11,0.,.6) for x in range(4)]+[(x+.5,"c","acc",.026*s,.25,.3) for x in range(4)]+[(x,"d","k",.060*s*(1.2 if x%2==0 else .8),0.,0) for x in range(4)]+[(x+.5,"d","q",.034*s,.35,0) for x in range(4)]+([(1,"d","s",.040,.1,0),(3,"d","s",.040,.1,0)] if i>=2 else [])+([(0,"d","cym",.028,.3,0)] if i>=4 and i%2==0 else [])
    return arr(KOR,30,har(KORH,2.),T,acc,4,lambda b: [("bala",0,.100,-.15,.95),("bala",-12,.040,.3,.95)]+([("acc",0,.050,.25,.85)] if b>=8 else [])+([("choir",-12,.060,0.,.9),("tpt",0,.040,.1,.8)] if b>=16 else []),pat)
def volga(T):
    """Russia, before it starts: slow chords, the balalaika trembles on one note"""
    B=max(4,round(T/.55/4)*4); N=[(b,n,d) for b,n,d in((0,76,3.),(3,74,.5),(3.5,72,.5),(4,71,3.),(7,72,.5),(7.5,74,.5),(8,76,3.6),(12,76,3.6))]; return arr(N,B,har("Am E7 Am E7",4.),T,1.,4,[("bala",0,.075,-.1,1.)],lambda i,u: [(0,"b","str",.050,0.,3.9),(0,"c","str",.022,.2,3.9),(0,"b","pizz",.08,0.,1.),(2,"f","pizz",.07,0.,1.)])
KAA=[[(0,67),(2,71),(3,74),(5,76),(6,74),(8,71),(9,69),(11,71)],[(0,67),(2,72),(3,76),(5,79),(6,76),(8,72),(9,71),(11,69)],[(0,66),(2,69),(3,74),(5,78),(6,76),(8,74),(9,69),(11,71)],[(0,67),(2,71),(3,74),(5,79),(6,74),(8,71),(9,74),(11,71)]]
AFH="G C D7 G D7 G"; AFN=run("D5:1.333 E5:.333 D5:.334 B4:1 D5 | E5:1.333 G5:.333 E5:.334 C5:2 | D5:1.333 E5:.333 D5:.334 A4:1 B4 | G4:1 B4 D5:2 | D5:1.333 E5:.333 F#5:.334 A5:1 F#5 | G5:1 D5 B4 D5")[0]
def savanna(T,acc=1.25,soft=False,B=24):
    """Africa: a new tune"""
    H=har(AFH,4.); D=lambda s: [(x/3,"d","q",(.040,.016,.024)[x%3]*s,.4,0) for x in range(12)]+[(0,"d","lo",.085*s,0.,0),(2/3,"d","op",.055*s,-.2,0),(1,"d","sl",.055*s,.25,0),(5/3,"d","op",.050*s,-.2,0),(2,"d","lo",.075*s,0.,0),(8/3,"d","op",.055*s,-.2,0),(3,"d","sl",.055*s,.25,0),(10/3,"d","hi",.045*s,.3,0),(11/3,"d","hi",.040*s,.3,0)]
    def pat(i,u): return [(k/3,"K",n,0,0,0) for k,n in KAA[(0,1,2,3,2,3)[i%6]]]
    s=.45 if soft else 1.; B=max(4,round(T/.46/4)*4) if soft else B; O=arr([] if soft else AFN,B,H,T,1. if soft else acc,4,[("choir",-12,.090,.0,.95),("fife",12,.030,.35,.8)],lambda i,u: [(0,"b","mrb",.13*(.7 if soft else 1),0.,1.),(5/3,"b","mrb",.08*(.7 if soft else 1),0.,.6),(2,"f","mrb",.11*(.7 if soft else 1),0.,1.),(11/3,"f","mrb",.07*(.7 if soft else 1),0.,.5)]+D(s)+([] if soft else [(0,"d","k",.060,0.,0),(2,"d","k",.045,0.,0)])); tm=warp(B,T,1. if soft else acc)
    for i in range(int(B/4)):
        for k,n in KAA[(0,1,2,3,2,3)[i%6]]: a=tm(4*i+k/3); O+=[(a,"kal",(n,.5),.085*(.8 if soft else 1),-.25),(a+.012,"kal",(n+12,.5),.028,.35)]
    return O
def zara(T):
    """a rocket needs this sunrise"""
    q=T/3.2; O=[]
    for a,m,d in((0,60,.50),(.50,67,.50),(1.0,72,.92)): O+=[(a*q,"tpt",(m,d*q),.11,-.1),(a*q,"tpt",(m-12,d*q),.06,.2)]
    for a,M,d in((1.92,(48,60,67,72,76),.16),(2.08,(48,60,67,72,75),1.05)): O+=[(a*q,"tpt",(m,d*q),.060,(i/2-1)*.5) for i,m in enumerate(M)]+[(a*q,"org",(m,d*q),.022,(1-i/2)*.5) for i,m in enumerate(M)]+[(a*q,"cym",(),.040,.2),(a*q,"timp",(36,),.12,0.)]
    return O+[((2.35+.14*i)*q,"timp",((36,43)[i%2],),.09,0.) for i in range(6)]+[(0.,"bass",(36,T*.9),.05,0.),(0.,"org",(36,T*.9),.02,0.)]
MO=[[("G#3 C#4 E4",4)],[("G#3 C#4 E4",4)],[("A3 C#4 E4",2),("A3 D4 F#4",2)],[("G#3 C4 F#4",1),("G#3 C#4 E4",1),("G#3 C#4 D#4",1),("F#3 C4 D#4",1)],[("E3 G#3 C#4",1),("G#3 C#4 E4",3)],[("G#3 D#4 F#4",4)],[("G#3 C#4 E4",2),("A3 C#4 F#4",2)],[("G#3 B3 E4",2),("A3 B3 D#4",2)],[("G#3 B3 E4",4)]]
MOB=[[(0,37,4)],[(0,35,4)],[(0,33,2),(2,30,2)],[(0,32,2),(2,32,2)],[(0,37,4)],[(0,36,4)],[(0,37,2),(2,30,2)],[(0,35,2),(2,35,2)],[(0,40,4)]]; MOM={4:[(3,68,.75),(3.75,68,.25)],5:[(0,68,3),(3,68,.75),(3.75,68,.25)],6:[(0,68,2),(2,69,2)],7:[(0,68,2),(2,66,1),(3,71,1)],8:[(0,64,4)]}
def moonlight(T,q,first=0,acc=1.,fast=False):
    """Beethoven's Moonlight Sonata from bar `first` on, T seconds with q seconds per beat"""
    B=T/q if acc==1. else round(T/q); tm=warp(B,T,acc); O=[]; i=0
    while i*4<B:
        k=first+i; k=k if k<9 else 4+(k-4)%5; b=4*i
        for tx,n in MO[k]:
            V=[NP.num(x) for x in tx.split()]
            for _ in range(n):
                for j,m in enumerate(V):
                    if b+j/3<B-1e-6: O.append((tm(b+j/3),"piano",(m+(12 if fast else 0),max(.15,(tm(b+j/3+.5)-tm(b+j/3))*1.5)),.062 if not fast else .070,-.15))
                b+=1
        for h,m,d in MOB[k]:
            if 4*i+h<B: z=(tm(4*i+h+d)-tm(4*i+h)); O+=[(tm(4*i+h),"piano",(m,min(3.,z)),.085,.1),(tm(4*i+h),"piano",(m+12,min(3.,z)),.060,.1)]; fast and O.extend([(tm(4*i+h+x),"bass",(m+(12 if m<36 else 0),.16),.085,0.) for x in range(d) if 4*i+h+x<B])
        for h,m,d in MOM.get(k,()):
            if 4*i+h<B: z=(tm(4*i+h+d)-tm(4*i+h)); O+=[(tm(4*i+h),"piano",(m,min(2.5,z*1.1)),.110,-.05)]+([(tm(4*i+h),"tpt",(m+12,z*.85),.060,.2),(tm(4*i+h),"fid",(m+12,z*.9),.045,-.3)] if fast else [(tm(4*i+h),"str",(m,z),.030,.2)])
        if fast: O+=[(tm(4*i+x),"k",(),.085,0.) for x in range(4) if 4*i+x<B]+[(tm(4*i+x+.5),"chick",(),.030,.3) for x in range(4) if 4*i+x+.5<B]+[(tm(4*i+x),"s",(),.045,.1) for x in(1,3) if 4*i+x<B]
        i+=1
    return O
SAI=run("B4:1 B4:.5 B4 B4:1 B4:.5 B4 | B4:1 E4 G4 B4 | A4:1 A4:.5 A4 A4:1 A4:.5 A4 | A4:1 D4 F#4 A4 | B4:1 B4:.5 B4 B4:1 B4:.5 B4 | B4:1 C#5 D5 E5 | D5:1 B4 A4 F#4 | E4:2")[0]; SAIH="Em Em D D Em G D Em"
def sailor(T,acc=1.5,soft=False):
    if soft: B=max(4,round(T/.50/4)*4); return arr(SAI,B,har(SAIH,4.),T,1.,4,[("acc",0,.075,-.1,.9)],lambda i,u: [(0,"b","pizz",.09,0.,1.),(2,"f","pizz",.075,0.,1.),(1,"c","acc",.014,.3,.4),(3,"c","acc",.014,.3,.4)])
    return arr(SAI,30,har(SAIH,4.),T,acc,4,lambda b: [("acc",0,.085,-.2,.88),("choir",-12,.105,.05,.9)]+([("fid",12,.050,.3,.9),("tpt",0,.035,.1,.8)] if b>=16 else []),lambda i,u: [(0,"b","bass",.115,0.,.9),(2,"f","bass",.10,0.,.9),(1,"c","acc",.026,.3,.4),(3,"c","acc",.026,.3,.4)]+[(x,"d","S",.095*(1.15 if x%2==0 else .75),0.,0) for x in range(4)]+[(x,"d","snap",.030,-.3,0) for x in(1,3)]+[(x+.5,"d","bo0",.034,.2,0) for x in range(4)]+([(0,"d","cym",.028,.3,0)] if i>=4 and i%2==0 else []))
OST=(0,1/3,2/3,1,2,3,3.5,4)
def mars(T,acc=1.25,soft=False,q=.36):
    B=max(5,round(T/q/5)*5) if soft else 35; tm=warp(B,T,1. if soft else acc); O=[]
    for i in range(int(B/5)):
        g=(.45+.5*i/(B/5)) if soft else .8+.3*i/7
        for h in OST: a=tm(5*i+h); O+=[(a,"leg",(43,.1),.075*g,-.25),(a,"leg",(55,.1),.040*g,.3),(a,"timp",(43,),.050*g*(1.5 if h==0 else 1.),0.)]; (not soft) and O.append((a,"s",(),.030*g,.15))
        if not soft: O+=[(tm(5*i),"k",(),.09,0.),(tm(5*i),"cym",(),.022*g,.3)]
    if not soft:
        L=[(0,43,3),(3,50,2),(5,49,5),(10,55,3),(13,62,2),(15,61,5),(20,56,2),(22,63,1.5),(23.5,62,1.5),(25,57,2),(27,64,1.5),(28.5,63,1.5),(30,67,3),(33,68,1),(34,66,1)]
        for b,m,d in L: a=tm(b); z=tm(b+d)-a; O+=[(a,"tpt",(m,z*.96),.10,-.1),(a,"tpt",(m+7,z*.96),.055,.35),(a,"str",(m+12,z*.98),.050,-.4),(a,"choir",(m+12 if m<56 else m,z*.95),.035,.2),(a,"org",(max(36,m-12),z*.95),.024,0.)]
    return O
KA="B3:.5 C#4 D4 E4 F#4 D4 F#4:1 | F4:.5 C#4 F4:1 E4:.5 C4 E4:1 | B3:.5 C#4 D4 E4 F#4 D4 F#4 B4 | A4:.5 F#4 D4 F#4 A4:2"; KF="F#4:.5 G#4 A#4 B4 C#5 A#4 C#5:1 | D5:.5 A#4 D5:1 C#5:.5 A#4 C#5:1 | F#4:.5 G#4 A#4 B4 C#5 A#4 C#5:1 | D5:.5 A#4 D5:1 C#5:2"; KAH="Bm Bm Bm D"; KFH="F# F# F# F#"
def king(T,acc=2.6,soft=False):
    if soft: B=max(8,round(T/.52/8)*8); return arr(run(KA)[0],B,har(KAH,4.),T,1.,4,[("pizz",-12,.095,-.1,.5),("bando",-24,.028,.2,.45)],lambda i,u: [(x,"b" if x%2==0 else "f","pizz",.075,0.,.4) for x in range(4)])
    N=run(" | ".join([KA,KF,KA]))[0]; H=har(" ".join([KAH,KFH,KAH]),4.)
    def lead(b): return [("stac",-12 if b<16 else 0,.085,-.1,.55),("pizz",0,.060 if b<32 else .03,.2,.5)]+([("fid",12 if b>=32 else 0,.060,.3,.8)] if b>=16 else [])+([("tpt",0,.090,-.2,.6),("fife",24,.035,.4,.6),("choir",0,.040,0.,.8)] if b>=32 else [])
    return arr(N,48,H,T,acc,4,lead,lambda i,u: [(x,"b" if x%2==0 else "f","bass",.10+.03*u,0.,.5) for x in range(4)]+[(x,"d","k",.030+.085*u,0.,0) for x in range(4)]+([(x+.5,"c","stac",.030,.1,.25) for x in range(4)]+[(x,"d","s",.034+.03*u,.1,0) for x in(1,3)] if i>=4 else [])+([(x,"d","cym",.030,.3,0) for x in(0,2)]+[(x+.5,"d","s",.030,.1,0) for x in range(4)]+[(0,"d","timp",.06,0.,0),(2,"d","timp",.05,0.,0)] if i>=8 else []))
def toccata(T):
    O=[]
    for a,m,d in((0,81,.085),(.085,79,.085),(.17,81,1.0),(1.25,79,.10),(1.35,77,.10),(1.45,76,.10),(1.55,74,.10),(1.65,73,.28),(1.95,74,1.5)): 
        if a<T-.05: O+=[(a,"org",(m,min(d,T-a)),.085,-.1),(a,"org",(m-12,min(d,T-a)),.060,.2),(a,"org",(m-24,min(d,T-a)),.045,0.)]
    return O+[(1.95,"org",(38,max(.1,T-1.95)),.05,0.),(1.95,"timp",(38,),.08,0.)]
ODE=run("F#4:1 F#4 G4 A4 | A4 G4 F#4 E4 | D4 D4 E4 F#4 | F#4:1.5 E4:.5 E4:2 | F#4:1 F#4 G4 A4 | A4 G4 F#4 E4 | D4 D4 E4 F#4 | E4:1.5 D4:.5 D4:2")[0]; ODB=run("E4:1 E4 F#4 D4 | E4 F#4:.5 G4 F#4:1 D4 | E4 F#4:.5 G4 F#4:1 E4 | D4 E4 A3:2")[0]
ODH="D A7 Bm A D A7 Bm A"; ODBH="A7 A7 B7 E7"
def joy_up(T,acc=1.9,B=28):
    """Earth, piece by piece: one music box, then strings, then everybody"""
    N=[(b,n,d) for b,n,d in ODE if b<B]; return arr(N,B,har(ODH,4.),T,acc,4,lambda b: [("cel",12,.090,-.1,1.)]+([("str",0,.060,.2,.97)] if b>=8 else [])+([("fid",12,.045,-.3,.95),("tpt",0,.050,.2,.9)] if b>=16 else [])+([("choir",0,.050,0.,.95)] if b>=22 else []),lambda i,u: [(0,"b","pizz",.09,0.,1.),(2,"f","pizz",.08,0.,1.),(1,"c","pizz",.030,.2,.6),(3,"c","pizz",.030,.2,.6)]+([(0,"b","str",.040,0.,3.9),(0,"c","str",.018,.2,3.9)] if i>=2 else [])+([(x,"d","k",.04+.05*u,0.,0) for x in range(4)]+[(x*.5,"d","s",.010+.030*u*u,.1,0) for x in range(8)] if i>=4 else []))
def joy_big(T,q=.50,B=None):
    """the whole Earth: choir, brass, organ, strings"""
    B=B or int(T/q); N=[(b-16,n,d) for b,n,d in ODE if b>=16]+[(b+16,n,d) for b,n,d in ODB]; return arr(N,B,lambda b: har("D A7 Bm A7",4.)(b) if b<16 else har(ODBH,4.)(b-16),B*q,1.,4,[("choir",0,.080,0.,.97),("tpt",12,.070,-.2,.95),("str",12,.045,.3,.98),("org",0,.022,0.,.98)],lambda i,u: [(0,"o","org",.030,0.,3.9),(0,"b","bass",.10,0.,1.8),(2,"f","bass",.085,0.,1.8),(0,"c","choir",.026,.1,3.8),(0,"c","str",.022,.2,3.9),(0,"d","timp",.085,0.,0),(2,"d","timp",.055,0.,0),(0,"d","cym",.030,.3,0)]+[(x,"d","s",.022,.1,0) for x in(1,3,3.5)])
def wonder(T,K=()):
    """one more box: a trembling low string, a heartbeat, and the first notes of the last tune"""
    O=[(0.,"shiv",(38,T*.95),.060,-.1),(0.,"shiv",(45,T*.95),.030,.3),(T*.45,"shiv",(57,T*.5),.022,0.)]; t=.2
    while t<T-.3: O+=[(t,"k",(),.055,0.),(t+.24,"k",(),.035,0.)]; t+=1.0
    return O+[(a,"cel",(m,.9),.080,(i%3-1)*.3) for i,(a,m) in enumerate(K)]
def vamp(kind,ch,T,q):
    """the same place, but quiet: while Math counts"""
    B=max(2,round(T/q/2)*2); H=har(ch,2. if kind in("italy","texas","race","plum") else 4.); P={
     "italy":(2,lambda i,u: [(0,"b","pizz",.09,0.,.5),(1,"f","pizz",.075,0.,.5)]+[(x,"c","mando",.018,-.1,.3) for x in(1/3,2/3,4/3,5/3)]+[(x/3,"d","q",(.020,.008,.012)[x%3],.35,0) for x in range(6)]),
     "texas":(2,lambda i,u: [(0,"b","pizz",.10,0.,.6),(1,"f","pizz",.08,0.,.6),(.5,"c","gtr",.026,.3,.2),(1.5,"c","gtr",.026,.3,.2)]+[(x*.25,(2,0,1,2,3,0,1,2)[x],"banjo",.024,-.35,.5) for x in range(8)]),
     "plum":(2,lambda i,u: [(0,"b","pizz",.10,0.,.4),(.5,"c","pizz",.045,.2,.4),(1,"f","pizz",.08,0.,.4),(1.5,"c","pizz",.045,.2,.4)]+[(x*.5,(3,2,1,0)[x],"cel",.030,-.2,.5) for x in range(4)]+[(x*.5,"d","jin",.012,.4,0) for x in range(4)]),
     "race":(2,lambda i,u: gallop(i,u,.55)),
     "russia":(4,lambda i,u: [(x,"b" if x%2==0 else "f","pizz",.09,0.,.6) for x in range(4)]+[(x+.5,"c","bala",.022,.25,.3) for x in range(4)]+[(x+.5,"d","q",.016,.35,0) for x in range(4)]),
     "moon":(4,lambda i,u: [(x+j/3,(0,1,2)[j],"piano",.040,-.15,.6) for x in range(4) for j in range(3)]+[(0,"b","bass",.07,0.,3.),(0,"b","piano",.05,.1,3.)]+[(x+.5,"d","chick",.010,.3,0) for x in range(4)]),
     "atlantic":(4,lambda i,u: [(0,"b","pizz",.10,0.,1.),(2,"f","pizz",.08,0.,1.),(1,"c","acc",.018,.3,.4),(3,"c","acc",.018,.3,.4),(0,"d","S",.035,0.,0),(2,"d","S",.025,0.,0)]),
     "king":(4,lambda i,u: [(x,"b" if x%2==0 else "f","pizz",.085,0.,.4) for x in range(4)]+[(x+.5,"c","pizz",.026,.2,.4) for x in range(4)]),
     }[kind]; return arr([],B,H,T,1.,P[0],[],P[1])
def bells_(T):
    """the bells of Saint Peter's"""
    O=[]
    for i in range(int(T/.42)): m=(74,69,66,62,71,67)[i%6]; O+=[(i*.42,"cel",(m-12,.9),.060,(i%3-1)*.5),(i*.42,"vib",(m-24,1.1),.050,(1-i%3)*.5)]
    return O+[(0.,"org",(50,T),.020,0.),(0.,"org",(57,T),.016,.2),(0.,"org",(62,T),.014,-.2)]
def save(f,y): NP.save(f,y)
if __name__=="__main__":
    import time; t=0.; E=[]; z0=time.time()
    for nm,f,L in(("cancan",lambda: cancan(10.),10.),("cancan soft",lambda: cancan(8.,soft=True),8.),("tarantella",lambda: tarantella(9.2),9.2),("funiculi",lambda: funiculi(12.5)+[(12.5+x[0],*x[1:]) for x in hit("G",79)],13.6),("rose soft",lambda: rose(5.,soft=True),5.),("rose",lambda: rose(10.5)+[(10.5+x[0],*x[1:]) for x in hit("D",74)],11.6),("plum",lambda: plum(9.8)+[(9.8+x[0],*x[1:]) for x in hit("Em",76,.7)],11.),("matilda",matilda,2.3),("yankee",yankee,2.3),("tell",lambda: tell(11.4)+[(11.4+x[0],*x[1:]) for x in hit("C",72)],12.5),("volga",lambda: volga(6.2),6.2),("tetra",lambda: tetra(12.1)+[(12.1+x[0],*x[1:]) for x in hit("Am",69)],13.2),("savanna",lambda: savanna(10.7)+[(10.7+x[0],*x[1:]) for x in hit("G",79,.8,ins=("choir","mrb"))],11.8),("zara",lambda: zara(3.2),3.4),("moonlight",lambda: moonlight(14.,.86),14.),("fast moon",lambda: moonlight(4.4,.27,5,1.2,True)+[(4.4+x[0],*x[1:]) for x in hit("E",76)],5.5),("sailor soft",lambda: sailor(7.8,soft=True),7.8),("sailor",lambda: sailor(11.9)+[(11.9+x[0],*x[1:]) for x in hit("Em",76)],13.),("mars",lambda: mars(12.3)+[(12.3+x[0],*x[1:]) for x in hit("Gm",67,1.1)],13.4),("king soft",lambda: king(8.4,soft=True),8.4),("king",lambda: king(12.5)+[(12.5+x[0],*x[1:]) for x in hit("Bm",71,1.1)],13.6),("toccata",lambda: toccata(3.5),3.6),("wonder",lambda: wonder(7.,((1.,78),(2.,78),(3.,79),(4.,81))),7.),("joy up",lambda: joy_up(11.),11.),("joy big",lambda: joy_big(11.),11.2),("bells",lambda: bells_(5.),5.)):
        e=f(); E+=[(t+x[0],*x[1:]) for x in e]; print(nm,round(t,1),len(e),"events",flush=True); t+=L+.3
    y=render(t,[(E,[(0,1.)])]); r=float(np.sqrt((y**2).mean())); print("rms",round(r,4),"peak",round(float(abs(y).max()),3),round(time.time()-z0,1),"s"); save(sys.argv[1],y*.09/r)
