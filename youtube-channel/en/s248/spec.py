TITLE="Fold paper 42 times. How tall does it get? 📄🤯 #puzzle #math"
DESC="""Fold a piece of paper in half, 42 times. How tall does it get? It goes past the Moon!

A sheet of paper is about 0.1 millimeters thick, and every fold doubles it:

7 folds: half an inch, as thick as your finger
14 folds: 5 feet 4 inches, as tall as you
24 folds: 1 mile, twice as tall as the tallest building in the world
30 folds: 67 miles, and you're in space
42 folds: 273,000 miles. The Moon is only 239,000 miles away!

Just one problem: every fold needs a lot more paper than the one before. For 42 folds in the same direction, you'd need a strip about 107,000 light-years long. That's as long as our whole galaxy, the Milky Way, is wide.

Check it yourself (Python):

import math
t = 0.0001      # how thick the paper is, in meters
n = 42          # how many folds
print(t * 2**n / 1609.344, "miles high")
print(math.pi * t / 6 * (2**n + 4) * (2**n - 1) / 9.4607e15, "light-years of paper")

Sources: The formula for the strip comes from Britney Gallivan: https://en.wikipedia.org/wiki/Mathematics_of_paper_folding
NASA, distance to the Moon: https://science.nasa.gov/moon/facts/
NASA, size of the Milky Way: https://imagine.gsfc.nasa.gov/science/objects/milkyway1.html

Plane, satellites, Earth and Moon are drawn bigger than they are."""
TAGLINE="#math #paper #puzzle #shorts"
TAGS=["fold paper 42 times","paper folded 42 times","paper to the moon","folding paper","exponential growth","powers of two","how many times can you fold paper","math puzzle","mind blowing math","gut vs math","moon","3d animation","guess the answer","brain teaser","shorts"]
CARD=("Fold paper 42 times:","how tall is it?"); CROP=(0,330,1080); HOOK=("Fold it","*42 times!*")
LINE="Subscribe for tomorrow: paper folded forty-two times!"
BONUS=("What's the real record for folding one strip of paper in half, again and again?","12 times! In 2002, high school student Britney Gallivan did it with a 4,000 foot long strip of toilet paper.")
PLAN="paper folded 42 times: 1 finger, 1 person, 1 mile, space, past the Moon; the strip for it would be as long as the galaxy"
ZH=("把一张纸对折 42 次，会有多高？","会超过月球！纸大约 0.1 毫米厚，每折一次就翻一倍：7 次像手指一样厚，14 次和人一样高，24 次有一英里（约 1.7 公里），30 次到太空，42 次约 44 万公里，而月球平均只有 38 万公里远。问题是：这得用一条和整个银河系一样长的纸条。现实中的纪录是 12 次。")
LOC=["Dobla un papel 42 veces. ¿Qué altura alcanza? 📄🤯","Dobre um papel 42 vezes. Que altura ele alcança? 📄🤯","Plie une feuille 42 fois. Quelle hauteur atteint-elle ? 📄🤯","Falte ein Blatt Papier 42 Mal. Wie hoch wird es? 📄🤯","Piega un foglio 42 volte. Quanto diventa alto? 📄🤯","Lipat kertas 42 kali. Seberapa tinggi jadinya? 📄🤯","Bir kâğıdı 42 kez katla. Ne kadar yüksek olur? 📄🤯","Сложи лист бумаги 42 раза. Какой он станет высоты? 📄🤯","紙を42回折ると、高さはどれくらい？📄🤯","कागज़ को 42 बार मोड़ो। कितना ऊँचा होगा? 📄🤯"]
