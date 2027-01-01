"""The narration and the clock of x04: every country rolled up into a ball, called up one after the other on the beat.
SEQ: ("scene",name); (key,pause before,text[,[(phrase,item) …]]) is a spoken line, and at the moment a phrase is said the camera is at that item of the row; ("N","codes") countries called up, one name on every second beat; ("WAIT",seconds). Everything starts on a beat (BEAT seconds).
`python3 words.py` writes script.json for the recording (the names in groups, because the voice is weak on single words) | after the recording `python3 words.py split` cuts the groups into single names and writes the script.json of the film | `python3 words.py times` writes times.json {AT, DUR, SHOTS, END, KEYS}"""
import json,os,sys,re,math
D=os.path.dirname(os.path.abspath(__file__)); BEAT=.5
SAYN=dict(mh="The Marshall Islands",mv="The Maldives",sc="The Seychelles",km="The Comoros",gm="The Gambia",bs="The Bahamas",cd="The Democratic Republic of the Congo",cg="The Republic of the Congo",cf="The Central African Republic",do="The Dominican Republic",ph="The Philippines",ae="The United Arab Emirates",gb="The United Kingdom",sb="The Solomon Islands",tr="Turkey",lc="Saint Lucia",vc="Saint Vincent and the Grenadines",kn="Saint Kitts and Nevis",st="São Tomé and Príncipe",ps="Palestine",ci="Ivory Coast",cv="Cape Verde")
SEQ=[("scene","s0"),
("q1",.25,"What if every country was its own little planet?"),
("q2",.40,"Take France. Lift it off the Earth, and roll it up into a ball."),
("q3",.90,"Same land, same area. Bonjour!"),
("q4",.50,"I did that with all one hundred and ninety-five countries, from the smallest to the biggest. So yes, yours is coming."),
("q5",.40,"Guess first: one of them ends up as big as Pluto. Is it Australia, the United States, or Russia?"),("WAIT",1.6),
("scene","sA"),
("va",.30,"The smallest planet is Vatican City. It's as high as the Empire State Building, and you could walk around it in fifteen minutes.",[("The","va"),("walk","va")]),
("mc",.50,"Next, Monaco. Almost as high as the Burj Khalifa, the tallest building in the world.",[("Monaco","mc"),("tallest","mc")]),
("N","nr tv sm li mh"),
("kn",.20,"And Saint Kitts and Nevis is already higher than Mount Everest. We need more room.",[("Saint","kn"),("We","kn")]),("WAIT",1.2),
("scene","sP"),
("N","mv"),
("mt",.10,"Malta. That's about as big as the asteroid that ended the dinosaurs. Sorry, Malta.",[("Malta","mt"),("Sorry","mt")]),
("N","gd vc bb ag sc pw ad"),
("b2",.10,"Andorra has a twin out here. This is Deimos, a moon of Mars. Both are twelve kilometers wide.",[("Andorra","ad"),("Deimos","deimos"),("wide","deimos")]),
("N","lc fm sg to dm bh ki st"),
("b4",.10,"And this is Phobos, the other moon of Mars. It looks like a potato. No offense.",[("Phobos","phobos"),("offense","phobos")]),
("N","km mu lu ws cv tt bn ps cy lb gm"),
("jm",.10,"Jamaica! At top speed, Usain Bolt could run around it in about four hours.",[("Jamaica","jm"),("hours","jm")]),
("N","qa vu me bs tl sz kw fj si il sv bz dj mk rw ht bi gq al sb am"),
("ls",.10,"Lesotho lies completely inside South Africa. Finally, some space of its own!",[("Lesotho","ls"),("space","ls")]),
("be",.20,"Belgium is ninety-nine kilometers high. Space begins at one hundred. So close!",[("Belgium","be"),("close","be")]),
("md",.10,"Moldova makes it.",[("Moldova","md")]),
("N","gw bt"),
("ch",.20,"Switzerland has sixteen times as much land as Luxembourg. But its planet is only four times as wide.",[("Switz","ch"),("wide","ch")]),
("c3",.20,"That's the trick with balls: to be twice as wide, you need four times the land.",[("That","ch"),("land","ch")]),
("nl",.20,"The Netherlands. For the first time in history, not flat.",[("The","nl"),("flat","nl")]),
("N","dk ee do sk cr ba"),
("hr",.10,"Croatia and Togo. Two hundred meters apart.",[("Croatia","hr"),("Togo","tg"),("apart","tg")]),
("N","lv lt lk ge ie sl pa cz ae at az"),
("d0",.10,"The red one is Amalthea, a moon of Jupiter.",[("red","amalthea"),("Jupiter","amalthea")]),
("N","rs jo pt hu"),
("kr",.10,"South Korea, and Janus, a moon of Saturn. As far as anyone can measure, they are exactly the same size.",[("South","kr"),("Janus","janus"),("size","janus")]),
("N","is gt cu bg lr hn bj er mw kp ni gr tj"),
("np",.10,"Nepal has the highest mountains in the world. Bangladesh is one of the flattest countries there is. As planets, they are the same size.",[("Nepal","np"),("world","np"),("Bangladesh","bd"),("size","bd")]),
("N","tn sr uy kh sy sn kg by gy"),
("d3",.10,"This one is Hyperion, a moon of Saturn. It looks like a sponge. That's what the astronomers say, not me.",[("This","hyperion"),("not","hyperion")]),
("N","la ro gh ug gb gn ga nz bf ec"),
("ph",.10,"The Philippines and Italy. Almost twins, too.",[("The","ph"),("Italy","it"),("too","it")]),
("N","om pl ci no my vn fi cg"),
("d4",.20,"Guess first: which one is bigger, Germany or Japan?",[("Guess","de"),("Germany","de"),("Japan","de")]),("WAIT",1.2),
("jp",.10,"Japan! By ten kilometers.",[("Japan","jp"),("kilo","jp")]),
("N","zw py iq ma uz se pg cm tm"),
("es",.20,"Now look at these two. This one is a moon: Mimas, of Saturn. And that's no moon. That's Spain.",[("Now","mimas"),("Spain","es")]),
("N","th ye"),
("fr",.10,"This is Proteus, a moon of Neptune. And right next to it, France again! Bonjour!",[("This","proteus"),("Neptune","proteus"),("France","fr"),("Bonjour","fr")]),
("N","ke bw mg ua ss cf so af mm"),
("e1",.10,"Texas would be right here, as big as Miranda, a moon of Uranus. And yes, I know, Texas is not a country. Please don't tell Texas.",[("Texas","tx"),("Miranda","miranda"),("yes","tx"),("tell","tx")]),
("N","zm"),
("cl",.10,"Chile is more than four thousand kilometers long. Rolled up, it's less than five hundred.",[("Chile","cl"),("five","cl")]),
("N","tr pk"),
("e2",.10,"Enceladus, another moon of Saturn. It sprays water into space, because there's an ocean under its ice.",[("Encel","enceladus"),("ice","enceladus")]),
("N","mz na ve ng tz eg mr bo et co za ml ao ne td pe"),
("mn",.10,"Mongolia has so much land and so few people that everybody gets sixty soccer fields.",[("Mongolia","mn"),("soccer","mn")]),
("N","ir ly sd"),
("id",.10,"Indonesia. Seventeen thousand islands, finally in one piece.",[("Indonesia","id"),("piece","id")]),
("N","mx"),
("gl",.10,"On many maps, Greenland looks as big as Africa. As a planet, it's only as big as Saudi Arabia.",[("On","gl"),("planet","gl"),("Saudi","sa")]),
("N","cd dz kz"),
("ar",.20,"Argentina! Its twin is Ceres, the biggest thing in the asteroid belt. They differ by about one kilometer.",[("Argentina","ar"),("Ceres","ceres"),("one","ceres")]),
("in",.20,"India is the first planet that's more than a thousand kilometers wide.",[("India","in"),("wide","in")]),
("f2",.10,"And then comes a gap so big that eight real moons fit into it.",[("And","in"),("gap","tethys"),("eight","ariel"),("it","charon")]),("WAIT",1.6),
("au",.10,"Australia, and next to it, Titania, the biggest moon of Uranus.",[("Australia","au"),("Titania","titania"),("Uranus","titania")]),
("N","br"),
("cn",.10,"China, the United States, and Canada. Almost a tie. But without its lakes, Canada would drop to fourth place.",[("China","cn"),("United","us"),("Canada","ca"),("fourth","ca")]),
("f5",.30,"One country is left. And Pluto is waiting.",[("One","ca"),("waiting","ca")]),
("ru",.30,"Russia! Two thousand three hundred and thirty-three kilometers. And Pluto? Just forty-four more.",[("Russia","ru"),("Pluto","pluto"),("more","pluto")]),
("g1",.30,"So if you said Russia, your gut was right.",[("So","pluto"),("gut","pluto")]),
("g2",.30,"Now the math. Russia has four hundred times as much land as Switzerland. How many times as wide is it?",[("Now","ru"),("wide","ru")]),("WAIT",1.5),
("g3",.10,"Only twenty. Because twenty times twenty is four hundred.",[("Only","ru"),("four","ru")]),
("g4",.50,"Still, our own Moon is bigger than every country on Earth.",[("Moon","moon"),("Earth","moon")]),
("scene","sZ"),
("h1",.20,"Unless they all stick together!"),("WAIT",1.0),
("h2",.10,"Guess first: how big is that planet? Like the Moon, like Mars, or like the Earth?"),("WAIT",1.6),
("h3",.10,"Almost as big as Mars."),
("h4",.50,"Now just add water."),("WAIT",2.0),
("h5",.10,"Oh. Hello, Earth."),
("h6",.60,"Did you find your country? Tell me who was standing right next to you."),("WAIT",4.0)]
def lands(): return {q["c"]:q for q in json.load(open(D+"/lands.json"))}
def said(c): return SAYN.get(c) or lands()[c]["n"]
LINES=[e for e in SEQ if e[0] not in("scene","WAIT","N")]; GROUPS=[("N%02d"%i,e[1].split()) for i,e in enumerate(SEQ) if e[0]=="N"]
def order():
    """every country has to come exactly once"""
    L=lands(); a=[c for e in SEQ for c in (e[1].split() if e[0]=="N" else ([e[0]]+{"np":["bd"],"ph":["it"],"cn":["us","ca"],"hr":["tg"],"gl":["sa"],"jp":["de"]}.get(e[0],[]) if e[0] not in("scene","WAIT") else []))]; n=[c for c in a if c in L]; miss=[c for c in L if c not in n]; two=sorted({c for c in n if n.count(c)>1}); s=[c for c in n if c!="de"]; bad=[(x,y) for x,y in zip(s,s[1:]) if L[x]["d"]>L[y]["d"]+1e-9]; return miss,two,bad
