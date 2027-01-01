"""x07, part 4: the pictures that belong to one sentence only"""
from scenes7c import *
class Scenes(SceneC):
    def stage_(s,c,t,N,n,a,b,al_):
        """the stage on the left"""
        if N in("grid",): s.grid(c,t,al_)
        elif N=="regroup": s.grid(c,t,al_)
        elif N=="ask": s.grid(c,t,.20*al_,names=.5); s.question(c,t,n)
        elif N=="belt": x,y,R,z=s.bobat(t); s.beltway(c,t,(x-.0*R,y+.10*R))
        elif hasattr(type(s),'st_'+N): getattr(s,'st_'+N)(c,t,n,a,b,al_)
        else: s.grid(c,t,al_); tag(c,N.upper()+' (to do)',730,560,60)
    def do_rule(s,c,t,a,b,al_): n=rnd(t); s.topline(c,t); s.grid(c,t,.16*max(0.,1-(t-a)/.3)); s.rulecard(c,t,n); x,y,R,z=s.bobat(t); s.drawbob(c,t,x,y,R,tools=z,look=(-.35,.05)); s.duo(c,t); s.says(c,t)
    def __getattr__(s,k):
        if k.startswith("do_") and not hasattr(type(s),k): return lambda c,t,a,b,al_: (s.topline(c,t),s.grid(c,t,al_),s.column(c,t),s.says(c,t),tag(c,k[3:].upper()+" (to do)",730,560,60))
        raise AttributeError(k)
