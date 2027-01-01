"""x18, the words and the clock. M = Math (af_heart), G = Gut (am_fenrir); every hungry thing has a voice of its own: P park, D theme park, A airport, C cowboy (the ranch and Texas), I iceberg, T train of the city, N Greenland, R parrot of the forest, S Sahara, L little Pluto.
SEQ: ("scene",name) | ("ST",picture from here on) | (key, voice, pause before, text) | ("ASK",seconds to think) | ("WAIT",s) | ("EAT",name): the next countries are eaten, one for every note of TUNE[name] | ("BONK",country): it is too big
python3 words.py script OUTDIR | times"""
import json,os,sys,math,subprocess; D=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); BAR=1.6
def run(tx,o=0):
    """a melody: "A3:1" = note and beats, notes without a number last as long as the one before"""
    N=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11); b=0.; L=[]; d=.5
    for w in tx.split():
        if w=="|": continue
        n,_,q=w.partition(":"); d=float(q) if q else d
        if n!="-": m=N[n[0]]+n.count("#")-n[1:].count("b")+12*(int(n[-1])+1)+o; L.append((round(b,4),m))
        b+=d
    return L,b
KING="A3 B3 C4 D4 E4 C4 E4:1"; GALOP="G4:.25 G4 G4:.5 G4:.25 G4 G4:.5 G4:.25 G4 C5:.5 D5 E5"; GAL2="G4:.25 G4 G4:.5 G4:.25 G4 G4:.5 C5:.25 E5 D5:.5 B4 G4"; GAL4="C5:.25 E5 G5:1.25 F5:.25 E5 D5 C5:.5 E5 C5"; GALF="C5:.25 E5 G5:.5 F5:.25 E5 D5:.5 C5:.25 E5 C5:.5 G4:.5 C5:.5"
#      name: (beats per minute, melody) - one note for every country; all melodies are older than 120 years
TUNE=dict(hook=(156,"A3:.5 B3 C4 D4 E4 C4 E4:1 D#4:.5 B3 D#4:1 D4:.5 Bb3 D4:1 A3:.5 B3 C4 D4 E4 C4 E4 A4 G4:1"),
r1=(120,"C4:.5 G4:1"), r2=(120,"E4:.75 D4 C4:1"), r3=(100,"D4:.75 A3:1"),                                    # r2: Three Blind Mice
r4a=(132,"A3:.5 B3 C4 D4 E4 C4 E4:1"), r4b=(132,"D#4:.5 B3 D#4:1 D4:.5 Bb3:1"), r4c=(132,"D4:1 E4:.5 A4:1"),     # In the Hall of the Mountain King (Grieg)
r5=(132,"C4:.5 C4 D4 E4 C4 E4 D4:1"),                                                                         # Yankee Doodle
r6=(108,"G4:.75 A4:.25 G4:.5 F4 E4 F4 G4:1"),                                                                  # London Bridge
r7=(176,"C4:2 | D4:.5 F4 E4 D4 | G4:1 G4 | G4:.5 A4 E4 F4 | D4:1 D4 | D4:.5 F4 E4 D4 | C4 C5 B4 A4 | G4 F4 E4 D4 | C4:2 | D4:.5 F4 E4 D4 | G4:1 G4 | G4:.5 A4 E4 F4 | D4:1 D4 | D4:.5 F4 E4 D4 | C4 G4 E4:1 | C4:1"),   # Can-Can (Offenbach)
r8=(144," ".join([GALOP,GAL2,GALOP,GAL4,GALOP,GAL2,GALF])),                                                    # William Tell (Rossini)
r9=(132,"E4:.5 E4 E4:1 E4:.5 E4 E4:1 E4:.5 G4 C4:1"),                                                          # Jingle Bells
r10=(150,"A3:.5 B3 C4 D4 E4 C4 E4:1 D#4:.5 B3 D#4:1 D4:.5 Bb3 D4:1 A3:.5 C4 E4 A4:1"),
r11=(126,"C4:.5 E4 G4 A4:.75 G4:.25 E4:1"), r12=(96,"A3:1 E3:1"), r13=(84,"A3:.75 A3 F3:1"), r14=(60,"C3:1"))
SEQ=[
("scene","open"),("ST","hook"),("WAIT",.20),
("a1","G",.0,"This airport is bigger than twenty-two countries!"),
("a2","M",.12,"So it eats twenty-two countries."),
("ST","title"),
("a3","M",.35,"Here's the rule. If one thing is bigger than your whole country, your country gets eaten."),
("a4","M",.25,"Fourteen rounds. Every round, something bigger comes. Who survives?"),
# ------------------------------------------------------------------ the row
("scene","line"),("ST","line"),
("b1","M",.30,"We rolled all one hundred ninety-five countries into balls. More land, bigger ball."),
("b2","M",.25,"If the Vatican is a pea, Russia is as tall as a sixteen-floor building."),
("b3","G",.25,"Find your country, and say it out loud! I take Malta!"),("WAIT",1.6),
# ------------------------------------------------------------------ 1
("scene","r1"),("ST","c1"),
("c1","M",.45,"Round one. One park! Central Park, in New York."),
("c2","P",.20,"Hey! I'm eating here!"),("EAT","r1"),
("c3","M",.10,"It's bigger than the Vatican and Monaco together."),("BONK","nr"),
("c4","M",.10,"But Nauru is bigger than the park. So Nauru is safe. For now."),
# ------------------------------------------------------------------ 2
("scene","r2"),("ST","c2"),
("d1","M",.45,"Round two. One theme park! Walt Disney World, in Florida."),
("d2","D",.20,"Please keep your hands, feet and flags inside the ride!"),("EAT","r2"),
("d3","G",.15,"San Marino is seventeen hundred years old! Eaten by a theme park!"),
# ------------------------------------------------------------------ 3
("scene","r3"),("ST","c3"),
("e1","M",.45,"Round three. One plant!"),
("e2","G",.20,"No plant is bigger than a country!"),
("e3","M",.20,"This one is. It's seagrass in Australia. It has been copying itself for four thousand five hundred years."),("EAT","r3"),
("e4","G",.15,"Poor Liechtenstein! Eaten by a salad!"),
# ------------------------------------------------------------------ 4
("scene","r4"),("ST","c4"),
("f1","M",.45,"Round four. One airport! King Fahd Airport, in Saudi Arabia."),
("f2","A",.55,"Final call for all small countries!"),("EAT","r4a"),
("f3","G",.05,"No! Malta! That was my country!"),("EAT","r4b"),
("f4","M",.15,"Singapore builds new land in the sea. The plan for twenty thirty is seven hundred sixty-six square kilometers. The airport has seven hundred seventy-six."),
("f5","G",.20,"Ten too few!"),("EAT","r4c"),("BONK","bh"),
("f6","M",.10,"Bahrain is saved! By eleven square kilometers!"),
("f7","M",.25,"Bahrain builds new land, too. Sixty years ago, this airport would have eaten it."),
("f8","G",.20,"Okay, new country. Jamaica!"),
# ------------------------------------------------------------------ 5
("scene","r5"),("ST","c5"),
("g1","M",.45,"Round five. One farm! King Ranch, in Texas."),
("g2","C",.20,"Howdy, Luxembourg!"),("EAT","r5"),
("g3","G",.15,"Bahrain! You were just saved!"),
# ------------------------------------------------------------------ 6
("scene","r6"),("ST","c6"),
("h1","M",.45,"Round six. One piece of ice! It broke off Antarctica in the year two thousand."),
("h2","I",.20,"Chill, everybody."),
("h3","G",.20,"Stay away from Jamaica! It's hot there! You'll melt!"),("EAT","r6"),
("h4","M",.15,"Later, it did melt. But first, it was a little bigger than Jamaica."),
("h5","G",.20,"Fine. I take Denmark!"),
# ------------------------------------------------------------------ 7
("scene","quiz"),("ST","quiz"),
("i1","M",.45,"Round seven is only one city. How many countries can one city eat? A: six. B: sixteen. Or C: forty-six?"),("ASK",3.2),
("ST","c7"),
("j1","M",.10,"C! Forty-six! This is Chongqing, in China. On paper, it's one city, with thirty-two million people."),
("j2","T",.45,"Next stop: Switzerland! Next stop: Denmark!"),("EAT","r7"),("BONK","at"),
("j3","M",.10,"Austria is saved! It's only two percent bigger!"),
("j4","G",.20,"Denmark is gone, too. I need something big. Germany!"),
# ------------------------------------------------------------------ 8
("scene","r8"),("ST","c8"),
("k1","C",.45,"Remember my little farm? I'm the rest of Texas!"),
("k2","M",.20,"Round eight. One state! Hold on to your flags!"),("EAT","r8"),
("k3","G",.20,"It ate Germany! And France! And Japan!"),
("k4","M",.15,"Seventy-five countries! No country in the European Union is bigger than Texas."),
("k5","G",.20,"Then I take Nigeria! Nigeria is huge!"),
# ------------------------------------------------------------------ 9
("scene","r9"),("ST","c9"),
("l1","M",.45,"Round nine. One national park! It's in the north of Greenland. Ice, polar bears, and about forty people."),("EAT","r9"),
("l2","G",.15,"Nigeria has two hundred forty million people! Eaten by a park with forty!"),("BONK","eg"),
("l3","M",.10,"Egypt is saved, by three percent."),
("l4","G",.20,"I take Mexico!"),
# ------------------------------------------------------------------ 10
("scene","r10"),("ST","c10"),
("m1","N",.45,"That park? That's only my corner."),
("m2","M",.20,"Round ten. One island! Greenland."),("EAT","r10"),
("m3","G",.10,"Mexico! No!"),("BONK","sa"),
("m4","M",.10,"That was close! Most websites say Greenland is bigger than Saudi Arabia. But the United Nations says it's smaller."),
("m5","G",.20,"Saved by the United Nations!"),
# ------------------------------------------------------------------ twelve left
("scene","vote"),("ST","vote"),
("v1","M",.45,"Only twelve countries are left. Which one will be the last one? Choose now!"),("ASK",3.2),
("v2","G",.10,"India! It has the most people!"),
# ------------------------------------------------------------------ 11
("scene","r11"),("ST","c11"),
("n1","M",.45,"Round eleven. One forest! The Amazon."),
("n2","R",.20,"Polly wants a country!"),("EAT","r11"),
("n3","G",.15,"India! Almost one and a half billion people, eaten by trees!"),
("n4","G",.25,"Okay, Brazil! The Amazon is in Brazil. It can't eat its own house!"),
# ------------------------------------------------------------------ 12
("scene","r12"),("ST","c12"),
("o1","S",.45,"Does anybody have some water?"),
("o2","M",.20,"Round twelve. One desert! The Sahara."),("EAT","r12"),
("o3","G",.10,"Not Brazil!"),
("o4","M",.20,"Only four countries on Earth are bigger than this desert."),
("o5","G",.20,"Then I take Canada!"),
# ------------------------------------------------------------------ 13
("scene","r13"),("ST","c13"),
("p1","M",.45,"Round thirteen. One continent, without a single country! Antarctica."),("EAT","r13"),
("p2","G",.15,"Canada, too? But then the last one is Russia! Russia wins!"),("WAIT",1.1),
("p3","M",.10,"Wait. I said fourteen rounds."),
# ------------------------------------------------------------------ 14
("scene","last"),("ST","hello"),
("q1","L",.90,"Hi! Do you remember me?"),
("q2","G",.25,"Pluto! You're so cute! And so small!"),
("ST","myth"),
("q3","M",.25,"You can read it everywhere: Russia is bigger than Pluto. That's what people thought, until a spaceship flew past in twenty fifteen, and measured it."),
("ST","vote2"),
("q4","M",.30,"So, who is bigger? Russia, or Pluto?"),("ASK",3.2),
("ST","peel"),
("q5","M",.10,"Let's peel Pluto, like an orange! The skin of a ball is exactly as big as four circles."),
("ST","duel"),
("q6","M",.30,"Pluto: seventeen point seven million. Russia: seventeen point one."),("EAT","r14"),
("ST","zero"),
("q7","G",.35,"Pluto ate Russia! Nobody is left!"),
("q8","L",.30,"You deleted me in two thousand six. Now we're even."),("WAIT",.9),
# ------------------------------------------------------------------ the end
("scene","end"),("ST","table"),
("s1","M",.45,"Here is what ate every country. Find yours!"),("WAIT",5.5),
("ST","bye"),
("s2","M",.35,"What ate your country? And who should be hungry next time? Tell us in the comments!"),
("s3","G",.20,"Next time, I take Pluto!"),("WAIT",1.5)]
VO="MGPDACITNRSL"
LINE={e[0]:e for e in SEQ if len(e)==4}
def lines_(): return [(e[0],e[3]) for e in SEQ if len(e)==4]
def lines(v=None): return [e for e in SEQ if len(e)==4 and (v is None or e[1]==v)]
def rec(k,ext="mp3"):
    f=f"{D}/audio/{k}"; return f"{f}.{ext}" if os.path.exists(f+".json") and os.path.exists(f+".mp3") else f"{WD}/x18/fake/{k}.{ext}"
