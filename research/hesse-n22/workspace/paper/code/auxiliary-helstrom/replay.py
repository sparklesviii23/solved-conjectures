"""Fixed-point complex matrix balls. Radii are upper bounds in spectral norm."""
from fractions import Fraction as F
from itertools import permutations
from math import ceil
import gzip,json

D=10**15
def up(x):return -(-x//D)
def plus(z,y):return z[0]+y[0],z[1]+y[1]
def prod(z,y):return z[0]*y[0]-z[1]*y[1],z[0]*y[1]+z[1]*y[0]
def dot(a,b):
    x=y=0
    for (r,i),(s,j) in zip(a,b):x+=r*s-i*j;y+=r*j+i*s
    return x,y
class Ball:
    def __init__(self,m,e=0):
        self.m=m;self.e=e
        sums=lambda a:max(sum(abs(x)+abs(y) for x,y in row) for row in a)
        self.n=max(sums(m),sums(zip(*m))) if m else 0
    def adj(self):return Ball([[(x,-y) for x,y in row] for row in zip(*self.m)],self.e)
    def __add__(self,b):
        return Ball([[plus(z,y) for z,y in zip(a,c)] for a,c in zip(self.m,b.m)],self.e+b.e)
    def __sub__(self,b):
        return Ball([[(x-u,y-v) for (x,y),(u,v) in zip(a,c)] for a,c in zip(self.m,b.m)],self.e+b.e)
    def __matmul__(self,b):
        cols=list(zip(*b.m));out=[[(x//D,y//D) for x,y in (dot(row,col) for col in cols)] for row in self.m]
        e=up(self.n*b.e+self.e*(b.n+b.e))+2*max(len(out),len(cols))
        return Ball(out,e)
    def scale(self,k):return self.scalar(int(k*D//1),int(k*D//1!=k*D))
    def scalar(self,k,err):
        return Ball([[(x*k//D,y*k//D) for x,y in row] for row in self.m],
                    up((self.n+self.e)*err+abs(k)*self.e)+2*len(self.m))
    def tr(self):
        return sum(row[j][0] for j,row in enumerate(self.m)),len(self.m)*self.e
    def magnitude(self):return self.n+self.e

def eye(d):return Ball([[(D*int(i==j),0) for j in range(d)] for i in range(d)])
def summ(xs):
    x,*rest=xs
    for y in rest:x=x+y
    return x
def pd(K):
    M=K.m
    assert all(M[i][j][0]==M[j][i][0] and M[i][j][1]==-M[j][i][1] for i in range(len(M)) for j in range(len(M)))
    for n in range(1,len(M)+1):
        z=0
        for p in permutations(range(n)):
            h=(1,0)
            for i,j in enumerate(p):h=prod(h,M[i][j])
            z+=(-1)**sum(j>k for i,j in enumerate(p) for k in p[i+1:])*h[0]
        assert z>0
def hermitian(K):
    n=len(K.m);m=[[(0,0)]*n for _ in range(n)]
    for i in range(n):
        m[i][i]=(K.m[i][i][0],0)
        for j in range(i):
            x,y=K.m[i][j];a,b=K.m[j][i]
            m[i][j]=((x+a)//2,(y-b)//2)
            m[j][i]=(m[i][j][0],-m[i][j][1])
    return Ball(m)
def invroot(S,K):
    K=hermitian(K)
    I=eye(len(S.m));pd(K)
    e=(K@S@K-I).magnitude()
    assert e<D//100
    return Ball(K.m,up(2*e*K.n))
def normalized(xs):
    W=invroot(summ(xs),eye(len(xs[0].m)))
    return [W@x@W for x in xs]
def outer(v):return v@v.adj()
def projector(E):
    s,e=E.tr();assert s>2*e>0
    return E.scalar(D*D//s,1+(D*D*e+s*(s-e)-1)//(s*(s-e)))
def interval(tr):
    a,e=tr;return F(a-e,D),F(a+e,D)
def test(row,d):
    I=eye(d);n=len(row['f'])
    f=[Ball([[r] for r in v]) for v in row['f']]
    W=invroot(summ([outer(v) for v in f]),I)
    f=[W@v for v in f];E=[outer(v) for v in f];P=list(map(projector,E));Q=[I-x for x in P]
    A=[outer(q@Ball(z)) for q,z in zip(Q,row['cost_factors'])];s=[x.tr() for x in A]
    assert all(a>e for a,e in s)
    w=F('0.67058554076') if d==4 else F('0.816496580927726032')
    # The implemented qutrit w is sqrt(2/3); cover rounding in each product.
    wi=int(w*D); we=2
    def anti(i,X,v):
        q=Q[i];t=(1-v)/d;score=I.scalar(*s[i]).scale(t)
        val,err=score.tr();low=F(val-err,d*D)
        for a,z,st in zip(A,X,s):
            B=q@a@q
            V=q@z@q;mu=V.tr()
            Y=(q.scalar(*mu)-V).scale(F(1,d-2))
            M=Y.scalar(wi,we)+q.scalar(*mu).scalar((D-wi)//(d-1),we)
            term=((I.scalar(*st).scale(t)-a)@M).tr()
            low+=interval(term)[0]
        return low
    weighted=[a.scalar(*e.tr()) for a,e in zip(A,E)]
    K=invroot(summ(weighted),Ball(row['K']))
    X=[K@a@K for a in weighted]
    assert anti(row['white_pivot'],X,F('.45414' if d==3 else '.29675'))>0,row['name']
    stronger=F('.55903' if d==3 else '.38413')
    if 'Rcert' in row:
        Us,diags,root,pivot=row['Rcert'];R=[]
        for a,raw,vals in zip(A,Us,diags):
            Z=Ball(raw);U=Z@invroot(Z.adj()@Z,I)
            diag=Ball([[(v*int(j==k),0) for k in range(d)] for j,v in enumerate(vals)])
            residual=(a-U@diag@U.adj()).magnitude();gap=vals[-1]-vals[-2]
            assert gap>4*residual and vals==sorted(vals)
            column=Ball([[r[-1]] for r in U.m],U.e);rp=outer(column)
            R.append(Ball(rp.m,rp.e+(D*residual+gap-residual-1)//(gap-residual)))
        scaled=[rp.scalar(*e.tr()) for rp,e in zip(R,E)]
        K2=invroot(summ(scaled),Ball(root))
        assert anti(pivot,[K2@rp@K2 for rp in scaled],stronger)>0
    else:assert anti(row['white_pivot'],X,stronger)>0
    trial=F('.72049' if d==3 else '.49021')
    if row['aux']=='white':assert anti(row['white_pivot'],X,trial)>0
    elif len(row['aux'])==4:
        i,j,k,z=row['aux'];F0=hermitian(Ball(z))
        # Orthogonal spectral clipping makes an exact binary effect.
        e=(F0@F0-F0).magnitude();assert e<D//100
        F0=Ball(F0.m,2*e)
        xs=[I.scale(0) for _ in A];xs[j]=F0;xs[k]=I-F0
        assert anti(i,xs,trial)>0,row['name']
    else:
        i,z=row['aux'];xs=normalized([outer(Ball(y)) for y in z])
        assert anti(i,xs,trial)>0
    ix,ids,raw=row['polar']
    T=Ball([list(a) for a in zip(*[[x[0] for x in f[j].m] for j in ix])],sum(f[j].e for j in ix))
    U=T@invroot(T.adj()@T,Ball(raw))
    trial=F('.76744' if d==3 else '.77342')
    sc=F(0)
    for k,j in enumerate(ids):
        u=Ball([[r[k]] for r in U.m],U.e)
        sc+=(1-trial)*interval(s[j])[0]/d-interval((u.adj()@A[j]@u).tr())[1]
    assert sc>0,row['name']
def verify(z):
    for d,n in ((3,96),(4,108)):
        rows=json.loads(gzip.decompress(z.read(f'cert{d}.json.gz')))
        assert len(rows)==n
        for row in rows:test(row,d)
        print('Exact auxiliary, whitened, and portfolio lower checks:',d,n)
