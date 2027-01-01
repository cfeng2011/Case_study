"""meta.json for x04 and sizes.txt: all 195 sizes as a comment"""
import json,os,math
D=os.path.dirname(os.path.abspath(__file__)); W=json.load(open(D+"/times.json")); A=W["AT"]; L=json.load(open(D+"/lands.json"))
T="What If Every Country Was Its Own Planet? (All 195 Compared)"
CH=[(0,"How to turn France into a planet"),("va","The smallest ones"),("mt","Up into space"),("b2","Andorra and a moon of Mars"),("jm","Jamaica and Usain Bolt"),("ls","Lesotho, Belgium, Switzerland"),("nl","The Netherlands, not flat"),("kr","South Korea has a twin"),("d3","A moon like a sponge"),("d4","Germany or Japan?"),("es","A moon, and no moon"),("e1","Shh, Texas"),("e2","The moon that sprays water"),("mn","Mongolia, Indonesia, Greenland"),("ar","Argentina, India, Australia"),("cn","The biggest ones, and Pluto"),("g2","The math: 400 times the land"),("h1","All 195 together")]
CH=[(A[k] if k else 0,n) for k,n in CH]; assert all(b-a>=10 for (a,_),(b,_) in zip(CH,CH[1:])) or [print(n,round(b-a,1)) for (a,n),(b,_) in zip(CH,CH[1:]) if b-a<10]; C="\n".join(f"{int(t+.3)//60}:{int(t+.3)%60:02d} {n}" for t,n in CH)
X='''All 195 countries, each one rolled up into a planet with exactly the same area. Every country is called by name, from the smallest to the biggest, and real moons of the same size stand in between. Find yours: who is standing right next to it?

'''+C+'''

Who was next to your country? Tell me in the comments.

The small print, for the curious:
A ball that is d kilometers wide has a surface of pi x d x d. So a country with the area A becomes a planet that is the square root of A / pi wide. To be twice as wide, it needs four times the land.
The list: the 193 members of the United Nations plus its 2 observer states, Vatican City and Palestine. That is a counting rule, not an opinion. Not on the list, same math: Greenland 830 km, Western Sahara 291 km, Taiwan 107 km, Kosovo 59 km. Just for fun: Texas 471 km, California 367 km, Scotland 157 km.
Areas: with lakes and rivers, without territories overseas. Some borders are disputed, and every source has slightly different numbers. I used the open data set world-countries (ODbL, https://github.com/mledoze/countries) and the World Bank: https://data.worldbank.org/indicator/AG.SRF.TOTL.K2
Without the lakes: Russia 16.4, China 9.4, United States 9.1, Canada 8.8 million square kilometers of land: https://data.worldbank.org/indicator/AG.LND.TOTL.K2
Moons: https://ssd.jpl.nasa.gov/sats/phys_par/
Ceres, Pluto: https://ssd.jpl.nasa.gov/tools/sbdb_lookup.html
Vesta: https://science.nasa.gov/mission/dawn/science/vesta/
Janus is 178.4 km wide, give or take 1.6 km. South Korea is 178.6 km wide.
Hyperion, the sponge: https://www.esa.int/media/saturn-s-sponge-like-moon-hyperion
Enceladus and its hidden ocean: https://science.nasa.gov/saturn/moons/enceladus/
Red Amalthea: https://science.nasa.gov/jupiter/jupiter-moons/amalthea/
The asteroid that ended the dinosaurs, about 10 km: https://www.space.com/dinosaur-impactor-origin
Space begins at 100 km, that is the most common rule: https://www.space.com/karman-line-where-does-space-begin
Indonesia counted 17,001 islands in 2024. Mongolia: 3.5 million people on 1.56 million square kilometers.
On the flags of Saudi Arabia, Iraq, Iran and Afghanistan the holy words are left out, out of respect: here they would be on a ball with a face.
The balls in the row are to scale. The planets in the background are not.

Check it yourself (Python):

from math import pi, sqrt
def planet(area): return sqrt(area / pi)  # width in km
for name, area in [("Vatican City", 0.44), ("France", 551695), ("Australia", 7692024), ("Russia", 17098242)]:
    print(name, round(planet(area), 2), "km")
print("Russia / Switzerland:", round(17098242 / 41284), "times the land,", round(planet(17098242) / planet(41284), 1), "times as wide")
print("All 195 together:", round(planet(133636508)), "km, Mars: 6779 km")

Flags: flag-icons (MIT license). Animation generated with code. Narration is an AI voice.

#geography #countries #3danimation'''
G=["every country as a planet","countries as planets","all 195 countries","country size comparison","country comparison","size comparison","3d size comparison","planet size comparison","what if","geography","countries","country balls","flags of the world","smallest country","biggest country","moons","pluto","solar system","space","math"]
assert len(T)<=100 and len(X.encode())<=5000 and "<" not in X and ">" not in X,(len(T),len(X.encode())); assert len(", ".join(G))<480
json.dump(dict(title=T,description=X,tags=G),open(D+"/meta.json","w"),indent=1,ensure_ascii=False)
f=lambda d: f"{d:.2f}" if d<1 else f"{d:.1f}" if d<20 else f"{d:,.0f}"
S_="Looking for yours? All 195, in kilometers, from the smallest to the biggest:\n\n"+", ".join(f"{q['l'].replace('|',' ')} {f(q['d'])}" for q in L)+"\n\nWho is next to you?"; open(D+"/sizes.txt","w").write(S_); print(len(T),len(X.encode()),"bytes; comment",len(S_)); print(C)
