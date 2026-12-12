"""Verify the contact thresholds and deletion examples using rational inequalities."""
from fractions import Fraction as Q
import json
from math import isqrt
if not __debug__:raise RuntimeError('Assertions required')
def ub(x):
    scale=10**10
    z=Q(isqrt((scale*scale*x.numerator)//x.denominator)+1,scale)
    assert z*z>x
    return z
def lb(x):
    z=ub(x)-Q(1,10**10)
    assert z>=0 and z*z<=x
    return z
V=Q(79313,100000)
alpha=(1-V)/3
assert V>Q(1,2) and (3+6*V)*(6*V-3)**2>24
table=[('c.84',Q(1,5),Q(21,25),[('.17','.50'),('.11','.55')]),
       ('c.822',Q(1,6),Q(411,500),[('.10','.50'),('.04','.55')]),
       ('c.81',Q(1,7),Q(81,100),[('.06','.50'),('.02','.53')]),
       ('c.8',Q(1,8),Q(4,5),[('.025','.50')]),
       ('c.796',Q(7,60),Q(199,250),[('.01','.50')]),
       ('t.79313',Q(9,80),V,[])]
for name,h,v,cuts in table:
    with open(name+'.json') as f:x,y,*_=json.load(f)
    assert Q(x)==v and Q(y)==h
    a=(1+2*v)/3
    print(name,'power',a,'upper fraction',alpha/(1-a))
    for U,B in cuts:
        u=Q(U);b=Q(B);s=lb(1-u)
        d=(1-s)/(1+s)
        assert 0<d<lb(a)
        # increasing in d for d < sqrt(a)
        err=b*(ub(1-a)*ub(1-d*d)+ub(a)*d)**2
        assert err<alpha
        print('  deleted weight',u,'top fraction',b,'slack in units of 1e-10',(alpha-err)*10**10//1)
print('PASS')
