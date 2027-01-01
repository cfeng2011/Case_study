"""x18, the numbers: how big every country is, and how big the fourteen hungry things are.
python3 data18.py TABLE03.xls : reads table 3 of the UN Demographic Yearbook 2025 (surface area: land, rivers and lakes) and writes area.json; without an argument: prints who eats whom
Changes to the UN table, all of them printed in the description of the film:
- Kiribati: the UN leaves out 84 km2 of uninhabited islands (its note 171), they are added here
- Bahrain: 786.8 km2, the newest figure of its government (bahrain.bh, Facts and Figures, 13 May 2024); the UN still has 778.4
- Nauru 21 and Sudan 1,878,000 km2 (World Bank): the UN has no number for them"""
import json,os,sys,re,html,unicodedata,math; D=os.path.dirname(os.path.abspath(__file__))
#        key, what it is, its name, km2, where the number comes from
THINGS=[("park","ONE PARK","Central Park",3.41,"843 acres, Central Park Conservancy"),
("rides","ONE THEME PARK","Walt Disney World",101.2,"about 25,000 acres, The Walt Disney Company, annual report"),
("plant","ONE PLANT","Seagrass in Shark Bay",200.,"University of Western Australia, 2022"),
("port","ONE AIRPORT","King Fahd Airport",776.,"776 km2; Guinness World Records says 780"),
("ranch","ONE FARM","King Ranch",3339.,"825,000 acres, King Ranch"),
("berg","ONE ICEBERG","Iceberg B-15",11000.,"about 11,000 km2 in March 2000, NASA; ESA says 11,655"),
("city","ONE CITY","Chongqing",82403.,"Chongqing municipality, official"),
("texas","ONE STATE","Texas",695662.,"268,596 square miles, US Census Bureau"),
("npark","ONE NATIONAL PARK","Northeast Greenland",972000.,"Guinness World Records"),
("isle","ONE ISLAND","Greenland",2166086.,"Nordic Council"),
("forest","ONE FOREST","The Amazon",6000000.,"at least 6 million km2, NASA; WWF says 6.7"),
("desert","ONE DESERT","The Sahara",9200000.,"about 9.2 million km2; other sources say 9.0 to 9.4"),
("ice","ONE CONTINENT","Antarctica",14200000.,"about 14.2 million km2, NASA"),
("pluto","ONE DWARF PLANET","Pluto",4*math.pi*1188.3**2,"radius 1188.3 km, Nimmo and others 2017 (New Horizons)")]
SUBS=dict(VAT="holysee",PSE="stateofpalestine",CZE="czechia",RUS="russianfederation",KOR="republicofkorea",PRK="democraticpeoplesrepublicofkorea",SYR="syrianarabrepublic",LAO="laopeoplesdemocraticrepublic",COD="democraticrepublicofthecongo",COG="congo",CIV="cotedivoire",FSM="micronesia",STP="saotomeandprincipe",CPV="caboverde",TUR="turkiye",GBR="unitedkingdomofgreatbritainandnorthernireland",VNM="vietnam",BRN="bruneidarussalam",MDA="republicofmoldova",TZA="unitedrepublicoftanzania",USA="unitedstatesofamerica",VEN="venezuela",BOL="bolivia",IRN="iran",NLD="netherlands",SSD="republicofsouthsudan",PNG="papuanewguinea")
FIX=dict(ki=726.34+84,bh=786.8,nr=21.,sd=1878000.)
def read(xls,countries):
    s=open(xls,encoding="utf-8-sig",errors="replace").read(); N=lambda t: re.sub(r"[^a-z]","",unicodedata.normalize("NFD",t.lower()).encode("ascii","ignore").decode()); T={}; name=None
    for m in re.finditer(r"<ss:Row\b([^>]*?)(?:/>|>(.*?)</ss:Row>)",s,re.S):
        r=[]; i=0
        for k in re.finditer(r"<ss:Cell\b([^>]*?)(?:/>|>(.*?)</ss:Cell>)",m.group(2) or "",re.S):
            ix=re.search(r'ss:Index="(\d+)"',k.group(1)); i=int(ix.group(1)) if ix else i+1; d=re.search(r"<ss:Data[^>]*>(.*?)</ss:Data>",k.group(2) or "",re.S); st=re.search(r'StyleID="(\w+)"',k.group(1)); r.append((i,st and st.group(1),html.unescape(re.sub(r"<[^>]+>","",d.group(1))).strip() if d else ""))
        if r and r[0][1]=="sCountryName": name=r[0][2]
        elif name and any(x[1]=="sRefDate" for x in r): T[N(re.split(r" - |\n",name)[0].split("(")[0])]=next((x[2] for x in r if x[0]==15),"")
    o={}
    for x in json.load(open(countries)):
        if not(x.get("unMember") or x["cca3"] in("VAT","PSE")): continue
        c=x["cca2"].lower(); v=next((T[k] for k in(SUBS.get(x["cca3"]),N(x["name"]["common"]),N(x["name"]["official"])) if k and k in T),None)
        if c in FIX: o[c]=FIX[c]; continue
        assert v not in(None,"","..."),(c,x["name"]["common"],v); o[c]=float(v)
    return o
if os.path.exists(D+"/area.json"):
    AREA=json.load(open(D+"/area.json")); ROW=sorted(AREA,key=lambda q:AREA[q]); MEAL=[]; _i=0
    for _t in THINGS: _e=[q for q in ROW[_i:] if AREA[q]<_t[3]]; _i+=len(_e); MEAL.append(_e)
    WHO={q:n for n,e in enumerate(MEAL) for q in e}; LEFTN=[195-sum(len(e) for e in MEAL[:n+1]) for n in range(len(MEAL))]
if __name__=="__main__":
    if len(sys.argv)>1:
        a=read(sys.argv[1],sys.argv[2]); assert len(a)==195,len(a); json.dump(dict(sorted(a.items(),key=lambda q:q[1])),open(D+"/area.json","w"),indent=0); print(len(a),"countries")
    else:
        for n,(t,e) in enumerate(zip(THINGS,MEAL)):
            i=ROW.index(e[-1])+1; nx=ROW[i] if i<195 else None; print(f"{n+1:2} {t[1]:18} {t[2]:22} {t[3]:>12,.1f} eats {len(e):3}, left {LEFTN[n]:3} | {' '.join(e) if len(e)<20 else e[0]+' ... '+' '.join(e[-3:])} | next {nx} {AREA.get(nx,0):,.1f} (+{(AREA.get(nx,0)/t[3]-1)*100:.1f} %)")
