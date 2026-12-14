"""Small subset, reduction and near-planar estimates, all rational."""
from fractions import Fraction as Q
if not __debug__:raise ValueError("assertions required")
U=Q('.945'); V=Q('.79313'); h=Q('.5')
K=Q('2.0094'); w=Q('.812')
assert 9*U**2/4<K and 12*(1-U)>w*w and 1-U**2>Q('.106')
assert Q('.0094')**2<Q('.00009')
B=Q('.345');H=Q('.44');ell=Q('.095')
T=h+2*(h-B)**2;T4=h+2*(h-H)**2
assert T+(1-T)*(ell/(1-ell))**2<1-U**2/2
roots=[Q('.7071'),Q('.6363'),Q('.3082')]
assert all(x*x<=y for x,y in zip(roots,[h,h-ell,ell]))
L=sum(roots)**2/3
assert T<1-(1-(1-U)*L)**2/2
Dmin=min(Q(1,8)*Q(3,8)**2,B*(h-B)**2)-B*(h-H)**2
assert T4+(1-T4)*Q(22,78)**2<T
assert 6*w*Dmin>Q('1.5')*(T4-h)+4*Q('.09')*(Q('.09')**2+3*Q('.03')**2)+(K-2)*Q(3,8)
print("PASS small subsets")
assert 1-Q('.596')>=Q('.4') and Q('1.4')+2*Q('.5')>Q(7,3)
assert 9*(1-U)/14<Q('.04')
bound=Q('.596')
for a in [Q('.14'),Q('.107')]:
    M=(K-2)/(1-K/6-bound/2-Q('.04'))
    assert 2*M/3<a*a
    bound=a
assert M<Q('.017')
assert (K-2)**2/w**2*Q(3,2)<Q('.00021')<Q('.015')**2
assert Q(2,3)-bound-Q('.015')>Q('.54')
assert K/3+bound+Q('.015')<Q('.793')
assert Q('.131')**2>Q('.017') and Q('.022')**2>2*Q('.015')**2
assert Q('.153')**2<Q('.024')
L=Q('1.97'); H=Q('2.04')
assert Q('.54')*(H-Q('1.08'))/(L*L/3-Q('.048'))<Q('.417')
assert Q('.793')*(L-Q('1.586'))/(H*H/3)>Q('.2')
assert 4*L/9>Q('.935')**2
eps=(U-V)/(1+2*U)
a=Q('.834')*Q('.0325')+Q('.00021')
assert a+(Q('.834')-2*a)*eps<(1-V)/3
print("PASS near-plane bound, threshold",eps,"slack",(1-V)/3-a-(Q('.834')-2*a)*eps)
