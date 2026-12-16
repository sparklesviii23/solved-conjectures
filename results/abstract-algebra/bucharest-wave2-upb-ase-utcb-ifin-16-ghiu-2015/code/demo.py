# Demo: primary k-th roots as polynomials commute (non-diagonalizable 3x3 case, outside Prop.5 of 1506.05022).
from fractions import Fraction as F
import cmath
def mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def madd(A,B,c=1): return [[A[i][j]+c*B[i][j] for j in range(len(A))] for i in range(len(A))]
def I(n): return [[1 if i==j else 0 for j in range(n)] for i in range(n)]
def mpow(A,k):
    R=I(len(A))
    for _ in range(k): R=mm(R,A)
    return R
def polyeval(c,P):
    R=[[0]*len(P) for _ in P]; Pk=I(len(P))
    for a in c: R=madd(R,Pk,a); Pk=mm(Pk,P)
    return R
def hermite_root(eigs,k):
    # eigs: list of (lambda, multiplicity<=2). Return coefficients of polynomial p with p^(j)(lam)=f^(j)(lam), f=z^(1/k) principal
    import itertools
    rows=[];rhs=[];deg=sum(m for _,m in eigs)
    for lam,m in eigs:
        f=cmath.exp(cmath.log(lam)/k); fp=f/(k*lam)
        rows.append([lam**j for j in range(deg)]); rhs.append(f)
        if m==2: rows.append([j*lam**(j-1) if j>0 else 0 for j in range(deg)]); rhs.append(fp)
    # solve linear system (complex Gauss)
    n=deg; M=[r[:]+[b] for r,b in zip(rows,rhs)]
    for c in range(n):
        piv=max(range(c,n),key=lambda r:abs(M[r][c])); M[c],M[piv]=M[piv],M[c]
        for r in range(n):
            if r!=c:
                fac=M[r][c]/M[c][c]; M[r]=[a-fac*b for a,b in zip(M[r],M[c])]
    return [M[i][n]/M[i][i] for i in range(n)]
P1=[[2,1,0],[0,2,0],[0,0,3]]                       # Jordan block: not diagonalizable
P2=madd(mpow(P1,2),I(3))                           # commutes with P1; eigs 5 (mult 2, Jordan), 10
assert mm(P1,P2)==mm(P2,P1)
Q1=polyeval(hermite_root([(2,2),(3,1)],2),P1)
Q2=polyeval(hermite_root([(5,2),(10,1)],3),P2)
err=lambda A,B:max(abs(A[i][j]-B[i][j]) for i in range(3) for j in range(3))
print("||Q1^2-P1||=",err(mpow(Q1,2),P1)); print("||Q2^3-P2||=",err(mpow(Q2,3),P2))
print("||Q1Q2-Q2Q1||=",err(mm(Q1,Q2),mm(Q2,Q1)))
