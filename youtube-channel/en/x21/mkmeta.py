"""meta.json for x21: title, description with chapters, the first box of every country, the small print; comment.txt = the first comment"""
import json,os,sys; D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+"/../b3",D+"/../x06",D+"/../sim"]; sys.argv=["film.py"]
from scenes21b import *
D=os.path.dirname(os.path.abspath(__file__)); T=json.load(open(D+"/times.json")); mm=lambda t: f"{int(t)//60}:{int(t)%60:02}"; at=lambda n: next(a for m,s_,a,b in T["ST"] if m==n)
CH=[("rain","195 countries, 10 boxes"),("italy","Round 1: Italy"),("texas","Round 2: Texas"),("map","Round 3: Greenland (and a map that lies)"),("race","Round 4: Australia against the USA"),("russia","Round 5: Russia"),("who","Round 6: Africa"),("fly","Round 7: the Moon"),("atlantic","Round 8: the Atlantic Ocean"),("mars","Round 9: Mars"),("pacific","Round 10: the Pacific Ocean"),("wait","One more box"),("table","Which box let your country in first?")]
q=[at(a) for a,_ in CH]+[T["END"]]; q[0]=0; short=[(CH[i][0],int(q[i+1])-int(q[i])) for i in range(len(CH)) if int(q[i+1])-int(q[i])<10]; assert not short,short
NMB=dict(italy="Italy",texas="Texas",greenland="Greenland",race="Australia / USA",russia="Russia",africa="Africa",moon="The Moon",atlantic="The Atlantic",mars="Mars",pacific="The Pacific"); L=[]
for g in RO21:
    M=list(dict.fromkeys(c for b in(("aus","usa") if g=="race" else (g,)) for c in SETS[b] if FIRST[c]==g)); L.append(f"{NMB[g]} ({CNT['aus' if g=='race' else g]} fit): "+", ".join(nice(c) for c in M))
L.append("Only on Earth: "+", ".join(nice(c) for c in NEVER)); assert sum(len(x.split(": ",1)[1].split(", ")) for x in L)==195,sum(len(x.split(": ",1)[1].split(", ")) for x in L)
d=f"""We pour all 195 countries into ten boxes: Italy, Texas, Greenland, Australia and the USA, Russia, Africa, the Moon, the Atlantic, Mars and the Pacific. Real shapes, real size, real physics, and nobody gets cut. Pick your country now: which box lets it in first?

"""+"\n".join(f"{mm(t)} {x}" for t,(a,x) in zip(q,CH))+"""

THE FIRST BOX THAT LET YOUR COUNTRY IN
"""+"\n".join(L)+"""

The small print, for the curious:
- 195 countries: 193 UN members, Vatican City and Palestine. The smallest always go first.
- Every country and every box has its own equal-area map, so nothing is stretched. Distant islands and overseas parts are left out.
- Italy, Russia, Australia and Africa: mainland only. USA: the 48 states that hang together.
- The Moon and Mars are discs with exactly the area of their whole surface: 37.9 and 144.4 million km².
- The Atlantic has the Gulf of Mexico and the Caribbean, but no Mediterranean. The Pacific has no seas along the coast of Asia.
- When nothing fits any more, we shake. With one more shake it can be one or two more: the numbers are what happened here, not a proof.

Outlines: Natural Earth, US Census Bureau. Planets: https://nssdc.gsfc.nasa.gov/planetary/factsheet/
Flags: flag-icons (MIT).

Music, all of it computed for this film: the Can-Can, Funiculi funicula, The Yellow Rose of Texas, the Sugar Plum Fairy, Waltzing Matilda, Yankee Doodle, William Tell, Korobeiniki, Zarathustra, the Moonlight Sonata, Drunken Sailor, Holst's Mars, the Mountain King, Ode to Joy. How many did you recognize?
Animation and physics made with code. Narration is an AI voice.

#geography #countries #maps"""
m=dict(title="How Many Countries Fit on the MOON? And in Texas? And in Africa?",description=d,tags=["how many countries fit inside","how many countries fit in the moon","how many countries fit in africa","how many countries fit in russia","how many countries fit in texas","how many countries fit in the usa","true size of countries","country size comparison","real size of africa","mercator map","greenland vs africa","pacific ocean size","mars surface area","geography","countries of the world","physics simulation","flags","maps"],chapters={})
m.pop("chapters"); assert len(m["title"])<=100 and "<" not in d and ">" not in d; print(len(m["title"]),"letters,",len(d.encode()),"bytes"); assert len(d.encode())<=5000; json.dump(m,open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(d)
c="""Which box let YOUR country in first? 📦 Write your country, and tell us what we should fill next! And how many of the old tunes did you recognize? 🎵"""
open(D+"/comment.txt","w").write(c); print("\n"+c)
