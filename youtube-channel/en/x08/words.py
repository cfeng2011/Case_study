"""x08, the words and the clock. Three voices: M = Math (af_heart), G = Gut (am_fenrir), B = Bob, the black hole (am_onyx, lowered).
SEQ: ("scene",name) | ("ST",picture from here on) | (key, voice, pause before, text) | ("ASK",seconds to think) | ("WAIT",s) | ("EAT",meal) the big meals, see MEAL | ("FED",pause after the last one of that meal)
python3 words.py script OUTDIR | times | check"""
import json,os,sys,math,subprocess; D=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work")
VOICE=dict(M=("af_heart",1.1),G=("am_fenrir",1.1),B=("am_onyx",1.06)); BAR=1.8
MEAL=dict(open=("A",166,.55,2.5),y=("Y",20,1.5,5.2),b=("B",43,1.3,6.2),a=("A",111,1.5,9.6),up1=("Q",191,.5,2.9),four1=("A",166,.45,2.2),four2=("E",22,.45,1.5),four3=("O",4,.45,.8),four4=("I",2,.45,.45))      # letter, how many, from the start of the meal to the first bite, seconds from the first to the last bite
SEQ=[
("scene","open"),("ST","names"),
("o1","M",.45,"Is there an A in your country's name?"),
("ST","gulpa"),
("o2","B",.20,"Mmm! A!"),("EAT","open"),("FED",.15),
("o3","M",.0,"Then it's gone! One letter, and one hundred sixty-six countries have just disappeared."),
("ST","wall"),
("o4","M",.25,"And there are twenty-five more letters. In the end, only one country is left."),
("o5","M",.15,"So find yours. Now!"),("WAIT",1.8),
# ------------------------------------------------------------------ the rules
("scene","rules"),("ST","machine"),
("r1","B",.45,"I'm on a diet. I only eat letters."),
("r2","M",.20,"This is Bob. He's a black hole. And these are the twenty-six letters. They come out one by one. If your country has that letter, Bob eats it. The last country wins."),
("ST","handles"),
("r3","G",.15,"Easy! I'm taking a really, really long name! Saint Vincent and the Grenadines! It can lose a few letters!"),
("r4","M",.15,"That's not how it works, Gut. Every letter is a handle. And Bob needs only one handle to grab you."),
("r5","M",.20,"Saint Vincent and the Grenadines has twelve different letters. So that's twelve handles!"),
("r6","M",.25,"I'm taking Fiji. F, I, J. Only three handles. No country has fewer."),
# ------------------------------------------------------------------ the lottery
("scene","x"),("ST","draw"),("WAIT",1.9),
("x1","B",.0,"X!"),
("ST","askx"),
("x2","M",.25,"Only two countries in the whole world have an X. Do you know them?"),("ASK",3.0),
("ST","hit"),
("x3","M",.0,"Mexico! And Luxembourg!"),
("x4","M",.25,"Last time, Mexico beat Bob. This time, it's gone with the very first ball."),
("x5","G",.10,"Adiós!"),("WAIT",.35),
("scene","y"),("ST","draw"),("WAIT",1.3),
("y1","B",.0,"Y!"),
("y2","G",.15,"Why? I don't know why!"),
("y3","M",.05,"No, Gut. The letter Y."),
("ST","hit"),("EAT","y"),
("y4","M",.20,"Italy. Germany. Egypt. Norway. Twenty countries, gone."),
("y5","M",.20,"But only one country in the world starts with a Y. Yemen."),("FED",.45),
("scene","b"),("ST","draw"),("WAIT",1.1),
("b1","B",.0,"B! Like Bob!"),
("ST","hit"),("EAT","b"),
("b2","M",.25,"Brazil. Belgium. Cuba. Lebanon. Forty-three countries!"),("FED",.30),
("ST","left"),
("b3","G",.05,"But Saint Vincent is still here!"),("WAIT",.35),
("scene","j"),("ST","draw"),("WAIT",1.1),
("j1","B",.0,"J!"),
("j2","G",.10,"Ha! Fiji! Fiji has a J!"),
("ST","hit"),
("j3","M",.15,"Japan. Jordan. Jamaica. Tajikistan. And Fiji."),("WAIT",.5),
("ST","left"),
("j4","G",.05,"Three handles: gone! Twelve handles: still here! I'm a genius!"),
("j5","M",.10,"You're lucky. To survive four balls with twelve handles, that's a chance of one in fifteen."),
("scene","a"),("ST","draw"),("WAIT",1.9),
("a1","B",.0,"A!"),
("a2","G",.10,"Oh no."),
("ST","hit"),("EAT","a"),
("a3","M",.25,"The United States. China. India. Russia. France. Canada. Australia. One hundred eleven countries, with one single ball!"),
("a4","G",.10,"Saint Vincent! And the Grenadines!"),("FED",.45),
("ST","grid"),
("a5","M",.20,"Only fourteen are left. Is yours still there? No? Then pick a new one!"),("WAIT",1.7),
("a6","G",.0,"Togo! Three handles! See? I'm learning!"),
("a7","M",.10,"That's actually a good pick. I'm taking Peru."),("WAIT",.3),
("scene","s"),("ST","draw"),("WAIT",.9),
("s1","B",.0,"S!"),
("ST","look"),
("s2","M",.15,"Who has an S? Quick!"),("ASK",2.7),
("s3","M",.0,"Sweden. The Philippines. Comoros. Lesotho. Timor-Leste. And Liechtenstein!"),("WAIT",.7),
("scene","v"),("ST","draw"),("WAIT",.8),
("v1","B",.0,"V!"),
("ST","none"),
("v2","B",.85,"Hello? Anybody?"),
("v3","M",.55,"Nobody has a V. Bad luck, Bob."),("WAIT",.3),
("scene","t"),("ST","draw"),("WAIT",.8),
("t1","B",.0,"T! Finally!"),
("ST","eat"),
("t2","M",.25,"The United Kingdom. Montenegro. And Togo."),
("t3","G",.15,"My three handles!"),
("t4","G",.45,"Okay. Greece! They have gyros!"),("WAIT",.2),
("scene","n"),("ST","draw"),("WAIT",.8),
("n1","B",.0,"N!"),
("ST","eat"),
("n2","M",.25,"Goodbye, Niger. Now there are only four left."),("WAIT",.25),
("scene","g"),("ST","draw"),("WAIT",.8),
("g1","B",.0,"G!"),
("g2","G",.10,"G? Like Gut?"),
("ST","eat"),
("g3","M",.10,"Like Greece."),
("g4","G",.55,"My gyros! Okay, okay. Morocco! They have couscous!"),
("scene","fin"),("ST","three"),
("f1","M",.35,"Three countries are left. And now look at their letters. It's beautiful!"),
("f2","M",.20,"Chile and Morocco share a C. Chile and Peru share an E. And Morocco and Peru share an R."),
("f3","M",.25,"So if one of these three balls comes, the game is over at once. C: Peru wins. E: Morocco wins. R: Chile wins."),
("f4","M",.25,"But Chile has the most handles. Its chance to win is only one in four."),
("ST","draw"),
("f5","G",.20,"E! E! E!"),
("f6","M",.05,"C! C! C!"),("WAIT",1.3),
("f7","B",.0,"R!"),
("ST","win"),
("f8","G",.10,"No!"),
("f9","M",.55,"Chile! Nobody picked Chile. And Chile wins!"),("WAIT",.9),
# ------------------------------------------------------------------ all games at once
("scene","odds"),("ST","lesson"),
("l1","G",.45,"Ha! Your Fiji was gone after four balls! Math doesn't work!"),
("l2","M",.15,"It does. Fiji was the best pick of all. But even a good bet can lose. So you can't judge it by one game."),
("ST","orders"),
("l3","M",.25,"That's why I checked all of them. There are four hundred three septillion different orders."),
("l4","G",.10,"That takes forever!"),
("l5","M",.10,"There's a trick. It doesn't matter in which order the letters came out. It only matters which ones are still inside. And that's only sixty-seven million cases."),
("ST","bars"),
("l6","M",.25,"And here's the result. Fiji wins more often than any other country: eleven percent. Togo: ten. Peru: three and a half. And Chile? One in one hundred fourteen."),
("l7","M",.25,"But there's somebody who wins even more often."),
("l8","B",.10,"Me!"),
("l9","M",.10,"In thirty percent of the games, the last countries go together. And nobody is left."),
# ------------------------------------------------------------------ hiding countries
("scene","never"),("ST","zero"),
("z1","M",.45,"And now it gets strange. Eighty-four countries never win. In none of these games. Their chance is exactly zero."),
("z2","G",.10,"Come on! Anybody can be lucky!"),
("ST","mali"),
("z3","M",.15,"Not Somalia. Because another country is hiding inside. Look! Mali!"),
("z4","M",.35,"Every ball that hits Mali hits Somalia, too. So Somalia can never be the last one."),
("ST","hidden"),
("z5","M",.25,"Inside Romania, there's Oman. Inside Nigeria, there's Niger."),
("z6","M",.25,"And the letters can be in any order. You can even use them twice. Portugal: Togo. Germany: Yemen. Pakistan: Spain. And inside the United States: India, Sudan, and Tunisia!"),
("ST","aus"),
("z7","G",.25,"And Australia?"),
("z8","M",.10,"Austria."),
("z9","G",.10,"I knew it! It's the same country!"),
("z10","M",.10,"It's not the same country, Gut."),
("ST","congo"),
("z11","M",.25,"But nobody beats the Democratic Republic of the Congo. Seventy-four other countries are hiding in that name!"),
("z12","G",.25,"That's not a name. That's a suitcase!"),
("ST","list"),
("z13","M",.20,"So who's hiding in your country? Pause here, and look it up."),("WAIT",3.0),
# ------------------------------------------------------------------ upside down
("scene","up"),("ST","flip"),
("u1","G",.45,"I want a rematch! Upside down!"),
("u2","M",.20,"Okay. Now you need the letter. If you don't have it, you're gone."),
("u3","G",.10,"Fiji! Short names are good! I've learned that!"),
("u4","M",.10,"Not this time. Now you want as many letters as you can get. I'm taking the Democratic Republic of the Congo!"),
("ST","draw"),("WAIT",1.5),
("u5","B",.0,"Q!"),
("u6","M",.15,"Uh-oh."),
("ST","qgulp"),("EAT","up1"),("FED",.10),
("u7","M",.0,"One ball. One hundred ninety-one countries!"),
("ST","qfour"),
("u8","M",.20,"Only four countries have a Q. Iraq. Qatar. Mozambique. And Equatorial Guinea."),("WAIT",.9),
("u9","B",.0,"U!"),
("u10","M",.15,"Bye, Iraq. Bye, Qatar."),("WAIT",1.0),
("u11","B",.0,"Z!"),
("u12","M",.55,"Mozambique wins!"),
("u13","G",.15,"And you lost again!"),
("u14","M",.10,"Yes. And I would take the Congo again. Every single time."),
# ------------------------------------------------------------------ four letters
("scene","four"),("ST","quiz"),
("q1","G",.45,"I don't like luck. I want to choose the letters myself!"),
("q2","M",.10,"Good idea! Here's a puzzle. You want to get rid of one hundred ninety-four countries, so that only one is left. How many letters do you need? A: four. B: nine. Or C: fourteen?"),("ASK",3.0),
("q3","M",.0,"A! Only four!"),
("ST","four"),
("q4","M",.25,"First, the A."),("EAT","four1"),("FED",.25),
("q5","M",.0,"Then the E."),("EAT","four2"),("FED",.25),
("q6","M",.0,"The O."),("EAT","four3"),("FED",.35),
("q7","M",.0,"And the I."),("EAT","four4"),("FED",.35),
("ST","cyprus"),
("q8","M",.10,"Cyprus! The only country in the world without an A, E, I, or O."),
("q9","G",.10,"So that's what the Y is good for!"),
("q10","M",.15,"And three letters are never enough. I tried all two thousand six hundred combinations."),
# ------------------------------------------------------------------ your turn
("scene","cta"),("ST","cta"),
("k1","M",.45,"Now it's your turn. Which letters leave only your country? Write them in the comments. The shortest list wins!"),
("k2","M",.20,"And if it doesn't work, somebody is hiding in your country."),
("ST","burp"),
("k3","B",.45,"B. U. R. P."),
("k4","G",.30,"At least he can spell."),("WAIT",2.4)]
LINE={e[0]:e for e in SEQ if len(e)==4}
def lines(v=None): return [e for e in SEQ if len(e)==4 and (v is None or e[1]==v)]
def rec(k,ext="mp3"):
    f=f"{D}/audio/{k}"; return f"{f}.{ext}" if os.path.exists(f+".json") and os.path.exists(f+".mp3") else f"{WD}/x08/fake/{k}.{ext}"
