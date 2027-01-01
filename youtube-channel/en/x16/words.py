"""x16, the words and the clock. Three voices: M = Math (af_heart), G = Gut (am_fenrir), B = Bob, the black hole, today the game show host (am_onyx, lowered).
SEQ: ("scene",name) | ("ST",picture from here on) | (key, voice, pause before, text) | ("ASK",seconds to think) | ("WAIT",s) | ("FLIP",round,seconds in the air): the crowd splits, the coin flies and lands on a beat; afterwards the wrong half is eaten
COIN: how the coin really fell (random.Random(8178153745), drawn once). python3 words.py script OUTDIR | times"""
import json,os,sys,math,subprocess,random; D=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); BAR=2.0; BT=.5
_r=random.Random(8178153745); COIN=" "+"".join("HT"[_r.getrandbits(1)] for _ in range(40)); assert COIN[1:38]=="THTTTHTHTTTHHTTHHTTHHHTHHHHTTTHHTHHHT"
SPLIT,BITE0,BITE1=.40,.62,1.72       # the crowd splits before the coin goes up; the wrong half is eaten from … to … after the coin has landed
SEQ=[
("scene","open"),("ST","hook"),("WAIT",.25),
("o1","B",0.,"Heads or tails?"),
("o2","M",.10,"Quick! Say it out loud!"),
("FLIP",1,1.75),("f1","B",.06,"Tails!"),
("o3","M",.35,"Did you say heads? Then this black hole just ate you."),
("o4","G",.15,"And four billion other people!"),
("ST","rule"),
("o5","M",.30,"Here's the game. Everybody on Earth guesses a coin. If you're wrong, you get eaten. And we go on until only one person is left."),
("ST","quiz1"),
("o6","M",.30,"How many rounds will that take? A: thirty-three. B: one thousand. Or C: one million?"),
("ASK",2.8),
("o7","G",.10,"Eight billion people? One million rounds!"),
("ST","wall"),
("o8","M",.30,"We'll see! And if you're already out, cheer for your country. Which of these flags will be the last one?"),("WAIT",2.6),
# ------------------------------------------------------------------ act 1: one flag = one million people
("scene","one"),("ST","r2"),
("a1","B",.35,"Round two!"),
("FLIP",2,2.2),("f2","B",.06,"Heads!"),
("a2","M",.45,"Two billion people are left. That's like going back to the year 1928."),
("ST","r3"),
("a3","B",.25,"Round three!"),
("FLIP",3,2.0),("f3","B",.06,"Tails!"),
("a4","M",.45,"One billion. Like in the time of Napoleon."),
("ST","r4"),("FLIP",4,1.75),("f4","B",.06,"Tails again!"),
("ST","r5"),("FLIP",5,1.75),("f5","B",.06,"And again, tails!"),
("a5","G",.40,"Three tails in a row! So now it has to be heads!"),
("ST","r6"),("FLIP",6,1.75),("f6","B",.06,"Heads!"),
("a6","G",.30,"See? I knew it!"),
("a7","M",.20,"That was luck. A coin can't remember what it did before."),
("ST","r7"),("FLIP",7,1.75),("f7","B",.06,"Tails!"),
("ST","r8"),("FLIP",8,1.75),("f8","B",.06,"Heads! Yum!"),
("ST","r9"),("FLIP",9,1.75),("f9","B",.06,"Tails!"),
("ST","r10"),
("a8","B",.20,"Round ten!"),
("FLIP",10,2.0),("f10","B",.06,"Tails again!"),
("a9","M",.55,"And there goes the first country. Goodbye, Vatican City!"),
("ST","ten"),
("a10","M",.40,"Are you still in? Then you're one in a thousand!"),
("a11","G",.30,"Only eight flags left! Three more rounds, and we're done!"),
("a12","M",.20,"No. Each of these flags is still one million people."),
("a13","G",.75,"Oh."),("WAIT",.9),
# ------------------------------------------------------------------ act 2: one flag = one thousand people
("scene","two"),("ST","r11"),
("b1","M",.35,"So now, every flag is one thousand people."),
("FLIP",11,1.75),("f11","B",.06,"Tails!"),
("ST","r12"),("FLIP",12,1.75),("f12","B",.06,"Heads!"),
("ST","r13"),("FLIP",13,1.75),("f13","B",.06,"Heads again!"),
("b2","M",.45,"Less than one million people are left on Earth. And Tuvalu is out."),
("ST","r14"),("FLIP",14,1.75),("f14","B",.06,"Tails!"),
("ST","r15"),("FLIP",15,1.75),("f15","B",.06,"Tails again!"),
("b3","M",.45,"Monaco, San Marino, Andorra, Saint Kitts and Nevis: all out."),
("ST","r16"),
("b4","G",.30,"Wait! Two heads, two tails. I see a pattern! So next comes heads!"),
("FLIP",16,1.75),("f16","B",.06,"Heads!"),
("ST","r17"),
("b5","G",.30,"Yes! And heads again!"),
("FLIP",17,1.75),("f17","B",.06,"Heads again!"),
("b6","M",.45,"Now everybody left on Earth fits into one stadium."),
("ST","r18"),
("b7","G",.25,"And now tails, two times!"),
("FLIP",18,1.75),("f18","B",.06,"Tails!"),
("ST","r19"),("FLIP",19,1.75),("f19","B",.06,"Tails again!"),
("b8","M",.45,"Goodbye, Iceland. Goodbye, Luxembourg."),
("ST","r20"),
("b9","G",.25,"I cracked the code! Two times heads!"),
("FLIP",20,1.75),("f20","B",.06,"Heads!"),("WAIT",1.2),
("ST","wall2"),
("b10","M",.30,"After twenty rounds, seven thousand eight hundred twenty-five people are left. This is how many your country still has."),("WAIT",4.2),
# ------------------------------------------------------------------ act 3: one flag = one person
("scene","three"),("ST","r21"),
("c1","M",.35,"And from now on, every flag is one person."),
("FLIP",21,1.75),("f21","B",.06,"Heads again!"),
("c2","G",.40,"Six in a row! I'm a genius! And now everybody, say tails!"),
("c3","M",.15,"Don't listen to him!"),
("ST","r22"),("FLIP",22,2.75),("f22","B",.06,"Heads!"),
("c4","G",.35,"What?"),("WAIT",1.0),
("c5","B",.20,"Mmm! Orange!"),
("c6","M",.35,"There never was a pattern. Flip a coin often enough, and you'll see one everywhere."),
("ST","r23"),("FLIP",23,1.75),("f23","B",.06,"Tails!"),
("c7","M",.45,"Twenty-two countries in one bite! Switzerland, Belgium, the Netherlands: all gone."),
("ST","back"),
("c8","B",.50,"Excuse me."),
("c9","G",.35,"I'm back!"),
("ST","r24"),("FLIP",24,1.75),("f24","B",.06,"Heads!"),
("c10","M",.45,"Everybody left on Earth fits into one jumbo jet. But South Korea and Kenya are not on board."),
("ST","r25"),("FLIP",25,1.75),("f25","B",.06,"Heads again!"),
("c11","M",.45,"Spain is out. South Africa is out. But one person from tiny Bahrain is still in!"),
("c12","G",.20,"Go, Bahrain!"),
("ST","r26"),("FLIP",26,1.75),("f26","B",.06,"And again, heads!"),
("c13","M",.45,"Exactly one hundred people are left. No more Brazil. No more Russia. No more Japan."),
("c14","G",.20,"But Bahrain is still in!"),
("ST","r27"),("FLIP",27,2.25),("f27","B",.06,"Heads! Yum!"),
("c15","G",.40,"No! Not Bahrain!"),
("c16","M",.35,"That person was right twenty-six times in a row. That's one in sixty-seven million!"),
("ST","r28"),("FLIP",28,1.75),("f28","B",.06,"Tails!"),
("c17","M",.45,"Thirty people. One classroom."),
("ST","r29"),("FLIP",29,1.75),("f29","B",.06,"Tails again!"),("WAIT",1.0),
# ------------------------------------------------------------------ the last thirteen
("scene","last"),("ST","nine"),
("d1","M",.40,"Thirteen people from nine countries. Now pick one! Who will be the last person on Earth?"),
("ASK",3.8),
("d2","G",.10,"The USA! They always win!"),
("ST","r30"),("FLIP",30,2.25),("f30","B",.06,"Tails!"),
("d3","M",.50,"No more USA. No more China. Five people are left."),
("ST","r31"),("FLIP",31,2.25),("f31","B",.06,"Heads!"),
("d4","M",.60,"And now there are two: India against Indonesia!"),
("ST","r32"),("FLIP",32,2.75),("f32","B",.06,"Heads!"),
("d5","M",.35,"Both are right!"),
("d6","B",.30,"Hey! Where's my dinner?"),
("ST","r33"),("FLIP",33,3.75),("f33","B",.06,"Tails!"),("WAIT",1.1),
("ST","win"),
("d7","M",.25,"Indonesia wins! The last person on Earth!"),("WAIT",1.6),
("ST","half"),
("d8","M",.25,"It took thirty-three rounds. Because every round cuts the world in half. And if you halve eight billion thirty-three times, only one is left."),
# ------------------------------------------------------------------ a genius?
("scene","genius"),("ST","genius"),
("e1","G",.40,"Thirty-three right guesses in a row! What a genius!"),
("e2","M",.20,"No. Somebody had to be left. If eight billion people guess, one of them always looks like a genius."),
("e3","G",.25,"Oh yeah? Then ask for guess number thirty-four!"),
("FLIP",34,1.75),("f34","B",.06,"Heads."),
("e4","G",.20,"Right!"),
("FLIP",35,1.5),("f35","B",.06,"Heads again."),
("e5","G",.20,"Right again!"),
("FLIP",36,1.5),("f36","B",.06,"Heads!"),
("e6","G",.25,"Please, tell me the lottery numbers!"),
("FLIP",37,2.25),("f37","B",.06,"Tails! Finally!"),
("e7","M",1.5,"It was always fifty-fifty."),("WAIT",.5),
("scene","end"),("ST","quiz2"),
("g1","M",.40,"One more guess. How often did the average person play? A: two times. B: eight times. Or C: thirty-three times?"),
("ASK",2.8),
("ST","two"),
("g2","M",.10,"A! Just two times. Half of the world was out after the very first coin."),
("g3","M",.30,"That still makes sixteen billion guesses. My computer made every single one of them, in less than a second."),
("ST","again"),
("g4","M",.35,"And if we play one hundred more times? China wins sixteen times, India nine times. Even little Singapore wins once! But twenty-seven times nobody wins, because the last ones are all wrong at the same time."),
("ST","table"),
("g5","M",.35,"And here's the round that ended your country."),("WAIT",11.5),
("ST","bye"),
("h1","G",.20,"Which round did you get to? Tell us in the comments!"),
("h2","M",.20,"Half of you should say: round one."),
("h3","B",.45,"Heads or tails?"),("WAIT",1.3)]
LINE={e[0]:e for e in SEQ if len(e)==4}
def lines(v=None): return [e for e in SEQ if len(e)==4 and (v is None or e[1]==v)]
def rec(k,ext="mp3"):
    f=f"{D}/audio/{k}"; return f"{f}.{ext}" if os.path.exists(f+".json") and os.path.exists(f+".mp3") else f"{WD}/x16/fake/{k}.{ext}"
