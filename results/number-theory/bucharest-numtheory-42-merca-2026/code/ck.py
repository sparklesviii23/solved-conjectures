# C_k = sum_i (-1)^i T_{i+1} q^{a_{k+i}} [2k+2i+1]_q, a_l = l(2l+1).
# Test C_k * prod_{j=2}^{r+1} 1/(1-q^{2j}) * prod_{s=1}^{u} (1+q^{2s+1}) >= 0 up to q^M.
import sys
M = int(sys.argv[1]); R = [int(x) for x in sys.argv[2].split(',')]; U = int(sys.argv[3]); KS = range(2, int(sys.argv[4])+1)
T = lambda r: r*(r+1)//2
def C(k):
    s = [0]*(M+1); i = 0
    while (k+i)*(2*k+2*i+1) <= M:
        a = (k+i)*(2*k+2*i+1)
        for t in range(a, min(M, a+2*(k+i))+1): s[t] += (-1)**i*T(i+1)
        i += 1
    return s
def inv(s, e):
    s = s[:]
    for n in range(e, M+1): s[n] += s[n-e]
    return s
def onep(s, e):
    r = s[:]
    for n in range(M, e-1, -1): r[n] += s[n-e]
    return r
for r in R:
    res = []
    for k in KS:
        s = C(k)
        for s_ in range(1, U+1): s = onep(s, 2*s_+1)
        for j in range(2, r+2): s = inv(s, 2*j)
        neg = [n for n in range(M+1) if s[n] < 0]
        res.append((k, len(neg), neg[-1] if neg else None))
    print('r', r, 'u', U, '(k, #neg, last neg):', res)
