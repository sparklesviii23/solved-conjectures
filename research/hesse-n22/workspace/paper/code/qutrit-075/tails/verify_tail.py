"""Visibility-specific low-trace test, using the trace-dependent collision moment."""
from fractions import Fraction as F
from math import isqrt
from pairs import root_check,int_coeff

CASES=[('71/100','3306/10000','13211/100000','16626/1000000'),
       ('89/125','3226/10000','13234/100000','16732/1000000'),
       ('143/200','3108/10000','13268/100000','1690/100000'),
       ('18/25','2916/10000','13328/100000','17140/1000000'),
       ('29/40','2728/10000','13389/100000','17374/1000000'),
       ('147/200','2368/10000','13519/100000','1778/100000'),
       ('3/4','1873/10000','13738/100000','18198/1000000')]

def check(row):
    v,m,B,C=map(F,row)
    assert min(B,C)>0
    assert root_check(int_coeff((B,0,C-B-F(1,2),F(1,2))),F(0),v)
    assert root_check(int_coeff((B,v*(C-F(1,2)),v/2-B,0)),v,F(1))
    R=3/(1-v)-2
    scale=10**9
    k=isqrt(int(R*scale**2))
    low,high=F(k,scale),F(k+1,scale)
    assert low**2<=R<=high**2 and m*high<1
    S=(1+m*low)**2/(9*m*(1+high)**2)
    margin=(2*(1-v)-v*m)/3-B-C+3*B*S
    assert margin>0,(v,margin)
    print('Unrestricted low-trace certificate',v,'through',m,'surplus >=',margin,flush=True)
    return v,F(0),m

if __name__=='__main__':
    import sys
    for row in CASES:check(row)
