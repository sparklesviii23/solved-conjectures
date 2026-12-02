from fractions import Fraction as F
from math import comb, factorial
from itertools import product

checks=0
# Independently expand the signed two-channel factorial powers; verify variance.
for u,v in product(range(1,7),repeat=2):
    ap,am=F(u,4),F(v,5)
    for j in range(1,9):
        def joint(k,l,lam):
            return sum(comb(k,r)*comb(l,r)*factorial(r)*lam**(k+l-r)
                       for r in range(min(k,l)+1))
        s=sum((-1)**(k+l)*comb(j,k)*comb(j,l)*
              joint(j-k,j-l,ap)*joint(k,l,am)
              for k,l in product(range(j+1),repeat=2))
        predicted=sum(comb(j,r)**2*factorial(r)*
                      (ap+am)**r*(ap-am)**(2*(j-r))
                      for r in range(j+1))
        assert s==predicted
        checks+=1
# Exact geometric bound on the collision terms under a linear exposure guard.
for r in (F(1,2),F(2,3),F(3,4),F(7,8),F(15,16)):
    for p in (1,2,3,6,9,13,24,40,64,100):
        for j in range(1,p+1):
            m=(4*p/(r*r*(1-r)))
            t=F(j*j,m*r*r)
            # t<=j*(1-r)/4 and binomial expansion dominate exp(t) by r**(-j).
            assert t<=j*(1-r)/4
            var=sum(F(comb(j,a)**2*factorial(a),m**a)*r**(2*(j-a))
                    for a in range(1,j+1))
            assert var<=j*j*r**j/(m*r*r)
            checks+=1
# Sine-power Fourier coefficients after discarding common unit phase.
for l in range(100):
    assert sum(F(comb(l,k),2**l) for k in range(l+1))==1
    checks+=1
print(f'Pass496: {checks} exact overlap, variance-bound, and Fourier-weight checks.')
