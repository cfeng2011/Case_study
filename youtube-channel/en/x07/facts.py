"""facts.json: what is true for each of the 195 countries (rules of film x07). Lists that the data set does not have are written out here and were checked against the sources in meta.json"""
import json,os,unicodedata; D=os.path.dirname(os.path.abspath(__file__)); L=json.load(open(D+"/../x06/lands.json"))
C={q["cca2"].lower():q for q in json.load(open("/tmp/claude-0/s/791909806012/scratchpad/dl/world-countries/package/countries.json"))}
LEFT="gb ie mt cy in pk bd lk np bt th my sg id bn tl jp au nz fj ki nr pg ws sb to tv za na bw zw zm mw mz tz ke ug sz ls mu sc jm bs bb ag kn dm lc vc gd tt gy sr mv".split()
MON="gb au ca nz ag bs bz gd jm pg kn lc vc sb tv ad be dk li lu mc nl no es se va bh bt bn kh jp jo kw my om qa sa th ae sz ls ma to".split()
EURO="at be hr cy ee fi fr de gr ie it lv lt lu mt nl pt sk si es bg ad mc sm va me".split()
EQ="ec co br st ga cg cd ug ke so mv id ki".split()
if __name__=="__main__":
    o=[]
    for q in L:
        c=q["c"]; z=C[c]; o.append(dict(c=c,n=q["n"],area=q["area"],people=q["people"],sea=not z["landlocked"],borders=len(z["borders"]),cap=z["capital"],tld=z["tld"],lang=list(z["languages"].values()),cur=[v["name"] for v in z["currencies"].values()],sub=z["subregion"],reg=z["region"],left=c in LEFT,mon=c in MON,euro=c in EURO,eq=c in EQ))
    json.dump(o,open(D+"/facts.json","w"),indent=0,ensure_ascii=False); print(len(o),"no sea",sum(not q["sea"] for q in o),"left",sum(q["left"] for q in o),len(LEFT),"monarchy",sum(q["mon"] for q in o),len(MON),"euro",sum(q["euro"] for q in o),"equator",sum(q["eq"] for q in o),"no borders",sum(q["borders"]==0 for q in o))
    f=lambda s: unicodedata.normalize("NFD",s).encode("ascii","ignore").decode().lower()
    print("no A:",[q["n"] for q in o if "a" not in f(q["n"])]); print("tld other first letter:",[(q["n"],q["tld"][:1]) for q in o if q["tld"] and f(q["n"])[0]!=q["tld"][0][1]])
    print("capital same letter:",[(q["n"],q["cap"][0]) for q in o if f(q["n"])[0]==f(q["cap"][0])[0]]); print("English:",len([1 for q in o if "English" in q["lang"]]),"Spanish",[q["n"] for q in o if "Spanish" in q["lang"]],"French",len([1 for q in o if "French" in q["lang"]]),"Arabic",len([1 for q in o if "Arabic" in q["lang"]]))
    print("dollar",[q["n"] for q in o if any("dollar" in x.lower() for x in q["cur"])])
