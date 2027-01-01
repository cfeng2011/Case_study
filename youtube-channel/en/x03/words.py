"""The narration and the clock of x03. SEQ: ("scene",name) starts a scene; (key,pause before,text) is a spoken line; ("GO",pause before,racers) is one second of racing; ("WAIT",seconds).
`python3 words.py` writes script.json; `python3 words.py times` measures the recordings and writes times.json (used by the scenes and by film.py)."""
import json,os,sys
D=os.path.dirname(os.path.abspath(__file__))
SEQ=[("scene","s0"),
("q",.30,"Everyone here gets exactly one second. Who goes the furthest?"),
("a1",.45,"We have a snail. A cheetah. A rifle bullet. And the fastest spacecraft ever built."),
("a2",.45,"We also have Yellow, who has decided to stay on the couch."),
("a3",.60,"So guess first. Twenty-one racers, and one couch. In which place does the couch finish?"),
("a4",.25,"Last? Tenth? Or second?"),("WAIT",1.7),
("scene","s1"),
("b1",.40,"First up: Archie, the fastest racing snail on record. Ready?"),("GO",.45,["snail"]),
("b2",.45,"Almost three millimeters! The crowd goes wild."),
("b3",.90,"Next: Bertie, the fastest tortoise ever measured."),("GO",.45,["tortoise"]),
("b4",.40,"Twenty-eight centimeters. That's a hundred Archies."),
("b5",.80,"And an ant from the Sahara."),("GO",.45,["sahara"]),
("b6",.40,"Eighty-five centimeters! That's a hundred and eight times its own length, in one second. If you could do that, you'd overtake a Formula One car."),("WAIT",.6),
("scene","s2"),
("c1",.50,"Pink goes for a walk."),("GO",.40,["pink"]),
("c2",.40,"One point four meters. No stress."),
("c3",.80,"Usain Bolt, at his very fastest."),("GO",.45,["bolt"]),
("c4",.40,"Twelve point four meters! No human has ever been faster."),
("c5",.80,"And now, the cat."),("GO",.55,["cat"]),
("c6",.45,"Thirteen point four. The cat beats the fastest human of all time. The cat is not surprised."),
("c7",.80,"The cheetah."),("GO",.45,["cheetah"]),
("c8",.40,"Almost twenty-nine meters!"),
("c9",.60,"And a car on the highway."),("GO",.45,["car"]),
("c10",.40,"Thirty-three meters. So if you look at your phone for just one second, that's how far you drive blind."),
("c11",.80,"And the couch? Still last."),("WAIT",.9),
("scene","s3"),
("d1",.40,"Now it gets fast. A Formula One car, a diving falcon, and a badminton shuttle. Which one goes the furthest?"),("GO",2.0,["f1","falcon","shuttle"]),
("d2",.40,"The shuttle! A hundred and fifty-seven meters. At least at the moment it leaves the racket. After that, the air slows it down."),
("d3",.80,"A passenger jet."),("GO",.45,["jet"]),
("d4",.40,"Two hundred and fifty meters. While you eat your peanuts."),
("d5",.80,"And sound."),("GO",.45,["sound"]),
("d6",.40,"Three hundred and forty-three. That's why you see the lightning first, and hear the thunder later."),
("d7",1.0,"Now, about that couch."),
("d8",.60,"Yellow isn't moving. But the ground is. The Earth turns, and at the equator, it carries everything along."),("GO",.50,["couch1"]),
("d9",.45,"Four hundred and sixty-five meters, every second! The couch is faster than sound."),
("d10",.60,"First place! Yellow would like to thank the couch."),("WAIT",1.0),
("scene","s4"),
("e1",.40,"Next race. A rifle bullet, the fastest jet plane ever built, and the Moon. Who wins?"),("GO",2.0,["bullet","sr71","moon"]),
("e2",.40,"The Moon! It flies around the Earth at more than a kilometer per second. That calm, quiet Moon is faster than a bullet."),
("e3",.80,"And the couch drops to fourth."),("WAIT",.9),
("scene","s5"),
("f1",.40,"From here on, we need a map. This is New York."),
("f2",.70,"The space station."),("GO",.45,["iss"]),
("f3",.40,"Seven point seven kilometers. From the bottom of Manhattan to Central Park."),
("f4",.80,"Apollo Ten, the fastest humans in history."),("GO",.45,["apollo"]),
("f5",.40,"Eleven kilometers. All of Manhattan takes them two seconds."),
("f6",.80,"And Voyager One, on its way to the stars."),("GO",.45,["voyager"]),
("f7",.40,"Seventeen!"),
("f8",.80,"So, how is the couch doing?"),
("f9",.60,"Well, the Earth doesn't just turn. It also flies around the Sun. And it brings the couch."),("GO",.50,["couch2"]),
("f10",.45,"Thirty kilometers! The couch is back in the lead."),("WAIT",1.0),
("scene","s6"),
("g1",.40,"So now we need the fastest thing that humans have ever built: the Parker Solar Probe."),("GO",.50,["parker"]),
("g2",.40,"A hundred and ninety-two kilometers! That's more than halfway from New York to Boston. In one second."),
("g3",.90,"Can a couch beat that?"),
("g4",1.2,"The Sun doesn't stand still, either. It flies around the center of the Milky Way, and it takes everything along: the Earth, New York, and the couch."),("GO",.50,["couch3"]),
("g5",.45,"Two hundred and thirty kilometers! The couch beats the rocket."),
("g6",.70,"To be fair, the rocket gets the same ride for free. But please don't tell Yellow."),("WAIT",.9),
("scene","s7"),
("h1",.40,"There's only one racer left. Light."),("GO",.50,["light"]),
("h2",.45,"Did you see it? Once more, five times slower."),("GO",.35,["slow"]),
("h4",.40,"Seven and a half times around the whole Earth, in one second. Nothing in the universe is faster."),
("h5",.60,"First place: light. And second place goes to: the couch."),("WAIT",.5),
("scene","s8"),
("i1",.60,"So, is Yellow standing still? If you ask the floor, yes. If you ask the Milky Way, Yellow is doing half a million miles an hour."),
("i2",.60,"So the next time someone tells you to get off the couch, tell them how fast you're already going."),
("i3",.80,"What did your gut say: last, tenth, or second? And who should get one second next?"),("WAIT",3.2)]
LONG=dict(slow=5.)
DIST=dict(snail=.00275,tortoise=.28,sahara=.855,pink=1.4,bolt=12.42,cat=13.4,cheetah=28.7,car=33.53,f1=103.5,falcon=108.,shuttle=157.,jet=250.,sound=343.,couch1=465.,bullet=945.,sr71=980.,moon=1022.,iss=7660.,apollo=11080.,voyager=17000.,couch2=29780.,parker=192000.,couch3=230000.,light=299792458.)      # meters in one second
def build(dur):
    t=0.; AT={}; GO={}; SC=[]
    for e in SEQ:
        if e[0]=="scene": SC.append((e[1],t))
        elif e[0]=="WAIT": t+=e[1]
        elif e[0]=="GO": t+=e[1]; [GO.__setitem__(k,round(t,3)) for k in e[2]]; t+=LONG.get(e[2][0],1.)
        else: t+=e[1]; AT[e[0]]=round(t,3); t+=dur[e[0]]
    t=round(t*30)/30; SC=[(n,round(a*30)/30) for n,a in SC]; return dict(AT=AT,GO=GO,DUR=dur,SHOTS=[(n,a,b) for (n,a),b in zip(SC,[a for _,a in SC[1:]]+[t])],END=t)
TX={e[0]:e[2] for e in SEQ if e[0] not in("scene","WAIT","GO")}
if __name__=="__main__":
    if "times" in sys.argv:
        import subprocess
        dur={k:round(float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{D}/audio/{k}.mp3"])),3) for k in TX}; T=build(dur); json.dump(T,open(D+"/times.json","w"),indent=0); print("end",T["END"]); [print(n,round(a,2),round(b,2)) for n,a,b in T["SHOTS"]]; print(T["GO"])
    else: json.dump([[k,x] for k,x in TX.items()],open(D+"/script.json","w"),indent=0); print(len(TX),"lines",sum(len(x.split()) for x in TX.values()),"words")
