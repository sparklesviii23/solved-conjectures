"""Validate the PE5 decision tree with exact symbolic qubit matrices."""
import sympy as S
rt=lambda k:S.sqrt(k)
I=S.I
sig=(S.Matrix([[0,1],[1,0]]),S.Matrix([[0,-I],[I,0]]),S.diag(1,-1))
Z=S.zeros(2)
clean=lambda a:a.applyfunc(S.simplify)
P=lambda t:(S.eye(2)+sum((u*v for u,v in zip(t,sig)),Z))/2
T=[S.Matrix(v)/rt(3) for v in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]]
B=[P(t/rt(2))/2 for t in T]
assert clean(sum(B,Z))==S.eye(2)
sing=S.Matrix([0,1,-1,0])/rt(2)
c=rt(2+rt(2))/2
s=rt(2-rt(2))/2
psi=[S.kronecker_product(S.eye(2),c*S.eye(2)-I*s*(2*P(t)-S.eye(2)))*sing for t in T]
effects=S.zeros(4); success=0; leafcount=0
for i,ti in enumerate(T):
    trine=Z
    for j,tj in enumerate(T):
        if j==i: continue
        x=3*tj.cross(ti)/(2*rt(2))
        A=S.Rational(2,3)*P(x); trine=trine+A
        L=[P(-ti.cross(x))/8,3*P(-tj.cross(x))/8]
        assert clean(sum(L,Z)-B[i])==Z
        for k,F in zip((i,j),L):
            V=S.kronecker_product(A,F)
            effects+=V
            val=S.simplify((psi[k].H*V*psi[k])[0])
            assert S.simplify(val/S.trace(V)-(1+1/rt(2))/4)==0
            success+=val/4
            leafcount+=1
    assert clean(trine)==S.eye(2)
assert clean(effects)==S.eye(4)
assert S.simplify(success-(1+1/rt(2))/4)==0
print(leafcount,"exact leaves; all POVM completeness identities and optimal success passed")
