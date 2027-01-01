"""meta.json for x19: title, description with chapters, who was eaten by whom, the small print with sources; comment.txt = the first comment"""
import json,os,sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); import data19 as D18
T=json.load(open(D+"/times.json")); mm=lambda t: f"{int(t)//60}:{int(t)%60:02}"; st=lambda n: next(a for m,s,a,b in T["ST"] if m==n); MEAL=D18.MEAL
CH=[("hook","One channel against 195 countries"),("line","Countries become balls"),("c1","Round 1: our own channel"),("c2","Round 2: a ship"),("c3","Round 3: a school"),("c4","Round 4: a stadium"),("c5","Round 5: a concert"),("c6","Round 6: a train station"),("quiz","Round 7: a video game"),("c8","Round 8: a city"),("c9","Round 9: a playground"),("c10","Round 10: the biggest channel"),("hello","Round 11: ???"),("dark","Who said that?"),("bite","The Vatican is worried"),("table","Who ate your country?")]
q=[st(a) for a,_ in CH]+[T["END"]]; q[0]=0; short=[(CH[i][0],int(q[i+1])-int(q[i])) for i in range(len(CH)) if int(q[i+1])-int(q[i])<10]; assert not short,short      # every chapter 10 seconds or longer
d=f"""What if every crowd that is bigger than your country could eat it? A ship, a school, a concert, a video game, the biggest YouTube channel... 11 hungry crowds, 195 countries. Say your country out loud before you start!

"""+"\n".join(f"{mm(t)} {x}" for t,(a,x) in zip(q,CH))+f"""

THE 11 CROWDS (how many, and how many countries each one ate)
"""+"\n".join(f"{i+1}. {n}: {v}, ate {len(MEAL[i])}" for i,(n,v) in enumerate((("This channel on January 1","3 subscribers"),("Icon of the Seas, with crew","9,950"),("City Montessori School, Lucknow","61,345"),("Narendra Modi Stadium","132,000"),("Lady Gaga on Copacabana beach","2.1 million"),("Shinjuku Station, per day","3.59 million"),("Steal a Brainrot, at the same moment","25,868,678"),("Jakarta","41.9 million"),("Roblox, per day","151.5 million"),("MrBeast, December 2026","533 million"))))+"""
11. Watch it first!

The small print, for the curious:
- Country populations: United Nations, estimate for July 1, 2026.
- 2.1 million at the concert is the number of the city of Rio. The organizers said 2.5 million.
- Shinjuku counts passengers in 2018, not different people. Somebody who comes back in the evening counts again.
- Jakarta is the whole built-up area, as the UN counts it, not only the city inside its official border.
- One person can have two accounts, so subscribers and players are not exactly people.
- 54 billion bacteria per cubic centimeter is the highest number the scientists found, in the most crowded spots of the sponge.
- Nobody named in this film has anything to do with it.

Countries: https://ourworldindata.org/grapher/population-with-un-projections
Ship: https://en.wikipedia.org/wiki/Icon_of_the_Seas
School: https://en.wikipedia.org/wiki/City_Montessori_School
Stadium: https://en.wikipedia.org/wiki/Narendra_Modi_Stadium
Concert: https://en.wikipedia.org/wiki/Todo_Mundo_no_Rio
Station: https://en.wikipedia.org/wiki/Shinjuku_Station
Game: https://www.guinnessworldrecords.com/world-records/503322-most-concurrent-players-for-a-videogame-made-in-roblox
City: https://www.un.org/sustainabledevelopment/blog/2025/11/press-release-wup2025/
Playground: https://factsfigs.com/projects/gaming/how-many-people-play-roblox
Channel: https://en.wikipedia.org/wiki/List_of_most-subscribed_YouTube_channels
Round 11: https://pmc.ncbi.nlm.nih.gov/articles/PMC5517580
Flags: flag-icons (MIT). Map shapes: world-countries (ODbL).

Music: my own band of stamping, clapping and whistling people, computed note by note. Every bite is a note of an old song: Beethoven, Mozart, Grieg, the Flight of the Bumblebee, La Cucaracha...
Animation made with code. Narration is an AI voice.

#countries #geography #flags"""
m=dict(title="If This YOUTUBER Is Bigger Than Your Country, It's DELETED! (11 Rounds)",description=d,tags=["countries by population","population comparison","if your country is smaller than this","country elimination","countries battle royale","last country standing","countryballs","smallest countries","biggest countries","most subscribed youtube channel","mrbeast subscribers","roblox players","steal a brainrot","jakarta","shinjuku station","mongolia","bangladesh vs russia","vatican city","geography quiz","play along"])
assert len(m["title"])<=100 and "<" not in d and ">" not in d; print(len(m["title"]),"letters,",len(d.encode()),"bytes"); assert len(d.encode())<=5000; json.dump(m,open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(d[:1900])
c="""Who ate YOUR country? 🍽️ Write your country, and I'll tell you the smallest crowd in the world that is bigger. And the Vatican is watching our subscriber count 👀"""
open(D+"/comment.txt","w").write(c); print("\n"+c)
