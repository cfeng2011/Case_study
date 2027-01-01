"""x09, part 1: the clock, every cut of the laser (which country at which second), who is gone when, small drawings. No whole picture is made here."""
import sys,os; H9=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H9)
import words,subprocess
sys.path.insert(1,H9+"/../x07")
from bob import *
from globe9 import *
import orbs as OR
H9=os.path.dirname(os.path.abspath(words.__file__)); T_=json.load(open(H9+"/times.json")); AT=T_["AT"]; DUR=T_["DUR"]; TS={k:a for k,a,_ in T_["SHOTS"]}; TE={k:b for k,_,b in T_["SHOTS"]}; STG=[tuple(x) for x in T_["ST"]]; END=T_["END"]; LINE=words.LINE; AL={}
GOLD="#FFC83D"; RED="#FF4D5E"; GREEN="#39D98A"; INK="#0A1030"; CYAN="#7FE3FF"; ORG="#FF8A3C"; BLUE="#4D94FF"; HOT="#FF2E3E"
def al(k):
    if k not in AL: AL[k]=words.clockof(k)
    return AL[k]
def W(k,ph,off=0.,n=0):
    """second at which the words ph begin in line k"""
    X,a,_=al(k); i=-1
    for _ in range(n+1): i=X.index(ph,i+1)
    return AT[k]+a[i]+off
def E_(k,ph,off=0.): X,_,b=al(k); return AT[k]+b[X.index(ph)+len(ph)-1]+off
def Z_(k): return AT[k]+DUR[k]
def st(name,sc=None,n=0): return [(a,b) for m,s,a,b in STG if m==name and (sc is None or s==sc)][n]
def ask(sc): return next((a,b) for s,a,b in T_["ASK"] if s==sc)
_LP={}
def lips(t,v):
    """how wide the mouth of voice v is open at second t"""
    if not _LP:
        f=H9+"/audio/lips.npz"; ks=list(AT); old=dict(np.load(f)) if os.path.exists(f) else {}; new=False
        for k in ks:
            n=int(DUR[k]*60)+1
            if k not in old or abs(len(old[k])-n)>2:
                x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",words.rec(k),"-f","f32le","-ac","1","-ar","12000","-"]),np.float32); m=len(x)//200; r=np.sqrt((x[:m*200].reshape(m,200)**2).mean(1)); r=np.convolve(r,(.25,.5,.25),"same"); old[k]=np.clip(r/max(1e-4,np.percentile(r,92)),0,1.15).astype(np.float32); new=True
        if new and os.path.isdir(H9+"/audio"): np.savez(f,**{k:old[k] for k in ks})
        _LP.update({k:(AT[k],LINE[k][1],old[k]) for k in ks})
    for a,w,r in _LP.values():
        if w==v and a<=t<a+len(r)/60: return float(r[min(len(r)-1,int((t-a)*60))])
    return 0.
