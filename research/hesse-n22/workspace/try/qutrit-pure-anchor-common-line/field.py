from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import lifted as L
from lifted import F,lcm,comb,lru_cache,bind,pairs,den,json
import envelope as E
from itertools import product
assert __debug__
@lru_cache(maxsize=1024)
def controls(x,y):
    # For each denominator-cleared shape, multiply by (1-t) or t.
    a,b=x.numerator,y.numerator
    m=lcm(x.denominator,y.denominator)
    u=a*(m//x.denominator);v=b*(m//y.denominator)
    H=lcm(*(comb(16,k)for k in range(17)))
    T=[]
    for j in range(17):
        row=[]
        for k in range(17):
            h=sum(comb(j,i)*comb(16-j,k-i)*v**i*u**(k-i)for i in range(k+1))
            row.append(h*(H//comb(16,k))*m**(16-k))
        T.append(row)
    shapes={p for A in L.design(1)for r in A for p in r[:2]}
    M=[{},{}]
    for f in shapes:
        W=[sum(a*b for a,b in zip(row,f))for row in T]
        M[0][f]=[z*(17-i)for i,z in enumerate(W)]+[0]
        M[1][f]=[0]+[z*(i+1)for i,z in enumerate(W)]
    return M,H*m**16*17
def corner(box):
    return product(box[:2],box[2:])
def controls2(box,P):
    x,y,a,b=box
    assert x<y and a<b
    U,s=controls(x,y);V,t=controls(a,b)
    N=den*s*t
    grid=[]
    for D in zip(*P):
        terms=[]
        for i,p in enumerate(D):
            for l,r,z in p:
                if z:terms.append((U[i//2][l],V[i%2][r],z))
        A=[[0]*18 for _ in range(18)]
        for f,g,h in terms:
            for i,c in enumerate(f):
                if not c:continue
                q=c*h;row=A[i]
                for j,d in enumerate(g):row[j]+=q*d
        grid.append([a for r in A for a in r])
    return zip(*grid),N
def safe(v,N):
    A=[[0]*19 for _ in range(19)]
    for (i,j),q in zip(pairs,v):A[i][j]=(q<<46)//N-19*(i==j)
    return E.positive(A)
def check(box,P):
    rows,N=controls2(box,P)
    return all(safe(row,N)for row in rows)
def children(box,k):
    assert k in (0,1)
    x=list(box);y=list(box)
    x[2*k+1]=y[2*k]=(x[2*k]+x[2*k+1])/2
    return tuple(x),tuple(y)
domain=(F(0),F(1,2),F(0),F(1,2))
def verify(name):
    data=json.loads(Path(name).read_text())
    sign=data['sign']
    assert sign in (-1,1)
    Z={}
    for a,b,c,d,z in data['nodes']:
        v=F(a,b),F(c,d)
        assert v not in Z
        E.check_z(z)
        Z[v]=bind(sign,z)
    seen=set()
    def descend(box,T):
        if T is None:
            rows=list(corner(box))
            seen.update(rows)
            assert check(box,[Z[r]for r in rows]),box
            return 1
        k,A,B=T
        x,y=children(box,k)
        return descend(x,A)+descend(y,B)
    n=descend(domain,data['tree'])
    assert seen==set(Z)
    print("sign",sign,"nodes",len(seen),"multipliers",len(seen)*len(L.dims))
    print("rectangles",n,"residual matrices",324*n,"squared norm margin",F(1,L.margin))
    print("PASS")
if __name__=="__main__":verify(sys.argv[1])
