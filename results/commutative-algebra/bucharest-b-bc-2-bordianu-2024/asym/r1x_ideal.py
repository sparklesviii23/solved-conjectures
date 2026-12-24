# Region R1 of B-BC-3/proof_H.md (2 <= k <= 0.2 sqrt(n)) for every n >= 10^5 and c = q/n in [c0 - 3e-5, c0 + 3e-5].
# gamma(m,b,k) = sum_s (-1)^s T_s, T_s = C(b+s-1,s) C(m-s,k-2s), b = q+1-k  (B-BC-1 (1.1)), and for s >= 1
#   T_{s+1}/T_s <= (b+1)(k-2)(k-3) / ((2m-k)(m-k+2))           (B-BC-1 sec. 3a);
# for the cycle the correction gamma(m-2,b,k-2) has T'_1/T'_0 = b k'(k'-1)/(m'(m'-k'+1)), m' = m-2, k' = k-2.
# With chi = c0 + 3e-5, mu = 1 - chi (so m >= mu n), 0.2 sqrt(n) <= 6.33e-4 n and 4 <= 4e-5 n for n >= 10^5:
#   path ratio  <= (chi + 4e-5) * 0.04 / ((2 mu - 6.33e-4)(mu - 6.33e-4)),
#   cycle ratio <= (chi + 2e-5) * 0.04 / ((mu - 2e-5)(mu - 2e-5 - 6.33e-4)).
# Both constants are checked < 1 in exact rational arithmetic.
from fractions import Fraction as Fr
import math
assert 0.2/math.sqrt(10**5) < 6.33e-4
chi = Fr('0.78424081782171761') + Fr(3, 10**5); mu = 1 - chi
path = (chi + Fr(4, 10**5)) * Fr(4, 100) / ((2*mu - Fr('6.33e-4')) * (mu - Fr('6.33e-4')))
cyc = (chi + Fr(2, 10**5)) * Fr(4, 100) / ((mu - Fr(2, 10**5)) * (mu - Fr(2, 10**5) - Fr('6.33e-4')))
print('R1: path ratio bound %.6f < 1, cycle ratio bound %.6f < 1' % (float(path), float(cyc)))
assert path < 1 and cyc < 1
print('r1x_ideal: OK')
