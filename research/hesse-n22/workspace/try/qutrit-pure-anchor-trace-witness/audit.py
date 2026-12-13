"""Independent determinant checks and exact tests of the interpolated forms."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import envelope as E
from fractions import Fraction as F
from math import comb
from random import Random
assert __debug__
def sylvester(A):
    # Fraction-free Gaussian elimination on the unrounded control.
    n=len(A)
    assert all(A[i][j]==A[j][i]for i in range(n)for j in range(i))
    prev=1
    for i in range(n):
        pos=A[i][i]
        assert pos>0
        for j in range(i+1,n):
            x=A[i][j]
            for k in range(j,n):
                q,b=divmod(pos*A[j][k]-x*A[i][k],prev)
                assert b==0
                A[j][k]=q
        prev=pos
def symm(row):
    A=[[0]*19 for _ in range(19)]
    for (i,j),v in zip(E.pairs,row):A[i][j]=A[j][i]=v
    return A
def inner(X,Q):
    return sum((1+(i!=j))*X[i]*X[j]*z for (i,j),z in zip(E.pairs,Q))
def audit(name):
    steps=list(E.read(name))
    rng=Random(978)
    assert steps[0][0]==0 and steps[-1][0]==F(1,2)
    for x,z in steps:
        p=0
        for n in E.dims:
            sylvester([z[p+i*n:p+i*n+n]for i in range(n)])
            p+=n*n
        assert p==len(z)
    num=0
    for (x,z),(y,w) in zip(steps,steps[1:]):
        assert y>x
        U=list(E.polar_controls(x,y,E.power(z),E.power(w)))
        assert len(U)==22
        for row,d in U:
            assert d>0
            sylvester(symm(row))
        for t in (F(1,5),F(2,3)):
            u=x*(1-t)+y*t
            X=[rng.randrange(-9,10)for i in range(19)]
            B=sum(comb(21,i)*t**i*(1-t)**(21-i)*F(inner(X,row),d)
                  for i,(row,d) in enumerate(U))
            M=[(a*(1-t)+b*t)/E.SCALE for a,b in zip(z,w)]
            D=(1+u*u)
            score=E.score(u,X)
            test=sum(a*b for a,b in zip(M,E.raw(u,X)))/(E.D0**2*D**4)
            assert B==2*D**10*(score-test-F(sum(a*a for a in X),E.margin))
            num+=1
    print("unrounded Sylvester tests",len(steps)*len(E.dims),(len(steps)-1)*22)
    print("exact off-grid contractions",num)
    print("PASS")
if __name__=="__main__":audit(sys.argv[1])
