"""writes meta.json for the 12 physics puzzles; chapter times come from the recordings"""
import sys,os,json; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); sys.argv=["x","times"]; import film
N=["Can your gut solve all 12?","1. Ball, disk, or ring","2. A finger in the water","3. The longer track","4. The slinky that hangs in the air","5. The balloon in the car","6. The loop","7. Anchor overboard","8. Three slides","9. The same slide, three starts","10. The Earth stops","11. A hole through the Earth","12. The sprinkler that sucks","How many did you get?"]
z=0; C=[]
for (k,P_),q in zip(film.PARTS.items(),N): p=P_(f"{D}/{k}"); C.append(f"{int(z)//60}:{int(z)%60:02} {q}"); z+=len(p.F)/30
T="12 Physics Puzzles That Fool Almost Everyone (No. 12 Took 140 Years)"
PY="""# 1: who rolls down first?
from math import sqrt
for name, k in (("ball", 2/5), ("disk", 1/2), ("ring", 1)):
    print(name, round(sqrt(1 + k), 2))

# 6: how fast are you at the top of the loop?
for height in (0.5, 1.0, 1.15, 1.25):
    print(f"start at {height:.0%}: {sqrt(max(0, height - 1) * 4):.0%} of the speed you need")

# 8: three slides, 2 meters high
from math import pi
g, r = 9.81, 1.0
print("curve:", round(pi * sqrt(r / g), 2), "s")
print("steep:", round(sqrt(4 * r / g) + pi * r / sqrt(4 * g * r), 2), "s")
print("straight:", round(sqrt(2 * (4 + pi ** 2) * r / (2 * g)), 2), "s")"""
X=f"""A balloon that flies the wrong way. A spring that hangs in the air. And a garden sprinkler that blew up Richard Feynman's experiment and wasn't explained until 2024. A few seconds to guess, then you see what really happens. No formulas. How many of the 12 does your gut get right?

{chr(10).join(C)}

How many did you get? Tell me in the comments, and tell me which one fooled you!

The small print, for the curious:
1: Ball, disk and ring need 1.18, 1.22 and 1.41 times as long as something that slides down without friction. Size and weight cancel out.
2: Archimedes: the water pushes your finger up with the weight of the water it replaces, and your finger pushes back just as hard. Five centimeters of finger are about 10 grams on a kitchen scale.
3: Both marbles have the same speed at the end, but the lower one was faster all the way through the dip. With a lot of friction, or a dip that is too deep, it can lose its lead.
4: A slinky that hangs one meter longer than when it's closed takes about a quarter of a second to close. Until then, nothing changes at the bottom.
5: Air weighs about 7 times as much as helium.
6: Without friction, for a rider who slides. A rolling ball has to start at 135%, because it also has to spin.
7: Iron weighs 7.87 times as much as water.
8 and 9: The curve is a cycloid, the path of a point on a rolling wheel. Christiaan Huygens found the tie in 1659. Johann Bernoulli asked for the fastest slide in 1696, and Newton solved it in one night: https://mathshistory.st-andrews.ac.uk/HistTopics/Brachistochrone/
10: The numbers are 1,040 mph at the equator and 790 mph in New York. Nothing could really stop the Earth that quickly.
11: 38 minutes and 11 seconds with the measured density of the real Earth (Alexander Klotz, 2015), without air. With the same density everywhere it would be 42 minutes.
12: Ernst Mach wrote about it in 1883. Feynman tells the story of the exploding bottle in "Surely You're Joking, Mr. Feynman!". The experiment of 2024 is by Kaizhe Wang, Brennan Sprinkle, Mingxuan Zuo and Leif Ristroph, at New York University: https://doi.org/10.1103/PhysRevLett.132.044003
Each jet pushes back on its arm, like a rocket turned inside out. Head-on, the two pushes would cancel. But the curved arms press the water to the outside, so the jets come in a little off-center.
The water inside the sprinkler in my video is a simplified flow calculation, and the jets miss each other by more than in the lab, so that you can see it. Where it says "10× speed", the turning is shown ten times as fast.

Check it yourself (Python):

{PY}

Animation and simulations made with my own code. Narration is an AI voice.

#physics #puzzle #science"""
G=["physics puzzles","physics","puzzle","puzzles","brain teaser","can you solve","reverse sprinkler","feynman sprinkler","helium balloon in car","slinky drop","brachistochrone","loop the loop","hole through the earth","what if the earth stopped spinning","intuition","science","physics riddles"]
json.dump(dict(title=T,description=X,tags=G),open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(len(T),"title",len(X.encode()),"bytes; brackets:",any(q in X+T for q in "<>")); print("\n".join(C)); print("film",round(z,1))
