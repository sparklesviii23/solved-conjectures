# For d = floor((2n+1)/3): ratio q_k / C(n-d+k-1,k) over k <= d, where beta^d_k(I_n) = C(n-d+k-1,k) - q_k
import sys
from math import comb
n = int(sys.argv[1]); d = (2*n+1)//3; m = n-d
q = [sum((-1)**(k-j)*comb(d-j, k-j)*comb(n+1-j, j) for j in range(k+1)) for k in range(d+1)]
r = [q[k]/comb(m+k-1, k) for k in range(d+1)]
km = max(range(2, d+1), key=lambda k: r[k])
print('n', n, 'd', d, 'max ratio', r[km], 'at k', km, 'k/d', round(km/d, 3), 'neg q count', sum(1 for x in q if x < 0))
for lo in (3, 6, d//4, d//2, 3*d//4):
    ks = range(max(lo, 2), d+1)
    k2 = max(ks, key=lambda k: r[k]); print('  k>=%d: max ratio %.6f at k=%d (k/d=%.3f)' % (lo, r[k2], k2, k2/d))
