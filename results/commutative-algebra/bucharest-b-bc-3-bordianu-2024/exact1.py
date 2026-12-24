# Exact single coefficients (python ints) via the u-form:
#   beta^q_k(S/I_n) = [u^k] (1+u)^m (1-u^2)^p (1-u^3)^(-p),            m = n-q, p = q+1-k
#   beta^q_k(S/J_n) = [u^k] (1+u)^(m-2) (1+2u) (1-u^2)^p (1-u^3)^(-p)
#   beta^q_k(I_n) = C(m+k-1,k) - beta^q_k(S/I_n),  beta^q_k(J_n) = C(m+k-1,k) - beta^q_k(S/J_n)
# e_j = [u^j](1+u)^M (1-u^2)^p satisfies (j+1) e_{j+1} = M e_j - (M+2p-j+1) e_{j-1}.
from math import comb
def e_seq(M, p, K):
    e = [1, M] + [0]*(K)
    for j in range(1, K):
        e[j+1] = (M*e[j] - (M+2*p-j+1)*e[j-1]) // (j+1)
    return e[:K+1]
def beta_quot(n, q, k, kind):
    m = n - q; p = q + 1 - k
    if kind == 'SI':
        e = e_seq(m, p, k)
    else:  # SJ: (1+u)^(m-2)(1+2u)(1-u^2)^p
        e0 = e_seq(m-2, p, k) if m >= 2 else None
        if m < 2:  # direct small-m fallback via polynomial product (rare)
            raise ValueError('m<2')
        e = [e0[0]] + [e0[j] + 2*e0[j-1] for j in range(1, k+1)]
    s = 0; c = 1; i = 0
    while 3*i <= k:
        s += c * e[k-3*i]
        i += 1; c = c * (p+i-1) // i
    return s
def beta(n, q, k, kind):
    if kind in ('SI', 'SJ'): return beta_quot(n, q, k, kind)
    m = n - q
    return comb(m+k-1, k) - beta_quot(n, q, k, 'S'+kind)
if __name__ == '__main__':
    import sys
    sys.path.insert(0, '../B-BC-1')
    from hd_fast import mul1mt, shift, addp, pad
    from itertools import accumulate
    BSI = {0: [1], 1: [1]}
    for n in range(2, 80): BSI[n] = addp(mul1mt(BSI[n-1]), shift(mul1mt(BSI[n-2]), 1))
    for n in (5, 9, 30, 61, 79):
        bsi = BSI[n]; bsj = addp(mul1mt(BSI[n-1]), shift(mul1mt(mul1mt(BSI[n-3])), 1))
        for kind, B in (('SI', bsi), ('SJ', bsj), ('I', [1-bsi[0]]+[-x for x in bsi[1:]]), ('J', [1-bsj[0]]+[-x for x in bsj[1:]])):
            b = pad(B, n)
            for q in range(n, 0, -1):
                if q <= n-2:
                    assert [beta(n, q, k, kind) for k in range(q+1)] == b[:q+1], (n, q, kind)
                b = list(accumulate(b[:q]))
    print('exact1 self-test ok')