def talking(t,v,lead=.0,tail=.0): return next((k for k,(a,w,r) in _LP.items() if w==v and a-lead<=t<a+len(r)/60+tail),None)
# --- names: our own order is that of facts.json; the flags of the older films have another one -------------------
SI=[IX[c] for c in CC9]; SHORT9={**SHORT,"Republic of the Congo":"Rep. Congo","Democratic Republic of the Congo":"DR Congo","Central African Republic":"Centr. Afr. Rep.","Papua New Guinea":"Papua N. Guinea","Guinea-Bissau":"Guinea-Bissau","Saint Vincent and the Grenadines":"St. Vincent","North Macedonia":"N. Macedonia","Equatorial Guinea":"Eq. Guinea","Solomon Islands":"Solomon Is.","Marshall Islands":"Marshall Is."}; SN9=[SHORT9.get(n,n) for n in NM9]; UP9=[n.upper() for n in SN9]; ALPH9=sorted(range(N9),key=lambda i:NM9[i].replace("São","Sao").replace("Tü","Tu")); RK9={i:n for n,i in enumerate(ALPH9)}; fl9=lambda i: flagim(SI[i])
S9=json.load(open(D9+"/story.json")); NORM=np.array(S9["n"]); FIRST=np.array(S9["first"]); P0=np.array([float(l.split()[1]) for l in open(D9+"/chance.txt")]) if os.path.exists(D9+"/chance.txt") else np.full(N9,.01)
# --- the cuts ---------------------------------------------------------------------------------------------------------
DEG=math.pi/180; WORST=(-0.634246987,-0.345146334,0.691812668); EMPTY=(0.381748361,0.919851950,-0.090225154)
class Cut:
    """the laser runs along one line: keys [(second, country code or degrees from the start)]; cam [(second, degrees)] where the camera looks (else: the laser); zoom [(second, radius of the globe)]; thick = km"""
    def __init__(s,n,start,keys,zoom,cam=None,back=False,lead=4.,sig=.42,thick=0.,tilt=None):
        s.L=Line(n,start,back); s.n=s.L.n; s.thick=thick; g=lambda q: math.degrees(s.L.first[IX9[q]])+.5 if isinstance(q,str) else q; K=[]
        for t,q in keys:
            f=g(q)
            if K: f=max(f,K[-1][1]); t=max(t,K[-1][0]+.03)
            K.append((t,f))
        s.K=K; s.a,s.b=K[0][0],K[-1][0]; s.f=pchip([t for t,_ in K],[f*DEG for _,f in K]); s.T=np.arange(s.a,s.b+1/240,1/240); s.F=s.f(s.T); s.hit={i:float(np.interp(a,s.F,s.T)) for i,a in s.L.first.items() if a<=s.F[-1]}
        c=pchip([t for t,_ in cam],[g(q)*DEG for _,q in cam]) if cam else (lambda t: s.f(t)+lead*DEG); s.zoom=pchip([t for t,_ in zoom],[math.log(r) for _,r in zoom]) if len(zoom)>1 else (lambda t,r=zoom[0][1]: math.log(r)); s.ta=s.a-3.; s.tb=s.b+6.; tt=np.arange(s.ta,s.tb,1/60); Q=[]
        for t in tt:
            q=q9(turn(s.L.at(float(c(t))))); Q.append(-q if Q and q@Q[-1]<0 else q)
        Q=np.array(Q); m=int(sig*60*3); w=np.exp(-.5*(np.arange(-m,m+1)/(sig*60))**2); w/=w.sum(); Q=np.pad(Q,((m,m),(0,0)),mode="edge"); s.Q=np.stack([np.convolve(Q[:,k],w,"valid") for k in range(4)],1); s.Q/=np.linalg.norm(s.Q,axis=1)[:,None]
    def M(s,t): u=min(max((t-s.ta)*60,0),len(s.Q)-1.001); i=int(u); q=s.Q[i]+(s.Q[i+1]-s.Q[i])*(u-i); return m9(q/np.linalg.norm(q))
    def R(s,t): return math.exp(float(s.zoom(t)))
    def at(s,t): return s.L.at(float(s.f(min(max(t,s.a),s.b))))
    def on(s,t): return s.a<=t<s.b
    def speed(s,t): return float(s.f(min(t+.02,s.b))-s.f(max(t-.02,s.a)))/.04
def zig(k,parts,off=.10,**kw):
    """keys from the words of line k: [(words, code)]"""
    return [(W(k,w,off),c) for w,c in parts]
