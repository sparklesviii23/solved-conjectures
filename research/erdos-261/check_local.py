"""Finite consistency checks for local.md, using integer arithmetic throughout."""
from collections import Counter


def check(ell):
    B = 1 << ell
    J = ell - 6
    occurrences = Counter()
    jmax = 2 * ell
    special_starts = 0
    phase_checks = 0
    for K in range(B, 2 * B):
        n = K - ell + 1
        r = n
        special = False
        for h in range(n + 1, K + 1):
            b, r = divmod(2 * r, h)
            special |= bool(b and r <= 2)
            assert b == 1
        assert r == K + 2 - B

        prefix = 0
        weighted = [0]
        safe = [False]
        for j in range(1, jmax + 1):
            b, r = divmod(2 * r, K + j)
            special |= bool(b and r <= 2)
            prefix = 2 * prefix + b
            weighted.append(2 * weighted[-1] + j * b)
            assert r == (K + 2 - B) * (1 << j) - K * prefix - weighted[-1]
            cell, distance = divmod((K - B) * (1 << j), K)
            safe.append(B * min(distance, K - distance) > (4 << j) * K)
            if safe[-1]:
                assert not special
                assert prefix == cell
            if j == J and not special:
                assert prefix < (1 << (J - 1))
                occurrences[(prefix, (K + 1) % 3)] += 1
            if 2*j >= ell:
                # epsilon = 1/2, m=max(1,ceil(j-ell+ell/16)).
                m = max(1, j - ell + (ell + 15) // 16)
                if safe[m]:
                    main = ((2 - B) << j) - (weighted[m] << (j - m))
                    error = (weighted[m] << (j - m)) - weighted[j]
                    assert (r - main - error) % K == 0
                    assert abs(error) <= (m + 2) << (j - m)
                    phase_checks += 1
        special_starts += special
    # B=64*2**J, so the individual-word assertion applies with d=3.
    assert len(occurrences) == 3 * (1 << (J - 1))
    print('ell', ell, 'words', 1 << (J - 1), 'phase checks', phase_checks,
          'special through K+2*ell', special_starts, 'out of', B)


if __name__ == '__main__':
    for ell in (8, 10, 12, 14):
        check(ell)
