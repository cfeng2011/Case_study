"""meta.json for x07: title, description with the small print of every rule and the sources, tags"""
import json,os,rules as R; D=os.path.dirname(os.path.abspath(__file__)); T=json.load(open(D+"/times.json")); S={k:a for k,a,b in T["SHOTS"]}; mm=lambda t: f"{int(t)//60}:{int(t)%60:02}"; L=R.LEFT; G=R.GONE; n=lambda c: R.N[c]
CH=[("open","195 countries and a hungry black hole"),("r1","Rule 1: no sea"),("r2","Rule 2: you drive on the left"),("r3","Rule 3: a king or a queen"),("r4","Rule 4: on the equator"),("r5","Rule 5: you pay with euros"),("r6","Rule 6: a star on your flag"),("r7","Rule 7: an A in your name"),("r8","Rule 8: only stripes"),("r9","Rule 9: the smaller pyramid"),("end","What was in the envelope?")]
p=1.
for a,b in zip(G,L): p*=len(a)/b
d=f"""Nine rules. 195 countries. And a black hole called Bob who eats everybody who breaks a rule. You have no sea? Eaten. You drive on the left? Eaten. You have a star on your flag? Eaten! Find your country and see how long it survives.

"""+"\n".join(f"{mm(S[k])} {x}" for k,x in CH)+f"""

In which round did your country go? And which rules would make it win? Write your list in the comments: the best one becomes a new video.

The small print, for the curious:
1. No sea: no coast on the ocean, {len(R.HIT[0])} countries. The Caspian Sea is a lake.
2. Left: {len(R.HIT[1])} countries drive on the left.
3. King or queen: {len(R.HIT[2])} monarchies. Emirs, sultans, princes, elected kings and the Pope count, too.
4. Equator: the line has to cross land. Equatorial Guinea lies on both sides of it, but the line runs through the water between its islands.
5. Euro: the 21 countries of the euro area (Bulgaria since January 1, 2026), and Andorra, Monaco, San Marino, Vatican City and Montenegro.
6. Star: we count {len(R.STAR)} flags with a star. A sun is a star as well, so Argentina and Uruguay are out.
7. Letter A: English names. {195-len(R.HIT[6])} of the 195 have no A.
8. Only stripes: nothing else on the flag. Peru with its civil flag, without the coat of arms.
9. Pyramid: measured by volume. Giza about 2.5 million m³, Cholula 4.45 million m³.
The list: 193 members of the United Nations plus its 2 observer states, Vatican City and Palestine. That is a counting rule, not an opinion.

Why the order does not matter: a country is out as soon as one single rule hits it. So whoever picks the rules picks the winner.
Nine wrong picks in a row by pure luck: {' x '.join(f'{len(a)}/{b}' for a,b in zip(G,L))} = 1 in {round(1/p):,}
Eight yes-or-no questions are enough for 195 countries, because 2^8 = 256.
Bob's size: {195-L[3]} Earths as a black hole are 4GM/c² = {195-L[3]} x 1.77 cm = 1.9 m wide.

Sources
Spaghettification: https://science.nasa.gov/universe/black-holes/what-happens-when-something-gets-too-close-to-a-black-hole/
Left: https://www.worldstandards.eu/cars/list-of-left-driving-countries/
Samoa 2009: https://www.aljazeera.com/news/2009/9/8/taking-sides-in-driving
Sweden 1967: https://en.wikipedia.org/wiki/Left-_and_right-hand_traffic
Monarchies: https://en.wikipedia.org/wiki/List_of_current_monarchies
Equator: https://en.wikipedia.org/wiki/Equator
Bulgaria and the euro: https://www.ecb.europa.eu/press/pr/date/2026/html/ecb.pr260101~c830245e42.en.html
Bolivia's navy: https://en.wikipedia.org/wiki/Bolivian_Navy
Biggest pyramid: https://www.guinnessworldrecords.com/world-records/largest-pyramid
The eagle on the cactus: https://en.wikipedia.org/wiki/Flag_of_Mexico
Map: world-countries (ODbL, https://github.com/mledoze/countries). Flags: flag-icons (MIT license)

Bob's ring is real physics: for every point of it, our program followed the light around the black hole.
Animation made with code. Narration is an AI voice.

#countries #flags #blackhole"""
m=dict(title="Will Your Country Survive the Black Hole? 9 Rules, Only 1 Does",description=d,tags=["will your country survive","country elimination","195 countries","countries elimination rules","last country standing","your country is out if","flags of the world","country quiz","geography quiz","geography","black hole","countryballs","country planets","countries battle","does your country survive","landlocked countries","drive on the left","countries with stars on their flag","countries without letter a","pyramid of cholula"])
assert len(m["title"])<=100 and len(d.encode())<=5000 and "<" not in d and ">" not in d,(len(m["title"]),len(d.encode())); json.dump(m,open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(len(d.encode()),"bytes"); print(d)
