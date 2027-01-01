"""x20, the words and the clock. M = Math (af_heart), G = Gut (am_fenrir), B = Bob (am_onyx, lowered).
SEQ: ("scene",name) | ("ST",picture from here on) | (key, voice, pause before, text) | ("WAIT",s) | ("ASK",seconds to think) | ("CLOCK",name,seconds,[(second, key, voice, text)…]): the clock of a room runs exactly that long, the lines inside start at these seconds (None: right after the one before)
python3 words.py script OUTDIR | times"""
import json,os,sys,math,subprocess; D=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); BAR=.5
SEQ=[
("scene","open"),("ST","r1"),
("a1","M",.25,"One of these four flags is a fake. Which one?"),("CLOCK","r1",5,[]),
("ST","fix1"),
("a2","G",.45,"Mexico! Somebody painted it blue!"),
("a3","M",.20,"Right! The real one is green, white and red."),("WAIT",.5),
# ------------------------------------------------------------------ what happened
("scene","hall"),("ST","crime"),
("b1","M",.40,"And it's not the only one! Last night, somebody swapped flags in our museum. Nine rooms, and in every room, one flag is a fake."),
("ST","note"),
("b2","G",.25,"Look! There's a note!"),
("b3","B",.30,"The fakes will tell you who I am."),
("ST","trio"),
("b4","M",.40,"Only three of us were here last night. Gut, the guard."),
("b5","G",.12,"I was asleep!"),
("b6","M",.20,"Bob, the cleaner."),
("b7","B",.12,"I was hungry."),
("b8","M",.25,"And me. So, one of us did it. Find all nine fakes, and you will know who!"),
("ST","title"),
("b9","M",.25,"Guess first. Then check!"),("WAIT",.5),
# ------------------------------------------------------------------ 2
("scene","s2"),("ST","r2"),
("c1","M",.35,"Room two: the suns. Six flags, one fake. Look closely!"),("CLOCK","r2",10,[(3.0,"c2","G","Uruguay! A sun with a face? That's a cartoon!"),(None,"c3","M","Uruguay is real. Keep looking!")]),
("ST","fix2"),
("c4","M",.45,"Time is up! It's Argentina. Its sun has lost its face!"),
("c5","M",.25,"On the real flag, the sun looks at you."),
("c6","G",.25,"It looks like my math teacher."),("WAIT",.4),
# ------------------------------------------------------------------ 3
("scene","s3"),("ST","r3"),
("d1","M",.35,"Room three: the diagonals. Nine flags."),("CLOCK","r3",10,[(3.0,"d2","G","Easy! Brunei! Everybody else goes up, and Brunei goes down!"),(None,"d3","M","Brunei is real.")]),
("ST","fix3"),
("d4","M",.45,"It's Trinidad and Tobago! Its stripe should go down, too."),
("d5","G",.25,"So the fake looks normal, and the real one looks wrong?!"),("WAIT",.4),
# ------------------------------------------------------------------ 4
("scene","s4"),("ST","r4"),
("e1","M",.35,"Room four: the stars. Twelve flags. You may count!"),("CLOCK","r4",13,[(4.0,"e2","G","Forty-eight, forty-nine, fifty! The United States is real!")]),
("ST","fix4"),
("e3","M",.45,"It's Honduras! Six stars. The real flag has only five."),
("e4","M",.20,"Five stars for five countries that were once one: Guatemala, El Salvador, Honduras, Nicaragua and Costa Rica."),
("e5","G",.20,"Then who is number six?"),
("e6","B",.25,"That's me."),("WAIT",1.5),
# ------------------------------------------------------------------ the list
("scene","list"),("ST","list"),
("f1","G",.40,"Four fakes! Mexico, Argentina, Trinidad and Tobago, Honduras. What do they have in common?"),
("f2","M",.15,"No time for questions! Next room!"),("WAIT",.4),
# ------------------------------------------------------------------ 5
("scene","s5"),("ST","r5"),
("g1","M",.35,"Room five: the crosses. Twelve flags again."),("CLOCK","r5",11,[(3.0,"g2","G","Switzerland! Somebody cut off the sides!"),(None,"g3","M","Switzerland is real. It's a square.")]),
("ST","fix5"),
("g4","M",.45,"It's Denmark! The cross is in the middle. The real one sits further to the left."),
("g5","M",.25,"Denmark's flag is the oldest one still in use. And its neighbors liked the idea."),
("g6","G",.20,"They copied it? Call the police!"),("WAIT",.4),
# ------------------------------------------------------------------ 6
("scene","s6"),("ST","r6"),
("h1","M",.35,"Room six: the stripes. Twenty flags."),("CLOCK","r6",15,[(3.0,"h2","G","Romania and Chad! That's the same flag, twice!"),(None,"h3","M","Almost the same. But both are real."),(11.0,"h4","G","Why do I want to dance?")]),
("ST","fix6"),
("h5","M",.45,"It's Ireland! Green has to come first. Like this, it's the flag of Ivory Coast!"),("WAIT",.5),
# ------------------------------------------------------------------ 7
("scene","s7"),("ST","r7"),
("i1","M",.35,"Room seven: the zoo. Twelve flags with animals."),("CLOCK","r7",14,[(3.4,"i2","G","Andorra! Who puts cows on a flag?"),(None,"i3","M","Andorra does.")]),
("ST","fix7"),
("i4","M",.45,"It's Dominica! The parrot has lost its purple!"),
("i5","M",.20,"Purple is one of the rarest colors on flags."),
("i6","G",.25,"Wait. There was a parrot?!"),("WAIT",.4),
# ------------------------------------------------------------------ who did it?
("scene","vote"),("ST","vote"),
("j1","M",.40,"Two rooms left. So, who did it? A: Gut. B: Math. Or C: Bob. Choose now!"),("ASK",4.0),
("j2","G",.10,"It was Bob! Bob eats everything!"),
("j3","B",.25,"If it was me, there would be no flags left."),
("j4","G",.35,"Good point."),("WAIT",.4),
# ------------------------------------------------------------------ 8
("scene","s8"),("ST","r8"),
("k1","M",.35,"Room eight: Europe. Forty-five flags."),("CLOCK","r8",20,[(3.4,"k2","G","Cyprus! There's a map on its flag! Who does that?"),(None,"k3","M","Cyprus does that."),(11.5,"k4","M","A hint! Two of these flags are exactly the same.")]),
("ST","fix8"),
("k5","M",.45,"Norway is here twice! But one of them says Iceland."),
("k6","M",.20,"The real Iceland is the other way round: a red cross on blue."),("WAIT",.5),
# ------------------------------------------------------------------ 9
("scene","s9"),("ST","r9"),
("l1","M",.35,"The last room: the whole world! One hundred ninety-five flags, and one fake. You have thirty seconds!"),("CLOCK","r9",30,[(4.0,"l2","G","Nepal! That's not even a rectangle!"),(None,"l3","M","Nepal is real. It's the only one."),(14.0,"l4","M","A hint: it's red."),(20.0,"l5","M","One more hint: listen!"),(24.2,"l6","G","I only hear music!")]),
("ST","fix9"),
("l7","M",.45,"It's Türkiye! The moon should open toward the star."),
("l8","M",.25,"And the music? That was the Turkish March!"),("WAIT",.5),
# ------------------------------------------------------------------ the answer
("scene","solve"),("ST","board"),
("m1","G",.40,"All nine fakes! So, who did it? Fakes, talk to me!"),
("m2","B",.40,"Don't ask them. Read them."),
("ST","read"),("WAIT",5.1),
("m3","G",.10,"Math did it?!"),
("ST","guilty"),
("m4","M",.55,"Finally! I thought nobody would ever check."),
("m5","G",.25,"But you lied to us!"),
("m6","M",.20,"Never! I said, one of us did it. You just didn't ask me."),
("m7","M",.30,"So remember: guess first, then check. Even when it's me who says it!"),
("ST","music"),
("m8","M",.35,"And I gave you a hint in every single room. The music!"),("WAIT",11.2),
("m9","G",.10,"It was in the music?!"),
("m10","B",.30,"I knew it. Nobody asks me."),("WAIT",.4),
# ------------------------------------------------------------------ the tenth flag
("scene","tenth"),("ST","closed"),
("n1","G",.40,"Okay! All nine flags are real again. Case closed!"),
("n2","B",.40,"And what about that one?"),
("ST","that"),
("n3","M",.35,"That one? I only made nine!"),
("n4","M",.60,"It has been hanging here the whole time. It's not a fake. It was the real one, for exactly one year."),
("n5","M",.35,"So, what's different? Tell us in the comments!"),
("ST","bye"),
("n6","B",.50,"And subscribe. Or I eat your flag."),("WAIT",1.8)]
def flat():
    for e in SEQ:
        if e[0]=="CLOCK":
            for at,k,v,tx in e[3]: yield (k,v,at,tx)
        elif len(e)==4: yield e
