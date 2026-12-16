# (1) identity V_L = T_L K2(L) + (2T_L-L-1) K2(L+1) + (T_L-L) K2(L+2), V_L = sum_{i>=0} (-1)^i T_{L+i} H_{L+i}
# (2) K2(k) >= 0 for 2 <= k <= KMAX up to q^M
# (3) ratio [q^n]K2(k) / (pod(n)-pod(n-1)) vs (k-1)/4
# Replay: python3 -I k2check.py M KMAX
import sys
Mx, KM = sys.argv[1], int(sys.argv[2]); sys.argv = [sys.argv[0], Mx]
exec(open('k2.py').read().split("def sig(m)")[0])
def H(l):
    s = [0]*(M+1); e = l*(2*l+1)
    if e <= M: s[e] = 1
    if e+2*l+1 <= M: s[e+2*l+1] = -1
    return mul(P, s)
def V(L):
    s = [0]*(M+1); i = 0
    while (L+i)*(2*L+2*i+1) <= M:
        s = [x+(-1)**i*T(L+i)*y for x, y in zip(s, H(L+i))]; i += 1
    return s
Ks = {k: K2(k) for k in range(2, KM+3)}
for L in (2, 4, 6):
    rhs = [T(L)*a+(2*T(L)-L-1)*b+(T(L)-L)*c for a, b, c in zip(Ks[L], Ks[L+1], Ks[L+2])]
    print('identity L=%d:' % L, V(L) == rhs)
print('K2(k) >= 0 for 2<=k<=%d up to q^%d:' % (KM, M), all(min(Ks[k]) >= 0 for k in range(2, KM+1)))
for k in (2, 3, 4):
    print('k', k, 'ratio at n=M:', round(Ks[k][M]/(P[M]-P[M-1]), 4), 'target', (k-1)/4)
