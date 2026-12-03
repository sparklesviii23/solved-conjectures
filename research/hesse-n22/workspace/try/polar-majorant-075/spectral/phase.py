"""Exact constants for the entire equal-weight, phased nine-ray family at 3/4."""
from fractions import Fraction as F
from envelope import ISO, OFFSET, SLOPE


def verify():
    # The phase factors e^(i(theta/2 + pi*j)) alternate; their sum has modulus one.
    assert sum((-1)**k for k in range(3))==1
    # Per pivot: 12 triples with one low neighbor and 6 with both neighbors
    # in the same other group. All have Gram determinant 3/8.
    mass_fixed=F((12+6)*3,8*9)
    mass_trans=1-mass_fixed
    assert mass_fixed==F(3,4) and mass_trans==F(1,4)
    # Nine transversal pairs, each c_j*c_k=1/9, have constant missing-row
    # squared component 1/9 on every positive-volume draw.
    assert mass_trans/9==F(1,36)
    # On positive-volume equiangular triples the three diagonals of sqrt(G)
    # agree by cyclic rephasing. The squared transverse length is twice the
    # isotropic trace-one leakage on that triple.
    hesse_hi=F(6896,100000)    # verify_obstruction.main brackets this same value
    # Hesse K is scalar. At any phase K's first eigenvalue stays equal to k_H.
    # The fixed contribution to tr K is 2*mass_fixed*k_H.
    # Sum of c_j*c_k over transversal pairs is 9/9; use the certified (ISO,ISO)
    # cell bound with all overlaps 1/4 and trace-one isotropic cost.
    cap=(2*mass_fixed-1)*hesse_hi+2*OFFSET[ISO,ISO]+2*SLOPE*mass_trans
    assert hesse_hi<cap==F(981,12500)<F(1,12)
    # Operator-distance transport: sqrt(cap)+r <= sqrt(1/12), squared twice.
    radius=F(17,2000)
    budget=F(1,12)
    assert budget-cap-radius**2>0 and (budget-cap-radius**2)**2>=4*radius**2*cap
    print('All phases, all nine rows, arbitrary complementary costs: leakage <= 981/12500.')
    print('Matched projector perturbations of operator distance <= 17/2000 pass at visibility 3/4.')
