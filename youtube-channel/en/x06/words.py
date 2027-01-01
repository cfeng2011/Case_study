"""x06, the words and the clock. Two voices: M = Math (af_heart), G = Gut (am_fenrir).
SEQ: ("scene",name) | (key, voice, pause before, text, [(phrase, seconds after it, second of the battle)…]) | ("WAIT",s) | ("V",speed of the battle from here on) | ("TO",second of the battle, pause after it)
Inside a battle the words decide how fast time runs: a bite happens when its word is said (build makes the knots film time ↔ battle time)."""
import json,os,sys,math,subprocess; D=os.path.dirname(os.path.abspath(__file__))
SEED=dict(r1=20647,r2=5390,r3=32,r4=549,r5=15193)
BAR=1.8      # one bar of the music; rounds start with a bar, "Eat!" falls on a half one
SEQ=[
("scene","open"),
("o1","M",.30,"One hundred ninety-five countries. One hundred ninety-five planets. And one rule: the bigger one eats the smaller one!",[]),
("o2","M",.15,"Only one survives. So pick your country. Now!",[]),("WAIT",1.5),
("o3","G",.05,"Italy! I'm taking Italy! They have pizza!",[]),
("o4","M",.15,"That's Gut. He never calculates. I'm Math. I play every battle ten thousand times.",[]),
("o5","G",.10,"Boring! Let's go!",[]),
# ---------------------------------------------------------------- round one: all equal
("scene","i1"),
("a1","M",.45,"Round one. Everybody is the same size. So your chance to win is one in a hundred ninety-five. That's like flipping heads almost eight times in a row.",[]),
("a2","G",.10,"So you're saying there's a chance!",[]),
("a3","G",.25,"Three! Two! One! Eat!",[]),
("scene","b1"),("V",1.),
("b1","M",.10,"First bite: Brazil!",[("Brazil",.0,.82)]),
("b2","M",.20,"Every planet pulls on every other planet. And because they all fly through dust, they get slower, and closer and closer to each other.",[]),
("b3","M",.15,"Germany: gone. India: gone. Mexico and Russia: gone!",[("Germany",.35,5.78),("India",.25,6.34),("Mexico",.35,7.35)]),
("b4","M",.30,"And just like that, half of the world is eaten.",[("half",.25,10.8)]),
("b5","M",.40,"Uh-oh. Zimbabwe just ate Italy.",[("ate",.15,14.14)]),
("b6","G",.05,"No! No, no, no! My pizza!",[]),
("b7","M",.20,"Look who's biting. Most of the time, it's the planet on the inside. Closer to the sun means faster. Mercury needs eighty-eight days for one lap. Earth needs a whole year.",[]),
("b8","G",.20,"New plan! Go, DR Congo!",[("DR Congo",.1,20.3)]),
("b9","M",.10,"Denmark takes the lead.",[("Denmark",.2,22.62)]),
("b10","G",.05,"I mean: go, Denmark!",[]),
("b11","M",.10,"The United Kingdom takes the lead.",[("United",.3,26.1)]),
("b12","G",.05,"That's what I said! United Kingdom!",[]),
("b13","M",.10,"Denmark eats Comoros. Nineteen percent!",[("eats",.15,28.7)]),
("b14","G",.05,"Denmark! I never doubted you!",[]),
("b15","M",.25,"By the way: nobody here is strong or smart. In round one, it's pure luck.",[]),
("V",1.35),
("b16","M",.20,"Now watch Madagascar. It eats Benin, and... gone! The United Kingdom takes it all.",[("Benin",.15,39.42),("gone",.10,39.72)]),
("b17","M",.30,"Five left: the United Kingdom, Denmark, DR Congo, Zimbabwe, and Saint Kitts and Nevis.",[("Five",.0,50.65)]),
("b18","M",.20,"Denmark eats DR Congo!",[("eats",.15,58.1)]),
("b19","M",.20,"Three left. Denmark has forty-nine percent. The United Kingdom has thirty-nine. And Zimbabwe has twelve. So, who's going to win? Guess first!",[("Three",.0,60.05)]),("WAIT",1.3),
("b20","M",.05,"It all depends on Zimbabwe. If the United Kingdom gets it, everything flips.",[]),
("b21","M",.15,"And it does! Fifty-one percent!",[("does",.0,66.5)]),
("b22","G",.05,"I always said United Kingdom!",[]),
("b23","M",.20,"Goodbye, Denmark!",[("Goodbye",.15,70.05)]),
("scene","w1"),
("b24","M",.50,"The United Kingdom wins round one! And nobody guessed it. Zero to zero.",[]),
# ---------------------------------------------------------------- round two: land
("scene","i2"),
("c1","M",.40,"Round two: land! The more land a country has, the heavier it is.",[]),
("c2","G",.10,"Russia! Easy! Look at the size of that thing!",[]),
("c3","M",.10,"I played this round ten thousand times. Russia wins almost forty percent. Nobody wins more.",[]),
("c4","G",.05,"Ha! So I'm right!",[]),
("c5","M",.10,"No. That also means: Russia loses six times out of ten. I bet against Russia.",[]),
("c6","G",.20,"Three! Two! One! Eat!",[]),
("scene","b2"),("V",1.),
("d1","M",.20,"Canada eats DR Congo.",[("eats",.15,2.73)]),
("d2","G",.15,"Wait. Where's Italy?",[]),
("d3","M",.05,"Inside France.",[]),
("d4","G",.05,"Not again!",[]),
("d5","M",.20,"Now watch Brazil. It's catching up with China. Closer... closer... gulp! Brazil is in the lead!",[("gulp",.05,9.21)]),
("d6","G",.10,"Russia! Do something!",[]),
("d8","M",.25,"The United States eats Vatican City. That's like an elephant eating a bumblebee.",[("eats",.15,13.69)]),
("V",1.25),
("d9","M",.40,"And here comes Brazil again. Australia... gone!",[("gone",.05,22.26)]),
("d9b","M",.10,"Mexico... gone! Now it's twice as heavy as Russia.",[("gone",.05,24.48)]),
("d10","G",.10,"Russia! Wake up!",[]),
("V",1.6),
("d11","M",.20,"Brazil eats Indonesia! And Argentina!",[("eats",.15,40.37)]),
("d12","M",.10,"Russia eats India!",[("eats",.15,41.33)]),
("d13","G",.05,"Finally!",[]),
("V",1.),
("d14","M",.20,"And Brazil eating Argentina? Ask any soccer fan. That hurts.",[]),
("d15","M",.20,"Russia eats Canada! Thirty-seven percent!",[("eats",.15,46.67)]),
("d16","G",.05,"Yes! Yes! Yes!",[]),
("d17","G",.45,"Wait. What is Luxembourg still doing here?",[]),
("d18","M",.10,"Being small. Small planets are easy to eat, but hard to hit.",[]),
("d19","M",.30,"Russia eats the United States! Forty-eight point five against forty-eight point four! Russia is in the lead!",[("eats",.15,55.69)]),
("d20","G",.05,"I told you! I told you!",[]),
("d21","M",.25,"Remember Zimbabwe? This time, the one in the middle is Mongolia. If Brazil gets it, everything flips.",[]),
("d22","M",.20,"And Brazil gets it!",[("gets",.15,66.98)]),
("d23","G",.05,"No! No, no, no!",[]),
("d24","M",.20,"Fifty-one against forty-nine. Bye-bye, Russia!",[("Bye",.15,73.73)]),
("scene","w2"),
("d25","M",.50,"Brazil wins round two! Russia was the favorite, and still it lost. One point for Math.",[]),
# ---------------------------------------------------------------- round three: people
("scene","i3"),
("e1","M",.40,"Round three: people! Every person weighs the same. And suddenly, India and China are heavier than the next eighteen countries together.",[]),
("e2","G",.10,"China! No, India! No, China! Final answer!",[]),
("e3","M",.10,"Then I take India. It wins more often.",[]),
("e4","G",.20,"Three! Two! One! Eat!",[]),
("scene","b3"),("V",1.),
("f1","M",.15,"India eats Italy.",[("eats",.15,2.56)]),
("f2","G",.05,"Already? I just sat down!",[]),
("f3","M",.10,"China eats Pakistan.",[("eats",.15,8.5)]),
("f4","G",.05,"Go, China!",[]),
("f5","M",.20,"China eats the United States! Thirty-two percent!",[("eats",.15,14.43)]),
("f6","G",.05,"This is too easy.",[]),
("V",.6),
("f7","G",.50,"Hey. What does this button do?",[]),
("f8","M",.05,"No! Don't touch that!",[]),("WAIT",1.5),
("f9","M",.15,"Great. You just turned the sun into a black hole. It's as heavy as before, but now it's only six kilometers wide.",[]),
("f10","M",.30,"So, guess first! What happens to all the planets? A: they get sucked in. B: they fly away. Or C: nothing.",[]),
("f11","G",.10,"A! We're all going to die!",[]),("WAIT",1.1),
("f12","M",.10,"C! Nothing! Same weight, same pull. A black hole is not a vacuum cleaner.",[]),
("f13","G",.20,"I knew that.",[]),
("V",1.1),
("f14","M",.25,"India eats Nigeria!",[("eats",.15,29.67)]),
("f15","M",.25,"China eats Brazil, the winner of round two.",[("eats",.15,35.86)]),
("f16","M",.25,"India eats Indonesia. Thirty-seven against thirty-eight!",[("eats",.15,43.1)]),
("V",1.3),
("f17","M",.25,"India eats Russia, and takes the lead!",[("eats",.15,56.82)]),
("f18","G",.05,"That's not fair!",[]),
("f19","M",.15,"China eats Egypt! Forty-six point six against forty-six point five!",[("eats",.15,61.25)]),
("f20","M",.20,"And who's in the middle this time? Ethiopia!",[]),
("f21","M",.25,"And it goes to... India!",[("India",.10,66.86)]),
("f22","G",.05,"No! No, no, no!",[]),
("f23","G",.30,"And why is Luxembourg still here?",[]),
("f24","M",.10,"Not anymore. But third place! With seven hundred thousand people!",[("Not",.15,73.58)]),
("f25","M",.15,"India eats China! Fifty-three against forty-seven.",[("eats",.15,77.475)]),
("scene","w3"),
("f26","M",.50,"India wins round three! Two to zero for Math.",[]),
# ---------------------------------------------------------------- round four: money
("scene","i4"),
("g1","M",.40,"Round four: money! The more a country earns, the heavier it is. And the United States earns more than the poorest one hundred eighty-one countries together.",[]),
("g2","G",.10,"Then I take the United States!",[]),
("g3","M",.10,"Me, too. They win every second battle.",[]),
("g4","G",.10,"We agree? That's scary.",[]),
("g5","G",.20,"Three! Two! One! Eat!",[]),
("scene","b4"),("V",1.),
("h1","M",.10,"Germany: gone! Japan: gone! India: gone!",[("gone",.10,1.71),("gone",.10,3.94),("gone",.10,4.34)]),
("h2","G",.15,"And Italy?",[]),
("h3","M",.05,"Still alive.",[]),
("h4","G",.05,"Yes!",[]),
("h5","M",.20,"China eats the United Kingdom, our winner from round one.",[("eats",.15,8.13)]),
("h6","M",.15,"And already, two countries own more than sixty percent of everything.",[]),
("h7","M",.45,"By the way, this really happened. Four and a half billion years ago, a ring of dust and rocks was flying around our sun. And the big ones ate the small ones, until only eight planets were left. Even our Moon is probably made of leftovers.",[]),
("h8","G",.20,"Italy eats the Netherlands! Go, Italy!",[("eats",.15,27.07)]),
("V",1.3),
("h9","M",.20,"Russia eats Italy.",[("eats",.15,33.63)]),
("h10","G",.45,"I hate this game.",[]),
("h11","M",.20,"China eats Russia, and takes the lead! The United States eats France, and takes it back!",[("eats",.15,37.78),("eats",.15,38.49)]),
("V",1.),
("h12","G",.40,"I know this one! The one in the middle is Indonesia! If we get it, we win!",[]),
("h13","M",.10,"Did you just calculate?",[]),
("h14","G",.05,"I did not!",[]),
("h15","M",.15,"The United States eats Indonesia!",[("eats",.15,49.69)]),
("h16","G",.05,"Yes! I'm a genius!",[]),
("V",1.9),
("h17","M",.30,"Now only one thing could stop the United States: falling into the sun.",[]),
("h18","G",.10,"Does that happen?",[]),
("h19","M",.05,"Sometimes. But not today. The United States eats China!",[("eats",.15,75.86)]),
("scene","w4"),
("h20","M",.50,"The United States wins round four! One point for both of us. Three to one.",[]),
# ---------------------------------------------------------------- round five: upside down
("scene","i5"),
("i1","M",.40,"Last round: upside down! The smallest country gets the land of the biggest. So now, Vatican City is as heavy as Russia. And Russia is just a crumb.",[]),
("i2","G",.15,"I take Italy.",[]),
("i3","M",.10,"Italy? Vatican City is three hundred times heavier!",[]),
("i4","G",.10,"I have a feeling.",[]),
("i5","M",.10,"Fine. If Italy wins this, you win the whole game.",[]),
("i6","G",.20,"Three! Two! One! Eat!",[]),
("scene","b5"),("V",1.),
("j1","G",.15,"Luxembourg is gone! Finally!",[("gone",.05,2.43)]),
("j2","M",.25,"And look at Tuvalu! In real life, it has fewer than ten thousand people. Here, it eats San Marino!",[("San Marino",.0,11.6)]),
("j3","M",.20,"And Liechtenstein!",[("Liech",.0,15.3)]),
("j4","M",.20,"And the Marshall Islands! Twenty-eight percent!",[("Marshall",.1,18.6)]),
("j5","G",.20,"How's Italy doing?",[]),
("j6","M",.05,"It hasn't eaten anybody.",[]),
("j7","G",.05,"It's waiting.",[]),
("V",1.25),
("j8","M",.20,"Vatican City eats Nauru.",[("eats",.15,26.8)]),
("j9","M",.20,"And Antigua and Barbuda! Forty-three percent!",[("Antigua",.1,36.7)]),
("j10","M",.20,"Tuvalu eats Monaco.",[("eats",.15,42.7)]),
("j11","M",.20,"And Vatican City eats... Tuvalu! Eighty-four percent!",[("Tuvalu",.0,48.2)]),
("j12","M",.30,"And that's it. Nobody can stop Vatican City now.",[]),
("j13","G",.15,"And Italy?",[]),
("j14","M",.05,"Zero point zero four percent.",[]),
("j15","G",.10,"It's waiting.",[]),
("V",1.7),
("j16","M",.25,"Five left.",[("Five",.0,65.5)]),
("j17","M",.20,"Switzerland: gone. Botswana: gone.",[("gone",.1,73.3),("gone",.1,74.1)]),
("j18","M",.20,"Tajikistan: gone.",[("gone",.1,82.93)]),
("j19","M",.25,"Two left. In real life, Vatican City lies inside of Italy. And in a moment, Italy is going to be inside of Vatican City.",[]),
("j20","M",.25,"It's getting closer... and closer...",[]),
("j21","G",.10,"Closer to what?",[]),
("j22","M",.10,"To the sun! Oh no!",[("Oh",.15,87.325)]),("WAIT",1.1),
("j23","G",.0,"Italy! Italy wins! Pizza for everybody!",[]),
("scene","w5"),
("j24","M",.50,"It never ate a single planet.",[]),
("j25","G",.10,"Never argue with your gut!",[]),
]
LAST=[      # needs the numbers of all battles: see numbers()
("scene","end"),
("k1","M",.60,"Okay. Stop. I have to tell you something. I picked that battle.",[]),
("k2","M",.25,"I played round five ten thousand times. Italy won {IT5}. And I showed you one of those.",[]),
("k3","G",.25,"So... I'm not a genius?",[]),
("k4","M",.20,"If you only show one battle, you can make anybody win. So next time somebody shows you one amazing example, ask: how many did you try?",[]),
("k5","M",.50,"So here are all of them. Fifty thousand battles! Number five: {N5}. Number four: {N4}. Number three: {N3}. Number two: {N2}. And the champion of all battles: {N1}!",[]),
("k6","G",.30,"And Italy?",[]),
("k7","M",.10,"{IT} wins.",[]),
("k8","G",.05,"I'll take it!",[]),
("k9","M",.25,"Nobody came away with nothing. Every single country won at least {LEAST} times. Yours, too. Here's the list. Find your country, and tell me your number!",[]),
("WAIT",7.5)]
def numbers():
    """words for the numbers that come out of all battles (stats.json)"""
    return json.load(open(D+"/stats.json"))["words"]
