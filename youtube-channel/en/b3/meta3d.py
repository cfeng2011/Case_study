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
"s87":("Can a cube fit through a cube of the same size? #math #puzzle",
"Two cubes, exactly the same size. One of them gets a hole, and the other one goes straight through. The trick: look at the cube from a corner. It's a hexagon, and there's room in it for the whole square.",
"""side = 1                                     # both cubes are the same size
hole = (6 ** 0.5 - 2 ** 0.5) * side          # biggest square inside that hexagon
print("the cube is", side, "wide, the hole can be", round(hole, 4), "wide")
best = 3 * 2 ** 0.5 / 4                      # tilt the cube just right
print("best possible hole:", round(best, 4))
""","The story goes back to a bet that Prince Rupert won in the 1600s. John Wallis wrote it down in 1693. With the best possible tilt, even a cube that's 6% bigger fits through.\\n\\nMore: en.wikipedia.org/wiki/Prince_Rupert's_cube",["cube through cube","prince rupert cube","impossible puzzle"],"#math #puzzle #geometry #shorts"),
"s88":("Cut this paper ring along the middle: how many rings do you get? #math #puzzle",
"One strip of paper, half a twist, glued into a ring. Cut it along the middle and it doesn't fall apart. Cut it again and it does, but the two rings can't leave each other. Try it: paper, tape, scissors, two minutes.",
"""def rings(half_twists, lanes):          # cut into lanes, then follow every lane around
    todo, count = set(range(lanes)), 0
    while todo:
        lane = start = min(todo)
        while True:
            todo.discard(lane)
            if half_twists % 2: lane = lanes - 1 - lane      # half a twist swaps the sides
            if lane == start: break
        count += 1
    return count
print("half a twist, cut along the middle:", rings(1, 2))
print("the long ring has 4 half twists, cut again:", rings(4, 2))
""","This ring is called a Möbius strip.",["mobius strip","möbius strip","paper trick","topology"],"#math #puzzle #mobius #shorts"),
"s89":("This car has square wheels. Can it drive smoothly? #math #physics",
"On a flat road, every quarter turn is a bump. But on a road made of upside-down chains, the axles stay at exactly the same height all the time.",
"""from math import cosh, sinh, sqrt, asinh
half = 1                                     # half the side of a square wheel
for i in range(6):
    x = i / 5 * asinh(1)                     # from the top of a bump down into the gap
    road = sqrt(2) - cosh(x)                 # a hanging chain, upside down
    wheel = sqrt(half ** 2 + sinh(x) ** 2)   # from the road straight up to the axle
    print("road", round(road, 3), "+ wheel", round(wheel, 3), "= axle", round(road + wheel, 3))
""","You can ride a real one: a bike with square wheels and a road like this are at Macalester College in Minnesota. Mathematician Stan Wagon and bike mechanic Loren Kellen built the first one in 1997.",["square wheels","catenary","hanging chain","physics"],"#math #physics #engineering #shorts"),
"s90":("Cut way off center… can 2 people still share it fairly? #pizza #math",
"Eight slices, all cut through one point far from the middle. Every slice has a different size. Take turns, slice by slice around the pizza, and you both get exactly half. Even the crust is shared fairly.",
"""from math import cos, sin, pi, sqrt
R, off, first = 1, 0.45, 0.3                 # pizza, how far off center, first cut
N, share = 20000, [0, 0]
for k in range(8):
    for i in range(N):
        a = first + (k + (i + 0.5) / N) * pi / 4
        r = sqrt(R * R - (off * sin(a)) ** 2) - off * cos(a)      # from the point to the crust
        share[k % 2] += r * r / 2 * pi / 4 / N
print([round(100 * s / (pi * R * R), 3) for s in share], "percent")
""","The cuts have to cross in one point, with equal angles between them. This is called the pizza theorem: en.wikipedia.org/wiki/Pizza_theorem",["pizza theorem","fair share","pizza math"],"#pizza #math #puzzle #shorts"),
"s91":("Orange ring or Earth ring… which has more volume? #math #puzzle",
"Drill through the middle of a ball until the ring that's left is exactly 2 inches high. Do it with an orange and with the whole Earth: both rings have the same volume. The Earth's ring is 25,000 miles around, but thinner than an atom.",
"""from math import pi
h, n = 2, 20000                              # height of the ring in inches, layers
for R in (1.5, 10, 300):                     # an orange, a beach ball, a hot-air balloon
    hole = R * R - h * h / 4                 # radius of the hole, squared
    volume = 0
    for i in range(n):
        z = (i + 0.5) / n * h - h / 2
        volume += pi * (R * R - z * z - hole) * h / n
    print("radius", R, "inches: ring of", round(volume, 4), "cubic inches")
""","This is known as the napkin ring problem.",["napkin ring problem","volume","sphere","earth"],"#math #puzzle #geometry #shorts"),
"s92":("Can you split this cake fairly with just 1 straight cut? #cake #math #puzzle",
"Somebody already took a crooked piece out of the middle. Cut through the middle of the cake and the middle of the hole, and both sides are exactly the same.",
"""from math import cos, sin, radians
n, turn, sides = 1000, radians(27), {True: 0, False: 0}
hx, hy = 1.25, 0.72                          # the middle of the missing piece
for i in range(n):
    for j in range(n):
        x, y = 6 * ((i + 0.5) / n - 0.5), 4.7 * ((j + 0.5) / n - 0.5)
        a = (x - hx) * cos(turn) + (y - hy) * sin(turn)
        b = (y - hy) * cos(turn) - (x - hx) * sin(turn)
        eaten = int(abs(a) / 0.975) == 0 and int(abs(b) / 0.625) == 0
        side = hx * y - hy * x               # which side of the cut?
        if not eaten: sides[side == abs(side)] += 1
print("crumbs on each side:", list(sides.values()))
""","Why it works: every straight line through the middle of a rectangle cuts it in half. So both sides lose the same amount.",["fair share","cake puzzle","one cut"],"#cake #math #puzzle #shorts"),
"s94":("Cut a paper roll at an angle and unroll it: what shape is the edge? #math",
"A straight cut through a roll of wrapping paper, and a curved edge on the table. It's the same curve as a pure sound. Try it: roll up a sheet of paper tightly and cut it at an angle.",
"""from math import sin, pi
radius, tilt = 2, 0.6                        # the roll, and how slanted the cut is
for i in range(25):
    way = i / 24 * 2 * 2 * pi * radius       # two turns, unrolled
    height = radius * tilt * sin(way / radius)
    print(" " * round(20 + 14 * height) + "o")
""","The curve is called a sine wave.",["sine wave","wrapping paper","paper trick"],"#math #sinewave #puzzle #shorts"),
"s95":("Can you cut this brownie into 4 equal pieces of the same shape? #math #puzzle",
"A brownie in the shape of an L. The four pieces have to be exactly the same: same size, same shape.",
"""from itertools import combinations
box = [(x, y) for x in range(4) for y in range(4)]
brownie = set(box) - {(2, 2), (3, 2), (2, 3), (3, 3)}
small = [{(x + a, y + b) for a in (0, 1) for b in (0, 1)} - {(x + c, y + d)}
         for x in range(3) for y in range(3) for c in (0, 1) for d in (0, 1)]
small = [s for s in small if s.issubset(brownie)]
ways = [w for w in combinations(small, 4) if set().union(*w) == brownie]
print("ways to do it with little L's:", len(ways))
""","Every little L can be cut the same way again, and again. Shapes like that are called rep-tiles.",["rep-tile","cut into 4 equal pieces","L shape puzzle"],"#math #puzzle #geometry #shorts"),
"s93":("What's the most pieces of donut with just 3 cuts? #donut #math #puzzle",
"Three straight cuts, one donut. Six is easy, nine is clever, and thirteen is the maximum. Tilt the knife, so that all three cuts cross in one point inside the dough. And yes, crumbs count.",
"""def donut(cuts):                 # most pieces of a donut
    return (cuts ** 3 + 3 * cuts ** 2 + 8 * cuts) // 6
def cake(cuts):                  # most pieces of a cake, without a hole
    return (cuts ** 3 + 5 * cuts + 6) // 6
for cuts in range(1, 7):
    print(cuts, "cuts: donut", donut(cuts), "pieces, cake", cake(cuts))
""","The cuts in the video were found by a small search program: 13 pieces, with the smallest one as big as possible. It's still a crumb.\\n\\nMore: mathworld.wolfram.com/TorusCutting.html",["donut","torus cutting","3 cuts 13 pieces"],"#donut #math #puzzle #shorts"),
"s96":("Can a drill make a square hole? #math #engineering #puzzle",
"Drills turn in circles, so their holes are round. Except with this bit: a rounded triangle that's exactly as wide as the square in every direction. While it turns, it touches all four sides at once.",
"""from math import cos, sin, pi
third = 2 * pi / 3
corner = [(cos(k * third) / 3 ** .5, sin(k * third) / 3 ** .5) for k in range(3)]
edge = []                                  # every side is an arc around the opposite corner
for k in range(3):
    for i in range(1001):
        a = k * third + pi - pi / 6 + pi / 3 * i / 1000
        edge.append((corner[k][0] + cos(a), corner[k][1] + sin(a)))
for degrees in range(0, 180, 30):          # how wide is it, seen from different directions?
    d = degrees * pi / 180
    reach = [x * cos(d) + y * sin(d) for x, y in edge]
    print(degrees, "degrees: width", round(max(reach) - min(reach), 3))
""","The shape is called a Reuleaux triangle. Henry Watts patented a drill like this in 1914, and similar ones are older. It reaches 98.8% of the square: only the corners stay a little round. And the middle of the bit has to run in a small loop, three times per turn.\\n\\nMore: en.wikipedia.org/wiki/Reuleaux_triangle",["reuleaux triangle","square hole drill","square hole"],"#math #engineering #puzzle #shorts"),
"s97":("All 5 answers to this SAT question were wrong. Can you solve it? #SAT #math",
"1982, a real SAT question: a circle rolls around one that's three times as wide. How many times does it turn? 3 was one of the choices, and it's wrong, like the other four.",
"""from math import pi
big, small = 3, 1
way_of_the_middle = 2 * pi * (big + small)      # the middle runs around a bigger circle
one_turn = 2 * pi * small
print("turns:", way_of_the_middle / one_turn)
""","Three turns for the distance, and one more for going around. With two coins of the same size, it's two turns. Try it!\\n\\nAbout 300,000 students took the test. Three of them, Doug Jungreis, Shivan Kartha and Bruce Taub, proved that the right answer was missing.\\n\\nMore: scientificamerican.com/article/the-sat-problem-that-everybody-got-wrong and en.wikipedia.org/wiki/Coin_rotation_paradox",["SAT question","coin rotation paradox","hardest SAT question"],"#SAT #math #puzzle #shorts"),
"s98":("Can you fix a wobbly table without putting anything under it? #lifehack #math",
"Just turn it. Somewhere within a quarter turn, all four legs stand on the ground. It's a math theorem, and it works in your garden, too.",
"""from math import sin, cos, pi
def ground(a):                       # height of the bumpy ground around the table, in cm
    return 3 * sin(a + 1) + 2 * cos(2 * a) + sin(3 * a)
def wobble(turn):                    # legs 1 and 3 against legs 2 and 4
    h = [ground(turn + k * pi / 2) for k in range(4)]
    return h[0] + h[2] - h[1] - h[3]
print("now:", round(wobble(0), 2), "cm, after a quarter turn:", round(wobble(pi / 2), 2), "cm")
low, high = 0, pi / 2                # it changes its sign, so it must be 0 somewhere
for _ in range(50):
    middle = (low + high) / 2
    product = wobble(low) * wobble(middle)
    if product == abs(product): low = middle      # same sign
    else: high = middle
print("turn it by", round(low * 180 / pi), "degrees, wobble:", abs(round(wobble(low), 6)))
""","It works for a square or rectangular table with equal legs, on ground without steps and nowhere steeper than 35 degrees. The table stands still, but it may lean a little.\\n\\nMore: scientificamerican.com/article/strange-but-true-turning and arxiv.org/abs/math/0511490",["wobbly table","table theorem","intermediate value theorem"],"#lifehack #math #physics #shorts"),
"s99":("The best way to pack 17 blocks looks terrible. Can you beat it? #math #puzzle",
"In neat rows, 17 blocks need a box that's 5 blocks wide. The smallest box anybody has ever found is only 4.68 wide, and it looks like an accident.",
"""from math import cos, sin, radians
blocks = [                                  # middle of every block, and its angle
    (0.51054, 4.17553, 0.000),  (1.52160, 4.13005, -1.367),  (3.11816, 2.56329, 39.815),
    (3.17553, 4.17553, 0.000),  (4.17553, 4.17553, 0.000),  (0.50001, 3.17552, 0.001),
    (1.64841, 2.56500, 39.805),  (2.37527, 3.25483, 39.805),  (3.97133, 1.97133, 39.809),
    (4.17553, 3.17553, 0.000),  (0.50000, 2.06208, 0.000),  (2.32821, 0.50000, 0.000),
    (2.38690, 1.87868, 39.808),  (3.23950, 1.28748, 39.809),  (4.17553, 0.50000, 0.000),
    (0.50000, 0.50000, -0.000),  (1.43044, 1.30302, -36.633)]
def room(a, b):                             # room between two blocks, measured along the sides of a
    t = radians(b[2] - a[2]); half = .5 + (abs(cos(t)) + abs(sin(t))) / 2
    dx, dy, u = b[0] - a[0], b[1] - a[1], radians(a[2])
    return max(abs(dx * cos(u) + dy * sin(u)), abs(dy * cos(u) - dx * sin(u))) - half
rooms = [max(room(a, b), room(b, a)) for a in blocks for b in blocks if a != b]
print("least room between two blocks:", abs(round(min(rooms), 3)))
reach = [(abs(cos(radians(t))) + abs(sin(radians(t)))) / 2 for x, y, t in blocks]
width = max(max(x, y) + r for (x, y, t), r in zip(blocks, reach)) - min(min(x, y) - r for (x, y, t), r in zip(blocks, reach))
print("box:", round(width, 3), "wide")
""","John Bidwell found it in 1998, as a student at the University of Hawaii. Nobody has proven that it can't be beaten. The positions in the video come from our own search program, which ended up at the same box.\\n\\nMore: en.wikipedia.org/wiki/Square_packing",["square packing","17 squares","packing problem"],"#math #puzzle #oddlysatisfying #shorts"),
"s100":("Step back from a mirror: do you see more of yourself? #math #physics #mirror",
"No, not even a bit. Whatever you can't see from here, you can't see from far away. If you don't believe it, go and try it.",
"""eye, top, feet = 160, 175, 0            # cm above the floor
for steps_away in (1, 2, 5, 50):
    image = 2 * steps_away              # your image stands as far behind the mirror as you in front
    share = steps_away / image          # the mirror cuts every line of sight here
    low = eye + (feet - eye) * share
    high = eye + (top - eye) * share
    print(steps_away, "steps: mirror from", low, "to", high, "cm, so", high - low, "cm tall")
""","It works for a flat mirror on a straight wall. To see all of yourself, the mirror has to be half as tall as you, and its lower edge has to hang at half the height of your eyes. The mirror in the video is a real one: the computer followed the rays of light.",["mirror","mirror height","do you see more"],"#math #physics #mirror #shorts"),
"s101":("3 full, 3 empty: make them alternate, but touch only 1 glass! #puzzle #riddle #math",
"Full, full, full, empty, empty, empty. Now make it full, empty, full, empty, full, empty. You may pick up just one glass. Once you see it, you can't unsee it.",
"""glasses = [1, 1, 1, 0, 0, 0]
goal = [1, 0, 1, 0, 1, 0]
for a in range(6):                      # pour glass a into glass b
    for b in range(6):
        g = glasses[:]
        if a != b and g[a] and not g[b]:
            g[a], g[b] = 0, 1
            if g == goal: print("pour", a + 1, "into", b + 1)
""","There's exactly one way, and it works with 5 full and 5 empty glasses, too: then you have to touch two.",["glass puzzle","bar trick","riddle"],"#puzzle #riddle #math #shorts"),
"s102":("Dip a finger in the water without touching the glass: does the scale tip? #physics #science",
"Two glasses of water, perfectly balanced. Nobody touches the glass, and nobody spills a drop. But the scale still tips.",
"""from math import pi
finger_radius, depth = 0.8, 5              # centimeters
volume = pi * finger_radius ** 2 * depth   # water that has to make room
print("your finger makes room for itself:", round(volume, 1), "cubic centimeters")
print("the kitchen scale shows", round(volume, 1), "grams more")
""","Archimedes: the water pushes your finger up with the weight of the water it replaces. And whatever pushes up gets pushed down just as hard. The water also rises a little, so the bottom of the glass feels it.\\n\\nTry it: put a cup of water on a kitchen scale, press tare, dip in a finger.",["buoyancy","archimedes","balance puzzle"],"#physics #science #experiment #shorts"),
"s103":("Let go of a slinky: what falls first, the top or the bottom? #physics #slowmotion",
"The bottom of a falling slinky hangs in the air, with nothing below it. For a quarter of a second it has no idea that you let go.",
"""from math import sqrt
stretch, g = 1.0, 9.81      # it hangs one meter longer than when it is closed
t = sqrt(2 * stretch / (3 * g))
print("the bottom stays in the air for", round(t, 2), "seconds")
print("then everything falls at", round(g * t, 1), "meters per second")
""","While it hangs, the spring pulls the bottom up exactly as hard as gravity pulls it down. Letting go at the top changes nothing down there, until the closing turns arrive.\\n\\nThe animation uses the real timing. I also simulated 300 little weights on springs: until the top arrives, the bottom does not move at all.\\n\\nTry it: hang a slinky from a chair, film it in slow motion, let go.",["slinky","slow motion","falling slinky"],"#physics #slowmotion #science #shorts"),
"s104":("Can you jump through a postcard? #puzzle #papercraft #math",
"One postcard, one pair of scissors, no glue. Cut it the right way, and you can climb right through it.",
"""from math import hypot
width, height, strip = 6, 4, 0.25       # a postcard in inches, cut every quarter inch
cuts = round(width / strip) - 1         # in, out, in, out
slanted = hypot(strip, height / 2 - 2 * strip)
loop = 2 * (cuts - 1) * slanted + 2 * (height - 2 * strip)
print(cuts, "cuts, then the loop pulled tight is", round(loop / 12, 1), "feet around")
""","Do it yourself: fold the card the long way. Cut from the fold almost to the edge, then from the edge almost to the fold, and so on. Start and end with a cut from the fold. Then cut open the fold, but leave the first and the last strip whole. Pull gently!\\n\\nThe paper in the animation is a simulation: 4,800 little triangles that bend but do not stretch.",["postcard trick","paper puzzle","topology"],"#puzzle #papercraft #math #shorts"),
"s105":("Can a quarter fit through a hole the size of a dime? #puzzle #math #trick",
"The hole is exactly as big as a dime. The quarter is a third wider. No tearing, no cutting, no stretching. And it still drops through.",
"""from math import pi
dime, quarter = 17.91, 24.26       # how wide they are, in millimeters (U.S. Mint)
slot = pi * dime / 2               # half the edge of the hole, pulled straight
print("the quarter is", quarter, "mm wide, the slot can get up to", round(slot, 1), "mm long")
""","Do it yourself: trace a dime on a piece of paper and cut out the circle. Fold the paper through the middle of the hole, with the quarter inside. Now lift both ends of the fold, gently. The round hole becomes a long slot, and the quarter drops out.\\n\\nThe paper in the animation is a simulation: it bends, and the coin falls when the slot is long enough.",["coin trick","quarter and dime","paper trick"],"#puzzle #math #coins #shorts"),
"s106":("2 paper clips, 1 dollar bill: what happens when you pull? #magic #physics #puzzle",
"Fold a bill like an S, put on two paper clips, and pull both ends. The clips jump off the bill, and they are linked.",
"""# what lies behind what, from the front to the back
layers = ["red wire", "paper", "yellow wire", "paper", "red wire", "paper", "yellow wire"]
wires = [x for x in layers if x != "paper"]      # the bill is pulled out
print(", ".join(wires))
print("they take turns, so they are linked" if wires[:2] == wires[2:] else "they come apart")
""","Try it: fold the bill in three parts, like an S. One clip holds the front two layers, the other clip holds the back two, both at the top edge. Pull slowly at first, then with a little jerk.\\n\\nIt works with any strip of paper. (The money in this video is play money.)",["paper clip trick","dollar bill trick","science trick"],"#magic #physics #puzzle #shorts"),
"s107":("Anchor overboard: does the water level go up or down? #physics #puzzle",
"A little boat with an iron anchor floats in a tank. The captain throws the anchor into the water. Does the level go up, down, or stay the same? Take a guess before the splash.",
"""iron = 7.87             # how many times as heavy as water
anchor = 1.0            # size of the anchor in liters
on_board = iron * anchor      # a floating boat pushes away the weight it carries
on_the_ground = anchor        # a sunken anchor only pushes away its own size
print("water pushed away:", on_board, "liters, then only", on_the_ground)
""","Try it: let a small bowl full of coins float in a bigger bowl of water and mark the level. Then put the coins into the water instead.\\n\\nThe rope hangs loose, so it doesn't carry any of the weight. All heights in the animation are calculated from the volumes.",["boat and anchor puzzle","archimedes principle","buoyancy","water level"],"#physics #puzzle #science #shorts"),
"s108":("4 houses, one road: what's the shortest way to connect them? #math #puzzle",
"Four houses on the corners of a square, 100 feet apart. Three sides make 300 feet. A cross makes 283. There is something shorter, and soap film finds it all by itself.",
"""from math import sqrt
side = 100                  # feet between two neighbors
print("three sides:", 3 * side, "feet")
print("the cross:", round(2 * sqrt(2) * side), "feet")
print("split in two:", round((1 + sqrt(3)) * side), "feet")
""","Try it: two sheets of clear plastic, four screws between them, dip it into soapy water and pull it out.\\n\\nThis is called the Steiner tree problem. Soap film pulls itself into a shape that can't get shorter by small changes. With many pins it may miss the very shortest one.",["shortest path puzzle","steiner tree","soap film","soap bubbles math"],"#math #puzzle #soapfilm #shorts"),
"s109":("The car speeds up: which way does the helium balloon go? #physics #puzzle",
"A ball on a string, a passenger and a helium balloon sit in a car. The car suddenly speeds up. Everybody gets pressed backward. Everybody but one.",
"""from math import atan, degrees
air, helium = 1.2, 0.17        # a cubic meter, in kilograms
print("air is about", round(air / helium), "times as heavy as helium")
push, gravity = 5.4, 9.8       # a quick start, in meters per second, every second
print("the string leans forward by", round(degrees(atan(push / gravity))), "degrees")
""","Why: for everything inside, a car that speeds up feels like a car that is tilted backward. The heavy air collects at the back, and the balloon floats the other way, just like it floats up in a quiet room.\\n\\nYou can try it with any helium balloon on a string, as a passenger and with closed windows.",["helium balloon in car","buoyancy","physics puzzle","science experiment"],"#physics #puzzle #science #shorts"),
"s110":("Ball, disk, or ring: which one wins the race? #physics #puzzle #race",
"Same size, same weight, same ramp. One of them wins every single time, and it has nothing to do with how heavy or how big it is.",
"""from math import sqrt
where_the_weight_sits = {"ball": 2/5, "disk": 1/2, "ring": 1}
for name, k in where_the_weight_sits.items():
    print(name, "needs", round(sqrt(1 + k), 2), "times as long as something that slides without friction")
""","Every solid ball needs the same time, big or small, light or heavy. So does every solid disk, and every thin ring. (As long as they roll and don't slip.)\\n\\nTry it at home: a marble, a coin on its edge, and a roll of tape.",["rolling race","moment of inertia","which one is faster","marble race"],"#physics #puzzle #marblerace #shorts"),
"s111":("Two tracks, one has a dip: which marble wins? #physics #puzzle #marblerun",
"Two marbles start at the same height and finish at the same height. One track is level, the other one goes down and up again, so it's longer. Guess before they roll.",
"""from math import sqrt, cos, pi, hypot
def time(dip, way=8.0, drop=0.4, n=20000):       # both marbles start with a small drop
    z = lambda x: -dip * (1 - cos(2 * pi * x / way)) / 2
    t = 0
    for i in range(n):
        a, b = way * i / n, way * (i + 1) / n
        t += hypot(b - a, z(b) - z(a)) / sqrt(drop - z((a + b) / 2))      # way divided by speed
    return t
print("level track:", round(time(0), 1), " with a dip:", round(time(1.35), 1))
""","Both marbles have the same speed at the end. But the lower one was faster all the way through the dip.\\n\\nThe animation calculates the rolling step by step, without friction losses. If a dip is too steep or friction is high, the marble can lose its lead.",["marble race","double track paradox","which marble wins","marble run"],"#physics #puzzle #marblerun #shorts"),
"s112":("One block for a round, a square and a triangular hole: possible? #puzzle #geometry",
"Three holes: a circle, a square and a triangle. One single block passes through all of them and fills each one exactly. Can you picture it before you see it?",
"""from math import pi
wide = tall = 2.0            # the block is as tall as it is wide
print("round hole:", round(pi * (wide / 2) ** 2, 2))
print("square hole:", wide * tall)
print("triangular hole:", wide * tall / 2)
""","Carve one yourself: take a piece of cucumber that is as tall as it is wide. Make two slanted cuts, from the middle line of the top down to the two sides of the bottom. Done.",["shape sorter","one block three holes","spatial puzzle","3d shapes"],"#puzzle #geometry #iqtest #shorts"),
"s113":("Turn the red wheel: does Yellow stay dry? #puzzle #gears #iqtest",
"Three gears, one crossed belt, one rope, and a tub of water. Follow the directions in your head before the machine starts.",
"""direction = "clockwise"                    # how the red wheel turns
flip = {"clockwise": "counterclockwise", "counterclockwise": "clockwise"}
for part in ("blue gear", "green gear", "drum behind the crossed belt"):
    direction = flip[direction]
    print(part, "turns", direction)
print("The rope hangs on the left side, so it goes", "down" if direction == "counterclockwise" else "up")
""","Two rules are enough: gears that touch turn in opposite directions, and a crossed belt turns the direction around, too. A belt that isn't crossed would keep it.",["gear puzzle","mechanical reasoning","which way does it turn","iq test"],"#puzzle #gears #iqtest #shorts"),
"s114":("Straight, steep, or curved: which slide is the fastest? #physics #puzzle #race",
"Three slides with the same start and the same finish, and nobody gets a push. Pick your slide before the light turns green. The shortest way is not the one you want!",
"""from math import pi, sqrt
g = 9.81                     # meters per second per second
r = 1.0                      # the slides: 2 m high, 3.14 m long
height, length = 2 * r, pi * r
curve = pi * sqrt(r / g)
straight = sqrt(2 * (height ** 2 + length ** 2) / (g * height))
steep = sqrt(2 * height / g) + length / sqrt(2 * g * height)
for name, t in (("curve", curve), ("steep", steep), ("straight", straight)):
    print(name + ":", round(t, 2), "seconds")
""","Without friction. \"Steep\" is a straight drop with a level floor here; a rounded corner saves a little time. The winning shape is a cycloid, the path of a point on a rolling wheel. Johann Bernoulli asked the question in 1696, and Newton answered it, too.",["brachistochrone","fastest slide","cycloid","physics puzzle"],"#physics #puzzle #race #shorts"),
"s115":("Top, middle, or bottom: who gets down the slide first? #physics #puzzle #race",
"Three identical slides, three different starting heights, and nobody gets a push. Who wins: the one with the steep start, or the one who is almost there already?",
"""from math import cos, pi, sin, sqrt
def time_down(start, steps=100000):      # slide on a cycloid, 0 = top, 1 = bottom
    t, p0 = 0.0, start * pi
    d = (pi - p0) / steps
    for i in range(steps):
        p = p0 + (i + 0.5) * d
        drop = cos(p0) - cos(p)          # height lost so far
        t += sqrt(2 - 2 * cos(p)) * d / sqrt(2 * 9.81 * drop)
    return t
for start in (0, 0.4, 0.7):
    print("start at", start, "takes", round(time_down(start), 2), "seconds")
""","Without friction, for a slide 2 meters high. The curve is a cycloid, the path of a point on a rolling wheel. Christiaan Huygens found this in 1659 and used it to build a better pendulum clock.",["tautochrone","same time slide","cycloid","physics puzzle"],"#physics #puzzle #race #shorts"),
"s116":("How high must you start to survive the loop? 🎢 #physics #satisfying #3danimation",
"Four brave friends, four starting heights, one loop. Half the height, the same height, 15 percent more ... who makes it around? The fall is calculated, not drawn by hand.",
"""from math import sqrt
for height in (0.5, 1.0, 1.15, 1.25):        # where you start; the loop is 1.0 high
    left = max(0, height - 1.0)              # height you still have left at the top
    share = sqrt(2 * left / 0.5)             # speed there / speed needed to stay on
    print(f"start at {height:.0%}: {share:.0%} of the speed you need at the top")
""","Without friction, for a rider who slides. Heights are measured at the middle of the rider. A rolling ball has to start at 135 percent, because it also has to spin. Real coasters use a drop shape for the loop instead of a circle.",["loop the loop","roller coaster physics","physics simulation","3d animation"],"#physics #satisfying #3danimation #shorts"),
"s117":("How steep until even the TRIANGLE rolls? 🔺 #math #satisfying #3danimation",
"Six wheels of equal weight: a round one, then 12, 8, 6, 4 and 3 sides. The board tilts slowly, and one after the other they go over. Guess the angle for the triangle before it happens!",
"""for sides in (12, 8, 6, 4, 3):
    print(sides, "sides: over at", 180 / sides, "degrees")
print("round: at once")
""","The board is so sticky that nothing slides. A shape goes over when its middle has passed the front corner. In a regular shape with n sides, that takes a tilt of 180/n degrees.",["polygon wheels","regular polygons","tipping point","physics simulation"],"#math #satisfying #3danimation #shorts"),
"s118":("How soft do you have to be to fit through the hole? 0% to 100% #satisfying #3danimation #physics",
"Hard as steel, 25% soft, 50% soft ... which one is the first to squeeze through? Guess before the third one drops. The hats are not coming along.",
"""ball, hole = 1.0, 0.695              # width of the ball, width of the hole
print("The hole is", round(100 * (1 - hole / ball)), "percent too small.")
long = 1 / hole ** 2                 # a tube as wide as the hole, same volume
print("As a tube, the ball is", round(long * 2 / 3, 2), "times as long as before.")
""","A real calculation: every ball is an elastic skin around a fixed volume, like a water balloon, with 2,562 points and 1,200 steps per second. Only the stiffness of the skin changes. The percentages are my slider from steel to slime.",["soft body simulation","0 to 100 softness","squeeze through","jelly"],"#satisfying #3danimation #physics #shorts"),
"s119":("You can keep ONE box: which has the most gold? 💰 #math #satisfying #3danimation",
"One big gold ball, 64 smaller ones, or 4,096 tiny ones, all in boxes of the same size. Choose one before I melt them all down.",
"""from math import pi
box = 2.0                                # all boxes are equal cubes
for per_side in (1, 4, 16, 100):
    balls = per_side ** 3
    radius = box / per_side / 2
    gold = balls * 4 / 3 * pi * radius ** 3
    print(f"{balls:,} balls: {gold / box ** 3:.1%} of the box is gold")
""","This is for balls stacked in straight rows, each one in its own cube. Shifted layers, like oranges at the market, can hold up to 74 percent, if the balls are small compared with the box.",["sphere packing","gold balls","volume puzzle","which has more"],"#math #satisfying #3danimation #shorts"),
"s120":("10 friends on swings: will they EVER line up again? 🎶 #satisfying #3danimation #physics",
"They all start together, and two seconds later it is chaos. Or is it? Every friend plays one note each time it comes back. Wait for the last one.",
"""from math import pi
T, g = 20, 9.81                          # all together again after 20 seconds
for swings in range(16, 26):             # one more swing for each friend
    period = T / swings
    string = g * (period / (2 * pi)) ** 2
    print(swings, "swings:", round(100 * string, 1), "cm of string")
""","This is called a pendulum wave. Try it at home: ten nuts on threads of these lengths, let go together. (The formula is for small swings. The friends swing 34 degrees wide, so the animation uses the exact motion.)",["pendulum wave","satisfying loop","pendulum","oddly satisfying"],"#satisfying #3danimation #physics #shorts"),
"s121":("0%, 50%, 90%, 100% ... what if a ball bounces back 110%? 🌙 #physics #satisfying #3danimation",
"Zero percent: splat. Fifty: tired. One hundred: forever. And with 110 percent a ball comes back ten percent higher every single time, which gets out of hand very quickly. Watch Yellow.",
"""from math import log, ceil
start = 2.0                                          # dropped from two meters
moon = (384_400 - 6_371 - 1_737) * 1000              # meters, from ground to ground, on average
bounces = ceil(log(moon / start) / log(1.1))         # ten percent higher every time
print("Bounce number", bounces, "reaches the Moon.")
for n in (10, 50, 100, 199, 200):
    print(n, "bounces:", f"{start * 1.1 ** n / 1000:,.2f} km")
""","No real ball can do this: every bounce loses a bit of energy, so 100 percent is already impossible. Ten percent more, two hundred times, is a factor of 190 million.",["bounce","exponential growth","to the moon","what if"],"#physics #satisfying #3danimation #shorts"),
"s122":("How many balloons do you need to fly? 🎈 10? 100? 1,000? #physics #satisfying #3danimation",
"Ten balloons, a hundred, a thousand ... and Yellow is still sitting on the scale. Make your guess, then watch the numbers. (Please do not try this. Getting down is the hard part.)",
"""lift = 10                 # grams, one normal 11 inch party balloon filled with helium
for kilos in (4, 25, 60, 80):
    print(kilos, "kg:", f"{kilos * 1000 // lift:,}", "balloons")
""","Ten grams is the lift of an 11 inch latex balloon in the helium chart of burton + BURTON, a balloon supplier. The strings would add some weight, so take a few more. The bunch in the animation really has 6,000 balloons in it.",["helium balloons","how many balloons to lift a person","fly with balloons","up"],"#physics #satisfying #3danimation #shorts"),
"s123":("Everyone on Earth in ONE box: how big is it? 📦🌍 #math #satisfying #3danimation",
"One person, a thousand, a million, a billion, and then all of us. Guess the size of the box before the last step. Bigger than a city? Bigger than a country?",
"""side = 0.5                               # meters for one person, in each direction
for people in (1, 1_000, 1_000_000, 1_000_000_000, 8_000_000_000):
    box = side * people ** (1 / 3)
    print(f"{people:,} people: a box of {box:,.1f} m")
""","Everybody gets half a meter each way. That is 125 liters, about twice the volume of a body, but you would have to curl up. For comparison: the Empire State Building is 443 meters tall with its antenna, the Burj Khalifa 828.",["world population","how big","cube root","scale comparison"],"#math #satisfying #3danimation #shorts"),
"s124":("All the gold ever mined in ONE box: how big is it? 🏆 #math #satisfying #3danimation",
"Every crown, every coin, every wedding ring, and all the bars in all the vaults: melt everything down and pour it into one box. Guess the size before the last step.",
"""tons = 222_600                 # metric tons mined so far (World Gold Council, 2026)
density = 19.32                # metric tons per cubic meter
for t in (1, 1_000, tons):
    print(f"{t:,} tons: a cube of {(t / density) ** (1 / 3):.2f} m")
""","Gold is so heavy that one ton is a cube of only 37 cm. The World Gold Council gives the same size for the whole amount: 22.6 meters on each side.",["gold","all the gold in the world","gold cube","how big"],"#math #satisfying #3danimation #shorts"),
"s125":("All the water on Earth in ONE ball: A, B, or C? 💧🌍 #math #satisfying #3danimation",
"Oceans, ice, rivers, clouds: collect every drop in one ball and hold it next to the Earth. Which size is right? Ball B is as big as the Moon.",
"""import math
d = 1385                            # km across: all the water on, in and above the Earth (USGS)
print(f"{math.pi / 6 * d ** 3 / 1e9:.2f} billion cubic km of water")
print(f"{(d / 12742) ** 3:.2%} of Earth's volume")
print(f"sea on a basketball: {3.7 / 6371 * 120:.2f} mm deep")
""","The sea looks endless because it covers 71% of the globe, but on average it is only 3.7 km deep. Earth is 12,742 km across.",["water on earth","all the water in one ball","scale comparison","earth"],"#math #satisfying #3danimation #shorts"),
"s126":("How fast must you throw a ball to hit YOURSELF in the back? 🌍 #physics #space #3danimation",
"Throw it, and it lands. Throw it harder, and it lands further away. But the Earth is round, so there is a speed where the ground curves away just as fast as the ball falls ...",
"""from math import pi, sqrt
GM, earth, start = 398_600, 6_371, 6_371 + 400        # km; thrown from the height of the Space Station, no air
mph = 1.609344 / 3600                                 # one mile per hour in km per second
for speed in (6_000, 12_000, 16_500, 17_000):
    a = 1 / (2 / start - (speed * mph) ** 2 / GM)     # half the length of the path around the Earth's center
    low, lap = 2 * a - start - earth, 2 * pi * sqrt(a ** 3 / GM) / 60
    print(f"{speed:,} mph: lowest point {low:,.0f} km, {'lands' if low == -abs(low) else f'back after {lap:.0f} minutes'}")
print(f"never comes back: {sqrt(2 * GM / start) / mph:,.0f} mph")
""","Isaac Newton had this idea more than 300 years ago, with a cannon on a very high mountain. Yellow is the only thing that is not to scale.",["orbit","newtons cannonball","space station","how satellites stay up"],"#physics #space #3danimation #shorts"),
"s127":("Jump into a hole through the WHOLE Earth: what happens? 🕳️🌍 #physics #space #3danimation",
"From pole to pole, straight through the core, and no air in the hole. Do you get stuck in the middle, fly out the other side, or come back? Pick one before Yellow jumps.",
"""from math import pi, sqrt
R, g = 6_371_000, 9.82              # radius in meters, pull at the ground in meters per second squared
print(f"same density everywhere: {pi * sqrt(R / g) / 60:.0f} minutes")
print(f"same pull all the way down: {2 * sqrt(2 * R / g) / 60:.0f} minutes")
""","The first answer, 42 minutes, is the famous one. But the Earth has a heavy iron core, so the pull stays strong for the first 1,800 miles. With the measured density of the real Earth it takes 38 minutes and 11 seconds (Alexander Klotz, 2015), and you pass the center at 22,000 miles an hour. The layers are drawn to scale.",["hole through the earth","gravity tunnel","earth core","what if"],"#physics #space #3danimation #shorts"),
"s128":("Same jump on 5 worlds: where do you NEVER come back down? ☄️ #physics #space #3danimation",
"Everybody jumps at the same moment with the same speed, enough for half a meter on Earth. The rest is gravity, shown in real time. Who lands first, who lands last, and who doesn't land at all?",
"""v = (2 * 9.81 * 0.5) ** 0.5            # speed of a jump that is half a meter high on Earth
for world, g in (("Jupiter", 24.79), ("Earth", 9.81), ("Moon", 1.62), ("Pluto", 0.62)):
    print(f"{world}: {v * v / 2 / g:.1f} m high, {2 * v / g:.1f} seconds in the air")
print(f"all of them leave the ground at {v:.1f} m/s")
""","The comet is 67P, the one the Rosetta mission landed on: it is so small that about one meter per second is enough to leave it forever. Jupiter has no solid ground, so Orange brought a platform. Gravity values: NASA.",["gravity","jump on other planets","comet 67p","pluto"],"#physics #space #3danimation #shorts"),
"s129":("The Earth suddenly STOPS spinning: who stays on their feet? 🌍🛑 #physics #space #3danimation",
"Yellow is on the equator, Pink is in New York, Green is on the North Pole. One of them will hardly notice. Who is it: A, B, or C?",
"""from math import cos, pi, radians
around = 2 * pi * 6_378                       # km around the equator
for place, latitude in (("Equator", 0), ("New York", 40.7), ("North Pole", 90)):
    kmh = around * cos(radians(latitude)) / 23.934       # one turn takes 23 hours and 56 minutes
    print(f"{place}: {kmh:,.0f} km/h = {kmh / 1.609344:,.0f} mph")
""","You don't feel it because the ground, the air and the oceans all move along with you, at a steady speed. And don't worry: nothing could stop the Earth that quickly.",["earth stops spinning","what if","inertia","equator speed"],"#physics #space #3danimation #shorts"),
"s130":("Everyone on Earth JUMPS at once: how far does the Earth move? 🌍 #physics #space #3danimation",
"Eight billion people stand close together and jump at the same moment. How far does that push the Earth: A, a meter, B, a millimeter, or C, less than an atom?",
"""people = 8.1e9 * 62        # kg: 8.1 billion people, 62 kg each
earth = 5.972e24           # kg
jump = 0.30                # m
print(f"The Earth is {earth / people:.2g} times heavier")
print(f"It moves {jump * people / earth:.1e} m, and one atom is about 1e-10 m")
""","And that is with everybody in the same place. Spread around the globe, the pushes cancel each other and the Earth moves even less. When everybody lands, it is back where it was.",["everyone jumps at once","what if","newton third law","earth"],"#physics #space #3danimation #shorts"),
}
SENT={"s69","s70","s76","s77","s81","s85","s87","s88","s89","s104"}      # uploaded before the market check of 1 Jan: unchanged
def tags(k,h):
    """the hashtags of the 3D animation niche behind the topic (RESEARCH.md, 1 Jan 2027)"""
    return h if k in SENT else " ".join(dict.fromkeys([x for x in h.split() if x!="#shorts"][:2]+["#satisfying","#3danimation","#shorts"]))
if __name__=="__main__":
    for k in sys.argv[1:] or M:
        t,d,c,n,tg,h=M[k]; assert len(t)<=100 and "<" not in c+d+n and ">" not in c+d+n,k; print("==",k,"\n"+subprocess.run([sys.executable,"-c",c],capture_output=True,text=True,check=True).stdout,end=""); D=d+"\n\nCheck it yourself (Python):\n\n"+c.rstrip()+("\n\n"+n if n else "")+END+tags(k,h); assert len(D.encode())<5000
        json.dump(dict(title=t,description=D,tags=T+tg+([] if k in SENT else ["3d animation","satisfying","physics simulation"]),chapters={}),open(f"/home/user/Case_study/youtube-channel/en/{k}/meta.json","w"),indent=1,ensure_ascii=False)
