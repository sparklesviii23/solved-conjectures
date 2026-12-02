from fractions import Fraction as F
for m in range(1,51):
    grid=[F(2*i+1, 2*m) for i in range(m)]
    # For q(x)=x² on [0,1] the exact midpoint mean error is 1/(12 m²).
    assert F(1,3)-sum(x*x for x in grid)/m == F(1,12*m*m)
    # Summing count means across grid slots preserves the dose-normalized mean.
    N=240
    assert sum(F(N,2*m)*(1+x*x) for x in grid)/F(N,2) == 1+sum(x*x for x in grid)/m
print('100 exact midpoint and dose-aggregation checks')
