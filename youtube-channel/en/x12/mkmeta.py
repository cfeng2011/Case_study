"""meta.json for x12: title, description with the small print, the two teams and the sources, tags; comment.txt = the first comment"""
import json,os
D=os.path.dirname(os.path.abspath(__file__)); T=json.load(open(D+"/times.json")); mm=lambda t: f"{int(t)//60}:{int(t)%60:02}"; st=lambda n,sc: next(a for m,s,a,b in T["ST"] if m==n and s==sc)
FA=json.load(open(D+"/../x07/facts.json")); P={f["c"]:f["people"] for f in FA}; N={f["c"]:f["n"] for f in FA}; TM=json.load(open(D+"/teams.json")); TM=TM if isinstance(TM,list) else TM["teams"]
S_={"cd":"DR Congo","cg":"Congo","cf":"CAR","st":"Sao Tome","kn":"St. Kitts","vc":"St. Vincent","lc":"St. Lucia","ag":"Antigua","tt":"Trinidad","ba":"Bosnia","gb":"UK","us":"USA","ae":"UAE","tr":"Türkiye","mk":"N. Macedonia","pg":"Papua N. G.","mh":"Marshall Is.","sb":"Solomon Is.","do":"Dominican R.","gq":"Eq. Guinea"}
nm=lambda c: S_.get(c,N[c].replace("Saint ","St. ")); SUM=[sum(P[c] for c in t) for t in TM]; LIST=[", ".join(sorted(map(nm,t))) for t in TM]; assert [len(t) for t in TM]==[97,97] and SUM==[4089076433,4089076432]
CH=[("drop","open","One point four six billion people"),("intro","ring","The champion and a black hole"),("vatican","small","Round 1: the small ones"),("quiz","small","How many countries? Make your guess"),("quizc","cont","Round 2: one continent against India"),("map","cont","89 countries on one map"),("copyus","copy","Round 3: the copy machine"),("old","china","Round 4: China needs a partner"),("all","world","Final round: the whole world in two teams"),("ways","world","More ways than atoms on Earth"),("tie","world","The perfect split"),("teams","end","Find your country")]
d=f"""India sits on a giant scale, all alone, with 1.46 billion people. How many countries does it take to beat it? We drop them in one by one, the smallest first. Then: can you split the whole world into two teams that weigh exactly the same?

"""+"\n".join(f"{mm(st(a,b))} {x}" for a,b,x in CH)+f"""

TEAM ORANGE ({SUM[0]:,} people): {LIST[0]}

TEAM BLUE ({SUM[1]:,} people): {LIST[1]}

Referee: Vatican City. Write your team in the comments!

The small print, for the curious:
- The list: 193 members of the United Nations plus its 2 observer states, Vatican City and Palestine. That is a counting rule, not an opinion.
- Nobody knows the exact number of people in a country. These are the World Bank's estimates for the middle of 2025. So "to the last person" means: in this table.
- The area of every ball is the number of people. Very small countries are drawn bigger, or you wouldn't see them.
- The balls and the scale are a physics simulation: every ball falls, rolls and pushes for real.
- The split: half of the 2^42 combinations at once, 47 times, with the rivals kept apart. It is one of a huge number of good splits, not the only one.
- Land: the total area of a country, lakes included.
- India: about 23 million births a year, that is 880 in 20 minutes.
- Atoms on Earth: about 10^50. Ways to split 195 countries: 2^195, about 5 x 10^58.

Sources
People: https://data.worldbank.org/indicator/SP.POP.TOTL
Vatican City: https://vaticanstate.va/en/state-and-government/general-informations/population.html
Births: https://data.unicef.org/how-many/?p=422
India and China in 2023: https://www.un.org/development/desa/pd/node/4293
Atoms: https://www.fnal.gov/pub/inquiring/questions/atoms.html
Land: https://github.com/mledoze/countries (ODbL)
Map: Natural Earth (public domain). Flags: flag-icons (MIT license)

Animation made with code. Narration is an AI voice.

#countries #population #geography"""
d=d.replace("half of the 2^42 combinations at once, 47 times,","my computer compared 47 times 2^42 combinations (206,708,186,021,888),")
m=dict(title="How Many Countries Does It Take to Beat INDIA? (All 195 on One Scale)",description=d,tags=["how many countries does it take to beat india","india population","india vs the world","countries by population","population comparison","india vs china","195 countries","how many countries fit inside india","country comparison","world population 2025","country battle","countryballs","flags of the world","geography","geography quiz","smallest countries","africa vs india","china population","two teams","marble simulation","country simulation"])
assert len(m["title"])<=100 and len(d.encode())<=5000 and "<" not in d and ">" not in d,(len(m["title"]),len(d.encode())); json.dump(m,open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(len(m["title"]),"letters,",len(d.encode()),"bytes"); print(d)
c="""The whole world in two teams, and the same number of people on both sides. 🟠🔵
🟠 Orange: 🇮🇳 India, 🇮🇩 Indonesia, 🇧🇷 Brazil, 🇧🇩 Bangladesh, 🇷🇺 Russia, 🇲🇽 Mexico, 🇵🇭 Philippines, 🇬🇧 UK, 🇮🇹 Italy, 🇨🇦 Canada
🔵 Blue: 🇨🇳 China, 🇺🇸 USA, 🇵🇰 Pakistan, 🇳🇬 Nigeria, 🇯🇵 Japan, 🇩🇪 Germany, 🇫🇷 France, 🇹🇷 Türkiye, 🇪🇸 Spain, 🇦🇷 Argentina
Both complete lists are in the description. Which team are you on? And what was your guess at 1:18? 👇"""
open(D+"/comment.txt","w").write(c); print("\n"+c)
