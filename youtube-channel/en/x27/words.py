"""The narration and the clock of x27. SEQ: ("S",shot) starts a shot; (key,pause before,text) is a spoken line; ("GUESS",seconds) is time to think; ("WAIT",seconds).
`python3 words.py` writes script.json; `python3 words.py times` measures the recordings and writes times.json (read by stage.py and film.py)."""
import json,os,sys,subprocess
D=os.path.dirname(os.path.abspath(__file__))
SEQ=[("S","sA"),
("q",.35,"This bagel was cut just once. And now it's two rings that can't let go of each other."),
("a2",.45,"This one was cut once, too. It's tied in a knot. And this one? One cut, and it's a star."),
("a3",.55,"There's no glue, and no trick. The knife just turns a little on its way around. So how weird can it get? Guess first, then check."),
("S","sB"),
("b1",.70,"Let's start with breakfast. The knife goes around once, and it doesn't turn at all. Two halves, and they come apart. Boring."),("WAIT",.5),
("b2",.60,"Now the same cut again. But on the way around, we slowly turn the knife: half a turn. How many pieces do you get?"),("GUESS",4.),
("b3",.35,"Just one! Follow the red ball. Once around, and it's on the other side of the cut. Twice around, and it's back home. So it's all one piece, twice as long."),
("S","sC"),
("c1",.80,"Next try. This time, the knife makes one full turn. What do you get now?"),("GUESS",4.),
("c2",.35,"Two pieces again. But now, they can't leave! Each ring goes right through the hole of the other one. And yes, you can do this with a real bagel."),
("S","sD"),
("d1",.80,"One and a half turns. So, is it one piece, or two?"),("GUESS",3.),
("d2",.35,"One. But look at it. It's a knot! It's called the trefoil, and it's the simplest knot there is. You can pull on it all day. It never comes undone."),
("S","sE"),
("e1",.80,"So here's the rule. Whole turns: always two rings. Half a turn more: always one piece."),
("e2",.60,"Two turns: two rings again, but now they hold on to each other twice. Two and a half turns: a star, with five points."),
("e3",.60,"Three and a half: seven points. So how many points do you get with ten and a half turns?"),("GUESS",4.),
("e4",.35,"Twenty-one! Still one bagel. Still one cut."),
("S","sF"),
("f1",.90,"Okay, now two knives, crossed like an X. They go around once, with one full turn. How many rings will that be?"),("GUESS",4.),
("f2",.35,"Four! And it's not a chain. Every ring goes through all the other three."),
("f3",.55,"And with three knives? Six rings. And every one goes through the other five."),
("S","sG"),
("g1",.90,"And this is a knife with three blades, like the letter Y. It only makes two thirds of a turn. What comes out is one long piece that goes around three times."),
("g2",.50,"It looks like something completely new. But watch what happens when we pull it into another shape."),("WAIT",1.6),
("g3",.30,"It's the trefoil again! Two totally different cuts, and they hide the very same knot."),
("S","sH"),
("h1",.90,"So can you get every knot out of a bagel? Here's one that sailors use all the time: the figure eight knot. Which cut makes this one?"),("GUESS",4.),
("h2",.35,"None of them! Use as many blades as you like, and turn them as often as you like. It never comes out."),
("h3",.45,"All the bagel knots fit on the skin of a donut, without ever crossing themselves. This one doesn't."),
("S","sI"),
("i1",.90,"Now here's the crazy part. This also happens without a bagel. In 2013, two physicists in Chicago tied water into exactly these two shapes: two linked rings, and the trefoil knot."),
("S","sJ"),
("i2",.80,"And it's happening inside you right now. Most bacteria keep their DNA in one big ring. When they copy it, they get two rings. And the rings are linked! So the bacterium can't split."),
("i3",.50,"Its solution: tiny scissors. They cut one ring open, pull the other one through the gap, and glue it shut again."),
("i4",.60,"Some antibiotics work by jamming exactly these scissors. And then the bacteria are stuck."),
("S","sK"),
("j1",.90,"So: one bagel, one cut, one full turn. Two rings that stay together forever."),
("j2",.60,"How many did your gut get right? Tell me in the comments. And if you like to guess first, and check later: there's a new puzzle here every day."),("WAIT",3.2)]
if __name__=="__main__":
    if len(sys.argv)<2: json.dump([[k,x] for k,_,x in [q for q in SEQ if len(q)==3]],open(D+"/script.json","w"),indent=0,ensure_ascii=False); print(sum(len(q[2].split()) for q in SEQ if len(q)==3),"words")
    else:
        t=0.; AT={}; DUR={}; G=[]; S=[]
        for q in SEQ:
            if q[0]=="S": t0=t+(.35 if S else 0.); S and S[-1].append(t0); S.append([q[1],t0])
            elif q[0]=="GUESS": G.append([round(t+.25,3),q[1]]); t+=.25+q[1]
            elif q[0]=="WAIT": t+=q[1]
            else: d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{D}/audio/{q[0]}.mp3"])); t+=q[1]; AT[q[0]]=round(t,3); DUR[q[0]]=round(d,3); t+=d
        S[-1].append(t); json.dump(dict(AT=AT,DUR=DUR,GUESS=G,SHOTS=S,END=round(t,3)),open(D+"/times.json","w"),indent=0); print("total",round(t,1)); [print(n,round(a,2),round(b,2),round(b-a,1)) for n,a,b in S]; print("guesses",G)
