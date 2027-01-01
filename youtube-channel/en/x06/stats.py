"""counts all simulated battles (10,000 different ones for every round) → stats.json: wins of every country in every round, winner of every single battle of round five, and the words for the narration"""
import json,glob,os,sys,collections; D=os.path.dirname(os.path.abspath(__file__)); L=json.load(open(D+"/lands.json")); W="/tmp/claude-0/s/791909806012/scratchpad/work/x06/"; NEED=int(sys.argv[1]) if len(sys.argv)>1 else 10000
SHOWN=dict(r1=20647,r2=5390,r3=32,r4=549,r5=15193)
def words(n):
    A="zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); B="_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
    if n<20: return A[n]
    if n<100: return B[n//10]+("-"+A[n%10] if n%10 else "")
    if n<1000: return A[n//100]+" hundred"+(" "+words(n%100) if n%100 else "")
    return words(n//1000)+" thousand"+(" "+words(n%1000) if n%1000 else "")
o={}; five=[]
for r in SHOWN:
    R={}
    for f in sorted(glob.glob(W+f"[bc]_{r}_*.out"))+([W+"q1.out"] if r=="r1" and os.path.exists(W+"q1.out") else []):
        for l in open(f):
            q=l.split()
            if len(q)==18 and q[0]=="R": R[int(q[1])]=(int(q[2]),float(q[7]),int(q[5]))
    k=sorted(R); k=[SHOWN[r]]+[x for x in k if x!=SHOWN[r]]; n=min(NEED,len(k)); k=sorted(k[:n]); w=[0]*195; tiny=burn=0
    for x in k: w[R[x][0]]+=1; tiny+=R[x][1]<.05; burn+=R[x][2]>0
    o[r]=dict(n=n,wins=w,tiny=tiny); top=sorted(range(195),key=lambda i:-w[i])[:8]; print(r,n,"battles;",[(L[i]["n"],w[i],f"{100*w[i]/n:.1f}%") for i in top],"| tiny winner",f"{tiny/n:.1%}","| never won:",sum(x==0 for x in w))
    if r=="r5": five=[R[x][0] for x in k]; o["shown5"]=k.index(SHOWN[r])
T=[sum(o[r]["wins"][i] for r in SHOWN) for i in range(195)]; N=sum(o[r]["n"] for r in SHOWN); top=sorted(range(195),key=lambda i:-T[i]); it=[q["c"] for q in L].index("it")
print("all",N,[(L[i]["n"],T[i]) for i in top[:10]],"least:",[(L[i]["n"],T[i]) for i in top[-5:]],"Italy",T[it],"round five",o["r5"]["wins"][it])
nm=lambda i: {"United States":"the United States"}.get(L[i]["n"],L[i]["n"]); lo=min(T)
o.update(total=T,battles=N,five=five,words=dict(IT5=words(o["r5"]["wins"][it])+" of them",N1=nm(top[0]),N2=nm(top[1]),N3=nm(top[2]),N4=nm(top[3]),N5=nm(top[4]),IT=words(T[it]).capitalize(),LEAST=words(lo)))
json.dump(o,open(D+"/stats.json" if "write" in sys.argv else W+"stats.json","w")); print(o["words"])
