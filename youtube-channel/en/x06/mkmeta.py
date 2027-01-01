"""meta.json with the numbers of all battles"""
import json,os; D=os.path.dirname(os.path.abspath(__file__)); L=json.load(open(D+"/lands.json")); st=json.load(open(D+"/stats.json")); T=json.load(open(D+"/times.json")); it=[q["c"] for q in L].index("it")
S={k:a for k,a,b in T["SHOTS"]}; mm=lambda t: f"{int(t)//60}:{int(t)%60:02}"
CH=[("open","195 planets, one rule"),("i1","Round 1: everyone is equal"),("i2","Round 2: land"),("i3","Round 3: people (and a black hole)"),("i4","Round 4: money"),("i5","Round 5: upside down"),("end","The truth about that battle, and the odds of all 195")]
def top(r,n): w=st[r]["wins"]; o=sorted(range(195),key=lambda i:-w[i])[:n]; return ", ".join(f"{L[i]['n']} {100*w[i]/st[r]['n']:.{0 if w[i]*100>=st[r]['n'] else 1}f}%" for i in o)
w1=st["r1"]["wins"]; n1=st["r1"]["n"]; tot=sorted(range(195),key=lambda i:-st["total"][i])
d=f"""Every country on Earth becomes a planet. They all pull on each other with real gravity, and the bigger one eats the smaller one until only one is left. Five rounds: all equal, land, people, money, and upside down. Pick your country before the first bite!

"""+"\n".join(f"{mm(S[k])} {x}" for k,x in CH)+f"""

Which country did you pick, and how many battles did it win? Tell me in the comments.

The small print, for the curious:
This is a physics simulation, not a statement about real countries. Nobody here is strong, smart or mean: a planet only has a weight and a place to start.
Every planet pulls on every other planet, and the sun pulls on all of them (Newton's law of gravity). Dust slows them down, so they come closer and meet. When two planets touch, the heavier one swallows the lighter one; weight, volume and momentum add up. Whoever comes too close to the sun is gone. The pull is much stronger than in real space, otherwise you would have to watch for millions of years.
The five battles in this video were picked because they are exciting. The odds are not: they come from all {st['battles']:,} battles, {st['r1']['n']:,} in every round, each with new random starting places.
Round 1: every country wins about 1 in 195. The luckiest won {max(w1)} of {n1:,}, the unluckiest {min(w1)}. That is what pure luck looks like.
Round 2: {top('r2',5)}
Round 3: {top('r3',5)}
Round 4: {top('r4',5)}
Round 5: {top('r5',5)}
All rounds together: {', '.join(f"{L[i]['n']} {st['total'][i]:,}" for i in tot[:5])}. Italy: {st['total'][it]}.

1 in 195 is like heads 7.6 times in a row: log(195)/log(2) = 7.6
Black hole: squeezed until light cannot escape, our sun would be 5.9 km wide (2 x 2GM/c²), and the planets would stay on their orbits: https://www.nasa.gov/learning-resources/for-kids-and-students/what-is-a-black-hole/
Mercury, 88 days for one lap: https://science.nasa.gov/mercury/facts
How the Moon was probably made: https://science.nasa.gov/moon/formation
People: World Bank, 2025: https://data.worldbank.org/indicator/SP.POP.TOTL
Money: gross domestic product in US dollars, World Bank: https://data.worldbank.org/indicator/NY.GDP.MKTP.CD Mostly 2025. Older: San Marino 2023, Syria 2022, Cuba 2020, Yemen 2018, South Sudan 2015, Eritrea 2011. No data: Vatican City (here as light as the smallest economy, Tuvalu) and North Korea (about 17 billion dollars, a rough estimate).
Land: world-countries (ODbL, https://github.com/mledoze/countries) and World Bank
The list: the 193 members of the United Nations plus its 2 observer states, Vatican City and Palestine. That is a counting rule, not an opinion.
On the flags of Saudi Arabia, Iraq, Iran and Afghanistan the holy words are left out, out of respect: here they would be on a ball with a face.

Flags: flag-icons (MIT license). Simulation and animation made with code. Narration is an AI voice.

#countries #planets #simulation"""
m=dict(title="195 Countries Become Planets and EAT Each Other! Who Wins?",description=d,tags=["countries battle","country planets","countries eat each other","195 countries","last country standing","country battle royale","country elimination","countryballs","countries as planets","planet simulation","gravity simulation","solar system simulation","planets eating each other","flags of the world","country simulation","who wins","black hole","vatican city","italy","physics simulation"])
assert len(m["title"])<=100 and len(d.encode())<=5000 and "<" not in d and ">" not in d,(len(m["title"]),len(d.encode())); json.dump(m,open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(len(d.encode()),"bytes"); print(d)
