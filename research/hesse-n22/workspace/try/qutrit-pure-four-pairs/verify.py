"""Integer proof for a six-contact uniform cap obstruction."""
import json
from itertools import combinations_with_replacement
from pathlib import Path
from fractions import Fraction as Q
if not __debug__:
    raise RuntimeError("Run without -O")

def plus(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return (a[0],-a[1])
def scale(t,a):return (t*a[0],t*a[1])
def sq(a):return a[0]*a[0]+a[1]*a[1]
def mat(f):return [[f(i,j) for j in range(3)] for i in range(3)]
def diag(t,i,j):return (t if i==j else 0,0)
def checkpd(M,n=3):
    assert all(M[i][j]==conj(M[j][i]) for i in range(n) for j in range(n))
    a,b,c=[M[i][i][0] for i in range(3)]
    d,e,f=M[0][1],M[1][2],M[2][0]
    assert a>0 and a*b>sq(d)
    if n==3:
        assert a*b*c+2*mul(mul(d,e),f)[0]>a*sq(e)+b*sq(f)+c*sq(d)
def check(path):
    W,data=json.loads(path.read_text())
    assert len(W)==4 and all(len(w)==3 for w in W)
    assert all(type(z)==int for w in W for v in w for z in v)
    D=sum(sq(w[2]) for w in W)
    assert D>0
    M=mat(lambda i,j:diag(D,i,j))
    C=[]
    weights=[]
    for w in W:
        n=sum(sq(z) for z in w)
        assert n>0
        T=mat(lambda i,j:mul(w[i],conj(w[j])))
        M=mat(lambda i,j:sub(M[i][j],T[i][j]))
        C.append((n,mat(lambda i,j:sub(diag(n,i,j),T[i][j]))))
        weights.append(Q(n,D))
    assert all(M[i][2]==M[2][i]==(0,0) for i in range(3))
    checkpd(M,2)
    C.append((1,mat(lambda i,j:(int(i==j==2),0))))
    # The remaining rank-two block has two positive spectral weights.
    # Rule out the already certified small and large weight regimes here.
    G=mat(lambda i,j:sub(scale(260,M[i][j]),diag(D,i,j)))
    checkpd(G,2)
    assert max(weights)<Q(9,10) and min(weights)>Q(1,2)
    assert Q(M[0][0][0]+M[1][1][0],D)<Q(1,2)
    assert [tuple(x[0]) for x in data]==list(combinations_with_replacement(range(5),3))
    least=Q(1)
    for ids,t,Y,z in data:
        assert len(t)==len(z)==len(Y)==3 and all(len(row)==3 for row in Y)
        assert all(type(x)==int for x in t+z+[a for row in Y for v in row for a in v])
        assert min(t)>=0 and sum(t)>0
        Y=[[tuple(u) for u in row] for row in Y]
        for j,label in enumerate(ids):
            den,Z=C[label]
            checkpd(mat(lambda a,b:sub(scale(t[j],Z[a][b]),scale(den,plus(Y[a][b],diag(z[j],a,b))))))
        bound=Q(sum(Y[i][i][0] for i in range(3))+sum(z),sum(t))
        assert bound>Q(71,1000)
        least=min(least,bound)
    print("PASS rank-two residual, four regular contacts, two pure-cost contacts")
    print("PASS",len(data),"assignment multisets, minimum weighted lower bound",least)
    print("PASS no basis makes every unweighted column error at most 71/1000")
if __name__=="__main__":
    check(Path(__file__).with_name('proof.json'))
