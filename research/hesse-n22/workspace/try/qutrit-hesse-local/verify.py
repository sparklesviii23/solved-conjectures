"""Exact Hesse polar frame computation in Z[T,omega]. No numerical packages."""
from fractions import Fraction as F
from itertools import combinations, permutations
from functools import lru_cache
if not __debug__: raise RuntimeError("Enable assertions")
Z=(0,0,0)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
@lru_cache(None)
def mul(a,b):
    # T^3 = 12 T^2 -36 T +24
    u,v,w=a
    x,y,z=b
    p=u*x;q=u*y+v*x;r=u*z+v*y+w*x
    s=v*z+w*y;t=w*z
    s+=12*t
    return (p+24*s,q+24*t-36*s,r+12*s-36*t)
class A:
    def __init__(self,a,b=Z):
        self.x=(a,0,0) if isinstance(a,int) else a
        self.y=b
    def __add__(a,b):
        if isinstance(b,int):b=A(b)
        return A(add(a.x,b.x),add(a.y,b.y))
    __radd__=__add__
    def __neg__(a):return A(neg(a.x),neg(a.y))
    def __sub__(a,b):return a+(-b)
    def __mul__(a,b):
        if isinstance(b,int):b=A(b)
        c=mul(a.y,b.y)
        return A(add(mul(a.x,b.x),neg(c)),add(add(mul(a.x,b.y),mul(a.y,b.x)),neg(c)))
    __rmul__=__mul__
    def bar(a):return A(add(a.x,neg(a.y)),neg(a.y))
    def real(a):
        assert a.y==Z
        return a.x
    def zero(a):return a.x==Z and a.y==Z
T=A((0,1,0))
w=A(Z,(1,0,0))
O=A(1)
ix=range(3)
def matrix(f):return [[f(i,j) for j in ix] for i in ix]
I=matrix(lambda i,j:A(int(i==j)))
def star(B):return matrix(lambda i,j:B[j][i].bar())
def mm(B,C):return matrix(lambda i,j:sum(B[i][h]*C[h][j] for h in ix))
def outer(v):return matrix(lambda i,j:v[i]*v[j].bar())
def det(B):
    return sum((-1)**sum(p[i]>p[j] for i,j in combinations(ix,2))*B[0][p[0]]*B[1][p[1]]*B[2][p[2]] for p in permutations(ix))
def adj(B):
    def entry(i,j):
        a,b=[h for h in ix if h!=j]
        c,d=[h for h in ix if h!=i]
        return (-1)**(i+j)*(B[a][c]*B[b][d]-B[a][d]*B[b][c])
    return matrix(entry)
def trace(B):return sum(B[i][i] for i in ix)
def inner(B,C):return sum(B[i][j]*C[j][i] for i in ix for j in ix)
def polar_rows():
    lines=[]
    for j in ix:
        for root in (O,w,w*w):
            x=[O,-root,A(0)]
            lines.append(x[j:]+x[:j])
    rows=[];scale=None
    for triple in combinations(range(9),3):
        V=matrix(lambda i,j:lines[triple[j]][i])
        H=mm(star(V),V)
        if det(H).zero():continue
        assert (det(H)-3).zero()
        B=matrix(lambda i,j:4*H[i][j]+(T-6)*I[i][j])
        C=matrix(lambda i,j:4*H[i][j]+4*(T-3)*I[i][j])
        Y=mm(mm(V,C),adj(B))
        D=2*T*det(B)*det(B)
        if scale is None:scale=12*D
        assert (scale-12*D).zero()
        YY=mm(star(Y),Y)
        assert all((YY[i][j]-D*I[i][j]).zero() for i in ix for j in ix)
        row={}
        for h,l in enumerate(triple):
            P=outer(lines[l]) # twice the reference projector
            R=outer([Y[i][h] for i in ix]) # D times the basis projector
            # alpha=(9-T)/18, visibility=(T-3)/6. W below is scaled by 36D.
            W=matrix(lambda i,j:36*R[i][j]-2*(-T+9)*D*I[i][j]-3*(T-3)*D*P[i][j])
            assert trace(W).zero() and inner(P,W).zero()
            L=mm(P,W);M=mm(W,P)
            row[l]=matrix(lambda i,j:8*W[i][j]-3*(L[i][j]+M[i][j]))
        rows.append(row)
    assert len(rows)==72
    for l in range(9):
        r=[t[l] for t in rows if l in t]
        assert len(r)==24
        assert all(sum(x[i][j] for x in r).zero() for i in ix for j in ix)
    print('72 triples, 24 occurrences per slot, polar orthogonality and row sum exact')
    return rows,(6*scale).real()
def bracket():
    lo=F(31,4);hi=F(194,25)
    for _ in range(150):
        t=(lo+hi)/2
        if t*(t-6)**2<24:lo=t
        else:hi=t
    assert lo*(lo-6)**2<24<hi*(hi-6)**2
    return lo,hi
lo,hi=bracket()
@lru_cache(None)
def interval(x):
    return tuple(sum(c*(b if c>0 else a)**j for j,c in enumerate(x)) for a,b in [(hi,lo),(lo,hi)])
def inertia(m):
    n=len(m);prev=1;positive=0
    for i in range(n):
        pivot=m[i][i]
        assert pivot
        positive+=int(pivot*prev>0)
        for j in range(i+1,n):
            for k in range(i+1,j+1):
                m[j][k],r=divmod(m[j][k]*pivot-m[j][i]*m[k][i],prev)
                assert r==0
        prev=pivot
    return positive,n-positive
def main():
    rows,d=polar_rows()
    s,t=interval(d);assert s>0
    N=10**6
    @lru_cache(None)
    def rounded(x):
        a,b=interval(x)
        l=min(a/s**2,a/t**2)
        h=max(b/s**2,b/t**2)
        y=round(N*l)
        assert y-1<=N*l<=N*h<=y+1
        return y
    g=[]
    for i,r in enumerate(rows):
        line=[]
        for j,u in enumerate(rows[:i+1]):
            val=sum((inner(r[a],u[a]) for a in r.keys() & u.keys()),A(0)).real()
            line.append(rounded(val)-820000*(i==j))
        g.append(line)
    count=inertia(g)
    print('rounded Gram minus 41/50 I, positive and negative eigenvalues',count)
    assert count==(55,17)
    assert F(41,50)-F(72,N)>F(81,100)
    assert 600*F(4,5)**2*F(9,2500)<2*F(81,100)*(1-F(9,2500))**2
    eps=F(1,270)
    assert 4*F(4,5)*eps/F(9,10)<(1-3*eps)/72
    print('PASS')
if __name__=='__main__':main()
