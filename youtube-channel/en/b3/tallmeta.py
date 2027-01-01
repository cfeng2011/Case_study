"""titles and descriptions of the Shorts in tall.py; every snippet is run once"""
import json,subprocess,sys,os
H=os.path.dirname(os.path.abspath(__file__))
M=dict(
 s137=("Every country on Earth in ONE planet: how big is it? 🌍 #geography #space #planets",
"All 195 countries, stuck together into one ball with the same area. Guess first: like the Moon, like Mars, or like the Earth?",
"""from math import pi, sqrt
countries = 133_636_508             # km2, all 195 countries together
print("one ball:", round(sqrt(countries / pi)), "km wide")
print("Mars:", 6_779, "km wide")
print("share of the Earth's surface:", round(100 * countries / (4 * pi * 6_371 ** 2)), "%")
""","The rest of the Earth is ocean, Antarctica, Greenland and a few other places that are not on the list of the 195 countries.\n\nEvery single country as its own planet, from the smallest to the biggest: on my channel, Gut vs Math.",["countries as planets","mars","earth","how big is earth","size comparison","ocean"],"#geography #space #planets #earth"),
 s138=("400 times the land. How many times as WIDE? 🤔 Russia vs Switzerland #math #geography",
"Russia has about 400 times as much land as Switzerland. Roll both countries into a ball. How many times as wide is Russia?",
"""from math import sqrt
russia, switzerland = 17_098_242, 41_284        # km2
times = russia / switzerland
print(f"{times:.0f} times as much land, but only {sqrt(times):.1f} times as wide")
""","It's the same with pizza: twice as wide is four times as much pizza. That is why one big pizza often beats two small ones.",["russia","switzerland","square root","area","size comparison","countries as planets"],"#math #geography #russia #switzerland"),
 s139=("Your map is LYING to you 🗺️ Which one is really bigger? #geography #maps",
"Slide a country down to the equator, and you see its real size. Greenland shrinks to a fourteenth of Africa. So which one is bigger: Sweden or Madagascar? Russia or Africa?",
"""from math import cos, radians
for place, latitude in (("Madagascar", 19), ("Sweden", 62), ("Greenland", 72)):
    print(place, "is drawn", round(1 / cos(radians(latitude)) ** 2, 1), "times too big")
""","Gerardus Mercator drew this kind of map in 1569, for sailors: every direction on it is right, so you can steer by it. The price is the size. The further a place is from the equator, the more the map blows it up. Many maps on your phone still work this way.\n\nAreas: Greenland 2.17, Africa 30.4, Russia 17.1 million km2; Sweden 450,000 km2, Madagascar 587,000 km2. Outlines: world-countries (open data).",["mercator","true size","map projection","world map","greenland","africa","russia","how big is africa"],"#geography #maps #africa #greenland"))
def meta(n):
    t,a,code,b,tg,ht=M[n]; out=subprocess.check_output([sys.executable,"-c",code],text=True); print(n,len(t)); print(out)
    d=f"{a}\n\nCheck it yourself (Python):\n\n{code}\n{b}\n\nAnimation generated with code. Narration is an AI voice.\n\n{ht} #shorts"; assert len(t)<=100 and len(d.encode())<5000 and "<" not in d and ">" not in d
    json.dump(dict(title=t,description=d,tags=["geography","math","guess the answer","3d animation","shorts"]+tg,chapters={}),open(f"{H}/../{n}/meta.json","w"),ensure_ascii=False,indent=1)
