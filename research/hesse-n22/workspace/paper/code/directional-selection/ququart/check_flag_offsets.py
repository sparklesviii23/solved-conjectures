"""Exact rectangular bounds for adaptive flag tilts at the flagged Hesse threshold."""
from fractions import Fraction as Q
from math import isqrt


U = Q('.91474')
EXTRA = Q('.00014')
TILTS = list(map(Q, ['.35','.55','.7','.75','.8','.825','.85','.875','.89',
                     '.9','.9075','.91474','.9225','.93','.94','.95','.975','1']))


def sqrt_upper(x):
    scale=10**10
    return Q(1+isqrt(x.numerator*scale**2//x.denominator),scale)


def choose_slope(g):
    if g<=Q('.445'):
        return Q('.218')
    x=g-Q('.4837')
    return Q('.35593')+Q('4.7')*x+44*x*x


def verify_strip(gl,gr,tilts):
    g=(gl+gr)/2
    a=choose_slope(g)
    assert a>=Q('.218')
    caps=[]
    for z in tilts:
        # u_H <= U and 3-g>0 in the certified strip. The g endpoint
        # maximizing (3-g)U²+g z² depends only on the sign of z²-U².
        worst=gr if z>=U else gl
        k=sqrt_upper(3*((3-worst)*U*U+worst*z*z))
        caps.append((k,z))
    stack=[(Q(0),Q(1),0)]
    count=0
    while stack:
        l,r,depth=stack.pop()
        # Every listed tilt gives an upper bound under the failure hypothesis.
        lin=min(k-l*z for k,z in caps)
        assert lin>0
        p=min((3-l*l)/2,(lin*lin-3+r*r)/2)
        if p<0 or p*p<l*l*(3-2*r*r):
            count+=1
            continue
        D=r*r*p*p
        E=p*p+r*r*(3-l*l)-Q(9,4)
        if D+a*E < Q(3,8)+EXTRA:
            count+=1
            continue
        if depth>=22:
            return None
        m=(l+r)/2
        stack.extend([(l,m,depth+1),(m,r,depth+1)])
    return count


def verify():
    # The two unbounded tails can use fixed admissible one-sided tilts.
    # The score difference is affine in g with the required monotone slopes.
    lo,hi=Q('.4'),Q('.6')
    first=verify_strip(lo,lo,[Q(1)])
    last=verify_strip(hi,hi,[z for z in TILTS if z<=Q('.90')])
    assert first is not None and last is not None
    # Split the finite g range adaptively. A failed coarse enclosure
    # triggers refinement and is never accepted as a proof.
    stack=[(lo,hi,0)]
    cells=0
    count=first+last
    while stack:
        l,r,depth=stack.pop()
        result=verify_strip(l,r,TILTS)
        if result is not None:
            cells+=1
            count+=result
            continue
        assert depth<20,(l,r)
        m=(l+r)/2
        stack.extend([(l,m,depth+1),(m,r,depth+1)])
    gamma=Q(1,2)-Q('3.065')*Q('.095')
    assert Q('.095')**2>Q('.009')
    assert (Q('.218')+gamma)*Q(1,12500)>Q(2,9)*EXTRA
    print("All common offsets at exact Hesse threshold:",cells,"finite strips,",count,"boxes")


if __name__=='__main__':
    verify()
