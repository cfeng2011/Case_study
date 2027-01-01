"""x12, the words and the clock. Three voices: M = Math (af_heart), G = Gut (am_fenrir), B = Bob, the black hole (am_onyx, lowered).
SEQ: ("scene",name) | ("ST",picture from here on) | (key, voice, pause before, text) | ("ASK",seconds to think) | ("WAIT",s)
python3 words.py script OUTDIR | times | check"""
import json,os,sys,math,subprocess; D=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); BAR=1.8
SEQ=[
("scene","open"),("ST","drop"),
("o1","M",.55,"This is India. One point four six billion people."),
("o2","M",.20,"And these are all the other countries. One after another, the smallest ones first."),
("o3","M",.20,"Ten countries. Fifty. One hundred! And India doesn't even move."),
("o4","G",.15,"What? One hundred countries, and that's still not enough?"),
("o5","M",.15,"So how many does it take to beat India? Write down your guess, now! And at the very end, one single person decides everything."),("WAIT",.3),
# ------------------------------------------------------------------ the ring
("scene","ring"),("ST","intro"),
("r1","G",.70,"Ladies and gentlemen! In the left corner, the heavyweight champion of the world: India!"),
("r2","M",.45,"The rules are simple. One person is one point. The side with more people wins."),
("ST","bob"),
("r3","B",.35,"Can I play, too?"),
("r4","G",.95,"Bob! You're a black hole! Get off the scale!"),
("r5","B",.20,"Fine."),("WAIT",.7),
# ------------------------------------------------------------------ round 1: the small ones
("scene","small"),("ST","vatican"),
("a1","M",.60,"Round one: the small ones. Number one is Vatican City, with eight hundred eighty people."),
("a2","M",.20,"That's how many babies are born in India every twenty minutes."),
("a3","G",.20,"Okay, that's not fair."),
("ST","tiny"),
("a4","M",.25,"Tuvalu. Nauru. Palau. San Marino. Number twenty-four: Iceland. Number thirty-three: Luxembourg. Number fifty: Slovenia. And we're at two percent."),
("a5","G",.20,"Two percent? That's nothing!"),
("ST","quiz"),
("a6","M",.25,"So make your guess. How many countries does it take to beat India? A: fifty-six. B: one hundred six. Or C: one hundred fifty-six?"),
("ASK",3.4),
("ST","climb"),
("a7","M",.20,"Number sixty-five: Mongolia. Seventy-six: Ireland. Seventy-nine: Norway. And ninety-seven: Belarus. That's half of all countries in the world! And together, they weigh less than Indonesia."),
("a8","M",.25,"One hundred six: Tajikistan. Not even a quarter. So it's not B."),
("a9","G",.15,"Come on, people! Get in there!"),
("a10","M",.20,"One hundred thirty-two: Kazakhstan. Halfway there! Australia. Nepal. Peru. Ghana. Poland. It's moving! One hundred fifty-five: Morocco. Ninety-eight percent!"),
("a11","M",.35,"And number one hundred fifty-six: Ukraine!"),
("a12","G",.70,"Yes! We beat India!"),
("a13","M",.20,"One hundred fifty-six countries, just to beat one. That's four out of five countries on Earth."),("WAIT",.5),
# ------------------------------------------------------------------ round 2: continents
("scene","cont"),("ST","quizc"),
("b1","G",.60,"Round two! No more small ones. I'm sending whole continents!"),
("b2","M",.20,"Careful. Only one of these can beat India alone. Which one? A: all of Europe. B: all of Africa. Or C: all of America, North and South?"),
("ASK",3.4),
("ST","europe"),
("b3","M",.25,"Europe, and we even count all of Russia. Forty-five countries. That's only half of India!"),
("ST","america"),
("b4","M",.35,"All of America, from Canada to Chile. Thirty-five countries, one billion people. Not enough!"),
("ST","africa"),
("b5","M",.35,"And Africa. Fifty-four countries, one and a half billion people. Africa wins!"),
("b6","G",.25,"I knew it. Kind of."),
("ST","map"),
("b7","M",.30,"But look at this. Take Europe. Add North America. Add Australia, New Zealand, and all the islands of the Pacific. And now Chile, Bolivia, Ecuador, Paraguay, Uruguay, Guyana, and Suriname. That's eighty-nine countries."),
("b8","G",.20,"Eighty-nine against one? Easy!"),
("b9","M",.30,"No. India still wins. By one million people."),("WAIT",.6),
# ------------------------------------------------------------------ round 3: the copy machine
("scene","copy"),("ST","copyus"),
("k1","G",.60,"Round three! I've got a copy machine. I'm copying the USA!"),
("k2","M",.30,"One. Two. Three. Four. Five! You need five of them to beat one India."),
("ST","copymore"),
("k3","M",.30,"Germany? Eighteen of them. Canada? Thirty-six. Australia? Fifty-four. The Netherlands? Eighty-one."),
("ST","copyice"),
("k4","M",.30,"And Iceland? You need more than three thousand seven hundred Icelands!"),
("k5","B",.25,"Copy me!"),
("k6","G",.15,"No!"),("WAIT",.5),
# ------------------------------------------------------------------ round 4: China
("scene","china"),("ST","old"),
("c1","G",.60,"Round four! I need somebody big. I need... China!"),
("c2","M",.30,"That's the old champion. For a very long time, China had the most people in the world. But in twenty twenty-three, India took the belt."),
("ST","quizk"),
("c3","M",.25,"Today, China is fifty-seven million people short. So it needs a partner. Who's just big enough? A: Kenya. B: South Korea. Or C: Colombia?"),
("ASK",3.4),
("ST","kenya"),
("c4","M",.25,"South Korea? Not enough. Colombia? Still not enough. And Kenya?"),
("c5","M",.75,"Yes! By two hundred fifty thousand people. That's closer than any boxing match."),
("c6","G",.20,"Kenya beats India!"),
("c7","M",.15,"With a little help."),("WAIT",.5),
# ------------------------------------------------------------------ the whole world
("scene","world"),("ST","all"),
("d1","M",.60,"And now, the final round. Everybody gets on the scale. Eight point two billion people."),
("d2","M",.20,"Can you split the whole world into two teams that weigh exactly the same?"),
("ST","seven"),
("d3","G",.20,"Easy! The seven biggest ones on this side, and everybody else over there."),
("d4","M",.45,"Seven against one hundred eighty-eight. And the seven are still too heavy!"),
("ST","swap"),
("d5","G",.25,"Okay, then Brazil goes over there. Too light! Ethiopia, come here! Too heavy! Out! Vietnam! Argh! Still six million too many! This is impossible!"),
("ST","ways"),
("d6","M",.25,"It's not impossible. It's just a lot of work. Every country can go left or right. So two countries have four ways. Three countries have eight. And all one hundred ninety-five? This many."),
("d7","M",.55,"That's more than all the atoms on Earth."),
("d8","B",.20,"I would eat them all."),
("ST","search"),
("d9","M",.25,"So I let my computer search. Two hundred trillion tries later, it found this."),
("ST","tie"),
("d10","M",.45,"Ninety-seven countries on the left. Ninety-seven on the right. Vatican City is the referee."),
("d11","M",.25,"And I kept the old rivals apart. Brazil and Argentina. Australia and New Zealand. Spain and Portugal."),
("d12","M",.30,"Both sides have the same amount of land, to the last square kilometer. And the same number of people, to the last..."),
("d13","G",.15,"Wait! Orange has one more!"),
("d14","M",.25,"That's right. The number is odd. So one person is always left over."),
("d15","G",.20,"Who?"),
("ST","you"),
("d16","M",.55,"You."),
("d17","M",.60,"You're the only person in the world who isn't on the scale yet. So you decide who wins. Orange, or blue?"),("WAIT",1.2),
# ------------------------------------------------------------------ the teams
("scene","end"),("ST","teams"),
("e1","M",.35,"These are the two teams. Pause, and find your country. Then write your team in the comments!"),("WAIT",4.2),
("ST","last"),
("e2","B",.35,"I take both."),
("e3","G",1.05,"Bob! Not again!"),
("e4","M",.20,"Subscribe. We need a new scale."),("WAIT",1.8)]
LINE={e[0]:e for e in SEQ if len(e)==4}
def lines(v=None): return [e for e in SEQ if len(e)==4 and (v is None or e[1]==v)]
def rec(k,ext="mp3"):
    f=f"{D}/audio/{k}"; return f"{f}.{ext}" if os.path.exists(f+".json") and os.path.exists(f+".mp3") else f"{WD}/x12/fake/{k}.{ext}"
