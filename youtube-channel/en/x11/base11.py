"""x11, part 1: the clock of the sea: how high it stands at every second (the voice calls out the countries in the real order), when every country goes, the cameras"""
import sys,os; H11=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H11,H11+"/../b3"]
import words
from kit import *
from sea11 import Sea
LAB=json.load(open(H11+"/../x10/labels.json")); LP_=np.array([ll(*LAB[c][:2]) for c in CC9]); RIN=np.array([LAB[c][2] for c in CC9]); J_=json.load(open(H11+"/levels.json")); LV=np.array([J_["level"][c] for c in CC9]); ORD=[IX9[c] for c in J_["order"]]; _z=np.load(H11+"/share.npz"); SHARE=_z["share"]; SORT=_z["sorted"].astype(np.float32); WIN=IX9["tj"]
def share(i,l):
    """how much of country i is underwater when the sea stands at l meters"""
    l=min(max(l,0.),8999.); k=int(l); f=l-k; return float(SHARE[i,k]*(1-f)+SHARE[i,k+1]*f)/65535
class Curve:
    """level of the sea through the time: keys (second, meters), in between the same factor every second"""
    def __init__(s,K):
        s.t=np.array([k[0] for k in K]); s.y=np.log(np.array([k[1] for k in K])+8.); bad=[(round(a,2),round(b,2),K[i],K[i+1]) for i,(a,b) in enumerate(zip(s.t,s.t[1:])) if b<a-1e-6]; assert not bad,bad; assert (np.diff(s.y)>-1e-9).all(),[K[i:i+2] for i in np.flatnonzero(np.diff(s.y)<0)]
    def __call__(s,t): return float(np.exp(np.interp(t,s.t,s.y))-8.)
    def when(s,l):
        """first second at which the sea is higher than l"""
        y=math.log(l+8.); i=int(np.searchsorted(s.y,y-1e-12))
        if i>=len(s.y): return 1e9
        if i==0: return float(s.t[0])
        a,b=s.y[i-1],s.y[i]; return float(s.t[i-1]+(s.t[i]-s.t[i-1])*((y-a)/(b-a) if b>a else 1.))
L_=lambda c: float(LV[IX9[c]])
def named(k,*w,off=.18): return [(W(k,ph,off,*( [n] if n else [])),L_(c)) for ph,c,n in (q if len(q)==3 else (*q,0) for q in w)]
# --- opening -------------------------------------------------------------------------------------------------------
_w0,_w1=W("o5","keeps"),W("o5","only one",.35); LO=Curve([(0.,0.),(W("o1","underwater"),.3),(W("o2","Gone",.02),L_("nl")),(W("o2","Denmark",.1),3.5),(W("o2","Gone",.02,1),L_("dk")),(W("o2","Germany",.1),40.),(W("o2","Gone",.02,2),L_("de")),(Z_("o4"),215.),(_w0,260.),(_w1,3290.),(1e6,3291.)])
# --- the game --------------------------------------------------------------------------------------------------------
K=[(0.,0.),(TS["low"],0.),(W("a1","Two meters"),.8)]+named("a1",("The Mal","mv"),("Tuvalu","tv"),("Kiribati","ki"),("The Marsh","mh"),("The Bah","bs"),("the Neth","nl"))+named("a2",("Bangla","bd"),("Singa","sg"),("Qatar","qa"),("Denmark","dk"))
K+=[(W("a3","At twenty"),27.),(W("a3","finds"),27.08),(Z_("a4")+.1,28.7),(AT["a6"]+.5,28.75)]+named("a7",("Vatican","va"),("Estonia","ee"),("Cuba","cu"))+[(W("a7","One hundred"),65.),(W("c1","So let"),65.3),(AT["c2"]-.1,80.)]
K+=named("c2",("Ireland","ie"),("Belgium","be"),("Indonesia","id"),("The United","gb"))+[(W("c2","higher"),110.5)]+named("c2",("Poland","pl"),("Ukraine","ua"))+[(Z_("c3"),169.),(W("c4","That"),172.),(W("c4","Gone",.05),L_("fr"))]
K+=named("c5",("Germany","de"),("Russia","ru"),("Australia","au"),("Brazil","br"),("Egypt","eg"),("Japan","jp"),("Argentina","ar"))+[(AT["c6"],275.5),(AT["c9"],276.),(W("c10","Three hundred"),316.),(W("c10","Gone",.05),L_("bo"))]
K+=[(W("d1","Tower",.3),330.),(Z_("d1"),334.)]+named("d2",("Italy","it"),("Canada","ca"),("The USA","us"),("Peru","pe"),("Norway","no"))+[(AT["d4"]+.2,455.),(Z_("d4")+.15,L_("es")),(W("d5","Khalifa",.25),828.),(AT["d9"]-.1,829.)]
K+=named("d9",("Mexico","mx"),("South","za"),("Switz","ch"))+[(AT["d12"],1101.),(W("d12","longer",.1),L_("zm")),(W("d12","China is",.5),L_("cn")),(AT["e1"],1160.),(W("e1","One thousand",.9),1400.),(Z_("e1"),1402.),(W("e3","Bye",-.1),1515.),(W("e3","Bye",.15),L_("np")),(AT["f1"]-.1,1518.)]
K+=named("f1",("Burundi","bi"),("Afghan","af"),("Rwanda","rw"))+[(Z_("f1"),1600.),(Z_("f3"),1601.)]+named("f4",("Armenia","am"),("Andorra","ad"),("Lesotho","ls"))+[(AT["f6"]+.5,2190.),(W("f6","Two thousand five",.6),2500.),(W("f6","Two thousand seven",.6),2700.),(W("f6","Kyrgyzstan",.15,1),L_("kg")),(W("f6","Bhutan",.18,1),L_("bt")),(AT["f8"],2775.),(Z_("f8"),3300.),(AT["g1"],3320.),(AT["g2"]-.1,3600.),(W("g2","five thousand"),5100.),(Z_("g2")-.2,5300.),(W("g3","Eight"),8840.),(Z_("g3"),8845.)]
LG=Curve(K); DG=np.array([LG.when(LV[i]) for i in range(N9)]); DG[WIN]=1e9; DO=np.array([LO.when(LV[i]) for i in range(N9)]); DS=np.sort(DG); left=lambda t,D=None: int(((DG if D is None else D)>t).sum())
# many at the same moment: at least a little apart, in the right order
_l=-9.
for i in ORD:
    if DG[i]<1e8: DG[i]=max(DG[i],_l+.045); _l=DG[i]
DS=np.sort(DG)
def level(t): return LO(t) if t<TS["rules"] else LG(t)
V={}; GX,GY=690.,548.
if __name__=="__main__":
    print("total",END,{k:(left(a),round(LG(a+.01),1)) for k,a in TS.items()}); nm=lambda i: NM9[i]
    for k,a in TS.items(): b=TE[k]; q=[(nm(i),round(float(DG[i]),1)) for i in ORD if a<=DG[i]<b]; print(k,round(a,1),round(b,1),len(q),q[:3],q[-2:])
