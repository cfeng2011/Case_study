"""When what happens: the first run with a photo at the finish, the slow one, and one from other heights."""
from slides import *
LOW=(0.,1.15,2.15); LOW3=(.55,1.75,2.45); PHOTO=.95
def plan(b,r=.46):
    """b: times of the words; returns the rides and film-time-to-run-time maps"""
    q=lambda k,d: b.get(k,d); g1=q("gate",9.); T=q("tie",12.)+.02-g1; w=[Way("curve",d) for d in LOW]; w3=[Way("curve",d) for d in LOW3]; g=(w[0].tf/T)**2; R=[Ride(k,g,r) for k in w]; F1=Film([(g1,0.),(g1+T,T),(g1+T+PHOTO,T+.01),(g1+T+PHOTO+1.,T+.9)]); g2=q("higher",16.)-.10; F2=Film([(g2,0.),(q("steeper",19.),.42*T),(q("curve_",22.),.80*T),(q("exactly",24.)+.05,1.0*T),(q("exactly",24.)+.45,1.02*T),(q("exactly",24.)+1.3,1.6*T)]); g3=q("like",25.5)+.10; T3=q("tie2",27.)+.10-g3; k3=(w3[0].tf/T3)**2; R3=[Ride(k,k3,r) for k in w3]; F3=Film([(g3,0.),(g3+T3,T3),(g3+T3+9,T3+9)]); return dict(g1=g1,T=T,R=R,F1=F1,g2=g2,F2=F2,g3=g3,T3=T3,R3=R3,F3=F3)
def way(P,i,t):
    """way and speed of rider i at the film time t, with the quick moves back to the start"""
    R,R3,g2,g3=P["R"][i],P["R3"][i],P["g2"],P["g3"]; e=lambda a,b: (lambda u:u*u*(3-2*u))(min(1,max(0,(t-a)/(b-a))))
    if t<g2-.62: return R(P["F1"](t)) if t>P["g1"] else (R.w.q0,0.)
    if t<g2: q=R(P["F1"](g2-.62))[0]; return q+(R.w.q0-q)*e(g2-.62,g2-.08),0.
    if t<g3-.72: return R(P["F2"](t))
    if t<g3: q=R(P["F2"](g3-.72))[0]; return q+(R3.w.q0-q)*e(g3-.72,g3-.06),0.
    return R3(P["F3"](t))
if __name__=="__main__":
    P=plan({}); print("first run: finish at the film times",[round(P["F1"].when(r.tf),3) for r in P["R"]],"slow",[round(P["F2"].when(r.tf),3) for r in P["R"]],"third",[round(P["F3"].when(r.tf),3) for r in P["R3"]])
