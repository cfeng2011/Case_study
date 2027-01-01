"""x05: the clock of the film, the list of balls and the camera. Small drawings come from ../x04/base.py"""
import sys,os,importlib.util; D=os.path.dirname(os.path.abspath(__file__)); X4=os.path.normpath(D+"/../x04"); sys.path[:0]=[D,D+"/../b3"]
from parade import *
import words,tune
def other(name,file):
    """a module of x04 under another name, because both films have files with the same names"""
    sp=importlib.util.spec_from_file_location(name,f"{X4}/{file}.py"); m=importlib.util.module_from_spec(sp); sys.modules[name]=m; p=list(sys.path); sp.loader.exec_module(m); sys.path[:]=p; return m
B4=other("base4","base"); tag,arrow,dash,bubble,person,panel,shape,fl,wd,pic,art,mixc,kmi,A_=(getattr(B4,k) for k in "tag arrow dash bubble person panel shape fl wd pic art mixc kmi A_".split())
T_=json.load(open(D+"/times.json")); LA=json.load(open(D+"/lands.json")); AT=T_["AT"]; AL={}; CY="#7FE3FF"; PI=math.pi; TOT=json.load(open(D+"/total.json"))
def pic(k,own=0):
    """pictures of this film (crowd) or of x04"""
    if k=="crowd" and k not in B4._w: B4._w[k]=load(D+"/art/crowd.png")
    return B4.pic(k,own)
def SHP(): B4.shape("fra",0,0,1.,0,0); return B4.SH
GROW,SHRINK="#6CF0A0","#FF9F6B"
def al(k):
    if k not in AL: j=json.load(open(f"{D}/audio/{k}.json")); AL[k]=("".join(j["characters"]),j["character_start_times_seconds"],j["character_end_times_seconds"])
    return AL[k]
def W(k,ph,off=0.,n=0):
    """second at which a phrase of line k is said (n: the n-th time it occurs)"""
    X,a,_=al(k); i=-1
    for _ in range(n+1): i=X.index(ph,i+1)
    return AT[k]+a[i]+off
def E_(k,ph,off=0.): X,_,b=al(k); return AT[k]+b[X.index(ph)+len(ph)-1]+off
def Z_(k): return AT[k]+T_["DUR"][k]
MOON={k:B4.MOON[k] for k in "phobos janus enceladus tethys dione ariel charon pluto triton".split()}
NC={q["c"] for q in LA}; LD={q["c"]:q for q in LA}; TX=31709821      # Texas, July 2025, census.gov
TS={k:a for k,a,_ in T_["SHOTS"]}; TS["end"]=T_["END"]
def folks(p): return f"{p/1e9:.2f} billion" if p>=1e9 else f"{p/1e6:,.0f} million" if p>=1e8 else f"{p/1e6:.1f} million" if p>=1e6 else f"{round(p,-3):,}" if p>=1e4 else f"{round(p,-2):,}" if p>=1e3 else str(p)
# when a country is called inside its line, not at the start of it
CALL=dict(mt=("mv","Malta"),ch=("by","Switz"),ye=("ca","Yemen"),gb=("fr","United"),ca=("ca","Canada"),ru=("ru","Russia"),bd=("bd","Bangladesh"),sg=("sg","Singapore"),gw=("gw","Guinea"))
CALL["in"]=("in","India")
def zoomer():
    """how wide the ball in the middle is on the screen"""
    Z=dict(va=430,mc=430,ag=430,mv=400,bh=420,gw=420,ba=430,sg=390,s2=420,by=410,j1=250,nl=440,a2=430,es=420,fr=410,jp=430,r2=300,bd=330,m1=380,br=400,ng=400,pk=400,id=400,us=420,c1=330,cn=380,m2=400)
    Z.update({"is":172,"sr":172,"mn":136,"kz":236,"au":168,"ca":184,"ru":262,"in":430}); near=dict(sr=("Also",.95),mn=("Nobody",1.9),kz=("Here",.95),ca=("From second",2.0)); near["is"]=("Only",.95); t=np.arange(0,T_["END"]+2,1/30); v=np.full(len(t),345.)
    for k,d in Z.items(): a,b=AT[k]-.35,Z_(k)+.1; v[(t>=a)&(t<=b)]=d
    for k,(ph,o) in near.items(): v[(t>=W(k,ph,o))&(t<=Z_(k)+.1)]=330      # after the air is out, the camera comes closer
    a,b=AT["il"]-.2,AT["ss"]-.2; v[(t>=a)&(t<=b)]=262; a=W("au","Texas",-.35); v[(t>=a)&(t<=Z_("a2")+.1)]=400
    for _,cs in words.GROUPS:      # the ones that lose most of their width: room for the size they had
        for c in cs: q=LD[c]["d0"]/LD[c]["d"]; i=(t>=AT[c]-.5)&(t<=AT[c]+.75); v[i]=np.minimum(v[i],700/max(1.,q))
    h=np.hanning(47); h/=h.sum(); v=np.exp(np.convolve(np.pad(np.log(v),23,mode="edge"),h,"valid")); return lambda q: float(np.interp(q,t,v))
def build():
    I=[Item(q["c"],"flag",q["d"],q["l"]) for q in LA]+[Item(k,"moon",d,n,s) for k,(d,n,s) in MOON.items()]+[Item("tx","guest",math.sqrt(TX*TOT["each"]/1e6/PI),"Texas","not a country")]; I.sort(key=lambda q:q.d); g=[q for q in I if q.k=="tx"][0]; I.remove(g); I.insert([q.k for q in I].index("au")+1,g)      # Texas may stand next to Australia
    for q in I: z=LD.get(q.k); q.old,q.p=(z["d0"],z["p"]) if z else (q.d,TX if q.k=="tx" else 0)
    N={q.k:q for q in I}; KEY=[(t,k) for t,k in T_["KEYS"]]
    for t,k in KEY:
        if N[k].kind!="flag": N[k].wake=min(N[k].wake,t)
    for c in NC: N[c].wake=W(*CALL[c]) if c in CALL else AT[c]
    N["pluto"].wake=W("c1","Two",.25); return Parade(I,KEY,zoomer())
