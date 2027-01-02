"""writes meta.json for the 11 car secrets; chapter times come from the recordings"""
import sys,os,json; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); sys.argv=["x","times"]; import film
N=["Your car has 11 secrets","1. Which side is the gas cap on?","2. The black dots in the windshield","3. The tire that grips better","4. How the pump knows when it's full","5. How the seat belt knows when to lock","6. Gas and brake together","7. The balloon that goes the wrong way","8. Wheels that don't touch the road","9. Two cars, head-on","10. 70 stops. And 100?","11. One engine, two speeds","How many did you get?"]
z=0; C=[]
for (k,P_),q in zip(film.PARTS.items(),N): p=P_(f"{D}/{k}"); C.append(f"{int(z)//60}:{int(z)%60:02} {q}"); z+=len(p.F)/30
assert len(N)==len(film.PARTS)
T="Why Does Your Windshield Have Black Dots? 11 Car Secrets, From Easy to IMPOSSIBLE"
X=f"""Why are there little black dots on every windshield? How does your seat belt know when to lock? And what happens if you press the gas and the brake at the same time? One car, eleven secrets, from easy to impossible. You get a few seconds to guess, then you see what really happens, and why. How many of the 11 does your gut get right?

{chr(10).join(C)}

How many did you get? Tell me in the comments, and tell me which one fooled you!

The small print, for the curious:
1: Jim Moylan, a designer at Ford, had the idea in April 1986, after he picked the wrong side in the rain. https://jalopnik.com/the-inventor-of-the-little-arrow-that-tells-you-what-si-1829601068
2: The black band is a ceramic paint called frit. https://en.wikipedia.org/wiki/Windshield
3: On a dry road only! In the rain a smooth tire floats on the water. https://en.wikipedia.org/wiki/Racing_slick
4: The thin skin is called a diaphragm. US patent 4,130,148. https://patents.google.com/patent/US4130148
5: Simplified. There are two locks: one listens to the belt, the other one to the car. https://en.wikipedia.org/wiki/Seat_belt
6: A test by Car and Driver, from 70 miles an hour. https://cei.org/blog/can-a-runaway-toyota-be-stopped-with-the-brakes/ And what Toyota tells you to do: https://media.toyota.ca/en/releases/2010/sticking-accelerator-pedal---what-to-do-in-the-event-of-unwanted-acceleration.html
7: Air is about seven times as heavy as helium. Try it as a passenger, with closed windows.
8: They are called lift axles. https://en.wikipedia.org/wiki/Axle#Lift_axle
9: For two equal cars. MythBusters crashed real ones. https://en.wikipedia.org/wiki/MythBusters_(2010_season)
10: The square root of 100 × 100 minus 70 × 70 is 71.4. https://en.wikipedia.org/wiki/Braking_distance
11: It is called a differential. https://en.wikipedia.org/wiki/Differential_(mechanical_device)

Animation made with my own code. Narration is an AI voice.

#cars #science #puzzle"""
G=["car secrets","car facts","windshield black dots","how does a differential work","how seat belts work","gas and brake at the same time","head on collision","how a car works","braking distance","hidden car features","everyday objects","science","physics","brain teaser","how it works","3d animation","fun facts"]
if __name__=="__main__": json.dump(dict(title=T,description=X,tags=G),open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(len(T),"title",len(X.encode()),"bytes",sum(len(g)+(2 if " " in g else 0)+1 for g in G),"tags"); print("\n".join(C)); assert len(T)<=100 and len(X.encode())<5000 and not any(q in X+T for q in "<>")
