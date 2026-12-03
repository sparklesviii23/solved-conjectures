"""Standalone rational arithmetic for the split constants and binary budget."""
from fractions import Fraction as Q

def verify(mutation=None):
    h=Q(793253,10**6)
    pin=(h-Q(3,4))/(6*h)
    cap=Q(10,3) if mutation!='cap' else Q(10)
    geo=Q(43253,15865060) if mutation!='decimal' else Q(2726,10**6)
    assert h>Q(3,4) and pin==Q(43253,4759518) and cap*geo==pin
    # In the binary test the two unselected columns go to the min-trace label.
    # Their cost is <= s_min; their combined budget with the selected column
    # is (s_max+2*s_min)/12. Under s_max>=10*s_min every coefficient below is nonnegative.
    smax_coefficient=Q(1,12)
    smin_coefficient=Q(1 if mutation=='columns' else 2,12)-1
    assert 10*smax_coefficient+smin_coefficient==0 and smax_coefficient>0
    assert 3*cap==10
    # Squared normalized overlaps x and 1-x supply the product in J_frame.
    # I-P restricted to f has expectation 1-x, so a supported PSD cost
    # with trace s satisfies <f|Y|f> <= s*(1-x).
    assert sum([Q(1,3)]*3)==1

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    verify()
    for mutation in ('cap','decimal','columns'):
        try: verify(mutation)
        except AssertionError: continue
        raise RuntimeError('Mutation survived: '+mutation)
    print('exact: pinching constant, binary trace budget and geometric threshold; 3/3 mutations rejected')