def load(k): return json.load(open(rec(k,"json")))
def clockof(k): j=load(k); return "".join(j["characters"]),j["character_start_times_seconds"],j["character_end_times_seconds"]
def build(dur):
    """AT start of every line, SHOTS scenes, ST pictures (name, scene, from, to), ASK countdowns, FLIP round: (crowd splits, coin goes up, coin lands)"""
    t=0.; AT={}; SC=[]; ST=[]; ASK=[]; FL={}; pend=[]; last=-9.
    def flush(a):
        for n in pend: ST.append([n,SC[-1][0],round(a,3)])
        pend.clear()
    for e in SEQ:
        if e[0]=="scene": t=max(t,last+BITE1+.20); t=math.ceil((t+.10)/BAR-1e-6)*BAR if e[1]!="open" else 0.; t=round(t*60)/60; SC.append((e[1],t))
        elif e[0]=="ST": pend.append(e[1])
        elif e[0]=="WAIT": flush(SC[-1][1] if t==SC[-1][1] else t); t+=e[1]
        elif e[0]=="FLIP":
            r,sp=e[1:]; a=max(t+.10,last+BITE1+.16,0. if r>1 else t); flush(SC[-1][1] if t==SC[-1][1] else a); ld=math.ceil((a+SPLIT+sp)/BT-1e-6)*BT; up=ld-sp
            if r==1: up=AT["o2"]+.05; ld=math.ceil((t+.50)/BT-1e-6)*BT      # the very first coin flies while Math is talking
            FL[r]=(round(up-SPLIT,3),round(up,3),round(ld,3)); last=ld; t=ld
        elif e[0]=="ASK": ASK.append((SC[-1][0],round(t+.10,3),round(t+.10+e[1],3))); t+=e[1]+.20
        else: k,_,gap,_=e; a=t+gap; flush(SC[-1][1] if t==SC[-1][1] else max(t,a-.16)); AT[k]=round(a,3); t=a+dur[k]
    t=round(t*30)/30; E=[a for _,a in SC[1:]]+[t]; S2=[x[2] for x in ST[1:]]+[t]
    return dict(AT=AT,DUR=dur,SHOTS=[(n,a,b) for (n,a),b in zip(SC,E)],ST=[(*x,b) for x,b in zip(ST,S2)],ASK=ASK,FLIP=FL,END=t)
if __name__=="__main__":
    m=sys.argv[1]
    if m=="script":
        for v in "MGB": o=f"{sys.argv[2]}/{v}"; os.makedirs(o,exist_ok=True); json.dump([[e[0],e[3]] for e in lines(v)],open(o+"/script.json","w"),indent=0,ensure_ascii=False); subprocess.check_call(["cp",D+"/say.json",o+"/say.json"])
        json.dump([[e[0],e[3]] for e in lines()],open(D+"/script.json","w"),indent=0,ensure_ascii=False); print({v:len(lines(v)) for v in "MGB"},sum(len(e[3].split()) for e in lines()),"words")
    elif m=="times":
        dur={e[0]:round(float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",rec(e[0])])),3) for e in lines()}; print("stand-ins:",sum("/fake/" in rec(e[0]) for e in lines())); T=build(dur); json.dump(T,open(D+"/times.json","w")); print("total",round(T["END"],1)); print(" ".join(f"{n}@{a:.1f}+{b-a:.1f}" for n,a,b in T["SHOTS"])); print(" ".join(f"{s}:{n}@{a:.1f}" for n,s,a,_ in T["ST"])); print("coins land:"," ".join(f"{r}@{x[2]:.1f}" for r,x in T["FLIP"].items()))
