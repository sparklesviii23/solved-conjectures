"""Compare the exact contact counts with direct two-digit branching."""
from collections import Counter


def check(n, end):
    strict = Counter({n:1})
    R, h, zeros = n, n-2, 0
    finite_count, cofinite_count = 0, 0
    for j in range(n+1, end+1):
        possible = Counter()
        for r, count in strict.items():
            for bit in (0,1):
                y = 2*r-j*bit
                if 0 <= y <= j+2:
                    possible[y] += count
        finite = possible.pop(0,0)
        cofinite = possible.pop(j+2,0)
        Z = 2*R-(j+1)
        assert abs(Z)==h
        if h != 1:
            assert finite==cofinite==0
        elif zeros:
            assert finite==cofinite==2**(zeros-1)
        else:
            assert finite==(Z==-1) and cofinite==(Z==1)
        finite_count += finite
        cofinite_count += cofinite
        zeros += h==0
        h = abs(2*h-j)
        R = 1+(2*R-1)%j
        strict = possible
        assert R in strict
        assert sum(strict.values())==2**zeros
        assert {abs(2*r-j-2) for r in strict}=={h}
    return finite_count, cofinite_count


if __name__ == '__main__':
    total = [0,0]
    for n in range(2,257):
        for i,value in enumerate(check(n,4096)):
            total[i]+=value
    print('PASS 2..256 through 4096; finite and cofinite counts:', *total)
