"""Exact arithmetic for Specialization.md. Python 3 standard library only."""
from fractions import Fraction
from itertools import product
from math import gcd

# Z[z]/Phi_30, increasing exponents.
PHI = (1,1,0,-1,-1,-1,0,1,1)

def reduce30(a):
    a = list(a) + [0]*max(0,8-len(a))
    for k in range(len(a)-1,7,-1):
        m = a[k]
        for j,c in enumerate(PHI):
            a[k-8+j] -= m*c
    return tuple(a[:8])

def mul(a,b):
    c = [0]*15
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return reduce30(c)

def jacobi(p,g):
    assert (p-1)%30 == 0
    log = {pow(g,m,p):m for m in range(p-1)}
    assert len(log) == p-1
    def J(i,j):
        a = [0]*30
        for x in range(2,p):
            a[(6*i*log[x]+5*j*log[(1-x)%p])%30] += 1
        return reduce30(a)
    hit = []
    trace = [0]*8
    for j in range(1,6):
        for i,k in product(range(1,5), repeat=2):
            sign = (-1)**(j*((p-1)//6))
            lam = tuple(sign*x for x in mul(J(i,j),J(-k,-j)))
            if lam == (p,)+(0,)*7:
                hit.append((j,i,k))
            for n,x in enumerate(lam):
                trace[n] += x
    assert hit == [(j,i,i) for j in (2,4) for i in range(1,5)]
    # Independent first trace by counting points, including the affine origin first.
    counts = [0]*p
    for a,u in product(range(p),repeat=2):
        counts[(u*(a**5+u**5))%p] += 1
    affine = sum(n*counts[-x%p] for x,n in enumerate(counts))
    points, rem = divmod(affine-1,p-1)
    assert rem == 0 and trace == [points-1-26*p-p*p]+[0]*7
    print(f"F_{p}: #S = {points}, Jacobi matches (j,i,k) = {hit}, H^2(1) multiplicity = {26+len(hit)}")

R = [('R',i,j) for i,j in product(range(-1,5), repeat=2)]
G = [('G',e,i) for e in range(1,12,2) for i in range(5)]
T = [('T',e,0) for e in (0,1,3,5,7)]  # T0 is P
planes = R+G+T

def intersect(x,y):
    if x == y:
        return 21
    if x[0] > y[0]:
        x,y = y,x
    a,i,j = x
    b,k,l = y
    if a == b:
        line = a=='T' or i==k or (a=='R' and j==l)
        return -4 if line else 1
    if (a,b) == ('G','R'):
        image = -1 if k==-1 else (k+j)%5
        return -4 if image == l else 1
    if (a,b) == ('G','T'):
        return 1
    assert (a,b) == ('R','T')
    return (-4 if i==j==-1 else 1 if -1 in (i,j) else 0)

def action(m,x):
    tag,i,j = x
    if tag=='R':
        return (tag, -1 if i<0 else m*i%5, -1 if j<0 else m*j%5)
    if tag=='G':
        return (tag, m*i%12, m*j%5)
    return (tag,m*i%8,0)

def orbits(items,group):
    remaining = set(items)
    out = []
    for x in items:
        if x not in remaining:
            continue
        orb = {action(m,x) for m in group}
        assert orb <= remaining
        remaining -= orb
        out.append(sorted(orb))
    assert not remaining
    return out

def pivots(rows):
    a = [[Fraction(x) for x in row] for row in rows]
    chosen = []
    for col in range(len(a[0])):
        n = len(chosen)
        pivot = next((i for i in range(n,len(a)) if a[i][col]),None)
        if pivot is None:
            continue
        a[n],a[pivot] = a[pivot],a[n]
        for i in range(n+1,len(a)):
            if a[i][col]:
                c = a[i][col]/a[n][col]
                a[i] = [x-c*y for x,y in zip(a[i],a[n])]
        chosen.append(col)
    return chosen

def audit(label,group,expected):
    for m in group:
        assert all(intersect(action(m,x),action(m,y))==intersect(x,y)
                   for x,y in product(planes,repeat=2))
    basis = None
    for items,rank in zip([R+G,R+G+T[:1],planes],expected,strict=True):
        orb = orbits(items,group)
        matrix = [[sum(intersect(x,y) for x in a for y in b) for b in orb] for a in orb]
        idx = pivots(matrix)
        assert len(idx)==rank
        assert len(pivots([[matrix[i][j] for j in idx] for i in idx]))==rank
        basis = [orb[i] for i in idx]
        prim = [[6*n-len(orb[i])*len(orb[j]) for j,n in enumerate(row)]
                for i,row in enumerate(matrix)]
        assert len(pivots(prim))==rank-1
    print(f"{label}: ranks cone / cone + P / all = {expected}, primitive rank {expected[-1]-1}")
    if label=='Q':
        print("  Q independent orbit sums, labelled by representative and size:")
        for o in basis:
            print(" ",o[0],len(o))

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O so all checks execute")
    jacobi(31,3)
    jacobi(151,6)
    audit("geometric Gram",[1],[46,47,50])
    audit("F_31 and F_151",[1,31],[34,35,36])
    audit("Q",[m for m in range(120) if gcd(120,m)==1],[9,10,10])