CUT={}
def build():
    a=AT["o1"]; z=Z_("o2"); CUT["worst"]=Cut(WORST,(-25,38),[(0.,4.),(W("o1","laser",.15),"pt"),(W("o1","touches",.12),"es"),(W("o1","country",.1),"fr")]+zig("o2",(("Italy","it"),("Croatia","hr"),("Romania","ro"),("Pakistan","pk"),("India.","in"),("China","cn"),("Vietnam","vn"),("Indonesia","id"),("Australia","au")))+[(z+.22,"nz"),(z+.50,"pe"),(z+.66,"br"),(z+.95,"sr"),(z+1.5,372.)],[(0.,620),(W("o1","country"),900),(W("o2","Romania"),900),(W("o2","India."),720),(W("o2","Austra"),620),(z+.9,560)],cam=None,lead=3.)
    a=AT["a1"]; CUT["l1"]=Cut(NORM[0],(25,-45),[(a+.35,0.),(W("a2","South",.15),"za")]+zig("a2",(("Angola","ao"),("Congo","cd"),("Sudan","sd"),("Libya","ly")))+zig("a3",(("Greece","gr"),("Bulgaria","bg"),("Romania","ro"),("Hungary","hu"),("Poland","pl"),("Lithuania","lt"),("Finland","fi"),("Sweden","se"),("Norway","no")))+[(W("a4","Across",.1),121.),(W("a4","the United",.15),"us"),(Z_("a5"),166.),(st("gone")[0],176.),(st("gone")[0]+2.2,360.)],[(a,520),(W("a2","South"),640),(W("a2","Libya"),690),(W("a3","Greece",.3),1120),(W("a3","Norway",.3),1080),(W("a4","Ocean",.3),640),(W("a4","the United",.4),720),(Z_("a6"),700),(Z_("a6")+1.6,480)],cam=[(a,8.),(W("a2","South"),16.),(W("a2","Libya"),"ly"),(W("a3","Greece"),86.),(W("a3","Norway"),116.),(W("a4","Across"),127.),(W("a4","the United"),158.),(Z_("a6"),170.)],sig=.55)
    a=AT["c1"]; CUT["l2"]=Cut(NORM[1],(-112,14),[(a+.35,0.)]+zig("c2",(("Mexico","mx"),("Guatemala","gt"),("Honduras","hn"),("Nicaragua","ni"),("Colombia","co"),("Venezuela","ve"),("Guyana","gy"),("Suriname","sr"),("France","fr")))+[(AT["c4"],66.),(AT["c6"]-.3,82.)]+zig("c6",(("Zimbabwe","zw"),("Madagascar","mg"),("Indonesia","id")))+[(Z_("c6"),300.)],[(a,520),(W("c2","Mexico"),980),(W("c2","France"),980),(AT["c4"],1150),(AT["c5"]+.6,1150),(AT["c6"]+.1,640),(Z_("c6"),520)],back=True,cam=[(a,14.),(W("c2","Mexico"),19.),(W("c2","Colombia"),"co"),(W("c2","France"),"fr"),(W("c4","They"),"fr"),(AT["c5"]+.7,"fr"),(AT["c6"]-.1,112.),(W("c6","Zimbabwe"),"zw"),(W("c6","Madagascar"),"mg"),(W("c6","Indonesia",.4),"id")],sig=.45)
    a=AT["d1"]; CUT["l3"]=Cut(NORM[2],(170,-28),[(a+.2,0.)]+zig("d2",(("Japan","jp"),("China","cn"),("Germany","de"),("Austria","at"),("Switzerland","ch"),("Italy","it"),("Spain","es"),("Algeria","dz"),("Morocco","ma"),("Senegal","sn")))+[(W("d2","Senegal",.5),"gn"),(Z_("d4"),330.)],[(a,520),(W("d2","Japan"),600),(W("d2","China",.3),560),(W("d2","Germany"),1080),(W("d2","Italy"),1180),(W("d2","Spain",.2),840),(W("d2","Senegal"),640),(AT["d3"]+.7,2300),(Z_("d4"),2500)],cam=[(a,20.),(W("d2","Japan"),"jp"),(W("d2","China"),"cn"),(W("d2","Germany"),"de"),(W("d2","Switzerland"),"ch"),(W("d2","Spain"),"es"),(W("d2","Senegal"),"sn"),(AT["d3"]-.1,"gn"),(AT["d3"]+.65,"li"),(Z_("d4"),"li")],sig=.34)
    a=AT["f1"]; CUT["l4"]=Cut(NORM[3],(143,12),[(a+.25,0.)]+zig("f2",(("South Korea","kr"),("Mongolia","mn"),("Kazakhstan","kz"),("Croatia","hr"),("Tunisia","tn"),("Argentina","ar"),("Chile","cl")))+[(AT["f3"]+.5,"cl"),(Z_("f3")+.45,224.)],[(a,560),(W("f2","Mongolia"),640),(W("f2","Croatia"),900),(W("f2","Argentina"),700),(W("f2","Chile"),760)],sig=.45)
    a=AT["g1"]; CUT["l5"]=Cut(NORM[4],(-32,20),[(a+.25,0.)]+zig("g2",(("Ghana","gh"),("Nigeria","ng"),("Cameroon","cm"),("Tanzania","tz"),("Australia","au")))+[(W("g3","Kiribati",.0,2),232.),(AT["g4"]-.12,"ki"),(Z_("g4"),243.)],[(a,560),(W("g2","Ghana"),980),(W("g2","Cameroon"),900),(W("g2","Austra"),600),(W("g3","Kiribati",.2),620),(AT["g4"],980)],sig=.45)
    a=AT["i1"]; z=Z_("i5"); CUT["l6"]=Cut(NORM[5],(-18,42),[(a+.3,0.),(AT["i3"]-.1,14.)]+zig("i3",(("Luxembourg","lu"),("Belarus","by"),("Kyrgyzstan","kg"),("Vietnam","vn"),("the Philipp","ph")))+[(AT["i4"],"ph"),(AT["i5"],"ph")]+zig("i5",(("Malaysia","my"),("New Zealand","nz"),("Peru","pe"),("Bolivia","bo"),("Brazil","br")))+[(z+.4,350.)],[(a,520),(W("i3","Luxem"),1000),(W("i3","Belarus"),900),(W("i3","Kyrgyz"),720),(W("i3","the Phil"),1050),(AT["i5"],900),(W("i5","New"),640),(W("i5","Peru"),700)],sig=.42)
    for j,(k,nx,start,c0,c1,view,R) in enumerate((("j1",6,(-80,40),1.,110.,(-3,55),640),("j2",7,(62,1.),1.,160.,(-18,2),560),("j3",8,(45,-8),1.,75.,(56,28),760),("j4",9,(55,-20),1.,120.,(18,36),600))):
        a=AT[k]; b=(AT["j"+str(j+2)] if j<3 else st("wall","fast")[0]); CUT[k]=Cut(NORM[nx],start,[(a+.16,c0),(b-.55,c1),(b-.05,min(330.,c1+150.))],[(a,R)],back=j in(1,3),sig=.3); CUT[k].view=view
    a,b=st("empty"); t1=W("b3","It hits",.3); CUT["empty"]=Cut(EMPTY,(-22,8),[(W("b3","And this",.0),2.),(t1,"ru"),(Z_("b4"),355.)],[(a,520)],lead=2.,sig=.45)
