"""writes meta.json for the 11 home secrets; chapter times come from the recordings"""
import sys,os,json; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); sys.argv=["x","times"]; import film
N=["Your home has 11 secrets","1. The loose hook on your tape measure","2. Open a zip tie without cutting it","3. Which key opens the lock?","4. How the stripes get on your toothpaste","5. New battery or used battery?","6. 60 watts against 100 watts","7. A rug that's too long and too narrow","8. How a sewing machine ties two threads","9. How the balls get into a ball bearing","10. When all the elevator cables snap","11. Fold a piece of paper 42 times","How many did you get?"]
z=0; C=[]
for (k,P_),q in zip(film.PARTS.items(),N): p=P_(f"{D}/{k}"); C.append(f"{int(z)//60}:{int(z)%60:02} {q}"); z+=len(p.F)/30
assert len(N)==len(film.PARTS)
T="Why Is the Hook on a Tape Measure Loose? 11 Secrets of Everyday Things, From Easy to IMPOSSIBLE"
X=f"""Why does the hook on your tape measure wobble? Which key opens this lock? And how do you open a zip tie without cutting it? Eleven things from your home, and every one has a secret, from easy to impossible. You get a few seconds to guess, then you see what really happens, and why. How many of the 11 does your gut get right?

{chr(10).join(C)}

How many did you get? Tell me in the comments, and tell me which one fooled you!

The small print, for the curious:
1: The hook slides exactly as far as it is thick. https://www.thisoldhouse.com/tools/21015038/what-makes-it-wiggle
2: Watch your fingers! Zip ties: Thomas & Betts, 1958. https://en.wikipedia.org/wiki/Cable_tie
3: A pin tumbler lock. Most of them have five or six pins. https://en.wikipedia.org/wiki/Pin_tumbler_lock
4: The classic tube. The brand in the video doesn't exist. https://www.aip.org/inside-science/how-the-toothpaste-got-its-stripes
5: For normal alkaline batteries only, never for lithium. https://www.princeton.edu/news/2015/03/30/battery-bounce-test-often-bounces-target
6: Bulbs with a glowing wire, one after the other. Please don't try it with the current from your wall. https://web.physics.ucsb.edu/~lecturedemonstrations/Composer/Pages/64.36.html
7: It only works because 9 and 16 are neighboring square numbers. https://nrich.maths.org/6228
8: The spinning part is called a rotary hook. https://en.wikipedia.org/wiki/Rotary_hook
9: The Conrad way to put a bearing together. https://en.wikipedia.org/wiki/Ball_bearing
10: Built for 350 feet per minute, about one meter. https://www.dir.ca.gov/Title8/3036.html
11: 0.1 millimeters, doubled 42 times, is 273,000 miles. https://en.wikipedia.org/wiki/Mathematics_of_paper_folding

Animation made with my own code. Narration is an AI voice.

#howitworks #science #puzzle"""
G=["tape measure hook","everyday objects","things you didn't know","how it works","zip tie","how a lock works","striped toothpaste","battery bounce test","sewing machine","ball bearing","elevator","fold paper 42 times","hidden features","science","physics","brain teaser","3d animation","fun facts"]
if __name__=="__main__": json.dump(dict(title=T,description=X,tags=G),open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(len(T),"title",len(X.encode()),"bytes",sum(len(g)+(2 if " " in g else 0)+1 for g in G),"tags"); print("\n".join(C)); assert len(T)<=100 and len(X.encode())<5000 and not any(q in X+T for q in "<>")
