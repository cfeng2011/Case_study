"""x10, the words and the clock. Three voices: M = Math (af_heart), G = Gut (am_fenrir), B = Bob, the black hole (am_onyx, lowered).
SEQ: ("scene",name) | ("ST",picture from here on) | (key, voice, pause before, text) | ("ASK",seconds to think) | ("WAIT",s)
python3 words.py script OUTDIR | times | check"""
import json,os,sys,math,subprocess; D=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); BAR=1.8
SEQ=[
("scene","open"),("ST","usa"),
("o1","M",.30,"If your country has fewer than two neighbors, it's deleted!"),
("o2","M",.15,"Canada has only one. Gone!"),
("o3","M",.55,"And now the USA has only one left. Gone!"),
("o4","G",.45,"You can't just delete the USA!"),
("ST","find"),
("o5","M",.10,"It's a chain reaction. One country falls, and takes the next one with it. And today, it hits the whole world."),
("o6","M",.15,"One hundred ninety-five countries. Every round, you need one more neighbor. So find yours, now!"),("WAIT",.5),
("ST","tease"),
("o7","M",.10,"And at the end, I'll show you a very strange planet, where nobody gets deleted."),
# ------------------------------------------------------------------ the rules
("scene","rules"),("ST","bob"),
("r1","B",.45,"I'm a black hole. I have zero neighbors."),
("r2","G",.15,"Because you ate them, Bob!"),
("r3","B",.20,"So now, everybody needs neighbors. Too few? Then you're lunch."),
("ST","how"),
("r4","M",.25,"Here's how it works. Your neighbors are the countries that touch yours, on land. Bridges and tunnels don't count. In round one, you need one neighbor. In round two, two. And so on."),
("r5","M",.20,"But watch out. When a country is gone, all its neighbors have one less. And then they might be next."),
("ST","picks"),
("r6","G",.20,"Easy! I'm taking Germany. It has nine neighbors!"),
("r7","M",.15,"Not bad. I'm taking Uzbekistan."),
("r8","G",.10,"Uzbeki... what? That only has five!"),
("r9","M",.15,"Just wait."),
# ------------------------------------------------------------------ round 1
("scene","r1"),("ST","quiz"),
("a1","B",.45,"Round one! You need one neighbor."),
("a2","M",.25,"Bad news for the islands. But one of these three survives. A: Japan. B: Cuba. Or C: the United Kingdom?"),("ASK",3.0),
("a3","M",.0,"C! Northern Ireland is part of the United Kingdom. And it touches Ireland."),
("ST","isles"),
("a4","M",.20,"But Japan. The Philippines. Sri Lanka. Madagascar. Iceland. Cuba. Jamaica. New Zealand. All gone!"),
("a5","G",.15,"Even Australia? That's a whole continent!"),
("a6","M",.10,"A whole continent, and not one neighbor."),
("a7","M",.55,"Thirty-nine gone. One hundred fifty-six left."),
# ------------------------------------------------------------------ round 2
("scene","r2"),("ST","ones"),
("b1","B",.45,"Round two! You need two."),
("b2","M",.25,"Portugal only has Spain. Gone. Denmark only has Germany. Gone. Ireland and the United Kingdom only have each other. Gone!"),
("b3","M",.30,"Vatican City and San Marino both sit inside Italy. And Lesotho sits inside South Africa. Gone!"),
("ST","canada"),
("b4","M",.30,"And Canada only has the United States."),
("b5","G",.10,"Stop! What about Hans Island?"),
("ST","hans"),
("b6","M",.15,"Good one! Hans Island is a tiny rock in the Arctic. One part belongs to Canada, the other part to Greenland. That's a real border!"),
("b7","M",.20,"But Greenland governs itself. So here, it doesn't count as Denmark. If it did, this little rock would save Canada. And even the USA! For exactly one round."),
("ST","chain"),
("b8","B",.25,"Too bad."),
("b9","M",.70,"So the USA is gone, too. And it goes on. Indonesia loses Timor-Leste and Papua New Guinea. Gone! And that takes down Malaysia."),
("b10","M",.55,"One hundred thirty-six left."),
# ------------------------------------------------------------------ round 3
("scene","r3"),("ST","two"),
("c1","B",.45,"Round three! You need three."),
("c2","M",.25,"That's bad for everybody who's stuck between two countries. Nepal. Bhutan. Mongolia. Moldova. Liechtenstein. Andorra."),
("c3","M",.20,"Uruguay. Mexico. Morocco. The Netherlands. Sweden. Twenty-nine countries in one bite!"),
("ST","spain"),
("c4","G",.20,"But Spain is safe! It has four neighbors."),
("c5","M",.10,"It had four. Portugal is gone. Andorra is gone. Morocco is gone. Only France is left. Goodbye, Spain!"),
("ST","saudi"),
("c6","M",.55,"And Saudi Arabia had seven. Now it has two."),
("c7","M",.65,"Ninety-eight left."),
# ------------------------------------------------------------------ the question
("scene","q"),("ST","quiz"),
("d1","G",.35,"Ninety-eight? That's half the world! This is going to take all day."),
("d2","M",.15,"Really? Then guess! In round four, you need four neighbors. How many countries are left after that? A: seventy-five. B: forty-five. Or C: thirteen?"),("ASK",3.0),
("d3","M",.0,"C! Only thirteen!"),
("d4","G",.15,"What? How?"),
("d5","M",.10,"Let's watch it in slow motion."),
# ------------------------------------------------------------------ round 4
("scene","sam"),("ST","sam"),
("e1","B",.45,"Round four! You need four."),
("e2","M",.25,"South America. Chile only has three. Gone. Colombia, Venezuela, Paraguay. Gone. And that takes down Argentina, Peru, and Bolivia."),
("ST","quiz"),
("e3","M",.35,"Now Brazil. It had ten neighbors. But only one is left. Who is it? A: Ecuador. B: France. Or C: Uruguay?"),("ASK",3.0),
("e4","M",.0,"B! France!"),
("ST","guiana"),
("e5","G",.10,"France? That's on the other side of the ocean!"),
("e6","M",.10,"But French Guiana is part of France. And it's right next to Brazil. France's longest border isn't with Spain. It's with Brazil!"),
("e7","M",.20,"One neighbor. That's not enough. Now South America is empty. Except for a little piece of France."),("WAIT",.4),
("scene","asia"),("ST","asia"),
("f1","M",.35,"Asia. India had six neighbors. Three are left. Gone! Vietnam. Thailand. Laos. Iraq."),
("scene","europe"),("ST","europe"),
("g1","G",.35,"But Europe is safe! Everybody has tons of neighbors there."),
("g2","M",.15,"Belgium. Latvia. Greece. Bulgaria. Croatia."),
("g3","G",.15,"Uh-oh."),
("g4","M",.15,"And now France. It had ten neighbors. It still had four. But one of them was Brazil!"),
("g5","G",.25,"France falls because of Brazil?"),
("g6","M",.10,"Yes! Then Italy. Switzerland. Hungary."),
("g7","G",.15,"Stay away from Germany!"),
("g8","M",.15,"Austria. Ukraine. And... Germany."),
("g9","G",.35,"No! My nine neighbors!"),
("g10","M",.20,"And the last three: Poland, Czechia, and Slovakia. From Portugal to Ukraine, Europe is empty."),("WAIT",.3),
("scene","africa"),("ST","africa"),
("h1","M",.35,"Africa fights the longest. Ghana. Egypt. Nigeria. Kenya. Sudan. Tanzania. DR Congo, with nine neighbors! South Africa."),
("h2","M",.25,"And then there's one single country left in all of Africa. Botswana!"),
("h3","G",.10,"Go, Botswana!"),
("h4","M",.15,"It has zero neighbors."),
("h5","G",.55,"Oh."),
# ------------------------------------------------------------------ the thirteen
("scene","core"),("ST","core"),
("i1","M",.35,"Eighty-five countries, in one chain reaction. And these thirteen are still here."),
("i2","G",.20,"What? Uzbekistan is still there?"),
("i3","M",.10,"Of course! France had ten neighbors. Kyrgyzstan only has four. But all four are still here."),
("i4","M",.20,"So it's not about how many neighbors you have. It's about how many of them stay."),
("ST","people"),
("i5","M",.25,"Scientists do the same with people. They take away everybody with too few friends, again and again. And the ones who are left can spread news better than the people with the most friends."),
("ST","table"),
("i6","M",.25,"Pause here, and find your round. Then write it in the comments!"),("WAIT",3.0),
# ------------------------------------------------------------------ round 5
("scene","r5"),("ST","r5"),
("j1","G",.35,"New pick! China! Fourteen neighbors. Nobody has more!"),
("j2","B",.20,"Round five! You need five."),
("j3","M",.25,"Russia had fourteen, too. Now it has four. Gone! Armenia. Georgia. Kyrgyzstan. Tajikistan. Türkiye. Turkmenistan."),
("j4","G",.20,"Ha! Only six are left, and China is still here!"),
("j5","M",.10,"So is Uzbekistan. But look at your neighbors, Gut."),
("j6","G",.15,"One. Two. Uh... where did everybody go?"),
("ST","zero"),
("j7","M",1.3,"Zero. Nobody survives round five."),
("j8","G",.20,"So... it's a tie?"),
("j9","M",.15,"It's a tie."),
# ------------------------------------------------------------------ the law
("scene","law"),("ST","bad"),
("k1","G",.35,"That's not fair! Our world just has a bad map!"),
("ST","soccer"),
("k2","M",.15,"Then let's find a better one. You've seen it many times. A soccer ball! Thirty-two countries, and every one has five or six neighbors. This planet survives round five."),
("k3","G",.15,"Ha! Now do round six!"),
("k4","M",.20,"Round six kills it. And not just this one. It kills every map you can draw on a ball. With a hundred countries, or a billion."),
("ST","why"),
("k5","M",.25,"Because on a ball, the average is always less than six. So somebody has five or fewer. Bob eats them, and you get a new map, with the same problem. Until nothing is left."),
("ST","quiz"),
("k6","M",.25,"So which planet survives round six? A: a bigger one. B: one with more countries. Or C: a donut?"),("ASK",3.0),
("k7","M",.0,"C! A donut!"),
("ST","donut"),
("k8","M",.20,"Seven countries. And every one of them touches all six others. Round six? Nobody has to go!"),
("k9","G",.20,"I'm moving to the donut!"),
("ST","gag"),
("l1","B",.50,"Did somebody say... donut?"),
("l2","G",.15,"Bob. No. Bob!"),("WAIT",1.5),
("l3","B",.10,"Mmm. Tastes like seven countries."),
("l4","B",.45,"Subscribe. I'm still hungry."),("WAIT",1.7)]
LINE={e[0]:e for e in SEQ if len(e)==4}
def lines(v=None): return [e for e in SEQ if len(e)==4 and (v is None or e[1]==v)]
def rec(k,ext="mp3"):
    f=f"{D}/audio/{k}"; return f"{f}.{ext}" if os.path.exists(f+".json") and os.path.exists(f+".mp3") else f"{WD}/x10/fake/{k}.{ext}"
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
