"""Exact comparisons in the horizontal support theorem."""
from fractions import Fraction as F
assert __debug__
v=F(79313,100000)
T=3+6*v
assert T>6 and T*(T-6)**2>24
cases=[
    (2,F(1),F(53191351969,78015751969),F(82748,279313),F('.681802721')),
    (3,F(83,100),F(6278468441,6686496441),F(4916,81771),F('.938977310')),
    (4,F(199,250),F(56614308769,56888451169),F(1148,238513),F('.995181054'))]
for k,W,h,m,rnd in cases:
    gamma=(W-v)/(3*W)
    D=4*gamma/(1+gamma)**2
    z=(1-gamma)/(1+gamma)
    assert 0<z<1 and 0<D<F(1,4) and z*z==1-D
    K=2/(1-D+z)
    E=D/(1-D)
    assert E==4*gamma/(1-gamma)**2
    assert 0<K*D<E<F(1,3)
    assert 1-E==h and K*D==m
    assert rnd-F(1,10**9)<h<=rnd
    if k==4:
        assert E>F(1,1220)
        assert F(5879,1000)<1220*E<F(588,100)
    if k==3:
        assert D-F(3,100)/K>F(28813,10**6)
    print("directions",k,"W",W,"gamma",gamma,"D",D,"K",K,"KD",K*D,"weight cutoff",h)
print("PASS")
