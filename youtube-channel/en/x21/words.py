"""x21, the words and the clock: all countries of the world are poured into ten boxes, from Italy to the Pacific. M = Math (af_heart), G = Gut (am_fenrir); the boxes speak too: I Italy, T Texas, N Greenland, A Africa, O the Moon, R a robot on Mars, P the Pacific; Q a penguin, B Bob, the black hole.
SEQ: ("scene",name) | ("ST",picture from here on) | (key, voice, pause before, text) | ("WAIT",s) | ("POUR",box,[(second of the physics, speed)…]): the box fills while the lines go on | ("FAST",box,speed) | ("SHK",box,s): wait for its first shaking | ("FULL",box,s): wait until nothing fits any more | ("OPEN",box): the floor opens
python3 words.py script OUTDIR | times"""
import json,os,sys,math,subprocess; D=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work")
BOX=dict(italy="s164",texas="s162",greenland="s170",aus="s160",usa="s165",russia="s163",africa="s168",moon="s169",atlantic="s173",mars="s172",pacific="s171")      # the physics of b3/pour.py
SLOW=[(.25,.22),(.95,.55),(1.5,.9),(2.4,1.)]
SEQ=[
("scene","open"),("ST","rain"),("WAIT",.15),
("a1","G",.0,"We're pouring every country in the world onto the Moon!"),
("a2","M",.10,"Real shapes. Real size. Nobody gets cut."),
("ST","flash"),
("a3","G",.12,"And into Texas! And into Africa! And onto Mars!"),
("ST","row"),
("a4","M",.25,"Ten rounds. Every box is bigger than the one before. Which is the first box that holds all one hundred ninety-five countries?"),
("ST","pick"),
("a5","M",.30,"Pick your country now, and remember it. Which box will let it in first?"),
("a6","G",.20,"I take Jamaica!"),
("a7","M",.10,"I take Mexico."),("WAIT",1.1),
# ------------------------------------------------------------------ 1
("scene","r1"),("ST","italy"),
("b1","M",.45,"Round one: Italy. Just the boot, without its islands."),
("b2","I",.15,"Mamma mia! So many guests!"),
("b3","G",.15,"That boot is tiny. I say twenty."),
("POUR","italy",SLOW),
("b5","M",.25,"The smallest go first: Vatican City, Monaco, Tuvalu."),
("b6","G",.20,"I can't even see them!"),
("b4","M",.15,"If countries could melt, forty-eight would fit. But countries have corners."),
("SHK","italy",.05),
("b7","G",.0,"Shake it!"),
("FULL","italy",.10),
("b8","M",.10,"Forty countries fit inside Italy!"),
("b9","G",.12,"And Jamaica is in! I win!"),("WAIT",.25),("OPEN","italy"),
# ------------------------------------------------------------------ 2
("scene","r2"),("ST","texas"),
("c1","M",.45,"Round two: Texas."),
("c2","T",.15,"Howdy! Everything is bigger in Texas!"),
("POUR","texas",[(.25,.85)]),
("c3","M",.15,"Well, Texas really is bigger than France."),
("c4","G",.12,"Then I say one hundred!"),
("SHK","texas",.05),
("c5","G",.0,"Yee-haw!"),
("FULL","texas",.10),
("c6","M",.10,"Only fifty-two. But Kuwait, Slovenia, and El Salvador are in now."),("WAIT",.25),("OPEN","texas"),
# ------------------------------------------------------------------ 3
("scene","r3"),("ST","map"),
("d1","G",.45,"Round three: Greenland! It's as big as Africa! Now they all fit!"),
("d2","M",.15,"Your map is lying. Flat maps blow up everything near the poles. Africa is fourteen times bigger!"),
("ST","greenland"),
("d3","N",.55,"Brr! Close the door!"),
("POUR","greenland",[(.25,1.)]),
("SHK","greenland",.05),
("d4","G",.0,"Snowball fight!"),
("FULL","greenland",.10),
("d5","M",.10,"Sixty-nine. Switzerland and Bhutan are in. They know how to handle snow."),("WAIT",.25),("OPEN","greenland"),
# ------------------------------------------------------------------ 4
("scene","r4"),("ST","race"),
("e1","M",.45,"Round four is a race! Australia against the USA, without Alaska and Hawaii."),
("e2","G",.12,"I take Australia!"),
("e3","M",.10,"I take the USA. It's a little bigger."),
("POUR","race",[(.25,1.)]),
("SHK","race",.05),
("e4","G",.0,"Faster, Australia! Faster!"),
("FULL","race",.10),
("e5","M",.10,"One hundred four. And one hundred four. It's a tie!"),
("e6","G",.12,"That can't be true! Count them again!"),("WAIT",.20),("OPEN","race"),
# ------------------------------------------------------------------ 5
("scene","r5"),("ST","russia"),
("f1","M",.45,"Round five: Russia. No country in the world is bigger."),
("f2","G",.12,"Then all of them fit! All of them!"),
("POUR","russia",[(.25,1.)]),
("f3","M",.35,"If they melt, one hundred forty-five."),
("SHK","russia",.05),
("f4","G",.0,"Push! Push! Push!"),
("FULL","russia",.10),
("f5","M",.10,"One hundred twenty-two. The United Kingdom got in. Italy did not."),("WAIT",.25),("OPEN","russia"),
# ------------------------------------------------------------------ 6
("scene","r6"),("ST","who"),
("g1","G",.45,"So what is bigger than the biggest country?"),
("g2","A",.30,"Hello! I am!"),
("g3","M",.15,"Africa! On many maps, Russia looks bigger. But Africa is almost twice as big."),
("ST","africa"),("WAIT",.45),
("POUR","africa",[(.25,1.)]),
("SHK","africa",.05),
("g4","G",.0,"Shake! Shake! Shake!"),
("FULL","africa",.10),
("g5","M",.10,"One hundred forty-four. Japan, Germany, and even Italy are in. But fifty-one countries are still outside."),("WAIT",.20),("OPEN","africa"),
# ------------------------------------------------------------------ 7
("scene","r7"),("ST","fly"),
("h1","G",.45,"Forget Earth! We fly to the Moon!"),
("ST","peel"),
("h2","M",.55,"We peel the Moon like an orange and lay it flat. That makes a disc, twice as wide as the Moon itself."),
("ST","moon"),
("h3","O",.25,"Finally! Visitors!"),
("POUR","moon",[(.25,.41)]),
("h4","G",1.3,"Why is it so slow?"),
("h5","M",.12,"Because the Moon pulls six times less than Earth."),
("h6","G",.15,"Boring! Fast forward!"),
("FAST","moon",1.5),
("SHK","moon",.05),
("h7","G",.0,"Moonquake!"),
("FULL","moon",.10),
("h8","M",.10,"One hundred fifty-four. France, Spain, and Thailand live on the Moon now!"),("WAIT",.25),("OPEN","moon"),
# ------------------------------------------------------------------ 8
("scene","r8"),("ST","atlantic"),
("i1","M",.45,"Round eight: the Atlantic Ocean. It's more than twice as big as the whole Moon."),
("i2","G",.12,"Then all of them fit! Everybody into the water!"),
("POUR","atlantic",[(.25,1.)]),
("SHK","atlantic",.05),
("i3","G",.0,"Big wave!"),
("FULL","atlantic",.10),
("i4","M",.10,"One hundred seventy-seven. Egypt, Nigeria, and Pakistan can swim. Only eighteen countries are still dry."),("WAIT",.20),("OPEN","atlantic"),
# ------------------------------------------------------------------ 9
("scene","r9"),("ST","mars"),
("j1","M",.45,"Round nine: Mars. It's a small planet, but it has no oceans. So it has almost as much land as Earth."),
("POUR","mars",[(.25,.95)]),
("j2","R",.30,"Welcome to Mars. Only robots live here."),
("j3","G",.15,"This time I'm sure! All of them!"),
("SHK","mars",.05),
("j4","G",.0,"Marsquake!"),
("FULL","mars",.10),
("j5","M",.10,"One hundred ninety! India is in. And Mexico is in! Finally! But the five biggest countries are still outside."),("WAIT",.20),("OPEN","mars"),
# ------------------------------------------------------------------ 10
("scene","r10"),("ST","pacific"),
("k1","G",.45,"Round ten! The last box! Please, please, please!"),
("k2","P",.20,"I am the Pacific. I'm bigger than all the land on Earth together."),
("POUR","pacific",[(.25,1.)]),
("SHK","pacific",.05),
("k3","G",.0,"All of them! Come on!"),
("FULL","pacific",.10),
("k4","M",.10,"One hundred ninety-one. The USA got in. Canada, China, Brazil, and Russia did not."),
("k5","G",.30,"So nothing is big enough! Nothing in the whole universe!"),("WAIT",.2),("OPEN","pacific"),
("ST","bob"),
("k6","B",.35,"I always have room."),
("k7","G",.10,"No, Bob!"),("WAIT",.35),
# ------------------------------------------------------------------ home
("scene","home"),("ST","wait"),
("l1","M",.60,"Wait. There is one more box. And it's smaller than the Pacific."),
("l2","G",.15,"Smaller? Then I say ten!"),
("l3","M",.25,"Watch."),
("ST","fly_home"),("WAIT",13.4),
("l4","M",.0,"One hundred ninety-four. One hundred ninety-five."),
("ST","earth"),
("l5","M",.80,"The land on Earth. All of them fit, because every piece lies exactly where it belongs."),
("l6","G",.35,"So Earth is a puzzle. And it's already finished!"),
("l7","Q",.25,"And there's still room down here!"),("WAIT",.5),
# ------------------------------------------------------------------ the end
("scene","end"),("ST","table"),
("m1","M",.45,"Here is the first box for every country. Which one was yours? And what should we fill next? Tell us in the comments!"),("WAIT",6.0),
("ST","bye"),
("m2","G",.35,"How many Vaticans fit inside the Vatican?"),
("m3","M",.25,"One, Gut. One."),
("m4","G",.30,"Wow."),("WAIT",1.3)]
VO="MGITNAORPQB"
LINE={e[0]:e for e in SEQ if len(e)==4}
def lines_(): return [(e[0],e[3]) for e in SEQ if len(e)==4]
def lines(v=None): return [e for e in SEQ if len(e)==4 and (v is None or e[1]==v)]
def rec(k,ext="mp3"):
    f=f"{D}/audio/{k}"; return f"{f}.{ext}" if os.path.exists(f+".json") and os.path.exists(f+".mp3") else f"{WD}/x21/fake/{k}.{ext}"