def seq():
    if not os.path.exists(D+"/stats.json"): return SEQ+[("WAIT",1.)]
    w=numbers(); return SEQ+[(e[0],e[1],e[2],e[3].format(**w),e[4]) if len(e)==5 else e for e in LAST]
def lines(v=None): return [e for e in seq() if len(e)==5 and (v is None or e[1]==v)]
def rec(k,ext="mp3"):
    """recording of a line; while it is being made, a silent stand-in (only for trying pictures)"""
    f=f"{D}/audio/{k}"; return f"{f}.{ext}" if os.path.exists(f+".json") and os.path.exists(f+".mp3") else f"/tmp/claude-0/s/791909806012/scratchpad/work/x06/fake/{k}.{ext}"
def load(k): return json.load(open(rec(k,"json")))
def clockof(k): j=load(k); return "".join(j["characters"]),j["character_start_times_seconds"],j["character_end_times_seconds"]
def build(dur):
    """start of every line, scenes, and for every battle the knots (film time, battle time)"""
    t=0.; AT={}; SC=[]; KN={}; rn=None; v=1.
    for e in seq():
        if e[0]=="scene":
            if rn: KN[rn].append([t+1.1,KN[rn][-1][1]+(t+1.1-KN[rn][-1][0])*1.]); rn=None
            t=math.ceil(t/BAR-1e-6)*BAR if e[1][0]=="i" or e[1]=="end" else t; t=round(t*60)/60; SC.append((e[1],t))
            if e[1][0]=="b": rn="r"+e[1][1]; KN[rn]=[[t,0.]]; v=1.
        elif e[0]=="WAIT": t+=e[1]
        elif e[0]=="V": v=e[1]
        elif e[0]=="TO": F,S=KN[rn][-1]; KN[rn].append([F+(e[1]-S)/v,e[1]]); t=max(t,KN[rn][-1][0]+e[2])
        else:
            k,_,gap,tx,an=e; a=t+gap
            if tx.endswith(" Eat!"): X,T0,_=clockof(k); p=T0[X.index("Eat")]; a=math.ceil((a+p)/(BAR/2)-1e-6)*(BAR/2)-p
            if an:
                X,T0,_=clockof(k); p0=0; pos=[]
                for ph,off,sm in an: i=X.index(ph,p0); p0=i+1; pos.append((T0[i]+off,sm))
                F,S=KN[rn][-1]; want=F+(pos[0][1]-S)/v-pos[0][0]
                if want>a: a=want
                for p,sm in pos: KN[rn].append([a+p,sm])
            AT[k]=round(a,3); t=a+dur[k]
    t=round(t*30)/30; return dict(AT=AT,DUR=dur,SHOTS=[(n,a,b) for (n,a),b in zip(SC,[a for _,a in SC[1:]]+[t])],END=t,KNOTS=KN)
