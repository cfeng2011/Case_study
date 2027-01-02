"""meta.json for x27"""
import json,os
D=os.path.dirname(os.path.abspath(__file__))
T="1 Cut Turns a Bagel Into a Knot (And It Gets Weirder)"
X='''One bagel, one cut. If the knife turns a little on its way around, you get two rings that can't let go of each other, a knot, or a star with 21 points. A few seconds to guess each time, then you see what comes out. And then the very same shapes turn up in a tank of water, and inside you.

0:00 Cut just once
0:20 Breakfast, and half a turn
0:49 One full turn
1:07 One and a half turns
1:24 The rule, and the stars
1:52 Two knives, three knives
2:13 A knife like a Y
2:36 The knot that no cut makes
3:01 Knots made of water
3:14 The scissors inside you
3:39 One bagel, one cut

How many did your gut get right? Tell me in the comments!

Try it yourself: take a bagel with a big hole and a thin, pointed knife. Push it through to the middle, go around slowly, and turn it evenly. Mind your fingers.

The small print, for the curious:
The idea of linked and knotted bagels comes from the mathematician and sculptor George Hart ("Mathematically Correct Breakfast"), and so do the two different cuts that both give a trefoil: https://georgehart.com/bagel/knot.html
Why no cut gives the figure eight knot: every piece runs evenly around a ring inside the bagel. Mathematicians call such knots torus knots, and the figure eight knot isn't one of them.
Knots in water: Dustin Kleckner and William Irvine, Creation and dynamics of knotted vortices, Nature Physics 9 (2013): https://www.nature.com/articles/nphys2560 . They are rings of spinning water, made visible with tiny air bubbles.
The scissors in bacteria are an enzyme, topoisomerase IV: https://en.wikipedia.org/wiki/Topoisomerase_IV . Quinolone antibiotics such as ciprofloxacin jam it and a close relative. The picture is simplified: the real ring is hundreds of times longer than the bacterium and folded up very tightly. And a few bacteria have DNA that isn't a ring.

Check it yourself (Python):

from math import gcd
# a straight knife cuts to both sides of the middle, so it has 2 blades
for blades, turns in [(2, 0), (2, 0.5), (2, 1), (2, 1.5), (2, 2), (2, 2.5), (2, 3.5), (2, 10.5), (4, 1), (6, 1), (3, 2/3)]:
    steps = round(blades * turns)       # so many places further after one trip
    pieces = gcd(blades, steps)
    print(blades, "blades,", round(turns, 2), "turns:", pieces, "piece(s), each goes around", blades // pieces, "time(s)")

With a straight knife, the number of steps is also the number of points of the star: 5, 7 or 21.

Animation generated with code. Narration is an AI voice.

#math #bagel #topology #3danimation'''
G=["bagel","bagel knot","linked bagel","mobius bagel","how to cut a bagel","one cut","topology","knot theory","trefoil knot","figure eight knot","torus knot","math","math puzzle","brain teaser","guess the answer","3d animation","vortex knot","dna knots"]
assert len(T)<=100 and len(X.encode())<=5000 and "<" not in X and ">" not in X and sum(len(g)+3 for g in G)<480,(len(X.encode()),sum(len(g)+3 for g in G))
json.dump(dict(title=T,description=X,tags=G),open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(len(T),len(X.encode()),sum(len(g)+3 for g in G))
