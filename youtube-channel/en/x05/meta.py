"""meta.json for x05 and sizes.txt: all 195 as a comment"""
import json,os,math
D=os.path.dirname(os.path.abspath(__file__)); W=json.load(open(D+"/times.json")); A=W["AT"]; L=json.load(open(D+"/lands.json")); TOT=json.load(open(D+"/total.json")); S0={n:a for n,a,_ in W["SHOTS"]}
T="What If Countries Were as Big as Their Population? (All 195)"
CH=[(0,"Canada and India"),("q5","All 195 change their size"),(S0["sA"],"More than two soccer fields for you"),("va","The smallest ones, and who grows the most"),("is","Iceland, Maldives, Malta, Suriname"),("gw","A country that stays the same"),("ba","The most average country, and Mongolia"),("sg","One city against four countries"),("by","Two equal ones, and a traffic jam"),("nl","The Netherlands, Kazakhstan"),("au","Australia and Texas"),("ca","Canada, Yemen, Spain"),("fr","France or the United Kingdom?"),("jp","Japan, and the answer: Russia"),("m1","Everybody gets a moon"),("c1","China or India?"),("m3","Seven countries against 188"),("z2","All people on one ball")]
CH=[(A[k] if isinstance(k,str) else k,n) for k,n in CH]; bad=[(n,round(b-a,1)) for (a,n),(b,_) in zip(CH,CH[1:]) if b-a<10]; assert not bad,bad; C="\n".join(f"{int(t+.3)//60}:{int(t+.3)%60:02d} {n}" for t,n in CH)
m2=TOT["each"]; N={q["c"]:q for q in L}; X='''Every person on Earth gets exactly the same piece of land. Then every country has to be as big as its people need, and the whole map changes: some countries swell, some shrink to a quarter of their width. All 195 are called by name, from the smallest to the biggest. Did yours grow or shrink?

'''+C+'''

Did your country grow, or did it shrink? Tell me in the comments.

The small print, for the curious:
All the land of the 195 countries (133.6 million square kilometers) shared among 8.18 billion people: 16,341 square meters each. A soccer field of 105 x 68 meters has 7,140, so that is 2.3 fields.
Every ball has exactly as much surface as its people get together. A ball that is d wide has a surface of pi x d x d, so four times the people make a ball that is twice as wide. That is why Monaco is 17.6 times as wide as before: its share of the land would be 310 times as big as the country.
People: World Bank, 2025: https://data.worldbank.org/indicator/SP.POP.TOTL
Vatican City counts 880 residents itself: https://vaticanstate.va/en/state-and-government/general-informations/population.html
Texas: 31.7 million in July 2025: https://www.census.gov/quickfacts/texas
India passed China in April 2023: https://www.un.org/development/desa/pd/node/4293
Land: open data set world-countries (ODbL, https://github.com/mledoze/countries) and the World Bank: https://data.worldbank.org/indicator/AG.SRF.TOTL.K2
The list: the 193 members of the United Nations plus its 2 observer states, Vatican City and Palestine. That is a counting rule, not an opinion.
Suriname is about 91 percent forest: https://www.theglobaleconomy.com/rankings/forest_area/
Moons: https://ssd.jpl.nasa.gov/sats/phys_par/
London is about 58 km wide from west to east and 45 km from north to south. The ball with all people on it: 51 km wide, 160 km around. Two hours by car at 80 km/h.
Who changes the most in place: Canada from 2nd to 38th, Kazakhstan from 9th to 64th, Mongolia from 18th to 131st. Singapore climbs from 176th to 112th, Bangladesh from 92nd to 8th.
On the flags of Saudi Arabia, Iraq, Iran and Afghanistan the holy words are left out, out of respect: here they would be on a ball with a face.
The balls in the row are to scale. The planets in the background are not.

Check it yourself (Python):

from math import pi, sqrt
each = 133.636508e12 / 8178153745  # square meters for one person
def ball(people): return sqrt(people * each / pi) / 1000  # width in km
for name, people in [("Monaco", 38341), ("Iceland", 391884), ("Singapore", 6111175), ("Canada", 41651653), ("Russia", 143513328), ("India", 1463865525)]:
    print(name, round(ball(people), 1), "km")
print("everybody on 1 square meter:", round(sqrt(8178153745 / pi) / 1000, 1), "km")

Flags: flag-icons (MIT license). Animation generated with code. Narration is an AI voice.

#geography #countries #population'''
G=["country size by population","countries by population","population comparison","if countries were as big as their population","all 195 countries","country comparison","size comparison","3d comparison","what if","geography","world population","population by country","biggest countries","countries as planets","country balls","flags of the world","india population","china vs india","monaco","math"]
assert len(T)<=100 and len(X.encode())<=5000 and "<" not in X and ">" not in X,(len(T),len(X.encode())); assert len(", ".join(G))<480
json.dump(dict(title=T,description=X,tags=G),open(D+"/meta.json","w"),indent=1,ensure_ascii=False)
def f(r): return "same" if .97<r<1.03 else f"{r:.1f}x bigger" if r>1 else f"{1/r:.1f}x smaller"
S_="Did yours grow or shrink? All 195, width compared with the map, from the fewest to the most people:\n\n"+", ".join(f"{q['l'].replace('|',' ')} {f(q['d']/q['d0'])}" for q in L)+"\n\nWhere are you?"; open(D+"/sizes.txt","w").write(S_); print(len(T),len(X.encode()),"bytes; comment",len(S_)); print(C); print("Monaco",round(N['mc']['p']*m2/1e6/N['mc']['a'],1),"times its land")
