# Finite replay for dec14-caterpillar-short.md, Python 3, assertions on.
from itertools import combinations,product
from collections import defaultdict,Counter

def labels(w):
    a=tuple(i+1 for i,x in enumerate(w) if x)
    b=tuple(len(w)+1-j for j in a[::-1])
    return a,b
def convolution(w):
    a,b=labels(w)
    return tuple(sum(((-3)**a[i]+2)*((-3)**b[j]+2)
        for i in range(k+1) for j in [k-i]) for k in range(len(a)))
def sub(a,b):
    v=Counter(a)
    v.subtract(b)
    return {i:n for i,n in v.items() if n}
def coeffs(w,k):
    a,b=labels(w)
    d=Counter()
    for i,x in enumerate(a):
        j=k-i
        if 0<=j<len(a):d[x+b[j]]+=1
        if i<=k:
            d[x]-=1;d[x+1]-=1
            d[b[i]]-=1;d[b[i]+1]-=1
    return d
def evalpoly(d,x=-3):return sum(c*x**i for i,c in d.items())
def pp(w,c):
    b=[1]
    for v in w:
        if v:b += [1]*c
        b.append(2)
    b[-1]=1
    return evalpoly(dict(enumerate(b)))*evalpoly(dict(enumerate(b[::-1])))
def test(w,v):
    assert convolution(w)!=convolution(v)
    a,b=labels(w);e,f=labels(v)
    r=len(a);s=len(w)-r
    lo=[];hi=[];D=[];l=None
    for k in range(2*r-1):
        vals=[X[i]+Y[k-i]-k-2 for X,Y in ((a,b),(e,f))
              for i in range(r) if 0<=k-i<r]
        hi.append(max(vals))
        lo.append(min(vals+([x[k+1]-k-2 for x in (a,b,e,f)] if k+1<r else [])))
        d=sub(coeffs(w,k),coeffs(v,k))
        D.append(evalpoly(d))
        if d:
            assert min(d)>=k+2+lo[-1]
            if k<r:assert max(d)<=k+2+hi[-1]<=k+2+s
            if l==None:
                l=k
                assert D[k] and D[k]%4==0 and sum(map(abs,d.values()))<=10
    assert lo==sorted(lo) and l<r-1 and D[r-1]==0
    lower=max([1]+[hi[k]-lo[k+1] for k in range(r-1)])
    assert 1<=lower<=s
    for c in set([1,lower,s]):
        x=-3
        M=r*(1+c)+s
        t=x**c
        C=(pp(w,c)-pp(v,c))*(1-x)**2%3**M
        assert C==(1-t)**2*evalpoly(dict(enumerate(D)),t)%3**M
        if c>=lower:assert C
    return lower==1

def main():
    cases,local=0,0
    for n in range(3,13):
        group=defaultdict(list)
        for w in product((0,1),repeat=n):
            if w>w[::-1]:continue
            a,b=labels(w)
            group[tuple(sorted(a+b))].append(w)
        for X in group.values():
            for w,v in combinations(X,2):
                cases+=1
                local+=test(w,v)
    for u,w,a,d in product(range(1,25),repeat=4):
        x=-3
        assert (x**u+2)*(1-x**w)!=-(1-x**a)*(1-x**d)
    print("candidate pairs, refined c=1, arithmetic checks",cases,local,24**4)
if __name__=='__main__':main()
