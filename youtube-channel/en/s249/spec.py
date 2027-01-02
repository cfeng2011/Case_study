TITLE="How do the balls get inside a ball bearing? 🤔 #puzzle #engineering"
DESC="""The steel balls in a ball bearing are bigger than the gap between the two rings. So how did they get in? No hammer, no heat, no glue!

1. Push the inner ring to one side, until it touches the outer ring. Now the gap on the other side is twice as wide.
2. Drop in the balls, one by one, until no more fit.
3. Spread them out. The inner ring jumps back to the middle all by itself, and no ball can get out again.
4. Snap on a cage. It keeps the balls apart.

And that's why this kind of bearing is never full. In the little bearings of skateboards and fidget spinners there are only seven balls. All seven have to fit into one half of the ring!

Check it yourself (Python), with the sizes of a skateboard bearing:

import math
ball = 3.97     # millimeters
circle = 15.0   # the circle on which the balls run, in millimeters
step = 2 * math.degrees(math.asin(ball / circle))
print("seven balls side by side reach over", round(6 * step), "degrees")   # about half a circle

Source: Wikipedia, Ball bearing (the Conrad way to put it together): https://en.wikipedia.org/wiki/Ball_bearing"""
TAGLINE="#engineering #howitsmade #puzzle #shorts"
TAGS=["ball bearing","how ball bearings are made","how do balls get in a bearing","bearing","skateboard bearing","fidget spinner","how it's made","engineering","mechanical engineering","everyday objects","gut vs math","3d animation","guess the answer","brain teaser","shorts"]
CARD=("How do the balls","get in there?"); CROP=(0,330,1080); HOOK=("Too big","*to get in?*")
LINE="Subscribe for tomorrow: how balls get into bearings!"
BONUS=("If you could fill the whole ring with balls, side by side: how many would fit, instead of 7?","11! Every ball takes about 31 degrees of the circle, and 360 divided by 31 is 11 and a bit. But you could never get them all in.")
PLAN="inner ring to one side, seven balls through the wide gap, spread out, cage"
ZH=("滚珠轴承里的钢珠比缝隙还大，是怎么装进去的？","把内圈推到一边！这样另一边的缝隙就宽了一倍，钢珠一颗一颗放进去。再把它们均匀拨开，内圈自己就弹回正中间，钢珠再也出不来，最后扣上保持架。所以这种轴承永远装不满：滑板轮子里的只有 7 颗。")
LOC=["¿Cómo entran las bolas en un rodamiento? 🤔","Como as esferas entram num rolamento? 🤔","Comment les billes entrent-elles dans un roulement ? 🤔","Wie kommen die Kugeln ins Kugellager? 🤔","Come entrano le sfere in un cuscinetto? 🤔","Bagaimana bola-bola masuk ke dalam bearing? 🤔","Bilyeler rulmanın içine nasıl giriyor? 🤔","Как шарики попадают внутрь подшипника? 🤔","ベアリングの玉はどうやって中に入れる？🤔","बॉल बेयरिंग के अंदर गोलियाँ कैसे जाती हैं? 🤔"]
