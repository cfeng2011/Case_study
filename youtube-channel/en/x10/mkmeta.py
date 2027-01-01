"""meta.json for x10: title, description with the small print and the sources, tags; comment.txt = the first comment"""
import json,os; from neigh import *
D=os.path.dirname(os.path.abspath(__file__)); T=json.load(open(D+"/times.json")); S={k:a for k,a,b in T["SHOTS"]}; mm=lambda t: f"{int(t)//60}:{int(t)%60:02}"
CH=[("open","One country falls..."),("rules","The rules, by a black hole without neighbors"),("r1","Round 1: bad news for islands"),("r2","Round 2: Canada, Hans Island and the USA"),("r3","Round 3: stuck between two countries"),("q","98 left. Guess what happens next!"),("sam","Round 4: who is Brazil's last neighbor?"),("asia","Asia, and why France falls because of Brazil"),("africa","Africa fights the longest"),("core","The last 13, and what they have to do with your friends"),("r5","Round 5"),("law","Is there a planet where nobody gets deleted?")]
n=195; R={}
for k,w,o in WAVES: R.setdefault(k,[]).extend(o)
L=[]
for k in sorted(R): n-=len(R[k]); L.append(f"Round {k}: {len(R[k])} gone, {n} left")
d=f"""Every round, your country needs one more neighbor. If it has too few, it's gone, and all its neighbors have one less. One chain reaction, 195 countries. How long does yours survive?

"""+"\n".join(f"{mm(S[k])} {x}" for k,x in CH)+f"""

Write your country and its round in the comments, and we'll tell you who took it down.

The result: """+". ".join(L)+f""".
In round 4, {len(R[4])} countries fall in {max(w for k,w,_ in WAVES if k==4)} waves, and every wave is caused by the one before.

The small print, for the curious:
- The list: 193 members of the United Nations plus its 2 observer states, Vatican City and Palestine. That is a counting rule, not an opinion.
- Neighbors are two countries on this list whose own land touches ({len(PAIRS)} pairs). Bridges, tunnels and borders at sea don't count. Parts of a country that are far away do count: French Guiana, Ceuta and Melilla, Kaliningrad, Nakhchivan.
- Places that are not on this list, like Greenland, Gibraltar, Hong Kong, Kosovo and Western Sahara, are gray.
- We also tried the special cases. With Hans Island as a border of Denmark, Canada, Denmark and the USA last one round longer. With the British bases, Cyprus does, too. But in every version, 13 countries are left after round 4, and nobody survives round 5.
- "Every map you can draw on a ball" means: every country is one piece. Then the average number of neighbors is at most 6 - 12/n with n countries. That comes from Euler's formula.
- The planet with seven countries is real math: on a donut, seven countries can all touch each other. More than seven can't.
- The people: a small example network of 62 people, average of 20,000 runs. What's left after you take away everybody with too few friends is called the k-core.

Sources
Neighbors: https://en.wikipedia.org/wiki/List_of_countries_and_territories_by_number_of_land_borders
Hans Island: https://en.wikipedia.org/wiki/Hans_Island
France's longest land border: https://en.wikipedia.org/wiki/Borders_of_France
The k-core and spreading news: https://arxiv.org/abs/1001.5285
Seven countries on a donut: https://en.wikipedia.org/wiki/Heawood_conjecture
Borders: Natural Earth (public domain). Flags: flag-icons (MIT license)

Animation made with code. Narration is an AI voice.

#countries #geography #flags"""
m=dict(title="If Your Country Has Too Few NEIGHBORS, It's DELETED! (Chain Reaction)",description=d,tags=["if your country has too few neighbors","your country is deleted","country elimination","195 countries","countries elimination","last country standing","countries with the most neighbors","countries with one neighbor","neighbors","borders","chain reaction","countries of the world","country quiz","geography quiz","geography","flags of the world","country battle","countryballs","four color theorem","graph theory","donut planet"])
assert len(m["title"])<=100 and len(d.encode())<=5000 and "<" not in d and ">" not in d,(len(m["title"]),len(d.encode())); json.dump(m,open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(len(m["title"]),"letters,",len(d.encode()),"bytes"); print(d)
c="""More neighbors don't always help. 🌍
🇫🇷 France: 10 neighbors, gone in round 4
🇰🇬 Kyrgyzstan: 4 neighbors, still there in round 5!
🇧🇷 Brazil: 10 neighbors, gone in round 4, and it takes France with it
🇨🇦 Canada: 1 neighbor, gone in round 2, and it takes the USA with it
Write your country and its round, and I'll tell you who took it down 👇"""
open(D+"/comment.txt","w").write(c); print("\n"+c)
