# f2check.py -- family F2: explicit minimal free resolution, symbolic verification of d^2 = 0.
import sympy as sp, sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from symres import *
a,b,c,e,f = sp.symbols('a b c e f', integer=True)
h = [[M(1,a+1)-M(1,0,b,1), M(1,a,c+1)-M(1,0,0,1,1), M(1,a,1,e)-M(1,0,0,0,f+1), M(1,1,0,0,1)-M(1,0,b+c+1), M(1,0,c,0,f)-M(1,0,0,e+1)]]
g1, g5 = h[0][0], h[0][4]
cols = [[M(-1,0,0,0,1),M(1,0,b),ZERO,M(1,a),ZERO],
        [M(-1,0,c+1),M(1,1),ZERO,M(1,0,0,1),ZERO],
        [M(-1,0,1,e),ZERO,M(1,1),M(1,0,0,0,f),M(1,0,b+1)],
        [ZERO,M(1,0,0,e),M(-1,0,c),ZERO,M(-1,0,0,0,1)],
        [ZERO,M(1,0,0,0,f),M(-1,0,0,1),ZERO,M(-1,a,1)],
        [-g5,ZERO,ZERO,ZERO,g1]]
S = [[cols[j][i] for j in range(6)] for i in range(5)]
print('phi1*phi2 = 0:', allzero(matmul(h, S)))
d = [[ZERO,M(1,0,0,0,f),M(-1,0,0,1),ZERO,M(-1,1),M(-1,0,1)],
     [-g5,M(-1,a,0,e),M(1,a,c),g1,M(1,0,b+c),M(1,0,0,0,1)]]
T3 = [[d[j][i] for j in range(2)] for i in range(6)]
print('phi2*phi3 = 0:', allzero(matmul(S, T3)))
n = [b*(e+f+1)+c*(f+1)+f, (a+1)*(e+1)+f, f*((a+1)*(c+1)+a*b)+c*(a+1), (e+1)*(1+a+a*b+a*c)+c*e]
ok, c2, c3 = homogeneous_check(h, S, T3, n); print('homogeneous:', ok)
if __name__ == '__main__' and ok:
    print('  shifts of F3 minus sum(n):', [sp.factor(sp.expand(x - sum(n))) for x in c3])
PF = [(b+c-1)*n[1]+f*n[3]-n[0], (b+c)*n[1]+(f-1)*n[3]-n[0]]
print('F3 shifts = PF + sum(n):', sorted(map(str,[sp.expand(x-sum(n)) for x in c3])) == sorted(map(str,[sp.expand(p) for p in PF])))
