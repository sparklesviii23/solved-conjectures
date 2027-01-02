"""Finite integrity checks for separation.md and square_root.md."""
from collections import defaultdict
from fractions import Fraction
from math import gcd


def order2(q):
    t, x = 1, 2 % q
    while x != 1 % q:
        t, x = t+1, 2*x % q
    return t


def periodic(q, a):
    p = order2(q)
    b = a
    weighted = 0
    for i in range(1, p+1):
        bit, b = divmod(2*b, q)
        weighted += (i*bit) << (p-i)
    assert b == a
    fun = Fraction(q*weighted + p*a, q*((1 << p)-1))
    orbit = sum((a << j) % q << (p-j) for j in range(p))
    assert fun == Fraction(orbit, q*((1 << p)-1))
    assert (q*fun).denominator > 1
    return fun


def test_graph():
    c = 0
    approx = 0
    for q in range(3, 110, 2):
        p = order2(q)
        for a in range(1, q):
            if gcd(q, a)>1:
                continue
            fun = periodic(q, a)
            c += 1
            r = (q*fun+Fraction(1, 2))//1
            k = (-r*pow(a, -1, q)) % q
            err = fun - Fraction(r, q)
            for i in range(min(p, 9)):
                b = (a << i) % q
                difference = Fraction((k+i)*b, q)+periodic(q,b) - (1 << i)*err
                assert difference.denominator == 1
                if abs(err)*(1 << (i+8)) < 1:
                    approx += 1
    print("rational graph", c, "words and", approx, "close steps")


def test_energy():
    # Check propagation of an additive relation to the modular orbit, including
    # the three possible signed carries. A finite repeated word need not be
    # close to the graph, so test the decision about d_j conditionally.
    count = 0
    nontriv = 0
    for q in range(3, 302, 2):
        m = min(45, order2(q))
        xs = [pow(2, i, q) for i in range(m+14)]
        pts = [(xs[i], i*xs[i] % q) for i in range(m)]
        table = defaultdict(list)
        for i, (x,y) in enumerate(pts):
            for l, (u,v) in enumerate(pts[:i+1]):
                table[((x+u)%q,(y+v)%q)].append((i,l))
        for group in table.values():
            count += sum(1 if i==l else 2 for i,l in group)**2
            for j,(i,l) in enumerate(group):
                for b,c in group[:j]:
                    nontriv += 1
                    ds = []
                    for h in range(14):
                        d = xs[i+h]+xs[l+h]-xs[b+h]-xs[c+h]
                        assert not d%q and abs(d)<=q
                        ds.append(d//q)
                    assert all(abs(2*t-u)<=2 for t,u in zip(ds,ds[1:]))
                    scale = 1 << 13
                    total = sum(v << (13-h) for h,v in enumerate(ds))
                    if abs((total+scale//2) % scale - scale//2) <= 1:
                        assert len(set(ds[1:11]))==1
    assert nontriv
    print("additive energy", count, "ordered quadruples and", nontriv, "nontrivial comparisons")


def test_periods():
    cnt = 0
    for q in range(3, 126, 2):
        p = order2(q)
        for u in range(q):
            h = order2(q//gcd(q,u))
            assert p <= gcd(q,u)*h
            for v in range(q):
                w = ((pow(2,h,q)-1)*v+h*u) % q
                s = order2(q//gcd(q,w))
                r = h*s
                z = ((pow(2,r,q)-1)*v+r*u) % q
                assert pow(2,r,q)*z % q == z
                assert not (pow(2,r,q)-1)*u % q
                assert z%gcd(w,q) == 0
                t = q//gcd(q,z)
                assert ((pow(2,r*t,q)-1)*v+r*t*u)%q==0
                cnt += 1
    print("period lifts", cnt)


def test_lag_spacing():
    checks = 0
    odd_powers = (9,25,27,49,81,121,125,169,243,289,343,625,729,1331,2187,3125)
    for Q in list(range(3, 186, 2))+list(odd_powers):
        p = order2(Q)
        exps = [pow(2, i, Q)-1 for i in range(204)]
        for R,a in enumerate(exps[1:],1):
            for b,c in enumerate(exps[1:],1):
                if not a*c%Q and not (b*a+R*c)%Q:
                    assert not R*b%p
                    checks += 1
    print("lag divisibilities", checks)


def test_subtraction():
    correct = 0
    for q in range(3, 107, 2):
        for R in range(1, 20):
            z = pow(2,R,q)-1
            for u,v,r,s in [(1,-1,0,0),(-2,3,1,-1),(3,-3,-1,1),(-1,5,2,-1)]:
                prev = None
                Q = q // gcd(q, v*v)
                for h in range(-48,50):
                    x = pow(2,h,q)
                    N,B = u+v*x, r+(v*h+s)*x
                    if z*N%q or (z*B+R*N)%q:
                        continue
                    if prev is not None:
                        b = h-prev
                        assert z*(pow(2,b,Q)-1)%Q==0
                        assert (b*z+R*(pow(2,b,Q)-1))%Q==0
                        assert pow(2, R*b,Q)==1%Q
                        correct += 1
                    prev = h
    assert correct > 1000
    print("pairs of signed lags", correct)


if __name__ == "__main__":
    test_graph()
    test_energy()
    test_periods()
    test_lag_spacing()
    test_subtraction()
