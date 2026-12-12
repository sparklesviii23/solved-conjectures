"""One additional power in the four-label cone. All weights u=3a."""
import together as t
from together import *
env=os.getenv
L=Q(env("LEFT",".3885"))
H=Q(env("RIGHT","3"))
d=int(env("RAISE",2))
dim=int(env('UNIT',1))
F=(1,1,1,1)
a0=pad(F)
def elevated(i):
    return pad(tuple(1+(j==i) for j in range(4)))
def scalar(m):
    i,j,x=m
    return canon(i,j,[divmod(k,4) for k in x])
def extra_zeros():
    seen=set()
    for name,l in four.rels(2*d+1):
        for k in range(2 if name=='K' else 3):
            for i in [0,1,2,3]:
                C={}
                for s,g in l:push(C,reduced(k,elevated(i),unit(scalar(g))),s)
                if not C:continue
                h=tuple(sorted(C.items()))
                if h in seen:continue
                seen.update([h,tuple((a,-b) for a,b in h)])
                yield ('raised-zero',),0,[C]
def weighted(alpha):
    for mode,k,gen in four.blocks4(d,0,dim):
        if mode not in env('AMODES','TBSR'):continue
        for slot in dict(T=[0,1,3],S=[0,1],B=[0,1,2],R=[0,1,2])[mode]:
            if env('SLOT') and str(slot) not in env('SLOT'):continue
            u=elevated(slot)
            lower=[]; upper=[]
            for a,x in enumerate(gen):
                for b,y in enumerate(gen[:a+1]):
                    c={};g={}
                    for sign,h0 in four.pair(k,x,y):
                        M=scalar(h0)
                        z=sign*(1+(a!=b))
                        push(c,operation(mode,0,1,M,a0,alpha),z)
                        push(g,operation(mode,0,1,M,u,alpha),z)
                    low=g.copy()
                    push(low,c,-L)
                    high={}
                    push(high,c,H)
                    push(high,g,-1)
                    lower.append(low);upper.append(high)
            yield ('lo',mode,k,slot),len(gen),lower
            yield ('hi',mode,k,slot),len(gen),upper
def extra(d0,a,b,c,alpha):
    yield from extra_zeros()
    yield from t.blocks(d0,a,b,c,alpha)
    yield from weighted(alpha)
def main(d0,a,b,c):
    assert N==6
    t.start()
    al=(1-Q(env("VIS",".79313")))/3
    data=extra(d0,a,b,c,al)
    if env('COUNT'):
        p=sdp.wt.assemble(data)
        print(p[0].shape,p[1].shape,p[1].nnz,Counter(k[0] for k in p[-1]),flush=True)
        return
    solver.solve([sdp.wt.info(data)],int(env('IT',48)),float(env('TOL',2.e-8)))
if __name__=="__main__":main(*map(int,sys.argv[1:5]))
