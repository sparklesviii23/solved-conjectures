import numpy as np
n=np.arange(5,512)
s=.37
v=s-np.pi*n
# L=2; direct elementary integrals for q=1 and q=1-h^2.
hard=np.sin(v)/v
soft=2*(np.sin(v)-v*np.cos(v))/v**3
assert np.all(abs(hard*n)>.10)
assert np.max(abs(soft*n*n))<.25
assert np.sum(abs(hard[n>=16]))>2*np.sum(abs(soft[n>=16]))
print('PASS: analytic integration verifies distinct 1/n and 1/n^2 kernel tails')
