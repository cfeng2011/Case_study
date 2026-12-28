"""q03 "8 Numbers Your Brain Can't Handle": every number in the script, computed. Facts from outside are constants with their source; print and assert everything."""
import math
P=8.3e9                      # people on Earth, end of 2026 (UN World Population Prospects 2024, medium variant)
Y=365.25*86400
# 1 seconds
d=1e6/86400; y=1e9/Y; k=1e12/Y; print(f"1 a million seconds = {d:.2f} days, a billion = {y:.2f} years, a trillion = {k:,.0f} years"); assert round(d)==12 and round(y)==32 and 31000<k<32000
# 2 yes/no questions
n=math.ceil(math.log2(P)); print(f"2 questions to find one person among {P:.2e}: {n} (2^33 = {2**33:,}, 2^32 = {2**32:,}); 20 questions reach {2**20:,}"); assert n==33 and 2**32<P<=2**33
def ask(i,N=8_300_000_000):
    lo,hi,q=0,N,0
    while hi-lo>1: m=(lo+hi)//2; q+=1; lo,hi=(lo,m) if i<m else (m,hi)
    return q
q=[ask(i) for i in (0,1,4_111_222_333,8_299_999_999,5_000_000_000)]; print("  halving, tried on five people:",q); assert max(q)<=33
# 3 the Moon, if Earth were a basketball (NASA fact sheets: mean distance 384,400 km, apogee 405,500 km, mean diameters)
E,M,D,A=12742,3474.8,384400,405500; ball=24.0; print(f"3 basketball {ball} cm: Moon = {M/E*ball:.2f} cm (tennis ball 6.5-6.9), distance {D/E*ball/100:.2f} m = {D/E:.1f} Earths"); assert 6.4<M/E*ball<6.9 and round(D/E*ball/100)==7
planets=dict(Mercury=4879,Venus=12104,Mars=6779,Jupiter=139822,Saturn=116464,Uranus=50724,Neptune=49244); s=sum(planets.values()); print(f"  the seven other planets side by side: {s:,} km; free space mean {D-E/2-M/2:,.0f} km, at the farthest {A-E/2-M/2:,.0f} km"); assert D-E/2-M/2<s<A-E/2-M/2
# 4 the jar: doubles every minute, full at 12:00
f=lambda m:2.0**(m-60); print("4 jar: 11:59",f(59),"11:55",f"{f(55):.3%}","11:50",f"{f(50):.3%}"); assert f(59)==.5 and abs(f(55)-.03125)<1e-12
# 5 everyone in one place, 50 cm x 50 cm each
a=P*.25/1e6; T=2194; F=543940; print(f"5 space: {a:,.0f} km2, a square of {math.sqrt(a):.1f} km; Tokyo {T} km2 (Tokyo Metropolitan Government), France {F:,}, Africa 30,370,000; France / need = {F/a:.0f}"); assert a<T
# 6 folding paper 0.1 mm thick
th=lambda n:2**n*1e-4; print("6 fold",{n:f"{th(n):,.4g} m" for n in (7,10,23,26,27,30,41,42,50,51)}); assert th(41)<D*1e3<th(42) and th(26)<8849<th(27) and th(30)>1e5 and th(50)<149.6e9<th(51) and th(23)>828 and th(24)>828 and th(42)<149.6e9 and A*1e3<th(42) and .01<th(7)<.02 and (th(42)-th(41))>D*1e3/2
# 7 orders of a deck
N=math.factorial(52); age=13.8e9*Y; h=P*age; print(f"7 52! = {N} ({len(str(N))} digits, {N:.3e}); everyone shuffling once a second since the Big Bang: {h:.2e}, one in {N/h:.1e}; atoms on Earth about 1.33e50, 52! is {N/1.33e50:.1e} times more"); assert len(str(N))==68 and N>1.33e50
# 8 a glass of water, 250 ml; oceans 1.335 billion km3 (NOAA)
mol=250/18.015*6.02214076e23; g=1.335e9*1e12/.25; print(f"8 molecules in a glass {mol:.2e}; glasses in the oceans {g:.2e}; ratio {mol/g:,.0f}; molecules that come back: {mol*(.25/(1.335e9*1e12)):,.0f}"); assert 1500<mol/g<1600
print("all numbers hold")
