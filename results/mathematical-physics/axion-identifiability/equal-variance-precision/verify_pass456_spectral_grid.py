from fractions import Fraction as F
from math import ceil, floor
for hq in range(1,8):
    h=F(1,hq)
    for Kq in range(2,26):
        K=Kq*h+F(1,3)*h
        j0,j1=ceil(K/h),floor(2*K/h)
        M=j1-j0+1
        assert M*h>=K/2
        for d in (F(1,4),F(1,2),F(3,4)):
            tau=2*d*h
            assert tau*j0>=2*d*K and tau*j1<=4*d*K
print("168 exact grid counts and 504 frequency-scale checks")
