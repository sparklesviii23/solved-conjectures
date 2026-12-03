"""Formal integer coefficient checks; conjugates of scalar variables are independent symbols."""
from collections import defaultdict


class Polynomial(dict):
    def __add__(self, other):
        terms=defaultdict(int,self)
        for k,c in other.items():
            terms[k]+=c
        return Polynomial({k:c for k,c in terms.items() if c})

    def __neg__(self):
        return Polynomial({k:-c for k,c in self.items()})

    def __sub__(self, other):
        return self+(-other)

    def __mul__(self, other):
        terms=defaultdict(int)
        for i,a in self.items():
            for j,b in other.items():
                terms[i+j]+=a*b
        return Polynomial({k:c for k,c in terms.items() if c})


def check():
    # Kronecker exponents encode distinct monomials. Each partial degree below is < 8.
    J,L,C,a,A,b,B,r,R=[Polynomial({8**i:1}) for i in range(9)]
    two=Polynomial({0:2})
    x,y,norm=a*A,b*B,r*R
    u=-J*a+C*r*b
    ub=-J*A+C*R*B
    v=-L*b+C*R*a
    vb=-L*B+C*r*A
    tau=A*r*b
    taub=a*R*B
    q, qb=ub*v*r,u*vb*R
    assert u*ub==J*J*x+C*C*norm*y-J*C*(tau+taub)
    assert v*vb==L*L*y+C*C*norm*x-L*C*(tau+taub)
    assert q+qb==(J*L+C*C*norm)*(tau+taub)-two*C*norm*(J*x+L*y)
    assert q-qb==(J*L-C*C*norm)*(tau-taub)
    s,k,ell,p=a,b,r,J
    assert -s*s*s*s+(k*k-ell)*s*s+(p-k*ell)*s+k*p==-(s+k)*(s*s*s-k*s*s+ell*s-p)
    print('Polar cubic factorization and four directional coefficients verified as polynomial identities.')