def near9(n,c,d=30.):
    """start of a line d degrees before the place where it comes closest to country c"""
    m=MID[IX9[c]]; p=unit(m-n*(m@n)); s=p*math.cos(d*DEG)-np.cross(n,p)*math.sin(d*DEG); return lola(s)
def last(j,c,t,v=34.,sig=.3,a=14.,b=22.,R=2300.):
    """line number j (100 km thick) passes country c at second t; v = degrees a second"""
    n=unit(NORM[j-1]); return Cut(n,near9(n,c),[(t-a/v,30.-a),(t,30.),(t+b/v,30.+b)],[(t,R)],thick=100.,sig=sig)
build()
class View:
    """a camera that goes from place to place: keys (second, lon, lat, radius of the globe[, roll])"""
    def __init__(s,keys): s.K=[(k[0],turn(ll(k[1],k[2]),k[4] if len(k)>4 else 0.),math.log(k[3])) for k in keys]
    def _u(s,t):
        K=s.K; i=0
        while i+1<len(K) and K[i+1][0]<=t: i+=1
        if t<=K[0][0] or i+1>=len(K): return K[0 if t<=K[0][0] else -1],None,0.
        u=(t-K[i][0])/(K[i+1][0]-K[i][0]); return K[i],K[i+1],u*u*(3-2*u)
    def M(s,t): a,b,u=s._u(t); return a[1] if b is None else mix(a[1],b[1],u)
    def R(s,t): a,b,u=s._u(t); return math.exp(a[2] if b is None else a[2]+(b[2]-a[2])*u)
# --- the whole game: second of the hit for every country ----------------------------------------------------------------
TB=dict(a1=st("turbo1")[0]+.10,b1=AT["l1"]+.05,a2=st("turbo2")[0]+.10,b2=AT["l2"]+.05)
def tline(j):
    """second at which line j (0 …) of the fast part is drawn"""
    if j<100: u=(j-9.5)/90; return TB["a1"]+(TB["b1"]-TB["a1"])*u**.72
    u=(j-99.5)/900; return TB["a2"]+(TB["b2"]-TB["a2"])*u**.80
TLINE=np.array([tline(j) if j>=10 else 0. for j in range(1000)])
DUEL={"sg":W("n1","Singapore",.30),"sm":W("n1","San",.30),"mc":W("n1","Monaco",.30),"va":AT["n7"]-.45}; MISS={"va":AT["n4"]-.42,"nr":AT["n5"]-.42}
def thru(lon,lat,bear):
    """normal of the line through a place with this bearing (degrees from north, clockwise)"""
    f=ll(lon,lat); e=unit(np.cross([0,0,1.],f)); n=np.cross(f,e); return unit(np.cross(f,e*math.sin(bear*DEG)+n*math.cos(bear*DEG)))
CUT["sg"]=last(1013,"sg",DUEL["sg"]); CUT["sm"]=last(1020,"sm",DUEL["sm"]); CUT["mc"]=last(1031,"mc",DUEL["mc"]); CUT["va1"]=last(1042,"va",MISS["va"],9.,a=5.,b=5.,R=25484.); CUT["nr1"]=last(1044,"nr",MISS["nr"],9.,a=5.,b=5.,R=25484.); CUT["va2"]=last(1059,"va",DUEL["va"],7.,a=5.,b=5.,R=25484.)
def deaths():
    D=np.full(N9,1e9); K=["l1","l2","l3","l4","l5","l6","j1","j2","j3","j4"]
    for i in range(N9):
        j=int(FIRST[i])
        if 0<=j<10: D[i]=CUT[K[j]].hit[i]
        elif 10<=j<1000: D[i]=TLINE[j]
        elif CC9[i] in DUEL: D[i]=DUEL[CC9[i]]
    return D
DG=deaths(); CUTS=["l1","l2","l3","l4","l5","l6","j1","j2","j3","j4"]; DO=np.full(N9,1e9); [DO.__setitem__(i,v) for i,v in CUT["worst"].hit.items()]; DE=np.full(N9,1e9); [DE.__setitem__(i,v) for i,v in CUT["empty"].hit.items()]
DS=np.sort(DG); left9=lambda t: int((DG>t).sum())
def lineno(t):
    """number of the line that runs at second t"""
    n=0
    for j,k in enumerate(CUTS):
        if t>=CUT[k].a-.3: n=j+1
    if t>=TB["a1"]: n=10+int((TLINE[10:]<=t).sum())
    return n
