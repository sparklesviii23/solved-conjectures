"""Constructive version of activation.md for rational values and v_i(h)>0.
Rows are [upper values ..., h, g], with at most n upper values per row.
Input is an iterable of n such rows and the supply m of h. The output rows
are triples (upper column index or None, copies of h, indicator for g).
All arithmetic uses integers or fractions.
"""
from fractions import Fraction as F
from collections import Counter
from itertools import combinations_with_replacement, product
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions")


def hungarian(H):
    n=len(H)
    # Minimum cost matching for cost -H.  Slot 0 is the extra root.
    a,b,p,prev=([0]*(n+1) for _ in range(4))
    for i in range(1,n+1):
        p[0]=i
        j=0
        used=set()
        slack={}
        while p[j]:
            used.add(j)
            r=p[j]
            for k in range(1,n+1):
                if k in used:
                    continue
                x=-H[r-1][k-1]-a[r]-b[k]
                if k not in slack or x<slack[k]:
                    slack[k]=x
                    prev[k]=j
            delta,k=min((w,t) for t,w in slack.items() if t not in used)
            for s in used:
                a[p[s]]+=delta
                b[s]-=delta
            for s in slack:
                if s not in used:
                    slack[s]-=delta
            j=k
        while j:
            k=prev[j]
            p[j]=p[k]
            j=k
    return [p.index(i,1)-1 for i in range(1,n+1)]


def solve(rows,m,stats=None):
    rows=[tuple(F(x) for x in row) for row in rows]
    n=len(rows)
    assert n>0 and isinstance(m,int) and m>=0
    N=range(n)
    upper=len(rows[0])-2
    assert 0<=upper<=n
    for v in rows:
        assert len(v)==upper+2 and v[-2]>0 and v[-1]>=0
        assert all(x>=max(v[-2:]) for x in v[:-2])
    A=[[x/v[-2] for x in v[:-2]]+[F(0)]*(n-upper) for v in rows]
    r=[v[-1]/v[-2] for v in rows]
    slots=hungarian(A)
    H=[[v[j] for j in slots] for v in A]
    L=[[v[j]-v[i] for j in N] for i,v in enumerate(H)]
    D=[v[:] for v in L]
    for k,i,j in product(N,repeat=3):
        D[i][j]=max(D[i][j],D[i][k]+D[k][j])
    assert all(D[i][i]==0 for i in N)
    def fill(p,skip=-1):
        y=[0]*n
        costs=list(p)
        for _ in range(m):
            k=min(N,key=lambda j:(costs[j],j==skip))
            y[k]+=1
            costs[k]+=1
        return min(costs),y
    def level(j,l,rhs,target):
        assert l[j]==rhs[j]==0
        assert fill(l)[0]<=target<=fill(rhs)[0]
        candidates={F(0),F(1)}
        for x,y in zip(l,rhs):
            if x!=y:
                for k in range(m+1):
                    s=(target-k-x)/(y-x)
                    if 0<s<1:
                        candidates.add(s)
        for s in sorted(candidates):
            z=[x+(y-x)*s for x,y in zip(l,rhs)]
            t,y=fill(z,j)
            if t==target:
                assert y[j]==target
                return y
        raise AssertionError("Missing price crossing")
    def finish(j,y,how,owners=None):
        if owners is None:
            owners=list(N)
        assert sorted(owners)==list(N) and min(y)>=0 and sum(y)==m
        # owners[k] receives slot k. Check every possible one-good deletion.
        for i in N:
            v=[H[i][k]+y[k]+(k==j)*r[i] for k in N]
            own=v[owners.index(i)]
            for k in N:
                if y[k]: assert own>=v[k]-1
                if k==j: assert own>=v[k]-r[i]
                if slots[k]<upper: assert own>=v[k]-H[i][k]
        if stats is not None:
            stats[how]+=1
        out=[None]*n
        for k,i in enumerate(owners):
            out[i]=(slots[k] if slots[k]<upper else None,y[k],int(k==j))
        return out
    active=[]
    for j in N:
        p=D[j]
        t=fill(p)[0]
        z=[-D[i][j] for i in N]
        if t<=0<=fill(z)[0]:
            return finish(j,level(j,p,z,0),'crossing')
        if t>0:
            active.append(j)
    for j in active:
        p=D[j]
        t,y=fill(p)
        d=-(-t//1)
        beta,i=max((L[k][j]+r[k]+p[k],k) for k in N)
        if beta<t-d+1:
            continue
        back={j:None}
        todo=[j]
        for k in todo:
            for a in N:
                if a not in back and p[a]==p[k]+L[k][a]:
                    back[a]=k
                    todo.append(a)
        assert i in back
        owners=list(N)
        owners[j]=i
        while i!=j:
            owners[i]=back[i]
            i=back[i]
        if beta>=1:
            q=list(p)
            q[j]+=beta
            return finish(j,fill(q)[1],'path',owners)
        assert y[j]==d
        k=next(i for i in N if p[i]+y[i]==t)
        assert j!=k
        y[k]+=1
        y[j]-=1
        return finish(j,y,'fraction',owners)
    p=D[0]
    t,y=fill(p)
    j=next(i for i in N if p[i]+y[i]==t)
    d=-(-fill(D[j])[0]//1)
    return finish(j,level(j,D[j],[x-p[j] for x in p],d),'small')


if __name__=='__main__':
    stats=Counter()
    for n in range(1,4):
        for H in range(n+1):
            # Two ordinary ratios and extreme upper rankings, including ties.
            options=[list(t)+[2,g] for t in product([3,5],repeat=H) for g in [1,3]]
            for rows in combinations_with_replacement(options,n):
                for m in range(2*n+2):
                    solve(rows,m,stats)
    rng=Random(72)
    for k in range(2600):
        n=rng.randrange(2,10)
        width=rng.randrange(n+1)
        rows=[]
        for i in range(n):
            h,g=rng.randrange(1,13),rng.randrange(23)
            rows.append([max(h,g)+rng.randrange(40) for _ in range(width)]+[h,g])
        solve(rows,rng.randrange(5*n+1),stats)
    assert set(stats)=={'crossing','path','fraction','small'}
    print('Upper assignment and deletions passed',sum(stats.values()),'profiles',dict(stats))
