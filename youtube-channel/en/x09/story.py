"""x09: looks for the game that is shown. Every line is a random line; the first ten are picked one by one so that every surprise comes up, the rest is one long random run (seed).
python3 story.py → story.json"""
import sys; from lib9 import *
I=lambda q:[IX[c] for c in q.split()]; rg=np.random.default_rng(9)
P=Z["pts"]; off=np.concatenate([[0],np.cumsum(Z["n"])]); cen=np.array([P[a:b].mean(0) for a,b in zip(off,off[1:])]); lat=np.degrees(np.arcsin(cen[:,2]/np.linalg.norm(cen,axis=1))); lon=np.degrees(np.arctan2(cen[:,1],cen[:,0]))
N=rnd(8000000,2027); H=hits(N); al=np.ones(len(CC),bool); G=[]
SAFE="va mc nr sm"
def pick(need="",spare="",lo=0,hi=99,test=None,any_="",what=""):
    """a random line that falls into the wanted group; lo..hi countries that are still in the game"""
    new=(H&al); k=new.sum(1); a=(k>=lo)&(k<=hi)&~new[:,I(SAFE+" "+spare)].any(1)
    if need: a&=new[:,I(need)].all(1)
    if any_: a&=new[:,I(any_)].any(1)
    c=np.flatnonzero(a)
    if test is not None: c=np.array([i for i in c[:4000] if test(i)],int)
    j=c[0]; al[H[j]]=False; G.append(N[j]); print(f"{len(G):2} {what:12} {len(c):6} candidates, {k[j]:2} gone, {al.sum():3} left:",", ".join(NM[i] for i in np.flatnonzero(new[j])),N[j].round(4)); return j
fr=[p for p in range(NP) if WHO[p]==IX["fr"]]; gf=[p for p in fr if -55<lon[p]<-51 and 2<lat[p]<6]; of=[p for p in fr if p not in gf]

mid=lambda c: cen[[p for p in range(NP) if WHO[p]==IX[c]][0]]
dist=lambda i,v: float(abs(N[i]@v)*6371)      # km from the line to a point
# --- the game: big line | France, hit in South America | China, Japan, Germany ... | Chile | Kiribati | the Philippines and Brazil | four quick ones -----------------
def typical(need,spare,lo,hi,seed=0):
    new=(H&al); k=new.sum(1); a=~new[:,I(SAFE+" "+spare)].any(1)&(k>=lo)&(k<=hi)
    if need: a&=new[:,I(need)].all(1)
    c=np.flatnonzero(a); return c[np.argsort(-k[c],kind="stable")]
def take(i,what): new=H[i]&al; al[H[i]]=False; G.append(N[i]); print(f"{len(G):2} {what:16} {new.sum():2} gone, {al.sum():3} left:",", ".join(NM[x] for x in np.flatnonzero(new)),"| again:",", ".join(NM[x] for x in np.flatnonzero(H[i]&~al&~new)))
if __name__=="__main__":
    for i,w in((73517,"the big one"),(1405038,"French Guiana"),(1538917,"from Spain to Japan"),(3532,"Chile"),(6113,"Kiribati"),(46051,"the Philippines")): take(i,w)
    for need,lo,hi,sp in(("gb",6,7,"tr in bd pk eg cu"),("",5,6,"tr in bd pk cu"),("",5,6,"tr in bd cu"),("",4,5,"tr bd cu")): take(typical(need,sp,lo,hi)[0],"quick")
    RUN,FAT,NF=int(sys.argv[1]) if len(sys.argv)>1 else 100011,524866,59; n1=np.concatenate([np.array(G),rnd(990,RUN)]); h1=hits(n1); n2=rnd(NF,FAT); h2=hits(n2,100.); A=np.concatenate([n1,n2]); h=np.concatenate([h1,h2]); first=np.where(h.any(0),h.argmax(0),-1)
    lv=[int((~h[:k].any(0)).sum()) for k in range(len(A)+1)]; print("left after 1,2,3,6,10,20,50,100,300,500,1000:",[lv[k] for k in(1,2,3,6,10,20,50,100,300,500,1000)],"end:",[CC[i] for i in np.flatnonzero(first<0)])
    print("after 100:",[NM[i] for i in np.flatnonzero(~h[:100].any(0))]); print("last ones:",sorted([(int(first[i])+1,NM[i]) for i in range(len(CC)) if first[i]>=60])); m=sorted((int(first[i])+1,NM[i]) for i in range(len(CC)) if 10<=first[i]<100); print("11 to 100:",m)
    json.dump(dict(n=A.round(12).tolist(),first=first.tolist(),left=lv,thick=1000),open(D9+"/story.json","w")); print("story.json",len(A),"lines")
