"""Sound row-moment and conditional pair/plant surplus consumer for common input data."""
from fractions import Fraction as F
from math import isqrt

from contract import row_bounds, hesse_profile, LOW, HIGH


def lower_root(value):
    n=10**24
    assert value>=0
    return F(isqrt(value.numerator*n*n//value.denominator),n)


def evaluate(c,x,p,s,v):
    """Per-branch rigorous lower surpluses for positive trace-normalized contact data."""
    assert 0<v<=1 and all(si>0 for si in s)
    I=range(len(c))
    alpha=(1-v)/3
    total=sum(si*ci for si,ci in zip(s,c))
    volume=sum(ci*si*(alpha-k) for ci,si,k in zip(c,s,row_bounds(c,x,p)))
    w=F(81649,100000)
    assert w*w<F(2,3)
    beta=(1-w)/2
    pair=[]
    plant=[]
    for i in I:
        matched=alpha*s[i]
        planted=alpha*s[i]
        for j in I:
            z=x[i][j]
            a,b=s[i]*p[i][j],s[j]*p[j][i]
            disc=lower_root((1-z)*(a+b)**2+z*(a-b)**2)
            matched+=c[j]/2*(alpha*(1-z)*s[j]-(a+b-disc)/2)
            base=(alpha-beta)*(1-z)*s[j]+(beta-(1-beta)*z)*b
            switch=(alpha-beta)*(1-z)*(s[i]-s[j])-w*a+((1-beta)*z-beta)*b
            planted+=c[j]*(base+max(0,switch))
        pair.append(matched+max(s[b]* (alpha-F(1,2)) + s[b]*p[b][i]/2 for b in I))
        plant.append(planted)
    return volume,max(pair),max(plant)


def replay_joint():
    levels=tuple(F(k,1000) for k in (715,725,735,750))
    for v in levels:
        c,x,p=hesse_profile(LOW,HIGH)
        s=[F(1)]*9
        polar,pair,plant=evaluate(c,x,p,s,v)
        assert polar==1-v-F(1463,6000) and polar>0
        if v==F(3,4):
            assert max(pair,plant)<0
        c=[F(1)]*3
        x=[[F(i==j) for j in range(3)] for i in range(3)]
        p=[[F(j==(i+1)%3) for j in range(3)] for i in range(3)]
        polar2,pair2,plant2=evaluate(c,x,p,c,v)
        assert polar2<0 and pair2==1-v
        print('Common-data branch sweep',v,': mixed Hesse polar surplus',polar,
              '; cyclic coordinate fixture optimized-pair surplus',pair2)