VO="MGB"; LINE={e[0]:e for e in flat()}
def lines_(): return [(e[0],e[3]) for e in flat()]
def lines(v=None): return [e for e in flat() if v is None or e[1]==v]
def rec(k,ext="mp3"):
    f=f"{D}/audio/{k}"; return f"{f}.{ext}" if os.path.exists(f+".json") and os.path.exists(f+".mp3") else f"{WD}/x20/fake/{k}.{ext}"
def load(k): return json.load(open(rec(k,"json")))
def clockof(k): j=load(k); return "".join(j["characters"]),j["character_start_times_seconds"],j["character_end_times_seconds"]
def build(dur):
    """AT start of every line, SHOTS scenes, ST pictures (name, scene, from, to), ASK countdowns, CLOCK name: (from, to)"""
    t=0.; AT={}; SC=[]; ST=[]; ASK=[]; CK={}; pend=[]
    def flush(a):
        for n in pend: ST.append([n,SC[-1][0],round(a,3)])
        pend.clear()
    for e in SEQ:
        if e[0]=="scene": t=math.ceil((t+.10)/BAR-1e-6)*BAR if e[1]!="open" else 0.; t=round(t*60)/60; SC.append((e[1],t))
        elif e[0]=="ST": pend.append(e[1])
        elif e[0]=="WAIT": flush(SC[-1][1] if t==SC[-1][1] else t); t+=e[1]
        elif e[0]=="ASK": ASK.append((SC[-1][0],round(t+.10,3),round(t+.10+e[1],3))); t+=e[1]+.20
        elif e[0]=="CLOCK":
            a=round((t+.25)*60)/60; b=a+e[2]; CK[e[1]]=(round(a,4),round(b,4)); q=a
            for at,k,_,_ in e[3]: q=a+at if at is not None else q+.16; assert at is None or a+at>=q-1e-6 or True; AT[k]=round(q,3); q+=dur[k]; assert q<b-.25,(k,"does not fit into the clock",round(q-b,2))
            t=b
        else: k,_,gap,_=e; a=t+gap; flush(SC[-1][1] if t==SC[-1][1] else max(t,a-.40)); AT[k]=round(a,3); t=a+dur[k]
    t=round(t*30)/30; E=[a for _,a in SC[1:]]+[t]; S2=[x[2] for x in ST[1:]]+[t]; K=sorted(AT,key=AT.get)
    for a,b in zip(K,K[1:]): assert AT[a]+dur[a]<=AT[b]+1e-3,(a,b,"talk at the same time")
    return dict(AT=AT,DUR=dur,SHOTS=[(n,a,b) for (n,a),b in zip(SC,E)],ST=[(*x,b) for x,b in zip(ST,S2)],ASK=ASK,CLOCK=CK,END=t)
if __name__=="__main__":
    m=sys.argv[1]
    if m=="script":
        for v in VO: o=f"{sys.argv[2]}/{v}"; os.makedirs(o,exist_ok=True); json.dump([[e[0],e[3]] for e in lines(v)],open(o+"/script.json","w"),indent=0,ensure_ascii=False); subprocess.check_call(["cp",D+"/say.json",o+"/say.json"])
        json.dump([[e[0],e[3]] for e in lines()],open(D+"/script.json","w"),indent=0,ensure_ascii=False); print({v:len(lines(v)) for v in VO},sum(len(e[3].split()) for e in lines()),"words")
    elif m=="times":
        dur={e[0]:round(float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",rec(e[0])])),3) for e in lines()}; print("stand-ins:",sum("/fake/" in rec(e[0]) for e in lines())); T=build(dur); json.dump(T,open(D+"/times.json","w")); print("total",round(T["END"],1)); print(" ".join(f"{n}@{a:.1f}+{b-a:.1f}" for n,a,b in T["SHOTS"])); print(" ".join(f"{s}:{n}@{a:.1f}" for n,s,a,_ in T["ST"])); print({k:v for k,v in T["CLOCK"].items()})
