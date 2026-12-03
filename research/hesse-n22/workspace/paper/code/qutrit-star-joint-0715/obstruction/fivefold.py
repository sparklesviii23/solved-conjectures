"""Exact quadratic certificate for every fivefold split of the cost traces."""
from fractions import Fraction as F


def verify():
    alpha = F(19, 200)
    q = F(81649, 100000)
    beta = (1-q)/2
    ratio = F(5)
    gamma = 1-2*alpha-ratio*alpha
    max_mass = (1/F(8, 25)-1)/(ratio-1)
    assert 0 < q*q < F(2, 3) and alpha > beta and gamma > 0
    assert alpha*ratio-q*gamma > 0
    # z=x. Complete the square in x for x(1-x)-gamma[x^2+(1-x)^2/2].
    top = -gamma/2+(1+gamma)**2/(4*(1+3*gamma/2))
    # z differs from x. The quadratic is -gamma+2*gamma*x+(1+2*gamma)*z
    # minus (a*x^2+2*b*x*z+c*z^2).
    a, b, c = 2*gamma, gamma-F(1, 2), 2*(1+gamma)
    det = a*c-b*b
    assert a > 0 and det > 0
    u, v = 2*gamma, 1+2*gamma
    other = -gamma+(c*u*u-2*b*u*v+a*v*v)/(4*det)
    bound = alpha*ratio+2*(alpha-beta)-q*gamma-3*q*max_mass*max(0, top, other)
    assert bound > F(9, 1000)
    print("Every fivefold trace split passes at 143/200 for all weights.",
          "Exact middle surplus / minimum trace >=", bound)
    return bound


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    verify()
