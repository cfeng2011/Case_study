"""x10, part 1: the clock of the chain reaction: which country goes at which second (strict() checks that nobody goes too early and nobody stays too long), how many neighbors everybody has left, the cameras"""
import sys,os; H10=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H10,H10+"/../b3"]
import words
from kit import *
import neigh
LAB=json.load(open(H10+"/labels.json")); LP_=np.array([ll(*LAB[c][:2]) for c in CC9]); RIN=np.array([LAB[c][2] for c in CC9]); EA=np.array([IX9[a] for a,b in neigh.PAIRS]); EB=np.array([IX9[b] for a,b in neigh.PAIRS]); NBI=[[] for _ in range(N9)]
for a,b in zip(EA.tolist(),EB.tolist()): NBI[a].append(b); NBI[b].append(a)
N0=np.array([len(x) for x in NBI]); KR={c:k for c,(k,w) in neigh.RND.items()}; KW={c:w for c,(k,w) in neigh.RND.items()}
def wave(k,w): return [c for c in neigh.C if neigh.RND[c]==(k,w)]
G_={}      # code -> second at which the country goes
def at(t,*cs,d=.10):
    for n,c in enumerate(cs): assert c not in G_,c; G_[c]=t+d*n
def spread(a,b,cs):
    cs=[c for c in cs if c not in G_]; [G_.__setitem__(c,a+(b-a)*(n+.5)/len(cs)) for n,c in enumerate(cs)]
def near(a,b,view,cs,gap=.07):
    """the others: when the camera passes them"""
    cs=[c for c in cs if c not in G_]; T=np.arange(a,b,.04); F=np.array([view.M(t)[2] for t in T]); L=sorted((float(T[int(np.argmax(F@LP_[IX9[c]]))]),c) for c in cs); last=a-gap
    for t,c in L: last=max(t,last+gap); G_[c]=last
