"""x17, the words and the clock. Three voices: M = Math (af_heart), G = Gut (am_fenrir), B = Bob, the black hole, tonight with a cookie tray (am_onyx, lowered).
SEQ: ("scene",name) | ("ST",picture from here on) | (key, voice, pause before, text) | ("ASK",seconds to think) | ("WAIT",s) | ("EAT",rule,s): the states of this rule fly into the mouth
python3 words.py script OUTDIR | times"""
import json,os,sys,math,subprocess; D=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); BAR=2.0
SEQ=[
("scene","open"),("ST","hook"),("WAIT",.40),
("o1","G",.0,"Bob is eating America!"),
("o2","B",.15,"Yummy! The United Plates of America!"),
("o3","M",.15,"States, Bob! And put Florida back. First, we need rules."),
("o4","B",.25,"Fine. Rules."),("WAIT",.55),
("ST","rule"),
("o5","M",.15,"Fifty states. Nine rules. If a rule fits your state, it gets eaten. And only one state survives."),
("ST","wall"),
("o6","G",.20,"Quick! Pick your state, and say it out loud! I say: Texas!"),("WAIT",2.2),
# ------------------------------------------------------------------ 1
("scene","one"),("ST","r1"),
("a1","B",.45,"Rule one! If your state has no neighbors, I eat it!"),
("ST","alone"),
("a2","M",.25,"Alaska and Hawaii. No other state touches them."),
("a3","G",.20,"But Alaska is the biggest one of all!"),
("ST","bigak"),
("a3b","M",.25,"Yes! Bigger than Texas, California and Montana together."),
("a4","B",.15,"Good! I'm hungry!"),("EAT","alone",2.7),
("ST","maine"),
("a5","M",.20,"Maine has only one neighbor: New Hampshire. But one is enough."),("WAIT",.5),
# ------------------------------------------------------------------ 2
("scene","two"),("ST","r2"),
("b1","B",.45,"Rule number two! If you have more cows than people!"),
("ST","cows"),
("b2","G",.25,"Texas! Twelve million cows!"),
("b3","M",.20,"But almost thirty-two million people. Texas is safe."),
("ST","dakota"),
("b4","M",.30,"In South Dakota, there are almost four cows for every person."),
("b5","B",.20,"Nine states. Moove over!"),("ST","eat2"),("EAT","cows",2.4),
("b6","G",.15,"Now America has a big hole!"),
("b7","B",.15,"Like a donut!"),("WAIT",.5),
# ------------------------------------------------------------------ 3
("scene","three"),("ST","r3"),
("c1","B",.45,"Rule three! If one lake is bigger than your whole state!"),
("ST","lake"),
("c2","M",.25,"This is Lake Superior. Let's put it on top of the small states."),
("c3","M",.55,"Rhode Island fits in twenty times!"),
("c4","G",.25,"Even West Virginia is smaller than one lake?"),
("c5","M",.15,"Yes! But South Carolina is safe, by just one percent."),("ST","eat3"),("EAT","lake",2.4),("WAIT",.4),
# ------------------------------------------------------------------ four colors
("scene","colors"),("ST","quiz1"),
("d1","M",.40,"Quiz time! On this map, two neighbors never have the same color. How many colors do you need for that? A: four. B: seven. Or C: twelve?"),
("ASK",3.0),
("ST","four"),
("d2","M",.10,"A! Just four. And that works for every flat map you can draw. It took one hundred twenty-four years to prove it."),
("d3","B",.25,"To me, they all look delicious."),("WAIT",.5),
# ------------------------------------------------------------------ 4
("scene","four"),("ST","r4"),
("e1","B",.45,"Rule four! If my chocolate touches you!"),
("ST","river"),
("e2","M",.30,"Bob pours it into the Mississippi River. At the top, in Minnesota, it's so small that you can walk across. Then it flows all the way down to the sea."),
("e3","M",.25,"Ten states get chocolate on them. One of them, Iowa, is already gone."),
("e3b","B",.15,"Yum! Mississippi mud pie!"),("ST","eat4"),("EAT","river",2.4),
("e4","M",.20,"Missouri and Tennessee had eight neighbors each. More than anyone else."),
("e5","G",.15,"Well, that didn't help."),("WAIT",.5),
# ------------------------------------------------------------------ 5
("scene","five"),("ST","r5"),
("f1","B",.45,"Rule five! If one building is taller than all your mountains!"),
("ST","tower"),
("f2","M",.25,"The Burj Khalifa in Dubai: two thousand seven hundred seventeen feet."),
("f3","G",.20,"Easy! No building is taller than a mountain!"),
("f4","M",.25,"Florida's highest hill: three hundred forty-five feet."),
("f5","G",.20,"Oh."),
("f6","M",.20,"Sixteen states are lower than this one building. Five of them are still here."),("ST","eat5"),("EAT","tower",2.0),
("f7","B",.15,"And this time, I'm keeping Florida."),("WAIT",.4),
# ------------------------------------------------------------------ 6
("scene","six"),("ST","r6"),
("g1","B",.45,"Rule six! If you were one of the first thirteen!"),
("ST","old"),
("g2","M",.25,"In seventeen seventy-six, these thirteen started the United States. Seven of them are already eaten."),
("g3","G",.20,"Not New York! Not the Big Apple!"),
("g4","B",.15,"Yum! Apple pie!"),("ST","eat6"),("EAT","first13",2.2),
# ------------------------------------------------------------------ ten left
("scene","ten"),("ST","ten"),
("h1","M",.40,"Only ten states are left. Which one will survive? Choose now!"),
("ASK",3.0),
("h2","G",.10,"Still Texas! Everything is bigger in Texas!"),("WAIT",.3),
# ------------------------------------------------------------------ the missing letter
("scene","letter"),("ST","quiz2"),
("p1","M",.40,"Quick quiz! One letter of the alphabet is in no state's name. Which one? A: J. B: Q. Or C: Z?"),
("ASK",3.2),
("ST","noq"),
("p2","M",.10,"B! There is no state with a Q."),
("p3","G",.25,"What about Quebec?"),
("p4","M",.15,"That's in Canada!"),
("p5","B",.20,"Can I eat that, too?"),("WAIT",.5),
# ------------------------------------------------------------------ 7
("scene","seven"),("ST","r7"),
("i1","M",.40,"Rule seven. Bob, open wide and say: ah!"),
("i2","B",.20,"Aah!"),
("ST","aah"),
("i3","M",.25,"If your state's name ends with an A, it falls in."),
("i4","B",.30,"Arizona, aah! Nevada, aah! California, aah!"),("EAT","aaah",1.0),
("i5","M",.20,"Twenty-one states end with an A. That's a lot of ah."),("WAIT",.4),
# ------------------------------------------------------------------ 8
("scene","eight"),("ST","r8"),
("j1","B",.45,"Rule eight! Road trip!"),
("ST","road"),
("j2","M",.25,"Route sixty-six just turned one hundred. It goes from Chicago to Los Angeles, through eight states."),
("j3","M",.20,"Two of them are still here. New Mexico, and ..."),
("j4","G",.10,"No! Not Texas!"),("ST","eat8"),("EAT","r66",3.4),
("j5","B",.15,"Ooh. Everything is bigger in Texas."),("WAIT",.7),
# ------------------------------------------------------------------ 9
("scene","nine"),("ST","r9"),
("k1","B",.45,"Rule nine! Cookies need milk!"),
("ST","milk"),
("k2","M",.25,"If your state touches the ocean, it gets dunked."),("ST","eat9"),("EAT","ocean",3.5),
("k3","G",.15,"Only two are left!"),("WAIT",.3),
# ------------------------------------------------------------------ the last two
("scene","last"),("ST","duel"),
("l1","M",.40,"Colorado against Utah. They meet here, at the only place where four states touch in one point."),
("ST","norule"),
("l1b","M",.35,"But there are no more rules! So who gets eaten? Look closely!"),
("ASK",3.0),
("ST","bite"),
("l2","B",.15,"Wait. Who took a bite out of Utah?"),
("l3","M",.20,"That was Wyoming. It got this corner in eighteen sixty-eight."),
("l4","B",.25,"Yuck! I don't eat leftovers!"),("ST","eat10"),("EAT","final",2.4),
("ST","win"),
("l5","M",.15,"Utah wins!"),("WAIT",1.1),
("l6","G",.10,"It survived because somebody bit it first!"),("WAIT",.5),
# ------------------------------------------------------------------ all orders
("scene","again"),("ST","again"),
("q1","G",.40,"I want a rematch! If we change the order of the rules, Texas wins!"),
("q2","M",.25,"There are three hundred sixty-two thousand, eight hundred eighty different orders. Let's try them all!"),("ST","orders"),("WAIT",2.6),
("q3","M",.10,"Colorado and Utah. Every single time!"),
("q4","G",.20,"What? Why?"),
("ST","why"),
("q5","M",.20,"Because no rule ever touches them. The order only changes when you get eaten."),("WAIT",.5),
# ------------------------------------------------------------------ the end
("scene","end"),("ST","unlucky"),
("m1","M",.40,"And who was the unluckiest? These six states were hit by four rules each."),("WAIT",.6),
("ST","table"),
("m2","M",.25,"Here's when every state was eaten. Find yours!"),("WAIT",5.0),
("ST","bye"),
("n1","M",.35,"How long did your state survive? Tell us in the comments!"),
("n2","B",.25,"I'm still hungry. What should I eat next?"),("WAIT",1.4)]
LINE={e[0]:e for e in SEQ if len(e)==4}
def lines_(): return [(e[0],e[3]) for e in SEQ if len(e)==4]
def lines(v=None): return [e for e in SEQ if len(e)==4 and (v is None or e[1]==v)]
def rec(k,ext="mp3"):
    f=f"{D}/audio/{k}"; return f"{f}.{ext}" if os.path.exists(f+".json") and os.path.exists(f+".mp3") else f"{WD}/x17/fake/{k}.{ext}"