def load(k): return json.load(open(f"{D}/audio/{k}.json"))
def build(dur):
    up=lambda t: math.ceil(round(t/BEAT,4))*BEAT; t=0.; AT={}; SC=[]; K=[]; W={}
    for e in SEQ:
        if e[0]=="scene": SC.append((e[1],up(t) if t else 0.)); t=SC[-1][1]
        elif e[0]=="WAIT": t+=e[1]
        elif e[0]=="N":
            for c in e[1].split(): t=up(t); AT[c]=t; K.append([t,c]); t+=max(2*BEAT,math.ceil((dur[c]+.10)/BEAT)*BEAT)-.02
        else:
            t=up(t+e[1]); AT[e[0]]=round(t,3); j=load(e[0]); X="".join(j["characters"]); T=j["character_start_times_seconds"]; p0=0
            for ph,it in (e[3] if len(e)>3 else []): i=X.index(ph,p0); p0=i+1; K.append([round(t+T[i],3),it])
            t+=dur[e[0]]
    t=round(t*30)/30; SC=[(n,round(a*30)/30) for n,a in SC]; return dict(AT=AT,DUR=dur,SHOTS=[(n,a,b) for (n,a),b in zip(SC,[a for _,a in SC[1:]]+[t])],END=t,KEYS=K)
