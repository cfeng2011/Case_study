"""Crust of a rustic loaf (s206): golden brown, darker patches, flour dust, fine cracks."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from tex import *
def main():
    W,H=2048,1024; n1,n2,n3,n4=noise(W,H,4,11,5),noise(W,H,7,5,6),noise(W,H,60,8,2),noise(W,H,16,21,4); S=lambda x,a,b:np.clip((x-a)/(b-a),0,1)
    c0,c1,c2,fl=[np.array(c,float)[None,None] for c in((222,142,66),(168,88,34),(112,54,22),(250,232,200))]; u=S(n1,.36,.66)[:,:,None]; a=c0*(1-u)+c1*u; v=(S(n2,.58,.74)*.75)[:,:,None]; a=a*(1-v)+c2*v
    cr=np.abs(n4-.5); k=(1-S(cr,.006,.022))[:,:,None]*.45; a=a*(1-k)+np.array([240,196,130.])[None,None]*k      # fine light cracks
    f=(S(n2[::-1],.50,.64)*S(n3,.42,.62)*.80)[:,:,None]; a=a*(1-f)+fl*f; arr(a,"loaf")
if __name__=="__main__": main()
