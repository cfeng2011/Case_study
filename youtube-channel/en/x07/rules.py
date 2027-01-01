"""x07: the nine rules and what they leave over. Everything that is said or shown about numbers comes from here.
STAR, SUN, STRIPES were read off the flags by eye (pictures: flag-icons); a red disc that stands for the sun counts as a sun."""
import json,os,unicodedata,random; D=os.path.dirname(os.path.abspath(__file__))
F=json.load(open(D+"/facts.json")); N={q["c"]:q["n"] for q in F}; Q={q["c"]:q for q in F}; plain=lambda s: unicodedata.normalize("NFD",s).encode("ascii","ignore").decode().lower()
STAR=set("dz ao au az ba br bf bi cm cv cf cl cn km cu cd dj dm gq et gh gd gw hn il jo lr ly my mh mr fm ma mz mm nr nz kp pk pa pg py ph kn ws sn sg si sb so ss sr sy st tj tl tg tn tm tv tr us uz ve vn zw bo md hr".split())
SUN=set("ag ar uy kz ki kg mw na np mk rw ne bd jp".split())
STRIPES=set("am at be bj bw bg td co cr ee fr ga gm de gn hu id ie it ci lv lt lu mg ml mu mc nl ng pe pl ro ru sl th ua ae ye cg tt".split())
EQLAND=set("ec co br st ga cg cd ug ke so id".split())      # the line crosses the land itself (Maldives and Kiribati: only the water between the islands)
RULES=[("sea",lambda q:not q["sea"]),("left",lambda q:q["left"]),("king",lambda q:q["mon"]),("equator",lambda q:q["c"] in EQLAND),("euro",lambda q:q["euro"]),("star",lambda q:q["c"] in STAR or q["c"] in SUN),("a",lambda q:"a" in plain(q["n"])),("stripes",lambda q:q["c"] in STRIPES),("pyramid",lambda q:q["c"]!="mx")]
HIT=[{q["c"] for q in F if r(q)} for _,r in RULES]
def play(order=range(9),start=None):
    S=[q["c"] for q in F] if start is None else list(start); G=[]
    for i in order: g=[c for c in S if c in HIT[i]]; S=[c for c in S if c not in HIT[i]]; G.append(g)
    return G,S
GONE,LAST=play(); LEFT=[195]
for g in GONE: LEFT.append(LEFT[-1]-len(g))
ROUND={c:i for i,g in enumerate(GONE) for c in g}
if __name__=="__main__":
    for (k,_),g,l,h in zip(RULES,GONE,LEFT[1:],HIT): print(f"{k}: in the world {len(h)}, now {len(g)}, left {l}:",", ".join(N[c] for c in g))
    print("winner",[N[c] for c in LAST]); p=1.
    for a,b in zip(GONE,LEFT): p*=len(a)/b
    print("nine wrong picks by chance: 1 in",round(1/p)); rg=random.Random(1); print({tuple(sorted(play(rg.sample(range(8),8))[1])) for _ in range(300)})
    EU="at be bg hr cy cz dk ee fi fr de gr hu ie it lv lt lu mt nl pl pt ro sk si es se".split(); print("EU left after euro",[N[c] for c in EU if c not in {x for g in GONE[:5] for x in g}]); print("people on the left",round(sum(q["people"] for q in F if q["left"])/sum(q["people"] for q in F)*100,1)); print("names with Q",[n for n in N.values() if n[0]=="Q"],"O",[n for n in N.values() if n[0]=="O"]); S=[c for c in N if c not in {x for g in GONE[:5] for x in g}]; print("left after five",[N[c] for c in S]); print("stars in the world",len(STAR),"no A",195-len(HIT[6]))