def load(k): return json.load(open(rec(k,"json")))
def clockof(k): j=load(k); return "".join(j["characters"]),j["character_start_times_seconds"],j["character_end_times_seconds"]
def build(dur):
    """AT start of every line, SHOTS scenes, ST pictures (name, scene, from, to), ASK countdowns, EAT big meals (first bite, last bite)"""
    t=0.; AT={}; SC=[]; ST=[]; ASK=[]; EA={}; pend=[]; cur=None
    def flush(a):
        for n in pend: ST.append([n,SC[-1][0],round(a,3)])
        pend.clear()
    for e in SEQ:
        if e[0]=="scene": t=math.ceil((t+.10)/BAR-1e-6)*BAR if e[1]!="open" else 0.; t=round(t*60)/60; SC.append((e[1],t))
        elif e[0]=="ST": pend.append(e[1])
        elif e[0]=="WAIT": flush(SC[-1][1] if t==SC[-1][1] else t); t+=e[1]
        elif e[0]=="ASK": ASK.append((SC[-1][0],round(t+.10,3),round(t+.10+e[1],3))); t+=e[1]+.20
        elif e[0]=="EAT": flush(t+.02); _,n,lead,span=MEAL[e[1]]; EA[e[1]]=[round(t+lead,3),round(t+lead+span,3)]; cur=e[1]
        elif e[0]=="FED": t=max(t,EA[cur][1]+.45)+e[1]
        else: k,_,gap,_=e; a=t+gap; flush(SC[-1][1] if t==SC[-1][1] else max(t,a-.16)); AT[k]=round(a,3); t=a+dur[k]
    t=round(t*30)/30; E=[a for _,a in SC[1:]]+[t]; S2=[x[2] for x in ST[1:]]+[t]
    return dict(AT=AT,DUR=dur,SHOTS=[(n,a,b) for (n,a),b in zip(SC,E)],ST=[(*x,b) for x,b in zip(ST,S2)],ASK=ASK,EAT=EA,END=t)
