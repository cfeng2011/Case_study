"""writes meta.json for the 14 physics puzzles; chapter times come from the recordings"""
import sys,os,json; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); sys.argv=["x","times"]; import film
N=["Can your gut solve all 14?","1. The broom sawed in two","2. The hot ring","3. Two balls, one bounce","4. Three holes in a bottle","5. Two balloons, one valve","6. 10 lb left, 10 lb right","7. The magnet in the copper pipe","8. The falling bottle","9. Pull the pedal backward","10. The mouse and the car","11. The train that goes backward","12. A 1-ton boat on one bucket","13. The handle in space","14. The wheel that doesn't fall","How many did you get?"]
z=0; C=[]
for (k,P_),q in zip(film.PARTS.items(),N): p=P_(f"{D}/{k}"); C.append(f"{int(z)//60}:{int(z)%60:02} {q}"); z+=len(p.F)/30
assert len(N)==len(film.PARTS)
T="14 Physics Puzzles That Look Like Magic, From Easy to IMPOSSIBLE"
PY='''# 10: what has to pull at the end of the rope to hold a 1,200-kilogram car?
from math import exp, pi
for turns in range(1, 11):
    grams = 1_200_000 / exp(0.25 * 2 * pi * (turns + 0.5))
    print(turns, "turns:", round(grams), "grams")'''
X=f"""A mouse that holds a car. A one-ton boat that floats on one bucket of water. A heavy wheel that should fall, and doesn't. A few seconds to guess, then you see what really happens, and why. No formulas. How many of the 14 does your gut get right?

{chr(10).join(C)}

How many did you get? Tell me in the comments, and tell me which one fooled you!

The small print, for the curious:
1: What has to be equal is weight times distance. Here 200 g × 45 cm on one side and 300 g × 30 cm on the other.
2: A steel ring that is 700 °C hotter is less than 1% bigger. That's why the ball almost fits before. Please don't try it with fire.
3: A basketball keeps about 77% of its speed when it bounces, a tennis ball about 75%. That gives 3.3 times the height. Perfect balls would give 9 times, and three of them 49 times. Keep your face away!
4: The jet lands 2 × √(depth × height) away, if the bottle stands on the ground.
5: With balloons of normal size. With very little air, or close to bursting, it can be different. https://en.wikipedia.org/wiki/Two-balloon_experiment
6: The sixteen horses of Magdeburg, 1656: https://en.wikipedia.org/wiki/Magdeburg_hemispheres
7: Lenz's law. The pipe is drawn open, so that you can see the magnet.
8: At the height of the space station, gravity is still about 90% as strong as down here.
9: With almost every bike. Only an extremely low gear can turn it around. https://www.simonsfoundation.org/2014/03/20/mathematical-impressions-the-bicycle-pulling-puzzle/
10: Every full turn makes you 4.8 times as strong (friction number 0.25). https://en.wikipedia.org/wiki/Capstan_equation
11: A wheel of 920 mm with an edge of 28 mm: down there it goes backward at 6% of the train's speed. In the video the edge is drawn much bigger.
12: Ten liters on 8.5 square meters of hull are a layer of 1.2 mm. https://www.scientificamerican.com/article/the-hydrostatic-paradox/
13: The tennis racket theorem, or Dzhanibekov effect. Handle and phone follow Euler's equations. https://en.wikipedia.org/wiki/Tennis_racket_theorem
14: The wheel follows the real equations of a spinning top. One round of the Earth's axis: 25,771.5 years, says NASA. https://en.wikipedia.org/wiki/Axial_precession

A few lines of Python for puzzle 10 (a mouse weighs about 20 grams):

{PY}

Animation and simulations made with my own code. Narration is an AI voice.

#physics #puzzle #science"""
G=["physics puzzles","physics","science puzzles","brain teaser","can you solve","physics tricks","gyroscope","precession","tennis racket theorem","dzhanibekov effect","lenz law","magnet copper pipe","capstan equation","hydrostatic paradox","free fall","bicycle puzzle","riddles","science"]
if __name__=="__main__": json.dump(dict(title=T,description=X,tags=G),open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(len(T),"title",len(X.encode()),"bytes",sum(len(g)+(2 if " " in g else 0)+1 for g in G),"tags"); print("\n".join(C)); assert len(X.encode())<5000 and not any(q in X+T for q in "<>")
