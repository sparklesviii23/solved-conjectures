"""Full binary determinant obstruction and an exact physical two-label witness."""
from fractions import Fraction as F
from rows import root_upper

def determinant_ceiling(v,s,t,x,Y,Z,d,h):
    """Complementary eigendeterminants d,h and in-plane diagonal fractions Y,Z."""
    K=s-(1-v)*(2*s+t)/3
    if K<=0:
        return K
    rad=x*(Y*(1-Y)-d)*(Z*(1-Z)-h)
    assert Y*(1-Y)>=d and Z*(1-Z)>=h
    u=s*t*(x*Y*Z+(1-Y)*(1-Z)+2*root_upper(rad))
    a,b=s*(1-x)*Y,t*(1-x)*Z
    D,H=s*s*d,t*t*h
    return K**3+K*K*(t-s)+K*(D+H-s*t+u)+D*b-H*a


def verify():
    v=F(143,200)
    x=F(1,4)
    a,b=F(0),F(9,16)
    cap=v*(1-x/2)
    assert max(a,b)<cap and (a+b)**2<4*v*v*(1-x)
    roof=determinant_ceiling(v,F(1),F(1),x,F(0),F(3,4),F(0),F(0))
    assert roof==v*(v*v-F(3,4))<0
    print('Binary determinant excludes exact physical pair, ceiling',roof)
