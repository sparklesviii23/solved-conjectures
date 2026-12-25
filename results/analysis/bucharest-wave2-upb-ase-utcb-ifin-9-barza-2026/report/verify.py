"""Integer bounds for p=4, s=2; no floating-point sign decisions."""
from fractions import Fraction as R
from math import isqrt
N = 100000
Q = 10**40
DEN = 10**6
def opposite(q):
    return 3*DEN//2-q

def test(q,want_upper_bound):
    # For an upper bound on A, propagate a lower bound for the recurrence.
    # For a lower bound on A, propagate an upper bound.
    def rounded_div(a,b,up):
        return (a+b-1)//b if up else a//b
    r=Q
    for j in range(1,N+1):
        # floor(Q/sqrt(j)) using exact integer arithmetic
        w=isqrt(Q*Q//j)+int(want_upper_bound)
        num=w*q*(opposite(q)+(j*DEN if j==N else 0))
        diff=rounded_div(num,DEN**2*j*j,want_upper_bound)
        t=r-diff
        if t<=0:
            return False,j
        if j<N:
            w_next=isqrt(Q*Q//(j+1))+int(not want_upper_bound)
            r=rounded_div(t*w_next,t+w_next,not want_upper_bound)
    return True,N
q_lo,q_hi=601073,601075
ok,n=test(q_lo,True)
assert ok
print("lower recurrence at",q_lo,"/",DEN,"positive through",n)
ok,n=test(q_hi,False)
assert not ok
print("upper recurrence at",q_hi,"/",DEN,"nonpositive at",n)
mu=lambda q:R(DEN**2,q*opposite(q))
# q_hi gives the smaller mu. A conservative factor uses q_lo.
lower_sq=(1-R(opposite(q_lo),N*DEN))*mu(q_hi)
upper_fourth=R(N+1,N)*mu(q_lo)**2
lower=R(136041,100000)
upper=R(136043,100000)
assert lower**2 < lower_sq and upper_fourth < upper**4
assert lower>R(4,3)
print("certified 1.36041 < A(4,2) < 1.36043")
