"""Exact coefficient checks for the degree-seven example and the quadratic lift."""
from fractions import Fraction as Q
from itertools import permutations

def add(*polys):
    t = {}
    for p in polys:
        for i,v in p.items():
            t[i] = t.get(i,0)+v
    return {i:v for i,v in t.items() if v}
def const(n,v):
    return {(0,)*n:v} if v else {}
def var(n,k):
    return {tuple(int(i==k) for i in range(n)):1}
def mul(*polys):
    s=polys[0]
    for p in polys[1:]:
        t={}
        for i,u in s.items():
            for j,v in p.items():
                k=tuple(a+b for a,b in zip(i,j))
                t[k]=t.get(k,0)+u*v
        s=add(t)
    return s
def scale(c,p):
    return add({k:c*v for k,v in p.items()})
def diff(p,i):
    return {k[:i]+(k[i]-1,)+k[i+1:]:v*k[i] for k,v in p.items() if k[i]}
def apply(p,values):
    return sum(v*product(values[i]**a for i,a in enumerate(k)) for k,v in p.items())
def product(seq):
    a=1
    for b in seq:a*=b
    return a
def subst(p,values,n):
    return add(*(mul(const(n,v),*(values[i] for i,a in enumerate(k) for _ in range(a)))
                 for k,v in p.items()))
def determinant(A):
    if len(A)==1:return A[0][0]
    return add(*(scale((-1)**i,mul(v,determinant([r[:i]+r[i+1:] for r in A[1:]])))
                 for i,v in enumerate(A[0]) if v))
def jac(f):
    return [[diff(p,i) for i in range(len(f))] for p in f]

x,y,z=[var(3,i) for i in range(3)]
u=add(const(3,1),mul(x,y))
b=add(mul(u,z),scale(3,mul(y,y)))
A=add(mul(u,b),mul(y,y))
d=mul(x,z)
g=add(const(3,5),scale(-3,u),scale(-1,mul(x,d)))
f=[mul(u,A),add(y,scale(3,mul(x,A))),mul(x,g)]
assert determinant(jac(f))==const(3,-2)
assert [max(map(sum,p)) for p in f]==[7,6,4]
print("ordinary map degrees 7,6,4; determinant -2")

X,Y,Z,U,B,H,D,G=[var(8,i) for i in range(8)]
F=[mul(U,H),add(Y,scale(3,mul(X,H))),mul(X,G),
   add(U,const(8,-1),scale(-1,mul(X,Y))),
   add(B,scale(-1,mul(U,Z)),scale(-3,mul(Y,Y))),
   add(H,scale(-1,mul(U,B)),scale(-1,mul(Y,Y))),
   add(D,scale(-1,mul(X,Z))),
   add(G,const(8,-5),scale(3,U),mul(X,D))]
assert all(max(map(sum,p))<=2 for p in F)
v=[x,y,z,u,b,A,d,g]
assert [subst(p,v,3) for p in F]==f+[{}]*5
assert subst(determinant(jac(F)),v,3)==const(3,-2)
print("lift (8,2;3); slice determinant -2 and exact substitution verified")
for point in [(0,0,Q(-1,4)),(1,Q(-3,2),Q(13,2)),(-1,Q(3,2),Q(13,2))]:
    lift=[apply(p,point) for p in v]
    target=[apply(p,lift) for p in F]
    assert target==[Q(-1,4)]+[0]*7
    print(tuple(map(str,lift)),"->",tuple(map(str,target)))
