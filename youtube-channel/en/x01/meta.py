"""writes meta.json for the 12-puzzle film; chapter times come from the recordings"""
import sys,os,json; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); sys.argv=["x","times"]; import film
N=["Can you solve all 12?","1. Cake for eight","2. One pizza, four cuts","3. The blanket with a hole","4. Seven nights, one gold chain","5. The square cake","6. The hole in the roof","7. Two blankets, one bed","8. A star with one cut","9. The cube of cheese","10. The triangle table","11. The bagel","12. The round table","How many did you solve?"]
z=0; C=[]
for (k,P_),q in zip(film.PARTS.items(),N): p=P_(f"{D}/{k}"); C.append(f"{int(z)//60}:{int(z)%60:02} {q}"); z+=len(p.F)/30
T="12 Cutting Puzzles, From Easy to IMPOSSIBLE"
X=f"""One straight cut turns a square of paper into a perfect star. One cut turns a bagel into two linked rings. And the last puzzle stayed open for 65 years. Four seconds to think, then the answer. How many of the 12 can you solve?

{chr(10).join(C)}

How many did you get? Tell me in the comments, and tell me which one fooled you. If you try one at home, start with the bagel.

The small print, for the curious:
1: The third cut goes through all four pieces at once, so every cut doubles the number. Ten cuts would make 1,024.
2: The most pieces with n straight cuts: n × (n + 1) / 2 + 1. With 5 cuts it's 16.
3: 6 × 12 patches minus a hole of 8 are 64, and 64 = 8 × 8.
4: Open link 3 and you have 1, 2 and 4. Every number up to 7 is a sum of those. Two cuts are enough for 23 links.
5: Every piece is made of triangles that reach from the edge to the middle, and they are all equally high.
6: The cross has 5 little squares, so the big square has a side of √5, and that's exactly how long both cuts are.
7: One of the oldest proofs of the Pythagorean theorem. It works with any two squares.
8: Any shape with straight sides can be made with folding and one straight cut. Erik Demaine, Martin Demaine and Anna Lubiw proved it: https://erikdemaine.org/foldcut/
9: The cut has to go through the middle of the cube, at right angles to the line from corner to corner.
10: Henry Dudeney's puzzle, more than 100 years old. That three pieces can't do it was proved in 2024: https://arxiv.org/abs/2412.03865
11: George Hart's bagel: https://georgehart.com/bagel/bagel.html
12: Alfred Tarski's question from 1925. Dubins, Hirsch and Karush showed in 1963 that it can't work with scissors. Miklós Laczkovich proved in 1990 that it does work with pieces that no scissors could cut. His estimate: about 10^50 pieces, moved without turning a single one. The dust in the video is only a picture. Nobody can draw the real pieces.

Check it yourself (Python):

# 2: most pieces with n cuts
for n in range(1, 11):
    print(n, "cuts:", n * (n + 1) // 2 + 1, "pieces")

# 4: which nights can you pay with 1, 2 and 4?
from itertools import combinations
links = [1, 2, 4]
print(sorted(sum(c) for k in (1, 2, 3) for c in combinations(links, k)))

# 12: how big is the square?
from math import pi, sqrt
print("radius 1 meter, side:", round(sqrt(pi), 4), "meters")

Animation generated with code. Narration is an AI voice.

#puzzle #math #brainteaser"""
G=["puzzle","puzzles","cutting puzzles","math puzzles","brain teaser","brain teasers","riddles","can you solve","geometry puzzles","linked bagel","fold and cut","star with one cut","pizza cutting puzzle","squaring the circle","dissection puzzle","dudeney","math"]
json.dump(dict(title=T,description=X,tags=G),open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(len(T),"title",len(X.encode()),"bytes; brackets:",any(q in X+T for q in "<>")); print("\n".join(C)); print("film",round(z,1))
