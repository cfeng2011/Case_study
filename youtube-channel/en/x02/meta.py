"""meta.json for x02"""
import json,os
D=os.path.dirname(os.path.abspath(__file__))
T="What If One Ant Doubled Every 3 Seconds?"
X='''One ant. Every three seconds, it doubles. How long until all the ants weigh more than the Earth: 5 minutes, 5 days or 5 years? Guess first, then watch. This film runs in real time, and the clock never stops.

0:00 This is Anthony
0:30 1,024 ants
1:00 A million ants and a cat
1:30 A billion ants
1:44 The garden
2:12 New York
2:45 More ants than in nature
3:24 Mount Everest
3:33 The Earth has a problem
4:28 The big scale
5:06 How long until the Sun?
5:45 It lights up
6:15 Too heavy for light
6:31 The Milky Way
6:44 Can that really happen?

What did your gut say? Tell me in the comments. And tell me what we should double next.

The small print, for the curious:
Every time and every weight on the screen comes from one line of math: 5 milligrams × 2^n, one doubling every 3 seconds.
One ant: 5 milligrams, a fairly big worker. With a 1-milligram ant, everything happens 6 to 9 seconds later.
Tons are metric tons. The heap: loosely piled ants, 600 kg per cubic meter, slopes of 30 degrees.
The Empire State Building weighs 365,000 US tons, which is 331,000 metric tons: https://www.esbnyc.com/about/facts-figures
All ants in nature: about 20 quadrillion (Schultheiss and others, 2022): https://pmc.ncbi.nlm.nih.gov/articles/PMC9546634
Everything alive: about 550 billion tons of carbon (Bar-On, Phillips, Milo, 2018). With everything else that living things are made of, above all water, that is roughly 2 trillion tons.
Air, oceans, Moon, Earth, Jupiter, Sun: NASA fact sheets.
The star: a ball of gas starts to shine like a star at about 8 percent of the mass of the Sun. We pretend that ants burn just as well.
The black hole: nobody knows exactly when a ball like this gives up, so 6:15 is our pick. At 7:18 at the latest there is no way around it: that many ants would fit inside their own black hole.
The universe: all ordinary matter we can see, 1.5 × 10^53 kg. With dark matter it takes 6 more seconds.
Bacteria: E. coli, 1 picogram each, one doubling every 20 minutes.
In the wide shots, Anthony, the cat and their friends are drawn much bigger than they are. Otherwise you couldn't see them.

Check it yourself (Python):

from math import ceil, log2
ant = 0.000005  # kilograms
things = {"a nickel": 0.005, "a cat": 5, "an elephant": 5000, "the Great Pyramid": 6e9, "all people": 5e11, "the Moon": 7.35e22, "the Earth": 5.97e24, "the Sun": 1.99e30, "the Milky Way": 3e42, "the universe": 1.5e53}
for name, kg in things.items():
    n = ceil(log2(kg / ant))
    print(name, "after", n, "doublings:", 3 * n // 60, "min", 3 * n % 60, "s")

Animation generated with code. Narration is an AI voice.

#math #whatif #3danimation'''
G=["what if","doubling","exponential growth","ants","ant","doubled every 3 seconds","what if it doubled","powers of two","3d animation","size comparison","weight comparison","mass comparison","math","science","black hole","universe","earth","real time"]
assert len(T)<=100 and len(X.encode())<=5000 and "<" not in X and ">" not in X and sum(len(g)+3 for g in G)<480,(len(X.encode()),sum(len(g)+3 for g in G))
json.dump(dict(title=T,description=X,tags=G),open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(len(T),len(X.encode()),sum(len(g)+3 for g in G))
