"""x14, the words and the clock. Three voices: M = Math (af_heart), G = Gut (am_fenrir), B = Bob, the black hole (am_onyx, lowered).
SEQ: ("scene",name) | ("ST",picture from here on) | (key, voice, pause before, text) | ("ASK",seconds to think) | ("WAIT",s) | ("EAT",dish,s): Bob eats all flags that have this dish
python3 words.py script OUTDIR | times"""
import json,os,sys,math,subprocess; D=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); BAR=1.8
SEQ=[
("scene","open"),("ST","guest"),
("o1","M",.30,"This black hole eats flags."),
("o2","B",.20,"I'm starving."),
("o3","M",.20,"He orders a dish. And if it's on your flag, even if it's tiny, your flag gets eaten."),
("ST","wall"),
("o4","G",.20,"Quick! Find your flag!"),
("o5","M",.45,"One hundred ninety-five flags are on the table. Only one survives. And watch closely: somebody here is cheating."),("WAIT",.2),
("scene","menu"),("ST","menu"),
("m1","G",.45,"Welcome to the Black Hole Diner! Here's the menu. Sorry: today there's no cheese, no broccoli, no licorice, and no hot cross buns."),
("m2","B",.15,"No broccoli? Good."),("WAIT",.3),
# ------------------------------------------------------------------ 1: animals
("scene","meat"),("ST","r_meat"),
("a1","B",.45,"I'll start with some animal crackers!"),
("a2","M",.25,"Animal crackers! So every flag with an animal is gone."),
("ST","g_meat"),
("a3","M",.30,"Mexico: an eagle with a snake."),
("a4","B",.15,"Hey! That's my snack!"),
("a5","M",.20,"Sri Lanka: a lion with a sword. Bhutan: a dragon. Andorra: two cows."),
("a6","G",.15,"Moo!"),
("ST","hide"),
("a7","M",.25,"That's twenty-two flags. But two more have a hidden animal. Can you find them?"),
("ASK",3.4),
("ST","malta"),
("a8","M",.10,"Malta! Zoom in on the little cross. A horse! And under it, a dragon."),
("ST","para"),
("a9","M",.35,"And Paraguay. Turn it around: there's a lion on the back!"),
("a10","G",.15,"On the back? That's so unfair!"),
("ST","e_meat"),("EAT","meat",2.7),
("a11","B",.10,"Crunchy."),("WAIT",.3),
# ------------------------------------------------------------------ 2: plants
("scene","salad"),("ST","r_salad"),
("b1","B",.45,"Now a salad!"),
("b2","M",.20,"Trees, leaves, and branches."),
("ST","g_salad"),
("b3","G",.15,"Canada! Not the maple leaf!"),
("b4","M",.20,"Lebanon has a whole tree. Cyprus has two olive branches. And on Grenada's flag, that's a nutmeg."),
("b5","B",.15,"I like it spicy."),
("b6","M",.20,"Look at Vanuatu: that's only a pig's tooth. But inside, there are two leaves!"),
("ST","e_salad"),("EAT","salad",2.2),("WAIT",.3),
# ------------------------------------------------------------------ 3: weapons
("scene","knife"),("ST","r_knife"),
("c1","B",.45,"Where are my knife and fork?"),
("ST","g_knife"),
("c2","G",.20,"Barbados has a fork!"),
("c3","M",.20,"Angola has a machete. Kenya has two spears. Oman has a dagger and two swords."),
("c4","M",.25,"And Mozambique has a rifle."),
("c5","B",.25,"I can't eat soup with that."),
("ST","e_knife"),("EAT","knife",1.8),("WAIT",.3),
# ------------------------------------------------------------------ 4: moons
("scene","moon"),("ST","r_moon"),
("d1","B",.45,"Croissants, please!"),
("d2","G",.15,"Croissants? There are no croissants on flags!"),
("ST","g_moon"),
("d3","M",.20,"He means the moons! Türkiye. Tunisia. Pakistan. Malaysia. Algeria."),
("ST","palau"),
("d4","G",.20,"Palau is safe! That's the sun!"),
("d5","M",.35,"No. On Palau's flag, that's the full moon."),
("d6","G",.20,"Oh."),
("ST","nepal"),
("d7","M",.25,"And Nepal has the only flag with five corners. With a moon and a sun."),
("ST","e_moon"),("EAT","moon",2.2),("WAIT",.3),
# ------------------------------------------------------------------ 5: suns
("scene","sun"),("ST","r_sun"),
("e1","B",.45,"And fried eggs. Sunny side up!"),
("ST","g_sun"),
("e2","G",.15,"Japan! It really looks like an egg!"),
("e3","M",.20,"Eleven more flags have a sun. North Macedonia. Bangladesh. The Philippines."),
("e4","M",.25,"And on Argentina's flag, the sun has a face."),
("e5","B",.20,"My egg is looking at me."),
("ST","e_sun"),("EAT","sun",1.9),("WAIT",.3),
# ------------------------------------------------------------------ 6: stars
("scene","star"),("ST","r_star"),
("f1","B",.45,"Dessert! With lots of sprinkles!"),
("f2","M",.20,"Sprinkles are stars! This is going to be a big bite."),
("ST","quiz1"),
("f3","M",.25,"The USA has the most stars: fifty. But who comes second? A: China. B: Brazil. Or C: Australia?"),
("ASK",3.0),
("f4","M",.10,"B! Brazil has twenty-seven stars: one for every state, and one for the capital."),
("f5","G",.20,"Not Brazil! Not the USA!"),
("ST","e_star"),("EAT","star",3.0),
("f6","M",.10,"Forty-five flags in one bite!"),("WAIT",.3),
# ------------------------------------------------------------------ 7: orange
("scene","orange"),("ST","r_orange"),
("g1","B",.45,"Now something healthy. An orange!"),
("ST","g_orange"),
("g2","M",.20,"Ireland. Ivory Coast. Armenia."),
("g3","G",.15,"And India!"),
("ST","e_orange"),("EAT","orange",1.5),
("ST","cheese"),
("g4","B",.25,"And now some cheese!"),
("g5","G",.30,"Uh... no cheese today!"),
("g6","M",.45,"Hmm. That's strange."),("WAIT",.5),
# ------------------------------------------------------------------ 8: white
("scene","milk"),("ST","r_milk"),
("h1","B",.45,"Fine. Then a big glass of milk."),
("h2","M",.20,"Oh no. Everything white!"),
("ST","g_milk"),
("h3","M",.25,"The UK. France. Italy. Russia. Indonesia. South Korea."),
("h4","G",.15,"Wait! That's almost everybody!"),
("ST","e_milk"),("EAT","milk",3.5),("WAIT",.3),
# ------------------------------------------------------------------ 9: blue
("scene","blueberries"),("ST","guess"),
("i1","M",.45,"Nineteen flags are left. Which one survives? Make your guess!"),
("ASK",3.8),
("ST","r_blueberries"),
("i2","B",.15,"Blueberries!"),
("i3","M",.20,"Ukraine. Sweden. Colombia. And the twins, Romania and Chad."),
("ST","e_blueberries"),("EAT","blueberries",1.9),("WAIT",.3),
# ------------------------------------------------------------------ 10: red
("scene","ketchup"),("ST","eight"),
("j1","M",.45,"Eight flags left: Belgium, Germany, Lithuania, Guinea, Mali, Benin, the Republic of the Congo, and Jamaica."),
("ST","r_ketchup"),
("j2","B",.25,"I'm almost full. Just a little ketchup."),
("j3","M",.25,"Red! Seven of them have red!"),
("ST","e_ketchup"),("EAT","ketchup",4.4),
("ST","win"),
("j4","M",.25,"And the last flag on the table is Jamaica!"),
("ST","bill"),
("j5","B",1.3,"Check, please."),("WAIT",.9),
# ------------------------------------------------------------------ the menu was rigged
("scene","rig"),("ST","stop"),
("k1","M",.35,"Not so fast! I said somebody is cheating. Look at the menu again: no cheese, no broccoli, no licorice, no hot cross buns."),
("ST","match"),
("k2","M",.25,"Yellow, green, black, and a cross. That's exactly what's on the flag of Jamaica!"),
("ST","guilty"),
("k3","M",.25,"Gut! Who wrote this menu?"),
("k4","G",.35,"Jamaica is my favorite flag!"),
("k5","M",.30,"And that's the secret of every game like this one: whoever writes the menu picks the winner."),
("ST","three"),
("k6","M",.35,"You don't even need ten dishes. Three are enough. Red! White! And blue! Jamaica is the only country without any of them."),("WAIT",.5),
# ------------------------------------------------------------------ only eight can win
("scene","eightw"),("ST","quiz2"),
("l1","G",.45,"So I can make any flag win!"),
("l2","M",.20,"Can you? With these fourteen dishes, how many of the one hundred ninety-five flags could win? A: all of them. B: about half. Or C: only eight?"),
("ASK",3.2),
("ST","winners"),
("l3","M",.10,"C! I tried all sixteen thousand three hundred eighty-four menus. Only eight flags can ever win! Jamaica, Ukraine, Nigeria, Morocco, Bangladesh, Albania, Armenia, and Bhutan."),
("ST","albania"),
("l3b","G",.25,"Okay. Then I want Albania to win!"),
("l3c","M",.20,"Easy. Serve an orange. Then milk. Then cheese. And broccoli. Done!"),("WAIT",.5),
("ST","why"),
("l4","G",.25,"Only eight? Why can't the USA win?"),
("l5","M",.20,"Because of Poland."),
("l6","G",.15,"Poland?"),
("l7","M",.20,"Poland has red and white, and nothing else. The USA has red and white, too, plus blue and stars. So every dish that eats Poland also eats the USA. As long as the USA is on the table, Poland is there, too."),
("ST","same"),
("l8","G",.20,"So Poland wins!"),
("l9","M",.15,"No. Because of Indonesia. And Monaco. And Austria. And Peru. They all have just red and white."),
("ST","taste"),
("l10","M",.35,"For a black hole, some flags taste exactly the same. Finland and Greece. Estonia and Botswana. The USA and North Korea."),("WAIT",.3),
# ------------------------------------------------------------------ the table, the end
("scene","end"),("ST","table"),
("n1","M",.35,"Here's your flag. Green can win. And if yours can't, you see who's in the way."),("WAIT",8.0),
("ST","save"),
("n2","M",.20,"Can you save your flag? Invent a new dish, and write it in the comments!"),
("n3","B",.25,"Something sweet, please."),
("n4","G",.25,"Subscribe! Or he comes to your table."),("WAIT",1.8)]
LINE={e[0]:e for e in SEQ if len(e)==4}
def lines(v=None): return [e for e in SEQ if len(e)==4 and (v is None or e[1]==v)]
def rec(k,ext="mp3"):
    f=f"{D}/audio/{k}"; return f"{f}.{ext}" if os.path.exists(f+".json") and os.path.exists(f+".mp3") else f"{WD}/x14/fake/{k}.{ext}"
