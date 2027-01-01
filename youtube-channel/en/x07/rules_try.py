import json,unicodedata
F=json.load(open("facts.json")); N={q["c"]:q for q in F}; f=lambda s: unicodedata.normalize("NFD",s).encode("ascii","ignore").decode().lower()
STAR="dz ao au az ba br bf bi cm cv cf cl cn km cu cd dj dm gq et gh gd gw hn il jo lr ly my mh mr fm ma mz mm nr nz kp pk pa pg py ph kn ws sn sg si sb so ss sr sy st tj tl tg tn tm tv tr us uz ve vn zw bo md hr".split()
BIRD="al bo dm ec eg fj gt kz ki mx md me pg rs ug zm zw".split()
R=[("no sea",lambda q:not q["sea"]),("left",lambda q:q["left"]),("king",lambda q:q["mon"]),("equator",lambda q:q["eq"]),("euro",lambda q:q["euro"]),("star",lambda q:q["c"] in STAR),("letter A",lambda q:"a" in f(q["n"]))]
S=list(F); print(len(set(STAR)),"star flags")
for k,r in R:
    g=[q for q in S if r(q)]; S=[q for q in S if not r(q)]; print(f"\n{k}: {len(g)} gone, {len(S)} left\n   gone:",", ".join(q["n"] for q in sorted(g,key=lambda q:-q["people"])),"\n   left:",", ".join(q["n"] for q in sorted(S,key=lambda q:-q["people"])) if len(S)<110 else "")
tot=sum(q["people"] for q in F); print("\nleft-hand people",round(sum(q["people"] for q in F if q["left"])/tot*100,1),"%; red?")
