"""Independent check by formal inversion and rational grid interpolation."""
from fractions import Fraction as F
from math import comb,factorial
from pathlib import Path
from runpy import run_path
derivative=run_path(str(Path(__file__).with_name("signs.py")))["derivative"]
def x(r):return F(2,3)*(4*r**3-3*r+1)
def inverse(r):
    # x(r(t))=x(r)*(1+t), so coefficients of r(t) can be found successively.
    a=[r]
    for k in range(1,7):
        total=sum(a[i]*a[j]*a[k-i-j] for i in range(k) for j in range(k) if 0<=k-i-j<k)
        a.append(((x(r) if k==1 else 0)-F(8,3)*total)/(8*r*r-2))
    return a
def direct(r,e,b):
    a=inverse(r)
    p=[F(4,9)*z for z in a]
    p[0]+=b-F(4,9)
    z=[F(1)]
    for k in range(1,7):z.append(z[-1]*(e-k+1)/k)
    return sum(u*v for u,v in zip(p,z[::-1]))*factorial(6)*(3*(2*r+1)**2)**6
def inverse_matrix(n):
    x=[F(i+1,n+2) for i in range(n+1)]
    m=[[comb(n,j)*s**j*(1-s)**(n-j) for j in range(n+1)]+[F(j==i) for j in range(n+1)] for i,s in enumerate(x)]
    for i in range(n+1):
        m[i]=[w/m[i][i] for w in m[i]]
        for k in range(n+1):
            if k!=i:m[k]=[u-m[k][i]*v for u,v in zip(m[k],m[i])]
    return x,[u[n+1:] for u in m]
def mat(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def check():
    rs,Br=inverse_matrix(13);es,Be=inverse_matrix(6)
    count=0
    for b in [F(68957,10**6),F(68958,10**6)]:
        T=derivative(b)
        for lo,hi in [(F(1318,1000),F(3,2)),(F(3,2),F(2))]:
            M=[]
            for u in rs:
                r=(1+u)/2
                row=[]
                for v in es:
                    e=lo+(hi-lo)*v
                    q=direct(r,e,b)
                    assert q==sum(t*r**i*e**j for (i,j),t in T.items())
                    row.append(q)
                M.append(row)
            coefficients=mat(mat(Br,M),list(zip(*Be)))
            for i,row in enumerate(coefficients):
                for j,q in enumerate(row):
                    assert (q==0 if (hi,i,j)==(2,0,6) else q<0)
                    count+=1
    print("formal inversion and independent Bernstein coefficients",count)
    # Check the coarser root bracket by direct integer powers only.
    a,A=F(68957,10**6),F(68958,10**6)
    lo,hi=F(9396926,10**7),F(9396927,10**7)
    assert 8*lo**3-6*lo<1<8*hi**3-6*hi
    p=a-F(8,9)*(1-lo**2);P=A-F(8,9)*(1-hi**2)
    for k in [1318,1319]:
        def root(m):
            L=0;H=10**11;D=10**10
            value=m**k*D**1000
            den=3**k
            while H-L>1:
                t=(H+L)//2
                if t**1000*den<value:L=t
                else:H=t
            assert L**1000*den<=value<=H**1000*den
            return F(L,D),F(H,D)
        l,h=root(1);m,n=root(4)
        if k==1318:assert 2*P*l+n*A<2*(F(1,9)-A)
        else:assert 2*p*h+m*a>2*(F(1,9)-a)
    print("integer powers bracket the root between 1.318 and 1.319")
if __name__=="__main__":check()
