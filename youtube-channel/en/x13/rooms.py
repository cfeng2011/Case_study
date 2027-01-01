"""x13: the seven rooms of Bob's tower. Every room is a real simulation (../race/race.cpp); who gets out of one room starts in the next one in the order of arrival. One race = chain(k): marble number 1 is moved by k tenths of a billionth of a pixel, everything else is the same.
python3 rooms.py look ROOM T1,T2,… | chain K"""
import sys,os,math,json,time,numpy as np; H13=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H13+"/../race")
from track import *
W=1320.; N=195; TGO=2.6; PI=math.pi; SEED=13
def hopper(t,y0,y1,gap,neck=46,x=W/2): t.wall((0,y0),(x-gap/2,y1),(x-gap/2,y1+neck)); t.wall((W,y0),(x+gap/2,y1),(x+gap/2,y1+neck)); return t.door(x-gap/2,x+gap/2,y1+neck,tOpen=TGO)
def sides(t,h=1400,y=-1500): t.wall((-4,y),(-4,h),th=10); t.wall((W+4,y),(W+4,h),th=10)
def rain(n,r,top=-30.,x0=60.,x1=W-60.,sd=0,per=None):
    """places above the picture, the first ones lowest and nearest to the middle; small fixed irregularities, the same in every race"""
    rg=np.random.default_rng(700+sd); k=per or int((x1-x0)//(2*r+3)); o=[]
    for i in range(n): q,c=divmod(i,k); z=((c+1)//2)*(1 if c%2 else -1); o.append((min(max((x0+x1)/2+z*(x1-x0)/k+rg.uniform(-1,1)+(q%2)*(x1-x0)/k*.45,r+10),W-r-10),top-q*(2*r+3)+rg.uniform(-1,1)))
    return o
KEY={}      # country -> a number from the room before (where exactly it went through the door): the next room starts from it, so that nothing is ever exactly the same
def put(t,ids,r,eps=0.,T=60.,sub=12,extra=2.,bot=1500.,**k):
    P=rain(len(ids),r,sd=len(ids),**k); B=[]
    for j,(x,y) in enumerate(P): q=997.*KEY.get(ids[j],0.); B.append((r,x+(eps if j==0 else 0.)+1.2*math.sin(q),y+1.2*math.cos(q),0.,0.,0.))
    t.ids=list(ids); t.run(B,T=T,bot=bot,sub=sub,extra=extra); R=t.at(t.T)[0]; KEY.clear(); KEY.update({ids[i]:float(R[i,0]) for i in range(t.n) if R[i,0]==R[i,0]}); D=len(t.D)-1; KEY.update({ids[int(q[1])]:float(q[3]) for q in t.ps if q[0]==D}); return t
# 1 THE BELL: seven rows of pegs, nine boxes; the fullest box is eaten
NB=11; YB=690.; BW=W/NB; YF=1066.
def room1(ids,eps=0.):
    t=Track("r1",W); sides(t); hopper(t,30,205,96,40); sp=W/14
    for j in range(8):
        for i in range(15):
            x=(i+(j%2)*.5)*sp
            if 12<x<W-12: t.peg(x,300+j*50,7.,.7,320.)
    [t.wall((i*BW,YB),(i*BW,YF),th=5.) for i in range(1,NB)]; t.wall((0,YF),(W,YF),th=10.,kind="floor"); t.door(0,W,YB-22,N=-len(ids),kind="ghost"); put(t,ids,14.,eps,T=40.,extra=2.6)
    R=t.at(t.T)[0]; x,y=R[:,0],R[:,1]; t.box=np.clip((x//BW).astype(int),0,NB-1); t.cnt=np.bincount(t.box,minlength=NB); w=int(np.argmax(t.cnt)); t.bad=w; o=sorted((i for i in range(len(ids)) if t.box[i]!=w),key=lambda i:(-y[i],x[i])); t.out=[t.ids[i] for i in o]; t.gone=[t.ids[i] for i in range(len(ids)) if t.box[i]==w]; t.t1=t.closed() or t.T; return t
# 2 THE DRUM: one hole; the first 110 get out
def room2(ids,keep=110):
    t=Track("r2",W); sides(t); R=404.; cx,cy=W/2,536.; t.wall((0,40),(cx-112,104)); t.wall((W,40),(cx+112,104)); g=.285; n=46; A=[]; a0=-PI/2+g; a1=1.5*PI-g
    for i in range(n): u,v=a0+(a1-a0)*i/n,a0+(a1-a0)*(i+1)/n; A.append((R*math.cos(u),R*math.sin(u),R*math.cos(v),R*math.sin(v)))
    for q in(.9,2.6,4.1): u=-PI/2+q+.2; A.append((R*math.cos(u),R*math.sin(u),(R-74)*math.cos(u),(R-74)*math.sin(u)))
    k=t.rotor(cx,cy,A,om=1.05,th=10.,kind="drum"); t.H[k]=((*t.H[k][0][:13],TGO),t.H[k][1]); t.wall((0,900),(cx-110,1004),(cx-110,1030)); t.wall((W,900),(cx+110,1004),(cx+110,1030)); t.door(cx-110,cx+110,1030,N=min(keep,len(ids)-1)); t.R,t.cx,t.cy,t.g=R,cx,cy,g
    return ends(put(t,ids,18.,T=80.,x0=330.,x1=990.,per=16))
def ends(t):
    o=[i for i,_ in t.passed()]; t.out=[t.ids[i] for i in o]; s=set(o); t.gone=[t.ids[i] for i in range(t.n) if i not in s]; t.t1=t.closed() or t.T; return t
# 3 THE BELTS: Bob comes down behind them; he goes after the nearest marble, pulls, eats and grows
R0B=62.; GROW=1/70.
RAMP=46.; Y3=(190.,392.,594.,796.)
def room3(ids,vb=36.,y0=-400.,tb=2.,A=2500.,rng_=2.1,bv=560.):
    t=Track("r3",W); sides(t); r=19.; gp=214.
    for j,y in enumerate(Y3):
        L=j%2==0; p,q=((0.,y-RAMP),(W-gp,y)) if L else ((W,y-RAMP),(gp,y)); t.wall(p,q,th=12.,t1=TGO,e=.05,mu=.5,kind="belt"); t.wall(p,q,th=12.,belt=bv,t0=TGO,mu=.5,e=.05,kind="belt2")
    t.wall((W-gp,Y3[0]-190),(W-gp,Y3[0]),th=9.,t1=TGO,kind="gate"); [t.rotor(x,y-96,[(64.,q*PI/2) for q in range(4)],om=om,th=8.,kind="cross") for x,y,om in((640,Y3[1]-24,2.6),(680,Y3[2]-24,-2.6),(640,Y3[3]-24,2.6))]
    t.door(0,W,930.,N=0,kind="ghost"); n0=N-len(ids); t.bob(TGO+tb,W/2,y0,vb,210.,R0B*(1+n0*GROW),GROW/(1+n0*GROW),A,rng_,1300.); put(t,ids,r,T=60.,sub=12,extra=1.5,x0=30.,x1=W-gp-40); return ends(t)
# 4 THE SCALE: the heavier side is eaten
def room4(ids):
    t=Track("r4",W); sides(t); r=21.; hopper(t,20,168,186,34); t.rotor(W/2,176.,[(44.,0.),(44.,PI)],om=0.,a=PI/2,amp=1.25,per=.40,th=9.,kind="shake"); t.wall((W/2,286),(W/2-216,402),th=10.); t.wall((W/2,286),(W/2+216,402),th=10.); t.peg(W/2,282,14.,.5); LA=400.; B=206.; Hh=250.; A=[(-LA,0,LA,0)]
    A=[q for z in(-1,1) for q in((-B,DRP,B,DRP,z*LA),(-B,DRP,-B,DRP-Hh,z*LA),(B,DRP,B,DRP-Hh,z*LA))]
    t.seesaw(W/2,YP,A,I=9e5,lim=.20,damp=2.4,spring=13.,th=10.,kind="scale"); t.LA,t.B,t.Hh=LA,B,Hh; t.door(0,W,450.,N=-len(ids),kind="ghost"); put(t,ids,r,T=50.,extra=4.); R=t.at(t.T)[0]; x,y=R[:,0],R[:,1]; fell=(x!=x)|(y>1080); left=(x<W/2)&~fell; right=(x>=W/2)&~fell; nl,nr=int(left.sum()),int(right.sum()); last=t.passed()[-1][0] if t.passed() else 0; t.cnt=(nl,nr); t.badleft=bool(nl>nr or (nl==nr and left[last])); bad=(left if t.badleft else right)|fell; t.side=left      # who falls down beside the baskets is lost, too
    o=sorted((i for i in range(t.n) if not bad[i]),key=lambda i:(-y[i],x[i])); t.out=[t.ids[i] for i in o]; t.gone=[t.ids[i] for i in range(t.n) if bad[i]]; t.fell=[int(i) for i in np.flatnonzero(fell)]; t.t1=t.closed() or t.T; return t
YP=520.; DRP=380.      # the beam, and how deep the bottoms of the two baskets hang below its ends
# 5 PINBALL: bumpers kick, two flippers; who falls through the hole falls into Bob's mouth, until 16 are left
def room5(ids,keep=16):
    t=Track("r5",W); sides(t); r=24.; hopper(t,20,140,130,30)
    for x,y,q in((660,310,52),(430,400,48),(890,400,48),(545,560,46),(775,560,46),(215,290,40),(1105,290,40),(190,540,40),(1130,540,40),(660,730,36)): t.peg(x,y,q,.8,880.,kind="bump")
    t.wall((0,640),(110,735),(110,800),th=10.); t.wall((W,640),(W-110,735),(W-110,800),th=10.); t.wall((0,800),(330,888),th=10.); t.wall((W,800),(W-330,888),th=10.)
    for z,x in((1,350),(-1,W-350)): t.rotor(x,896,[(252.,0.)],om=0.,a=(.36 if z>0 else PI-.36),amp=z*.44,per=.70,ph=PI/2,th=13.,e=.9,kind="flip")
    t.door(300,W-300,1016,N=max(1,len(ids)-keep),kind="mouth"); t.wall((300,905),(300,1016),th=8.); t.wall((W-300,905),(W-300,1016),th=8.); put(t,ids,r,T=80.,extra=2.); o=[i for i,_ in t.passed()]; t.gone=[t.ids[i] for i in o]; R=t.at(t.T)[0]; q=[i for i in range(t.n) if i not in set(o)]; q.sort(key=lambda i:-R[i,1]); t.out=[t.ids[i] for i in q]; t.t1=t.closed() or t.T; return t
# 6 THE CUPS: ten cups, one marble each
NC=10; RC=24.
def room6(ids):
    t=Track("r6",W); sides(t); r=RC; t.wall((0,30),(W/2-76,170),(W/2-76,206)); t.wall((W,30),(W/2+76,170),(W/2+76,206)); t.door(W/2-76,W/2+76,206,tOpen=TGO); t.rotor(W/2,172.,[(22.,0.),(22.,PI)],om=0.,a=PI/2,amp=1.0,per=.9,th=8.,kind="shake")
    sp=W/NC; yc=880.
    for j in range(6):
        for i in range(NC+2):
            x=(i+(j%2)*.5)*sp
            if 20<x<W-20: t.peg(x,330+j*84,10.,.7,300.)
    t.cup=[]
    for i in range(NC): x=(i+.5)*sp; h=r+7.; t.arc(x,yc,h,PI+.10,-.10,n=16,th=5.,e=.0,mu=.6,kind="cup"); t.cup.append((x,yc))
    t.door(0,W,1010.,N=0,kind="ghost"); put(t,ids,r,T=20.+TGO,extra=1.); R=t.at(t.T)[0]; o=[]
    for i in range(t.n):
        x,y=R[i,0],R[i,1]
        if x==x and y<980 and min(math.hypot(x-a,y-b) for a,b in t.cup)<24: o.append(i)
    t.seat={i:int(np.argmin([abs(R[i,0]-a) for a,_ in t.cup])) for i in o}; o.sort(key=lambda i:t.seat[i]); t.out=[t.ids[i] for i in o]; t.gone=[t.ids[i] for i in range(t.n) if i not in o]; t.left=[i for i in range(t.n) if i not in o and R[i,0]==R[i,0] and R[i,1]<980]; t.t1=t.T; return t
# 7 THE FINAL: four rooms high, Bob is right behind; the first one over the line wins
HF=4560.; YW=4400.
def room7(ids,vb=140.,y0=-1500.):
    t=Track("r7",W); sides(t,h=4800,y=-900); r=32.; w=t.wall
    # a) the start and three slides
    hopper(t,40,170,190,30); sl=lambda y,L,d=92.,gp=230.,**k: w(*(((0.,y-d),(W-gp,y)) if L else ((W,y-d),(gp,y))),th=12.,e=.15,mu=.3,**k)
    sl(470,True,kind="slide"); sl(690,False,kind="slide"); sl(910,True,kind="slide")
    # b) big wheels that turn against each other
    for x,y,om in((330,1250,1.9),(990,1250,-1.9),(660,1560,1.9)): t.rotor(x,y,[(208.,q*PI/2) for q in range(4)],om=om,th=11.,kind="cross")
    w((0,1430),(110,1530),th=10.); w((W,1430),(W-110,1530),th=10.); w((0,1760),(300,1840),th=10.); w((W,1760),(W-300,1840),th=10.)
    # c) a belt that runs uphill: two of them
    sl(2090,False,150.,250.,belt=-210.,kind="belt2"); sl(2370,True,150.,250.,belt=-210.,kind="belt2")
    # d) pegs
    w((W,2440),(W-330,2540),th=10.)
    for j in range(7):
        for i in range(8):
            x=(i+(j%2)*.5)*W/7
            if 20<x<W-20: t.peg(x,2640+j*84,13.,.7,330.)
    # e) pinball
    w((0,3190),(250,3290),th=10.); w((W,3190),(W-250,3290),th=10.)
    for x,y,q in((660,3390,58),(330,3470,52),(990,3470,52),(500,3640,46),(820,3640,46),(170,3650,42),(1150,3650,42)): t.peg(x,y,q,.8,780.,kind="bump")
    # f) the funnel and the line
    w((0,3880),(W/2-150,4110),(W/2-150,4200),th=12.); w((W,3880),(W/2+150,4110),(W/2+150,4200),th=12.); t.rotor(W/2,4010.,[(120.,0.),(120.,PI)],om=2.6,th=10.,kind="cross"); t.door(0,W,YW,N=1,kind="finish")
    n0=N-len(ids); t.bob(TGO+1.,W/2,y0,vb,260.,R0B*(1+n0*GROW),GROW/(1+n0*GROW),2200.,1.9,5200.); put(t,ids,r,T=80.,extra=3.5,bot=5200.); o=[i for i,_ in t.passed()]; t.out=[t.ids[i] for i in o[:1]]; t.gone=[i for i in t.ids if i not in t.out]; t.t1=t.closed() or t.T; return t
ROOMS={1:room1,2:room2,3:room3,4:room4,5:room5,6:room6,7:room7}
def chain(k=0,rooms=7,eps=0.):
    """race number k (0 = the one in the film): every race has its own random order at the start; eps = how far marble number 1 is moved (pixels)"""
    ids=[int(i) for i in np.random.default_rng(SEED+k).permutation(N)]; o=[]; KEY.clear()
    for n in range(1,rooms+1): t=ROOMS[n](ids,eps) if n==1 else ROOMS[n](ids); o.append(t); ids=t.out
    return o
if __name__=="__main__":
    from preview import sheet; m=sys.argv[1]
    if m=="look":
        n=int(sys.argv[2]); z=time.time(); C=chain(int(os.environ.get("K",0)),n,float(os.environ.get("EPS",0))); t=C[-1]; print("time",round(time.time()-z,1),[(len(q.ids),len(q.out),round(q.t1-TGO,1),round(q.T,1)) for q in C]); n==1 and print(t.cnt); T=[float(x) for x in sys.argv[3].split(",")]; sheet(t,T,WR+f"look{n}.png",H=1080 if n<7 else 4600,g=.40 if n<7 else .2,cols=4 if n<7 else 8)