def load(k): return json.load(open(rec(k,"json")))
def clockof(k): j=load(k); return "".join(j["characters"]),j["character_start_times_seconds"],j["character_end_times_seconds"]
def build(dur):
    """AT start of every line, SHOTS scenes, ST pictures (name, scene, from, to), ASK countdowns, EAT rule: (from, to)"""
    t=0.; AT={}; SC=[]; ST=[]; ASK=[]; EA={}; pend=[]
    def flush(a):
        for n in pend: ST.append([n,SC[-1][0],round(a,3)])
        pend.clear()
    for e in SEQ:
        if e[0]=="scene": t=math.ceil((t+.10)/BAR-1e-6)*BAR if e[1]!="open" else 0.; t=round(t*60)/60; SC.append((e[1],t))
        elif e[0]=="ST": pend.append(e[1])
        elif e[0]=="WAIT": flush(SC[-1][1] if t==SC[-1][1] else t); t+=e[1]
        elif e[0]=="EAT": flush(t+.05); EA[e[1]]=(round(t+.10,3),round(t+.10+e[2],3)); t+=e[2]+.20
        elif e[0]=="ASK": ASK.append((SC[-1][0],round(t+.10,3),round(t+.10+e[1],3))); t+=e[1]+.20
        else: k,_,gap,_=e; a=t+gap; flush(SC[-1][1] if t==SC[-1][1] else max(t,a-.16)); AT[k]=round(a,3); t=a+dur[k]
    t=round(t*30)/30; E=[a for _,a in SC[1:]]+[t]; S2=[x[2] for x in ST[1:]]+[t]
    return dict(AT=AT,DUR=dur,SHOTS=[(n,a,b) for (n,a),b in zip(SC,E)],ST=[(*x,b) for x,b in zip(ST,S2)],ASK=ASK,EAT=EA,END=t)
