"""writes meta.json for the 14 kitchen puzzles; chapter times come from the recordings"""
import sys,os,json; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); sys.argv=["x","times"]; import film
N=["Can your gut solve all 14?","1. Squares on a waffle","2. Six glasses","3. Ice on steel or wood","4. The cake that never dries out","5. One large or two medium","6. The greedy cup","7. Break a spaghetti","8. The pizza cut off center","9. Six glasses, level 2","10. The slice with the most crust","11. The peel of an orange","12. The tilted knife","13. Three cuts, one donut","14. A bagel in a knot","How many did you get?"]
z=0; C=[]
for (k,P_),q in zip(film.PARTS.items(),N): p=P_(f"{D}/{k}"); C.append(f"{int(z)//60}:{int(z)%60:02} {q}"); z+=len(p.F)/30
assert len(N)==len(film.PARTS)
T="14 Kitchen Puzzles Your Gut Gets Wrong, From Easy to IMPOSSIBLE"
PY='''# 8: one point, four straight cuts, equal angles - is it fair?
from math import cos, sin, pi, sqrt
off, n, share = 0.45, 20000, [0, 0]       # how far off center (1 = crust)
for k in range(8):
    for i in range(n):
        a = 0.3 + (k + (i + 0.5) / n) * pi / 4
        r = sqrt(1 - (off * sin(a)) ** 2) - off * cos(a)
        share[k % 2] += r * r / 2 * pi / 4 / n
print([round(100 * s / pi, 3) for s in share], "percent")'''
X=f"""One cut turns a bagel into a knot. A cup empties itself when you're greedy. And a spaghetti just won't break in two. A few seconds to guess, then you see what really happens, and why. No formulas. How many of the 14 does your gut get right?

{chr(10).join(C)}

How many did you get? Tell me in the comments, and tell me which one fooled you!

The small print, for the curious:
1: 16 + 9 + 4 + 1 = 30. The corner belongs to exactly one square of every size, so 26 are left.
2 and 9: Nothing overflows, as long as the pipe can carry away what the tap brings in.
3: With 20 °C all around. In ten minutes, a thick block of steel melts about 25 mm of ice, and oak about 1 mm.
4: Francis Galton, Cutting a Round Cake on Scientific Principles. Nature, 20 December 1906.
5: 18 × 18 = 324, and 12 × 12 + 12 × 12 = 288. The corner has 97 degrees.
6: The cup of Pythagoras, a siphon. He may not have invented it himself, but the cup is really old. https://en.wikipedia.org/wiki/Pythagorean_cup
7: Audoly and Neukirch, Physical Review Letters 95, 095505 (2005). How to get two pieces: MIT, 2018. https://news.mit.edu/2018/mit-mathematicians-solve-age-old-spaghetti-mystery-0813
8: The cuts need one common point and equal angles. https://en.wikipedia.org/wiki/Pizza_theorem
10: For a loaf that is a perfect ball. Archimedes, On the Sphere and Cylinder.
11: The thinner the strip, the closer it comes to the Euler spiral. Bartholdi and Henriques, Orange Peels and Fresnel Integrals. https://arxiv.org/abs/1202.3033
12: Villarceau circles. https://en.wikipedia.org/wiki/Villarceau_circles
13: Crumbs count. https://mathworld.wolfram.com/TorusCutting.html
14: The knot is called a trefoil. With two full turns, you get two rings that are linked twice. https://en.wikipedia.org/wiki/Trefoil_knot

A few lines of Python for puzzle 8:

{PY}

Animation and simulations made with my own code. Narration is an AI voice.

#math #puzzle #food"""
G=["math puzzles","kitchen puzzles","food puzzles","brain teaser","can you solve","riddles","math","pizza theorem","donut puzzle","bagel knot","spaghetti puzzle","greedy cup","pythagorean cup","siphon","which glass fills first","cutting puzzles","physics puzzles","science"]
if __name__=="__main__": json.dump(dict(title=T,description=X,tags=G),open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(len(T),"title",len(X.encode()),"bytes",sum(len(g)+(2 if " " in g else 0)+1 for g in G),"tags"); print("\n".join(C)); assert len(X.encode())<5000 and not any(q in X+T for q in "<>"); exec(PY)
