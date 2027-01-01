"""The narration and the clock of x05: everybody on Earth gets the same piece of land, so every country becomes as big as its people need.
SEQ as in ../x04/words.py; new: ("F","codes") countries called up as fast as the voice allows. The names come from the recordings of x04.
python3 words.py            script.json with the new lines, for the recording
python3 words.py names DIR  copies the single names (x04/audio, DIR for the ones that were inside a line there)
python3 words.py times      writes the script.json of the film and times.json"""
import json,os,sys,math,shutil,subprocess
D=os.path.dirname(os.path.abspath(__file__)); BEAT=.5
SAYN=dict(mh="The Marshall Islands",mv="The Maldives",sc="The Seychelles",km="The Comoros",gm="The Gambia",bs="The Bahamas",cd="The Democratic Republic of the Congo",cg="The Republic of the Congo",cf="The Central African Republic",do="The Dominican Republic",ph="The Philippines",ae="The United Arab Emirates",gb="The United Kingdom",sb="The Solomon Islands",tr="Turkey",lc="Saint Lucia",vc="Saint Vincent and the Grenadines",kn="Saint Kitts and Nevis",st="São Tomé and Príncipe",ps="Palestine",ci="Ivory Coast",cv="Cape Verde")
SEQ=[("scene","s0"),
("q1",.20,"This is Canada, rolled up into a planet. And this is India."),
("q2",.30,"Canada has three times as much land. But India has thirty-five times as many people."),
("q3",.35,"Is that fair? Let's give everybody on Earth exactly the same piece of land."),
("q4",.90,"Oops. Sorry, Canada."),
("q5",.40,"Now let's do that with all one hundred and ninety-five countries, from the smallest to the biggest."),
("q6",.40,"Guess first. On the map, Russia is number one. Where does it end up now? In third place, in ninth place, or in twenty-fifth?"),("WAIT",1.7),
("scene","sA"),
("a1",.20,"Take all the land of all the countries, and share it among eight billion people. That makes more than two soccer fields for everybody: for you, for your neighbor, and for every single baby."),
("scene","sP"),
("va",.30,"The smallest one is still Vatican City. Fewer than a thousand people live there.",[("The","va"),("there","va")]),
("N","tv nr pw sm mh"),
("mc",.10,"Monaco! From eight hundred meters to fourteen kilometers. Seventeen times as wide, and nobody grows more.",[("Monaco","mc"),("more","mc")]),
("N","li kn dm ad"),
("ag",.10,"Antigua and Barbuda is now as big as Phobos, a moon of Mars.",[("Antigua","ag"),("Phobos","phobos"),("Mars","phobos")]),
("N","vc to fm gd sc ki lc ws st bb vu"),
("is",.10,"Iceland! So much space, so few people. Only a quarter of its width is left.",[("Iceland","is"),("left","is")]),
("N","bs bz bn cv"),
("mv",.10,"The Maldives and Malta. Tiny on the map. Here, they're five times as wide.",[("The","mv"),("Malta","mt"),("wide","mt")]),
("N","me"),
("sr",.10,"Suriname is mostly rainforest, with hardly any people. Also down to a quarter.",[("Suriname","sr"),("quarter","sr")]),
("N","lu bt gy sb km fj dj mu sz ee tt cy tl"),
("bh",.10,"Bahrain! Almost six times as wide.",[("Bahrain","bh"),("wide","bh")]),
("N","mk lv gq si"),
("gw",.10,"And Guinea-Bissau? Before. After. No difference at all.",[("Guinea","gw"),("all","gw")]),
("N","al ls md bw ga gm jm qa lt am na"),
("ba",.10,"Bosnia and Herzegovina has exactly as much land per person as the whole world. It's the most average country on Earth.",[("Bosnia","ba"),("Earth","ba")]),
("N","uy"),
("mn",.10,"Mongolia! Nobody shrinks more. It used to be five times as wide.",[("Mongolia","mn"),("wide","mn")]),
("N","er hr ge pa kw cr mr nz ps sk ie om cf no fi lr lb dk"),
("sg",.10,"And now, one single city: Singapore! Bigger than Denmark, bigger than Finland, bigger than Norway, and bigger than New Zealand.",[("And","dk"),("Singapore","sg"),("New","sg")]),
("s2",.20,"Its new twin is Janus, a moon of Saturn.",[("Its","sg"),("Janus","janus"),("Saturn","janus")]),
("N","sv bg cg rs ni py kg ly tm la tg sl"),
("by",.10,"Belarus and Switzerland. The same number of people, the same planet.",[("Belarus","by"),("Switz","ch"),("planet","ch")]),
("N","at hu"),
("j1",.10,"Careful, traffic jam! Fifteen countries, and every one of them has ten to twelve million people.",[("Careful","il"),("Fifteen","gr"),("people","il")]),
("F","il az gr se pg tj cz cu hn pt ae do jo ht be"),
("N","ss tn bo bi rw bj gn zw kh"),
("nl",.10,"The Netherlands. More than two and a half times as wide. And still not flat.",[("The","nl"),("flat","nl")]),
("N","ec gt sn ro so cl"),
("kz",.10,"Kazakhstan is the ninth-biggest country on the map. Here, it's number sixty-four.",[("Kazakh","kz"),("four","kz")]),
("N","td lk zm mw bf ml sy kp"),
("au",.10,"Australia! A whole continent, and fewer people live there than in Texas.",[("Australia","au"),("fewer","au"),("Texas","tx")]),
("a2",.30,"Please, somebody tell Texas.",[("Please","tx"),("Texas","tx")]),
("N","ne ve np cm ci mg pe gh mz my pl sa uz ma ua ao"),
("ca",.10,"There's Canada! From second place down to place thirty-eight. Even Yemen is bigger now.",[("There","ca"),("thirty","ca"),("Yemen","ye"),("now","ye")]),
("N","af ar iq dz"),
("es",.10,"Spain is now as big as Enceladus, the moon with the hidden ocean.",[("Spain","es"),("Encel","enceladus"),("ocean","enceladus")]),
("N","ug sd kr co mm ke it za"),
("fr",.10,"France and the United Kingdom. A very old rivalry. This time, the United Kingdom wins, by half a million people.",[("France","fr"),("United","gb"),("people","gb")]),
("N","tz th de tr ir vn cd ph eg"),
("jp",.10,"Japan! On the map it looks so small. Here, it's in the top twelve.",[("Japan","jp"),("twelve","jp")]),
("N","mx et"),
("ru",.30,"And here's Russia! The biggest country on the map is only number nine.",[("And","ru"),("nine","ru")]),
("r2",.30,"So if you said ninth place, you win.",[("So","ru"),("win","ru")]),
("bd",.20,"But look who's bigger: Bangladesh! It would fit into Russia more than a hundred times. But it has more people.",[("But","ru"),("Bangla","bd"),("people","bd")]),
("m1",.20,"And from here on, something strange happens: everybody gets a moon.",[("And","bd"),("moon","bd")]),
("br",.20,"Brazil and Tethys, a moon of Saturn.",[("Brazil","br"),("Tethys","tethys"),("Saturn","tethys")]),
("ng",.10,"Nigeria and Dione, also from Saturn.",[("Nigeria","ng"),("Dione","dione"),("Saturn","dione")]),
("pk",.10,"Pakistan and Ariel, a moon of Uranus.",[("Pakistan","pk"),("Ariel","ariel"),("Uranus","ariel")]),
("id",.10,"Indonesia and Charon, the moon of Pluto.",[("Indonesia","id"),("Charon","charon"),("Pluto","charon")]),
("us",.20,"The United States! Number three on the map, and number three here, too.",[("The","us"),("too","us")]),
("c1",.30,"Two are left. Until 2023, China had the most people of all.",[("Two","us"),("China","pluto"),("all","pluto")]),
("cn",.20,"China is as big as Triton, the biggest moon of Neptune.",[("China","cn"),("Triton","triton"),("Neptune","triton")]),
("in",.20,"And number one is India! Almost one and a half billion people, on a world that's bigger than Pluto.",[("And","triton"),("India","in"),("Pluto","in")]),
("m2",.50,"Now look at the counter. After a hundred and eighty-eight countries, we still didn't have half of all people.",[("Now","in"),("people","in")]),
("scene","sZ"),
("m3",.20,"Because the last seven have more people than all the others together."),("WAIT",.9),
("z1",.30,"One more question. What if nobody needed any land? What if all of us just stood on one single ball, with one square meter each?"),
("z2",.20,"Guess first. How wide is that ball? As wide as Europe, as wide as France, or as wide as London?"),("WAIT",1.6),
("z3",.10,"London! Fifty-one kilometers. That's all of us."),
("z4",.40,"You could drive around humanity in two hours."),
("z5",.60,"Did your country grow, or did it shrink? Tell me in the comments."),("WAIT",3.6)]
INSIDE=dict(mv=["mt"],by=["ch"],ca=["ye"],fr=["gb"])      # countries that are called inside a line of another one
def lands(): return {q["c"]:q for q in json.load(open(D+"/lands.json"))}
def said(c): return SAYN.get(c) or lands()[c]["n"]
LINES=[e for e in SEQ if e[0] not in("scene","WAIT","N","F")]; GROUPS=[("N%02d"%i,e[1].split()) for i,e in enumerate(SEQ) if e[0] in("N","F")]
def order():
    """every country has to come exactly once, from small to big"""
    L=lands(); a=[c for e in SEQ for c in (e[1].split() if e[0] in("N","F") else ([e[0]]+INSIDE.get(e[0],[]) if e[0] not in("scene","WAIT") else []))]; n=[c for c in a if c in L]; miss=[c for c in L if c not in n]; two=sorted({c for c in n if n.count(c)>1}); bad=[(x,y) for x,y in zip(n,n[1:]) if L[x]["d"]>L[y]["d"]+1e-9]; return miss,two,bad
