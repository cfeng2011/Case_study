TITLE="Why does the paint on a sharpened pencil end in a wave? ✏️ #math #puzzle"
DESC="""Sharpen a pencil, and the paint ends in a wave. Your sharpener isn't broken. It cuts a perfect round cone, and the pencil is what isn't round.

A pencil has six flat sides, and its edges stick out farther than the middle of each side. So along the edges, the cone takes off more paint. Six sides, six waves. A round pencil gets a straight line, and a pencil with three sides gets three giant waves.

Check it yourself (Python):

import math
a = 3.5         # from the middle of the pencil to a flat side, in millimeters
slope = 0.2     # how much wider the cone gets per millimeter
for sides in (3, 6, 1000):
    edge = a / math.cos(math.pi / sides)      # from the middle to an edge
    print(sides, "sides: waves", round((edge - a) / slope, 1), "mm high")

(A pencil with 1000 sides is almost round.)"""
TAGS=["pencil","sharpened pencil","pencil sharpener","why is the paint on a pencil wavy","cone","hyperbola","conic sections","geometry","math","puzzle","everyday things explained","3d animation","guess the answer","did you know","shorts"]
CARD=("Sharpened pencils: why","is the paint wavy?"); CROP=(215,520,650); HOOK=("Wavy paint:","*bad sharpener?*")
LINE="Subscribe for tomorrow: a wavy pencil!"
BONUS=("Every one of these waves has the same famous shape, and a lamp next to a wall draws it, too. What's it called?","A hyperbola! You always get one when a flat side cuts through a cone like this. The light of a lamp is a cone, too, and the wall is the flat side.")
PLAN="wavy paint of a sharpened pencil"
ZH=("铅笔削好以后，油漆的边缘总是波浪形。是卷笔刀坏了吗？","没坏，它削出来的正是一个完美的圆锥！不圆的是铅笔：它有 6 个平面，棱比平面更凸出，所以棱上的油漆被削掉得更多。6 个面就有 6 个波浪。圆铅笔削出来是一条直线，三棱的铅笔是 3 个大波浪。")
LOC=["¿Por qué la pintura de un lápiz afilado termina en ondas? ✏️","Por que a tinta de um lápis apontado termina em ondas? ✏️","Pourquoi la peinture d'un crayon taillé finit-elle en vagues ? ✏️","Warum endet der Lack am gespitzten Bleistift in Wellen? ✏️","Perché la vernice di una matita temperata finisce a onde? ✏️","Kenapa cat pensil yang sudah diraut berbentuk gelombang? ✏️","Açılmış kurşun kalemin boyası neden dalga gibi biter? ✏️","Почему краска на заточенном карандаше заканчивается волной? ✏️","削った鉛筆の塗装の端は、なぜ波の形になる？✏️","छीली हुई पेंसिल का रंग लहर की तरह क्यों खत्म होता है? ✏️"]
