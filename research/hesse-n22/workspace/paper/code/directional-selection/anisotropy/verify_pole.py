"""Exact scalar comparisons and symbolic certificates for the pure-pole theorem."""
from fractions import Fraction as F
from itertools import product


def verify():
    # In nonnegative variables P=√p,Q=√q,R=√r this fourth-degree
    # identity is the key step bounding the positive dual trace.
    for P,Q,R in product(range(5), repeat=3):
        assert (P*Q+P*R-Q*R)**2-(P**2*Q**2+P**2*R**2+Q**2*R**2)==2*P*Q*R*(P-Q-R)
    # The one-variable degree-three identity implies its sum over
    # every normalized vector with 8 coordinates.
    for p in range(4):
        assert (p-F(1,8))**2*(6-16*p)==10*p*p-16*p**3-F(7,4)*p+F(3,32)
    assert -F(7,4)+8*F(3,32)==-1
    u2=F(16,21)
    assert 1-F(1,2)/u2==F(11,32)<F(3,8)
    assert F(4,9)*F(12,7)==u2
    assert F(8,9)>u2
    # The bound for eps<=.029 follows from trigonometric cubic isolation.
    candidate=F(793129,1000000)
    assert 9*(1+2*candidate)**3-36*(1+2*candidate)**2+36*(1+2*candidate)-8>0
    assert (candidate+F(29,1000))**2<u2*(1-2*F(29,1000))**2
    print("Pure qutrit cost pole ≥4/sqrt(21); mixed costs with lower spectral fraction ≤29/1000 pass Hesse.")


def ququart():
    v=F(83,100)
    cap=F(9,50)
    # Lower bounds for cap^(2/3), sqrt[(1-v)*cap/27], and 4sqrt[(1-v)/(3 cap)].
    l,r=F(318,1000),F(336,10000)
    assert l**3<cap**2 and r*r<(1-v)*cap/27 and l/3+2*r>v*v/4
    slope=F(224,100)
    assert slope**2<16*(1-v)/(3*cap)
    assert 1-F(2,5)/v**2<F(13,30)
    def check(a,b,c,e):
        for j in range(32):
            left=a+(b-a)*j/32
            right=a+(b-a)*(j+1)/32
            function=lambda x: c*(1-x)/3+e*x*(2*x-1)**2-v**2/4
            derivative=lambda x:-c/3+e*(2*x-1)*(6*x-1)
            assert min(function(left),function(left)+(right-left)*derivative(left)/3,
                       function(right)-(right-left)*derivative(right)/3,function(right))>0
    check(F(3,5),F(1),F(1),slope)
    check(F(1,2),F(3,5),F(15,14),slope*225/182)
    assert F(15,84)>v*v/4
    assert v-(2+2*v)*F(13,1000)>F(782331,10**6)
    print("Pure ququart cost pole ≥83/100; second spectral fraction ≤13/1000 passes flagged Hesse.")


def mixed_subframe():
    """Exact rational checks for the heterogeneous qutrit sufficient condition."""
    hesse_upper = F(793129, 10**6)
    cases = [(F(69, 100), F(5, 10000)), (F(3, 4), F(7, 1000)),
             (F(4, 5), F(12, 1000)), (F(9, 10), F(2, 100)),
             (F(1), F(29, 1000))]
    for k, epsilon in cases:
        r = 2 / (2 + k)
        purity = r**2 + (1-r)**2 / 2
        z = (4-k) / (4+2*k)
        assert purity == (4 + k**2/2) / (2+k)**2 == (1+2*z**2)/3
        u_squared = F(16, 21)*k*(8+k)/(2+k)**2
        assert u_squared == F(32, 21)*(1-purity)
        assert (hesse_upper+epsilon)**2 < u_squared*(1-2*epsilon)**2
    print("Five heterogeneous qutrit subframe gates pass the Hesse target.")


if __name__ == "__main__":
    verify()
    ququart()
    mixed_subframe()
