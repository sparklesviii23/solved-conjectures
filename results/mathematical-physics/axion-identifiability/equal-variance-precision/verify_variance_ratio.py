from fractions import Fraction as Q
checks=0
for k in range(2,19):
    s0=Q(k,20)
    r0=(s0/(1-s0))**2
    for j in range(-5,6):
        s=s0+Q(j,1000)
        dm,dp=s0/s,(1-s0)/(1-s)
        theta=(dm/dp)**2
        r=(s/(1-s))**2
        assert theta*r==r0
        for n in range(1,8):
            assert (s*dm)**(2*n)==s0**(2*n)
            assert ((1-s)*dp)**(2*n)==(1-s0)**(2*n)
            checks+=1
print(f'{checks} exact pressure-wise Taylor-coefficient and variance-ratio checks')
