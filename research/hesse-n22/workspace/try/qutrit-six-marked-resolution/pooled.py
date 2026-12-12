"""Augment conditionally marked triples with fully symmetric degree-four quartets."""
from minor import *
import collapse, minors
def unmarked(k,e,M):
    out={}
    for t in (0,1,2,N-1):
        m=1 if t!=N-1 else N-3
        push(out,red(k,e,M,t),Q(m,N))
    return out
def lift(h,z):
    k,a0,b,x=h
    assert k in range(3)
    J=[i for i in range(4) if i!=z]
    order={i:j for j,i in enumerate(J)}
    def convert(m):
        a,b,x=m
        return unit(canon(order.get(a,-1),order.get(b,-1),tuple((order[y//4],order[y%4]) for y in x)))
    W=(a0,b,x);n=four.occurs(W)[z]
    assert n<2
    v=convert(collapse.raw_contract(W,z) if n else W)
    e=pad((1,1,1));ops=[(v,e,2 if n else 6)]
    for j in J:
        f=list(e);f[order[j]]+=1
        ops.append((convert(collapse.sub(W,z,j)),tuple(f),-1))
    out={}
    for M,f,g in ops:
        if k==0:push(out,unmarked(k,f,M),g)
        if k==1:
            t,H=trace(M)
            push(out,unmarked(k,f,M),g)
            push(out,unmarked(k,f,unit(H)),Q(-g*t,3))
        if k==2:
            for i in range(3):
                p=list(range(N))+[-1];p[0],p[i]=i,0
                push(out,unmarked(k,move(f,p),change(M,p)),Q((2 if i==0 else -1)*g,3))
    return {i:-v/(N-3) for i,v in out.items()}
def secondary(qd):
    grammar=list(minors.gm(qd,0,alpha,.4,12))
    zeros=list(four.zeroes(2*qd+1,0))
    rows=set(t for _,_,cols in grammar for c in cols for t in c)
    rows.update(t for c in zeros for t in c)
    transfers=[]
    for h in sorted(rows):
        if h[0]==0:Z1=four.usable(h,0)
        else:Z1=[3] if four.occurs(h[1:])[3]<2 else []
        for z in Z1:transfers.append((h,lift(h,z)))
    print('quartets',len(grammar),len(zeros),len(rows),len(transfers),flush=True)
    return grammar,zeros,transfers
def fit(d,D,qd=4):
    os.environ.setdefault("MINORS","1")
    G,Y,X=secondary(qd)
    def primary():
        for h in Y:yield ('rank',),0,[{}]
        for h,U in X:yield ('transfer',),0,[U]
        if env('ADD') and d:yield from allblocks(d,D)
        else:
            yield from signed(0)
            yield from triples(D)
    P=sdp.wt.info(primary())
    def secondaryrows():
        for h in Y:yield ('rank',),0,[h]
        for h,U in X:yield ('transfer',),0,[{h:1}]
        for i in range(P[0].shape[1]-len(Y)-len(X)):yield ('other',),0,[{}]
        yield from G
    S=sdp.wt.info(secondaryrows())
    solver.solve([P,S],int(env('IT',45)),float(env('TOL',2.e-8)))
if __name__=="__main__":fit(*map(int,sys.argv[1:]))
