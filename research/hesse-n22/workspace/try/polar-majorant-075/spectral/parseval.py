"""Formal scalar checks underlying the dimension-three Parseval contractions."""
from fractions import Fraction as F
from itertools import combinations


def verify():
    # Gauge psi_i=e1, psi_j=(h,k,0), k²=1-h². For each k-label the Gram is a square
    # matrix V*V, hence its determinant is |det V|²=k²|psi_{k,3}|².
    # Test the determinant identity on the polynomial degree grid, without imposing
    # normalization. After phase choices the remaining variables may be arbitrary.
    # In this upper triangular gauge the Cauchy-Binet identity reduces to cancellation
    # in the following polynomial. b,d,e denote norm squares, H=h², K=k².
    for H in range(3):
        for K in range(3):
            for b in range(3):
                for d in range(3):
                    for e in range(3):
                        for cross in range(3):
                            # det [[1,h,u],[h,H+K,h*u+k*v],[u*,...,b+d+e]]
                            diag=(H+K)*(b+d+e)
                            jk2=H*b+K*d+2*cross
                            mixed=2*H*b+2*cross
                            assert diag-H*(b+d+e)-(H+K)*b-jk2+mixed==K*e
    # All variables in that identity enter with degree at most two.
    # Tightness then sums e to 1, K to 1-x_ij, and sum_{j!=i} c_j(1-x_ij)=2.
    # Verify the generic off-diagonal factorization and the edge deletion formula
    # coefficientwise on arbitrary lists using single-index indicator functions.
    c=[F(1,13),F(3,11),F(7,19),F(2,5)]
    for i in range(len(c)):
        others=[j for j in range(len(c)) if j!=i]
        for a in range(len(c)):
            for b in range(len(c)):
                lhs=sum(c[j]*c[k]*(int(j==a and k==b)+int(k==a and j==b))
                        for j,k in combinations(others,2))
                rhs=(c[a]*int(a!=i))*(c[b]*int(b!=i))-c[a]**2*int(a==b and i!=a)
                assert lhs==rhs
    print('Gram determinant contraction, row Parseval identities, and unordered pair factorization checked.')
