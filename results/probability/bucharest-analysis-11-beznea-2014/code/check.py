# Replay: python3 -I code/check.py
# Three-state sub-Markovian resolvent U_alpha = (alpha - L)^{-1}, exact rational arithmetic.
from fractions import Fraction as F
L=[[F(-2),F(1),F(1)],[F(0),F(-1),F(0)],[F(0),F(0),F(-1)]]   # 1->2,1->3 rate 1; 2,3 killed at rate 1
m=[F(1),F(1),F(1)]
u=[F(0),F(1),F(-1)]
def inv(A):
    n=len(A); M=[r[:]+[F(int(i==j)) for j in range(n)] for i,r in enumerate(A)]
    for c in range(n):
        p=next(i for i in range(c,n) if M[i][c]!=0); M[c],M[p]=M[p],M[c]
        M[c]=[x/M[c][c] for x in M[c]]
        for i in range(n):
            if i!=c: M[i]=[a-M[i][c]*b for a,b in zip(M[i],M[c])]
    return [r[n:] for r in M]
mv=lambda A,x:[sum(a*b for a,b in zip(r,x)) for r in A]
ok=True
# sub-Markov generator and sub-invariance of m (m L <= 0)
ok&=all(L[i][j]>=0 for i in range(3) for j in range(3) if i!=j) and all(sum(r)<=0 for r in L)
mL=[sum(m[i]*L[i][j] for i in range(3)) for j in range(3)]; ok&=all(x<=0 for x in mL)
for alpha in [F(1,3),F(1),F(2),F(7),F(100)]:
    U=inv([[alpha*int(i==j)-L[i][j] for j in range(3)] for i in range(3)])
    ok&=all(x>=0 for r in U for x in r) and all(alpha*x<=1 for x in mv(U,[1,1,1]))   # sub-Markovian
    lhs=mv(U,u); rhs=[a*b for a,b in zip(u,mv(U,[1,1,1]))]
    cond=(lhs==rhs)
    f=[F(0),F(1),F(0)]
    inv_fail=mv(U,[a*b for a,b in zip(u,f)])!=[a*b for a,b in zip(u,mv(U,f))]
    # dual condition U*_alpha u = u U*_alpha 1 with U* = M^{-1} U^T M (m = 1 here)
    Ut=[[U[j][i] for j in range(3)] for i in range(3)]
    dual=(mv(Ut,u)==[a*b for a,b in zip(u,mv(Ut,[1,1,1]))])
    print('alpha',alpha,'U_a u = u U_a 1:',cond,' u NOT U-invariant (f=delta_2):',inv_fail,' dual condition holds:',dual)
    ok&=cond and inv_fail and not dual
print('ALL CHECKS PASSED' if ok else 'FAILURES')
