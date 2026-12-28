"""scene.py qNN n [N] : 第 n 题从头到尾 N 帧，平铺成 $WORK/scene_qNN_n.png"""
import sys,os; k,n=sys.argv[1],int(sys.argv[2]); N=int(sys.argv[3]) if len(sys.argv)>3 else 24; sys.path[:0]=[f"en/{k}","en","."]; sys.argv=["x"]
import importlib.util; sp=importlib.util.spec_from_file_location("r",f"en/{k}/render.py"); r=importlib.util.module_from_spec(sp); sp.loader.exec_module(r); E=r.E; T=E.Q[n-1]["T"]
if n==1: print({q["name"]:"".join(f" {a}:{b:.1f}" for a,b in q["T"].items() if not isinstance(b,list)) for q in E.Q[:0]},round(E.total,1))
a,b=T["q"]+.4,T["end"]-.3; E.strip(f"{os.environ['WORK']}/scene_{k}_{n}.png",[a+(b-a)*(i+.5)/N for i in range(N)],6)
