"""meta.json for x18: title, description with chapters, who was eaten by what, the small print with sources; comment.txt = the first comment"""
import json,os,sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); import data18 as D18
T=json.load(open(D+"/times.json")); mm=lambda t: f"{int(t)//60}:{int(t)%60:02}"; st=lambda n: next(a for m,s,a,b in T["ST"] if m==n)
TH=D18.THINGS; AREA=D18.AREA; MEAL=D18.MEAL
CH=[("hook","One airport, 22 countries"),("title","The rule"),("line","195 countries, one row"),("c1","Round 1: a park"),("c2","Round 2: a theme park"),("c3","Round 3: a plant"),("c4","Round 4: an airport"),("c5","Round 5: a farm"),("c6","Round 6: an iceberg"),("quiz","Round 7: a city"),("c8","Round 8: a state"),("c9","Round 9: a national park"),("c10","Round 10: an island"),("vote","The last twelve: make your guess"),("c11","Round 11: a forest"),("c12","Round 12: a desert"),("c13","Round 13: a continent"),("hello","Round 14: ???"),("table","What ate your country?")]
k=[]
for a,x in CH:                       # every chapter 10 seconds or longer
    if not k or int(st(a))-int(st(k[-1][0]) if len(k)>1 else 0)>=10: k.append((a,x))
CH=k
d=f"""What if everything that is bigger than your country could eat it? An airport, a farm, a single plant... 14 hungry things, 195 countries. Say your country out loud before you start!

"""+"\n".join(f"{mm(st(a)) if st(a)>.5 else '0:00'} {x}" for a,x in CH)+f"""

THE 14 HUNGRY THINGS (square kilometers, and how many countries each one ate)
"""+"\n".join(f"{i+1}. {n}: {v}, ate {len(MEAL[i])}" for i,(n,v) in enumerate((("Central Park","3.41"),("Walt Disney World","about 101"),("A seagrass plant in Shark Bay","200"),("King Fahd Airport","776"),("King Ranch","3,340"),("Iceberg B-15","about 11,000"),("Chongqing","82,400"),("Texas","695,662"),("Northeast Greenland National Park","972,000"),("Greenland","2,166,086"),("The Amazon rainforest","6,000,000"),("The Sahara","9,200,000"),("Antarctica","14,200,000"))))+"""
14. Watch it first!

The small print, for the curious:
- Country sizes are from the United Nations (land and lakes, no sea). For Nauru and Sudan we use the World Bank, for Bahrain its government (787, it keeps growing).
- Most websites give Saudi Arabia 2,149,690. The UN says 2,206,714, so it is just a little bigger than Greenland.
- France has 551,500 in Europe. With its regions overseas it is still smaller than Texas.
- Chongqing is a city on paper. Most of it is mountains, villages and farms.
- The iceberg broke off in March 2000 and fell to pieces over 18 years.
- The plant is a seagrass that has been copying itself for about 4,500 years.
- The last one is 2,376.6 km wide. For years people thought it was smaller, that is why the old "fun fact" is still around.

UN table: https://unstats.un.org/unsd/demographic-social/products/dyb/documents/dyb2025/table03.pdf
Airport: https://www.guinnessworldrecords.com/world-records/100257-largest-airport-area
Plant: https://www.uwa.edu.au/news/article/2022/june/largest-known-plant-on-earth-discovered-at-shark-bay-and-its-4500-years-old
Ranch: https://en.wikipedia.org/wiki/King_Ranch
Iceberg: https://en.wikipedia.org/wiki/Iceberg_B-15
City: https://english.cq.gov.cn/aboutchongqing/
Park in Greenland: https://www.guinnessworldrecords.com/world-records/66425-largest-national-park
Singapore's plan: https://www.sg101.gov.sg/infra/case-studies/sand
Bahrain: https://www.newsofbahrain.com/bahrain/121600.html
Round 14: https://arxiv.org/abs/1603.00821
Flags: flag-icons (MIT). Map shapes: world-countries (ODbL).

Music: my own game console band, computed note by note. Every bite is a note of an old song: Grieg, Rossini, Offenbach, Yankee Doodle, Jingle Bells...
Animation made with code. Narration is an AI voice.

#countries #geography #flags"""
m=dict(title="If This AIRPORT Is Bigger Than Your Country, It's DELETED! (14 Rounds)",description=d,tags=["country size comparison","countries by size","if your country is smaller than this","country elimination","countries battle royale","last country standing","countryballs","smallest countries","biggest countries","singapore","malta","texas vs europe","greenland size","pluto vs russia","amazon rainforest","sahara","antarctica","geography quiz","true size of countries","play along"])
assert len(m["title"])<=100 and "<" not in d and ">" not in d; print(len(m["title"]),"letters,",len(d.encode()),"bytes"); assert len(d.encode())<=5000; json.dump(m,open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(d)
c="""What ate YOUR country? 🍽️ Write your country, and I'll tell you the smallest thing in the world that is bigger. And who should be hungry next time? 👇"""
open(D+"/comment.txt","w").write(c); print("\n"+c)
