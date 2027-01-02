"""Exact finite checks of the local path, potential minimization and final allocations.

All utilities are integers in fixed units, with one coin worth W.
The private price at a crossing is a rational number in the same units.
"""
from fractions import Fraction
from itertools import combinations_with_replacement, product
from random import Random

W = 6


def path(b, k, P):
    n = len(b)
    assert min(b) >= P >= W and list(b) == sorted(b, reverse=True)
    x = [k//n + (i < k%n) for i in range(n)]
    c = [0]*n
    p = P

    def now():
        return (tuple(x), tuple(c), p, min(a*r+W*z for a,r,z in zip(b,x,c)))

    def fill(start, end):
        while True:
            i = min(range(start,n), key=lambda i:x[i]*p+c[i]*W)
            if end is not None and x[i]*p+c[i]*W >= end:
                return
            c[i] += 1
            yield now()

    yield now()
    for s in reversed(range(1,n+1)):
        q = k//s
        while s<n and min(c[s:])*W < q*b[s-1]:
            i = min(range(s,n),key=c.__getitem__)
            p = Fraction(c[i]*W,q)
            c[i] += 1
            yield now()
        p = b[s-1]
        if s == 1:
            yield from fill(0,None)
        while True:
            if min(x[:s-1]) > q:
                yield from fill(s-1,(q+1)*p)
                q += 1
            if x[s-1] == 0:
                break
            i = x.index(q)
            assert i < s-1
            new = ((q-x[s-1]+1)*p+W-1)//W
            prior = c.copy()
            for _ in range(new-c[s-1]-1):
                j = min(range(n),key=lambda j:x[j]*p+W*c[j])
                c[j] += 1
                yield now()
            c = prior
            c[s-1] = new
            x[s-1] -= 1
            x[i] += 1
            yield now()


def check(b, k, P, H):
    prev = None
    for m,(x,c,p,U) in zip(range(H+1),path(b,k,P)):
        assert sum(x) == k and sum(c) == m and min(x+c) >= 0 and p >= P
        L = max((a*p+W*z-(W if z else p) for a,z in zip(x,c) if a+z),default=0)
        assert L <= U and (prev is None or L <= prev)
        prev = U
        for a,r,h in zip(b,x,c):
            assert (a>=p or not r) and (a<=p or W*h<p)
            for y,z in zip(x,c):
                assert a*r+W*h >= a*y+W*z-(W if z else a)
        yield x,c,p,U


def join(groups, H):
    table = {0:(0,[])}
    for seq in groups:
        new = {}
        for used,(cost,choices) in table.items():
            for i,(_,_,_,U) in enumerate(seq[:H-used+1]):
                if used+i not in new or cost<new[used+i][0]:
                    new[used+i] = cost,choices+[i]
                cost += U
        table = new
    return table[H][1]


def main():
    audits = joined = direct = 0
    for n,k in product(range(1,6),range(11)):
        for b in combinations_with_replacement([29,19,13,12,10,7,6],n):
            for state in check(b,k,W,55):
                audits += 1
    rand = Random(378546)
    for trial in range(1600):
        r = rand.choice([2,2,3])
        ns = [rand.randrange(1,4) for _ in range(r)]
        ks = [rand.randrange(9) for _ in range(r)]
        Ps = [rand.randrange(W,2*W+1) if k else W for k in ks]
        bs = [sorted([p+rand.randrange(21) if k else W for _ in range(n)],reverse=True)
              for n,p,k in zip(ns,Ps,ks)]
        rows = [[a if j==t else rand.randrange(1,Ps[t]+1) for t in range(r)]+[W]
                for j in range(r) for a in bs[j]]
        D = max([0]+[p*((k-1)//n) for k,n,p in zip(ks,ns,Ps)])
        d = (D+W-1)//W
        cap = sum(max(0,n*d-k) for n,k in zip(ns,ks))
        seqs = [list(check(b,k,p,cap+6)) for b,k,p in zip(bs,ks,Ps)]
        sharp = sum(max([0]+[m+1 for m,state in enumerate(seq) if state[3]<D])
                    for seq in seqs)
        assert sharp <= cap
        H = rand.choice([sharp,cap,rand.randrange(sharp,cap+7)])
        counts = join(seqs,H)
        packages, prices = [], []
        for j,(seq,m) in enumerate(zip(seqs,counts)):
            x,c,p,U = seq[m]
            prices.append(p)
            packages.extend([[v if j==t else 0 for t in range(r)]+[z] for v,z in zip(x,c)])
        prices.append(W)
        assert [sum(col) for col in zip(*packages)]==ks+[H]
        for a,X in zip(rows,packages):
            def val(B):
                return sum(q*w for q,w in zip(a,B))
            for Y in packages:
                if any(Y):
                    assert val(X) >= val(Y)-min(q for q,w in zip(a,Y) if w)
            if max(ks+[H])<=10:
                for Y in product(*(range(v+1) for v in ks+[H])):
                    if val(Y)>=val(X):
                        gain = sum(p*(y-x) for p,x,y in zip(prices,X,Y))
                        assert gain >= 0 and (gain>0 or val(Y)==val(X))
                        direct += 1
        joined += 1
    print(audits,'local states,',joined,'group combinations,',direct,'weakly preferred bundles')


if __name__ == '__main__':
    main()

