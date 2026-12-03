"""Global stratification by the maximum displacement from trace 3/5.

The primary coordinates are five labelled Hermitian effects, including singular
limits. Shape charts and their bounds are used only for sufficient certificates.
"""
from fractions import Fraction as F

EDGES = tuple(map(F, ('0','0.015','0.0175','0.020','0.0275','0.04','0.06','0.09','0.13','0.19','0.27','0.36','0.47','0.6')))
def strata():
    return [(lo,hi) for lo,hi in zip(EDGES, EDGES[1:])]

# Interior rational shapes for a stratified full-phase fallback. Two representatives
# per active stratum, one close to the sorted weight edge and one more balanced.
def shapes(k):
    z=(EDGES[k]+EDGES[k+1])/2
    for profile in ((-F(3,5),-F(2,5),-F(1,5),F(1,5),F(1)),
                    (-F(1),-F(2,5),F(1,5),F(2,5),F(4,5))):
        ls=sorted(F(2,5)+z*h for h in profile)
        if min(ls)<=0 or max(ls)>=1 or 1-max(ls)<=F(13,100):
            continue
        for frac in (F(2,5),F(4,5)):
            a,b,c,d,e=ls
            xl=max(b-a, d-e-c,e-d-c,c-d-e)
            xh=min(a+b,c+d+e)
            x=xl+frac*(xh-xl)
            yl=max(e-d,abs(x-c));yh=min(d+e,x+c)
            y=yl+(1-frac)*(yh-yl)
            if xl<x<xh and yl<y<yh: yield (*ls[:4],x,y)
