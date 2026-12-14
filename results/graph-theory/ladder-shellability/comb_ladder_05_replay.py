"""Independent finite regression for ladder shell orders.
Not a proof by sampling. Requires comb_ladder_05_link.py for the proven strategy.
Each generator B is encoded by bit 2*i+r for row r at column i, i=0..n-1.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from comb_ladder_05_link import autom, badwords, splits

def bits(S):
    while S:
        u=S&-S
        yield u
        S^=u

def grid(n,t):
    V=(1<<(2*n))-1
    N={}
    for i in range(2*n):
        r=i+2 if i<2*n-2 else (i+2-2*n)^t
        l=i-2 if i>=2 else (i-2+2*n)^t
        N[1<<i]=(1<<(i^1))|(1<<r)|(1<<l)
    @lru_cache(None)
    def connected(D):
        W=D&-D
        D^=W
        while W:
            u=W&-W
            Y=D&N[u]
            W=W^u|Y
            D^=Y
        return D==0
    return V,connected

def open_key(B,n):
    found=False
    out=[]
    for i in range(1,n):
        x=(B>>(2*i))&3
        out.append(x if found else (3,0,2,1)[x])
        found=found or x!=0
    return tuple(out)

def root_key(B,n,t):
    order=({1:'.baX',-1:'a.Xb',-2:'b.Xa',-4:'Xb.a'},
           {1:'b.aX',0:'ab.X',-1:'.aXb',-2:'.bXa'})[t]
    state=1
    out=[]
    for i in range(1,n):
        x=(B>>(2*i))&3
        out.append(order.get(state,'.abX').index('.abX'[x]))
        if state==-4:continue
        if state<0:state=-x if x&(-state) else -4
        elif x==0:state=0
        else:state=x if x&state else -x
    return tuple(out)

from collections import Counter
from comb_ladder_01_relative import replay as relative

@lru_cache(None)
def choice(p,t,q,j):
    T,F=autom(p,t)
    for d in [0,1]:
        if badwords(q,T,F,d,j) is None:
            return d,splits(q,T,d)
    raise AssertionError((p,t,q,j))

def within(C,V,q,p,t):
    if len(C)<2:return list(C)
    j=min(3,(C[0]&sum(V)).bit_count())
    if j<=1:return sorted(C)
    d,H=choice(p,t,q,j)
    u=V[d]
    W=V[:d]+V[d+1:]
    return (within([a for a in C if a&u],W,H[1],p,t)
           +within([a for a in C if not a&u],W,H[0],p,t))

def forest_pairs(C,W):
    if len(C)<2:return C
    known={A&W for A in C}
    for u in bits(W):
        if sum((u|v) not in known for v in bits(W^u))<=1:
            return (sorted(A for A in C if A&u)
                  + forest_pairs([A for A in C if not A&u],W^u))
    raise AssertionError(('forest pairs',W,C))

def all_shell(n,t,k,V,conn,stats):
    D={sum(c) for c in combinations(bits(V),k) if not conn(sum(c))}
    # First shell: x present, y absent.
    seq=sorted((B for B in D if B&3==1),key=lambda B:root_key(B,n,t))
    # Relative shell: both present. Relative masks use internal coordinates 0..2n-3.
    if any(B&3==3 for B in D):
        seq.extend((B<<2)|3 for B in relative(n-1,1+t,k-2,stats))
    # Puncture and hard generators.
    neigh=(4,1<<(2*n-2+t),2)
    free=tuple(1<<i for i in [3,*range(4,2*n-2),2*n-1-t])
    by_mask=defaultdict(list); hard=[]
    for B in sorted(D):
        if B&1:continue
        if not any((B^u^1) in D for u in bits(B)):
            hard.append(B)
            continue
        p=sum(1<<i for i,u in enumerate(neigh) if B&u)
        by_mask[p].append(B)
    for p in [7,3,5,1,6,2,4,0]:
        if p==7 and k<=4:
            C=by_mask[7]+by_mask[3]
            seq.extend(forest_pairs(C,V^1^neigh[0]^neigh[1]) if k==4 else sorted(C))
            continue
        if p==3 and k<=4:continue
        C=by_mask[p]
        if p<2:seq.extend(sorted(C,key=lambda B:open_key(B,n)))
        else:seq.extend(within(C,free,autom(p,t)[0][0],p,t))
    seq.extend(hard)
    assert len(seq)==len(D) and set(seq)==D
    return seq

def direct(n,t,k,V,order):
    # Independent all-earlier-generator shell condition.
    N=len(order)
    Bv={u:bytearray((N+7)//8) for u in bits(V)}
    for i,B in enumerate(order):
        for u in bits(B):Bv[u][i>>3]|=1<<(i&7)
    indices={u:int.from_bytes(row,'little') for u,row in Bv.items()}
    prior=set()
    for i,B in enumerate(order):
        bad=(1<<i)-1
        for u in bits(V^B):
            if any((B^v^u) in prior for v in bits(B)):
                bad&=~indices[u]
                if not bad:break
        if bad:
            j=(bad&-bad).bit_length()-1
            raise AssertionError(('unshelled pair',n,t,k,j,i,order[j],B))
        prior.add(B)

def main(M):
    stats=Counter();ng=nc=np=0
    for n in range(5,M+1):
        for t in (0,1):
            V,conn=grid(n,t)
            for k in range(3,2*n-4):
                order=all_shell(n,t,k,V,conn,stats)
                direct(n,t,k,V,order)
                N=len(order)
                ng+=N;nc+=1;np+=N*(N-1)//2
            conn.cache_clear()
        print('through n',n,':',nc,'instances,',ng,'generators,',np,'ordered earlier/later comparisons',flush=True)

if __name__=='__main__':
    import sys
    main(int(sys.argv[1]) if len(sys.argv)>1 else 8)
