from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from forms import *
SCALE=10**9
margin=10000
def power(z):
    K,V,M,T=tables()
    assert len(z)==sum(n*n for n in dims)
    Y=[[sum(z[j]*c for j,c in r)for r in p]for p in K]
    A=[[sum(c*y for c,y in zip(row,col))for col in zip(*Y)]for row in V]
    D=SCALE*factorial(8)*D0**2
    den=lcm(T,D,margin)
    R=[scal(q,den//T)for q in M]
    for j in range(7):
        for k,r in enumerate(A):
            R[2*j+k]=sub(R[2*j+k],r,comb(6,j)*(den//D))
    for j in range(11):
        for k,(a,b) in enumerate(pairs):
            if a==b:R[2*j][k]-=2*comb(10,j)*(den//margin)
    return R,den
@lru_cache(maxsize=256)
def controls(x,y):
    # Bernstein controls of w^k, clearing a common positive denominator.
    # x,y are Fraction endpoints.
    a,b=x.numerator,y.numerator
    m=lcm(x.denominator,y.denominator)
    u=a*(m//x.denominator);v=b*(m//y.denominator)
    H=lcm(*(comb(20,k)for k in range(21)))
    out=[]
    for j in range(21):
        row=[]
        for k in range(21):
            r=sum(comb(j,i)*comb(20-j,k-i)*v**i*u**(k-i)for i in range(k+1))
            row.append(r*(H//comb(20,k))*m**(20-k))
        out.append(row)
    return out,H*m**20
def positive(A):
    n=len(A)
    if n==1:return A[0][0]>0
    if not all(A[i][i]>0 for i in range(n)):return False
    # Lower Schur complement by entrywise floor and a diagonal penalty.
    for i in range(n-1):
        a=A[i][i]
        if a<=0:return False
        for j in range(i+1,n):
            v=A[i][j]
            for k in range(j,n):A[j][k]-=(v*A[i][k]+a-1)//a
            A[j][j]-=n-i-1
    return A[-1][-1]>0
def check_z(z):
    assert isinstance(z,list) and len(z)==sum(k*k for k in dims)
    p=0
    for n in dims:
        A=[z[p+i*n:p+i*n+n]for i in range(n)];p+=n*n
        assert all(type(x)==int for q in A for x in q)
        assert all(A[i][j]==A[j][i]for i in range(n)for j in range(n))
        assert positive(A)
def polar_controls(x,y,R,U):
    C,N=controls(x,y)
    assert R[1]==U[1]
    for i in range(22):
        a=C[min(i,20)];b=C[max(0,i-1)]
        c=[r*(21-i)for r in a];d=[r*i for r in b]
        ctrl=[sum(u*w+v*l for u,v,w,l in zip(c,d,q,t)) for q,t in zip(zip(*R[0]),zip(*U[0]))]
        yield ctrl,21*N*R[1]
def check_edge(x,y,R,U):
    assert x<y
    for t,N in polar_controls(x,y,R,U):
        # Round down in units of 2^-50. A further 19 units on the diagonal
        # makes the rounded matrix a lower bound in the Loewner order.
        A=[[0]*19 for _ in range(19)]
        for (i,j),v in zip(pairs,t):A[i][j]=(v<<50)//N-19*(i==j)
        if not positive(A):return False
    return True
def read(name):
    data=json.loads(Path(name).read_text())
    for a,b,z in data:yield F(a,b),z
def verify(name):
    prev=None;P=None;n=0
    for t,z in read(name):
        check_z(z)
        R=power(z)
        if prev is None:assert t==0
        else:assert check_edge(prev,t,P,R),(prev,t)
        n+=1;prev=t;P=R
    assert prev==F(1,2)
    print("grid vertices",n,"checked multiplier matrices",n*len(dims))
    print("intervals",n-1,"residual controls",22*(n-1),"norm margin",F(1,margin))
    print("PASS")
if __name__=="__main__":verify(sys.argv[1])