if __name__=="__main__":
    m=sys.argv[1]
    if m=="script":
        for v in "MGB": o=f"{sys.argv[2]}/{v}"; os.makedirs(o,exist_ok=True); json.dump([[e[0],e[3]] for e in lines(v)],open(o+"/script.json","w"),indent=0,ensure_ascii=False); subprocess.check_call(["cp",D+"/say.json",o+"/say.json"])
        json.dump([[e[0],e[3]] for e in lines()],open(D+"/script.json","w"),indent=0,ensure_ascii=False); print({v:len(lines(v)) for v in "MGB"},sum(len(e[3].split()) for e in lines()),"words")
    elif m=="times":
        dur={e[0]:round(float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",rec(e[0])])),3) for e in lines()}; print("stand-ins:",sum("/fake/" in rec(e[0]) for e in lines())); T=build(dur); json.dump(T,open(D+"/times.json","w")); print("total",round(T["END"],1)); print(" ".join(f"{n}@{a:.1f}+{b-a:.1f}" for n,a,b in T["SHOTS"])); print(" ".join(f"{s}:{n}@{a:.1f}" for n,s,a,_ in T["ST"])); print("eaten:"," ".join(f"{r}@{a:.1f}-{b:.1f}" for r,(a,b) in T["EAT"].items()))
