"""writes en/NAME/meta.json of the 3D Shorts and runs every snippet once"""
import json,subprocess,sys
T=["math","math puzzle","puzzle","brain teaser","guess the answer","geometry","riddle","3d animation","shorts"]
END="\n\nAnimation generated with code. Narration is an AI voice.\n\n"
M={
"s69":("Can you fix this blanket with just 2 snips? #math #puzzle",
"Too long, too narrow, and a hole in the middle: 6 × 12 patches with a 2 × 4 hole. After two snips it's a perfect 8 × 8 square.",
"""rows = lambda a, b, c, d: {(x, y) for x in range(a, b) for y in range(c, d)}
top = rows(0, 6, 0, 4) | rows(4, 6, 4, 8)
low = rows(0, 6, 8, 12) | rows(0, 2, 4, 8)
moved = {(x - 2, y - 4) for x, y in low}      # two over, four up
print(len(top), "+", len(low), "=", 8 * 8)
print("perfect fit:", top | moved == rows(-2, 6, 0, 8))
""","",["blanket puzzle","cut and rearrange","dissection puzzle"],"#math #puzzle #geometry #shorts"),
"s70":("Can you turn 2 blankets into 1 big square with just 2 cuts? #math #puzzle",
"Put the two squares side by side, mark the width of the small one, cut twice and swing the triangles around. It works with any two squares, and it's one of the oldest proofs of the Pythagorean theorem.",
"""for a in range(1, 13):            # blankets that work out in whole patches
    for b in range(a, 13):
        c = round((a * a + b * b) ** 0.5)
        if a * a + b * b == c * c:
            print(a, "x", a, "and", b, "x", b, "make", c, "x", c)
""","",["pythagorean theorem","pythagoras proof","dissection puzzle"],"#math #pythagoras #puzzle #shorts"),
"s71":("Can you turn a triangle table into a square with just 3 cuts? #math #puzzle",
"Three friends, one triangle table, and a fourth friend is coming. Henry Dudeney published this puzzle in 1902. His four pieces even stay together on hinges.",
"""side = 2                              # the triangle has three equal sides
area = side * side * 3 ** 0.5 / 4
print("area of the table:", round(area, 4))
print("side of the square:", round(area ** 0.5, 4))
""","Could three pieces be enough? No: Erik Demaine, Tonan Kamata and Ryuhei Uehara proved it in December 2024, for pieces that aren't flipped over (arXiv 2412.03865).",["dudeney","haberdasher puzzle","hinged dissection"],"#math #puzzle #geometry #shorts"),
"s72":("Can you cut 8 equal pieces with just 3 cuts? #cake #math #puzzle",
"Eight guests, one cake, three straight cuts. The first solution is equal but not fair: only half of the pieces get cherries. So here's a better one.",
"""pieces = 1
for cut in (1, 2, 3):
    pieces = pieces * 2
    print("after cut", cut, "there are", pieces, "pieces")
""","Three straight cuts through a cake that stays in place give at most 8 pieces, too. By moving the pieces first, every cut can hit all of them.",["cake puzzle","cut the cake","3 cuts 8 pieces"],"#cake #math #puzzle #shorts"),
"s73":("Can you make 4 triangles with just 6 matches? #math #puzzle",
"Four equal triangles, six matches, and nothing gets broken. Flat on the table you'd need nine. So don't stay on the table!",
"""from itertools import combinations
corners = "ABCD"                                  # a pyramid with four corners
matches = list(combinations(corners, 2))
triangles = list(combinations(corners, 3))
print(len(matches), "matches,", len(triangles), "triangles")
for m in matches:
    print(m, "is a side of", sum(set(m).issubset(t) for t in triangles), "triangles")
""","",["matchstick puzzle","6 matches 4 triangles","tetrahedron"],"#math #puzzle #matchstick #shorts"),
"s74":("Can you save the fish by moving just 3 matches? #puzzle #math",
"Eight matches make a fish, and it swims straight toward the hook. Move three of them and it swims the other way.",
"""def turn(line):                 # the fish in the mirror
    return {tuple(sorted((-x, y) for x, y in m)) for m in line}
fish = {((0,0),(1,1)), ((0,0),(1,-1)), ((1,1),(2,0)), ((1,-1),(2,0)),
        ((2,0),(3,1)), ((2,0),(3,-1)), ((1,1),(2,2)), ((1,-1),(2,-2))}
best = min(len(fish - {tuple((x + a, y + b) for x, y in m) for m in turn(fish)})
           for a in range(-9, 10) for b in range(-9, 10))
print("fewest matches to move:", best)
""","",["matchstick puzzle","fish puzzle","move 3 matches"],"#puzzle #math #matchstick #shorts"),
"s75":("What's the most pieces of pizza with just 4 cuts? #pizza #math #puzzle",
"Four straight cuts, one pizza. Eight pieces is the usual way, but you can do better. Fair it is not.",
"""pieces = 1
for cut in range(1, 7):
    pieces = pieces + cut      # it crosses all older cuts: one more piece each time
    print(cut, "cuts:", pieces, "pieces")
""","The rule: a new cut that crosses n older ones runs through n + 1 pieces and splits each of them. Never cut through a point where two cuts already meet.",["pizza puzzle","lazy caterer","4 cuts 11 pieces"],"#pizza #math #puzzle #shorts"),
"s76":("Can you cut a bagel into 2 linked rings with just 1 cut? #math #bagel",
"Push the knife through, go around once, and turn the blade one full turn on the way. The two halves come apart, but they can't leave each other.",
"""for turns in (0.5, 1, 1.5, 2):       # turns of the blade on one trip around
    comes_back = (2 * turns) % 2 == 0      # does the upper half meet itself again?
    print(turns, "turns:", "two linked rings" if comes_back else "one piece, around twice")
""","George Hart made this cut famous as the mathematically correct breakfast. Pick a bagel with a big hole, and mind your fingers.",["bagel","linked rings","mobius strip","topology"],"#math #bagel #topology #shorts"),
"s77":("Free chocolate forever? Find the trick! #chocolate #math #puzzle",
"Cut the bar, swap two pieces, and one square is left over. The bar still looks the same. Or does it?",
"""from fractions import Fraction
rows = Fraction(6)                    # the bar has 6 rows of 4 squares
for free in range(1, 25):
    rows -= Fraction(1, 4)            # one free square costs a quarter of a row
print(free, "free squares, rows left:", rows)
""","The cut runs from one groove to the next, so every column loses a quarter of a square. Four quarters are your free piece.",["infinite chocolate","chocolate bar trick","optical illusion"],"#chocolate #math #puzzle #shorts"),
"s78":("7 nights, 7 gold links. Can you pay with just 1 cut? #math #puzzle",
"You pay one link of gold every night, but you may cut only one link of the chain. Which one?",
"""from itertools import combinations
pieces = [1, 2, 4]                     # cut the third link open
nights = {sum(c) for r in range(1, 4) for c in combinations(pieces, r)}
print(sorted(nights))                  # every night can be paid

pieces = [3, 1, 6, 1, 12]              # 23 links, two of them cut
nights = {sum(c) for r in range(1, 6) for c in combinations(pieces, r)}
print(sorted(nights) == list(range(1, 24)))
""","1, 2, 4: the same trick your computer uses to write every number with zeros and ones.",["gold chain puzzle","binary numbers","hotel riddle"],"#math #puzzle #riddle #shorts"),
"s79":("Can you cut a cube into a perfect hexagon with just 1 cut? #math #cheese",
"A cube has six square sides. One straight cut turns it into a perfect hexagon. Where?",
"""from math import dist
# the cut goes through the middles of six edges of a cube with side 2
p = [(1, 0, -1), (1, -1, 0), (0, -1, 1), (-1, 0, 1), (-1, 1, 0), (0, 1, -1)]
print("all on one flat cut:", all(sum(q) == 0 for q in p))
print("sides:", [round(dist(p[i], p[(i + 1) % 6]), 3) for i in range(6)])
print("corner to middle:", {round(dist(q, (0, 0, 0)), 3) for q in p})
""","Every cube hides four of these hexagons, one for each pair of opposite corners. Try it with cheese, tofu or modeling clay.",["hexagon","cube cross section","geometry puzzle","cheese"],"#math #cheese #geometry #shorts"),
"s80":("Can you turn a cross into a square with just 2 cuts? #math #puzzle",
"Rain comes in through a square hole in the roof, and the only board you have is a cross. Two straight cuts fix it.",
"""from math import hypot, sqrt, isclose
area = 5                               # a cross of five unit squares
side = sqrt(area)                      # side of a square of the same size
cut = 2 * hypot(1, 0.5)                # each cut runs through the middle, 1 across and 1/2 up on both sides
print("cut:", round(cut, 4), " side:", round(side, 4), " equal:", isclose(cut, side))
""","The two cuts cross in the middle at a right angle and make four identical pieces. Turn each one half around, and push the corners together.",["cross to square","dissection puzzle","geometry puzzle","rain"],"#math #puzzle #geometry #shorts"),
"s81":("This box is full. Can you fit 1 more can? #math #puzzle",
"Forty cans in straight rows fill the box completely. Staggered rows sink into each other, and can number 41 fits.",
"""from math import sqrt
for wide, deep in ((5, 8), (10, 10)):
    rows = int((deep - 1) / (sqrt(3) / 2)) + 1      # staggered rows that fit
    cans = sum(wide - row % 2 for row in range(rows))
    print(wide * deep, "cans in straight rows,", cans, "in staggered rows")
""","In a small box the trick doesn't pay off: every second row loses a can, so the box has to be long enough for a whole extra row.",["packing puzzle","circle packing","cans in a box"],"#math #puzzle #geometry #shorts"),
"s82":("How many half-filled glasses make 1 full glass? #math #puzzle",
"Filled to half the height: that looks like half a drink. In a cone it's far less.",
"""half = 0.5 ** 3                       # half as high, half as wide, half as deep
print("filled to half the height:", half, "of a full glass")
print("glasses you need:", 1 / half)
print("filled to 80 percent:", round(0.8 ** 3 * 100, 1), "percent of the drink")
""","It works for every cone, no matter how wide it is.",["cone volume","martini glass","volume puzzle"],"#math #puzzle #volume #shorts"),
"s83":("Can you touch all 9 pegs with just 4 straight lines? #puzzle #math",
"The famous nine dots puzzle, with pegs and a string. The trick: nobody said that you have to stay inside the square.",
"""pegs = {(x, y) for x in range(3) for y in range(3)}
path = [(0, 0), (0, 3), (3, 0), (0, 0), (2, 2)]       # two corners outside the square
def on(p, a, b):
    (x, y), (r, s), (u, v) = p, a, b
    straight = (u - r) * (y - s) == (v - s) * (x - r)
    return straight and x in range(min(r, u), max(r, u) + 1) and y in range(min(s, v), max(s, v) + 1)
touched = {p for p in pegs for a, b in zip(path, path[1:]) if on(p, a, b)}
print(len(touched), "of 9 pegs with", len(path) - 1, "lines")
""","The version with three lines only works because pegs are thick: every line passes the middle of a peg a little to the left or to the right.",["nine dots puzzle","9 dots 4 lines","think outside the box"],"#puzzle #math #ninedots #shorts"),
"s84":("Can you cut a square cake fairly for 7 people? #cake #math #puzzle",
"Same amount of cake and same amount of frosting for everybody. Forget the angles and measure the edge.",
"""people, n = 7, 2800                   # 2800 small steps around the cake
def rim(i):
    k, u = divmod(i % n, n // 4)
    u = u * 4 / n
    return [(u, 0), (1, u), (1 - u, 1), (0, 1 - u)][k]
def thin(i):                          # thin triangle, its tip in the middle of the cake
    (x, y), (u, v) = rim(i), rim(i + 1)
    return abs((x - .5) * (v - .5) - (u - .5) * (y - .5)) / 2
for p in range(people):
    a = 154 + p * n // people
    print("piece", p + 1, "area", round(sum(thin(i) for i in range(a, a + n // people)), 6))
""","Every piece is made of triangles whose height is half the side of the cake. Same edge, same area, and the same strip of frosting on the side.",["fair cake cutting","square cake","cake puzzle"],"#cake #math #puzzle #shorts"),
"s85":("Can you cut a perfect star with just 1 straight cut? #math #puzzle",
"Fold the paper five times, make one straight cut, unfold. All ten edges of the star lie on one line, so one cut makes them all.",
"""from math import sqrt
tip, inner = 1, (3 - sqrt(5)) / 2                     # how far the corners are from the middle
corners = [(tip if k % 2 == 0 else inner, 36 * k) for k in range(10)]
def fold(angle):                                      # five folds: everything lands in one wedge of 36 degrees
    a = angle % 72
    return min(a, 72 - a)
folded = [(r, fold(a)) for r, a in corners]
edges = {tuple(sorted((folded[k], folded[(k + 1) % 10]))) for k in range(10)}
print("10 edges, different lines after folding:", len(edges))
""","Any drawing made of straight lines can be cut out this way. That's the fold-and-cut theorem from the late 1990s. More about it: erikdemaine.org/foldcut",["fold and cut","one cut star","paper star","origami"],"#math #puzzle #origami #shorts"),
"s86":("1 large pizza or 2 medium? Check with just 3 cuts #pizza #math",
"18 inches, or two times 12 inches for the same price? Cut every pizza in half, build a triangle, and look at one corner.",
"""from math import asin, degrees
large, medium = 18, 12
print("1 large: ", large ** 2)                        # areas, without the common factor pi / 4
print("2 medium:", 2 * medium ** 2)
print("corner:", round(degrees(2 * asin(large / 2 / medium)), 1), "degrees")
print("a fair swap for two medium ones:", round(medium * 2 ** 0.5, 2), "inches")
""","Wider than 90 degrees: take the large one. Narrower: take the two medium ones.",["pizza math","pythagorean theorem","which pizza deal is better"],"#pizza #math #pythagoras #shorts"),
}
if __name__=="__main__":
    for k in sys.argv[1:] or M:
        t,d,c,n,tg,h=M[k]; assert len(t)<=100 and "<" not in c+d+n and ">" not in c+d+n,k; print("==",k,"\n"+subprocess.run([sys.executable,"-c",c],capture_output=True,text=True,check=True).stdout,end=""); D=d+"\n\nCheck it yourself (Python):\n\n"+c.rstrip()+("\n\n"+n if n else "")+END+h; assert len(D.encode())<5000
        json.dump(dict(title=t,description=D,tags=T+tg,chapters={}),open(f"/home/user/Case_study/youtube-channel/en/{k}/meta.json","w"),indent=1,ensure_ascii=False)
