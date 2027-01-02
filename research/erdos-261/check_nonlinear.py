"""Finite tests for nonlinear.md. No simulation of the Haar limit."""
from check_langlands import D


def ends(n, s):
    states = {n}
    results = []
    for j in range(n+1,n+s+1):
        candidates = {2*r-j*b for r in states for b in (0,1)}
        results.append(0 in candidates)
        states = {r for r in candidates if 0 < r < j+2}
    return results


def test():
    count = hits = 0
    prev = None
    for m in range(1,18):
        M = 1 << m
        values = {D(q)*pow(q,-1,M)%M for q in range(1,M,2)}
        assert 0 in values
        if m==3:
            assert values=={0,6} and not ends(4,4)[-1]
        if prev is not None:
            assert {a%(M//2) for a in values} <= prev
        prev = values
        if m<=12:
            for n in range(2,101):
                H = n+m
                ok = any(H*q-D(q)==n*M for q in range(1,M,2))
                assert ok==ends(n,m)[-1]
                if ok:
                    assert H%M in values
                hits += ok
                count += 1
    print('PASS 17 nested filters and',count,'exact tests including',hits,'endings')
    # Nonlinear index maps, including a critical point on the odd units.
    for P in [lambda x:x+1, lambda x:x*x+1, lambda x:(x-1)**2]:
        A = {p for p in range(1,M,2) if P(p)%M in values}
        print(len(A),'of',M//2,'odd classes pass at level 17')


if __name__ == '__main__':
    test()
