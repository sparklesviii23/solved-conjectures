"""Independent rational certificate using Bernstein interpolation on a grid."""
from fractions import Fraction as F
from math import comb
from itertools import product
if not __debug__:raise RuntimeError('Assertions required')
def coeff(func,l,r,n):
    X=[F(k,n) for k in range(n+1)]
    M=[[comb(n,j)*x**j*(1-x)**(n-j) for j in range(n+1)]+[func(l+(r-l)*x)] for x in X]
    for i in range(n+1):
        M[i]=[x/M[i][i] for x in M[i]]
        for k in range(n+1):
            if k!=i:M[k]=[x-M[k][i]*y for x,y in zip(M[k],M[i])]
    return [r[-1] for r in M]
tl=F('7.75877048314363');tu=F('7.75877048314364')
assert tl*(tl-6)**2<24<tu*(tu-6)**2
ml=1/(tu-2);mu=1/(tl-2)
al=tl*(tl-6)*ml/3;au=tu*(tu-6)*mu/3
assert ml>F('0.17364') and al>F('0.78985')
def low(u):
    # At w=(u-3)^2/(12u), s=2uw-b(u).  The w^2 coefficient
    # contains -T-a. Expand positive and negative terms separately.
    r=(u-3)**2
    b=u*(u-6)/4
    return (u-tu-au)*r*r+144*u*(F(3,8)*al-mu*u*u/4+ml*3*u/2+ml*r/6+(r/6-b)**2/25)
def minus(u):
    return -(u-tl-al)*(u-3)**2-12*u*mu-4*u*((u-3)**2/6-u*(u-6)/4)/25*6
# slope is multiplied by -12u. 2c*(2uw-b) occurs after differentiation.
assert min(coeff(low,3,F('7.6'),5))>2
assert min(coeff(minus,F('7.36'),F('7.6'),3))>F('.68')
print('direct endpoint and derivative checks passed')
# Expand high coefficients of the discriminant quotient.
# D=(u-T-a)(3a/8-m b+c b²)+u(3ca/2-m²)
# if D=(u-T)² sum q_k u^k, use k=3 down to zero.
for t,m,a in product([tl,tu],[ml,mu],[al,au]):
    c=F(1,25)
    q3=c/16
    q2=-12*c/16-(t+a)*c/16+2*t*q3
    q1=36*c/16-m/4+(t+a)*12*c/16+2*t*q2-t*t*q3
    q0=3*m/2-(t+a)*(36*c/16-m/4)+2*t*q1-t*t*q2
    r=F('7.6')
    # Printed bounds remain valid for intermediate roots using
    # elementary interval bounds in the independent check below.
    assert min(q3,3*q3*r+q2,3*q3*r*r+2*r*q2+q1,((q3*r+q2)*r+q1)*r+q0)>0
c=F(1,25)
q3=c/16
L2=-12*c/16-(tu+au)*c/16+2*tl*q3
H2=-12*c/16-(tl+al)*c/16+2*tu*q3
L1=36*c/16-mu/4+(tl+al)*12*c/16+2*tu*L2-tu*tu*q3
H1=36*c/16-ml/4+(tu+au)*12*c/16+2*tl*H2-tl*tl*q3
assert L2<H2<0 and L1<H1 and 36*c/16-mu/4>0
L0=3*ml/2-(tu+au)*(36*c/16-ml/4)+2*min(tl*L1,tu*L1)-tl*tl*H2
assert min(q3,3*q3*r+L2,3*q3*r*r+2*r*L2+L1,((q3*r+L2)*r+L1)*r+L0)>F('0.0024')
print('shifted quotient coefficients positive')
def slack(y,b):
    return ml-c+9*c*y/2+(2*al-3*c)*b+3*al*y-3*(F(1,12)+2*y*b+3*y*y)
assert min(coeff(lambda r:slack(r*r/30,(5-4*r)/30),0,1,4))>F('0.0006')
assert min(coeff(lambda v:slack(v,v),F(1,30),F(1,6),2))>F('0.0006')
print('defect checks passed')
# Verify the column bound without square root tangents.
# (t+t²+h)²-(3+2t)Q t² >= 0, with h² below the desired cap.
for Q,h,limit in [(F(1),F('.2788'),F(7,90)),(F('.8621'),F('.182'),F(1,30))]:
    assert h*h<limit
    f=lambda t:(t+t*t+h)**2-(3+2*t)*Q*t*t
    for j in range(256):assert min(coeff(f,F(j,128),F(j+1,128),4))>0
print('two column bounds by 512 rational intervals')
