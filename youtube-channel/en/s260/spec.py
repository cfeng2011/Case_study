TITLE="Not enough paper to wrap the gift? 🎁🤔 #math #puzzle"
DESC="""The sheet doesn't reach around the gift: it's 10 inches too short. Can you still wrap it, without any extra paper?

Yes! Turn the sheet by 45 degrees. Now the four corners fold up, and all of them meet in the middle.

Why it works: the paper hasn't grown, but from corner to corner a square is about 41% longer than from side to side (the square root of 2). For a box with a square bottom, the side of the sheet has to be

turned: 1.41 x (width + height)
straight: 2 x (width + height)

So the normal way needs a square sheet with exactly twice the area. Check it yourself (Python):

width, height = 10, 7        # inches
turned = 2**.5 * (width + height)
straight = 2 * (width + height)
print(round(turned, 1), round(straight, 1), round(straight**2 / turned**2, 2))      # 24.0 34 2.0

Mathematician Sara Santos turned this trick into a rule that leaves some paper to overlap: one and a half times the height, plus the diagonal of the top. https://www.mentalfloss.com/article/60493/how-wrap-present-mathematical-precision-and-waste-less-paper"""
TAGLINE="#giftwrapping #geometry #lifehack #shorts"
TAGS=["gift wrapping","wrapping paper hack","not enough wrapping paper","wrap a gift diagonally","geometry puzzle","square root of 2","math in real life","life hack","sara santos","paper folding","gut vs math","3d animation","puzzle","how to wrap a present","shorts"]
CARD=("Not enough paper.","Can you still wrap it?"); CROP=(0,330,1080); HOOK=("Not enough","*paper?!*")
LINE="Subscribe for tomorrow: not enough paper?!"
BONUS=("Your gift is a cube, 10 inches on every side. How big does a square sheet have to be if you turn it?","About 28.3 by 28.3 inches: 1.41 times (10 + 10). The normal way, you'd need 40 by 40!")
PLAN="a gift on a square sheet that is 10 inches too short; turned by 45 degrees the four corners meet on top; side to side 24 inches, corner to corner 34; the normal way needs twice the paper"
ZH=("包装纸不够大，包不住礼物，还差 10 英寸。不加纸，还能包好吗？","能！把纸转 45 度，用四个角往上折，四个角正好在礼物正中间碰头。纸没有变大，但是正方形从角到角，比从边到边长大约 41%。按平常的方法包，要用两倍大的纸。")
LOC=["¿No alcanza el papel para el regalo? 🎁🤔","Falta papel para embrulhar o presente? 🎁🤔","Pas assez de papier cadeau ? 🎁🤔","Zu wenig Geschenkpapier? 🎁🤔","Non c'è abbastanza carta da regalo? 🎁🤔","Kertas kado tidak cukup? 🎁🤔","Hediye paketi kâğıdı yetmiyor mu? 🎁🤔","Не хватает бумаги для подарка? 🎁🤔","包装紙が足りない！それでも包める？🎁🤔","गिफ्ट के लिए पेपर कम पड़ गया? 🎁🤔"]