def load(k): return json.load(open(rec(k,"json")))
def clockof(k): j=load(k); return "".join(j["characters"]),j["character_start_times_seconds"],j["character_end_times_seconds"]
def build(dur):
    """AT start of every line, SHOTS scenes, ST pictures (name, scene, from, to), ASK countdowns"""
    t=0.; AT={}; SC=[]; ST=[]; ASK=[]; pend=[]
    def flush(a):
        for n in pend: ST.append([n,SC[-1][0],round(a,3)])
        pend.clear()
    for e in SEQ:
        if e[0]=="scene": t=math.ceil((t+.10)/BAR-1e-6)*BAR if e[1]!="open" else 0.; t=round(t*60)/60; SC.append((e[1],t))
        elif e[0]=="ST": pend.append(e[1])
        elif e[0]=="WAIT": flush(SC[-1][1] if t==SC[-1][1] else t); t+=e[1]
        elif e[0]=="ASK": ASK.append((SC[-1][0],round(t+.10,3),round(t+.10+e[1],3))); t+=e[1]+.20
        else: k,_,gap,_=e; a=t+gap; flush(SC[-1][1] if t==SC[-1][1] else max(t,a-.16)); AT[k]=round(a,3); t=a+dur[k]
    t=round(t*30)/30; E=[a for _,a in SC[1:]]+[t]; S2=[x[2] for x in ST[1:]]+[t]
    return dict(AT=AT,DUR=dur,SHOTS=[(n,a,b) for (n,a),b in zip(SC,E)],ST=[(*x,b) for x,b in zip(ST,S2)],ASK=ASK,END=t)
if __name__=="__main__":
    m=sys.argv[1]
    if m=="script":
        for v in "MGB": o=f"{sys.argv[2]}/{v}"; os.makedirs(o,exist_ok=True); json.dump([[e[0],e[3]] for e in lines(v)],open(o+"/script.json","w"),indent=0,ensure_ascii=False); subprocess.check_call(["cp",D+"/say.json",o+"/say.json"])
        json.dump([[e[0],e[3]] for e in lines()],open(D+"/script.json","w"),indent=0,ensure_ascii=False); print({v:len(lines(v)) for v in "MGB"},sum(len(e[3].split()) for e in lines()),"words")
    elif m=="times":
        dur={e[0]:round(float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",rec(e[0])])),3) for e in lines()}; print("stand-ins:",sum("/fake/" in rec(e[0]) for e in lines())); T=build(dur); json.dump(T,open(D+"/times.json","w")); print("total",round(T["END"],1)); print(" ".join(f"{n}@{a:.1f}+{b-a:.1f}" for n,a,b in T["SHOTS"])); print(" ".join(f"{s}:{n}@{a:.1f}" for n,s,a,_ in T["ST"]))
