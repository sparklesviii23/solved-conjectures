"""Finite rational certificate for all nonincreasing determinant weights."""
from fractions import Fraction as F
from itertools import combinations


def rotation(z):
    # Unit quaternion formula for the axis (1,1,1).
    a, b = 1-3*z*z, 2*z
    den = 1+3*z*z
    a, b = a/den, b/den
    diag = 1-4*b*b
    plus, minus = 2*(b*b+a*b), 2*(b*b-a*b)
    return [(diag, minus, plus), (plus, diag, minus), (minus, plus, diag)]


def det(A):
    a,b,c = A
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))


def certificate(mutation=''):
    rays = sum((rotation(F(s,300)) for s in (0,1,2)),[])
    if mutation=='duplicate':
        rays[0]=rays[3]
    assert all(abs(sum(a*b for a,b in zip(u,v)))<1 for u,v in combinations(rays,2))
    def matrix(rows):
        return [[sum(r[i]*r[j] for r in rows)/3 for j in range(3)] for i in range(3)]
    assert matrix(rays)==[[int(i==j) for j in range(3)] for i in range(3)]
    x = F(3,5) if mutation!='threshold' else F(1)
    records = []
    for T in combinations(rays,3):
        A = matrix(T)
        p = det([[x*int(i==j)-A[i][j] for j in range(3)] for i in range(3)])
        records.append((det(A),p))
    records.sort(reverse=mutation=='reverse')
    # For equal determinants even individual prefix checks suffice.
    acc = F(0)
    worst = F(-1)
    for k,(_,value) in enumerate(records,1):
        acc += value
        worst = max(worst,acc/k)
        assert acc/k < -F(1,200)
    assert acc/84 == x**3-x*x+x/4-F(1,84)
    return worst


def hermitian_recurrence(mutation=False):
    # Apply different diagonal unitary phases to three rational bases.
    phases=[((1,0),(1,0),(1,0)), ((1,0),(0,1),(1,0)), ((1,0),(1,0),(0,1))]
    rays=[[(x*a,x*b) for x,(a,b) in zip(v,phase)] for j,phase in enumerate(phases)
          for v in rotation(F(j,30))]
    def mul(z,w):
        a,b=z
        c,d=w
        return (a*c-b*d,a*d+b*c)
    def determinant(T,x):
        def entry(i,j):
            pairs=[mul(rays[k][i],(rays[k][j][0],-rays[k][j][1])) for k in T]
            return x*int(i==j)-sum((z[0] for z in pairs),F(0))/3,-sum((z[1] for z in pairs),F(0))/3
        a,b,c=(entry(i,i)[0] for i in range(3))
        u,v,w=entry(0,1),entry(1,2),entry(2,0)
        norm=lambda z:z[0]**2+z[1]**2
        cycle=mul(mul(u,v),w)[0]
        if mutation: cycle=u[0]*v[0]*w[0]
        return a*b*c-a*norm(v)-b*norm(w)-c*norm(u)+2*cycle,a*b+b*c+c*a-norm(u)-norm(v)-norm(w)
    for x in (F(-1),F(0),F(3,5),F(2)):
        polys={T:determinant(T,x) for t in range(4) for T in combinations(range(9),t)}
        for T,(p,dp) in polys.items():
            if len(T)<3:
                children=sum(polys[tuple(sorted(T+(j,)))][0] for j in range(9) if j not in T)
                assert children==(6-len(T))*p+(x-1)*dp


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    ceiling=certificate()
    hermitian_recurrence()
    try: hermitian_recurrence(True)
    except AssertionError: pass
    else: raise RuntimeError("Complex cycle mutation survived")
    for mutation in ('reverse','duplicate','threshold'):
        try:
            certificate(mutation)
        except AssertionError:
            continue
        raise RuntimeError(f'Mutation survived: {mutation}')
    print(f'exact: 84/84 prefix averages below -1/200 at 3/5; maximum {ceiling}; Hermitian recurrence verified on 46 nodes at four rational x; 4/4 mutations rejected')
