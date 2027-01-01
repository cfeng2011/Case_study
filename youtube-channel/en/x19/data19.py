"""x19, the numbers: how many people live in every country (UN World Population Prospects 2024, middle projection for 1 July 2026, by way of Our World in Data), and eleven crowds.
python3 data19.py : prints who eats whom"""
import json,os; D=os.path.dirname(os.path.abspath(__file__)); AREA=json.load(open(D+"/people.json"))      # AREA = people: the ball of a country is as large as its people
#        key, what it is, its name, how many, where the number comes from
THINGS=[("us","ONE TINY CHANNEL","Gut vs Math",3.,"our own subscribers on 1 January 2027"),
("ship","ONE SHIP","Icon of the Seas",9950.,"7,600 guests and 2,350 crew, every bed taken"),
("school","ONE SCHOOL","City Montessori School, Lucknow",61345.,"pupils on 10 August 2023, Guinness World Records"),
("stadium","ONE STADIUM","Narendra Modi Stadium, Ahmedabad",132000.,"seats"),
("concert","ONE CONCERT","Lady Gaga in Rio, May 3, 2025",2100000.,"the city of Rio; her team says 2.5 million"),
("station","ONE TRAIN STATION","Shinjuku, Tokyo",3590000.,"passengers on an average day in 2018"),
("game","ONE VIDEO GAME","Steal a Brainrot",25868678.,"players at the same moment on 11 October 2025, Guinness World Records"),
("city","ONE CITY","Jakarta, Indonesia",41900000.,"UN World Urbanization Prospects 2025"),
("blocks","ONE PLAYGROUND","Roblox",151500000.,"users on an average day, July to September 2025, its best quarter"),
("channel","ONE YOUTUBE CHANNEL","MrBeast",533000000.,"subscribers on 25 December 2026"),
("sponge","ONE KITCHEN SPONGE","A piece smaller than a sugar cube",54e9,"up to 54 billion bacteria in one cubic centimeter, Scientific Reports 2017")]
ROW=sorted(AREA,key=lambda q:AREA[q]); MEAL=[]; _i=0
for _t in THINGS: _e=[q for q in ROW[_i:] if AREA[q]<_t[3]]; _i+=len(_e); MEAL.append(_e)
WHO={q:n for n,e in enumerate(MEAL) for q in e}; LEFTN=[195-sum(len(e) for e in MEAL[:n+1]) for n in range(len(MEAL))]
if __name__=="__main__":
    for n,(t,e) in enumerate(zip(THINGS,MEAL)):
        i=195-LEFTN[n]; nx=ROW[i] if i<195 else None; print(f"{n+1:2} {t[1]:20} {t[2]:34} {t[3]:>16,.0f} eats {len(e):3}, left {LEFTN[n]:3} | {' '.join(e)} | next {nx} {AREA.get(nx,0):,} (+{(AREA.get(nx,0)/t[3]-1)*100:.2f} %)")
