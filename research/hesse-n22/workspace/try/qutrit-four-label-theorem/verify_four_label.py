"""Exact checks for the four-label note. Standard library only.

THEOREM (certified four-ray ball). Let psi_0, psi_3, psi_5, psi_8 be the Hesse rays of the lock-atlas witness and
let phi_1..phi_4 be any four unit vectors with || |phi_k><phi_k| - U P_k U^* ||_op <= 1/200 for one unitary U.
Then the four-label lock at v = 3/4 is feasible on phi_1..phi_4. Hence every qutrit cone containing four such
rays passes the lock at 3/4.

Proof data. hesse_support.replay() (unchanged copy of ../qutrit-lock-atlas/verify_hesse_support.py) checks, in
exact rational arithmetic, a uniform mixture of four orthonormal bases with tr M_i = 3/4 and
    K_i M_i K_i  <  (11/200) I          for the exact Hesse rays      [cap at v = 39/50 is (11/50)/3 * 3/4].
For perturbed rays, K' M K' - K M K = (K' - K) M K' + K M (K' - K) has norm at most 2 delta ||M|| <= (3/2) delta,
because ||M|| <= tr M = 3/4. With delta = 1/200 the bound becomes 11/200 + 3/400 = 1/16 = ((1 - 3/4)/3)(3/4),
the cap at v = 3/4. Conjugating everything by U does not change the statement.

Also checked: the one-triple constants used for the widened three-ray region, and the counts 84 and 126.
"""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt
try:
    import hesse_support
except ModuleNotFoundError:
    import sys, os
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import hesse_support


def check_ball():
    minor = hesse_support.replay()
    assert minor > 0
    cap_3950 = (1 - F(39, 50))/3*F(3, 4); assert cap_3950 == F(11, 200)
    cap_34 = (1 - F(3, 4))/3*F(3, 4); assert cap_34 == F(1, 16)
    delta = F(1, 200)
    assert cap_3950 + 2*delta*F(3, 4) == cap_34
    return minor


def check_constants():
    # t0 = (sqrt 88 - 1)/24 ; sigma* = (39 - 6 sqrt 11)/64 ; D* = 7889/11264
    s88 = F(isqrt(88*10**24), 10**12); assert s88**2 <= 88 < (s88 + F(1, 10**12))**2
    t0 = (s88 - 1)/24; assert F(3492, 10000) < t0 < F(3493, 10000)
    s11 = F(isqrt(11*10**24), 10**12); assert s11**2 <= 11 < (s11 + F(1, 10**12))**2
    sig = (39 - 6*(s11 + F(1, 10**12)))/64; assert F(29844, 100000) < sig < F(29845, 100000)
    assert F(7889, 11264) > F(7, 10)
    # doubled trine plus tripled flag: triple (flag, trine_a, trine_b) has amplitudes (0, 0, 1/2):
    # sum of squares 1/4 <= sigma*, and Gram determinant 1 - 1/4 = 3/4 >= D*.
    assert F(1, 4) < sig and F(3, 4) >= F(7889, 11264)
    assert len(list(combinations(range(9), 3))) == 84 and len(list(combinations(range(9), 4))) == 126


if __name__ == "__main__":
    m = check_ball()
    print("Four-ray ball: Hesse four-label witness replayed exactly (smallest leading minor %.3g);" % float(m))
    print("  every four rays within projector distance 1/200 of Hesse rays 0,3,5,8 (up to a unitary) pass the lock at 3/4.")
    check_constants(); print("One-triple constants and subset counts checked.")
    print("ALL EXACT CHECKS PASSED")
