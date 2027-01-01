"""x13, the words and the clock. Three voices: M = Math (af_heart), G = Gut (am_fenrir), B = Bob, the black hole (am_onyx, lowered).
SEQ: ("scene",name) | ("ST",picture from here on) | (key, voice, pause before, text) | ("ASK",seconds to think) | ("WAIT",s)
     ("GO",room,key,words): the doors of that room open when these words are said | ("SLOW",room,s0,s1,v): between s0 and s1 (seconds after GO) the marbles run v times as fast | ("TILL",room,s): wait until the race is that far
python3 words.py script OUTDIR | times"""
import json,os,sys,math,subprocess; D=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); BAR=1.8
F_=json.load(open(D+"/luck.json")) if os.path.exists(D+"/luck.json") else dict(zero="Seventy-two",most="three",champ="Ghana",champw="seventy-four",half="Peru",halfn="one hundred twelve",bob="one hundred")
SEQ=[
("scene","open"),("ST","rain"),
("o1","M",.30,"One hundred ninety-five countries. And one hungry black hole."),
("ST","tower"),
("o2","M",.20,"Seven levels. Only one marble gets out."),
("ST","boss"),
("o3","B",.25,"I skipped breakfast."),
("ST","find"),
("o4","G",.25,"Quick! Find your flag!"),
("o5","M",.20,"And if your country gets eaten, don't leave! At the end, you'll see how often it wins in ten thousand races."),("WAIT",.2),
# ------------------------------------------------------------------ level 1
("scene","bell"),("ST","bell"),
("a1","M",.55,"Level one: the bell. Everybody falls through the pins into one of eleven boxes. The fullest box gets eaten."),
("a2","M",.25,"So where don't you want to land? At the edge, or in the middle?"),
("ASK",2.4),
("a3","G",.15,"I'm with Canada! Three, two, one, go!"),("GO","1","a3","go!"),("SLOW","1",2.5,13.5,1.2),
("TILL","1",1.6),
("a4","M",.0,"Left or right, at every pin. Nobody can steer. It's pure luck."),
("TILL","1",8.0),
("a5","M",.0,"See? The edges stay empty. Almost everybody ends up near the middle."),
("TILL","1",13.6),
("a6","G",.0,"Two boxes, neck and neck! Thirty-eight to thirty-eight!"),
("TILL","1",17.0),
("a7","M",.0,"Box number five takes the lead! Forty-five countries!"),
("TILL","1",19.9),
("ST","belleat"),
("a8","B",.15,"Breakfast!"),
("a9","M",1.0,"Bangladesh. Mexico. Nigeria. Vietnam. South Korea."),
("a10","G",.15,"And Canada!"),
("ST","ways"),
("a11","M",.35,"There's only one way to the edge: you have to bounce the same way every single time. But there are seventy ways to the middle."),("WAIT",.5),
# ------------------------------------------------------------------ level 2
("scene","drum"),("ST","drum"),
("b1","M",.55,"Level two: the drum. It has only one hole. When one hundred ten are out, the door shuts."),
("b2","G",.15,"Okay, I'm with Australia now. Go!"),("GO","2","b2","Go!"),("SLOW","2",5.,21.,1.25),
("TILL","2",3.0),
("b3","M",.0,"France is the first one out! Congo and Indonesia are right behind."),
("TILL","2",10.0),
("b4","M",.0,"Fifty are out. You just have to be in the right place when the hole comes around."),
("TILL","2",16.5),
("b5","G",.0,"Come on, Australia! The hole is right there!"),
("TILL","2",22.4),
("b6","M",.0,"Only ten places left!"),
("TILL","2",24.3),
("b7","M",.0,"Mali! Micronesia! And the door is shut!"),
("ST","drumeat"),
("b8","B",.5,"Lunch!"),
("b9","M",1.0,"Egypt. Argentina. The Philippines. The UK."),
("b10","G",.15,"And Australia!"),("WAIT",.5),
# ------------------------------------------------------------------ level 3
("scene","belts"),("ST","belts"),
("c1","M",.55,"Level three: the belts. No rules this time. Just run."),
("c2","G",.20,"Run? From what?"),
("c3","B",.45,"From me."),("GO","3","c3","me"),("SLOW","3",1.5,11.,1.25),
("TILL","3",1.0),
("c4","G",.0,"Run, Brazil! Run!"),
("TILL","3",5.0),
("c5","M",.0,"Four conveyor belts, three windmills, and way too many marbles."),
("TILL","3",11.3),
("c6","M",.0,"Austria is out! Uganda! Togo!"),
("TILL","3",14.5),
("c7","M",.0,"Here he comes! France! Italy! Spain!"),
("TILL","3",17.1),
("c8","G",.0,"Brazil! No!"),
("TILL","3",18.9),
("c9","M",.0,"And he grows! Real black holes do that, too."),
("TILL","3",22.9),
("c10","G",.0,"Not India!"),
("TILL","3",24.5),
("c11","M",.0,"Pakistan!"),
("TILL","3",25.7),
("c12","M",.0,"Twice the mass, twice the size."),
("TILL","3",28.5),
("c13","M",.0,"The Emirates get out in the very last second! And Russia doesn't."),
("ST","beltseat"),
("c14","M",.35,"Forty more are gone. Seventy countries are left."),("WAIT",.6),
# ------------------------------------------------------------------ level 4
("scene","scale"),("ST","scale"),
("d1","M",.55,"Level four: the scale. Left or right. The heavier side gets eaten."),
("d2","G",.15,"China! You can do it! Go!"),("GO","4","d2","Go!"),("SLOW","4",16.6,21.7,.55),
("TILL","4",2.2),
("d3","M",.0,"All marbles weigh the same. So all that counts is how many there are on your side."),
("TILL","4",8.0),
("d3b","G",.0,"I can't watch!"),
("TILL","4",11.7),
("d4","M",.0,"Twenty-five to twenty-five!"),
("TILL","4",14.6),
("d5","M",.0,"Thirty-two to twenty-nine! Only eight marbles left."),
("TILL","4",17.05),
("d6","M",.0,"Switzerland falls off the scale! Neutral to the end."),
("TILL","4",18.7),
("d7","G",.0,"Right! Right! Right! Why is everybody going right?"),
("TILL","4",21.6),
("ST","scaleeat"),
("d8","M",.10,"The last seven all went right! Now that side is too heavy."),
("d9","B",.2,"Dinner!"),
("d10","M",1.0,"Indonesia. Malaysia. Saudi Arabia. Ukraine."),
("d11","G",.15,"And China!"),("WAIT",.5),
# ------------------------------------------------------------------ level 5
("scene","pin"),("ST","pin"),
("e1","M",.55,"Level five: pinball. The hole is Bob's mouth. When sixteen are gone, it's over."),
("e2","B",.15,"Aah!"),
("e3","G",.20,"Thailand! This is your game! Go!"),("GO","5","e3","Go!"),("SLOW","5",5.2,10.,1.25),
("TILL","5",3.2),
("e4","M",.0,"Togo. Andorra. And Austria! So much for being the first one out."),
("TILL","5",10.3),
("e5","G",.0,"No! Thailand!"),
("TILL","5",15.3),
("e6","M",.0,"Three more to go."),
("TILL","5",17.5),
("e7","M",.0,"Two more."),
("TILL","5",18.9),
("e8","M",.0,"One more!"),
("TILL","5",19.7),
("ST","sixteen"),
("e9","M",.35,"And stop! Sixteen countries are left. The USA, Japan, Türkiye, Colombia, South Africa. And tiny Nauru!"),
("e10","B",.20,"That was only dessert."),("WAIT",.4),
# ------------------------------------------------------------------ level 6
("scene","cups"),("ST","cups"),
("f1","M",.55,"Level six: the cups. Ten cups, and only one marble fits into each of them."),
("f2","G",.15,"Come on, USA! Go!"),("GO","6","f2","Go!"),("SLOW","6",1.4,7.9,.6),
("TILL","6",2.35),
("f3","M",.0,"Mali is in! Greece is in!"),
("TILL","6",4.1),
("f4","M",.0,"Japan! Mauritania!"),
("TILL","6",6.1),
("f5","M",.0,"Türkiye! The Dominican Republic!"),
("TILL","6",7.1),
("f6","G",.0,"Wait. Where's the USA?"),
("f7","B",.35,"In here."),
("ST","cupseat"),
("f8","M",.45,"Six countries are left. And four cups are still empty."),("WAIT",.5),
# ------------------------------------------------------------------ level 7
("scene","final"),("ST","final"),
("g1","M",.55,"The final! It's a long way down, and Bob is right behind them. Only the first one gets out."),
("g2","G",.15,"I'm with Greece! Go!"),("GO","7","g2","Go!"),("SLOW","7",27.5,28.6,.4),
("TILL","7",1.8),
("g3","M",.0,"Japan has the best start."),
("TILL","7",5.2),
("g4","M",.0,"The Dominican Republic takes the lead!"),
("TILL","7",9.4),
("g5","M",.0,"Now it's Greece!"),
("g6","G",.10,"Yes! Go, Greece!"),
("TILL","7",13.0),
("g7","B",.0,"I can smell you."),
("TILL","7",15.8),
("g8","M",.0,"Mali is gone! Türkiye is gone!"),
("TILL","7",18.4),
("g9","M",.0,"These belts run uphill. Greece is in front, but it's close."),
("TILL","7",22.5),
("g10","G",.0,"Greece is going to win this!"),
("TILL","7",24.1),
("g11","M",.0,"No! Japan falls right through the pins!"),
("TILL","7",26.6),
("g12","M",.0,"Japan is going to make it!"),
("TILL","7",28.45),
("ST","win"),
("h1","M",.10,"Japan escapes! One out of one hundred ninety-five."),
("h2","M",.40,"And Bob? He ate one hundred ninety-four countries. Now he doesn't fit through the door."),
("h3","B",.25,"I'm not fat. I'm massive."),("WAIT",.7),
# ------------------------------------------------------------------ the same race again
("scene","again"),("ST","same"),
("i1","G",.50,"So Japan is the best country in the world!"),
("i2","M",.20,"Or the luckiest. All the marbles are exactly the same. Watch this."),
("i3","M",.25,"I run the same race again. Everything is the same. I only move one single marble, by less than the width of an atom."),
("ST","split"),
("i4","M",.35,"At first, you can't see any difference. Then one marble goes left instead of right. It bumps into another one. And a few seconds later, everything is different."),("GO","x","i4","difference"),("SLOW","x",.45,1.6,.30),("SLOW","x",1.6,17.,3.),
("TILL","x",17.),
("ST","chaos"),
("i5","M",.30,"This time, Japan is out in level four. And Burundi wins the race."),
("i6","M",.25,"That's chaos. It's the same reason why nobody can tell you the weather a month from now."),("WAIT",.5),
# ------------------------------------------------------------------ luck
("scene","luck"),("ST","quizl"),
("j1","M",.45,"So let's be fair. One hundred ninety-five countries, one hundred ninety-five races. How many countries never win? A: none. B: about twenty. Or C: more than seventy?"),
("ASK",3.4),
("ST","first195"),
("j2","M",.30,f"C! {F_['zero']} countries don't win a single race."),
("j3","G",.20,f"But some of them win {F_['most']} times! That's not fair!"),
("j4","M",.15,"Luck doesn't take turns."),
("ST","tenk"),
("k1","M",.35,"So let's run ten thousand races. Now everybody wins. About fifty times each."),
("ST","curve"),
("k2","M",.30,"And look at the picture: it's the bell from level one!"),
("k3","M",.25,f"The champion is {F_['champ']}, with {F_['champw']} wins."),
("k4","G",.20,f"I knew it! {F_['champ']} is the best!"),
("k5","M",.20,f"Is it? After the first half, the champion was {F_['half']}. And in the second half, {F_['half']} came in number {F_['halfn']}. That's how you know it was only luck."),
("k6","B",.25,"And me?"),
("k7","M",.15,f"You win when nobody gets out. That's {F_['bob']} times."),
("ST","table"),
("l1","M",.35,"And here's everybody. Pause, and find your country."),("WAIT",8.5),
("ST","last"),
("l2","M",.30,"Write your country in the comments, and I'll tell you which race it won first."),
("l3","G",.20,"And who should chase them next time?"),
("l4","B",.20,"Me. I'm still hungry."),
("l5","M",.20,"Subscribe. We need a bigger door."),("WAIT",1.8)]
LINE={e[0]:e for e in SEQ if len(e)==4 and e[0] not in("GO",)}
def lines(v=None): return [e for e in SEQ if len(e)==4 and e[0]!="GO" and (v is None or e[1]==v)]
def rec(k,ext="mp3"):
    f=f"{D}/audio/{k}"; return f"{f}.{ext}" if os.path.exists(f+".json") and os.path.exists(f+".mp3") else f"{WD}/x13/fake/{k}.{ext}"
