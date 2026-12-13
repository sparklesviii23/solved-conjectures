"""Exact second variation and response certificate. Standard Python, no floating point."""
from math import isqrt
from pathlib import Path
from itertools import combinations
assert __debug__
S=10**36
YDEN=10**12
def up(n,d):return -((-n)//d)
class C:
    """Gaussian integer center and l1 error radius, in units 1/S."""
    __slots__=('a','b','r')
    def __init__(self,a,b=0,r=0):self.a=a;self.b=b;self.r=r
    def __neg__(x):return C(-x.a,-x.b,x.r)
    def bar(x):return C(x.a,-x.b,x.r)
    def real(x):return C(x.a,0,x.r)
    def imag(x):return C(x.b,0,x.r)
    def __add__(x,y):
        if type(y)==int:return C(x.a+y*S,x.b,x.r)
        return C(x.a+y.a,x.b+y.b,x.r+y.r)
    __radd__=__add__
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return -x+y
    def mag(x):return abs(x.a)+abs(x.b)
    def __mul__(x,y):
        if type(y)==int:return C(y*x.a,y*x.b,abs(y)*x.r)
        r=up(x.mag()*y.r+y.mag()*x.r+x.r*y.r,S)+2
        return C((x.a*y.a-x.b*y.b)//S,(x.b*y.a+x.a*y.b)//S,r)
    __rmul__=__mul__
    def __truediv__(x,y):
        if type(y)==int:
            assert y>0
            return C(x.a//y,x.b//y,up(x.r,y)+2)
        return x*y.bar()*(y*y.bar()).real().inv()
    def inv(x):
        assert x.b==0 and x.a>x.r
        lo=S*S//(x.a+x.r);hi=up(S*S,x.a-x.r)
        return C(lo,0,hi-lo)
    def sqrt(x):
        assert x.b==0 and x.a>x.r
        lo=isqrt((x.a-x.r)*S);hi=isqrt((x.a+x.r)*S)+1
        return C(lo,0,hi-lo)
    def check(x):assert x.mag()<=x.r and x.r*10**19<S,(x.a,x.b,x.r)
Z=C(0);O=C(S);ii=C(0,S)
def cubic():
    lo=7*S;hi=8*S
    while hi-lo>1:
        m=(lo+hi)//2
        if m*(m-6*S)**2<24*S**3:lo=m
        else:hi=m
    return C(lo,0,1)
T=cubic();tau=T.sqrt();eta=(T-3)/2;delta=(3*O/8).sqrt()
alpha=(9-T)/18
def dot(x,y):return sum((a.bar()*b for a,b in zip(x,y)),Z)
def mul(x,y):return sum((a*b for a,b in zip(x,y)),Z)
def tr(M):return list(zip(*M))
def prod(A,B):return [[mul(x,y) for y in tr(B)]for x in A]
def inv(A):
    def minor(i,j):
        a,b=[x for x in range(3) if x!=i]
        c,d=[x for x in range(3) if x!=j]
        return (-1)**(i+j)*(A[a][c]*A[b][d]-A[a][d]*A[b][c])
    B=[[minor(i,j)for j in range(3)]for i in range(3)]
    d=mul(A[0],B[0])
    return [[v/d for v in x]for x in tr(B)]
def rotate(x,i):return x[-i:]+x[:-i]
def make():
    w=(-O+ii*(3*O).sqrt())/2
    r=(2*O).sqrt().inv()
    for i in range(3):
        for z in [O,w,w*w]:
            yield rotate([Z,r,-r*z],i),[rotate([Z,-r*z.bar(),-r],i),rotate([-O,Z,Z],i)]
data=list(make())
v=[a for a,b in data];q=[b for a,b in data]
ix=range(3);labels=range(9);slots=range(36)
def indices(i):return range(4*i,4*i+4)
xx=[[(O if a<2 else ii)*x for x in q[i][a%2]]for i in labels for a in range(4)]
def basis(J):
    G=[[dot(v[i],v[j])for j in J]for i in J]
    H=[[tau*G[i][j]+delta*int(i==j) for j in ix]for i in ix]
    M=[[G[i][j]+eta*int(i==j) for j in ix]for i in ix]
    return tr(prod(tr([v[i] for i in J]),prod(M,inv(H))))
def skew():
    for i,j in combinations(ix,2):
        for z in [O,ii]:
            A=[[Z]*3 for _ in ix]
            A[i][j]=z;A[j][i]=-z.bar()
            yield A
K=list(skew())
def coords(z,h=None):
    a,b=z
    if h is None:
        c=a.bar()*b
        x=(a.bar()*a).real();y=(b.bar()*b).real()
        return [(x+y)/2-alpha,c.real(),c.imag(),(x-y)/2]
    s,t=h;c=s.bar()*b+a.bar()*t
    x=(a.bar()*s).real();y=(b.bar()*t).real()
    return [x+y,c.real(),c.imag(),x-y]
def dwgt(J,power):
    B=inv(tr([v[i] for i in J]))
    for k in slots:
        j=k//4
        # Derivative of 3 times the resolution weight at every label in J
        z=-8*sum((dot(v[i],xx[k])*dot(v[j],v[i])).real()for i in J)/3
        if j in J:z+=2*power*mul(B[J.index(j)],xx[k]).real()
        yield z
def gauge():
    W=[]
    for k in slots:
        a=v[k//4];b=xx[k]
        W.append([b[i]*a[j].bar()-a[i]*b[j].bar()for i in ix for j in ix])
    return [[dot(x,y).real()for y in W]for x in W]
def matrix(n,m):return [[Z]*m for j in range(n)]
def polar_data():
    triples=[]
    for J in combinations(labels,3):
        V=[v[i] for i in J]
        a,b,c=V
        x=dot(a,b)*dot(b,c)*dot(c,a)
        det=O/4+2*x.real()
        if det.a<S//8:det.check()
        else:
            (det-3*O/8).check();triples.append(J)
    assert len(triples)==72
    return triples
def local(J,power):
    U=basis(J)
    V=[v[i]for i in J]
    B=[[dot(a,b) for b in U]for a in V]
    for j in ix:
        (B[j][j]-tau/3).check()
    F=matrix(12,36);D=matrix(12,6);a0=[]
    w=list(dwgt(J,power))
    H=matrix(18,18)
    L=[k for i in J for k in indices(i)]
    VK=[prod(B,k)for k in K]
    ZK=[prod(tr(U),k)for k in K]
    for j,i in enumerate(J):
        b=B[j][j]
        z=[dot(e,U[j])for e in q[i]]
        c=coords(z)
        a0+=c
        # Cartesian derivatives in the moving two-dimensional frame
        t=[x for x in indices(i)]
        for h in range(4):
            F[4*j+h]=[c[h]*y for y in w]
        for k in t:
            dx=[-dot(e,xx[k])*b for e in q[i]]
            for h,y in enumerate(coords(z,dx)):F[4*j+h][k]+=y
        for k in range(6):
            dx=[dot(e,tr(ZK[k])[j])for e in q[i]]
            for h,y in enumerate(coords(z,dx)):D[4*j+h][k]=y
        # Coefficients of |<v_j(t),u_j(t)>|^2 / 2. Symmetrize at the end.
        X=[[dot(xx[k],y)for y in U]for k in t]
        u=[x[j]for x in X]+[Y[j][j] for Y in VK]
        keys=list(range(4*j,4*j+4))+list(range(12,18))
        for l,o in enumerate(keys):
            for m,p in enumerate(keys):
                e=u[l].bar()*u[m]
                if l==m and l<4:e-=b.bar()*b
                if m>=4:
                    W=2 if l<4 else 1
                    Y=X[l] if l<4 else VK[l-4][j]
                    e+=W*b.bar()*mul(Y,tr(K[m-4])[j])
                H[o][p]+=e.real()/2
        # w' times first variation. At each triple the summed K term is zero.
    for k in range(6):sum(D[4*j][k]for j in ix).check()
    c1=[(B[j][j].bar()*dot(xx[k],U[j])).real()for j in ix for k in indices(J[j])]
    return L,a0,F,D,H,w,c1

def pd(M,gap):
    # Positive definite lower bound, with gap as an integer in units 1/S.
    n=len(M)
    m=[[((M[i][j]+M[j][i])/2) for j in range(n)]for i in range(n)]
    A=[[x.a for x in row]for row in m]
    for i in range(n):A[i][i]-=sum(x.r for x in m[i])+gap
    for i in range(n):
        assert A[i][i]>0,(i,A[i][i])
        for j in range(i+1,n):
            for k in range(i+1,j+1):
                A[j][k]-=up(A[j][i]*A[k][i],A[i][i])
            A[j][j]-=n-i-1
def check(power,gain):
    print("power",power,flush=True)
    Y=[[C(int(t)*(S//YDEN))for t in s.split()]for s in Path(__file__).with_name('response%d.txt'%power).read_text().splitlines()]
    assert len(Y)==432 and all(len(r)==36 for r in Y)
    e=[int(i%4==0)for i in slots]
    D=matrix(36,432)
    F=matrix(36,36)
    A=matrix(36,36)
    a=[Z]*36
    for m,J in enumerate(polar_data()):
        y=Y[6*m:6*m+6]
        pd([[-dot(i,j)for j in y]for i in y],-25*S//16)
        L,a0,f,d,H,w,c1=local(J,power)
        for k,i in enumerate(L):
            a[i]+=a0[k]
            for j in slots:F[i][j]+=f[k][j]/24
            for j in range(6):D[i][6*m+j]=d[k][j]/24
        # Apply the sparse linear map (x_J,Y_J x) to the quadratic.
        Q=matrix(18,36)
        for k in range(18):
            for j,i in enumerate(L):Q[k][i]=H[k][j]
            for i in slots:Q[k][i]+=mul(H[k][12:],tr(y)[i])
        for j,i in enumerate(L):
            for k in slots:A[i][k]+=Q[j][k]+c1[j]*w[k]
        B=prod(tr(y),Q[12:])
        for i in slots:
            for j in slots:A[i][j]+=B[i][j]
    for x in a:x.check()
    for col in tr(F):sum(col[::4]).check()
    # These enclosure checks are diagnostics. The exact zero sums are established analytically.
    pd([[dot(x,y)+e[i]*e[j] for j,y in enumerate(D)]for i,x in enumerate(D)],S//400)
    print('PASS 72 triples, Jacobian gap 1/400 and local response norm 5/4',flush=True)
    YY=tr(Y)
    pd([[-dot(i,j) for i in YY] for j in YY],-16*S)
    err=max((dot(D[i],YY[j])+F[i][j]).mag()+(dot(D[i],YY[j])+F[i][j]).r for i in slots for j in slots)
    print('largest first-order residual upper bound',err,'/',S,flush=True)
    assert err*36*10**9<S
    W=gauge()
    pd([[A[i][j]/216+W[i][j] for j in slots]for i in slots],gain*S//1000)
    print('PASS total response norm 4, residual norm 1e-9, aligned quadratic gain',gain,'/1000')
if __name__=='__main__':
    for power,gain in [(1,3),(2,17),(4,46)]:check(power,gain)
