"""The card at the end of a Short: a picture and the question of the next puzzle, in place of 'A new puzzle every day'.
AFTER: which puzzle follows which one (the plan in TODO.md); TEXT: its question in two short lines; CROP: what the picture shows, left, top and size in the 1080 x 1920 picture.
tease/: one spoken line per puzzle ("Tomorrow: …"), heard at the end of the Short before it (python3 tts_local.py en/b3/tease af_heart 1.12).
python3 b3/nextup.py build DIR : cuts the pictures (b3/next/NAME.jpg) out of stills DIR/NAME.jpg"""
import os,sys,json
D=os.path.dirname(os.path.abspath(__file__))
CHAIN="s88 s223 s203 s224 s225 s178 s226 s220 s183 s228 s222 s217 s209 s104 s219 s211 s198 s221 s194 s184 s197 s93 s86 s214 s77 s207 s204 s215 s210 s103 s216 s201 s79 s182 s187 s97 s206 s200 s188 s91 s196 s199 s90 s186 s177 s193 s92 s190 s191 s213 s212 s195 s218 s189 s95 s72 s75 s71 s192 s99 s205 s109 s180 s107 s202 s84 s179 s126 s105 s185 s125 s106".split(); AFTER=dict(zip(CHAIN,CHAIN[1:]))
TEXT=dict(s228=("Sharpened pencils: why","is the paint wavy?"),s226=("How does the lead get","inside a pencil?"),s225=("Elevator cables snap:","how far do you fall?"),s224=("Fall through the Earth:","how long does it take?"),s223=("Your tape measure's","hook is loose: broken?"),s222=("One straight cut:","how many pieces?"),s221=("Two cuts: how many","linked rings?"),s220=("One bagel, one cut:","what comes out?"),s219=("Bend a dry spaghetti:","how many pieces?"),s218=("Two gear machines:","which one is stuck?"),s217=("Pull both ends: which","rope makes a knot?"),s216=("Six glasses,","level 2!"),s215=("Can you fill this cup","to the top?"),s214=("Ice on steel or on wood:","which melts first?"),s213=("How many squares are","on this waffle?"),s212=("Half as wide: how much","paper is left?"),s211=("Open the tap: which","glass fills up first?"),s77=("Free chocolate forever?","Where is the trick?"),s209=("Your cake dries out?","You cut it wrong!"),s210=("Peel an orange, lay it","flat: which shape?"),s204=("3 houses, 9 lines,","not one crossing?"),s205=("The ladder slips: which","path does the cat take?"),s206=("5 slices of bread: which","has the most crust?"),s207=("Tilt the knife: what","shape is the cut?"),s203=("Can you cut a bagel","into a KNOT?"),s97=("This SAT question had no","right answer. Solve it!"),s99=("17 blocks: what is the","smallest box?"),s90=("Pizza cut off center:","can it still be fair?"),s91=("Orange ring or Earth ring:","which has more volume?"),s95=("Cut it into 4 pieces,","all exactly the same!"),s93=("Donut, 3 straight cuts:","how many pieces?"),
    s92=("Share this cake fairly","with just 1 cut!"),s86=("1 large pizza or","2 medium ones?"),s84=("A square cake,","fair for 7 people?"),s72=("3 cuts: can you get","8 equal pieces?"),s75=("Pizza, 4 straight cuts:","how many pieces?"),s79=("1 cut through a cube:","a perfect hexagon?"),s71=("Triangle into square","with just 3 cuts?"),
    s80=("Fix the roof with","just 2 cuts!"),s82=("How many half glasses","fill 1 full glass?"),s78=("7 nights, 7 gold links,","only 1 cut!"),s83=("9 pegs, 4 straight","lines: can you?"),s73=("6 matches: can you","make 4 triangles?"),s74=("Save the fish: move","just 3 matches!"),
    s183=("Hang it on 2 nails so it","falls if you pull out 1!"),s103=("Let go of a slinky:","which end falls first?"),s184=("How many holes does","a straw have?"),s191=("100 cats, 100 mice:","how many minutes?"),s178=("Glue 2 rings, cut both:","what do you get?"),
    s198=("10 lb left, 10 lb right:","what does it show?"),s126=("Throw a ball so fast that","it hits you in the back?"),s105=("A quarter through a hole","the size of a dime?"),s106=("Pull the dollar bill:","what do the clips do?"),
    s182=("3 rings: can you","pull them apart?"),s197=("Drop the bottle:","does it still leak?"),s195=("2 balloons: which","way does the air go?"),s189=("Spin it in space:","what happens next?"),s202=("3 quick puzzles:","can you get 3/3?"),
    s177=("A sprinkler that sucks:","which way does it spin?"),s201=("Will this spinning","wheel fall down?"),s192=("Pull the pedal back:","which way does it roll?"),s200=("A 1-ton boat: is","1 bucket enough?"),s196=("Heat the ring: does","the hole get smaller?"),
    s199=("Which part of a train","moves backward?"),s188=("A magnet in a copper","pipe: what happens?"),s193=("3 holes: which jet","lands farthest?"),s180=("2 linked rings: unlink","them without cutting!"),s187=("Drop both balls: how","high does it fly?"),
    s186=("Twist, glue, cut:","what do you get?"),s109=("The car speeds up: where","does the balloon go?"),s190=("Saw it in two: which","piece is heavier?"),s185=("20 rubber bands,","cut only 1!"),s104=("Can you jump through","a postcard?"),
    s194=("Can a mouse","hold a car?"),s107=("Anchor overboard:","water up or down?"),s125=("All water in one ball:","how big is it?"),s179=("The floor is lava,","and only 1 cut!"))
