"""meta.json for x17: title, description with chapters, the list of who was eaten when, the small print with sources; comment.txt = the first comment"""
import json,os,sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); from rules17 import *
T=json.load(open(D+"/times.json")); mm=lambda t: f"{int(t)//60}:{int(t)%60:02}"; SC={n:a for n,a,b in T["SHOTS"]}; st=lambda n: next(a for m,s,a,b in T["ST"] if m==n)
CH=[("hook","Bob is eating America"),("rule","Nine rules"),("wall","Pick your state"),("r1","Rule 1: no neighbors"),("r2","Rule 2: more cows than people"),("r3","Rule 3: smaller than one lake"),("quiz1","How many colors does a map need?"),("r4","Rule 4: chocolate in the Mississippi"),("r5","Rule 5: lower than one tower"),("r6","Rule 6: the first thirteen"),("ten","The last ten: make your guess"),("quiz2","Which letter is in no state's name?"),("r7","Rule 7: ends with an A"),("r8","Rule 8: Route 66"),("r9","Rule 9: dunked in the ocean"),("duel","The last two"),("bite","Who took a bite out of this state?"),("again","We try all 362,880 orders"),("unlucky","The unluckiest six states"),("table","When was your state eaten?")]
_k=[]
for _a,_x in CH:                       # YouTube wants every chapter to be 10 seconds or longer
    if not _k or int(st(_a))-int(st(_k[-1][0]) if len(_k)>1 else 0)>=10: _k.append((_a,_x))
CH=_k
RN=["No neighbors","More cows than people","Smaller than Lake Superior","Touches the Mississippi","No mountain as high as the Burj Khalifa","One of the first thirteen","Name ends with an A","Route 66","Touches the ocean"]
d=f"""A hungry black hole sits down at a map of America made of cookies. Nine rules, 50 states. If a rule fits your state, it gets eaten, and only ONE state survives. Say your state out loud before you start!

"""+"\n".join(f"{mm(st(a)) if st(a)>.5 else '0:00'} {x}" for a,x in CH)+"""

WHEN WAS YOUR STATE EATEN?
"""+"\n".join(f"{i+1}. {RN[i]}: "+", ".join(sorted(NAME[c] for c in z)) for i,z in enumerate(OUT))+"""
And at the very end? Watch it first, then look at the table at """+mm(st("table"))+""".

The small print, for the curious:
- Rule 2: "cows" means all cattle, bulls and calves too (USDA, January 1, 2026), against people (Census Bureau, mid-2025). Texas: 12.1 million cattle, 31.7 million people. South Dakota: 3.8 cattle for every person.
- Rule 3: Lake Superior has 31,700 square miles. The states are counted with their lakes and bays: South Carolina has 32,020, West Virginia 24,230, Rhode Island 1,545.
- Rule 5: the Burj Khalifa is 828 meters high, about 2,717 feet. We compare it with the highest point of every state above sea level.
- Rule 6: we use today's names. Maine, Vermont, Kentucky and West Virginia came later.
- Rule 9: the Gulf counts as ocean, the Great Lakes don't.
- Four colors are enough for every flat map on which every country is in one piece. Francis Guthrie asked in 1852, Kenneth Appel and Wolfgang Haken proved it in 1976, with a computer.
- My computer really tried all 362,880 orders of the nine rules. The last two are always the same.
- Washington, D.C. is not a state, so Bob doesn't get it. Alaska is drawn much too small, as on most maps: it is bigger than Texas, California and Montana together.

State sizes: https://www.census.gov/geographies/reference-files/2010/geo/state-area.html
People: https://www.census.gov/programs-surveys/popest.html
Cattle: https://esmis.nal.usda.gov/publication/cattle
Highest points: https://pubs.usgs.gov/gip/Elevations-Distances/elvadist.html
Lake Superior: https://www.epa.gov/greatlakes/physical-features-great-lakes
Mississippi: https://www.nps.gov/miss/riverfacts.htm
Four colors: https://en.wikipedia.org/wiki/Four_color_theorem
The missing corner: https://en.wikipedia.org/wiki/Territorial_evolution_of_Utah
Shapes: us-atlas (Census Bureau), Natural Earth

Music: my own barn band, computed note by note, with two old songs: Home on the Range (1873) and Yankee Doodle (18th century).
Animation made with code. Narration is an AI voice.

#usa #states #geography"""
m=dict(title="If Your STATE Has THIS, the BLACK HOLE Eats It! (50 States, 1 Survivor)",description=d,tags=["50 states","us states","if your state has this","state elimination","states battle royale","last state standing","us map","map of america","geography quiz","usa geography","texas","alaska","lake superior","route 66","four color theorem","black hole","guess the state","play along","which state survives","united states"])
assert len(m["title"])<=100 and "<" not in d and ">" not in d; print(len(m["title"]),"letters,",len(d.encode()),"bytes"); assert len(d.encode())<=5000; json.dump(m,open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(d)
c="""When was YOUR state eaten? 🍪 Write your state, and I'll tell you how many of the nine rules hit it. (Six states were hit four times!) 👇"""
open(D+"/comment.txt","w").write(c); print("\n"+c)
