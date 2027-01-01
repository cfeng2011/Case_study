"""meta.json for x08: title, description with the small print and the exact odds, tags; comment.txt = the first comment"""
import json,os,itertools,abc8 as A; D=os.path.dirname(os.path.abspath(__file__)); T=json.load(open(D+"/times.json")); S={k:a for k,a,b in T["SHOTS"]}; mm=lambda t: f"{int(t)//60}:{int(t)%60:02}"; L=A.EX["lottery"]; U=A.EX["upside"]; w=L["win"]; O=sorted(w,key=w.get,reverse=True); R=A.recipe(); AL=list(A.LS)
CH=[("open","One letter, 166 countries"),("rules","How the letter lottery works"),("x","The first ball"),("a","The worst ball of all"),("fin","The last three"),("odds","Every possible game, checked"),("never","84 countries that can never win"),("up","Upside down: you need the letter"),("four","4 letters, 1 country left"),("cta","Your turn")]
four=[q for q in itertools.combinations(A.ABC26,4) if sum(not(set(q)&A.LS[c]) for c in AL)==1]; W4={next(c for c in AL if not(set(q)&A.LS[c])) for q in four}; print(len(four),"sets of four letters leave exactly one:",sorted(A.NM[c] for c in W4))
pc=lambda v: f"{v*100:.1f}%"
d=f"""26 letters in a lottery machine. 195 countries. If your country has the letter on the ball, Bob the black hole eats it. Which country is the last one left?

"""+"\n".join(f"{mm(S[k])} {x}" for k,x in CH)+f"""

Which letters leave only YOUR country? Write them in the comments. The shortest list wins. And if it doesn't work, somebody is hiding in your country.

The small print, for the curious:
- The list: 193 members of the United Nations plus its 2 observer states, Vatican City and Palestine. That is a counting rule, not an opinion.
- Names: the common English ones, so Ivory Coast, not Côte d'Ivoire. The two Congos have their full names. Ü counts as U, é as E, ã as A.
- The game you see ({', '.join(A.GAME1)}) is one possible order. We picked one that tells a good story. That is exactly why one game proves nothing, and why we checked them all.

How we checked all 403 septillion orders: it only matters which letters are still inside, and for 26 letters that is 2^26 = {2**26:,} cases. For every case the program knows who is left, and it works its way back from the last ball to the first. So these odds are exact, not simulated.
Most wins: """+", ".join(f"{A.NM[c]} {pc(w[c])}" for c in O[:10])+f""".
In {pc(L['nobody'])} of the games the last countries go together, and nobody is left.
{len(A.ZERO)} countries have a chance of exactly zero: all letters of another country are in their name, so that other country always lasts at least as long.
Upside down (you need every letter) the best pick is the Democratic Republic of the Congo: {pc(U['win']['cd'])}.

Only one country: A, E, I and O leave only Cyprus. Of all 2,600 sets of three letters, not one leaves a single country. Of all 14,950 sets of four letters, {len(four)} do.

Flags: flag-icons (MIT license)
The balls in the machine are a physics simulation. Animation made with code. Narration is an AI voice.

#countries #geography #flags"""
m=dict(title="If Your Country Has This Letter, It's GONE! (Only 1 Survives)",description=d,tags=["your country is gone if","country elimination","195 countries","countries elimination","last country standing","does your country have this letter","countries without the letter a","countries with x","countries of the world","country quiz","geography quiz","geography","countryballs","country planets","flags of the world","alphabet","letter lottery","countries battle","probability","black hole"])
assert len(m["title"])<=100 and len(d.encode())<=5000 and "<" not in d and ">" not in d,(len(m["title"]),len(d.encode())); json.dump(m,open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(len(d.encode()),"bytes"); print(d)
c=f"""Which letters leave only YOUR country? 🔤
🇨🇾 Cyprus: {' '.join(R['cy'])} ({len(R['cy'])} letters)
🇫🇯 Fiji: {' '.join(R['fj'])} ({len(R['fj'])})
🇵🇪 Peru: {' '.join(R['pe'])} ({len(R['pe'])})
Write your country and your letters, and I'll check your list. Doesn't work? Then somebody is hiding in your country 👀"""
open(D+"/comment.txt","w").write(c); print("\n"+c)
