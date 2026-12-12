from tensor import *
import tensor
from functools import lru_cache

@lru_cache(None)
def terms(d,ratio):
    if d<=8:return list(blocks(d,ratio))
    B=int(env("BASE",8))
    # Keep lower order terms. Higher blocks are confined to single-ray
    # characters or the invariant scalar part unless EXTRA is requested.
    full=list(blocks(B,ratio))
    for k,g,t in blocks(d,ratio):
        if not int(env("MULT",0)) and g!=one:continue
        if not int(env("EXTRA",0)) and any(t[0][2]):continue
        if k not in env("TYPES","vec,nrm,sca"):continue
        full=[(h,m,S) for h,m,S in full if k!=h or g!=m or S[0]!=t[0]]
        full.append((k,g,t))
    return full
def limited(d,a):
    for mode,i,j in orbits(c):
        dd=d if mode in env("ADD","TBS") else int(env("BASE",8))
        for ib,(k,g,t) in enumerate(terms(dd,mode=='R')):
            cols=[]
            for l,w in enumerate(t):
                for m,r in enumerate(t[:l+1]):
                    M=atom(k,g,w,r)
                    if m!=l:M=M+atom(k,g,r,w)
                    p,q=apply2(mode,i,j,M,a)
                    cols.append({**{(0,*key):b for key,b in p.items()},**{(1,*key):b for key,b in q.items()}})
            yield (mode,i,j,ib),len(t),cols
def run(d):
    vis=Q(env("VIS",".79313"))
    tensor.directions=limited
    info=setup(d,(1-vis)/3)
    solver.solve([info],int(env("IT",80)),float(env('TOL',2.e-8)))
if __name__=="__main__":run(int(sys.argv[1]))
