"""writes meta.json for the 10 pencil secrets; chapter times come from the recordings"""
import sys,os,json; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); sys.argv=["x","times"]; import film
N=["How does the lead get inside?","1. Through a bag of water","2. The wave in the paint","3. Draw a wire","4. The sharpener with two holes","5. How much one pencil writes","6. One side stays wood","7. How the lead gets in","8. Why six sides","9. The million dollar space pen","10. Stand on its tip","How many did you get?"]
z=0; C=[]
for (k,P_),q in zip(film.PARTS.items(),N): p=P_(f"{D}/{k}"); C.append(f"{int(z)//60}:{int(z)%60:02} {q}"); z+=len(p.F)/30
assert len(N)==len(film.PARTS)
T="How Does the Lead Get Inside a Pencil? 10 Secrets, From Easy to IMPOSSIBLE"
X=f"""Nobody drills a hole into a pencil. So how does the lead get inside? And can a pencil stand on its own tip? One simple pencil, ten little secrets, from easy to impossible. You get a few seconds to guess, then you see what really happens, and why. How many of the 10 does your gut get right?

{chr(10).join(C)}

How many did you get? Tell me in the comments, and tell me which one fooled you!

The small print, for the curious:
1: Use a zip bag, water and sharp pencils, and do it over a sink. https://www.kiwico.com/diy/stem/quick-easy-experiments/pencil-trick
2: The sharpener cuts a cone, and the edges of a six-sided pencil are farther out than its sides. That is the whole secret.
3: A soft pencil, a small 9-volt battery and an LED. Never a wall socket! University of Washington, Draw a Circuit. https://www.cei.washington.edu/lesson-plans-resources/draw-a-circuit-fun-with-graphite
4: It is called a two-step or long point sharpener. https://kum.net/en/shop/automatic-as-3
5: The novel was To Kill a Mockingbird, 100,388 words, copied in Hollidaysburg, Pennsylvania. https://www.discovermagazine.com/technology/discover-proven-wrong-one-pencil-can-write-a-book The line: 3.8 miles, measured on a treadmill. https://laughingsquid.com/how-far-pencil-can-draw-line/
6: David Rees, How to Sharpen Pencils, page 30.
7: Usually eight or nine grooves next to each other. https://science.howstuffworks.com/innovation/science-questions/question465.htm
8: About eight round pencils from a board, but nine with six sides. https://www.distractify.com/p/why-are-pencils-hexagonal The drawing of the board: US patent 6,179,502.
9: The ink is pushed by nitrogen gas. Scientific American, Fact or Fiction. https://www.scientificamerican.com/article/fact-or-fiction-nasa-spen/ Picture of the Earth: NASA Blue Marble.
10: The center of mass sits below the tip, so it swings like a pendulum. https://sciencedemonstrations.fas.harvard.edu/presentations/balancing-forks

Animation made with my own code. Narration is an AI voice.

#pencil #science #puzzle"""
G=["how pencils are made","how does the lead get in a pencil","pencil","pencil secrets","why are pencils hexagonal","space pen","nasa pencil","pencil sharpener","graphite circuit","balancing forks","pencil through bag of water","everyday objects","science","brain teaser","how it's made","3d animation","fun facts"]
if __name__=="__main__": json.dump(dict(title=T,description=X,tags=G),open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(len(T),"title",len(X.encode()),"bytes",sum(len(g)+(2 if " " in g else 0)+1 for g in G),"tags"); print("\n".join(C)); assert len(T)<=100 and len(X.encode())<5000 and not any(q in X+T for q in "<>")
