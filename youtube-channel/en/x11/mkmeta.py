"""meta.json for x11: title, description with the small print and the sources, tags; comment.txt = the first comment"""
import json,os,math,numpy as np
D=os.path.dirname(os.path.abspath(__file__)); T=json.load(open(D+"/times.json")); J=json.load(open(D+"/levels.json"))["level"]; mm=lambda t: f"{int(t)//60}:{int(t)%60:02}"; st=lambda n,sc: next(a for m,s,a,b in T["ST"] if m==n and s==sc)
FA=json.load(open(D+"/../x07/facts.json")); IX={f["c"]:i for i,f in enumerate(FA)}; Q=np.load(D+"/share.npz")["sorted"].astype(float); mean=lambda c: Q[IX[c]].mean(); n=lambda c: f"{math.ceil(J[c]-.5):,} m"
CH=[("nl","open","Three countries go under"),("soup","rules","World soup, and the rules"),("islands","low","The low countries"),("caspian","low","The biggest lake gets a visitor"),("ice","low","All the ice is gone. And now?"),("tower","tower","Up to the top of the Eiffel Tower"),("half","tower","Half of all countries are gone"),("burj","burj","Up to the top of the Burj Khalifa"),("high","burj","Why Zambia beats Switzerland"),("lesotho","top","Lesotho, Nepal and a billionaire on a bus"),("rwanda","six","The last six. Who wins?"),("town","tip","The last piece of land in the world"),("table","end","The number of every country")]
d=f"""The sea rises and rises, and as soon as half of your country is underwater, it's deleted. Real heights of the whole Earth, more than two billion points. Which country is the last one left? (It's not the one with Mount Everest.)

"""+"\n".join(f"{mm(st(a,b))} {x}" for a,b,x in CH)+f"""

Every number is in the table at {mm(st('table','end'))}. Write yours in the comments! Some examples:
Netherlands {n('nl')}, Bangladesh {n('bd')}, Indonesia {n('id')}, Philippines {n('ph')}, UK {n('gb')}, Poland {n('pl')}, France {n('fr')}, India {n('in')}, Germany {n('de')}, Brazil {n('br')}, Canada {n('ca')}, USA {n('us')}, Türkiye {n('tr')}, Mexico {n('mx')}, Nepal {n('np')}

The small print, for the curious:
- The list: 193 members of the United Nations plus its 2 observer states, Vatican City and Palestine. That is a counting rule, not an opinion. Places that are not on this list are gray.
- "Half underwater" means: half of the land area is lower than the sea. Walls and dikes don't count, so the Netherlands are out at 2 meters.
- One point of our map is 460 meters wide, so a number can be a little off, above all for very small countries. The ring islands (Maldives, Tuvalu, Kiribati, Marshall Islands) and the Bahamas are too flat for the map; they get 2 meters.
- On lists of AVERAGE height, Bhutan is often first. In our data, Tajikistan is ahead both on average ({mean('tj'):,.0f} m against {mean('bt'):,.0f} m) and in the middle ({n('tj')} against {n('bt')}).
- The Caspian Sea: when it gets filled depends on the lowest pass on the way, about 27 meters on our map.
- All the ice on Earth is enough for about 65 meters. For the top of Mount Everest you need about 3.3 times the water of all our oceans, by our own calculation. Bob helps with a moon.
- Nobody knows exactly why southern Africa is so high. The hot rock below is a leading idea.

Sources
Heights: ETOPO 2022, NOAA, https://www.ncei.noaa.gov/products/etopo-global-relief-model
Ice: https://sealevel.nasa.gov/faq/11/how-much-rise-should-we-expect-from-greenland-and-antarctica
People below 100 m (1994): https://pmc.ncbi.nlm.nih.gov/articles/PMC24316
Europa: https://science.nasa.gov/jupiter/jupiter-moons/europa/europa-facts
Eiffel Tower: https://www.toureiffel.paris/en/news/history-and-culture/300-330-meters-story-towers-height
Burj Khalifa: https://www.skyscrapercenter.com/building/burj-khalifa/3
Africa: https://en.wikipedia.org/wiki/African_superswell
Everest: https://www.aljazeera.com/news/2020/12/8/mt-everest-nepal-china-announce-revised-height-at-8848-metres
La Rinconada: https://www.guinnessworldrecords.com/world-records/546893-highest-altitude-permanent-human-settlement
Borders and rivers: Natural Earth (public domain). Flags: flag-icons (MIT license)

Animation made with code. Narration is an AI voice.

#countries #geography #sealevel"""
m=dict(title="The Sea Keeps Rising Until Only 1 Country Is Left! (Half Underwater = DELETED)",description=d,tags=["the sea keeps rising until only one country is left","sea level rise","what if the sea kept rising","rising sea level map","last country standing","your country is deleted","country elimination","195 countries","highest country in the world","lowest countries","countries underwater","what if all the ice melted","mount everest","tajikistan","geography","geography quiz","country quiz","flags of the world","countryballs","country battle","elevation map"])
assert len(m["title"])<=100 and len(d.encode())<=5000 and "<" not in d and ">" not in d,(len(m["title"]),len(d.encode())); json.dump(m,open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(len(m["title"]),"letters,",len(d.encode()),"bytes"); print(d)
E={"id":"🇮🇩 Indonesia","gb":"🇬🇧 UK","ph":"🇵🇭 Philippines","in":"🇮🇳 India","de":"🇩🇪 Germany","br":"🇧🇷 Brazil","us":"🇺🇸 USA","mx":"🇲🇽 Mexico","ch":"🇨🇭 Switzerland","zm":"🇿🇲 Zambia"}
c="How high does the sea have to rise until half of your country is gone? 🌊\n"+"\n".join(f"{E[k]}: {n(k)}" for k in sorted(E,key=lambda k:J[k]))+"\nThere are 4 questions in this video. What's your score? And what should Bob eat next? 👇"
open(D+"/comment.txt","w").write(c); print("\n"+c)
