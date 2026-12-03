"""Exact algebra and one numerical matrix-free sanity check; not the theorem proof."""
from fractions import Fraction as Q
from math import comb, cos, pi, sin
from random import Random

checks=0
# Fourier l1 of sine^j and the preset exposure inequality.
for j in range(90):
    assert sum(Q(comb(j,k),2**j) for k in range(j+1))==1
    checks+=1
rng=Random(508)
for _ in range(200):
    u=[Q(rng.randrange(1,80),rng.randrange(1,30)) for _ in range(9)]
    c=[v*Q(rng.randrange(-30,31),30) for v in u]
    assert sum(x*x*sum(u)/v for x,v in zip(c,u))<=sum(u)**2
    checks+=1
# Exact two-evaluation alias identities, independent of numerical cosines.
for i in range(1,91):
    p=Q(i,100); j1=1-p/13; j2=1-2*p/11
    E,S=Q(3,8),Q(5,9)
    A,D=E/j2,S/j1
    center=2*A+D*D/(4*A)
    assert (A*j2,D*j1,center+(4-center))==(E,S,4)
    for dp in [Q(1,1000),Q(2,1000)]:
        A2=E/(1-2*(p+dp)/11)
        assert A2-A==E*(2*dp/11)/(j2*(1-2*(p+dp)/11))
        checks+=1

# Scalar reciprocal guard and original interval projection, numerical only.
for H in [.1,.4,.7]:
    tau=(H+pi/4)/2
    for i in range(101):
        z=-2+i/25
        assert abs(sin(tau*z))<=sin(2*tau)+1e-14
        assert min(cos(H*z),1)>0
print(f"{checks} exact checks; 303 numerical interval checks")