def load(k): return json.load(open(f"{D}/audio/{k}.json"))
def build(dur):
    up=lambda t: math.ceil(round(t/BEAT,4))*BEAT; t=0.; AT={}; SC=[]; K=[]
    for e in SEQ:
        if e[0]=="scene": SC.append((e[1],up(t) if t else 0.)); t=SC[-1][1]
        elif e[0]=="WAIT": t+=e[1]
        elif e[0]=="N":
            for c in e[1].split(): t=up(t); AT[c]=t; K.append([t,c]); t+=max(2*BEAT,math.ceil((dur[c]+.10)/BEAT)*BEAT)-.02
        elif e[0]=="F":
            t=up(t)
            for c in e[1].split(): AT[c]=round(t,3); K.append([round(t,3),c]); t+=max(BEAT,math.ceil((dur[c]-.05)/.25)*.25)
        else:
            t=up(t+e[1]); AT[e[0]]=round(t,3); j=load(e[0]); X="".join(j["characters"]); T=j["character_start_times_seconds"]; p0=0
            for ph,it in (e[3] if len(e)>3 else []): i=X.index(ph,p0); p0=i+1; K.append([round(t+T[i],3),it])
            t+=dur[e[0]]
    t=round(t*30)/30; SC=[(n,round(a*30)/30) for n,a in SC]; return dict(AT=AT,DUR=dur,SHOTS=[(n,a,b) for (n,a),b in zip(SC,[a for _,a in SC[1:]]+[t])],END=t,KEYS=K)
