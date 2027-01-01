"""meta.json for x03"""
import json,os
D=os.path.dirname(os.path.abspath(__file__)); W=json.load(open(D+"/times.json")); A=W["AT"]; S={n:a for n,a,b in W["SHOTS"]}
T="The Fastest Things Ever vs. You on the Couch | 3D Speed Comparison"
CH=[(0,"One second for everyone"),(S["s1"],"Snail, tortoise, Sahara ant"),(S["s2"],"Usain Bolt, the cat, the cheetah"),(S["s3"],"Formula 1 car, falcon, shuttle, jet, sound"),(A["d7"],"About that couch"),(S["s4"],"Bullet, SR-71, the Moon"),(S["s5"],"Space station, Apollo 10, Voyager 1"),(A["f8"],"How is the couch doing?"),(S["s6"],"Parker Solar Probe"),(A["g3"],"Can a couch beat that?"),(S["s7"],"Light"),(S["s8"],"The winners")]
C="\n".join(f"{int(t+.3)//60}:{int(t+.3)%60:02d} {n}" for t,n in CH); assert all(b-a>=10 for (a,_),(b,_) in zip(CH,CH[1:])),[round(b-a,1) for (a,_),(b,_) in zip(CH,CH[1:])]
X='''Everyone gets exactly one second: a snail, a cat, a cheetah, a rifle bullet, the fastest spacecraft ever built. And you, on your couch. In which place does the couch finish: last, tenth or second? Guess first, then watch.

'''+C+'''

What did your gut say? And who should get one second next? Tell me in the comments.

The small print, for the curious:
Speed only makes sense when you say: compared to what? The couch does 0 compared to the floor, 465 meters per second compared to the middle of the Earth, 30 kilometers per second compared to the Sun, and about 230 kilometers per second compared to the middle of the Milky Way. The rocket gets that last ride for free, too. So yes, we cheat a little. But only for the couch.
465 meters per second is a couch at the equator. In New York it is 353, still a little faster than sound. In London it is 290.
Nobody knows the speed of the Sun around the Milky Way exactly. Measurements say 220 to 250 kilometers per second: https://arxiv.org/pdf/2407.12551
Snail: 33 centimeters in 2 minutes, 1995: https://guinnessworldrecords.com/world-records/70393-fastest-snail-racing
Tortoise, 2014: https://guinnessworldrecords.com/world-records/77951-fastest-tortoise
Sahara silver ant, 108 body lengths per second: https://sciencenews.org/article/sahara-silver-ants-world-fastest-despite-relatively-short-legs
Usain Bolt: top speed in his 9.58 s world record, 2009. House cat: about 30 mph for a short sprint. Cheetah: 64 mph. Falcon: 242 mph in a dive. Formula 1: 372.5 km/h, 2016.
Badminton shuttle: 565 km/h, 2023: https://www.guinnessworldrecords.com/world-records/92507-fastest-badminton-hit-male
Sound: in air at 20 degrees Celsius. Rifle bullet: 5.56 mm, about 3,100 feet per second at the muzzle.
SR-71, 1976: https://www.guinnessworldrecords.com/world-records/63087-fastest-speed-for-a-manned-aircraft
Moon: https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html
Apollo 10, 1969: https://guinnessworldrecords.com/world-records/66125-fastest-speed-achieved-by-humans
Parker Solar Probe, December 24, 2024: https://www.guinnessworldrecords.com/world-records/66135-fastest-spacecraft-speed.html
The racers are drawn in the same size, otherwise you couldn't see them. The tracks and the maps are to scale.

Check it yourself (Python):

from math import pi
day, year = 86164, 365.256 * 86400  # seconds
print("Earth turns:", round(2 * pi * 6378137 / day), "m per second at the equator")
print("Moon:", round(2 * pi * 384.4e6 / (27.3217 * 86400)), "m per second")
print("Earth around the Sun:", round(2 * pi * 149.6e6 / year, 1), "km per second")
print("Light:", round(299792.458 / 40075, 2), "times around the Earth in one second")

Animation generated with code. Narration is an AI voice.

#speed #comparison #3danimation'''
G=["speed comparison","3d speed comparison","fastest things ever","fastest things in the universe","how far in one second","one second","fastest animals","cheetah","usain bolt","speed of light","parker solar probe","sr-71","3d animation","comparison","space","couch","science","earth speed"]
assert len(T)<=100 and len(X.encode())<=5000 and "<" not in X and ">" not in X and sum(len(g)+3 for g in G)<480,(len(X.encode()),sum(len(g)+3 for g in G))
json.dump(dict(title=T,description=X,tags=G),open(D+"/meta.json","w"),indent=1,ensure_ascii=False); print(len(T),len(X.encode()),sum(len(g)+3 for g in G)); print(C)
i=X.index("from math"); j=X.index("\n\nAnimation"); print("-----"); exec(X[i:j])