if __name__=="__main__":
    m=sys.argv[1]
    if m=="script":      # one folder per voice for tts_local.py
        for v in "MG": o=f"{sys.argv[2]}/{v}"; os.makedirs(o,exist_ok=True); json.dump([[e[0],e[3]] for e in lines(v)],open(o+"/script.json","w"),indent=0,ensure_ascii=False); subprocess.check_call(["cp",D+"/say.json",o+"/say.json"])
        json.dump([[e[0],e[3]] for e in lines()],open(D+"/script.json","w"),indent=0,ensure_ascii=False); print(len(lines("M")),"lines Math",len(lines("G")),"lines Gut;",sum(len(e[3].split()) for e in lines()),"words")
    elif m=="times":
        json.dump([[e[0],e[3]] for e in lines()],open(D+"/script.json","w"),indent=0,ensure_ascii=False); dur={e[0]:round(float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",rec(e[0])])),3) for e in lines()}; print("stand-ins:",sum("/fake/" in rec(e[0]) for e in lines()))
        T=build(dur); json.dump(T,open(D+"/times.json","w")); print("total",round(T["END"],1)); [print(n,round(a,1),round(b-a,1)) for n,a,b in T["SHOTS"]]
        for k,K in T["KNOTS"].items(): print(k," ".join(f"{s1:.1f}({(s1-s0)/max(f1-f0,1e-6):.2f})" for (f0,s0),(f1,s1) in zip(K,K[1:])))