CROP=dict(s228=(215,520,650),s226=(400,395,650),s225=(225,640,700),s224=(230,690,640),s223=(380,790,640),s222=(105,505,870),s221=(90,420,900),s220=(170,560,760),s219=(215,470,650),s218=(150,440,470),s217=(285,480,600),s216=(60,560,960),s215=(170,400,780),s214=(215,740,650),s213=(130,680,820),s212=(10,440,1060),s211=(40,420,1000),s77=(90,450,900),s209=(110,520,860),s210=(215,505,650),s204=(50,530,980),s205=(130,530,930),s206=(90,590,870),s207=(70,500,950),s203=(100,440,900),s97=(150,470,800),s99=(90,620,860),s90=(180,640,740),s91=(240,790,600),s95=(120,590,840),s93=(60,480,960),s92=(130,620,820),s86=(90,520,900),s84=(130,560,820),s72=(220,560,600),s75=(90,520,900),s79=(150,600,780),s71=(90,520,900),
    s80=(130,600,820),s82=(100,640,860),s78=(120,560,840),s83=(130,790,820),s73=(240,740,600),s74=(190,500,740),
    s183=(130,330,820),s103=(130,180,900),s184=(90,680,900),s191=(60,470,960),s178=(190,660,700),s198=(80,500,920),s126=(60,420,960),s105=(140,620,940),s106=(100,520,900),
    s182=(200,520,700),s197=(90,480,900),s195=(80,540,920),s189=(120,560,840),s192=(130,480,850),s200=(140,640,800),s196=(130,400,820),s199=(230,560,830),s188=(80,340,930),s193=(0,480,900),s180=(0,480,940),s187=(250,600,830),s186=(160,560,760),
    s190=(90,700,900),s185=(100,620,880),s179=(170,520,760),s109=(90,600,900),s104=(210,640,680),s107=(80,620,900),s177=(120,560,840),s201=(330,560,740),s194=(60,460,900),s125=(160,420,820))
def after(name):
    """(picture file or None, two lines) of the puzzle after this one, or None"""
    n=AFTER.get(name); return (f"{D}/next/{n}.jpg" if os.path.exists(f"{D}/next/{n}.jpg") else None,TEXT[n]) if n else None
def tease(name):
    """(sound file, seconds until the last word ends, text) of the line about the puzzle after this one, or None"""
    n=AFTER.get(name); f=f"{D}/tease/audio/{n}"; return (f+".mp3",json.load(open(f+".json"))["character_end_times_seconds"][-1],dict(json.load(open(D+"/tease/script.json")))[n]) if n and os.path.exists(f+".json") and os.path.exists(f+".mp3") and not os.environ.get("NOTEASE") else None
if __name__=="__main__" and sys.argv[1]=="build":
    from PIL import Image
    os.makedirs(D+"/next",exist_ok=True)
    for n,(x,y,w) in CROP.items():
        f=f"{sys.argv[2]}/{n}.jpg"
        if not os.path.exists(f): print("no still",n); continue
        im=Image.open(f).convert("RGB"); k=im.width/1080; im.crop((int(x*k),int(y*k),int((x+w)*k),int((y+w)*k))).resize((320,320),Image.LANCZOS).save(f"{D}/next/{n}.jpg",quality=88)
    T=[Image.open(f"{D}/next/{n}.jpg") for n in("s198","s195","s197")]; o=Image.new("RGB",(320,320),"#FFFFFF")      # three quick puzzles (s202): a strip of each
    for i,(im,x) in enumerate(zip(T,(112,186,108))): o.paste(im.crop((x,0,x+104,320)),(i*108,0))
    o.save(D+"/next/s202.jpg",quality=90)
    print(len(os.listdir(D+"/next")),"pictures")
