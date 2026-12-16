# Replay: python3 -I verify.py
# A = k^n (n idempotents, zero bracket) is a Frobenius Jacobi algebra with Euler-Casimir element 1.
# V = A (x) k^2 with x<|a = x a (componentwise), x<-a = L(x) * a, L = Jordan block, is a right Jacobi module
# that is not completely reducible. Checks axioms (8), (9), Lie-module axiom, on basis, exact integers.
import itertools
n=2; d=2*n
def vec(i,j): v=[0]*d; v[2*i+j]=1; return v        # e_i (x) f_j
def act(x,a):   # x <| a, a in k^n given as list
    return [x[k]*a[k//2] for k in range(d)]
def L(x):       # Jordan block on each copy: f_1 -> f_0
    y=[0]*d
    for i in range(n): y[2*i]=x[2*i+1]
    return y
def lie(x,a): return act(L(x),a)                 # x <- a
def mul(a,b): return [p*q for p,q in zip(a,b)]
one=[1]*n; zero=[0]*n
add=lambda *vs:[sum(t) for t in zip(*vs)]; neg=lambda v:[-c for c in v]
E=[[int(i==j) for j in range(n)] for i in range(n)]
X=[vec(i,j) for i in range(n) for j in range(2)]
for x in X:
    assert act(x,one)==x
    for a,b in itertools.product(E,repeat=2):
        assert act(act(x,a),b)==act(x,mul(a,b))                                   # right A-module
        assert lie(x,zero)==add(lie(lie(x,a),b),neg(lie(lie(x,b),a)))             # Lie module, [a,b]=0
        assert lie(x,mul(a,b))==add(act(lie(x,a),b),act(lie(x,b),a),neg(act(lie(x,one),mul(a,b))))   # (8)
        assert act(x,zero)==add(lie(act(x,a),b),neg(act(lie(x,b),a)),act(act(x,a),zero))            # (9), [1,b]=0
# not completely reducible: in the summand e_0 (x) k^2, the line k f_0 = ker L is a submodule; a complement
# would be a 1-dim L-invariant line not equal to k f_0, i.e. an eigenvector of L off ker L: none exists.
print('ALL CHECKS PASSED')
