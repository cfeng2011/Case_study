"""meta.json for x09: title, description with the small print, the chances and the sources, tags; comment.txt = the first comment"""
import json,os; D=os.path.dirname(os.path.abspath(__file__)); T=json.load(open(D+"/times.json")); S={k:a for k,a,b in T["SHOTS"]}; mm=lambda t: f"{int(t)//60}:{int(t)%60:02}"; F=json.load(open(D+"/../x07/facts.json")); C=[float(l.split()[1]) for l in open(D+"/chance.txt")]; IX={f["c"]:i for i,f in enumerate(F)}; pc=lambda k: f"{C[IX[k]]*100:.1f}%"; one=lambda k: f"1 in {1/C[IX[k]]:,.0f}"
CH=[("open","One line, 38 countries"),("rules","The rules, and a laser that was on sale"),("l1","Line 1: 27 countries gone"),("q1","How many countries does a random line hit?"),("l2","Line 2: France is in South America?"),("l3","Line 3: bad luck, Liechtenstein"),("q2","The rubber band trick"),("l4","Line 4"),("l5","Line 5: Kiribati is safe..."),("q3","The other side of the world"),("l6","Line 6"),("fast","Lines 7 to 10"),("q4","How many lines until only one is left?"),("turbo","1,000 lines"),("five","The last five"),("duel","Gut vs Math"),("cta","Find your country")]
d=f"""A laser draws random straight lines around the Earth. If one touches your country, it's gone, even if it only hits your smallest island. Which country is the last one left?

"""+"\n".join(f"{mm(S[k])} {x}" for k,x in CH)+f"""

Write your country in the comments, and we'll tell you what is exactly on the other side of the world.

The small print, for the curious:
- A straight line around the Earth is a great circle: a circle with the center of the Earth in its middle. Random means that every direction is equally likely.
- The list: 193 members of the United Nations plus its 2 observer states, Vatican City and Palestine. That is a counting rule, not an opinion. Parts of a country that are far away count, like Alaska, Hawaii or French Guiana. Self-governing places like Greenland, and Antarctica, are gray and don't count.
- The game is one of many possible games. Every line is a random one, but we picked the first ten and the two long runs after them out of many, so that you see all the surprises. That's why the chances don't come from this game, but from 40 million other lines.

Chance to be hit by one line: Russia {pc('ru')}, USA {pc('us')}, Canada {pc('ca')}, China {pc('cn')}, Brazil {pc('br')}, Australia {pc('au')}, Indonesia {pc('id')}, India {pc('in')}, Chile {pc('cl')}, Mexico {pc('mx')}, Japan {pc('jp')}, Philippines {pc('ph')}, Türkiye {pc('tr')}, Germany {pc('de')}, UK {pc('gb')}, Singapore {one('sg')}, San Marino {one('sm')}, Nauru {one('nr')}, Monaco {one('mc')}, Vatican City {one('va')}.
A line hits 13 countries on average. The most we found is 38.
Until only one country is left, it takes about 3,600 lines (half of all games need fewer).

The rubber band: for a country without far-away islands, chance = length of the rubber band / length of the equator. Türkiye: 4,123 / 40,030 km = 10.3%. That's the Crofton formula, on a sphere.

17 countries can never win, because there is a smaller country that you can't hit without hitting them too: Italy (San Marino), Spain (Andorra), Switzerland (Liechtenstein), India and China (Bhutan), Ukraine (Moldova), South Africa (Lesotho), DR Congo (Rwanda), Saudi Arabia (Qatar), Senegal (Gambia), Malaysia (Brunei). And six because of somebody on the other side of the world: Brazil (Philippines), Indonesia (Guyana), Mali (Fiji), Niger (Samoa), Peru and Ecuador (Singapore).

Sources
Crofton formula: https://en.wikipedia.org/wiki/Crofton_formula
French Guiana: https://www.esa.int/Enabling_Support/Space_Transportation/Europe_s_Spaceport/Europe_s_Spaceport2
Kiribati: https://www.cia.gov/the-world-factbook/about/archives/2022/countries/kiribati
Nauru: https://www.cia.gov/the-world-factbook/about/archives/2022/countries/nauru
Philippines, 7,641 islands: https://en.wikipedia.org/wiki/List_of_islands_of_the_Philippines
Borders: Natural Earth (public domain). Flags: flag-icons (MIT license)

Animation made with code. Narration is an AI voice.

#countries #geography #flags"""
m=dict(title="If the LASER Touches Your Country, It's DELETED! (Only 1 Survives)",description=d,tags=["if a line touches your country","your country is deleted","country elimination","195 countries","countries elimination","last country standing","if it touches your country","random line","laser","countries of the world","country quiz","geography quiz","geography","flags of the world","country battle","antipodes","other side of the world","countryballs","probability","great circle"])
assert len(m["title"])<=100 and len(d.encode())<=5000 and "<" not in d and ">" not in d,(len(m["title"]),len(d.encode())); json.dump(m,open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(len(m["title"]),"letters,",len(d.encode()),"bytes"); print(d)
c="""What is exactly on the other side of the world? 🌍
🇪🇸 Spain: New Zealand
🇵🇭 Philippines: Brazil
🇦🇷 Argentina: China
🇸🇬 Singapore: Ecuador
🇫🇯 Fiji: Mali
🇺🇸 USA: the Indian Ocean (but Hawaii is exactly opposite Botswana!)
Write your country, and I'll look it up for you 👇"""
open(D+"/comment.txt","w").write(c); print("\n"+c)
