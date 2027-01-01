"""the 195 countries and what makes them heavy in the five rounds → lands.json; the parameter files of the simulation"""
import json,os,sys; D=os.path.dirname(os.path.abspath(__file__)); L=json.load(open(D+"/../x05/lands.json"))
PAR=dict(GM=3.2e7,eps=.03,Rf=150,rmin=5.,a0=190,a1=900,e0=.02,tau=150,ramp=60,t0=8,rs=45,out=2600,bite=.55)
def build():
    S="/tmp/claude-0/s/791909806012/scratchpad/dl/"; C={q["cca2"].lower():q["cca3"] for q in json.load(open(S+"world-countries/package/countries.json"))}; C["xk"]="XKX"
    G={q["countryiso3code"]:(q["value"],q["date"]) for q in json.load(open(S+"wbgdp/gdp.json"))[1] if q["value"]}; o=[]
    for q in L: g=G.get(C[q["c"]],(None,None)); o.append(dict(c=q["c"],n=q["n"],area=q["a"],people=q["p"],money=g[0],year=g[1]))
    o.sort(key=lambda q:-q["area"]); json.dump(o,open(D+"/lands.json","w"),indent=0); return o
def weights():
    o=json.load(open(D+"/lands.json")); a=[q["area"] for q in o]; lo=min(q["money"] for q in o if q["money"]); m=[q["money"] or dict(kp=1.7e10).get(q["c"],lo) for q in o]
    return o,dict(r1=[1.]*len(o),r2=a,r3=[q["people"] for q in o],r4=m,r5=a[::-1])
if __name__=="__main__":
    build(); o,w=weights(); W=sys.argv[1]
    for k,v in w.items(): open(f"{W}/{k}.txt","w").write("".join(f"{a} {b}\n" for a,b in PAR.items())+f"masses {len(v)}\n"+" ".join(f"{x:.10g}" for x in v)+"\n")
    print(len(o),[q["c"] for q in o][:8],[q["c"] for q in o][-6:])
