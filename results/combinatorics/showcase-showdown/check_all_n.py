"""Illustrative numerical replay; the all-n proof is analytic."""
from math import exp


def cdf(z, t):
    return 1 - exp(z) * (1 - max(z, t))


def integral(f, a, b, pieces=256):
    step = (b-a)/pieces
    return (step/3) * sum((1 if j in (0, pieces) else 4 if j%2 else 2) *
                          f(a+j*step) for j in range(pieces+1))


def check(n, x, y):
    H = lambda t: cdf(x, t)
    B = lambda t: cdf(y, t)
    def tail(f, a):
        cuts = sorted({a, max(a, x), y, 1})
        return sum(integral(f, l, r) for l, r in zip(cuts, cuts[1:]))
    for s in range(2, n):
        def payoff(z):
            return exp(z)*tail(lambda t: cdf(z,t)**(s-1)*H(t)**(n-1-s)*B(t), z)

        residual = exp(x)*(tail(lambda t: H(t)**(n-2)*B(t), x)-H(x)**(n-2)*B(x))
        cross = -(s-1)*exp(2*x)*tail(lambda t: (1-t)*H(t)**(n-3)*B(t), x)
        d = 1e-6
        numeric = (payoff(x+d)-payoff(x-d))/(2*d)
        assert abs(numeric - (residual + cross)) < 1e-5
        assert cross < 0 and payoff(x-d) > payoff(x)
        print(f'n={n:2d}, coalition={s:2d}, derivative={numeric:.8f}')


if __name__ == '__main__':
    # Rounded thresholds from Bayón et al. Table 5, not certified inputs.
    for params in [(3,.6687,.7401), (4,.7408,.7936), (10,.8728,.8948)]:
        check(*params)