def load(k): return json.load(open(rec(k,"json")))
def clockof(k): j=load(k); return "".join(j["characters"]),j["character_start_times_seconds"],j["character_end_times_seconds"]
def notes(n):
    """[(seconds after the start, midi note)], length in seconds"""
    bpm,tx=TUNE[n]; L,b=run(tx); q=60/bpm; return [(a*q,m) for a,m in L],b*q
def build(dur):
    """AT start of every line, SHOTS scenes, ST pictures (name, scene, from, to), ASK countdowns, EAT name: (from, to, [second of every bite]), BONK country: second of the blow"""
    t=0.; AT={}; SC=[]; ST=[]; ASK=[]; EA={}; BO={}; pend=[]
    def flush(a):
        for n in pend: ST.append([n,SC[-1][0],round(a,3)])
        pend.clear()
    for e in SEQ:
        if e[0]=="scene": t=math.ceil((t+.10)/BAR-1e-6)*BAR if e[1]!="open" else 0.; t=round(t*60)/60; SC.append((e[1],t))
        elif e[0]=="ST": pend.append(e[1])
        elif e[0]=="WAIT": flush(SC[-1][1] if t==SC[-1][1] else t); t+=e[1]
        elif e[0]=="EAT": L,b=notes(e[1]); a=t+.55; EA[e[1]]=(round(t+.10,3),round(a+b,3),[round(a+q,4) for q,_ in L]); t=a+b
        elif e[0]=="BONK": BO[e[1]]=round(t+.34,3); t+=.80
        elif e[0]=="ASK": ASK.append((SC[-1][0],round(t+.10,3),round(t+.10+e[1],3))); t+=e[1]+.20
        else: k,_,gap,_=e; a=t+gap; flush(SC[-1][1] if t==SC[-1][1] else max(t,a-.16)); AT[k]=round(a,3); t=a+dur[k]
    t=round(t*30)/30; E=[a for _,a in SC[1:]]+[t]; S2=[x[2] for x in ST[1:]]+[t]
    return dict(AT=AT,DUR=dur,SHOTS=[(n,a,b) for (n,a),b in zip(SC,E)],ST=[(*x,b) for x,b in zip(ST,S2)],ASK=ASK,EAT=EA,BONK=BO,END=t)
