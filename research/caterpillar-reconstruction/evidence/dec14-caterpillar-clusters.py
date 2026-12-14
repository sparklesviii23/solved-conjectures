# Exact independent checks for dec14-caterpillar-clusters.md
# Python 3, no dependencies.
from itertools import combinations_with_replacement as cwr, product
from functools import lru_cache

def motifs(m,pal=False):
    for h in range(m+1):
        for mask in range(1<<max(h-1,0)):
            s={0,h}|{j for j in range(1,h) if mask>>(j-1)&1}
            if pal and {h-x for x in s}!=s:continue
            yield tuple(sorted(s))

@lru_cache(None)
def systems(G):
    mod=6**G
    x=(-2-2**G*pow(2**G,-1,3**G))%mod
    assert (x+2)%(2**G)==0 and (x+3)%(3**G)==0
    vals=[0]+[pow(x,t,mod) for t in range(1,G)]
    # C(0)=1 is required; after cancellation at most one more plus, two minus.
    C={(1+q-r-s)%mod for q in vals for r,s in cwr(vals,2)}
    D=[(1-a)*(1-b)%mod for a,b in cwr(vals,2)]
    return x,mod,C,D

def local(m):
    checks=cases=0
    for A in motifs(m):
        if len(A)<2:continue
        for B in motifs(m,True):
            w=max(A[-1],B[-1])
            G=(6 if (1 in B)<=(1 in A) else 7)*w+8
            x,mod,C,D=systems(G)
            U=sum(pow(x,s,mod) for s in A)
            V=sum(pow(x,s,mod) for s in B)
            f=(1-x)*V*pow((1-x)*U+x,-1,mod)%mod
            assert not any(f*d%mod in C for d in D), (A,B,G)
            checks+=len(D)
            cases+=1
    systems.cache_clear()
    print('local cap,motif pairs and tests:',cases,checks)

def direct(m):
    count=0
    for A in motifs(m):
        if len(A)<2:continue
        for B in motifs(m,True):
            w=max(A[-1],B[-1])
            G=(6 if (1 in B)<=(1 in A) else 7)*w+8
            found={}
            for gaps in product(range(G,G+3),repeat=6):
                if gaps>gaps[::-1]:continue
                M=sum(gaps)+B[-1]
                h={s for s in A}|{M-s for s in A}
                for j in range(1,len(gaps)):
                    h.update(sum(gaps[:j])+s for s in B)
                # b_i=1 plus each marked site strictly inside the spine.
                h-={0,M}
                def energy(p):
                    X=-p
                    c=(X**(M+1)-1)//(X-1)
                    P=c+sum(X**s for s in h)
                    Q=c+sum(X**(M-s) for s in h)
                    return P*Q%(p**M)
                key=M,energy(2),energy(3)
                assert key not in found, (A,B,gaps,found[key])
                found[key]=gaps
                count+=1
    print('direct normalized lists:', count)

if __name__=='__main__':
    local(6)
    direct(4)
