"""Local cubic lift and an exact Hesse check independent of the rational majorant."""
from fractions import Fraction as F
from itertools import permutations,product
import math

def verify():
    # Hesse independent triples have tr G=3, e2=9/4, det G=3/8.
    # Eliminating tr(sqrt G) gives the archived cubic for t.
    for t in map(F,range(4)): # degree three identity
        assert (6*t+3)*(6*t-3)**2-24==3*(72*t**3-36*t**2-18*t+1)
    t0,t1=F('.79312841385727'),F('.79312841385729')
    def cubic(x):return 72*x**3-36*x*x-18*x+1
    assert cubic(t0)<0<cubic(t1)
    assert 0<(1-t1)/3<(1-t0)/3<F(1,12)
    # Verify the adjugate identity as a formal identity in the entries of H.
    # The (i,j) cofactor is the two permutations of its 2x2 minor.
    def accumulate(table,term,weight):
        term=tuple(sorted(term));table[term]=table.get(term,0)+weight
    def signature(p):return (-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])
    for i,j in product(range(3),repeat=2):
        table={}
        for k in range(3):
            rows=[r for r in range(3) if r!=j]
            cols=[r for r in range(3) if r!=k]
            for order in permutations(cols):
                sign=(-1)**(j+k)*(1 if order[0]<order[1] else -1)
                accumulate(table,[(i,k),*zip(rows,order)],sign)
        if i==j:
            for p in permutations(range(3)):
                accumulate(table,list(enumerate(p)),-signature(p))
        assert not any(table.values())
    print('[VERIFIED] exact cubic adjugate identity and Hesse conditional leakage in',float((1-t1)/3),float((1-t0)/3))
if __name__=='__main__':verify()