if __name__=="__main__":
    m=sys.argv[1]
    if m=="script":
        for v in VO: o=f"{sys.argv[2]}/{v}"; os.makedirs(o,exist_ok=True); json.dump([[e[0],e[3]] for e in lines(v)],open(o+"/script.json","w"),indent=0,ensure_ascii=False); subprocess.check_call(["cp",D+"/say.json",o+"/say.json"])
        json.dump([[e[0],e[3]] for e in lines()],open(D+"/script.json","w"),indent=0,ensure_ascii=False); print({v:len(lines(v)) for v in VO},sum(len(e[3].split()) for e in lines()),"words")
    elif m=="tunes":
        import data18 as D18; n=dict(r4=sum(len(run(TUNE[k][1])[0]) for k in("r4a","r4b","r4c")))
        for i,e in enumerate(D18.MEAL): k=f"r{i+1}"; have=n.get(k) or len(run(TUNE[k][1])[0]); print(k,"countries",len(e),"notes",have,"OK" if have==len(e) else "WRONG","" if k=="r4" else f"{notes(k)[1]:.1f} s")
    elif m=="times":
        dur={e[0]:round(float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",rec(e[0])])),3) for e in lines()}; print("stand-ins:",sum("/fake/" in rec(e[0]) for e in lines())); T=build(dur); json.dump(T,open(D+"/times.json","w")); print("total",round(T["END"],1)); print(" ".join(f"{n}@{a:.1f}+{b-a:.1f}" for n,a,b in T["SHOTS"])); print(" ".join(f"{s}:{n}@{a:.1f}" for n,s,a,_ in T["ST"]))
