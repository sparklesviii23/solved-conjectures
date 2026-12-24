# ucheck.py -- family U: explicit minimal free resolution, symbolic verification of d^2 = 0.
import sympy as sp, sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from symres import *
A,L,Mm,N = sp.symbols('A L M N', integer=True)
h = [[M(1,A)-M(1,0,1,1), M(1,A-1,L)-M(1,0,0,1,1), M(1,A-2,1,Mm)-M(1,0,0,0,N), M(1,1,L-1,0,N-1)-M(1,0,0,Mm+1),
      M(1,A-1,0,Mm)-M(1,0,L,0,N-1), M(1,1,0,0,1)-M(1,0,L+1)]]
cols = [[M(-1,0,L),M(1,1),ZERO,ZERO,ZERO,M(1,0,0,1)],
        [M(-1,0,0,0,1),M(1,0,1),ZERO,ZERO,ZERO,M(1,A-1)],
        [M(1,0,0,Mm),ZERO,ZERO,M(-1,0,1),M(-1,1),ZERO],
        [ZERO,ZERO,M(1,1),ZERO,M(-1,0,1),M(1,0,0,0,N-1)],
        [ZERO,M(1,0,0,Mm),M(-1,1,L-1),M(-1,0,0,0,1),ZERO,ZERO],
        [M(1,0,L-1,0,N-1),ZERO,ZERO,M(-1,A-1),M(-1,0,0,1),ZERO],
        [M(1,A-2,L,Mm-1),M(-1,A-1,0,Mm-1),M(1,0,L),ZERO,M(-1,0,0,0,1),ZERO],
        [ZERO,M(1,0,0,0,N-1),M(-1,0,0,1),M(-1,A-2,1),ZERO,ZERO]]
S = [[cols[j][i] for j in range(8)] for i in range(6)]
print('phi1*phi2 = 0:', allzero(matmul(h, S)))
d = [[M(1,A-1,0,Mm-1),M(-1,0,0,Mm),M(-1,0,0,0,1),ZERO,M(1,0,1),ZERO,M(1,1),ZERO],
     [M(1,0,0,0,N-1),ZERO,ZERO,M(-1,0,0,1),ZERO,M(1,0,1),ZERO,M(-1,1)],
     [ZERO,M(1,0,L-1,0,N-1),M(1,A-2,L),M(-1,A-1,L-1),M(-1,A-1),M(1,0,0,0,1),M(-1,0,0,1),M(-1,0,L)]]
T3 = [[d[j][i] for j in range(3)] for i in range(8)]
SS = matmul(S, T3)
print('phi2*phi3 = 0:', allzero(SS))
for i,r in enumerate(SS):
    for j,p in enumerate(r):
        if not p.iszero(): print('  residue', i, j, p)
n = [L*N+Mm+N-1, A*(Mm+1)+N-2, A*N*(L+1)-2*A-N+2, A*(L+1)*(Mm+1)-2*L-Mm-1]
ok, c2, c3 = homogeneous_check(h, S, T3, n); print('homogeneous:', ok)
if __name__ == '__main__' and ok:
    print('  shifts of F3 minus sum(n):', [sp.factor(sp.expand(x - sum(n))) for x in c3])
PF = [Mm*n[2]-n[0], L*n[1]+(N-2)*n[3]-n[0], (L-1)*n[1]+(N-1)*n[3]-n[0]]
print('F3 shifts = PF + sum(n):', sorted(map(str,[sp.expand(x-sum(n)) for x in c3])) == sorted(map(str,[sp.expand(p) for p in PF])))
