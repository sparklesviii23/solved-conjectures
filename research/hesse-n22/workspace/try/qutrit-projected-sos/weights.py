"""Pair residue and exact Bernstein test. p and q are probabilities."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify import read,verify,HERE
from fractions import Fraction as F
import json,itertools
def row(n,t,gamma,p,q,x,y,one):
    r=one/n; m=one*n/3
    c=[t[i]+(2*x-1)*(t[i+9]+(2*x-1)*t[i+18]) for i in range(9)]
    def val(a,b):
        l=[a+b*x-m,a*x+b-m,(a+b-m)*x]
        h=l+[y*z for z in l]+[b*y-m,2*(b-m)*y,2*b*x*y]
        return sum(f*z for f,z in zip(c,h))
    R=t[27]*(x-(m-1)/(n-1))+t[28]*(y-m/(n-1))
    G=(r-p)*val(n-1,1)+(r-q)*val(1,n-1)+(1-p-q)*(R+gamma/2)
    u=[q*((1-p)*x+p-one/3),q*((1-p)*y-one/3),1-p-(n-1)*q]
    return [q*(1-p)*G]+u+[(n*p-1)*z for z in u]
def transform(s):
    # Equidistant values on [0,1] to Bernstein coefficients
    from math import comb
    M=[[F(comb(s,j)*i**j*(s-i)**(s-j),s**s) for j in range(s+1)]+[F(i==j) for j in range(s+1)] for i in range(s+1)]
    for i in range(s+1):
        a=M[i][i];M[i]=[x/a for x in M[i]]
        for j in range(s+1):
            if j!=i:M[j]=[x-M[j][i]*y for x,y in zip(M[j],M[i])]
    return [r[s+1:] for r in M]
def exact(n,t,gamma,radius,mul):
    lo=(1-radius)/n;hi=min((1+radius)/n,F(1,3))
    W=[transform(i) for i in (2,2,4)]
    best=None
    for z,b in itertools.product(range(4),range(2)):
        U={}
        for i,j,k in itertools.product(range(3),range(3),range(5)):
            p=lo+(hi-lo)*i/2;q=lo+(hi-lo)*j/2;x=F(4*z+k,16);y=b*(1-x)
            a=row(n,t,gamma,p,q,x,y,F(1))
            U[i,j,k]=a[0]+sum(m*h for m,h in zip(mul,a[1:]))
        for l,w in enumerate(W):
            U={key:sum(c*U[key[:l]+(i,)+key[l+1:]] for i,c in enumerate(w[key[l]])) for key in U}
        v=min(U.values());best=v if best is None else min(best,v)
    assert best>0,(n,best)
    print('exact relative radius',radius,'all 360 coefficients >=',best)
if __name__=='__main__':
    data=json.loads((HERE/'radii.json').read_text())
    for n in range(4,10):
        t=read(n);gamma=verify(t,n)
        radius,*mul=data[str(n)]
        exact(n,t,gamma,F(radius,10000),mul)
