from itertools import product
for t,u in product(range(-20,21),repeat=2):
    assert 1+t*t<=2*(1+(t-u)**2)*(1+u*u)
print('1681 exact Sobolev weight inequalities')
