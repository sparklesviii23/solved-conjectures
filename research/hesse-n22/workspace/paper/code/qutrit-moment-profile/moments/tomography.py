"""Exact simultaneous binary tests from the pair data of nine independent contacts."""
from fractions import Fraction as F
from itertools import permutations


def joint_gram(x,p):
    n=len(x)
    if n!=9:
        raise ValueError('Complete qutrit operator reconstruction requires nine independent rays')
    work=[list(map(F,xi))+[F(pi[i]) for pi in p] for i,xi in enumerate(x)]
    for i in range(n):
        k=next((k for k in range(i,n) if work[k][i]),None)
        if k is None:
            raise ValueError('Singular projector Gram matrix')
        work[i],work[k]=work[k],work[i]
        row=[q/work[i][i] for q in work[i]]
        work[i]=row
        for j in range(n):
            if j!=i:
                t=work[j][i]
                work[j]=[a-t*b for a,b in zip(work[j],row)]
    coefs=[row[n:] for row in work]
    z=[[sum(pi[k]*coefs[k][j] for k in range(n)) for j in range(n)] for pi in p]
    assert all(z[i][j]==z[j][i] for i in range(n) for j in range(n))
    return z


def binary(v,x,p,s):
    z=joint_gram(x,p)
    d=[(1-z[i][i])/2 for i in range(9)]
    assert all(0<=di<=F(1,4) for di in d)
    passed=[]
    for i,j in permutations(range(9),2):
        a,b=s[i],s[j]
        K=a-(1-v)*(2*a+b)/3
        D,L=a*a*d[i],b*b*d[j]
        mid=D+L-a*b+a*b*z[i][j]
        # Strict failure is equivalent to strict positivity of all three coefficients.
        polys=(3*K+b-a,3*K*K+2*K*(b-a)+mid,
               K**3+K*K*(b-a)+K*mid+D*b*p[j][i]-L*a*p[i][j])
        if min(polys)<=0:
            passed.append((i,j))
    return z,d,passed


def verify():
    from shared_tuple import family
    e=[F(k,100) for k in (48,50,49) for _ in range(3)]
    c,x,p,s=family(list(map(F,('.48','.35','.63'))),e,F('.63'))
    z,d,passes=binary(F('.715'),x,p,s)
    assert d==[ei*(1-ei) for ei in e]
    # Direct independent operator product calculation in P_i, missing coordinate and I.
    for i,j in permutations(range(9),2):
        g,h=i//3,j//3
        # G_i = e_i I - e_i P_i + (1-2 e_i) F_g, F_g a missing-coordinate projector.
        ri=(p[i][j]-e[i]*(1-x[i][j]))/(1-2*e[i]) if 2*e[i]!=1 else F(0)
        rj=(p[j][i]-e[j]*(1-x[i][j]))/(1-2*e[j]) if 2*e[j]!=1 else F(0)
        val=e[i]*e[j]*(1+x[i][j])+e[i]*(1-2*e[j])*(1-rj)+(1-2*e[i])*e[j]*(1-ri)
        val+=(1-2*e[i])*(1-2*e[j])*int(g==h)
        assert z[i][j]==val
    assert not passes
    print('All 72 oriented binary tests reconstructed on the central tuple. Passing ordered pairs:',passes,flush=True)
