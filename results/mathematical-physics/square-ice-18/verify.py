"""Recompute both transfer evaluations, compare sectors, test smaller exact cases."""
import hashlib
from math import comb
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
EXPECTED = 15418601384202410131740365748140282161901199044675804122886520
# https://oeis.org/A054759/b054759.txt, 412 bytes downloaded 2026-12-31.
PRIOR = '01d22ea8c5877010cc0f84e509bdaeab641d355429830ac040fd56b87dfc3820'


def replay(folder, name, args, expected):
    target = Path(folder) / name
    subprocess.run([os.environ.get('CXX', 'c++'), '-O3', '-std=c++17',
                    '-Wall', '-Wextra', '-Werror', str(ROOT/(name+'.cpp')),
                    '-o', str(target)], check=True)
    data = subprocess.check_output([str(target), *args])
    assert data == (ROOT/expected).read_bytes(), expected
    return [s.split() for s in data.decode('ascii').splitlines()]


def brute_force(n):
    """Enumerate all orientations on n*n cells directly."""
    N = n*n
    left = [r*n+(c-1)%n for r in range(n) for c in range(n)]
    below = [((r-1)%n)*n+c for r in range(n) for c in range(n)]
    count = 0
    for word in range(1 << (2*N)):
        ok = True
        for i in range(N):
            # East and north directions are 1. Count all four incoming edges.
            degree = ((word >> left[i]) & 1) + ((word >> (N + below[i])) & 1)
            degree += ((~word >> i) & 1) + ((~word >> (N+i)) & 1)
            if degree != 2:
                ok = False
                break
        count += ok
    return count


def main():
    if not __debug__:
        raise RuntimeError('Python assertions must be enabled')
    with TemporaryDirectory() as work:
        rows = replay(work, 'ice', ['1', '18'], 'exact.txt')
        blocks = replay(work, 'blocks', [], 'second.txt')
    counts = {}
    sectors = {}
    for kind, *items in rows:
        if kind == 'count':
            n, value = map(int,items)
            assert n not in counts
            counts[n] = value
        else:
            assert kind == 'sector'
            n,k,norbits,nstates,value = map(int,items)
            assert 0 < norbits <= nstates and 0 <= 2*k <= n
            assert nstates == comb(n,k)*(1 if 2*k == n else 2)
            assert (n,k) not in sectors
            sectors[n,k] = (norbits,nstates,value)
    assert sorted(counts) == list(range(1,19))
    for n in counts:
        assert sum(sectors[n,k][2] for k in range(n//2+1)) == counts[n]
        if n <= 3:
            assert brute_force(n) == counts[n]
    print('Direct edge enumeration agrees at orders 1, 2 and 3.')
    terms = ''.join(f'{n} {counts[n]}\n' for n in range(1,18))
    assert hashlib.sha256(terms.encode('ascii')).hexdigest() == PRIOR
    print('Orders 1 through 17 reproduce the 412-byte OEIS table.')
    assert blocks[0] == ['max_degree','5778']
    assert blocks[-1] == ['total',str(EXPECTED)]
    assert 4*(2**18)**2 * 2**64 == 2**102 < 2**128
    assert 13530**9 < 2**128
    assert max(5778,6765)*5778**9 < 10**38 < 2**128
    assert (2**18)*5778**18 < 10**76
    assert len(blocks) == 21
    grouped = {k:[0,0] for k in range(10)}
    for f,(kind,idx,size,value) in enumerate(blocks[1:-1]):
        assert kind == 'group' and int(idx)==f
        k = min(f,18-f)
        grouped[k][0] += int(size)
        grouped[k][1] += int(value)
    assert sum(a[0] for a in grouped.values()) == 1<<18
    for k in grouped:
        assert tuple(grouped[k]) == sectors[18,k][1:]
    assert sum(a[1] for a in grouped.values()) == counts[18] == EXPECTED
    assert sum(sectors[18,k][0] for k in grouped) == 3914
    print('All 10 grouped contributions agree at order 18.')
    print('All 262144 input profiles covered by 3914 orbits.')
    print('A054759(18) =',counts[18])


if __name__ == '__main__':
    main()
