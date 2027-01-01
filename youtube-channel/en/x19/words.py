"""x19, the words and the clock. M = Math (af_heart), G = Gut (am_fenrir); every crowd has a voice of its own: U our own tiny channel, H captain of the ship, E teacher, K stadium speaker, Y singer, T voice of the station, V a kid with a game, J the city, B the playground, W the biggest channel, L the sponge; X the Vatican.
SEQ: ("scene",name) | ("ST",picture from here on) | (key, voice, pause before, text) | ("ASK",seconds to think) | ("WAIT",s) | ("EAT",name): the next countries are eaten, one for every note of TUNE[name] | ("BONK",country): it is too big
python3 words.py script OUTDIR | tunes | times"""
import json,os,sys,math,subprocess; D=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); BAR=1.6
def run(tx,o=0):
    """a melody: "A3:1" = note and beats, notes without a number last as long as the one before"""
    N=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11); b=0.; L=[]; d=.5
    for w in tx.split():
        if w=="|": continue
        n,_,q=w.partition(":"); d=float(q) if q else d
        if n!="-": m=N[n[0]]+n.count("#")-n[1:].count("b")+12*(int(n[-1])+1)+o; L.append((round(b,4),m))
        b+=d
    return L,b
BUZZ="E5:.25 D#5 D5 C#5 D5 C#5 C5 B4 C5 B4 Bb4 A4 G#4 G4 F#4 F4 E4 F4 E4 D#4 E4 F4 E4 D#4 E4 F4 F#4 G4 G#4 G4 F#4 F4 F#4 G4 G#4 A4 Bb4 A4 G#4 G4 F#4 F4 F#4 G4 G#4 A4 Bb4 B4 C5 C#5 C5 B4 C5 C#5 C5 B4 C5 C#5 D5 D#5 E5 D#5 D5 C#5 D5 C#5 C5 B4 Bb4 A4 G#4 A4:1"
CUCA="C4:.25 C4 C4 F4:.75 A4:.5 C4:.25 C4 C4 F4:.75 A4:1.25 F4:.75 F4:.25 E4 E4 D4 D4 C4:1.25 C4:.25 C4 C4 E4:.75 G4:.5 C4:.25 C4 C4 E4:.75 G4:1.25 C5:.75 D5:.25 C5 Bb4 G4 F4:1"
#      name: (beats per minute, melody) - one note for every country; all melodies are free for everybody
TUNE=dict(hook=(132,"A3:.5 B3 C4 D4 E4 C4 E4:1 D#4:.5 B3 D#4:1 D4:.5 Bb3 D4:1 A3:.5 B3 C4 D4 E4 C4 E4:1 A4:1"),    # In the Hall of the Mountain King (Grieg, 1875)
r2=(96,"E4:1 C4:1"),                                                                                           # the horn of the ship
r3=(132,"C4:.5 C4 G4 G4 A4 A4 G4:1"),                                                                          # the alphabet song (18th century)
r4=(150,"C4:1 C5:.5 A4 G4 E4 G4:1 D4:1"),                                                                      # Take Me Out to the Ball Game (1908)
r5=(112,CUCA),                                                                                                 # La Cucaracha (traditional)
r6=(150,"A4:.5 A4 B4:1 A4:.5 A4 B4:1 A4:.5 B4 C5 B4 A4 B4:.25 A4 F4:1 E4:.5 C4:1"),                             # Sakura (traditional, Japan)
r7=(132,BUZZ),                                                                                                 # Flight of the Bumblebee (Rimsky-Korsakov, 1900)
r8=(160,"C4:.67 C4:.33 D4:.67 D4:.33 E4:.33 G4:.34 E4:.33 C4:1 C4:.67 C4:.33 D4:.67 D4:.33 E4:.33 G4:.34 E4:.33 C4:1 A4:1 D4:.67 F4:.33 E4:1 C4:1"),      # Pop Goes the Weasel (1853)
r9=(126,"B3:.25 A3 G#3 A3 C4:1 D4:.25 C4 B3 C4 E4:1 F4:.25 E4 D#4 E4 B4 A4 G#4 A4 B4 A4 G#4 A4 C5:1 A4:.5 C5:.5 B4:.5 A4 G4 A4:1"),      # Turkish March (Mozart, 1783)
r10a=(108,"G4:.5 G4 G4 Eb4:1.5"), r10b=(108,"F4:1 D4:1.5"),                                                    # the Fifth (Beethoven, 1808)
r11=(160,"B4:1 C5:1"))                                                                                         # "two bits", the end of Shave and a Haircut (1899); KNOCK are its first five notes
KNOCK="C5:1 G4:.5 G4 A4:1 G4:1 -:1"
SEQ=[
("scene","open"),("ST","hook"),("WAIT",.20),
("a1","G",.0,"This YouTube channel has more subscribers than the United States has people!"),
("a2","M",.10,"So it eats the United States."),
("ST","title"),
("a3","M",.35,"Here's the rule. If one crowd is bigger than your whole country, your country gets eaten."),
("a4","M",.25,"Eleven rounds. Every round, a bigger crowd comes. Who survives?"),
# ------------------------------------------------------------------ the row
("scene","line"),("ST","line"),
("b1","M",.30,"We turned all one hundred ninety-five countries into balls. More people, bigger ball."),
("b2","M",.25,"So Mongolia gets tiny, and Bangladesh is bigger than Russia!"),
("b3","G",.25,"Find your country, and say it out loud! I take Iceland!"),("WAIT",1.6),
# ------------------------------------------------------------------ 1
("scene","r1"),("ST","c1"),
("c1","M",.45,"Round one. One tiny channel! It's ours. On January first, Gut versus Math had three subscribers."),
("c2","U",.20,"I'm so hungry!"),("BONK","va"),
("c3","G",.10,"It can't even eat the Vatican!"),
("c4","M",.15,"The Vatican has five hundred seventeen people. We need a few more subscribers."),
# ------------------------------------------------------------------ 2
("scene","r2"),("ST","c2"),
("d1","M",.45,"Round two. One ship! With the crew, nine thousand nine hundred fifty people can sleep on it."),
("d2","H",.20,"All aboard!"),("EAT","r2"),
("d3","G",.15,"It ate the Vatican, Tuvalu, and our channel!"),
("d4","M",.15,"Everybody in Tuvalu fits on this ship. And five hundred beds are still free."),
# ------------------------------------------------------------------ 3
("scene","r3"),("ST","c3"),
("e1","M",.45,"Round three. One school! It's in India, and it has sixty-one thousand students."),
("e2","E",.20,"Good morning, class! Who is missing?"),("EAT","r3"),
("e3","G",.15,"Monaco is gone! Liechtenstein is gone! And I didn't do my homework!"),
# ------------------------------------------------------------------ 4
("scene","r4"),("ST","c4"),
("f1","M",.45,"Round four. One stadium! It has one hundred thirty-two thousand seats."),
("f2","K",.20,"Ladies and gentlemen, please take your seats!"),("EAT","r4"),
("f3","M",.15,"Andorra, Tonga, Grenada: each of them fits into this stadium. The whole country!"),("BONK","sc"),
("f4","M",.10,"The Seychelles are saved. Three thousand people would have no seat."),
# ------------------------------------------------------------------ 5
("scene","r5"),("ST","c5"),
("g1","M",.45,"Round five. One concert! Lady Gaga sang on a beach in Rio, and two point one million people came."),
("g2","Y",.20,"Make some noise, Iceland!"),("EAT","r5"),
("g3","G",.15,"Iceland! No! It ate thirty-three countries!"),
("g4","M",.15,"Iceland would fit into that concert five times."),("BONK","si"),
("g5","M",.10,"Slovenia is saved. One more song, and it's gone."),
("g6","G",.20,"Okay, new country. Mongolia! It's huge!"),
# ------------------------------------------------------------------ 6
("scene","r6"),("ST","c6"),
("h1","M",.45,"Round six. One train station! Shinjuku, in Tokyo. In twenty eighteen, three point six million people used it. Every single day."),
("h2","T",.55,"The doors are closing. Mind your flags."),("EAT","r6"),
("h3","G",.15,"Mongolia!"),
("h4","M",.12,"Mongolia is huge, but it's almost empty."),
("h5","G",.20,"Then I take Australia!"),
# ------------------------------------------------------------------ 7
("scene","quiz"),("ST","quiz"),
("i1","M",.45,"Round seven is only one video game. How many countries can one game eat? A: two. B: twenty-two. Or C: seventy-two?"),("ASK",3.2),
("ST","c7"),
("j1","M",.10,"C! Seventy-two! On one Saturday, almost twenty-six million people played it. At the same moment!"),
("j2","V",.35,"Mom! I can't pause it!"),("EAT","r7"),
("j3","G",.20,"Sweden! Portugal! Greece! Deleted by a game about silly monsters!"),("BONK","ml"),
("j4","M",.10,"Mali is saved! Sixty-four thousand more players, and it would be gone."),
# ------------------------------------------------------------------ 8
("scene","r8"),("ST","c8"),
("k1","M",.45,"Round eight. One city! Jakarta, in Indonesia. Forty-two million people live in and around it."),
("k2","J",.20,"Beep, beep! Coming through!"),("EAT","r8"),
("k3","G",.15,"Australia! And Canada!"),
("k4","M",.15,"One city has more people than all of Canada."),
("k5","G",.20,"Okay. Russia! Nobody eats Russia!"),
# ------------------------------------------------------------------ 9
("scene","r9"),("ST","c9"),
("l1","M",.45,"Round nine. One playground! Roblox. In the summer of twenty twenty-five, one hundred fifty-one million people played there. Every day."),
("l2","B",.20,"Wanna play?"),("EAT","r9"),
("l3","G",.15,"It ate Russia! The biggest country on Earth!"),
("l4","M",.15,"The biggest on the map. But not the biggest crowd."),
# ------------------------------------------------------------------ eight left
("scene","vote"),("ST","vote"),
("m1","M",.45,"Only eight countries are left. Which one will be the last one? Choose now!"),("ASK",3.2),
("m2","G",.10,"The United States!"),
# ------------------------------------------------------------------ 10
("scene","r10"),("ST","c10"),
("n1","M",.45,"Round ten. One YouTube channel! MrBeast. Five hundred thirty-three million subscribers."),
("n2","W",.20,"I'm just like your channel. Only a little bigger."),("EAT","r10a"),
("n3","G",.10,"Stop! Not the United States!"),("EAT","r10b"),
("n4","M",.15,"If all its subscribers were one country, it would be the third biggest on Earth."),
("n5","G",.20,"But China and India are too big for everybody! They win!"),("WAIT",1.1),
("n6","M",.10,"Wait. I said eleven rounds."),
# ------------------------------------------------------------------ 11
("scene","last"),("ST","hello"),
("o1","L",.90,"Hi! I live in your kitchen."),
("o2","G",.25,"An old sponge? But that's only one!"),
("ST","germs"),
("o3","M",.25,"One sponge. But look closer! Scientists counted the bacteria in used kitchen sponges. In a piece as small as your fingertip, there can be fifty-four billion."),
("o4","M",.25,"That's six times as many as all people on Earth."),
("ST","duel"),
("o5","L",.30,"We're a big family."),("WAIT",1.42),("EAT","r11"),
("ST","zero"),
("o6","G",.35,"China! India! Nobody is left!"),
# ------------------------------------------------------------------ inside
("scene","inside"),("ST","dark"),
("p1","X",.60,"Hello? Is anybody there?"),
("p2","G",.20,"Who said that?"),
("p3","M",.20,"It comes from inside. Let's look!"),
("ST","zoom"),("WAIT",8.4),
("ST","belly"),
("p4","X",.10,"Down here! We're all alive!"),
("p5","U",.25,"And I'm still hungry!"),
("ST","bite"),
("q1","M",.30,"Our channel still wants to eat the Vatican. For that, it needs more than five hundred seventeen subscribers."),
("q2","G",.20,"So you decide! Subscribe, and we eat it!"),
("q3","X",.20,"Please don't subscribe!"),("WAIT",.5),
# ------------------------------------------------------------------ the end
("scene","end"),("ST","table"),
("s1","M",.45,"Here is who ate every country. Find yours!"),("WAIT",5.5),
("ST","bye"),
("s2","M",.35,"Who ate your country? And which crowd should come next time? Tell us in the comments!"),
("s3","U",.20,"One subscriber is one bite!"),("WAIT",1.5)]
VO="MGUHEKYTVJBWLX"
LINE={e[0]:e for e in SEQ if len(e)==4}
def lines_(): return [(e[0],e[3]) for e in SEQ if len(e)==4]
def lines(v=None): return [e for e in SEQ if len(e)==4 and (v is None or e[1]==v)]
def rec(k,ext="mp3"):
    f=f"{D}/audio/{k}"; return f"{f}.{ext}" if os.path.exists(f+".json") and os.path.exists(f+".mp3") else f"{WD}/x19/fake/{k}.{ext}"
