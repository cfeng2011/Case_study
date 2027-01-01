"""meta.json for x14: title, description with the menu (which dish ate which flag), the shortest menus of the eight winners and the small print, tags; comment.txt = the first comment"""
import json,os,sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
import rule as RU
from base14 import SN9,IX9,NAMES,MEANS
T=json.load(open(D+"/times.json")); mm=lambda t: f"{int(t)//60}:{int(t)%60:02}"; st=lambda n: next(a for m,s,a,b in T["ST"] if m==n); R=json.load(open(D+"/rule.json")); assert len(R["win"])==8
SH={"Papua New Guinea":"PNG","Central African Republic":"CAR","Dominican Republic":"Dominican R."}
nm=lambda q: SH.get(SN9[IX9[q]],SN9[IX9[q]]); W_={"meat":"animals","salad":"plants","knife":"weapons","moon":"moons","sun":"suns","star":"stars","orange":"orange","milk":"white","blueberries":"blue","ketchup":"red","cheese":"yellow","veggies":"green","licorice":"black","cross":"crosses"}; DN={"meat":"Animal crackers","salad":"Salad","knife":"Knife and fork","moon":"Croissants","sun":"Fried eggs","star":"Sprinkles","orange":"Orange","milk":"Milk","blueberries":"Blueberries","ketchup":"Ketchup","cheese":"Cheese","veggies":"Broccoli","licorice":"Licorice","cross":"Hot cross buns"}
left=list(RU.CC); L=[]
for d in RU.DISH[:10]: g=sorted(nm(c) for c in left if d in RU.FE[c]); left=[c for c in left if d not in RU.FE[c]]; L.append(f"{DN[d]} = {W_[d]} ({len(g)}): {', '.join(g)}")
assert left==["jm"]
CH=[("guest","One hungry black hole"),("menu","The menu"),("r_meat","Animal crackers"),("r_salad","Salad"),("r_knife","Knife and fork"),("r_moon","Croissants"),("r_sun","Fried eggs"),("r_star","Sprinkles"),("r_orange","An orange"),("r_milk","Milk"),("guess","19 flags left: make your guess"),("r_ketchup","Just a little ketchup"),("stop","Somebody is cheating"),("quiz2","How many flags can win?"),("why","Why the USA can't win"),("table","Find your flag"),("save","Dish number 15")]
d=f"""A hungry black hole orders a dish. If it's on your flag, even if it's tiny, your flag gets eaten. 195 flags are on the table, and only one survives. But somebody is cheating...

"""+"\n".join(f"{mm(st(a))} {x}" for a,x in CH)+"""

WHO ATE YOUR FLAG?
"""+"\n".join(L)+"""
Still on the table: Jamaica

ONLY 8 FLAGS CAN EVER BE THE LAST ONE. Their shortest menus:
"""+"\n".join(f"{nm(q)}: {', '.join(W_[x] for x in RU.shortest(q))}" for q in ("jm","bt","al","am","ma","bd","ng","ua"))+"""

The small print, for the curious:
- I tried all 16,384 menus you can make from 14 dishes. Your flag can't be the last one if another flag has nothing but dishes that are on your flag, too.
- Coats of arms count, and so do both sides of Paraguay. Gold counts as yellow.
- Moon or sun? The country decides: Palau and Laos show a full moon, the circles of Bangladesh, Japan and Niger are suns.
- The list: 193 members of the United Nations plus its 2 observer states, Vatican City and Palestine. That is a counting rule, not an opinion.

Flags: flag-icons (MIT license). Paraguay's back: Wikimedia Commons
Sources: @PY@ @MT@ @PW@ @BR@ @VU@ @JM@

Animation made with code. Narration is an AI voice.

#flags #countries #blackhole"""
SRC=json.load(open(D+"/src.json"))
for k,v in SRC.items(): d=d.replace("@"+k+"@",v)
m=dict(title="If Your FLAG Has THIS, the BLACK HOLE Eats It! (195 Flags, 1 Survivor)",description=d,tags=["if your flag has this","flag elimination","countries elimination","flags of the world","does your flag have","black hole","country flags","flag quiz","guess the flag","country elimination","countryballs","flag game","195 countries","flag facts","last flag standing","star on your flag","animal on your flag","sun or moon on your flag","geography","vexillology"])
assert len(m["title"])<=100 and "<" not in d and ">" not in d; print(len(m["title"]),"letters,",len(d.encode()),"bytes"); assert len(d.encode())<=5000; json.dump(m,open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(d)
fe=lambda q: "".join(chr(0x1F1E6+ord(x)-97) for x in q)
c=f"""What ate your flag? 🍴
Invent dish number 15 (🍕 pizza = triangles?) and write it here. I'll count how many flags it eats, and if it saves yours. 👇
Only 8 flags can ever be the last one: {' '.join(fe(q) for q in ("jm","ua","ng","ma","bd","al","am","bt"))}"""
open(D+"/comment.txt","w").write(c); print("\n"+c)
