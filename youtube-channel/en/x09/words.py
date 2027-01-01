"""x09, the words and the clock. Three voices: M = Math (af_heart), G = Gut (am_fenrir), B = Bob, the black hole (am_onyx, lowered).
SEQ: ("scene",name) | ("ST",picture from here on) | (key, voice, pause before, text) | ("ASK",seconds to think) | ("WAIT",s)
python3 words.py script OUTDIR | times | check"""
import json,os,sys,math,subprocess; D=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); BAR=1.8
SEQ=[
("scene","open"),("ST","worst"),
("o1","M",.35,"If this laser touches your country, it's gone!"),
("o2","M",.10,"Italy. Croatia. Romania. Pakistan. India. China. Vietnam. Indonesia. Australia!"),
("o3","M",.95,"Thirty-eight countries. With one single line!"),
("ST","find"),
("o4","M",.25,"And that was just a test. Today, the lines are random. And they don't stop until only one country is left."),
("o5","M",.15,"So find yours. Now!"),("WAIT",1.8),
# ------------------------------------------------------------------ the rules
("scene","rules"),("ST","gun"),
("r1","B",.45,"I'm full. So I bought a laser."),
("r2","G",.15,"Who sells a laser to a black hole?"),
("r3","B",.20,"It was on sale."),
("ST","how"),
("r4","M",.25,"The rules are simple. Every line is random. It goes perfectly straight, all the way around the Earth. And one touch is enough. Even if it's just your smallest island."),
("ST","picks"),
("r5","G",.20,"Islands? Then I'm taking Kiribati! It's just a few tiny dots in the ocean. Nobody can hit that!"),
("r6","M",.15,"I'm taking Vatican City. The smallest country in the world."),
# ------------------------------------------------------------------ line 1
("scene","l1"),("ST","cut"),
("a1","B",.45,"Line one!"),
("a2","M",.35,"South Africa. Angola. Congo. Sudan. Libya."),
("a3","M",.15,"Greece. Bulgaria. Romania. Hungary. Poland. Lithuania. Finland. Sweden. Norway."),
("a4","M",.20,"Across the Arctic Ocean. And... the United States!"),
("a5","G",.10,"Wait! It only hit Alaska!"),
("a6","M",.10,"Alaska is the United States. One touch is enough."),
("ST","gone"),
("a7","M",.25,"Twenty-seven countries, gone. With the very first line!"),("WAIT",.3),
# ------------------------------------------------------------------ how many on average
("scene","q1"),("ST","quiz"),
("b1","M",.35,"Is that a lot? How many countries does a random line hit, on average? A: three. B: thirteen. Or C: thirty?"),("ASK",3.0),
("b2","M",.0,"B! Thirteen."),
("ST","empty"),
("b3","M",.25,"I tried forty million lines. Not a single one missed everybody. And this is the emptiest one. It hits only one country: Russia."),
("b4","G",.20,"That's not a laser line. That's a boat trip!"),
# ------------------------------------------------------------------ line 2
("scene","l2"),("ST","cut"),
("c1","B",.45,"Line two!"),
("c2","M",.30,"Mexico. Guatemala. Honduras. Nicaragua. Colombia. Venezuela. Guyana. Suriname. And France!"),
("c3","G",.10,"France? That's South America!"),
("c4","M",.10,"That's French Guiana. It's a real part of France, just like Paris. They even pay with euros. And Europe's space rockets start there."),
("c5","G",.15,"I need a new map."),
("c6","M",.15,"Zimbabwe. Madagascar. Indonesia. One hundred fifty-two left."),("WAIT",.25),
# ------------------------------------------------------------------ line 3
("scene","l3"),("ST","cut"),
("d1","B",.45,"Line three!"),
("d2","M",.30,"Japan. China. Germany. Austria. Switzerland. Italy. Spain. Algeria. Morocco. Senegal."),
("d3","G",.15,"It even hit Liechtenstein?"),
("d4","M",.10,"Yes! And the chance was only one in seven hundred eighteen. Bad luck, Liechtenstein."),
("ST","wall"),
("d5","M",.25,"One hundred thirty-four are left. Is yours still there?"),("WAIT",1.9),
# ------------------------------------------------------------------ the rubber band
("scene","q2"),("ST","quiz"),
("e1","M",.35,"Look at Chile and Türkiye. They have almost the same size. Which one gets hit more often? A: Chile. B: Türkiye. Or C: both the same?"),("ASK",3.0),
("e2","M",.0,"A! Chile. More than twice as often."),
("ST","band"),
("e3","G",.15,"But they're the same size!"),
("e4","M",.10,"The laser doesn't care about size. Put a rubber band around a country. The longer the band, the more lines hit it."),
("ST","ruler"),
("e5","M",.25,"And now it gets really cool. Divide the rubber band by the equator, and you get the exact chance. Türkiye: one in ten. Chile: more than one in five!"),
# ------------------------------------------------------------------ line 4
("scene","l4"),("ST","cut"),
("f1","B",.45,"Line four!"),
("f2","M",.30,"South Korea. Mongolia. Kazakhstan. Croatia. Tunisia. Argentina. And... Chile!"),
("f3","G",.15,"You and your rubber band!"),("WAIT",.5),
# ------------------------------------------------------------------ line 5
("scene","l5"),("ST","cut"),
("g1","B",.45,"Line five!"),
("g2","M",.30,"Ghana. Nigeria. Cameroon. Tanzania. Australia."),
("g3","G",.10,"Kiribati is safe. Kiribati is safe. Kiribati is..."),
("g4","G",.45,"No!"),
("ST","dots"),
("g5","M",.20,"Kiribati isn't a dot, Gut. It's thirty-three islands, all over the Pacific. Switzerland is fifty times bigger. But Kiribati gets hit almost as often!"),
("g6","G",.15,"Okay, okay. New pick! The Philippines!"),
("g7","M",.15,"Gut. The Philippines have more than seven thousand islands."),
# ------------------------------------------------------------------ the other side
("scene","q3"),("ST","quiz"),
("h1","M",.35,"And here's something crazy. Every line that hits the Philippines also hits one other country. Always! Is it A: Indonesia. B: Vietnam. Or C: Brazil?"),("ASK",3.0),
("h2","M",.0,"C! Brazil!"),
("ST","through"),
("h3","G",.15,"Brazil? That's on the other side of the world!"),
("h4","M",.10,"Exactly! Look through the Earth. Brazil is exactly opposite. And a straight line that goes through one point always goes through the opposite point, too."),
("h5","M",.25,"So Brazil can never win this game. When the Philippines go, Brazil goes."),
("ST","never"),
("h6","M",.25,"Seventeen countries can never win. Italy, for example. You can't hit San Marino without hitting Italy."),("WAIT",1.2),
# ------------------------------------------------------------------ line 6
("scene","l6"),("ST","cut"),
("i1","B",.45,"Line six!"),
("i2","G",.20,"Not the Philippines. Please, not the Philippines."),
("i3","M",.10,"Luxembourg. Belarus. Kyrgyzstan. Vietnam. And... the Philippines."),
("i4","G",.10,"I hate this laser!"),
("i5","M",.15,"Malaysia. New Zealand. Peru. Bolivia. And on the other side: Brazil!"),
("ST","newpick"),
("i6","G",.30,"One island. I need just one island! Nauru! It's the smallest island country in the world!"),
("i7","M",.15,"Wow, Gut. That's a really good pick."),
# ------------------------------------------------------------------ lines 7 to 10
("scene","fast"),("ST","cut7"),
("j1","B",.35,"Seven!"),("WAIT",1.75),
("ST","cut8"),("j2","B",.0,"Eight!"),("WAIT",1.65),
("ST","cut9"),("j3","B",.0,"Nine!"),("WAIT",1.55),
("ST","cut10"),("j4","B",.0,"Ten!"),("WAIT",1.65),
("ST","wall"),
("j5","M",.10,"Ten lines. And only eighty countries are left. Pause, and look for yours!"),("WAIT",1.9),
("j6","M",.0,"That's a really bad day for the world. Usually, one hundred seventeen would still be here."),
# ------------------------------------------------------------------ how long
("scene","q4"),("ST","quiz"),
("k1","M",.35,"Now guess. How many lines does it take until only one country is left? A: fifty. B: five hundred. Or C: three thousand five hundred?"),("ASK",3.0),
("k2","M",.0,"C! About three thousand five hundred."),
("k3","G",.15,"That takes forever!"),
("k4","B",.15,"Not with turbo."),
("scene","turbo"),("ST","turbo1"),("WAIT",4.6),
("l1","M",.0,"One hundred lines. All the big countries are gone. Only twenty-four small ones are left."),
("ST","turbo2"),("WAIT",4.4),
("l2","M",.0,"One thousand lines. And only five are left!"),
# ------------------------------------------------------------------ the last five
("scene","five"),("ST","five"),
("m1","M",.40,"Singapore. San Marino. Monaco. Nauru. And Vatican City."),
("m2","G",.15,"Ha! We're both still in!"),
("m3","M",.10,"But look at the rubber bands. The one around Vatican City is only three kilometers long! A line hits it once in fourteen thousand tries."),
("m4","M",.20,"So from here, the Vatican wins two out of three games. And Nauru? One in eighteen."),
("m5","G",.15,"So you're telling me there's a chance!"),
("ST","knob"),
("m6","B",.40,"This is boring. I'm turning it up."),
("m7","M",.15,"Hey! You can't just change the laser!"),
("m8","B",.20,"My laser. My rules."),
("m9","M",.45,"One hundred kilometers thick! Now it doesn't matter how small you are. The laser is bigger than all of these countries. Suddenly, everybody has almost the same chance!"),
("m10","G",.15,"I love this laser!"),
# ------------------------------------------------------------------ the duel
("scene","duel"),("ST","three"),
("n1","M",.45,"Singapore! Gone. San Marino! Gone. Monaco! Gone."),
("ST","split"),
("n2","B",.35,"Only two are left. Gut... versus... Math!"),("WAIT",.9),
("n4","M",.0,"Oh! Only fifteen kilometers!"),("WAIT",.9),
("n5","G",.0,"Aah! Twenty kilometers!"),
("n6","B",.35,"One last shot."),("WAIT",1.5),
("n7","M",.0,"Oh no."),
("ST","win"),
("n8","G",.15,"Yes! I won! I won against Math!"),
("n9","M",.25,"Nauru wins! The smallest island country in the world!"),("WAIT",.6),
("ST","lesson"),
("n10","M",.25,"Well done, Gut. But with the thin laser, I win twelve times as often as you."),
("n11","G",.10,"But it wasn't the thin laser!"),
("n12","M",.10,"True. Even the best odds only help you as long as nobody changes the game."),
# ------------------------------------------------------------------ your turn
("scene","cta"),("ST","table"),
("p1","M",.40,"Here are the chances for every country. Pause, and find yours!"),("WAIT",3.0),
("ST","cta"),
("p2","M",.10,"And write your country in the comments. I'll tell you what's exactly on the other side of the world!"),
("p3","B",.25,"And subscribe. Or I turn it up again."),
("ST","gag"),
("q1","B",.45,"One more shot!"),("WAIT",1.7),
("q2","B",.0,"Ow!"),
("q3","M",.35,"Light bends around black holes, Bob."),
("q4","G",.20,"So that's why it was on sale!"),("WAIT",1.8)]
LINE={e[0]:e for e in SEQ if len(e)==4}
def lines(v=None): return [e for e in SEQ if len(e)==4 and (v is None or e[1]==v)]
def rec(k,ext="mp3"):
    f=f"{D}/audio/{k}"; return f"{f}.{ext}" if os.path.exists(f+".json") and os.path.exists(f+".mp3") else f"{WD}/x09/fake/{k}.{ext}"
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
