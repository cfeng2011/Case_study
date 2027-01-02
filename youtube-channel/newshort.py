"""Registers a new Short everywhere: python3 newshort.py en/NAME/spec.py   (spec.py: TITLE DESC TAGS CARD CROP LINE BONUS PLAN ZH LOC HOOK)
writes meta.json, the card and its picture frame (nextup.py), the spoken line (tease), the bonus question, the plan name, the Chinese line of the owner's page and the ten translated titles. Order of the series: setchain below."""
import sys,os,re,json,ast,runpy
R=os.path.dirname(os.path.abspath(__file__)); E=R+"/en/"; J=lambda x:json.dumps(x,ensure_ascii=False)
def w(f,s,py=True): py and ast.parse(s); open(f+".new","w").write(s); os.replace(f+".new",f)
def entry(f,n,line,at):
    """replaces or adds a one-line entry `n=…` after the text `at`"""
    s=open(f).read(); m=re.search(rf"\n {n}=\([^\n]*\n[^\n]*\),|\n{n}=\[[^\n]*\],",s)
    if m: s=s[:m.start()]+"\n"+line+s[m.end():]
    else: i=s.index(at); s=s[:i]+"\n"+line+s[i:]
    w(f,s)
def dictentry(s,name,n,v):
    """NAME=dict(n=v,… : one-line dictionaries"""
    m=re.search(rf"(?<=[(,\s]){n}=\((?:[^()\"]|\"(?:[^\"\\]|\\.)*\")*\)",s[s.index(name+"=dict("):]); i=s.index(name+"=dict(")
    return s[:i+m.start()]+f"{n}={v}"+s[i+m.end():] if m else s.replace(name+"=dict(",f"{name}=dict({n}={v},",1)
def register(f):
    q=runpy.run_path(f); n=os.path.basename(os.path.dirname(os.path.abspath(f))); assert len(q["TITLE"])<=100 and not re.search("[<>]",q["TITLE"]+q["DESC"]),"title or <>"; assert len(q["LOC"])==10 and max(map(len,q["LOC"]))<=100
    d=q["DESC"].strip()+"\n\nAnimation generated with code. Narration is an AI voice.\n\n"+q.get("TAGLINE","#math #physics #puzzle #shorts"); w(f"{E}{n}/meta.json",json.dumps(dict(title=q["TITLE"],description=d,tags=q["TAGS"],chapters={}),indent=1,ensure_ascii=False)+"\n",False)
    p=E+"b3/nextup.py"; s=open(p).read(); s=dictentry(s,"TEXT",n,"("+J(q["CARD"][0])+","+J(q["CARD"][1])+")"); s=dictentry(s,"CROP",n,"({},{},{})".format(*q["CROP"])); w(p,s)
    p=E+"b3/hooks.py"; s=open(p).read(); w(p,dictentry(s,"HOOK",n,"("+",".join(J(x) for x in q["HOOK"])+",)"))
    p=E+"b3/tease/script.json"; T=json.load(open(p)); old=dict(T).get(n); T=[x for x in T if x[0]!=n]+[[n,q["LINE"]]]; w(p,json.dumps(T,indent=0,ensure_ascii=False),False); a=E+f"b3/tease/audio/{n}"
    if old!=q["LINE"]: [os.remove(a+x) for x in(".mp3",".json") if os.path.exists(a+x)]
    entry(E+"b3/bonus.py",n,f" {n}=({J(q['BONUS'][0])}+T,\n      {J(q['BONUS'][1])}),",re.search(r"\n s2\d\d=\(",open(E+"b3/bonus.py").read())[0])
    entry(E+"loc.py",n,f"{n}=["+", ".join(J(x) for x in q["LOC"])+"],",re.search(r"\ns2\d\d=\[",open(E+"loc.py").read())[0])
    p=R+"/replan.py"; s=open(p).read(); m=re.search(rf"(?<=[(,]){n}=\"[^\"]*\"",s); s=s[:m.start()]+f"{n}={J(q['PLAN'])}"+s[m.end():] if m else s.replace("N=dict(",f"N=dict({n}={J(q['PLAN'])},",1); w(p,s)
    p=R+"/page/zh.json"; s=open(p).read(); l=f'"{n}":[{J(q["ZH"][0])}, {J(q["ZH"][1])}]'; m=re.search(rf'"{n}":\[[^\n]*\]',s); s=s[:m.start()]+l+s[m.end():] if m else s.rstrip().rstrip("}").rstrip()+",\n"+l+"\n}\n"; json.loads(s); w(p,s,False); print("registered",n,len(q["TITLE"]),"characters")
def setchain(jan,feb):
    """order of the series from 2 January and from 1 February; fixed: s182 on 4, s186 on 14, s177 on 15 February"""
    p=E+"b3/nextup.py"; s=open(p).read(); m=re.search(r'CHAIN="([^"]+)"',s); old=m[1].split(); new=jan+feb; T=runpy.run_path(p)["TEXT"]
    assert len(jan)==30 and len(new)==len(set(new)) and feb[3]=="s182" and feb[13]=="s186" and feb[14]=="s177",(len(jan),feb[3],feb[13],feb[14],[x for x in new if new.count(x)>1]); assert all(x in T for x in new[1:]),[x for x in new[1:] if x not in T]; gone=set(old)-set(new); gone and print("no longer in the series:",*gone); w(p,s.replace(m[1]," ".join(new))); print("added:",*(set(new)-set(old)))
if __name__=="__main__":
    if sys.argv[1]=="chain": setchain(os.environ["JAN"].split(),os.environ["FEB"].split())
    else: [register(f) for f in sys.argv[1:]]
