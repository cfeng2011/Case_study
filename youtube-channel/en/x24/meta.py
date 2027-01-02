"""writes meta.json for the 12 impossible puzzles; chapter times come from the recordings"""
import sys,os,json; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); sys.argv=["x","times"]; import film
N=["Can your gut solve all 12?","1. Holes in a straw","2. Two clips and a dollar","3. The cut roll","4. The ring with half a twist","5. A quarter through a dime","6. Jump through a postcard","7. The floor is lava","8. Two glued rings","9. Three rings, no two linked","10. A cube through a cube","11. The Mona Lisa on two nails","12. Unlink the rubber rings","How many did you get?"]
z=0; C=[]
for (k,P_),q in zip(film.PARTS.items(),N): p=P_(f"{D}/{k}"); C.append(f"{int(z)//60}:{int(z)%60:02} {q}"); z+=len(p.F)/30
T="12 Puzzles That Look IMPOSSIBLE (But All of Them Work)"
PY='''# 11: take away any nail, and nothing is left of the string
def undo(turns):
    left = []
    for t in turns:
        if left and left[-1] == t.swapcase():
            left.pop()          # one way and straight back again
        else:
            left.append(t)
    return "".join(left)

for name, turns in (("2 nails", "rbRB"), ("3 nails", "ryRYbyrYRB")):
    for nail in sorted(set(turns.lower())):
        rest = "".join(t for t in turns if t.lower() != nail)
        print(name, "without", nail + ":", undo(rest) or "nothing, it falls")'''
X=f"""A postcard that you can jump through. A cube that goes through a cube of the same size. Two linked rings that come apart without a single cut. A few seconds to guess, then you see how it works. No formulas. How many of the 12 does your gut get right?

{chr(10).join(C)}

How many did you get? Tell me in the comments, and tell me which one fooled you!

The small print, for the curious:
1: Mathematicians count the holes of a surface by squeezing and stretching it. A straw becomes a ring, a T-shirt a disk with three holes, and pants a disk with two.
2: Fold the bill like an S. One clip holds the front two layers, the other one the back two, with both clips on the same long edge. Hold both ends and pull quickly.
3: A plane cuts a cylinder in an ellipse, and when you unroll it, the height of the edge is radius times the slope times the sine of the way around. On a thick roll every wave is a little longer than the one before.
4: The half twist makes it a Möbius strip. After the first cut the long ring has four half twists. That's why the second cut gives two rings that are linked.
5: A dime is 0.705 inches wide and a quarter 0.955. Half the edge of a dime-sized hole is 0.705 × π / 2 = 1.107 inches. The paper bends, but nothing is stretched.
6: A postcard of 4 by 6 inches, with a cut every quarter inch. Thinner strips make the loop even longer.
7: A rectangle can be changed like this whenever the steps fit: 9 × 4 has steps of 3 by 2, and 16 × 9 has steps of 4 by 3.
8: Two untwisted rings give a square, as long as both rings are equally long. With half a twist in each ring, one to the left and one to the right, you get two linked hearts.
9: These are the Borromean rings. Links of any number of loops that all come apart when one is cut are called Brunnian links: https://en.wikipedia.org/wiki/Brunnian_link
10: Prince Rupert won the bet in the 17th century, and John Wallis wrote it down. Pieter Nieuwland found the biggest cube that fits: 6.07% bigger. https://en.wikipedia.org/wiki/Prince_Rupert%27s_cube
11: The picture is the Mona Lisa by Leonardo da Vinci (public domain). How to hang a picture on any number of nails: Erik Demaine and others, "Picture-Hanging Puzzles", https://arxiv.org/abs/1203.3602
12: It only works with something soft that can be stretched as much as you like. Mathematicians call it an isotopy.

A few lines of Python for puzzle 11 (small letter: around the nail one way, capital: the other way):

{PY}

Animation and simulations made with my own code. Narration is an AI voice.

#puzzle #math #brainteaser"""
G=["impossible puzzles","puzzles","math puzzles","brain teaser","can you solve","topology","mobius strip","borromean rings","prince rupert's cube","picture hanging puzzle","mona lisa puzzle","walk through a postcard","paper clip trick","how many holes does a straw have","riddles","visual puzzles","math"]
if __name__=="__main__": json.dump(dict(title=T,description=X,tags=G),open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(len(T),"title",len(X),"description",sum(len(g)+(2 if " " in g else 0)+1 for g in G),"tags"); print("\n".join(C)); assert len(X.encode())<5000 and not any(q in X+T for q in "<>")