def film():
    """every section of the film in order: (key, text)"""
    o=[]
    for e in SEQ:
        if e[0]=="N": o+=[(c,said(c)+".") for c in e[1].split()]
        elif e[0] not in("scene","WAIT"): o.append((e[0],e[2]))
    return o
if __name__=="__main__":
    import subprocess
    def cut(f,cs):
        j=json.load(open(f+".json")); X="".join(j["characters"]); a,b=j["character_start_times_seconds"],j["character_end_times_seconds"]; p=0
        for c in cs:
            s=said(c)+"."; i=X.index(s,p); p=i+len(s); t0,t1=a[i],b[p-1]; subprocess.check_call(["ffmpeg","-v","error","-y","-ss",f"{max(0,t0-.015):.3f}","-t",f"{t1-t0+.03:.3f}","-i",f+".mp3","-af",f"afade=t=in:d=0.008,afade=t=out:st={t1-t0+.005:.3f}:d=0.025","-b:a","192k",f"{D}/audio/{c}.mp3"]); print(c,round(t1-t0,2),end="; ")
            json.dump({"characters":list(s),"character_start_times_seconds":[round(v-t0+.015,3) for v in a[i:p]],"character_end_times_seconds":[round(v-t0+.015,3) for v in b[i:p]]},open(f"{D}/audio/{c}.json","w"))
    if "cut" in sys.argv: cut(sys.argv[2],sys.argv[3:])      # single names from a repeated recording: words.py cut FILE lu ws cv
    elif "split" in sys.argv:
        for k,cs in GROUPS: cut(f"{D}/audio/{k}",cs)
        json.dump(film(),open(D+"/script.json","w"),indent=0); print("film script",len(film()),"sections")
    elif "times" in sys.argv:
        ks=[k for k,_ in film()]; dur={k:round(float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{D}/audio/{k}.mp3"])),3) for k in ks}; T=build(dur); json.dump(T,open(D+"/times.json","w"),indent=0); print("end",T["END"]); [print(n,round(a,2),round(b,2)) for n,a,b in T["SHOTS"]]
    else: L=[[e[0],e[2]] for e in LINES]+[[k," ".join(said(c)+"." for c in cs)] for k,cs in GROUPS]; json.dump(L,open(D+"/script.json","w"),indent=0,ensure_ascii=False); print(len(LINES),"lines",sum(len(e[2].split()) for e in LINES),"words;",len(GROUPS),"groups",sum(len(c) for _,c in GROUPS),"names"); print("missing, twice, wrong order:",order())
