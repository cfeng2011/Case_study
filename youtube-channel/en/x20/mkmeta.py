"""meta.json for x20: title, description with chapters, the small print with sources (the fakes and the culprit are not named); comment.txt = the first comment"""
import json,os,sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); import data20 as D20
T=json.load(open(D+"/times.json")); mm=lambda t: f"{int(t)//60}:{int(t)%60:02}"; st=lambda n: next(a for m,s,a,b in T["ST"] if m==n); N=sum(len(D20.flags(n)) for n in D20.ROOMS)
CH=[("r1","Room 1: one of four"),("crime","Last night in the museum"),("r2","Room 2: the suns"),("r3","Room 3: the diagonals"),("r4","Room 4: the stars"),("list","What do the fakes have in common?"),("r5","Room 5: the crosses"),("r6","Room 6: the stripes"),("r7","Room 7: the zoo"),("vote","Who did it? Your guess"),("r8","Room 8: Europe"),("r9","Room 9: the whole world"),("board","The answer"),("closed","Wait. What about that one?")]
q=[st(a) for a,_ in CH]+[T["END"]]; q[0]=0; short=[(CH[i][0],int(q[i+1])-int(q[i])) for i in range(len(CH)) if int(q[i+1])-int(q[i])<10]; assert not short,short      # every chapter 10 seconds or longer
d=f"""Somebody broke into the flag museum and swapped nine flags. Nine rooms, {N} flags, nine fakes, and a clock. Can you find them all? And do you know who did it before we do?

How to play: one fake in every room. It hangs under the right name, but something on it is wrong: a color, a shape, a side. Count your points and write them in the comments!

"""+"\n".join(f"{mm(t)} {x}" for t,(a,x) in zip(q,CH))+f"""

RULES OF THE MUSEUM
- Every flag has its official shape and is seen from the front, with the pole on the left.
- Shades of color don't count. Many countries never fixed the exact shade.
- All other flags are real, even the strange ones.
- There is a hint in every room. Did you notice it?

The small print, for the curious (watch first!):
- Honduras went back to dark blue on January 27, 2026. Many websites still show the lighter flag.
- Chad and Romania look the same, but the blue of Chad is a little darker.
- Nepal has the only national flag that is not a rectangle. Switzerland and Vatican City have square ones.
- Denmark's flag is known as the oldest national flag still in use.

Flags: drawings from Wikimedia Commons (public domain)
Flags of the world: https://en.wikipedia.org/wiki/List_of_national_flags_of_sovereign_states
Suns: https://en.wikipedia.org/wiki/Sun_of_May
Crosses: https://en.wikipedia.org/wiki/Nordic_cross_flag
Honduras: https://en.wikipedia.org/wiki/Flag_of_Honduras
Chad: https://en.wikipedia.org/wiki/Flag_of_Chad
The flag in the hall: https://en.wikipedia.org/wiki/Flag_of_the_United_States

Music: computed note by note, with steel drums, a bandoneon, a sea shell and a detective's jazz trio.
Animation made with code. Narration is an AI voice.

#flags #geography #quiz"""
m=dict(title="One of These Flags Is FAKE... Can You Find It? (9 Levels)",description=d,tags=["flag quiz","find the fake flag","guess the flag","one of these flags is fake","flags of the world","spot the fake","spot the difference","fake flag","geography quiz","flag quiz hard","country flags","detective game","who did it","european flags","all flags of the world","play along","brain teaser","odd one out"])
assert len(m["title"])<=100 and len(d.encode())<=5000 and "<" not in d and ">" not in d,(len(m["title"]),len(d.encode())); json.dump(m,open(D+"/meta.json","w"),indent=1,ensure_ascii=False)
open(D+"/comment.txt","w").write("How many fakes did you find? 🔍 0 to 9, be honest! And two more questions: what is different about the flag in the hall? And did you spot the fake on the thumbnail? That one is not in the video 👀")
print(d); print(len(d.encode()),"bytes")
