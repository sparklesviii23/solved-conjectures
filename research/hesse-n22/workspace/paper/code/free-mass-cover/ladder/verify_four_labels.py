"""All qutrit POVMs with four reports, via three-outcome and four-ray branches."""
from math import isqrt
from fractions import Fraction as F
from functools import lru_cache

UNIT = 10**7
VIS = F(7583,10000)
BETA = (F(41,50),)*2 + (F(351,400),)*3
ETA = tuple((b-VIS)/(3*b) for b in BETA)


def lower_root(a):
    return F(isqrt(a.numerator*UNIT**2//a.denominator),UNIT)


def light_bound(beta):
    r=lower_root((beta-VIS)/(3*beta))
    c=4*r/(1+r)**2
    return c.numerator*UNIT//c.denominator


@lru_cache(maxsize=None)
def g(lo):
    root=isqrt(lo*UNIT)
    return F(UNIT+root, UNIT-root)


@lru_cache(maxsize=None)
def slope(lo):
    root = isqrt(lo*UNIT)
    return g(lo) + F(root*UNIT,(UNIT-root)**2)


def covered(lo,hi):
    coeff=[ETA[i]*g(lo[i]) for i in range(5)]
    for i in range(5):
        # Orthogonality of the first two kernels makes their mutual contribution zero.
        elig=[j for j in range(5) if j!=i and (i>=2 or j>=2)]
        resid=lo[i]
        bottom=sum(coeff[j]*lo[j] for j in range(5) if j!=i)
        delta=max(0,2*UNIT-hi[i]-sum(lo)+lo[i])
        bottom+=delta*min(ETA[j]*slope(lo[j]) for j in range(5) if j!=i)
        for j in sorted(elig,key=coeff.__getitem__):
            cap=min(F(hi[i]*hi[j],UNIT-hi[i]),UNIT-lo[j])
            z=min(resid,cap)
            bottom+=coeff[j]*z
            resid-=z
            if not resid:break
        if resid:continue  # impossible Leverage/Parseval sums on this box
        if bottom<=F(UNIT*hi[i],UNIT+hi[i]):
            return False
    return True


def main():
    # If (smaller split c, larger split c, any singleton c) pass their respective
    # light tests, a single omission works. Otherwise those are lower bounds on c.
    floor=[light_bound(BETA[0]),light_bound(F(1))]+[light_bound(BETA[2])]*3
    hi=tuple(UNIT-v for v in floor)
    stack=[((0,)*5, hi)]
    leaves=0
    while stack:
        lo,hi=stack.pop()
        if sum(lo)>2*UNIT or sum(hi)<2*UNIT:continue
        lo=tuple(max(l,2*UNIT-(sum(hi)-h)) for l,h in zip(lo,hi))
        hi=tuple(min(h,2*UNIT-(sum(lo)-l)) for l,h in zip(lo,hi))
        if covered(lo,hi):
            leaves+=1
            continue
        widths=[h-l for l,h in zip(lo,hi)]
        j=max(range(5),key=widths.__getitem__)
        assert widths[j]>1
        split=(lo[j]+hi[j])//2
        h=list(hi);h[j]=split
        l=list(lo);l[j]=split
        stack.extend([(lo,tuple(h)),(tuple(l),hi)])
    print('Exact qutrit four-report theorem at',VIS,'with',leaves,'certified weight boxes.')


if __name__=='__main__':
    main()
