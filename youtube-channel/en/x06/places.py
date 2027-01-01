"""places.txt: the place of every country in the five battles of the film and its wins in all battles (own first comment)"""
import json,os; D=os.path.dirname(os.path.abspath(__file__)); W="/tmp/claude-0/s/791909806012/scratchpad/work/x06/"; L=json.load(open(D+"/lands.json")); st=json.load(open(D+"/stats.json")); S=dict(r1=20647,r2=5390,r3=32,r4=549,r5=15193); P=[[0]*5 for _ in L]
SH={"United States":"USA","United Kingdom":"UK","St. Vincent and the Grenadines":"St. Vincent","Saint Vincent and the Grenadines":"St. Vincent","Saint Kitts and Nevis":"St. Kitts","Antigua and Barbuda":"Antigua","Trinidad and Tobago":"Trinidad","Bosnia and Herzegovina":"Bosnia","United Arab Emirates":"UAE","Central African Republic":"Central African Rep."}
for j,(r,s) in enumerate(S.items()):
    n=195
    for l in open(W+f"{r}_{s}.txt"):
        q=l.split()
        if q and q[0]=="E": P[int(q[3])][j]=n; n-=1
    assert n==1; w=[i for i in range(195) if P[i][j]==0]; assert len(w)==1; P[w[0]][j]=1; print(r,[L[i]["n"] for j_ in range(1,4) for i in range(195) if P[i][j]==j_])
T=st["total"]; o=sorted(range(195),key=lambda i:L[i]["n"])
a=f"Where did YOUR country finish? Its places in the five rounds (equal, land, people, money, upside down), and then how many of all {st['battles']:,} battles it won:\n\n"+"\n".join(f"{SH.get(L[i]['n'],L[i]['n'])} {P[i][0]}, {P[i][1]}, {P[i][2]}, {P[i][3]}, {P[i][4]}: {T[i]}" for i in o)+"\n\nA win means: the last planet left. Who beat the odds in your favorite round?"
open(D+"/places.txt","w").write(a); print(len(a)); json.dump(P,open(W+"places.json","w"))
b=sorted(range(195),key=lambda i:sum(P[i])); print("best sums",[(L[i]["n"],P[i],sum(P[i])) for i in b[:8]],"worst",[(L[i]["n"],P[i]) for i in b[-3:]])
