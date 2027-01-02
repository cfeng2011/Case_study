TITLE="Why is the hook on your tape measure loose? 📏 #math #puzzle"
DESC="""The metal hook at the end of a tape measure wobbles. It looks broken, but it's made that way: it slides exactly as far as it is thick.

Hook it over the edge of a board and pull: the hook slides out, and the inside of the hook is zero. Push it against a wall: the hook slides in, and now the outside of the hook is zero. So the thickness of the hook never ends up in your result.

Check it yourself (Python):

hook = 1        # thickness of the hook in millimeters, and exactly as far as it slides
for tape, slide in (("loose", hook), ("hammered tight", 0)):
    edge = 0                  # hooked over an edge: the inside of the hook sits on zero
    wall = slide - hook       # pushed against a wall: how far the outside is away from zero
    print(tape, "| error at an edge:", edge, "mm | error at a wall:", wall, "mm")

In the animation the hook is drawn much thicker than it is, so that you can see it slide. Source: This Old House, "What makes it wiggle?" https://www.thisoldhouse.com/tools/21015038/what-makes-it-wiggle"""
TAGS=["tape measure","why is the tape measure hook loose","tape measure hook","math","physics","puzzle","everyday things explained","how it works","how things work","3d animation","guess the answer","did you know","engineering","measuring","shorts"]
CARD=("Your tape measure's","hook is loose: broken?"); CROP=(380,790,640); HOOK=("Loose hook:","*broken?*")
LINE="Subscribe for tomorrow: a wobbly tape measure!"
BONUS=("Pull out a tape measure, and it stays straight in the air for more than a meter. A strip of paper of the same size just hangs down. What makes the tape so stiff?","It isn't flat! The tape is bent a little across its width, and a sheet that is curved one way can't easily bend the other way. It's the same trick as folding a slice of pizza, so that its tip doesn't droop.")
PLAN="the loose hook of a tape measure"
ZH=("卷尺头上的铁钩是松的，一碰就晃。是坏了吗？","没坏，是故意的！钩子能滑动的距离，正好等于它自己的厚度。勾住边缘往外拉，它滑出来；顶着墙往里推，它滑进去。两种量法都准。要是拿锤子敲紧，就总有一种量不准。")
LOC=["¿Por qué está suelto el gancho de tu cinta métrica? 📏","Por que o gancho da sua trena é solto? 📏","Pourquoi le crochet de ton mètre ruban bouge-t-il ? 📏","Warum ist der Haken an deinem Maßband locker? 📏","Perché il gancio del tuo metro a nastro balla? 📏","Kenapa kait di ujung meteran gulungmu longgar? 📏","Şerit metrenin ucundaki kanca neden oynar? 📏","Почему крючок на рулетке болтается? 📏","メジャーの先のツメがグラグラなのはなぜ？📏","टेप मेज़र का हुक ढीला क्यों होता है? 📏"]
