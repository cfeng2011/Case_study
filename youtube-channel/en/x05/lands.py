"""lands.json of x05: every country gets the same land per person, so its ball is as big as its people need.
python3 lands.py POP.json   (World Bank SP.POP.TOTL, CC BY 4.0; Vatican City: its own count of residents, 880)"""
import json,sys,math,os
D=os.path.dirname(os.path.abspath(__file__)); YEAR="2025"
d=json.load(open(sys.argv[1]))[1]; P={q["country"]["id"].lower():q["value"] for q in d if q["date"]==YEAR and q["value"]}; P["va"]=880
L=json.load(open(D+"/../x04/lands.json")); T=sum(P[q["c"]] for q in L); A=sum(q["a"] for q in L); sh=A/T
for q in L: q["p"]=P[q["c"]]; q["d0"]=q["d"]; q["d"]=math.sqrt(q["p"]*sh/math.pi)
L.sort(key=lambda q:q["d"]); json.dump(L,open(D+"/lands.json","w"),ensure_ascii=False); json.dump(dict(people=T,land=A,each=sh*1e6),open(D+"/total.json","w")); print(T,"people",round(A),"km2",round(sh*1e6),"m2 each =",round(sh*1e6/7140,2),"soccer fields"); print(" ".join(q["c"] for q in L))
r0={q["c"]:195-i for i,q in enumerate(sorted(L,key=lambda q:q["d0"]))}; r1={q["c"]:195-i for i,q in enumerate(L)}; N={q["c"]:q for q in L}
for c in "va mc ag is mv mt sr bh gw ba mn sg by ch nl kz au ca ye es fr gb jp ru bd br ng pk id us cn in".split(): q=N[c]; print(c,q["p"],"d",round(q["d"],1),"was",round(q["d0"],1),"x",round(q["d"]/q["d0"],3),"place",r0[c],"->",r1[c])
s=0
for q in L[::-1][:7]: s+=q["p"]
print("last seven",round(100*s/T,2),"%; all on 1 m2 each:",round(math.sqrt(T/1e6/math.pi),1),"km, around",round(math.pi*math.sqrt(T/1e6/math.pi)),"km; Texas",round(math.sqrt(31709821*sh/math.pi),1)); print("ca/in land",N["ca"]["a"]/N["in"]["a"],"people",N["in"]["p"]/N["ca"]["p"],"ru/bd land",N["ru"]["a"]/N["bd"]["a"]); print("10 to 12 million:",[q["c"] for q in L if 10e6<q["p"]<12e6])
