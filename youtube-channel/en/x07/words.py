"""x07, the words and the clock. Three voices: M = Math (af_heart), G = Gut (am_fenrir), B = Bob, the black hole (am_onyx, lowered).
SEQ: ("scene",name) | ("ST",picture from here on) | (key, voice, pause before, text) | ("ASK",seconds to think) | ("WAIT",s) | ("FED",pause after the last one is eaten)
python3 words.py script OUTDIR | times | check (numbers in the text against rules.py)"""
import json,os,sys,math,subprocess,re; D=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work")
VOICE=dict(M=("af_heart",1.1),G=("am_fenrir",1.1),B=("am_onyx",1.06)); BAR=1.8
RATE=[3.3,3.5,2.0,1.5,2.2,3.4,3.2,1.0,1.0]      # planets a second on the belt, for every rule
RUNIN=1.55                                       # from the start of the belt to the first bite
SEQ=[
("scene","open"),("ST","hungry"),
("o1","B",.45,"I'm hungry."),
("ST","bites"),
("o2","M",.20,"This is Bob. Bob is a black hole. And Bob has nine rules. You have no sea? Eaten. You drive on the left? Eaten. You have a star on your flag? Eaten!"),
("ST","tour"),
("o3","M",.25,"One hundred ninety-five countries. Nine rules. And only one survives. So find your country. Now!"),("WAIT",1.7),
("ST","grid"),
("o4","G",.05,"Switzerland! I'm taking Switzerland! They have chocolate!"),
("o5","M",.15,"That's Gut. He never calculates. I'm Math. And I already know who's going to win. The name is in this envelope."),
("o6","G",.10,"You're bluffing!"),
# ------------------------------------------------------------------ 1 no sea
("scene","r1"),("ST","rule"),
("a1","B",.45,"Rule number one. You have no sea? I eat you!"),
("ST","ask"),
("a2","M",.25,"No beach, no harbor, no ocean. How many countries have no sea at all? A: fourteen. B: twenty-four. Or C: forty-four?"),("ASK",3.0),
("ST","map"),
("a3","M",.0,"C! Forty-four! If you got it, that's one point for you."),
("a4","M",.25,"The biggest one is Kazakhstan. And no, the Caspian Sea doesn't count. It's called a sea, but it's the biggest lake in the world."),
("a5","M",.25,"Bolivia has no sea, but it still has a navy. Five thousand sailors, on lakes and rivers."),
("a6","G",.10,"That's my dream job."),
("ST","belt"),
("a7","B",.15,"Dinner time!"),
("a8","M",.70,"Look at how they fall in. Bob pulls harder on the near side than on the far side. So they get longer, and longer, and longer. It's called spaghettification."),
("a9","G",.10,"You made that up!"),
("a10","M",.05,"I did not. That's the real word."),
("a11","G",.35,"Hey! Switzerland! My chocolate!"),("FED",.50),
("ST","regroup"),
("a12","M",.10,"One hundred fifty-one left. If your country is gone, pick a new one. Like Gut."),
("a13","G",.10,"Japan! I'm taking Japan! They have sushi!"),
# ------------------------------------------------------------------ 2 left
("scene","r2"),("ST","rule"),
("b1","B",.45,"Rule number two. You drive on the left? I eat you!"),
("ST","ask"),
("b2","G",.15,"Nobody drives on the left!"),
("b3","M",.10,"Fifty-four countries do. So how many people live there? A: one in three. B: one in ten. Or C: one in thirty?"),("ASK",3.0),
("ST","map"),
("b4","M",.0,"A! More than one in three! India, Pakistan, Indonesia, the United Kingdom, and Japan."),
("b5","G",.05,"Not Japan!"),
("ST","road"),
("b6","M",.30,"Samoa is really unlucky. Samoans used to drive on the right. Until one Monday in 2009. At six in the morning, the whole country switched to the left. Because cars from Australia and New Zealand are cheaper."),
("b7","G",.10,"So they got cheap cars. And then they got eaten."),
("b8","M",.25,"Sweden did the opposite. On a Sunday in 1967, at five in the morning, everybody moved over to the right. So Sweden survives!"),
("ST","belt"),
("b9","B",.15,"Yum!"),
("b10","G",.90,"Bye-bye, sushi."),
("b11","M",.60,"Australia, South Africa, Ireland, Kenya. Forty-five countries, gone!"),("FED",.50),
("ST","regroup"),
("b12","M",.10,"One hundred six left."),
("b13","G",.05,"Belgium! They have waffles! And fries! And chocolate!"),
# ------------------------------------------------------------------ 3 king
("scene","r3"),("ST","rule"),
("c1","B",.45,"Rule number three. You have a king or a queen? I like fancy food. I eat you!"),
("ST","ask"),
("c2","M",.20,"Sultans, emirs, and princes count, too. Which one of these countries has a king? A: Portugal. B: Canada. Or C: Greece?"),("ASK",3.0),
("ST","crowns"),
("c3","M",.0,"B! Canada! Its king is Charles the Third. He's also the king of the United Kingdom, Australia, Jamaica, and eleven more countries. That's fifteen crowns for one head."),
("c4","G",.10,"Good thing Belgium has no king."),
("c5","M",.10,"Belgium has a king."),
("c6","G",.05,"No!"),
("ST","belt"),
("c7","B",.10,"Your Majesty!"),
("c8","M",.60,"Sweden has a king, too. So it survived for exactly one round."),("FED",.50),
("ST","size"),
("c9","M",.10,"By the way, Bob has eaten one hundred seven planets now. If every one of them was as heavy as our Earth, all of them together would make a black hole that's only two meters wide."),
("c10","G",.10,"Two kilometers?"),
("c11","M",.05,"Two meters. He'd fit in your bathroom."),
("c12","B",.15,"I'm not fat. I'm dense."),
("ST","regroup"),
("c13","M",.20,"Eighty-eight left."),
("c14","G",.05,"Brazil! They have barbecue!"),
# ------------------------------------------------------------------ 4 equator
("scene","r4"),("ST","rule"),
("d1","B",.45,"Rule number four. The equator runs through your country? I like my food hot. I eat you!"),
("ST","ask"),
("d2","M",.20,"True or false? The equator runs through Equatorial Guinea."),("ASK",2.7),
("ST","equator"),
("d3","M",.0,"False! The equator is in its name, but it misses the land. It passes right between the islands. So Equatorial Guinea survives!"),
("d4","M",.25,"Ecuador doesn't. Ecuador is the Spanish word for equator."),
("d5","G",.10,"But Brazil is safe! That's way down south."),
("d6","M",.10,"The equator crosses Brazil at the mouth of the Amazon."),
("d7","G",.05,"Who put that there?"),
("ST","belt"),
("d8","B",.10,"Hot, hot, hot!"),("FED",.50),
("ST","regroup"),
("d9","M",.10,"Only eight countries this time. Eighty left."),
("d10","G",.05,"Italy! Finally! They have pizza!"),
# ------------------------------------------------------------------ 5 euro
("scene","r5"),("ST","rule"),
("e1","B",.45,"Rule number five. You pay with euros? I thought they were made of chocolate. I eat you!"),
("e2","G",.05,"Oh, come on!"),
("ST","ask"),
("e3","M",.15,"Which one of these countries pays with euros, but is not in the European Union? A: Norway. B: Iceland. Or C: Montenegro?"),("ASK",3.0),
("ST","map"),
("e4","M",.0,"C! Montenegro! Nobody invited it. It just started paying with euros."),
("e5","M",.25,"And Bulgaria had really bad timing. It switched to the euro on January first, 2026."),
("ST","belt"),
("e6","B",.10,"Crunchy!"),
("e7","G",.90,"Arrivederci, pizza."),("FED",.50),
("ST","eu"),
("e8","M",.15,"Now look at the European Union. Twenty-seven countries. And only two of them are left: Poland and Romania."),
("ST","regroup"),
("e9","M",.20,"Sixty-seven left."),
("e10","G",.05,"The United States! They have burgers!"),
# ------------------------------------------------------------------ 6 star
("scene","r6"),("ST","rule"),
("f1","B",.45,"Rule number six. You have a star on your flag? I eat stars for breakfast. I eat you, too!"),
("ST","usa"),
("f2","G",.10,"How many stars does the American flag have?"),
("f3","M",.05,"Fifty."),
("f4","G",.10,"Oh no."),
("ST","ask"),
("f5","M",.20,"How many flags in the whole world have a star? A: twenty. B: forty. Or C: seventy?"),("ASK",3.0),
("ST","stars"),
("f6","M",.0,"C! About seventy! That's more than one in three."),
("f7","G",.15,"But Argentina is safe! That's not a star. That's the sun!"),
("f8","M",.10,"And what is the sun?"),
("f9","G",.30,"Oh. A star."),
("f10","M",.10,"So Argentina and Uruguay are gone, too."),
("ST","belt"),
("f11","B",.10,"Sunny side up!"),
("f12","M",.60,"China, the United States, Vietnam, Chile, Cuba. Thirty-four countries!"),
("f13","G",.20,"My burgers!"),("FED",.50),
("ST","regroup"),
("f14","M",.10,"Thirty-three left."),
("f15","G",.05,"South Korea! They have fried chicken!"),
# ------------------------------------------------------------------ 7 the letter A
("scene","r7"),("ST","rule"),
("g1","B",.45,"Rule number seven. There's an A in your name? I'm learning the alphabet. I eat you!"),
("ST","ask"),
("g2","M",.20,"Uh-oh. This one is going to hurt. Of all one hundred ninety-five names, how many have no A at all? A: thirty. B: sixty. Or C: ninety?"),("ASK",3.0),
("ST","names"),
("g3","M",.0,"A! Only thirty!"),
("g4","G",.20,"South Korea is safe! S, O, U, T, H. K, O, R, E..."),
("g5","M",.10,"A."),
("g6","G",.25,"Oh."),
("g7","M",.20,"And Ivory Coast is really unlucky. In French, it's called Côte d'Ivoire. No A! But Bob only speaks English."),
("ST","belt"),
("g8","B",.10,"Alphabet soup!"),
("g9","M",.70,"Poland: gone. Romania: gone. And that was the European Union."),("FED",.50),
("ST","regroup"),
("g10","M",.10,"Only five left! Mexico. Egypt. Yemen. Peru. And Benin."),
("g11","G",.10,"Peru! They have the best fish!"),
# ------------------------------------------------------------------ 8 only stripes
("scene","r8"),("ST","rule"),
("h1","B",.45,"Rule number eight. Your flag has only stripes? Boring! I eat you!"),
("ST","five"),
("h2","M",.20,"Look at the five flags. Only two of them survive. Which two?"),("ASK",3.2),
("h3","M",.0,"Yemen: only stripes. Benin: only stripes. And Peru: only stripes."),
("h4","G",.10,"I'm going to starve."),
("ST","belt"),
("h5","B",.10,"Like candy!"),("FED",.45),
("ST","eagles"),
("h6","M",.15,"Egypt and Mexico are saved by a bird. Both have an eagle on their flag. And Mexico's eagle sits on a cactus and eats a snake."),
("h7","B",.10,"I like that bird."),
("h8","M",.15,"It's an old legend. The Aztecs were looking for a home. And their god told them: build your city where you see an eagle on a cactus, eating a snake. Today, that place is called Mexico City."),
("ST","two"),
("h9","G",.10,"Okay. Egypt! I'm taking Egypt!"),
# ------------------------------------------------------------------ 9 the pyramid
("scene","r9"),("ST","rule"),
("i1","B",.45,"Last rule. Who has the smaller pyramid? I eat you!"),
("i2","G",.05,"Ha! Egypt! Pyramids! I win! I finally win!"),
("ST","ask"),
("i3","M",.15,"Guess first! Where is the biggest pyramid in the world? In Egypt, or in Mexico?"),("ASK",3.4),
("ST","pyramids"),
("i4","M",.0,"The Great Pyramid in Egypt is one hundred thirty-eight meters high. And the pyramid of Cholula, in Mexico, is only sixty-six."),
("i5","G",.05,"I told you!"),
("i6","M",.15,"But it's much, much wider. So let's measure how much is inside. Egypt: two and a half million cubic meters. Mexico: almost four and a half million. It's the biggest pyramid in the world!"),
("i7","G",.10,"Then why have I never seen it?"),
("i8","M",.10,"Because it looks like a hill. It's covered with grass, and there's a church on top."),
("i9","G",.05,"That's cheating!"),
("ST","belt"),
("i10","B",.10,"Bye-bye, Egypt!"),("FED",.10),
("ST","winner"),
("i11","M",.35,"Mexico! Mexico survives the black hole!"),("WAIT",.6),
# ------------------------------------------------------------------ the envelope
("scene","end"),("ST","envelope"),
("k1","G",.50,"Wait. What's in the envelope?"),
("k2","M",.70,"Mexico."),
("k3","G",.25,"How did you know that?"),
("ST","shuffle"),
("k4","M",.15,"Because the order doesn't matter. Watch! I shuffle the first eight rules, and I get Mexico and Egypt. I shuffle again: Mexico and Egypt. Every single time. So Mexico had won before the first bite."),
("ST","power"),
("k5","M",.40,"And now the most important part. I picked the rules. And if you can pick the rules, you can make any country win."),
("k6","M",.20,"You want Nepal? One rule is enough. Your flag is a rectangle? Eaten! You want Qatar? Your name doesn't start with a Q? Eaten!"),
("ST","half"),
("k7","M",.35,"With only eight yes-or-no questions, you can find any country in the world. Because every question can cut the group in half. Ninety-eight. Forty-nine. Twenty-five. Thirteen. Seven. Four. Two. One."),
("ST","gut"),
("k8","G",.35,"And I was wrong every single time?"),
("k9","M",.10,"Nine out of nine. With random picks, that happens only once in forty-six thousand games."),
("k10","G",.10,"So I'm special!"),
("k11","M",.20,"Yes. You are."),
("ST","cta"),
("k12","M",.35,"So how many of my nine questions did you get right? And which rules would make your country win? Write them down in the comments. The best list becomes a new video!"),
("k13","B",.30,"I'm still hungry."),
("k14","G",.15,"Why is he looking at me?"),("WAIT",2.4)]
LINE={e[0]:e for e in SEQ if len(e)==4}
def lines(v=None): return [e for e in SEQ if len(e)==4 and (v is None or e[1]==v)]
def rec(k,ext="mp3"):
    f=f"{D}/audio/{k}"; return f"{f}.{ext}" if os.path.exists(f+".json") and os.path.exists(f+".mp3") else f"{WD}/x07/fake/{k}.{ext}"