def load(k): return json.load(open(rec(k,"json")))
def clockof(k): j=load(k); return "".join(j["characters"]),j["character_start_times_seconds"],j["character_end_times_seconds"]
def build(dur):
    """AT start of every line, SHOTS scenes, ST pictures (name, scene, from, to), ASK countdowns, EAT meals (dish, from, to)"""
    t=0.; AT={}; SC=[]; ST=[]; ASK=[]; EAT=[]; pend=[]
    def flush(a):
        for n in pend: ST.append([n,SC[-1][0],round(a,3)])
        pend.clear()
    for e in SEQ:
        if e[0]=="scene": t=math.ceil((t+.10)/BAR-1e-6)*BAR if e[1]!="open" else 0.; t=round(t*60)/60; SC.append((e[1],t))
        elif e[0]=="ST": pend.append(e[1])
        elif e[0]=="WAIT": flush(SC[-1][1] if t==SC[-1][1] else t); t+=e[1]
        elif e[0]=="EAT": flush(t); EAT.append((e[1],round(t+.35,3),round(t+.35+e[2],3))); t+=e[2]+.55
        elif e[0]=="ASK": ASK.append((SC[-1][0],round(t+.10,3),round(t+.10+e[1],3))); t+=e[1]+.20
        else: k,_,gap,_=e; a=t+gap; flush(SC[-1][1] if t==SC[-1][1] else max(t,a-.16)); AT[k]=round(a,3); t=a+dur[k]
    t=round(t*30)/30; E=[a for _,a in SC[1:]]+[t]; S2=[x[2] for x in ST[1:]]+[t]
    return dict(AT=AT,DUR=dur,SHOTS=[(n,a,b) for (n,a),b in zip(SC,E)],ST=[(*x,b) for x,b in zip(ST,S2)],ASK=ASK,EAT=EAT,END=t)
if __name__=="__main__":
    m=sys.argv[1]
    if m=="script":
        for v in "MGB": o=f"{sys.argv[2]}/{v}"; os.makedirs(o,exist_ok=True); json.dump([[e[0],e[3]] for e in lines(v)],open(o+"/script.json","w"),indent=0,ensure_ascii=False); subprocess.check_call(["cp",D+"/say.json",o+"/say.json"])
        json.dump([[e[0],e[3]] for e in lines()],open(D+"/script.json","w"),indent=0,ensure_ascii=False); print({v:len(lines(v)) for v in "MGB"},sum(len(e[3].split()) for e in lines()),"words")
    elif m=="times":
        dur={e[0]:round(float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",rec(e[0])])),3) for e in lines()}; print("stand-ins:",sum("/fake/" in rec(e[0]) for e in lines())); T=build(dur); json.dump(T,open(D+"/times.json","w")); print("total",round(T["END"],1)); print(" ".join(f"{n}@{a:.1f}+{b-a:.1f}" for n,a,b in T["SHOTS"])); print(" ".join(f"{s}:{n}@{a:.1f}" for n,s,a,_ in T["ST"]))