def load(k): return json.load(open(rec(k,"json")))
def clockof(k): j=load(k); return "".join(j["characters"]),j["character_start_times_seconds"],j["character_end_times_seconds"]
def notes(n):
    """[(seconds after the start, midi note)], length in seconds"""
    bpm,tx=TUNE[n]; L,b=run(tx); q=60/bpm; return [(a*q,m) for a,m in L],b*q
def knock(): bpm,_=TUNE["r11"]; L,b=run(KNOCK); q=60/bpm; return [(a*q,m) for a,m in L],b*q
def build(dur):
    """AT start of every line, SHOTS scenes, ST pictures (name, scene, from, to), ASK countdowns, EAT name: (from, to, [second of every bite]), BONK country: second of the blow"""
    t=0.; AT={}; SC=[]; ST=[]; ASK=[]; EA={}; BO={}; pend=[]
    def flush(a):
        for n in pend: ST.append([n,SC[-1][0],round(a,3)])
        pend.clear()
    for e in SEQ:
        if e[0]=="scene": t=math.ceil((t+.10)/BAR-1e-6)*BAR if e[1]!="open" else 0.; t=round(t*60)/60; SC.append((e[1],t))
        elif e[0]=="ST": pend.append(e[1])
        elif e[0]=="WAIT": flush(SC[-1][1] if t==SC[-1][1] else t); t+=e[1]
        elif e[0]=="EAT": L,b=notes(e[1]); a=t+.55; EA[e[1]]=(round(t+.10,3),round(a+b,3),[round(a+q,4) for q,_ in L]); t=a+b
        elif e[0]=="BONK": BO[e[1]]=round(t+.34,3); t+=.80
        elif e[0]=="ASK": ASK.append((SC[-1][0],round(t+.10,3),round(t+.10+e[1],3))); t+=e[1]+.20
        else: k,_,gap,_=e; a=t+gap; flush(SC[-1][1] if t==SC[-1][1] else max(t,a-.16)); AT[k]=round(a,3); t=a+dur[k]
    t=round(t*30)/30; E=[a for _,a in SC[1:]]+[t]; S2=[x[2] for x in ST[1:]]+[t]
    return dict(AT=AT,DUR=dur,SHOTS=[(n,a,b) for (n,a),b in zip(SC,E)],ST=[(*x,b) for x,b in zip(ST,S2)],ASK=ASK,EAT=EA,BONK=BO,END=t)
