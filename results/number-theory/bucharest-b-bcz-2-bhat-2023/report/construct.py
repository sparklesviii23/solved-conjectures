"""Exact integer test of the regular-interval induction in research.md.

Python 3, no dependencies. The example uses modest widths and margins. It
asserts all choices succeeded rather than implementing a fallback size bound.
"""
import argparse
from math import gcd


def sides(row):
    """Both edges from direct absolute differences."""
    left, right = [], []
    while row:
        left.append(row[0])
        right.append(row[-1])
        row = [abs(a-b) for a,b in zip(row,row[1:])]
    return left,right


def fill(w):
    # Each entry is the sum of its Pascal coefficients against w.
    row = []
    while w:
        row.append(w[0])
        w = [s+t for s,t in zip(w,w[1:])]
    return row[::-1]


def passlist(w, tail, L):
    """Fold drivers for the appended coordinate, by pass."""
    start = tail
    data = []
    for r in range(L):
        z = w[::-1] if r%2 else w
        next_tail = []
        for x in tail:
            col = [x]
            for a in z:
                col.append(abs(a-col[-1]))
            z = col
            next_tail.append(z[-1])
        assert len(z) == len(w)+len(tail)
        data.append(z)
        tail = next_tail
        assert (tail == start) == (r+1 == L)
    return data


def roots(data):
    """Find both endpoints of the fixed interval in scaled integer units."""
    def f(x):
        for row in data:
            for a in row:
                x = abs(a-x)
        return x
    # Scale factors guarantee even endpoints and a wide margin in the test.
    lo, hi = 0, max(map(max,data))+1
    while lo < hi:
        m = (lo+hi)//2
        if f(m) > m:
            lo = m+1
        else:
            hi = m
    a = lo
    lo, hi = a, max(map(max,data))+1
    while lo < hi:
        m = (lo+hi+1)//2
        if f(m) < m:
            hi = m-1
        else:
            lo = m
    assert f(a) == a and f(lo) == lo
    return a,lo,f


def aligned(data,x,A,B):
    values = []
    for r,row in enumerate(data):
        col = [x]
        for a in row:
            x = abs(x-a)
            col.append(x)
        if r%2:
            col = col[::-1]
        assert all(col[t]>0 and col[t+1]>0 and col[t]+col[t+1]==row[len(row)-1-t if r%2 else t]
                   for t in range(A,B))
        values.append(col)
    return values


def add(w,k,b):
    b = b+[0]*(k+2)
    for _ in range(k+1):
        b = [s+t for s,t in zip(b,b[1:])]
    out = [s+t for s,t in zip(w,b)]
    assert min(out)>0
    return out


def extend(w,tail,L,A,B):
    n,k=len(w),len(tail)
    scale = 4096
    w,tail = [x*scale for x in w],[x*scale for x in tail]
    data = passlist(w,tail,L)
    # Right-edge length n+k, so reversal effects exactly the shifted alignment.
    aligned_drivers=[row[::-1] if r%2 else row for r,row in enumerate(data)]
    P=A+k+3
    Q=B-2
    if (Q-P)%2==0:
        Q-=1
    def drift(p,q):
        return sum(sum(row[p:q:2])-sum(row[p+1:q:2]) for row in aligned_drivers)
    if drift(P,Q)<=0:
        P+=1
        Q+=1
    assert drift(P,Q)>0 and Q-P>=35
    H=8*sum(map(sum,data))
    b=[H if P<t<Q else 0 for t in range(n)]
    base=add(w,k,b)
    driven=passlist(base,tail,L)
    a,d,f=roots(driven)
    aligned(driven,a,P+1,Q-1)
    aligned(driven,d,P+1,Q-1)
    A2,B2=P+1,Q-1
    kind='reflection'
    if a<d:
        # Keep the right-hand subinterval for the next stage.
        A2=P+30
        lo=aligned(driven,a,P+1,Q-1)
        hi=aligned(driven,d,P+1,Q-1)
        choices=[]
        for t in range(P+3+(P+3)%2,P+28,2):
            pos,neg=[],[]
            for r in range(L):
                s=(hi[r][t]-lo[r][t])//(d-a)
                assert abs(s)==1
                (pos if s==1 else neg).append((lo[r][t]-s*a,r))
            pos.sort()
            neg.sort()
            if any(len(q)>1 and q[0][0]==q[1][0] for q in (pos,neg)):
                continue
            h=(neg[0][0]-pos[0][0])//2 if pos and neg else (d+scale if pos else a-scale)
            choices.append((h,t,pos[0] if pos else None,neg[0] if neg else None))
        def attime(t,r):
            return (r,-t if r%2 else t)
        def select(posside):
            for r in range(L):
                hits=[(t,(p if posside else m)[0],r) for h,t,p,m in choices
                      if (h>d if posside else h<a) and (p if posside else m)[1]==r]
                if len(hits)>=2:
                    return sorted(hits,key=lambda z:attime(z[0],z[2]))[:2]
        low,up=select(True),select(False)
        if low:
            kind='upper endpoint'
            walls=[(t,c+d+e) for (t,c,r),e in zip(low,(-16,16))]
        elif up:
            kind='lower endpoint'
            walls=[(t,c-a+e) for (t,c,r),e in zip(up,(-16,16))]
        else:
            kind='three interior'
            opts=sorted(q for q in choices if a<q[0]<d)
            h0,t0,_,m=opts[0]
            h1,t1,p1,_=opts[-2]
            h2,t2,p2,_=opts[-1]
            assert h1-h0>100
            v=(h0+h1)//2
            j=attime(t0,m[1])
            low=[(t,p[0],p[1]) for t,p in [(t1,p1),(t2,p2)]]
            low.sort(key=lambda z:(attime(z[0],z[2])<j,attime(z[0],z[2])))
            walls=[(t0,m[0]-v)]+[(t,c+v+e) for (t,c,r),e in zip(low,(-16,16))]
        for t,sub in walls:
            b[t]-=sub
        base=add(w,k,b)
        driven=passlist(base,tail,L)
        a,d,f=roots(driven)
        assert a==d
    x=a+1
    assert f(x)==a-1 and f(a-1)==x
    aligned(driven+driven,x,A2,B2)
    out=tail+[x]
    g=gcd(*base,*out)
    base,out=[z//g for z in base],[z//g for z in out]
    print('tail',k+1,'period',2*L,kind,'remaining',B2-A2,'bits',max(base).bit_length(),flush=True)
    return base,out,L*2,A2,B2


def test(width,steps):
    assert width%2
    w=[1]+[6]*width+[1]
    tail,L,A,B=[2],2,1,width+1
    for _ in range(steps):
        w,tail,L,A,B=extend(w,tail,L,A,B)
    start=fill(w)+tail
    assert sides(start[:len(w)])[1]==w
    u=start
    for j in range(1,L+1):
        u=sides(u)[0]
        assert (u==start)==(j==L)
    print('PASS direct differences, length',len(start),'U period',L,'level period',L//2)


if __name__=='__main__':
    args=argparse.ArgumentParser()
    args.add_argument('--width',type=int,default=201)
    args.add_argument('--steps',type=int,default=6)
    a=args.parse_args()
    test(a.width,a.steps)
