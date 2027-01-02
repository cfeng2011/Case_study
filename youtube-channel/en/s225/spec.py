TITLE="Every elevator cable snaps: how far do you fall? 🏢 #physics #puzzle"
DESC="""In the movies, an elevator with snapped cables falls all the way down. A real one falls about one meter, a few feet, because it has a brake that needs no electricity and no computer:

1. A thin extra rope is fastened to the elevator and runs over a small wheel at the top, the governor.
2. If the elevator gets too fast, two weights on this wheel swing out and lock it.
3. The rope stops, but the elevator is still falling. So the rope pulls wedges between the elevator and its rails, and the fall itself presses them tight.

Elisha Otis showed such a brake in New York in 1854: he stood on a platform high above the crowd and had its rope cut.

How far exactly? Check it yourself (Python), for an elevator built for 350 feet per minute:

trip = 452 * 0.3048 / 60              # m/s, at this speed at the latest the wheel has to lock
fall = trip**2 / (2 * 9.81)           # the free fall until then
print("free fall:", round(fall, 2), "m")
print("with braking:", round(fall + 0.25, 1), "to", round(fall + 1.02, 1), "m")

And why does an empty elevator fall up? On the other end of the cables hangs a counterweight. It weighs as much as the elevator plus almost half of the people it can carry. So if only the brake fails, an almost empty elevator is the lighter side.

In the animation the wheel makes more turns than a real one, so that you can see the weights swing out. Limits: California Code of Regulations, Title 8, sections 3035 and 3036, https://www.dir.ca.gov/Title8/3036.html"""
TAGS=["elevator","elevator cable snaps","falling elevator","how elevators work","elevator safety brake","overspeed governor","counterweight","physics","puzzle","everyday things explained","how things work","3d animation","guess the answer","engineering","shorts"]
CARD=("Elevator cables snap:","how far do you fall?"); CROP=(225,640,700); HOOK=("Cables snap:","*how far?*")
LINE="Subscribe for tomorrow: a falling elevator!"
BONUS=("And if an elevator really fell from floor ten: could you save yourself by jumping up at the very last moment?","No! Instead of about 54 miles per hour, you'd still hit the ground at about 48. And you'd have to know the exact moment.")
PLAN="all elevator cables snap"
ZH=("电梯的钢缆全断了，你在 30 楼，会往下掉多远？","大约一米！这个刹车不用电，也不用电脑：电梯一掉，就带着一根细绳转动一个轮子；转得太快，两个小重锤甩出来，把轮子卡住；细绳停下，把两块楔子拉进轨道旁的缝里。等于是你自己往下掉，把刹车踩死了。更怪的是：钢缆没断、只有刹车坏了，几乎空的电梯会往上掉！")
LOC=["Se rompen todos los cables del ascensor: ¿cuántos metros caes? 🏢","Todos os cabos do elevador arrebentam: quantos metros você cai? 🏢","Tous les câbles de l'ascenseur cassent : tu tombes de combien ? 🏢","Alle Seile des Aufzugs reißen: Wie tief fällst du? 🏢","Si spezzano tutti i cavi dell'ascensore: di quanto cadi? 🏢","Semua kabel lift putus: seberapa jauh kamu jatuh? 🏢","Asansörün bütün halatları kopuyor: Kaç metre düşersin? 🏢","Все тросы лифта оборвались: сколько метров ты пролетишь? 🏢","エレベーターのケーブルが全部切れたら、何メートル落ちる？🏢","लिफ़्ट की सारी केबल टूट जाएँ: आप कितना नीचे गिरेंगे? 🏢"]
