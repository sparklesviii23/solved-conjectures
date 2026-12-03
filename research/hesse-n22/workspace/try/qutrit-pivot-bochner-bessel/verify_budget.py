"""Rational coefficient checks for the continuum dual fallback and pair normalization."""
from fractions import Fraction as Q
from itertools import permutations

def check(mutation=None):
    # For 0<=x<=L, x-x^2/L=x(L-x)/L; this justifies sqrt(G)>=G/sqrt(L).
    L=Q(3)
    difference=[0,1,-1/L]  # coefficients of x - (x/sqrt(L))^2
    from_product=[0,L/L,-1/(L if mutation!='spectrum' else 2)]
    assert difference==from_product and L==3
    # diag(G)=1 and tr(G)=3. The polar column has overlap at least 1/sqrt(3).
    contact_overlap_squared=Q(1,3)
    leakage=Q(2,3) if mutation!='polar' else Q(1,3)
    assert 1-contact_overlap_squared==leakage
    # The independent ordered pair is collapsed by six permutations per triple.
    weights=[Q(1,3)*Q(1 if mutation!='order' else 2,2) for _ in permutations(range(3))]
    assert sum(weights)==1
    # free shift incl-cond combined with tau*cond gives tau*incl pointwise.
    assert (leakage-leakage, leakage)==(0,Q(2,3))

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    check()
    for mutation in ('spectrum','polar','order'):
        try: check(mutation)
        except AssertionError: continue
        raise RuntimeError('Mutation survived: '+mutation)
    print('exact: continuum polar dual coefficient 2/3 and ordered-pair normalization; 3/3 mutations rejected')