if __name__=="__main__":
    m=sys.argv[1]
    if m=="script":
        for v in VO: o=f"{sys.argv[2]}/{v}"; os.makedirs(o,exist_ok=True); json.dump([[e[0],e[3]] for e in lines(v)],open(o+"/script.json","w"),indent=0,ensure_ascii=False); subprocess.check_call(["cp",D+"/say.json",o+"/say.json"])
        json.dump([[e[0],e[3]] for e in lines()],open(D+"/script.json","w"),indent=0,ensure_ascii=False); print({v:len(lines(v)) for v in VO},sum(len(e[3].split()) for e in lines()),"words")
    elif m=="tunes":
        import data19 as D18; n=dict(r1=0,r10=sum(len(run(TUNE[k][1])[0]) for k in("r10a","r10b")))
        for i,e in enumerate(D18.MEAL): k=f"r{i+1}"; have=n[k] if k in n else len(run(TUNE[k][1])[0]); print(k,"countries",len(e),"notes",have,"OK" if have==len(e) else "WRONG","" if k in("r1","r10") else f"{notes(k)[1]:.1f} s")
    elif m=="times":
        dur={e[0]:round(float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",rec(e[0])])),3) for e in lines()}; print("stand-ins:",sum("/fake/" in rec(e[0]) for e in lines())); T=build(dur); json.dump(T,open(D+"/times.json","w")); print("total",round(T["END"],1)); print(" ".join(f"{n}@{a:.1f}+{b-a:.1f}" for n,a,b in T["SHOTS"])); print(" ".join(f"{s}:{n}@{a:.1f}" for n,s,a,_ in T["ST"]))
