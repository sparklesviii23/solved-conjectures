from pathlib import Path
import sys,json
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'qutrit-hesse-six-labels'))
from proof import *
from math import comb
assert __debug__
scale=10**14
S=tuple(i for i in labels if i not in (0,3,7))
J=[g for g in combinations(S,3)if not affine(g)]
assert len(J)==17
def rat(x):return A((F(x),0,0))
def sgn(x,allow=False):
    if allow and x.zero():return True
    return positive(x)
def unpack(v):
    assert isinstance(v,list) and len(v)==9 and all(type(z)==int for z in v)
    M=matrix(lambda i,j:A(0))
    for k,i in enumerate(ix):M[i][i]=A(v[k])
    for h,(i,j)in enumerate(combinations(ix,2)):
        M[i][j]=A(v[3+2*h])+(O+2*w)*v[4+2*h];M[j][i]=M[i][j].bar()
    return M
def weighted(M,c):return matrix(lambda i,j:M[i][j]*c)
def combine(M,N):return matrix(lambda i,j:M[i][j]+N[i][j])
def zero():return matrix(lambda i,j:A(0))
def check(M):
    assert all((M[i][j]-M[j][i].bar()).zero()for i in ix for j in ix)
    assert positive(M[0][0]) and positive(M[0][0]*M[1][1]-M[0][1]*M[1][0]) and positive(det(M))
def node(data):
    # All entries are stored in common integer units.
    assert len(data)==len(J)
    out={i:zero()for i in S}
    total=A(0)
    for g,v in zip(J,data):
        assert len(v)==3
        M=list(map(unpack,v))
        t=trace(M[0])
        total+=t
        for i,E0 in zip(g,M):
            check(E0)
            assert (trace(E0)-t).zero()
            out[i]=combine(out[i],E0)
        assert all((sum(q[i][j]for q in M)-t*I[i][j]).zero()for i in ix for j in ix)
    assert positive(total)
    # Normalize to total probability one, then multiply by the common polar denominator D.
    D=tables()[-1]
    return {i:weighted(M,D*rat(F(1,total.real()[0])))for i,M in out.items()}
@lru_cache(None)
def original():
    W=calc()
    perm=next(p for p in affine_maps()if image(base,p)==S)
    mats=tables()[2]
    out={i:zero()for i in S}
    for t,h in W.items():
        g=image(t,perm)
        for i in g:out[i]=combine(out[i],weighted(mats[g][i],A(h)))
    return out
def gap(M,p,i):
    a,b=divmod(i,3)
    h=(O,w,w*w)[b]
    # phase is 2 atan(sqrt(3)*p)
    U=rat(1+3*p*p)
    N=rat(1-3*p*p)+(O+2*w)*rat(2*p)
    x=twist([U,h*N,A(0)],a);y=twist([A(0),A(0),U],a)
    g=(-T+9)*rat(F(1,18))-rat(F(1,24)*p-F(1,15)*p*p)
    t=trace(M)
    L=matrix(lambda i,j:g*t*I[i][j]-M[i][j])
    def f(u,v):return sum(u[k].bar()*L[k][l]*v[l]for k in ix for l in ix)
    return (f(x,x),f(x,y),f(y,y))
def psd(v):
    a,b,c=v
    return sgn(a,True)and sgn(c,True)and sgn(a*c-b*b.bar(),True)
@lru_cache(None)
def transform(n):
    # Bernstein coefficients at degree n from n+1 equally spaced point values.
    H=[[F(comb(n,k)*j**k*(n-j)**(n-k),n**n)for k in range(n+1)]+
       [F(int(j==k))for k in range(n+1)]for j in range(n+1)]
    for i in range(n+1):
        a=H[i][i];assert a
        H[i]=[x/a for x in H[i]]
        for j in range(n+1):
            if i==j:continue
            u=H[j][i];H[j]=[x-u*y for x,y in zip(H[j],H[i])]
    assert all(r[j]==int(i==j)for i,r in enumerate(H)for j in range(n+1))
    return [[rat(v)for v in r[n+1:]]for r in H]
def controls(a,b,X,Y,i):
    assert a<b
    vals=[]
    for j in range(8):
        s=F(j,7);p=a+s*(b-a)
        M=combine(weighted(X[i],rat(1-s)),weighted(Y[i],rat(s)))
        vals.append(gap(M,p,i))
    for T0 in transform(7):
        yield tuple(sum(q*w for q,w in zip(T0,L))for L in zip(*vals))
def edge(a,b,X,Y):
    return all(psd(v)for i in S for v in controls(a,b,X,Y,i))
stop=F(51,500)
def verify(file):
    data=json.loads(Path(file).read_text())
    X=original();a=F(0)
    assert all(x.zero()for i in S for x in gap(X[i],a,i))
    for l,h,U in data:
        assert type(l)==type(h)==int
        b=F(l,h)
        Y=node(U)
        assert edge(a,b,X,Y),(a,b)
        X=Y;a=b
    assert a==stop
    # tan(pi/18) < sqrt(3)*stop by the tangent triple-angle formula.
    assert stop>0 and 1-9*stop**2>0 and 3*(3*stop-3*stop**3)>1-9*stop**2
    assert F(1,8)>2*stop/5
    print("six labels",S,"ternary assignments",len(J),"segments",len(data))
    print("positive effects",len(data)*len(J)*3,"degree-seven matrix controls",len(data)*len(S)*8)
    print("gain p/8-p^2/5 on [0,51/500]")
    print("PASS")
if __name__=="__main__":verify(sys.argv[1])
