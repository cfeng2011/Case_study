"""English captions of a film from its own recordings: python3 captions.py x27 … → en/x27/x27.en.srt (story films and ladder films)"""
import sys,os,importlib.util as iu; R=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,R+"/en/b3"); NAMES=sys.argv[1:]; sys.argv=["x","times"]
def ts(v): v=int(round(v*1000)); return f"{v//3600000:02}:{v//60000%60:02}:{v//1000%60:02},{v%1000:03}"
for n in NAMES:
    d=f"{R}/en/{n}"; q=iu.spec_from_file_location("film_"+n,d+"/film.py"); m=iu.module_from_spec(q); q.loader.exec_module(m); L=[]; z=0.
    if hasattr(m,"PARTS"):
        for k,P_ in m.PARTS.items(): p=P_(f"{d}/{k}"); L+=[(a+z,b+z,x) for a,b,x in p.subs]; z+=int(p.total*30)/30
    else: p=[v for v in vars(m).values() if isinstance(v,type) and v.__module__=="film_"+n][-1](d); L=list(p.subs); z=p.total
    L=[(a,min(b,L[i+1][0]-.01) if i+1<len(L) else min(b,z),x) for i,(a,b,x) in enumerate(L)]; assert all(b>a for a,b,_ in L)
    open(f"{d}/{n}.en.srt","w").write("\n".join(f"{i+1}\n{ts(a)} --> {ts(b)}\n{x}\n" for i,(a,b,x) in enumerate(L))); print(n,len(L),"captions, last one ends at",ts(L[-1][1]),"film",round(z,1),"s; longest",max(len(x) for *_,x in L))
