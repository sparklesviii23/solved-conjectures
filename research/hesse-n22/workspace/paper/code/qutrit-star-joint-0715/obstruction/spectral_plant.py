"""Rational scalar check for an eigenvector-planted qutrit simulator."""
from fractions import Fraction as F


def verify():
    v = F(143, 200)
    alpha = (1-v)/3
    q = F(81649, 100000)
    beta = (1-q)/2
    assert q*q < F(2, 3) and alpha > beta
    ratio = F(41, 5)
    cap = 3/(1-v)-2
    gamma = 1-2*alpha-alpha*ratio
    left, right = F(801, 2500), F(317, 500)
    scores = []
    for k in range(1000):
        lo, hi = F(k, 1000), F(k+1, 1000)
        if cap*right*(hi+(1-lo)/ratio) < 1 or left*(1+(ratio-1)*lo) > 1:
            continue
        assert hi*gamma < F(1, 3)
        defect = gamma*max(2, (1-lo)/(F(1, 3)-hi*gamma))
        assert 0 < defect < 1
        eigen_lower = lo*(1-defect)
        if eigen_lower > F(1, 3):
            continue
        normal = alpha-defect
        if normal > 0:
            normal *= ratio/cap
        low_noise = 3*(alpha-beta)*(F(2, 3)-hi*defect)/cap
        low_cost = 3*q*(F(1, 3)-eigen_lower)*gamma/(ratio*(1-defect))
        high_default = 3*(q+beta-alpha)*hi*defect/ratio
        scores.append(normal + low_noise - low_cost - high_default)
    assert scores and min(scores) > F(38, 10000)
    print("Every trace split of ratio >= 41/5 passes at 143/200:",
          len(scores), "admitted mass cells, surplus > 19/5000 times max trace in the middle.")
    return min(scores)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    verify()