def load(k): return json.load(open(rec(k,"json")))
def clockof(k): j=load(k); return "".join(j["characters"]),j["character_start_times_seconds"],j["character_end_times_seconds"]
def build(dur):
    """AT start of every line, SC scenes, ST pictures (name, scene, from, to), ASK countdowns, BELT (round, first bite, last bite)"""
    import rules; t=0.; AT={}; SC=[]; ST=[]; ASK=[]; BE={}; pend=[]
    def flush(a):
        for n in pend: ST.append([n,SC[-1][0],round(a,3)]); n=="belt" and BE.__setitem__(int(SC[-1][0][1]),[round(a+RUNIN,3),round(a+RUNIN+(len(rules.GONE[int(SC[-1][0][1])-1])-1)/RATE[int(SC[-1][0][1])-1],3)])
        pend.clear()
    for e in SEQ:
        if e[0]=="scene": t=math.ceil((t+.10)/BAR-1e-6)*BAR if e[1]!="open" else 0.; t=round(t*60)/60; SC.append((e[1],t))
        elif e[0]=="ST": pend.append(e[1])
        elif e[0]=="WAIT": t+=e[1]
        elif e[0]=="ASK": ASK.append((SC[-1][0],round(t+.10,3),round(t+.10+e[1],3))); t+=e[1]+.20
        elif e[0]=="FED": t=max(t,BE[int(SC[-1][0][1])][1]+.70)+e[1]
        else: k,_,gap,_=e; a=t+gap; flush(SC[-1][1] if t==SC[-1][1] else max(t,a-.16)); AT[k]=round(a,3); t=a+dur[k]
    [ST[i+1].__setitem__(2,round(ST[i+1][2]+1.15,3)) for i in range(len(ST)-1) if ST[i][0]=='ask']      # the answer is shown on the cards first
    t=round(t*30)/30; E=[a for _,a in SC[1:]]+[t]; S2=[x[2] for x in ST[1:]]+[t]
    return dict(AT=AT,DUR=dur,SHOTS=[(n,a,b) for (n,a),b in zip(SC,E)],ST=[(*x,b) for x,b in zip(ST,S2)],ASK=ASK,BELT=BE,END=t)
