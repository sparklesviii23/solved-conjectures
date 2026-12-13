from fractions import Fraction as F
from itertools import permutations
r=range(3)
def mat(f): return [[f(i,j) for j in r] for i in r]
I=mat(lambda i,j:F(i==j))
def tr(A): return sum(A[i][i] for i in r)
def add(*args): return mat(lambda i,j:sum(A[i][j] for A in args))
def scale(c,A): return mat(lambda i,j:c*A[i][j])
def sub(A,B): return add(A,scale(-1,B))
def mul(A,B): return mat(lambda i,j:sum(A[i][k]*B[k][j] for k in r))
def dot(A,B): return tr(mul(A,B))
def outer(a,b): return mat(lambda i,j:a[i]*b[j])
def adj(A):
    B=mul(A,A)
    return add(B,scale(-tr(A),A),scale((tr(A)**2-tr(B))/F(2),I))
def sharp(A): return sub(scale(tr(A),I),A)
def mixed(A,B): return sub(adj(add(A,B)),add(adj(A),adj(B)))
def det(A): return dot(A,adj(A))/F(3)
def rot(A,k): return mat(lambda i,j:A[i-k][j-k])
def cyc(v): return mat(lambda i,j:v[j-i])
def product(L,J,K,X):
    a=dot(add(L,sharp(K)),X)
    b=dot(add(L,sharp(J)),X)
    return a+b,a*b+tr(X)*dot(adj(sub(J,K)),X)
def check(L,J,K,X):
    T=sharp(add(J,K))
    R=add(adj(J),adj(K))
    W=add(mixed(J,K),mixed(L,T),mixed(I,R))
    Q=sharp(X)
    s,p=product(L,J,K,X)
    assert p==dot(W,adj(X))+dot(L,X)**2+dot(mul(L,X),mul(T,X))+dot(mul(J,Q),mul(K,Q))+dot(R,mul(X,X))
    H=add(I,X)
    shifts=[F(1),F(-2),1-tr(H)]
    assert (s,p)==product(*(add(A,H,scale(t,I)) for A,t in zip((L,J,K),shifts)),X)
lo,hi=F(793,1000),F(79313,100000)
def poly(v):
    c=(6*v-1)/4
    return 8*c**3-6*c-1
assert poly(lo)<0<poly(hi)
v=[F(x,19) for x in (17,6,6)]
e=[F(x,19) for x in (-12,17,17)]
f=[0,1,-1]
A=scale(F(1,40),add(scale(12,outer(e,e)),scale(8,outer(f,f)),scale(7,add(outer(e,f),outer(f,e)))))
assert tr(A)==1 and mul(A,outer(v,v))==scale(0,I) and 12*8>7**2
cost=[rot(A,k) for k in r]
C=[sub(B,scale((1-lo)/3,I)) for B in cost]
bases=[I,[v]+[[(a+t*b)/2 for a,b in zip(e,f)] for t in (1,-1)]]
bases.extend([rot(bases[1],k) for k in (1,2)])
results=[]
for B in bases:
    assert mul(B,list(zip(*B)))==I
    for u in B:
        for i,j,k in permutations(r):
            results.append(product(C[i],C[j],C[k],outer(u,u)))
assert all(s>0 and p>0 for s,p in results)
print('pivots x assignments',len(results),'min sum',min(s for s,p in results),'min product',min(p for s,p in results))
for i,j,k in permutations(r):
    M=add(scale(lo,I),sub(cost[i],cost[j]))
    assert min(M[0][0],adj(M)[2][2],det(M))>0
    check(C[i],C[j],C[k],sub(cost[k],scale(2,cost[i])))
print('binary, constant, expansion and scalar shifts passed')
S=scale(F(1,10),cyc(f))
B=sub(I,S)
U=scale(1/det(B),mul(adj(B),add(I,S)))
assert mul(U,list(zip(*U)))==I
loss=sum(dot(D,outer(u,u)) for D,u in zip(cost,U))-(1-hi)
assert loss<0
print('rotated basis first row',*[str(x) for x in U[0]],'upper score',loss)
