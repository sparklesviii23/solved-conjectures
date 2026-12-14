"""Finite stress checks, not part of the proof. Binary indicators: 1 is long."""
from itertools import product
from collections import defaultdict
from itertools import accumulate
def check(n,c,count):
    aux=defaultdict(list)
    others=defaultdict(list)
    for x in product((0,1),repeat=n):
        k=tuple(x[i]+x[~i] for i in range((n+1)//2))
        X=tuple(accumulate(1+c*b for b in x))
        M=X[-1]
        p=[1]*(M+1)
        for i in X[:-1]: p[i]=2
        P=tuple(p)
        def res(t):
            m=abs(t)**M
            a=b=0
            for v,w in zip(P,P[::-1]):
                a=(a*t+v)%m
                b=(b*t+w)%m
            return (a*b)%m
        sig=(res(-2),res(-3))
        bound=('0'*(max(1,c-1)+1) not in ''.join(map(str,x)))
        if bound:
            for word,old in aux[k]:
                if word not in (x,x[::-1]):
                    assert old!=sig
                    count[0]+=1
            others[k].append((x,sig))
        else:
            for word,old in others[k]:
                assert old!=sig
                count[0]+=1
        aux[k].append((x,sig))
def trade(c,count):
    # Any g,w beyond c may be clipped at c+1 for (3).
    for a,b in product(range(1,max(1,c-1)+1),repeat=2):
        for w in range(1,c+2):
            for g in range(c+2):
                for hit in (0,1):
                    windows=0
                    for p in (2,3):
                        z=-p
                        m=p**(c+1)
                        def geom(d):return (z**d-1)//(z-1)
                        U=geom(a)-z**c
                        V=geom(b)-z**c
                        W=geom(w)-(1+hit)*z**c
                        P=geom(c+1)+z*geom(g)
                        if (U*V-W*P)%m:break
                        windows+=1
                    assert windows<2
                    count[1]+=1
if __name__=='__main__':
    count=[0,0]
    for c in range(1,8):
        for n in range(1,12):
            check(n,c,count)
    for c in range(1,19):trade(c,count)
    print(count)
