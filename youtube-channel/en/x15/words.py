"""x15, the words and the clock. Three voices: M = Math (af_heart), G = Gut (am_fenrir), B = Bob, the black hole, today the DJ (am_onyx, lowered).
SEQ: ("scene",name) | ("ST",picture from here on) | (key, voice, pause before, text) | ("ASK",seconds to think) | ("WAIT",s) | ("OUT",limit,s): on the dance floor seen from above the floor opens under all flags that are over the limit
python3 words.py script OUTDIR | times"""
import json,os,sys,math,subprocess; D=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); BAR=2.0
SEQ=[
("scene","open"),("ST","hook"),("WAIT",1.30),
("o1","B",.10,"Stop the music!"),
("o2","G",.15,"Uh-oh! Chad and Romania are wearing the same outfit!"),
("o3","B",.20,"Twins? Out!"),("WAIT",1.0),
("ST","rule"),
("o4","M",.15,"Welcome to Bob's flag party! There's only one rule: if your flag has a twin, it's out."),
("ST","wall"),
("o5","M",.25,"One hundred ninety-five flags are here. But only one is truly unique."),
("o6","G",.20,"Quick! Find your flag!"),("WAIT",2.4),
("scene","nepal"),("ST","cloth"),
("n1","G",.40,"I know who wins! Nepal! It's not even a rectangle!"),
("n2","M",.20,"That would be too easy. So Nepal gets a white tablecloth."),
("n3","G",.50,"Ha! Now it's a rectangle!"),("WAIT",.3),
# ------------------------------------------------------------------ the test
("scene","test"),("ST","test"),
("t1","M",.40,"Here's the twin test. We put one flag on top of the other, and check more than fourteen thousand dots. Same color? The light goes on."),
("t2","M",.30,"Chad and Romania: all lights on! One hundred percent."),
("t3","M",.25,"Ninety-five percent or more means: twins!"),("WAIT",.9),
# ------------------------------------------------------------------ 1: face to face
("scene","face"),("ST","r1"),
("a1","B",.45,"Round one! Face to face!"),
("ST","monaco"),
("a2","G",.25,"Monaco and Indonesia! Who wore it first?"),
("a3","M",1.5,"One hundred percent. And Singapore? Ninety-seven!"),
("a4","B",.15,"All out!"),("WAIT",.8),
("ST","aus"),
("a5","G",.25,"Australia says: we look nothing alike, mate!"),
("a6","M",.35,"Ninety-five point four."),
("a7","B",.15,"Bye, mates!"),("WAIT",.8),
("ST","mont"),
("a8","M",.25,"The Netherlands, Luxembourg, Paraguay. Egypt, Yemen, Iraq. Russia and Slovenia. And Mexico and Italy."),
("a9","G",.20,"But Mexico has an eagle!"),
("a10","M",.20,"The eagle is just three percent of the flag."),("WAIT",.7),
("ST","g1"),("OUT","face",1.5),
("a11","M",.10,"Thirty flags are gone after round one."),("WAIT",.3),
# ------------------------------------------------------------------ 2: from behind
("scene","back"),("ST","r2"),
("b1","B",.40,"Round two!"),
("ST","ire"),
("b2","G",.25,"Ireland is safe! Green, white, orange. Ivory Coast is orange, white, green!"),
("b3","B",.25,"Turn around, please."),
("b4","G",.65,"Uh-oh."),
("b5","M",.20,"A flag has two sides! From behind, Ireland is the Ivory Coast. One hundred percent!"),("WAIT",.4),
("ST","runner"),
("b6","M",.25,"And this really happened: in 2018, a runner from the Ivory Coast won gold, but there was no flag for her. So she borrowed an Irish one, and just turned it around."),
("b7","B",.20,"Clever! But still out."),("WAIT",.9),
("ST","guinea"),
("b8","M",.20,"And from behind, Guinea is Mali."),("WAIT",.8),
# ------------------------------------------------------------------ 3: upside down
("scene","hand"),("ST","r3"),
("c1","B",.40,"Round three!"),
("ST","poland"),
("c2","G",.25,"Poland is safe! White on top, red below!"),
("c3","B",.25,"Do a handstand!"),
("c4","G",.30,"Poland, no! Don't do it!"),
("c5","M",.60,"Upside down, Poland is Indonesia. One hundred percent!"),("WAIT",.9),
# ------------------------------------------------------------------ 4: lying down
("scene","lie"),("ST","r4"),
("d1","B",.40,"Round four! Everybody, lie down!"),
("ST","france"),
("d2","G",.25,"France is safe! Nobody looks like France!"),
("d3","M",.55,"On its side, France is the Netherlands!"),
("ST","peru"),
("d4","M",.30,"Peru is Austria! Hungary is Italy!"),
("ST","india"),
("d5","G",.25,"But India has a wheel!"),
("d6","M",.20,"The wheel is just two and a half percent. The rest is Ireland, lying down."),("WAIT",.8),
("ST","g4"),("OUT","lie",1.3),
("d7","M",.10,"That makes forty-two twins. More than one flag in five!"),("WAIT",.3),
# ------------------------------------------------------------------ did they copy?
("scene","copy"),("ST","copy"),
("e1","G",.40,"So they all copied each other?"),
("e2","M",.20,"They didn't have to! Fifty-one flags are basically just three stripes."),
("ST","quiz1"),
("e3","M",.25,"Take seven colors. How many different flags with three stripes can you make, if you may turn them around? A: one hundred forty-seven. B: two thousand. Or C: one million?"),
("ASK",3.2),
("ST","all147"),
("e4","M",.10,"A! Only one hundred forty-seven! Here they are: every single one."),
("e5","M",.35,"Now let countries choose at random. After just fifteen countries, you probably have twins."),
("e6","G",.30,"So it wasn't a crime. The world just ran out of flags!"),("WAIT",.4),
# ------------------------------------------------------------------ the limit goes down
("scene","limit"),("ST","g90"),
("f1","B",.40,"Still too crowded! Lower the limit!"),
("f2","M",.20,"Now even ninety percent is too much."),("OUT","90",1.4),
("f3","M",.10,"China, Vietnam, Morocco, Türkiye: all red, with a little something in the middle."),
("ST","g85"),
("f4","M",.25,"Eighty-five percent."),("OUT","85",1.4),
("scene","leaf"),("ST","quiz2"),
("f5","G",.30,"Canada is safe! Nobody else has a leaf!"),
("f6","M",.20,"Then guess: which flag looks most like Canada? A: Denmark. B: Peru. Or C: Lebanon?"),
("ASK",3.0),
("ST","lebanon"),
("f7","M",.10,"C! Lebanon, lying down. Red, white, red, and a plant in the middle: almost eighty-five percent!"),("WAIT",.2),
("ST","g80"),
("f8","M",.10,"Eighty percent."),("OUT","80",1.2),
("scene","seventy"),("ST","ukraine"),
("f9","G",.30,"Wait. Ukraine has a twin?"),
("f10","M",.15,"Turn Colombia upside down. Three quarters are the same!"),
("f10b","G",.20,"But Colombia is already gone!"),
("f10c","M",.15,"A twin is a twin."),("WAIT",.6),
("ST","haiti"),
("f11","M",.30,"And in 1936, Haiti and Liechtenstein had exactly the same flag! Then Liechtenstein added a crown."),("WAIT",.5),
("ST","g70"),
("f12","M",.25,"Seventy percent!"),("OUT","70",2.3),
("f13","M",.10,"Now exactly seventy flags are left."),("WAIT",.3),
# ------------------------------------------------------------------ the USA
("scene","usa"),("ST","quiz3"),
("h1","G",.30,"The USA is still dancing! Nobody looks like the USA!"),
("h2","M",.20,"Who comes closest? A: Liberia. B: Samoa. Or C: Malaysia?"),
("ASK",3.0),
("ST","liberia"),
("h3","G",.10,"Liberia! Easy!"),
("h4","M",.20,"No! The USA has thirteen stripes. Liberia has eleven. So red lands on white, again and again. Not even fifty percent!"),
("ST","samoa"),
("h5","M",.30,"It's B: Samoa. Fifty-seven percent."),
("ST","g60"),
("h6","M",.25,"Sixty percent!"),("OUT","60",2.0),
("h7","M",.15,"And now fifty percent! Goodbye, USA."),("OUT","50",1.7),
# ------------------------------------------------------------------ the last seven
("scene","seven"),("ST","seven"),
("i1","M",.40,"Seven flags are left. No other flag in the world matches even half of them."),
("i2","M",.25,"Uganda. Zimbabwe. The Central African Republic. South Africa. Jamaica. Bhutan. And Brunei."),
("i3","M",.25,"Which one is the most unique? Make your guess!"),
("ASK",3.4),
("i4","G",.10,"Jamaica! It's the only flag without red, white, or blue!"),
("ST","final"),
("i5","B",.35,"Uganda: out! Zimbabwe: out! Central African Republic: out!"),
("i6","G",.35,"Not South Africa! It has six colors!"),
("i7","M",.20,"Forty-six percent Paraguay."),("WAIT",.5),
("i8","M",.30,"And Jamaica? Forty-four percent São Tomé and Príncipe."),
("i9","G",.20,"Oh no!"),("WAIT",.5),
("ST","photo"),
("i10","M",.25,"Only two are left! And out of fourteen thousand four hundred dots, the difference is sixty-five."),("WAIT",1.9),
("ST","win"),
("i11","B",.10,"The winner is Brunei!"),
("i12","M",.45,"The most unique flag in the world!"),("WAIT",1.2),
# ------------------------------------------------------------------ alone
("scene","alone"),("ST","alone"),
("j1","G",.9,"It won. And now it's all alone."),
("j2","B",.7,"May I have this dance?"),("WAIT",3.6),
("ST","nep2"),
("j4","M",.15,"By the way: without the tablecloth, Nepal would have won. Its best match is only twenty-three percent."),("WAIT",.3),
("scene","end"),("ST","table"),
("k1","M",.35,"And here's your flag, with its closest relative."),("WAIT",11.5),
("ST","bye"),
("k2","G",.15,"Who is your flag's twin? Tell us in the comments!"),
("k3","B",.25,"But no copying!"),("WAIT",2.0)]
LINE={e[0]:e for e in SEQ if len(e)==4}
def lines(v=None): return [e for e in SEQ if len(e)==4 and (v is None or e[1]==v)]
def rec(k,ext="mp3"):
    f=f"{D}/audio/{k}"; return f"{f}.{ext}" if os.path.exists(f+".json") and os.path.exists(f+".mp3") else f"{WD}/x15/fake/{k}.{ext}"