def load(k): return json.load(open(rec(k,"json")))
def clockof(k): j=load(k); return "".join(j["characters"]),j["character_start_times_seconds"],j["character_end_times_seconds"]
def film(go,slow,s):
    """film second at which the race is s seconds old (0 = the doors open); slow: [(s0,s1,v)]"""
    if s<=0: return go+s
    t,q=go,0.
    for a,b,v in sorted(slow):
        if s<=a: break
        t+=a-q; z=min(s,b)-a; t+=z/v; q=a+z
    return t+s-q
def race(go,slow,t):
    """how old the race is at film second t"""
    if t<=go: return t-go
    q,T=0.,go
    for a,b,v in sorted(slow):
        if t<=T+a-q: return q+t-T
        T+=a-q; q=a
        if t<=T+(b-a)/v: return q+(t-T)*v
        T+=(b-a)/v; q=b
    return q+t-T
def build(dur,say=True):
    """AT start of every line, SHOTS scenes, ST pictures (name, scene, from, to), ASK countdowns, GO when the doors open, SLOW"""
    t=0.; AT={}; SC=[]; ST=[]; ASK=[]; pend=[]; GO={}; SL={}; note=[]
    for e in SEQ: e[0]=="SLOW" and SL.setdefault(e[1],[]).append(tuple(e[2:]))
    def flush(a):
        for n in pend: ST.append([n,SC[-1][0],round(a,3)])
        pend.clear()
    for e in SEQ:
        if e[0]=="scene": t=math.ceil((t+.10)/BAR-1e-6)*BAR if e[1]!="open" else 0.; t=round(t*60)/60; SC.append((e[1],t))
        elif e[0]=="ST": pend.append(e[1])
        elif e[0]=="WAIT": flush(SC[-1][1] if t==SC[-1][1] else t); t+=e[1]
        elif e[0]=="ASK": ASK.append((SC[-1][0],round(t+.10,3),round(t+.10+e[1],3))); t+=e[1]+.20
        elif e[0]=="GO": X,a,_=clockof(e[2]); GO[e[1]]=round(AT[e[2]]+a[X.index(e[3])],3)
        elif e[0]=="SLOW": pass
        elif e[0]=="TILL": z=film(GO[e[1]],SL.get(e[1],[]),e[2]); note.append((e[1],e[2],round(z-t,2))); t=max(t,z)
        else: k,_,gap,_=e; a=t+gap; flush(SC[-1][1] if t==SC[-1][1] else max(t,a-.16)); AT[k]=round(a,3); t=a+dur[k]
    t=round(t*30)/30; E=[a for _,a in SC[1:]]+[t]; S2=[x[2] for x in ST[1:]]+[t]
    if say: print("room, second, pause before it (negative: the words were too long):"," ".join(f"{a}:{b}:{c:+.1f}" for a,b,c in note))
    return dict(AT=AT,DUR=dur,SHOTS=[(n,a,b) for (n,a),b in zip(SC,E)],ST=[(*x,b) for x,b in zip(ST,S2)],ASK=ASK,END=t,GO=GO,SLOW=SL)
if __name__=="__main__":
    m=sys.argv[1]
    if m=="script":
        for v in "MGB": o=f"{sys.argv[2]}/{v}"; os.makedirs(o,exist_ok=True); json.dump([[e[0],e[3]] for e in lines(v)],open(o+"/script.json","w"),indent=0,ensure_ascii=False); subprocess.check_call(["cp",D+"/say.json",o+"/say.json"])
        json.dump([[e[0],e[3]] for e in lines()],open(D+"/script.json","w"),indent=0,ensure_ascii=False); print({v:len(lines(v)) for v in "MGB"},sum(len(e[3].split()) for e in lines()),"words")
    elif m=="times":
        dur={e[0]:round(float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",rec(e[0])])),3) for e in lines()}; print("stand-ins:",sum("/fake/" in rec(e[0]) for e in lines())); T=build(dur); json.dump(T,open(D+"/times.json","w")); print("total",round(T["END"],1)); print(" ".join(f"{n}@{a:.1f}+{b-a:.1f}" for n,a,b in T["SHOTS"])); print(" ".join(f"{s}:{n}@{a:.1f}" for n,s,a,_ in T["ST"]))
