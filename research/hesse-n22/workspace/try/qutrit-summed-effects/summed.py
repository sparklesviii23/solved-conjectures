"""Enforce ternary feasibility after summing over the other six contacts."""
import fit,split,four,collapse
from fit import *
def canonical(m):
    return min(four.perm(q,r) for q in (m,four.conj(m)) for r in four.S4[2])
def transfers(d):
    mono=set()
    for kind,k,gen in four.blocks4(d,0):
        if kind!='T':break
        for i,r in enumerate(gen):
            for s in gen[:i+1]:
                for _,h in four.pair(k,r,s):
                    if four.occurs(h)[3]<=1:
                        mono.add(canonical(h))
                        mono.add(canonical(four.tracer(h)[0]))
    for h in sorted(mono):
        C={}
        four.emit(C,'T',h,1,F(1,12),0,1)
        C={z:w for z,w in C.items() if z[0] in (1,2)}
        if not C:continue
        L=fields((e,0,H*(-1)) for e,_,H in collapse.contract((0,*h),3))
        for e,p in L.items():p[0][0],p[0][1]=p[0][1],p[0][0]
        M=writefields(L)
        yield C,M
import fit as engine
old=engine.add4
def changed(d,inc,alpha,m,top):
    gram,zero,op=old(d,inc,alpha,m,top)
    v=list(transfers(d))
    print('new transfers',len(v),flush=True)
    return gram,zero,op+v
engine.add4=changed
if __name__=='__main__':engine.fit(*map(int,sys.argv[1:3]),*map(float,sys.argv[3:5]),*map(int,sys.argv[5:]))
