# fam3r.py LO N ENUMLOGS... : like fam3.py, restricted to LO <= max generator <= N; generate the type-3 families T, U, V (parameter domains from domains.py),
# keep gcd-1 members with all generators <= N, and compare with the enumerated type-3
# nearly Gorenstein non-almost-symmetric semigroups with n4 <= N.
import sys
from math import gcd
from functools import reduce
_d = {"__name__": "domains"}; exec(open("../domains.py").read(), _d); inT, inU, inV = _d["inT"], _d["inU"], _d["inV"]
LO, N, logs = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3:]
E = set()
for line in (l for lg in logs for l in open(lg)):
    if line.startswith('NG ') and ' t=3 ' in line: E.add(tuple(map(int, line.split()[1:5])))
def ok(n): return min(n) > 1 and LO <= max(n) <= N and reduce(gcd, n) == 1
def T():
    out = {}
    for B in range(1, N + 1):
        for P in range(1, N + 1 - B):
            for Q in range(1, N):
                if B * (1 + Q) + P * (Q + 1) > N: break
                for C in range(1, N):
                    if B * (C + Q) + P * (Q + 1) > N: break
                    for R in range(2, N):
                        if B * C * (R - 1) + P * R > N: break
                        for A in range(R, N + 1):
                            if not inT(A, B, C, P, Q, R): continue
                            n = (B*(C+Q)+P*(Q+1), A*P*(Q+1)+B*(Q*(R-1)-1), A*(C+Q)-Q*(R-1)+1, A*P*(C-1)+B*C*(R-1)+B+P*R)
                            if A * P * (Q + 1) - B > N: break
                            if ok(n): out.setdefault(tuple(sorted(n)), ('T', A, B, C, P, Q, R))
    return out
def U():
    out = {}
    for A in range(2, N + 1):
        for L in range(1, N):
            for M in range(1, N):
                if A * (M + 1) > N + 2: break
                for Nn in range(2, N):
                    if L * Nn + M + Nn - 1 > N: break
                    if not inU(A, L, M, Nn): continue
                    n = (L*Nn+M+Nn-1, A*(M+1)+Nn-2, A*Nn*(L+1)-2*A-Nn+2, A*(L+1)*(M+1)-2*L-M-1)
                    if ok(n): out.setdefault(tuple(sorted(n)), ('U', A, L, M, Nn))
    return out
def V():
    out = {}
    for e in range(2, N + 1):
        for a in range(2, N // e + 1):
            for b in range(2, N // e + 1):
                for c in range(0, a):
                    for d in range(0, N + 1):
                        n3 = a * d + b * c
                        if n3 > N: break
                        if not inV(a, b, c, d, e): continue
                        n = (b * e, a * e, n3, (e - 1) * n3 + e * (a * b - a - b))
                        if ok(n): out.setdefault(tuple(sorted(n)), ('V', a, b, c, d, e))
    return out
fams = {'T': T(), 'U': U(), 'V': V()}
allS = set()
for k, v in fams.items(): print(k, 'members:', len(v)); allS |= set(v)
print('T&U', len(set(fams['T']) & set(fams['U'])), 'T&V', len(set(fams['T']) & set(fams['V'])), 'U&V', len(set(fams['U']) & set(fams['V'])))
print(f'union {len(allS)}; enumerated type-3 NG non-AS {len(E)}; family-not-enumerated {len(allS - E)}; enumerated-not-in-families {len(E - allS)}')
for x in sorted(E - allS)[:5]: print('  missing', x)
for x in sorted(allS - E)[:5]: print('  extra', x)
