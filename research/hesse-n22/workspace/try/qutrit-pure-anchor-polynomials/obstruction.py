"""Rational falsification of the unmodified pair score."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent.resolve()))
import exact as X
from fractions import Fraction as F
from math import prod
assert __debug__
x=(F(1123,2500),F(1123,2500),F(3,8),F(25,32))
A=[z for j,u in enumerate(x)for z in X.trig(u,j)]
A[6]*=-1
z=[F(k,10**8)for k in [100000000,132693262,62791827,20271555,-36572167,132694229,62791043,
   -20271430,-36572995,-15665025,3073266,-27184965,28690201,-16982397,-5455662,-2334829,
   -4862914,-21922211,10961550]]
def components(U):
    d=[F(0),F(0)]
    for (p,I,Q),c in U.a.items():
        d[p]+=c*prod(z[i]for i in I)*prod(v**a for v,a in zip(A,Q))
    return d
def positive(T,n):
    V=[components(t)for t in T]
    M=[[V[(i%n)*n+j%n][int(i//n!=j//n)]*(-1 if i<n<=j else 1)for j in range(2*n)]for i in range(2*n)]
    assert M==[list(a)for a in zip(*M)]
    for i in range(2*n):
        M[i][i]-=F(2,10**6)
    for i in range(2*n):
        q=M[i][i]
        assert q>0
        for j in range(i+1,2*n):
            for k in range(i+1,2*n):M[j][k]-=M[j][i]*M[i][k]/q
if __name__=="__main__":
    D,B,L=X.make()
    for M in D:positive(M,2)
    for M in B+L:positive(M,3)
    v,i=components(X.score())
    assert i==0 and v<F(-7,10000)
    print("original score in 1e-10 units",v*10**10//1)
    print("PASS 2 plane costs, 6 binary matrices and 3 ternary slacks all exceed 2e-6 I.")
    print("PASS original local inequality falsified.")
