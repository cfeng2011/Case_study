"""x14, the rule behind the game. A flag can be the last one only if no other flag carries nothing but dishes that are on it too: if all dishes of Poland are also on the USA, every dish that eats Poland eats the USA as well.
If there is no such flag, the menu with everything that is NOT on it leaves it alone. feat.json: which of the 14 dishes is on which flag (looked at all 195, colors measured in the drawings)"""
import json,os,itertools; D=os.path.dirname(os.path.abspath(__file__)); FE={k:frozenset(v) for k,v in json.load(open(D+"/feat.json")).items()}; CC=list(FE); DISH=["meat","salad","knife","moon","sun","star","orange","milk","blueberries","ketchup","cheese","veggies","licorice","cross"]
def serve(menu,left=None):
    """who is left after every dish"""
    L=list(left or CC); o=[]
    for d in menu: L=[c for c in L if d not in FE[c]]; o.append(L)
    return o
WIN=[w for w in CC if not any(o!=w and FE[o]<=FE[w] for o in CC)]; TWINS={w:[o for o in CC if o!=w and FE[o]==FE[w]] for w in CC}; BLOCK={w:[o for o in CC if o!=w and FE[o]<FE[w]] for w in CC}
def shortest(w):
    D=[d for d in DISH if d not in FE[w]]
    return next(list(q) for k in range(1,len(D)+1) for q in itertools.combinations(D,k) if serve(q)[-1]==[w])
FIX=dict(us="kp",kp="us",fi="gr",gr="fi",ee="bw",bw="ee",pl="id",id="pl",cn="vn",vn="cn",de="be",be="de",ro="td",td="ro")
def why(w):
    """("win",None) | ("twin",flag that tastes the same) | ("way",flag that is always still there)"""
    if w in WIN: return "win",None
    if TWINS[w]: return "twin",FIX.get(w,TWINS[w][0])
    m=max(len(FE[o]) for o in BLOCK[w]); return "way",next(o for o in BLOCK[w] if len(FE[o])==m)
if __name__=="__main__":
    full=serve(DISH[:10]); print("the game:",[len(x) for x in full],full[-1]); print("red, white, blue:",[len(x) for x in serve(("ketchup","milk","blueberries"))]); print("can win:",len(WIN),WIN); print("Albania:",[(d,len(x)) for d,x in zip(("orange","milk","cheese","veggies"),serve(("orange","milk","cheese","veggies")))])
    # the same by brute force: all 2^14 menus
    S=set()
    for m in range(1<<14):
        M={DISH[j] for j in range(14) if m>>j&1}; L=[c for c in CC if not FE[c]&M]; len(L)==1 and S.add(L[0])
    assert S==set(WIN),(S,WIN); print("all 16,384 menus tried: the same eight"); from collections import Counter; n=Counter(why(w)[0] for w in CC); print(n); print({w:shortest(w) for w in WIN}); print([(w,why(w)[1]) for w in("us","gb","in","br","ng","de","jp","mx","ca","au","fr","za","eg","tr","pk","kz","bo","es")])
    json.dump(dict(win=WIN,why={w:why(w) for w in CC},menu={w:shortest(w) for w in WIN}),open(D+"/rule.json","w"))
