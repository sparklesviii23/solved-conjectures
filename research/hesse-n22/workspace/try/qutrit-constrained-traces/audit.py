"""Independent exact tests for the trace-ratio certificate."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import proof as C
from verify import normal,G,P,det,one,outer
from fractions import Fraction as F
from itertools import permutations
from math import comb
from copy import deepcopy
assert __debug__
def contraction(U,i,j):
    return U.c*G[i,j]+sum((G[i,a]*v*G[b,j] for (a,b),v in U.B.items()),P())
for i,j in G:
    for k,l in G:
        assert contraction(normal(i,j),k,l)==(det if (k,l)==(i,j) else P())
print('81 symbolic contractions of normal generators passed')

def mm(U,V):
    return C.A(U.c*V.c)+C.A(0,{k:b*U.c for k,b in V.B.items()})+C.A(0,{k:b*V.c for k,b in U.B.items()})+sum((outer(i,j)*(a*b*G[k,h]) for (i,k),a in U.B.items() for (h,j),b in V.B.items()),C.A())
I,X,Y,Z=C.I,C.X,C.Y,C.Z
L=Z*3-I;Q=I-X
products=mm(X,Y),mm(Y,X)
h=[mm(U,L).tr()*2 for U in (X,Y)]+[mm(products[0]+products[1],L).tr()]
terms=[U*t for U in [I,Y] for t in h]+[L*2,mm(Y,L)+mm(L,Y),mm(products[1],L)+mm(L,products[0])]
rr=mm(X,Y).tr()*2-1
T=[]
for k in range(3):T.extend(terms);terms=[x*rr for x in terms]
terms=[I*6,Y*6]
for k in range(4):T.extend(terms);terms=[x*rr for x in terms]
for k,x in enumerate(T):
    y=mm(Q,mm(C.ordered([int(i==k) for i in range(35)])-x,Q))
    assert y.bound()==0
print('35 ordered terms agree symbolically on the orthogonal complement')

def dot(a,b):return sum(u*v for u,v in zip(a,b))
def mat(a,b):return [[dot(row,col) for col in zip(*b)] for row in a]
def lin(*args):return [[sum(s*U[i][j] for s,U in args) for j in range(3)] for i in range(3)]
def tr(U):return sum(U[i][i] for i in range(3))
def ray(u):return [[F(x*y,dot(u,u)) for y in u] for x in u]
Id=[[F(i==j) for j in range(3)] for i in range(3)]
A=[];R=[];p=[]
for k,b in enumerate([(3,-4,2),(4,1,1),(3,-1,2)]):
    W=lin((1,Id),(-2,ray(b)))
    for i in range(3):
        R.append(ray(W[i]));p.append(F([1,4,7][k],36))
        A.append(lin((i+1,ray(W[(i+1)%3])),(k+1,ray(W[(i+2)%3]))))
assert lin(*zip(p,R))==lin((F(1,3),Id))
for i,j in permutations(range(9),2):
    X,Y,H=R[i],R[j],A[i]
    assert mat(H,X)==lin((0,Id))
    x=tr(mat(X,Y));r=2*x-1;y=tr(mat(H,Y))/tr(H)
    v=[F(0)]*35
    for k in range(9):
        if k in (i,j):continue
        L=lin((1,R[k]),(-F(1,3),Id))
        h=[tr(mat(U,L)) for U in (X,Y,mat(X,Y))]
        w=h+[z*y for z in h]+[tr(mat(H,U))/tr(H) for U in (L,mat(Y,L),mat(mat(Y,X),L))]
        o=[a*r**b for b in range(3) for a in w]+[a*r**b for b in range(4) for a in (1,y)]
        v=[a+p[k]*b for a,b in zip(v,o)]
    for j0,w in enumerate(v):
        assert C.directed([int(k==j0) for k in range(35)],p[i],p[j],x,y)==w
print('2520 ordered-pair coefficients checked on an unequal-weight rational frame')

for d in (3,4):
    for k in range(d+1):
        poly=C.power([F(i)**k for i in range(d+1)])
        assert poly==[int(j==k) for j in range(d+1)]
        for a,b in [(F(0),F(1)),(F(7,29),F(7,12)),(F(3,8),F(3,8))]:
            z=C.bern(poly,a,b)
            for i in range(6):
                u=F(i,5)
                e=sum(v*comb(d,j)*u**j*(1-u)**(d-j) for j,v in enumerate(z))
                if i==0 and a:scale=e/a**k
                if i==5 and not a:scale=e/b**k
                if a:assert e==scale*(a+(b-a)*u)**k and scale>0
                else:assert z[-1]>0 and e==z[-1]*u**k
assert C.positive([4,-1,4])==2
def reject(f):
    try:f()
    except (AssertionError,StopIteration):return
    raise AssertionError('damaged data accepted')
reject(lambda:C.positive([1,1,-100,1,1]))
print('exact power, Bernstein and subdivision tests passed')
def mutations(data):
    q=deepcopy(data)
    q['gram'][0]=-1
    reject(lambda:C.check(q,verbose=False))
    q=deepcopy(data)
    q['t'][27]+=q['scale']
    reject(lambda:C.check(q,verbose=False))
    q=deepcopy(data)
    q['gram'].pop()
    reject(lambda:C.check(q,verbose=False))
    abc=data['abc'];R=F(data['R'])
    def test(a,mu,delta):
        return C.table(data['N'],R,data['t'],a,mu,delta)
    reject(lambda:test(abc,1,1))
    reject(lambda:test(abc,0,10**18))
    b=deepcopy(abc);b[0][0]+=10**18
    reject(lambda:test(b,data['mu'],data['delta']))
    print('rejected six changes to Gram, polynomial and row data')
if __name__=='__main__':mutations(C.load(C.ROOT/sys.argv[1]))
