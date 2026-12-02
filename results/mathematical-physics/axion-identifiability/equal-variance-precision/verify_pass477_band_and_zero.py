from fractions import Fraction as F
for D in range(1,41):
 eps=F(1,100*3**(2*D))
 Q=15*eps+F(197,50)*eps**2
 x2=F(5,7)*Q/225
 assert x2*3**(2*D)<F(1,64)
for J in range(1,101):
 # Widths relative to the final width make both sums exact.
 cost=sum((J-j)*F(2,3)**(4*(J-j)) for j in range(J))
 assert cost < F(1,2)
 # For a failure factor 1/16 at each remaining stage, the
 # weighted fourth moment is bounded uniformly.
 err=1+sum(F(3,2)**(4*(J-j))*F(1,16)**(J-j) for j in range(J))
 assert err<F(2)
 assert F(1,2)*F(1,3)**2==F(1,18)
print("40 disk bounds and 100 exact adaptive allocation and error sums passed.")

