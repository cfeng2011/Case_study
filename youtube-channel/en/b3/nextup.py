"""The card at the end of a Short: a picture and the question of the next puzzle, in place of 'A new puzzle every day'.
AFTER: which puzzle follows which one (the plan in TODO.md); TEXT: its question in two short lines; CROP: what the picture shows, left, top and size in the 1080 x 1920 picture.
python3 b3/nextup.py build DIR : cuts the pictures (b3/next/NAME.jpg) out of stills DIR/NAME.jpg"""
import os,sys
D=os.path.dirname(os.path.abspath(__file__))
CHAIN="s88 s183 s103 s184 s191 s178 s198 s182 s194 s197 s195 s189 s202 s177 s201 s192 s200 s196 s199 s188 s193 s180 s190 s186 s109 s179 s187 s185 s107 s104 s125 s105 s126 s106".split(); AFTER=dict(zip(CHAIN,CHAIN[1:]))
TEXT=dict(s183=("Hang it on 2 nails so it","falls if you pull out 1!"),s103=("Let go of a slinky:","which end falls first?"),s184=("How many holes does","a straw have?"),s191=("100 cats, 100 mice:","how many minutes?"),s178=("Glue 2 rings, cut both:","what do you get?"),
    s198=("10 lb left, 10 lb right:","what does it show?"),s126=("Throw a ball so fast that","it hits you in the back?"),s105=("A quarter through a hole","the size of a dime?"),s106=("Pull the dollar bill:","what do the clips do?"),
    s182=("3 rings: can you","pull them apart?"),s197=("Drop the bottle:","does it still leak?"),s195=("2 balloons: which","way does the air go?"),s189=("Spin it in space:","what happens next?"),s202=("3 quick puzzles:","can you get 3/3?"),
    s177=("A sprinkler that sucks:","which way does it spin?"),s201=("Will this spinning","wheel fall down?"),s192=("Pull the pedal back:","which way does it roll?"),s200=("A 1-ton boat: is","1 bucket enough?"),s196=("Heat the ring: does","the hole get smaller?"),
    s199=("Which part of a train","moves backward?"),s188=("A magnet in a copper","pipe: what happens?"),s193=("3 holes: which jet","lands farthest?"),s180=("2 linked rings: unlink","them without cutting!"),s187=("Drop both balls: how","high does it fly?"),
    s186=("Twist, glue, cut:","what do you get?"),s109=("The car speeds up: where","does the balloon go?"),s190=("Saw it in two: which","piece is heavier?"),s185=("20 rubber bands,","cut only 1!"),s104=("Can you jump through","a postcard?"),
    s194=("Can a mouse","hold a car?"),s107=("Anchor overboard:","water up or down?"),s125=("All water in one ball:","how big is it?"),s179=("The floor is lava,","and only 1 cut!"))
CROP=dict(s183=(130,330,820),s103=(130,180,900),s184=(90,680,900),s191=(60,470,960),s178=(190,660,700),s198=(80,500,920),s126=(60,420,960),s105=(140,620,940),s106=(100,520,900),
    s182=(200,520,700),s197=(90,480,900),s195=(80,540,920),s189=(120,560,840),s192=(130,480,850),s200=(140,640,800),s196=(130,400,820),s199=(230,560,830),s188=(80,340,930),s193=(0,480,900),s180=(0,480,940),s187=(250,600,830),s186=(160,560,760),
    s190=(90,700,900),s185=(100,620,880),s179=(170,520,760),s109=(90,600,900),s104=(210,640,680),s107=(80,620,900),s177=(120,560,840),s201=(330,560,740),s194=(60,460,900),s125=(160,420,820))
def after(name):
    """(picture file or None, two lines) of the puzzle after this one, or None"""
    n=AFTER.get(name); return (f"{D}/next/{n}.jpg" if os.path.exists(f"{D}/next/{n}.jpg") else None,TEXT[n]) if n else None
if __name__=="__main__" and sys.argv[1]=="build":
    from PIL import Image
    os.makedirs(D+"/next",exist_ok=True)
    for n,(x,y,w) in CROP.items():
        f=f"{sys.argv[2]}/{n}.jpg"
        if not os.path.exists(f): print("no still",n); continue
        im=Image.open(f).convert("RGB"); k=im.width/1080; im.crop((int(x*k),int(y*k),int((x+w)*k),int((y+w)*k))).resize((320,320),Image.LANCZOS).save(f"{D}/next/{n}.jpg",quality=88)
    print(len(os.listdir(D+"/next")),"pictures")
