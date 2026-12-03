"""Exact scalar checks for quaternionic ququart POVMs. Standard library only."""
from fractions import Fraction as F
from itertools import product


def check():
    target=F(98,125)
    a=2*target**2-1
    b=1+a
    assert F(1,5)<a<F(1,4)
    pmax=a/b
    p4=(1-3*pmax)/3
    R=a/p4-b
    L=b-R
    assert 0<R<F(333,1000) and L>F(946,1000)**2
    assert 3*b>F(192,100)**2 and F(867,1000)**2>F(3,4)
    sqrt_3b=F(192,100)
    sqrt_L=F(946,1000)
    lower=(sqrt_3b/2-3*R/(8*sqrt_3b)
           -F(867,1000)*R**2/(8*L*sqrt_L)-R/(4*sqrt_L))
    assert lower>F(792,1000)>target>F('0.78233002283306')
    # Pair/triangle identities for regular tetrahedral overlaps.
    assert (1+3*F(-1,3))/4==0
    assert (1+F(-1,3))/2==F(1,3)
    # Check every multiplicity pattern of four slots on the six simplex labels.
    for r in product(range(5),repeat=6):
        if sum(r)!=4:continue
        mean_sq=F(6*sum(i*i for i in r)-16,80)
        assert mean_sq>=F(1,10)
        assert (mean_sq==F(1,10))==(max(r)==1)
    # Robust transfer from the J-fixed simulator via a positive symmetrization.
    v=F(782331,10**6)
    ratio=v/target
    eta,beta=F(5,10**5),F(15,10**6)
    assert eta*beta==F(3,4*10**9) and beta<1-ratio
    assert (1+beta)**2*(1-beta)>1
    assert ratio*(8*target-1)*(eta+3*beta)+7*beta/(4-beta)<(1-ratio)/4
    print('Quantum measurements within quaternionic defect 3/(4*10^9) pass at',v)
    print('Quaternionic ququart floor 98/125; tetrahedral alignment >792/1000.')
    print('Regular six-outcome spin simplex: exact projective visibility squared = 9/10.')


if __name__=='__main__':
    check()
