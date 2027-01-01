"""Countries vs Gravity: takes the finished country videos from en/ over to the second channel.
python3 cvg/make.py : writes cvg/NAME/meta.json (own text, sources and licenses), links film, thumbnail, voice; prints what is too long or still names the other channel
python3 cvg/make.py plan 2027-01-02 : writes cvg/plan.json: one Short a day, two long films a week, never two of a kind in a row"""
import json,os,re,sys,datetime as dt
C=os.path.dirname(os.path.abspath(__file__)); E=C+"/../en"; NAME=open(C+"/name.txt").read().strip()      # the name of the channel stands in name.txt
# data behind every film; the license texts were read at the source on 1 Jan 2027
T=dict(
ne="Map: Natural Earth (public domain). Morocco and Western Sahara: contains information from world-countries (https://github.com/mledoze/countries), which is made available here under the Open Database License (ODbL). Parts that the map lists on their own (like Somaliland, Northern Cyprus or Crimea) belong to their UN member here.",
us="States: US Census Bureau (public domain).",
wc="Contains information from world-countries (https://github.com/mledoze/countries), which is made available here under the Open Database License (ODbL).",
wb="Numbers: World Bank Open Data (CC BY 4.0), https://data.worldbank.org",
un="People: United Nations, World Population Prospects 2024 (CC BY 3.0 IGO), by way of Our World in Data (CC BY 4.0).",
fi="Flags: flag-icons (MIT license).",fw="Flags: drawings from Wikimedia Commons (public domain).")
BORDER="The borders in this video are not a statement on any dispute. 195 countries = 193 members of the United Nations plus its 2 observer states."
MADE="Animation, simulation, sounds and music are made with my own code for this video. The narration is an AI voice."
USE={**{f"s{i}":"wc wb fi" for i in range(131,139)},"s139":"wc fi",**{f"s{i}":"ne fw" for i in range(140,144)},**{f"s{i}":"ne un fw" for i in range(150,158)},**{f"s{i}":"ne fw" for i in range(160,176)},"s162":"ne us fw","s166":"ne us fw",
"x04":"wc wb fi","x05":"wc wb fi","x06":"wc wb fi","x07":"wc fi","x08":"fi","x09":"ne fi","x10":"ne fi","x11":"ne fi","x12":"ne wc wb fi","x13":"fi","x14":"fi","x15":"fi","x16":"wb fi","x17":"ne us","x18":"wc wb fi","x20":"fw","x21":"ne us fi"}
# not taken over: x19 and s176 talk about the other channel
SHORTS="""s171 s157 s169 s153 s162 s140 s150 s173 s139 s154 s172 s131 s155 s163 s141 s152 s167 s138 s156 s168 s132""".split()      # the strongest questions first (RESEARCH.md: what got the most views elsewhere)
FILMS="x21 x05 x11 x12 x04 x17".split()
REST=[n for n in USE if n not in SHORTS+FILMS]
def text(n):
    m=json.load(open(f"{E}/{n}/meta.json")); d=m["description"]
    if "@CHAPTERS@" in d: d=d.replace("@CHAPTERS@",open(f"{E}/{n}/chapters.txt").read().strip())
    d=d.replace("6:50 Gut vs Math","6:50 The last bet").replace("the long videos on my channel, Gut vs Math","the long films on my channel, "+NAME).replace("on my channel, Gut vs Math","on my channel, "+NAME).replace("Guess first, then check.","Guess first!")
    d=re.sub(r"(?:Simulation and animation|Animation(?: and physics)?) (?:generated|made) with code\. Narration is an AI voice\.?","",d)
    for x in(r"Flags: flag-icons \(MIT(?: license)?\)\.?",r"Flags: drawings from Wikimedia Commons \(public domain\)\.?",r"Outlines: Natural Earth\.?(?=\n)",r"Map: Natural Earth, equal-area\.",r"Map: Natural Earth\. Drawings of the flags: Wikimedia Commons, public domain\."): d=re.sub(r"[ \t]*"+x,"",d)
    tags=re.search(r"\n(#\w+(?: #\w+)*)\s*$",d); d=d[:tags.start()] if tags else d; d=re.sub(r"\n{3,}","\n\n",d).strip()
    u=USE[n].split(); b="DATA AND LICENSES\n"+"\n".join(T[k] for k in u if not(k=="wc" and "ne" in u))+"\n"+(BORDER if set(u)&{"ne","wc"} else "195 countries = 193 members of the United Nations plus its 2 observer states.")+"\n\n"+MADE
    if n=="x17": b=b.replace(" 195 countries = 193 members of the United Nations plus its 2 observer states.","")
    m["description"]=d+"\n\n"+b+("\n\n"+tags.group(1) if tags else ""); return m
def link(n):
    o=f"{C}/{n}"; os.makedirs(o,exist_ok=True)
    for f in(n+".mp4","thumbnail.png","audio","script.json"):
        a=f"{E}/{n}/{f}"; z=f"{o}/{f}"
        if os.path.lexists(z): os.remove(z)
        if os.path.exists(a): os.symlink(os.path.relpath(a,o),z)
def main():
    for n in USE:
        m=text(n); link(n); json.dump(m,open(f"{C}/{n}/meta.json","w"),indent=1,ensure_ascii=False); L=len(m["description"].encode()); w=re.findall(r".{0,30}[Gg]ut (?:vs|versus|against).{0,20}",m["description"]+m["title"])
        if L>5000 or w or set("<>")&set(m["description"]) or not os.path.exists(f"{C}/{n}/{n}.mp4"): print("LOOK:",n,L,w,"no film" if not os.path.exists(f"{C}/{n}/{n}.mp4") else "")
    print(len(USE),"videos,",len(REST),"of them in reserve:",*REST)
def plan(day):
    d0=dt.date.fromisoformat(day); S=[]
    for i,n in enumerate(SHORTS): S.append([n,f"{d0+dt.timedelta(i)}T12:00:00Z"])
    d=d0; k=0
    while k<len(FILMS):
        if d.weekday() in(2,5) and d>d0: S.append([FILMS[k],f"{d}T16:00:00Z"]); k+=1      # Wednesday and Saturday
        d+=dt.timedelta(1)
    f=C+"/plan.json"; json.dump(dict(schedule=sorted(S,key=lambda x:x[1]),replace=[],reserve=REST),open(f,"w"),indent=1); [print(at,n,json.load(open(f"{C}/{n}/meta.json"))["title"]) for n,at in sorted(S,key=lambda x:x[1])]
if __name__=="__main__": main(); sys.argv[1:2]==["plan"] and plan(sys.argv[2])