def film():
    o=[]
    for e in SEQ:
        if e[0] in("N","F"): o+=[(c,said(c)+".") for c in e[1].split()]
        elif e[0] not in("scene","WAIT"): o.append((e[0],e[2]))
    return o
if __name__=="__main__":
    if "names" in sys.argv:
        V=json.load(open(D+"/../x04/script.json")); LL=lands(); own={k for k,x in V if k in LL and x==said(k)+"."}; n=0
        for _,cs in GROUPS:
            for c in cs:
                s=f"{D}/../x04/audio/{c}" if c in own else f"{sys.argv[2]}/{c}"
                for x in("mp3","json"): shutil.copy(f"{s}.{x}",f"{D}/audio/{c}.{x}")
                n+=1
        print(n,"names")
    elif "times" in sys.argv:
        json.dump(film(),open(D+"/script.json","w"),indent=0,ensure_ascii=False); ks=[k for k,_ in film()]; dur={k:round(float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{D}/audio/{k}.mp3"])),3) for k in ks}; T=build(dur); json.dump(T,open(D+"/times.json","w"),indent=0); print("end",T["END"]); [print(n,round(a,2),round(b,2)) for n,a,b in T["SHOTS"]]; print({e[0]:T["AT"][e[0]] for e in LINES})
    else: json.dump([[e[0],e[2]] for e in LINES],open(D+"/script.json","w"),indent=0,ensure_ascii=False); print(len(LINES),"lines",sum(len(e[2].split()) for e in LINES),"words;",sum(len(c) for _,c in GROUPS),"names"); print("missing, twice, wrong order:",order())