def load(k): return json.load(open(rec(k,"json")))
def clockof(k): j=load(k); return "".join(j["characters"]),j["character_start_times_seconds"],j["character_end_times_seconds"]
def build(dur):
    """AT start of every line, SHOTS scenes, ST pictures (name, scene, from, to), ASK countdowns, OUT (limit, from, to)"""
    t=0.; AT={}; SC=[]; ST=[]; ASK=[]; OUT=[]; pend=[]
    def flush(a):
        for n in pend: ST.append([n,SC[-1][0],round(a,3)])
        pend.clear()
    for e in SEQ:
        if e[0]=="scene": t=math.ceil((t+.10)/BAR-1e-6)*BAR if e[1]!="open" else 0.; t=round(t*60)/60; SC.append((e[1],t))
        elif e[0]=="ST": pend.append(e[1])
        elif e[0]=="WAIT": flush(SC[-1][1] if t==SC[-1][1] else t); t+=e[1]
        elif e[0]=="OUT": flush(SC[-1][1] if t==SC[-1][1] else t); OUT.append((e[1],round(t+.30,3),round(t+.30+e[2],3))); t+=e[2]+.60
        elif e[0]=="ASK": ASK.append((SC[-1][0],round(t+.10,3),round(t+.10+e[1],3))); t+=e[1]+.20
        else: k,_,gap,_=e; a=t+gap; flush(SC[-1][1] if t==SC[-1][1] else max(t,a-.16)); AT[k]=round(a,3); t=a+dur[k]
    t=round(t*30)/30; E=[a for _,a in SC[1:]]+[t]; S2=[x[2] for x in ST[1:]]+[t]
    return dict(AT=AT,DUR=dur,SHOTS=[(n,a,b) for (n,a),b in zip(SC,E)],ST=[(*x,b) for x,b in zip(ST,S2)],ASK=ASK,OUT=OUT,END=t)
if __name__=="__main__":
    m=sys.argv[1]
    if m=="script":
        for v in "MGB": o=f"{sys.argv[2]}/{v}"; os.makedirs(o,exist_ok=True); json.dump([[e[0],e[3]] for e in lines(v)],open(o+"/script.json","w"),indent=0,ensure_ascii=False); subprocess.check_call(["cp",D+"/say.json",o+"/say.json"])
        json.dump([[e[0],e[3]] for e in lines()],open(D+"/script.json","w"),indent=0,ensure_ascii=False); print({v:len(lines(v)) for v in "MGB"},sum(len(e[3].split()) for e in lines()),"words")
    elif m=="times":
        dur={e[0]:round(float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",rec(e[0])])),3) for e in lines()}; print("stand-ins:",sum("/fake/" in rec(e[0]) for e in lines())); T=build(dur); json.dump(T,open(D+"/times.json","w")); print("total",round(T["END"],1)); print(" ".join(f"{n}@{a:.1f}+{b-a:.1f}" for n,a,b in T["SHOTS"])); print(" ".join(f"{s}:{n}@{a:.1f}" for n,s,a,_ in T["ST"]))
