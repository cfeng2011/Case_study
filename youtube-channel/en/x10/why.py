"""why.py: the story of one country in film x10, for answering comments: python3 why.py "Poland" [France …]; without a name: why.json for all 195"""
import sys,json; from neigh import *
def story(c):
    k,w=RND[c]; al={q for q in C if RND[q]>=(k,w)}; now=[q for q in NB[c] if q in al]; gone=sorted((RND[q],NM[q]) for q in NB[c] if q not in al); last=[n for r,n in gone if r==(max(r for r,_ in gone) if gone else 0)]
    return dict(country=NM[c],neighbors=len(NB[c]),names=sorted(NM[q] for q in NB[c]),round=k,wave=w,need=k,left=sorted(NM[q] for q in now),lost=[f"{n} (round {r[0]})" for r,n in gone],last_straw=last,before=sum(RND[q]<(k,w) for q in C),longer=sum(RND[q]>(k,w) for q in C))
if __name__=="__main__":
    A={c:story(c) for c in C}
    if len(sys.argv)<2: json.dump(A,open(D10+"/why.json","w"),indent=0,ensure_ascii=False); print("why.json",len(A)); sys.exit()
    for n in sys.argv[1:]:
        for c,a in A.items():
            if n.lower() in a["country"].lower() or n.lower()==c: print(f"{a['country']}: {a['neighbors']} neighbors, out in round {a['round']} (wave {a['wave']}) with {len(a['left'])} left {a['left']}; lost: {', '.join(a['lost'])}; last straw: {a['last_straw']}; {a['before']} countries went before, {a['longer']} stayed longer")
