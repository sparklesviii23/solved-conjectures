"""Finite integer checks used in the proof. Only standard Python is needed."""
from itertools import combinations
from math import comb, gcd

def excess(d, b):
    # Macaulay expansion b=sum_i binom(n_i,i).
    out=0
    for i in range(d,0,-1):
        if b==0:
            return out
        n=i
        while comb(n+1,i)<=b:
            n+=1
        b-=comb(n,i)
        out+=comb(n,i+1)
    assert b==0
    return out

def budget(d,remaining):
    if not remaining:
        return 0
    return max(excess(d,b)+budget(d+1,remaining-b)
               for b in range(1,remaining+1))

def verify(E,r):
    w=E+r+1
    count=0
    max_error=-10**9
    for a in combinations(range(1,w),E):
        if gcd(w,*a)>1:
            continue
        count+=1
        A=(0,)+a+(w,)
        # s in dA is minimal iff neither endpoint can be factored out.
        prev={0}
        corners=[(0,0)]
        X=0
        for d in range(1,r+2):
            layer={s+t for s in prev for t in A}
            minimal=layer-prev-{s+w for s in prev}
            corners.extend((s,d) for s in minimal)
            if d>=2:
                X+=excess(d,len(minimal))
            prev=layer
        delta=len(corners)-w
        lengths=[min(d for s,d in corners if s%w==i) for i in range(w)]
        D=sum(max(0,l-1) for l in lengths)
        U=0
        for i in range(w):
            pairs=sorted((s//w,d-s//w-int(i>0)) for s,d in corners if s%w==i)
            first_p,first_q=pairs[0]
            U+=min(max(0,first_p-1)+max(0,first_q-2),
                   min(p+max(0,q-2) for p,q in pairs))
        assert comb(E+1,2)+2*delta+X+w+D<comb(w+1,2)
        bound=comb(E+1,2)+2*delta+X+w+U
        error=bound-(comb(w,2)+1)
        max_error=max(max_error,error)
        assert error<=0,(A,delta,D,X)
    print(f'E={E} r={r} cases={count} max excess over target={max_error}')

if __name__=='__main__':
    budgets=[budget(2,b) for b in (2,4,6)]
    print('nonlinear budgets for 2,4,6 monomials',budgets)
    assert budgets==[0,1,4]
    for r in range(3,11):
        verify(2,r)
    for E in (3,4,5):
        for r in (3,4):
            verify(E,r)
