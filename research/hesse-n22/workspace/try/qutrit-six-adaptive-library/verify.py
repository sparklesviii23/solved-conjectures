"""Verify integer neighborhoods from proof.gz. Python 3.10+ standard library only."""
import gzip,json,sys
from pathlib import Path
if not __debug__:raise ValueError("assertions required")
idx=range(3)
def gaussian(a):
    assert isinstance(a,list) and len(a)==2 and all(type(z)==int for z in a)
    return tuple(a)
def add(*t):return (sum(a[0] for a in t),sum(a[1] for a in t))
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return a[0],-a[1]
def real(a):
    assert a[1]==0
    return a[0]
def sq(a):return a[0]**2+a[1]**2
def mat(fn):return tuple(tuple(fn(i,j) for j in idx) for i in idx)
def checkmat(t):
    assert type(t)==list and len(t)==3 and all(type(y)==list and len(y)==3 for y in t)
    return mat(lambda i,j:gaussian(t[i][j]))
def eye(n):return mat(lambda i,j:(n if i==j else 0,0))
def mm(a,b):return mat(lambda i,j:add(*(mul(a[i][k],b[k][j]) for k in idx)))
def star(a):return mat(lambda i,j:conj(a[j][i]))
def tr(a):return sum(real(a[i][i]) for i in idx)
def scale(a,n):return mat(lambda i,j:(n*a[i][j][0],n*a[i][j][1]))
def lin(*args):
    terms=[scale(a,n) for n,a in args]
    return mat(lambda i,j:add(*(a[i][j] for a in terms)))
def outer(y):return mat(lambda i,j:mul(y[i],conj(y[j])))
def col(y,l):return tuple(y[i][l] for i in idx)
def cof(a):
    def item(i,j):
        x,y=(i+1)%3,(i+2)%3
        u,v=(j+1)%3,(j+2)%3
        w=mul(a[x][v],a[y][u])
        return conj(add(mul(a[x][u],a[y][v]),(-w[0],-w[1])))
    return mat(item)
def pd(A):
    assert A==star(A)
    assert real(A[0][0])>0
    assert real(A[0][0])*real(A[1][1])>sq(A[0][1])
    v=cof(A)
    assert real(add(*(mul(A[0][j],conj(v[0][j])) for j in idx)))>0
def effects(Y):
    U=star(Y)
    B,L=mm(Y,U),mm(U,Y)
    b=tr(B)
    H=lin((3,B),(-b,eye(1)))
    G=lin((3,L),(-b,eye(1)))
    HH,GG=mm(H,H),mm(G,G)
    tau=tr(HH)
    assert tau==tr(GG) and b>0
    Z=cof(Y)
    out=[]
    for i in idx:
        R=lin((63*b,outer(col(Y,i))),(189,outer(col(Z,i))),
            (8*tau-7*real(GG[i][i]),eye(1)),(-7,HH),(2*real(G[i][i]),H))
        assert R==star(R)
        out.append(R)
    b=tr(out[0])
    assert b>0 and all(tr(R)==b for R in out) and lin(*[(1,R) for R in out])==eye(b)
    return out
def one(record):
    name,rays,terms,cert=record
    assert isinstance(name,str) and len(rays)==len(cert)==6
    out=[eye(0) for _ in rays]
    for labels,Y,w in terms:
        assert type(w)==int and w>0 and len(labels)==3
        for i,E in zip(labels,effects(checkmat(Y))):
            assert type(i)==int and i in range(6)
            out[i]=lin((1,out[i]),(w,E))
    radii=[]
    for v,E,(radius,l) in zip(rays,out,cert):
        assert len(v)==3 and type(l)==type(radius)==int and l>0 and 0<radius<10**7
        a=tuple(gaussian(z) for z in v)
        b=sum(sq(z) for z in a)
        t=tr(E)
        assert b>0 and t>0
        # Test (20687/300000 - lambda radius^2)I + lambda P - E/tr(E).
        x,y=10**14,10**10
        pd(lin(((20687*x*y-300000*l*radius**2)*t*b,eye(1)),
               (300000*x*l*t,outer(a)),(-300000*x*y*b,E)))
        radii.append(radius)
    return name,len(terms),min(radii),tuple(radii)
def main(path):
    data=json.loads(gzip.decompress(Path(path).read_bytes()))
    assert len(data)==33
    results=[one(r) for r in data]
    assert len(set(q[0] for q in results))==33
    print('radii in units of 1/10000000')
    for row in results:print(*row)
    low=min(row[2] for row in results)
    print('centers',len(results),'total assignments',sum(row[1] for row in results),'minimum radius',low)
    assert low>=34193
    print('PASS')
if __name__=='__main__':main(sys.argv[1] if len(sys.argv)>1 else 'proof.gz')
