"""lands.json: the 195 countries (193 members and 2 observer states of the United Nations) sorted by area; d = diameter in km of a ball with the same area.
Areas: open data set "countries" by mledoze (ODbL), npm package world-countries 5.1.0; four values from the World Bank (surface area, 2024). `python3 -I lands.py countries.json`"""
import json,math,sys,os
D=os.path.dirname(os.path.abspath(__file__)); W=dict(US=9831510,CN=9562910,PK=796100,PH=300000)
N={"Vatican City":"Vatican City","Saint Kitts and Nevis":"Saint Kitts|and Nevis","Saint Vincent and the Grenadines":"St. Vincent and|the Grenadines","Antigua and Barbuda":"Antigua and|Barbuda","Marshall Islands":"Marshall|Islands","São Tomé and Príncipe":"São Tomé and|Príncipe","Trinidad and Tobago":"Trinidad|and Tobago","Equatorial Guinea":"Equatorial|Guinea","Solomon Islands":"Solomon|Islands","Dominican Republic":"Dominican|Republic","Bosnia and Herzegovina":"Bosnia and|Herzegovina","United Arab Emirates":"United Arab|Emirates","United Kingdom":"United|Kingdom","Republic of the Congo":"Congo","Papua New Guinea":"Papua New|Guinea","Central African Republic":"Central African|Republic","United States":"United|States","North Macedonia":"North|Macedonia"}
c=json.load(open(sys.argv[1])); L=[]
for x in c:
    if x.get("unMember") or x["cca2"] in("VA","PS"): a=W.get(x["cca2"],x["area"]); n=x["name"]["common"]; L.append(dict(n=n,l=N.get(n,n),c=x["cca2"].lower(),a=a,d=round(2*math.sqrt(a/4/math.pi),4)))
L.sort(key=lambda q:q["a"]); assert len(L)==195; T=sum(q["a"] for q in L); json.dump(L,open(D+"/lands.json","w"),ensure_ascii=False,indent=0); print(len(L),"total",round(T),"km2, one ball:",round(math.sqrt(T/math.pi),1),"km; with Antarctica",round(math.sqrt((T+14.2e6)/math.pi),1)); print(" ".join(q["c"] for q in L))
