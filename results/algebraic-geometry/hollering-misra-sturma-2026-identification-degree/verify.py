"""Exact checks for the four-group construction. No external packages."""
from itertools import product
from collections import Counter

p = 101
roots = [r for r in range(p) if (r*r+r-1) % p == 0]
assert len(roots) == 2

def rank(matrix):
    basis = {}
    for row in matrix:
        for i in sorted(row):
            # In this check we use dense elimination below to include fill-in.
            assert 0 <= i < len(matrix)
    for row in matrix:
        v = [row.get(j,0) % p for j in range(len(matrix))]
        for i, t in enumerate(v):
            if t:
                if i not in basis:
                    inv = pow(t,-1,p)
                    basis[i] = [(x*inv)%p for x in v]
                    break
                v = [(x-t*y)%p for x,y in zip(v,basis[i])]
    return len(basis)

def systems(g):
    rows = range(1,g+1)
    terms = []
    variables = {}
    for a,i,j in product(range(4),rows,rows):
        lm, rm = [], []
        for k in range(i+1,i+g+1):
            exponent = (k-2*i)**2 + (k-2*j)**2 - 2*(i-j)**2
            assert exponent == 2*(k-i-j)**2
            if exponent == 0:
                lm.append((a,k,i))
                if j < k <= j+g:
                    rm.append(((a+1)%4,k,j))
        assert len(lm) == len(rm) == 1
        left,right = lm[0],rm[0]
        terms.append((left,right))
        variables[left] = len(variables)
    assert len(variables) == 4*g*g
    assert Counter(l for l,r in terms) == Counter(r for l,r in terms)
    num = 0
    for choice in product(roots, repeat=g*g):
        def val(key):
            a,k,i = key
            j = k-i
            if a % 2:
                i,j = j,i
            return choice[(i-1)*g+j-1]
        jac = []
        for l,r in terms:
            assert (val(l)*(1+val(r))-1)%p == 0
            jac.append({variables[l]:1+val(r), variables[r]:val(l)})
        assert rank(jac) == len(jac)
        num += 1
    assert num == 2**(g*g)
    print("g =",g,"vertices =",12*g-4,"simple limiting solutions modulo",p,":",num)

for g in (1,2,3):
    systems(g)
count = 0
for g in range(1,11):
    for f in product(range(g+1),repeat=4):
        bound = sum(x*x for x in f) - sum(f[i]*f[i-1] for i in range(4))
        assert 2*bound == sum((f[i]-f[i-1])**2 for i in range(4))
        if f != (0,)*4 and f != (g,)*4:
            assert bound > 0 or any(0 < x < g for x in f)
        count += 1
print("Deficiency tuples checked:",count)
