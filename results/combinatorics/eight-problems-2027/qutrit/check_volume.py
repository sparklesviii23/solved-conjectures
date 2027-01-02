"""Quartic identities for two partial-transpose moments and exact scalar replay.
All calculations in integers except the small univariate Bernstein tests.
Run with python3 -IS check_volume.py.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product, permutations, combinations_with_replacement
from math import comb, factorial, prod

if not __debug__:
    raise RuntimeError("Enable assertions")

ix = range(3)
pairs = list(combinations_with_replacement(ix, 2))


def variables():
    # Coordinates of X_(ij,kl) with no simultaneous 2 among ij and kl.
    identifiers = [(p,q) for p,q in product(pairs,repeat=2) if 2 not in p or 2 not in q]
    assert len(identifiers) == 27
    index = {x:i for i,x in enumerate(identifiers)}
    conjugate = [index[q,p] for p,q in identifiers]
    matrix = {}
    for p,q in product(pairs,repeat=2):
        if (p,q) in index:
            matrix[p,q] = {index[p,q]:1}
        else:
            i,j = p[0],q[0]
            m = defaultdict(int)
            for k in range(2):
                key = tuple(sorted((i,k))),tuple(sorted((j,k)))
                for a,c in matrix[key].items():
                    m[a] -= c
            matrix[p,q] = dict(m)
    U = {}
    for i,j,k,l in product(ix,repeat=4):
        U[i,j,k,l] = matrix[tuple(sorted((i,j))),tuple(sorted((k,l)))]
    for i,k in product(ix,repeat=2):
        assert not any(sum(U[i,j,k,j].get(a,0) for j in ix) for a in range(27))
    return U,conjugate


def accumulate(dest, x, y, factor=1):
    for i,a in x.items():
        for j,b in y.items():
            dest[tuple(sorted((i,j)))] += a*b*factor


def matrix_product(X):
    result = {}
    for i,j,k,l in product(ix,repeat=4):
        val = defaultdict(int)
        for a,b in product(ix,repeat=2):
            accumulate(val,X[i,j,a,b],X[a,b,k,l])
        result[i,j,k,l] = val
    return result


def pt(X):
    return {(i,l,k,j):v for (i,j,k,l),v in X.items()}


def sym(X):
    # Four times compression by P = (I+swap)/2.
    result = {}
    for i,j,k,l in X:
        val = defaultdict(int)
        for a,b in ((i,j),(j,i)):
            for c,d in ((k,l),(l,k)):
                for key,v in X[a,b,c,d].items():
                    val[key] += v
        result[i,j,k,l] = val
    return result


def contractions(X):
    R = defaultdict(lambda:defaultdict(int))
    T = defaultdict(int)
    for (i,j,k,l),m in X.items():
        if j==l:
            for a,x in m.items():
                R[i,k][a] += x
                if i==k:
                    T[a] += x
    return R,T


def pair(X,Y):
    value = defaultdict(int)
    R,T = contractions(X)
    S,W = contractions(Y)
    for (i,j,k,l),p in X.items():
        accumulate(value,p,Y[k,l,i,j],10)
    for (i,j),p in R.items():
        accumulate(value,p,S[j,i],-8)
    accumulate(value,T,W)
    return value


def harmonic(X,conj):
    # Coefficients of 6 times the harmonic component, at monomial s^a t_c.
    D = defaultdict(lambda: defaultdict(int))
    for i,j,k in permutations(ix):
        sign = 1 if (j-i)%3==1 else -1
        for b,c,d,e,l in product(ix,repeat=5):
            a = tuple((i,b,d,e).count(z) for z in ix)
            u,v = X[l,b,j,c],X[d,e,k,l]
            accumulate(D[a,c],u,v,6*sign)
            for z in ix:
                h = list(a)
                h[c] -= 1
                h[z] += 1
                if a[c]:
                    accumulate(D[tuple(h),z],u,v,-a[c]*sign)
    out = defaultdict(int)
    for (a,c),poly in D.items():
        star = {tuple(sorted((conj[i],conj[j]))):v for (i,j),v in poly.items()}
        accumulate(out,poly,star,prod(factorial(i) for i in a))
    return out


def identities():
    X,conj = variables()
    X2 = matrix_product(X)
    R,T = contractions(X2)
    M,W = defaultdict(int),defaultdict(int)
    accumulate(M,T,T)
    for (i,j),poly in R.items():
        accumulate(W,poly,R[j,i],3)
    A,B = sym(X2),sym(pt(matrix_product(pt(X))))
    a,b,c = pair(A,A),pair(B,B),pair(A,B)
    J = harmonic(X,conj)
    # a,b,c have denominator 160. W-M represents three times the
    # square norm of the traceless component of the partial trace.
    # Flatten the two sorted pairs in each product.
    def flat(d):
        out = defaultdict(int)
        for (x,y),z in d.items():
            out[tuple(sorted(x+y))] += z
        return out
    a,b,c,M,W,J = map(flat,(a,b,c,M,W,J))
    for x in combinations_with_replacement(range(27),4):
        assert 27*(a[x]+4*b[x]) == 2880*M[x]+3456*(W[x]-M[x])-20*J[x]
        assert a[x]+4*c[x] == -128*(W[x]-M[x])
    print("Both quartic identities passed at all 27,405 monomials.")



def tests(t,b):
    m = F(24,5)+20*t*t
    x,y = F(3,5)+4*t, F(3,5)-t
    p,q = x**3+4*y**3-3, x**4+4*y**4+3
    L = 3*m-10-(b-1)*p
    U = (2-b)*m*m/3+(b*b+2*b-4)*(q-m*m/8)
    return L,L*L-m*U


def check_interval(a,b,beta):
    # tests have degree <= 6. Interpolate at j/6 by forward differences.
    assert 1<beta<2 and beta**2+2*beta-4>=0
    for values in zip(*(tests(a+(b-a)*j/6,beta) for j in range(7))):
        coeff = [F(0)]*7
        basis = [F(1)]
        for k in range(7):
            for i,z in enumerate(basis):
                coeff[i] += values[0]*z
            values = [y-x for x,y in zip(values,values[1:])]
            basis = [(6*x-k*y)/(k+1) for x,y in zip([0]+basis,basis+[0])]
        # Power to Bernstein conversion.
        for j in range(7):
            assert sum(coeff[i]*F(comb(j,i),comb(6,i)) for i in range(j+1))>0


def scalar():
    cut=F(176,1000)
    check_interval(F(0),cut,F(138,100))
    check_interval(cut,F(1,3),F(12361,10000))
    assert F(24,5)+F(20,9)>7 and 5*7**2>24*10
    print("Both scalar intervals passed. Volume ratio exceeds 41/96.")


if __name__=="__main__":
    identities()
    scalar()