V={}
# --- round 1: the islands ------------------------------------------------------------------------------------------
k="a4"; NAMED=(("Japan","jp",138,36,700),("The Phil","ph",122,11,760),("Sri Lanka","lk",80,8,820),("Madagascar","mg",48,-19,820),("Iceland","is",-22,60,760),("Cuba","cu",-75,20,900),("Jamaica","jm",-74,17,960),("New Zealand","nz",174,-38,720))
V["isles"]=Glide([(st("isles")[0]-.4,150,30,560)]+[(W(k,w,.05),lo,la,R) for w,c,lo,la,R in NAMED]+[(W(k,"All gone",.2),165,-18,640),(AT["a5"]+.1,136,-24,820),(Z_("a6"),134,-22,840),(Z_("a6")+.9,60,10,470)],.16)
for w,c,*_ in NAMED: at(W(k,w,.14),c)
at(AT["a5"]-.25,"au"); near(W(k,"Japan",.05),AT["a5"]+.2,V["isles"],wave(1,1))
# --- round 2 ---------------------------------------------------------------------------------------------------------
k="b2"; at(W(k,"Gone",.10),"pt"); at(W(k,"Gone",.10,1),"dk"); at(W(k,"Gone",.10,2),"ie","gb",d=.16); k="b3"; at(W(k,"Gone",.10),"ls"); at(W(k,"Gone",-.05),"qa"); at(W(k,"And Lesotho",-.25),"va","sm","mc",d=.13); at(W("b2","Gone",.45),"gm"); at(AT["b4"]+.25,"ht","do",d=.14)
at(AT["b8"]+.42,"ca"); at(W("b9","gone",.15),"us"); k="b9"; at(W(k,"Timor",.20),"tl"); at(W(k,"Papua",.20),"pg"); at(W(k,"Gone",.10),"id"); at(W(k,"Indonesia",-.25),"kr"); at(W(k,"Indonesia",.25),"bn"); at(W(k,"Malaysia",.35),"my")
# --- round 3 ---------------------------------------------------------------------------------------------------------
k="c2"; [at(W(k,w,.30),c) for w,c in (("Nepal","np"),("Bhutan","bt"),("Mongolia","mn"),("Moldova","md"),("Liech","li"),("Andorra","ad"))]; k="c3"; [at(W(k,w,.30),c) for w,c in (("Uruguay","uy"),("Mexico","mx"),("Morocco","ma"),("The Neth","nl"),("Sweden","se"))]
spread(W(k,"Twenty",.0),Z_(k)+.1,wave(3,1)); k="c5"; at(W(k,"Goodbye",.12),"es"); spread(AT[k]+.2,W(k,"Goodbye",-.3),[c for c in wave(3,2) if c!="om"]); at(AT["c6"]+.35,"om"); at(W("c6","two",.25),"sa")
# --- round 4 ---------------------------------------------------------------------------------------------------------
k="e2"; at(W(k,"Gone",.10),"cl"); [at(W(k,w,.15),c) for w,c in (("Colombia","co"),("Venezuela","ve"),("Paraguay","py"),("Argentina","ar"),("Peru","pe"),("Bolivia","bo"))]; at(W(k,"Gone",.05,1),"gy","sr",d=.14); at(W("e7","not enough",.20),"br")
k="f1"; at(AT[k]+.35,"kh","ps",d=.3); at(W(k,"Gone",.12),"in"); [at(W(k,w,.14),c) for w,c in (("Vietnam","vn"),("Thailand","th"),("Laos","la"),("Iraq","iq"))]; at(W(k,"Laos",.40),"mm","pk",d=.14); at(W(k,"Thailand",.30),"il","jo",d=.12); at(W(k,"Iraq",.45),"sy")
k="g2"; at(AT[k]-.35,"al","ba",d=.15); [at(W(k,w,.14),c) for w,c in (("Belgium","be"),("Latvia","lv"),("Greece","gr"),("Bulgaria","bg"),("Croatia","hr"))]; at(W(k,"Belgium",.42),"lu"); at(W(k,"Latvia",.36),"lt"); at(W(k,"Latvia",.50),"me","mk",d=.10); at(W(k,"Greece",.40),"by")
at(Z_("g4")+.06,"fr"); at(Z_("g5")+.05,"rs","ro","si",d=.12); k="g6"; [at(W(k,w,.16),c) for w,c in (("Italy","it"),("Switz","ch"),("Hungary","hu"))]; k="g8"; [at(W(k,w,.16),c) for w,c in (("Austria","at"),("Ukraine","ua"),("Germany","de"))]; k="g10"; [at(W(k,w,.16),c) for w,c in (("Poland","pl"),("Czechia","cz"),("Slovakia","sk"))]
k="h1"; HW_=(("Ghana","gh",1),("Egypt","eg",2),("Nigeria","ng",3),("Kenya","ke",3),("Sudan","sd",4),("Tanzania","tz",5),("DR Congo","cd",6),("South Africa","za",7)); AF=set("bi dj er gh gn mw mr sn so tg dz bj eg et ci rw bf ke ly ml ng cm ne sd ug td cg ss tz ao cf cd mz na za zm zw bw".split()); ta={}
for w,c,n in HW_: at(W(k,w,.14),c); ta.setdefault(n,W(k,w,.14))
TA=[W(k,"fights",-.2),ta[2]-.08,ta[3]-.16,ta[4]-.10,ta[5]-.10,ta[6]-.05,ta[7]-.10,Z_(k)+.35]      # a wave may begin when the one before it is over
for n in range(7): spread(TA[n]+(.0 if n else 0),TA[n+1]-.02,[c for c in wave(4,n+1) if c in AF])
at(AT["h5"]-.22,"bw")
# --- round 5 ---------------------------------------------------------------------------------------------------------
k="j3"; at(W(k,"Gone",.10),"ru"); [at(W(k,w,.15),c) for w,c in (("Armenia","am"),("Georgia","ge"),("Kyrgyz","kg"),("Tajik","tj"),("Türkiye","tr"),("Turkmen","tm"))]; at(AT["j7"]-.95,"az","ir","af","kz","uz","cn",d=.11)
assert len(G_)==195,(len(G_),set(neigh.C)-set(G_)); DG=np.array([G_[c] for c in CC9]); BAD=neigh.strict([(G_[c],c,KR[c]) for c in G_]); BAD and print("ORDER:",BAD); DS=np.sort(DG); left=lambda t: int((DG>t).sum()); RO=["r1","r2","r3","sam","r5"]; RT=[TS[k] for k in RO]; RNO=lambda t: sum(t>=a for a in RT)
def count(t,D=None):
    """neighbors that everybody has left at second t, and the second of the last loss"""
    D=DG if D is None else D; n=np.zeros(N9,int); l=np.full(N9,-99.); a,b=D[EA],D[EB]; np.add.at(n,EA,b>t); np.add.at(n,EB,a>t); np.maximum.at(l,EA,np.where(b<=t,b,-99.)); np.maximum.at(l,EB,np.where(a<=t,a,-99.)); return n,l
if __name__=="__main__": print("in order" if not BAD else "NOT in order",[f"{k}:{left(TS[k])}" for k in TS]); print({k:round(v,1) for k,v in sorted(G_.items(),key=lambda x:x[1])})
