# tcheck.py -- family T: explicit minimal free resolution, symbolic verification.
import sympy as sp
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from symres import *
A,B,C,P,Q,R = sp.symbols('A B C P Q R', integer=True)
h = [[M(1,A)-M(1,0,1,B), M(1,1,C)-M(1,0,0,P,Q), M(1,R,C-1)-M(1,0,0,0,Q+1), M(1,R-1,0,P)-M(1,0,1,0,1),
      M(1,R-2,0,2*P,Q-1)-M(1,0,C+1), M(1,A-R+1,0,0,1)-M(1,0,0,P+B)]]
cols = [[M(1,0,0,0,1),ZERO,ZERO,M(-1,0,0,B),ZERO,M(-1,R-1)],
        [M(1,0,0,P),ZERO,ZERO,M(-1,A-R+1),ZERO,M(-1,0,1)],
        [M(1,1,C-1),M(1,0,0,B),M(-1,A-R+1),ZERO,ZERO,M(-1,0,0,0,Q)],
        [ZERO,M(1,R-1),M(-1,0,1),M(1,0,0,0,Q),ZERO,ZERO],
        [ZERO,M(1,0,0,0,1),M(-1,0,0,P),M(1,1,C-1),ZERO,ZERO],
        [ZERO,M(-1,0,1),ZERO,M(1,0,0,P,Q-1),M(-1,1),ZERO],
        [M(1,0,C),M(-1,A-1),ZERO,ZERO,M(-1,0,0,B),M(-1,R-2,0,P,Q-1)],
        [ZERO,M(-1,R-2,0,P),ZERO,M(1,0,C),M(-1,0,0,0,1),ZERO]]
S = [[cols[j][i] for j in range(8)] for i in range(6)]
print('phi1*phi2 = 0:', allzero(matmul(h, S)))
for r in matmul(h,S)[0]: 
    if not r.iszero(): print('  residue', r)
d = [[M(1,0,0,P,Q-1),M(-1,0,0,0,Q),M(1,0,1),M(-1,A-R+1),ZERO,M(1,0,0,B),M(-1,1),ZERO],
     [ZERO,ZERO,ZERO,M(1,0,0,P),M(-1,0,1),M(-1,0,0,0,1),ZERO,M(1,1)],
     [M(1,0,C),M(-1,R-1,C-1),M(1,R-2,0,P),ZERO,M(-1,A-1),ZERO,M(-1,0,0,0,1),M(1,0,0,B)]]
T3 = [[d[j][i] for j in range(3)] for i in range(8)]
SS = matmul(S, T3)
print('phi2*phi3 = 0:', allzero(SS))
for i,r in enumerate(SS):
    for j,p in enumerate(r):
        if not p.iszero(): print('  residue', i, j, p)
n = [B*(C+Q)+P*(Q+1), A*P*(Q+1)+B*(Q*(R-1)-1), A*(C+Q)-Q*(R-1)+1, A*P*(C-1)+B*C*(R-1)+B+P*R]
ok, c2, c3 = homogeneous_check(h, S, T3, n); print('homogeneous:', ok)
if __name__ == '__main__' and ok:
    print('  shifts of F3 minus sum(n):', [sp.factor(sp.expand(x - sum(n))) for x in c3])
PF = [C*n[1]+(B-1)*n[2]-n[0], (P+B-1)*n[2]+(Q-1)*n[3]-n[0], (P-1)*n[2]+Q*n[3]-n[0]]
print('F3 shifts = PF + sum(n):', sorted(map(str,[sp.expand(x-sum(n)) for x in c3])) == sorted(map(str,[sp.expand(p) for p in PF])))