def load(k): return json.load(open(rec(k,"json")))
def clockof(k): j=load(k); return "".join(j["characters"]),j["character_start_times_seconds"],j["character_end_times_seconds"]
def phys(b):
    """the moments of the physics of a box: first shaking, full, floor opens, end"""
    import numpy as np
    if b=="race": A,B=phys("aus"),phys("usa"); return dict(shake=min(A["shake"],B["shake"]),full=max(A["full"],B["full"]),open=min(A["open"],B["open"]),end=max(A["end"],B["end"]))
    z=np.load(f"{WD}/pour/{BOX[b]}.npz",allow_pickle=True); return dict(shake=float(z["shakes"][0]),full=float(z["full"]),open=float(z["open"]),end=float(z["end"]))
def build(dur):
    """AT start of every line, SHOTS scenes, ST pictures (name, scene, from, to), POUR box: [(second of the film, second of the physics)…], the clock in between is a straight line"""
    t=0.; AT={}; SC=[]; ST=[]; PO={}; pend=[]; V={}; F={}
    def flush(a):
        for n in pend: ST.append([n,SC[-1][0],round(a,3)])
        pend.clear()
    def reach(b,s):
        """second of the film at which the physics reaches s with the speed it has now"""
        (a,x),v=PO[b][-1],V[b]; return a+(s-x)/v
    for e in SEQ:
        if e[0]=="scene": t=round(t*60)/60; SC.append((e[1],t))
        elif e[0]=="ST": pend.append(e[1])
        elif e[0]=="WAIT": flush(SC[-1][1] if t==SC[-1][1] else t); t+=e[1]
        elif e[0]=="POUR":
            b=e[1]; a=t+.12; K=[(a,e[2][0][0])]
            for (x,v),(y,_) in zip(e[2],e[2][1:]): a+=(y-x)/v; K.append((a,y))
            PO[b]=K; V[b]=e[2][-1][1]; F[b]=phys(b)
        elif e[0]=="FAST": PO[e[1]].append((t,PO[e[1]][-1][1]+(t-PO[e[1]][-1][0])*V[e[1]])); V[e[1]]=e[2]
        elif e[0]=="SHK": t=max(t,reach(e[1],F[e[1]]["shake"])+e[2])
        elif e[0]=="FULL": b=e[1]; a=reach(b,F[b]["full"]); PO[b]+=[(a,F[b]["full"]),(a+F[b]["open"]-F[b]["full"]-.05,F[b]["open"]-.05)]; t=max(t,a+e[2])
        elif e[0]=="OPEN": b=e[1]; t=max(t,PO[b][-2][0]+1.2); q=PO[b][-1]; PO[b][-1]=(min(q[0],t),PO[b][-2][1]+min(q[0],t)-PO[b][-2][0]); PO[b]+=[(t,PO[b][-1][1]),(t+.001,F[b]["open"]),(t+.001+F[b]["end"]-F[b]["open"]+.05,F[b]["end"]+.05)]; t+=.95
        else: k,_,gap,_=e; a=t+gap; flush(SC[-1][1] if t==SC[-1][1] else max(t,a-.16)); AT[k]=round(a,3); t=a+dur[k]
    t=round(t*30)/30; E=[a for _,a in SC[1:]]+[t]; S2=[x[2] for x in ST[1:]]+[t]
    return dict(AT=AT,DUR=dur,SHOTS=[(n,a,b) for (n,a),b in zip(SC,E)],ST=[(*x,b) for x,b in zip(ST,S2)],ASK=[],POUR={b:[(round(a,4),round(x,4)) for a,x in K] for b,K in PO.items()},PHYS=F,END=t)
if __name__=="__main__":
    m=sys.argv[1]
    if m=="script":
        for v in VO: o=f"{sys.argv[2]}/{v}"; os.makedirs(o,exist_ok=True); json.dump([[e[0],e[3]] for e in lines(v)],open(o+"/script.json","w"),indent=0,ensure_ascii=False); subprocess.check_call(["cp",D+"/say.json",o+"/say.json"])
        json.dump([[e[0],e[3]] for e in lines()],open(D+"/script.json","w"),indent=0,ensure_ascii=False); print({v:len(lines(v)) for v in VO},sum(len(e[3].split()) for e in lines()),"words")
    elif m=="times":
        dur={e[0]:round(float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",rec(e[0])])),3) for e in lines()}; print("stand-ins:",sum("/fake/" in rec(e[0]) for e in lines())); T=build(dur); json.dump(T,open(D+"/times.json","w")); print("total",round(T["END"],1)); print(" ".join(f"{n}@{a:.1f}+{b-a:.1f}" for n,a,b in T["SHOTS"])); print(" ".join(f"{s}:{n}@{a:.1f}" for n,s,a,_ in T["ST"]))
