"""x11, the words and the clock. Three voices: M = Math (af_heart), G = Gut (am_fenrir), B = Bob, the black hole (am_onyx, lowered).
SEQ: ("scene",name) | ("ST",picture from here on) | (key, voice, pause before, text) | ("ASK",seconds to think) | ("WAIT",s)
python3 words.py script OUTDIR | times | check"""
import json,os,sys,math,subprocess; D=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); BAR=1.8
SEQ=[
("scene","open"),("ST","nl"),
("o1","M",.30,"The sea is rising. And if half of your country is underwater, it's deleted!"),
("o2","M",.15,"The Netherlands. Two meters. Gone! Denmark. Twenty-seven. Gone! Germany. Two hundred three. Gone!"),
("o3","G",.30,"Bob! Turn off the water!"),
("o4","B",.15,"No."),
("ST","world"),
("o5","M",.20,"One hundred ninety-five countries. The sea keeps rising until only one is left. And it's not the one with the highest mountain. So find your country, now!"),("WAIT",.5),
# ------------------------------------------------------------------ the rules
("scene","rules"),("ST","soup"),
("r1","B",.45,"I'm making soup. World soup. Just add water."),
("r2","G",.15,"But we live in that soup!"),
("ST","how"),
("r3","M",.25,"Here's how it works. This is the real height of the whole Earth. More than two billion points. We let the sea rise, and we count. As soon as half of your land is underwater, you're out."),
("r4","M",.15,"And no, walls don't help."),
("ST","picks"),
("r5","G",.25,"That's easy. I'm taking Nepal! It's got Mount Everest!"),
("r6","M",.15,"I'm taking Bhutan. On many lists, it's the highest country in the world."),
("r7","B",.25,"Tajikistan."),
("r8","G",.15,"What? Why?"),
("r9","B",.15,"They call it the Roof of the World. Roofs are crunchy."),
# ------------------------------------------------------------------ the first meters
("scene","low"),("ST","islands"),
("a1","M",.45,"Two meters. The Maldives. Tuvalu. Kiribati. The Marshall Islands. The Bahamas. And the Netherlands."),
("a2","M",.25,"Nine meters: Bangladesh. Thirteen: Singapore. Twenty-five: Qatar. Twenty-seven: Denmark."),
("ST","caspian"),
("a3","M",.30,"And now, look here. The Caspian Sea is the biggest lake in the world. And it's lower than the ocean. At twenty-seven meters, the ocean finds a way in!"),
("a4","G",.35,"Wow. That's one big bathtub!"),
("ST","quiz"),
("a5","M",.30,"Now guess! All the ice in the world melts. Greenland, Antarctica, and every glacier. How high does the sea rise? A: six meters. B: sixty-five meters. Or C: six hundred fifty meters?"),("ASK",3.0),
("a6","M",.0,"B! Sixty-five meters."),
("ST","ice"),
("a7","M",.30,"Vatican City. Estonia. Cuba. Twenty-six countries are gone. One hundred sixty-nine are left."),
("a8","G",.15,"Only twenty-six? That's not so bad!"),
("a9","M",.15,"Not so bad? About one in three people lives lower than one hundred meters. But there's no ice left. So this is where the sea stops."),
("a10","B",.35,"No, it isn't."),
# ------------------------------------------------------------------ the ice cube
("scene","moon"),("ST","moon"),
("b1","M",.45,"Wait. That's Europa, a moon of Jupiter! It's covered in ice. And under the ice, there's probably twice as much water as in all our oceans."),
("b2","B",.25,"One ice cube, please."),
("b3","G",.25,"That's not an ice cube!"),("WAIT",1.3),
# ------------------------------------------------------------------ up to 330 m
("scene","tower"),("ST","tower"),
("c1","M",.35,"Now it gets serious. So let's put the Eiffel Tower next to the sea. Three hundred thirty meters high."),
("c2","M",.20,"Ireland. Belgium. Indonesia. The United Kingdom, at one hundred nine. That's just a little higher than Big Ben. Poland. Ukraine."),
("ST","france"),
("c3","G",.25,"But not France! France has Mont Blanc, the highest mountain in the Alps!"),
("c4","M",.15,"One hundred seventy-two meters. That's only the middle of the Eiffel Tower. And half of France is already underwater. Gone!"),
("ST","big"),
("c5","M",.35,"Germany. And then the biggest country in the world. Russia, at two hundred thirteen! Australia. Brazil. Egypt. Japan. And Argentina."),
("ST","half"),
("c6","M",.30,"Stop! Two hundred seventy-five meters. That was number ninety-eight. Half of all countries are gone. And the top of the Eiffel Tower is still dry!"),
("ST","quiz"),
("c7","M",.35,"And one of these three doesn't even make it to the top of the tower. Which one? A: Italy. B: Canada. Or C: Bolivia?"),("ASK",3.0),
("c8","M",.0,"C! Bolivia!"),
("ST","bolivia"),
("c9","G",.15,"Bolivia? That's way up in the Andes!"),
("c10","M",.10,"Its government is. At three thousand six hundred meters. Nobody governs from higher up. But most of Bolivia is lowland and jungle. Three hundred eighteen meters. Gone!"),
# ------------------------------------------------------------------ up to 828 m
("scene","burj"),("ST","burj"),
("d1","M",.40,"Goodbye, Eiffel Tower. Next one! The tallest building in the world: the Burj Khalifa. Eight hundred twenty-eight meters."),
("d2","M",.20,"Italy. Canada. The USA, at four hundred twenty-six. Peru. And Norway."),
("d3","G",.20,"Norway? But Norway is full of mountains!"),
("ST","spain"),
("d4","M",.10,"And full of valleys. Spain lasts two hundred meters longer!"),
("ST","burj2"),
("d5","M",.45,"And there goes the Burj Khalifa. Only thirty countries are left."),
("ST","quiz"),
("d6","M",.30,"Now be careful! Who stays dry the longest? A: Switzerland. B: Mexico. Or C: Zambia?"),("ASK",3.0),
("d7","M",.0,"C! Zambia!"),
("d8","G",.15,"Zambia beats Switzerland?"),
("ST","high"),
("d9","M",.15,"Watch! Mexico. South Africa. And Switzerland, at one thousand eighty meters."),
("d10","B",.20,"Mmm. Cheese."),
("ST","blob"),
("d11","M",.25,"The south of Africa is one huge, high plateau. Scientists think that there's a giant blob of hot rock, deep below Africa, and it pushes the land up."),
("ST","china"),
("d12","M",.25,"Zambia lasts sixty meters longer than Switzerland. And then, even China is gone. Only twelve are left."),
# ------------------------------------------------------------------ the top
("scene","top"),("ST","lesotho"),
("e1","M",.40,"Now look at little Lesotho! One thousand four hundred meters, and it hasn't lost a single square meter. No other country has a lowest point that high."),
("ST","nepal"),
("e2","G",.20,"And Nepal is still there! Nepal! Nepal! Nepal!"),
("e3","M",.25,"One thousand five hundred seventeen meters. Bye-bye, Nepal."),
("e4","G",.20,"What? But... Mount Everest!"),
("ST","sort"),
("e5","M",.15,"Let's sort all of Nepal by height. The lowest land on the left, the highest on the right. Up here is Mount Everest. But down here is the middle. And only the middle counts."),
("ST","bus"),
("e6","M",.25,"It's like a billionaire on a bus. On average, everybody on that bus is a millionaire. But the person in the middle isn't."),
("e7","G",.20,"So Mount Everest is Nepal's billionaire?"),
("e8","M",.10,"Exactly!"),
# ------------------------------------------------------------------ the last six
("scene","six"),("ST","rwanda"),
("f1","M",.40,"Burundi. Afghanistan. And Rwanda, the land of a thousand hills. It lasted longer than the land of Mount Everest!"),
("ST","six"),
("f2","M",.35,"Six countries are left. Armenia. Andorra. Lesotho. Kyrgyzstan. Bhutan. Tajikistan. Who wins? Pick one, now!"),("ASK",3.0),
("f3","G",.10,"New pick! Lesotho!"),
("ST","climb"),
("f4","M",.30,"Armenia, at one thousand nine hundred. Andorra, the highest country in Europe, at two thousand seventy. And... Lesotho."),
("f5","G",.20,"Oh, come on!"),
("ST","three"),
("f6","M",.35,"Three are left. Bob's Tajikistan. My Bhutan. And Kyrgyzstan. Two thousand five hundred. Two thousand seven hundred. Kyrgyzstan! And only twenty-eight meters later... Bhutan. Oh no."),
("ST","win"),
("f7","B",.50,"Crunchy."),
("f8","M",.30,"Tajikistan wins! Half of this country is higher than three thousand three hundred meters!"),
("f9","G",.20,"Wait. Bob won?"),
("f10","B",.15,"I told you. It's the roof."),
# ------------------------------------------------------------------ to the very top
("scene","tip"),("ST","town"),
("g1","G",.40,"But what if the water never stops? Where do we go?"),
("g2","M",.15,"To La Rinconada, in Peru. It's the highest town in the world: five thousand one hundred meters. And after that, there's only one place left."),
("ST","tip"),
("g3","M",.35,"The top of Mount Everest. Eight thousand eight hundred forty-nine meters."),
("g4","G",.15,"Ha! So Nepal wins after all!"),
("g5","M",.15,"Only half. The border runs right over the top. The other half belongs to China. So they'd have to share."),
("ST","quiz"),
("g6","M",.35,"Last question! How much water do you need for that? A: as much as in all our oceans. B: three times as much. Or C: a hundred times as much?"),("ASK",3.0),
("g7","M",.0,"B! A little more than three times."),
# ------------------------------------------------------------------ the end
("scene","end"),("ST","table"),
("h1","M",.40,"Here's the number of every country. Pause, and find yours! Then write it in the comments."),("WAIT",3.0),
("ST","slurp"),
("h2","B",.45,"Soup's ready."),("WAIT",2.0),
("h3","B",.0,"Too salty."),
("h4","G",.25,"He drank the whole ocean!"),
("h5","B",.35,"Subscribe. Or I'm making dessert."),("WAIT",1.8)]
LINE={e[0]:e for e in SEQ if len(e)==4}
def lines(v=None): return [e for e in SEQ if len(e)==4 and (v is None or e[1]==v)]
def rec(k,ext="mp3"):
    f=f"{D}/audio/{k}"; return f"{f}.{ext}" if os.path.exists(f+".json") and os.path.exists(f+".mp3") else f"{WD}/x11/fake/{k}.{ext}"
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