W_={14:"fourteen",24:"twenty-four",33:"thirty-three",34:"thirty-four",44:"forty-four",45:"forty-five",54:"fifty-four",67:"sixty-seven",80:"eighty",88:"eighty-eight",106:"one hundred six",107:"one hundred seven",151:"one hundred fifty-one"}
def check():
    import rules as R; say=lambda k,w: print("ok " if w.lower() in LINE[k][3].lower() else "WRONG",k,w)
    for k,n in (("a3",len(R.HIT[0])),("a12",R.LEFT[1]),("b3",len(R.HIT[1])),("b11",len(R.GONE[1])),("b12",R.LEFT[2]),("c9",195-R.LEFT[3]),("c13",R.LEFT[3]),("d9",R.LEFT[4]),("e9",R.LEFT[5]),("f12",len(R.GONE[5])),("f14",R.LEFT[6])): say(k,W_[n])
    say("d9","eight countries" if len(R.GONE[3])==8 else "?"); say("g3","thirty" if 195-len(R.HIT[6])==30 else "?"); say("g10","five" if R.LEFT[7]==5 else "?"); p=1.
    for a,b in zip(R.GONE,R.LEFT): p*=len(a)/b
    print("nine wrong picks: 1 in",round(1/p),"| two metres:",round(107*2*2*6.6743e-11*5.9722e24/299792458**2,2)); P=("ch","jp","be","br","it","us","kr","pe","eg"); print("Gut's picks fall in their round:",[R.ROUND[c]==i for i,c in enumerate(P)])
if __name__=="__main__":
    m=sys.argv[1]
    if m=="script":
        for v in "MGB": o=f"{sys.argv[2]}/{v}"; os.makedirs(o,exist_ok=True); json.dump([[e[0],e[3]] for e in lines(v)],open(o+"/script.json","w"),indent=0,ensure_ascii=False); subprocess.check_call(["cp",D+"/say.json",o+"/say.json"])
        json.dump([[e[0],e[3]] for e in lines()],open(D+"/script.json","w"),indent=0,ensure_ascii=False); print({v:len(lines(v)) for v in "MGB"},sum(len(e[3].split()) for e in lines()),"words")
    elif m=="times":
        dur={e[0]:round(float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",rec(e[0])])),3) for e in lines()}; print("stand-ins:",sum("/fake/" in rec(e[0]) for e in lines())); T=build(dur); json.dump(T,open(D+"/times.json","w")); print("total",round(T["END"],1)); [print(n,round(a,1),round(b-a,1)) for n,a,b in T["SHOTS"]]; print(" ".join(f"{s}:{n}@{a:.1f}" for n,s,a,_ in T["ST"])); print(T["BELT"])
    elif m=="check": check()