if __name__=="__main__":
    m=sys.argv[1]
    if m=="script":
        for v in "MGB": o=f"{sys.argv[2]}/{v}"; os.makedirs(o,exist_ok=True); json.dump([[e[0],e[3]] for e in lines(v)],open(o+"/script.json","w"),indent=0,ensure_ascii=False); subprocess.check_call(["cp",D+"/say.json",o+"/say.json"])
        json.dump([[e[0],e[3]] for e in lines()],open(D+"/script.json","w"),indent=0,ensure_ascii=False); print({v:len(lines(v)) for v in "MGB"},sum(len(e[3].split()) for e in lines()),"words")
    elif m=="times":
        dur={e[0]:round(float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",rec(e[0])])),3) for e in lines()}; print("stand-ins:",sum("/fake/" in rec(e[0]) for e in lines())); T=build(dur); json.dump(T,open(D+"/times.json","w")); print("total",round(T["END"],1)); print(" ".join(f"{n}@{a:.1f}+{b-a:.1f}" for n,a,b in T["SHOTS"])); print(" ".join(f"{s}:{n}@{a:.1f}" for n,s,a,_ in T["ST"]))
    elif m=="check":
        import abc8 as A; ok=lambda k,w,q: print("ok   " if q and w.lower() in LINE[k][3].lower() else "WRONG",k,w)
        ok("o3","one hundred sixty-six",len(A.GA[0])==166==MEAL["open"][1]==MEAL["four1"][1]); ok("r5","twelve different",len(A.LS["vc"])==12); ok("r6","Only three",len(A.LS["fj"])==3==min(map(len,A.LS.values()))); g={l:x for l,x in zip(A.GAME1,A.G1)}
        ok("x2","only two",len([k for k in A.C8 if "X" in A.LS[k]])==2 and sorted(g["X"])==["lu","mx"]); ok("y4","twenty",len(g["Y"])==20==MEAL["y"][1] and {"it","de","eg","no"}<=set(g["Y"])); ok("y5","only one",[k for k in A.C8 if A.NM[k][0]=="Y"]==["ye"]); ok("b2","forty-three",len(g["B"])==43==MEAL["b"][1] and {"br","be","cu","lb"}<=set(g["B"])); ok("j3","Fiji",set(g["J"])=={"jp","jo","jm","tj","fj"}); ok("a3","one hundred eleven",len(g["A"])==111==MEAL["a"][1] and {"us","cn","in","ru","fr","ca","au","vc"}<=set(g["A"])); ok("a5","fourteen",len(A.L1[4])==14)
        ok("s3","Sweden",set(g["S"])=={"se","ph","km","ls","tl","li"}); ok("v3","nobody",not g["V"]); ok("t2","Togo",set(g["T"])=={"gb","me","tg"}); ok("n2","four left",g["N"]==["ne"] and len(A.L1[8])==4); ok("g3","Greece",g["G"]==["gr"]); ok("f9","Chile",A.L1[-1]==["cl"])
        ok("z1","eighty-four",len(A.ZERO)==84); I=A.INSIDE; ok("z3","Mali","ml" in I["so"]); ok("z5","Oman","om" in I["ro"] and "ne" in I["ng"]); ok("z6","Tunisia","tg" in I["pt"] and "ye" in I["de"] and "es" in I["pk"] and {"in","sd","tn"}<=set(I["us"])); ok("z8","Austria","at" in I["au"]); ok("z11","seventy-four",len(I["cd"])==74)
        ok("u7","one hundred ninety-one",len(A.G2[0])==191==MEAL["up1"][1]); ok("u8","Equatorial Guinea",set(A.L2[0])=={"iq","qa","mz","gq"}); ok("u12","Mozambique",A.L2[-1]==["mz"]); ok("q8","Cyprus",A.L4[-1]==["cy"] and [len(x) for x in A.G4]==[166,22,4,2]); E=A.EX; w=E["lottery"]["win"]; ok("l6","eleven percent",round(w["fj"]*100)==11 and round(w["tg"]*100)==10 and abs(w["pe"]*100-3.5)<.2 and round(1/w["cl"])==114 and max(w,key=w.get)=="fj"); ok("l9","thirty percent",round(E["lottery"]["nobody"]*100)==30); ok("u14","Congo",max(E["upside"]["win"],key=E["upside"]["win"].get)=="cd")
