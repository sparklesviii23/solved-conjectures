"""Numerically replay the two payoff identities, not the proof of monotonicity."""
from math import exp


def values(n, x, y):
    a, b = exp(x), exp(y)
    H = lambda t: 1 - a*(1-t)
    P, A, Q = H(x), H(y), 1 - b*(1-y)

    def integral(k, l, r):
        return (H(r)**(k+1) - H(l)**(k+1)) / (a*(k+1))

    k = n-2
    ordinary = (Q*P**k - Q*integral(k,x,y)
                - (b/a)*integral(k+1,y,1) - (1-b/a)*integral(k,y,1))
    privileged = A**(n-1) - y*P**(n-1) - integral(n-1,y,1)
    return ordinary, privileged


def increasing_root(f, left, right):
    assert f(left) <= 0 <= f(right)
    for _ in range(52):
        mid = (left + right) / 2
        if f(mid) > 0:
            right = mid
        else:
            left = mid
    return (left + right) / 2


def thresholds(n):
    def privileged_cutoff(x):
        return increasing_root(lambda y: values(n,x,y)[1], x, 1)
    x = increasing_root(lambda x: values(n,x,privileged_cutoff(x))[0], 1e-5, .99)
    return x, privileged_cutoff(x)


if __name__ == '__main__':
    previous = (0, 0)
    for n in range(2, 31):
        x, y = thresholds(n)
        assert previous[0] < x < y < 1 and previous[1] < y
        assert max(map(abs, values(n,x,y))) < 1e-11
        print(f'{n:2d} {x:.9f} {y:.9f}')
        previous = (x, y)
