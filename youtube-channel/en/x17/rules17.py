"""x17: which rule hits which state, when it is eaten, and the numbers behind it. python3 rules17.py DLDIR checks everything with the downloaded tables and writes rules17.json"""
import json,os,sys,csv,re; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from geo17 import CODES,NAME
SETS=dict(alone="AK HI",cows="ID IA KS MT NE ND OK SD WY",lake="HI MD MA VT NH NJ CT DE RI WV",river="MN WI IA IL MO KY TN AR MS LA",tower="FL DE LA MS RI IL IN OH IA MO NJ WI MI MN CT AL",first13="DE PA NJ GA CT MA MD SC NH VA NY NC RI",aaah=" ".join(c for c in CODES if NAME[c].endswith("a")),r66="IL MO KS OK TX NM AZ CA",ocean="AK CA OR WA HI TX LA MS AL FL GA SC NC VA MD DE NJ NY CT RI MA NH ME")
SETS={k:v.split() for k,v in SETS.items()}; ORDER=["alone","cows","lake","river","tower","first13","aaah","r66","ocean"]; CO16={"CO"}
def play():
    left=set(CODES); out=[]
    for k in ORDER: z=[c for c in SETS[k] if c in left]; left-=set(z); out.append(z)
    return out,left
OUT,LEFT=play(); WHEN={c:i+1 for i,z in enumerate(OUT) for c in z}; WHEN.update({"CO":10,"UT":99}); HITS={c:[k for k in ORDER if c in SETS[k]] for c in CODES}
if __name__=="__main__":
    D=sys.argv[1]; J=json.load(open(os.path.dirname(os.path.abspath(__file__))+"/geo17.json")); assert LEFT=={"CO","UT"}; assert SETS["alone"]==[c for c in CODES if not J[c]["nb"]]; assert [c for c in CODES if len(J[c]["nb"])==1]==["ME"]; n8=[c for c in CODES if len(J[c]["nb"])==8]; assert n8==["MO","TN"] and max(len(J[c]["nb"]) for c in CODES)==8
    P={r["NAME"]:int(r["POPESTIMATE2025"]) for r in csv.DictReader(open(D+"/census/NST-EST2025-ALLDATA.csv")) if r["SUMLEV"]=="040"}; pop={c:P[NAME[c]] for c in CODES}; cat={}
    for l in open(D+"/census/catl0126.txt"):
        m=re.match(r"^([A-Z][A-Za-z ]+?)\s*\.*:\s+([\d,.]+)\s+([\d,.]+)\s+\d+\s",l)
        if m and m[1] in NAME.values() and m[1] not in cat: cat[m[1]]=float(m[3].replace(",",""))*1000
    cat={c:cat[NAME[c]] for c in CODES}; assert sorted(SETS["cows"])==sorted(c for c in CODES if cat[c]>pop[c]),"cows"; print("cows for every person:",{c:round(cat[c]/pop[c],2) for c in sorted(SETS["cows"],key=lambda c:-cat[c]/pop[c])},"Texas",cat["TX"]/1e6,pop["TX"]/1e6,"next",sorted(((round(cat[c]/pop[c],2),c) for c in CODES if c not in SETS["cows"]),reverse=True)[:3])
    import html; t=max((open(D+"/census/"+f,encoding="latin-1").read() for f in os.listdir(D+"/census") if f.startswith("usgs_")),key=len); x=re.sub(r"[\s|]{2,}"," | ",html.unescape(re.sub(r"<[^>]+>","|",t))); i=x.find("Alabama | Cheaha"); x=x[i:i+6500]; high={}
    for c in CODES: m=re.search(r"(?:\| |^)"+NAME[c]+r" \| (?:(?!\| (?:\d\|)?\d[\d,]* \|).)*?\| (?:\d\|)?(\d[\d,]*) \|",x); high[c]=int(m[1].replace(",",""))
    assert sorted(SETS["tower"])==sorted(c for c in CODES if high[c]<2717),[ (c,high[c]) for c in CODES if (high[c]<2717)!=(c in SETS["tower"])]; print("highest points:",sorted((high[c],c) for c in CODES)[:18])
    AREA=dict(SC=32020,WV=24230,MD=12406,HI=10932,MA=10554,VT=9616,NH=9349,NJ=8723,CT=5543,DE=2489,RI=1545,ME=35380,IN=36420); mi=(3958.8/1300)**2
    from geo17 import area; import numpy as np; got={c:sum(abs(area(np.array(p))) for p in J[c]["rings"])*mi for c in CODES}; sm=sorted((AREA.get(c,got[c]),c) for c in CODES); assert sorted(c for a,c in sm if a<31700)==sorted(SETS["lake"]); print("smallest:",sm[:12],"South Carolina +%.1f %%"%(100*(32020/31700-1)),"Rhode Island fits in",round(31700/1545,1))
    print("eaten:",[(k,z) for k,z in zip(ORDER,OUT)]); left=50; 
    for k,z in zip(ORDER,OUT): left-=len(z); print(k,len(z),"left",left,"people left",round(sum(pop[c] for c in CODES if WHEN[c]>ORDER.index(k)+1)/1e6,1))
    u=sorted(CODES,key=lambda c:-len(HITS[c])); print("most hits:",[(c,len(HITS[c])) for c in u[:14]],"never:",[c for c in CODES if not HITS[c]]); print("A at the end:",len(SETS["aaah"]))
    json.dump(dict(pop=pop,cattle=cat,high=high),open(os.path.dirname(os.path.abspath(__file__))+"/rules17.json","w"),separators=(",",":"))
