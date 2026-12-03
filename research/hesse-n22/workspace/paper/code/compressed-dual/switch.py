"""Cubic certificate for the fixed recovery score coupled to an overlap-weighted pivot switch."""
from fractions import Fraction as F
def data(d):
    vals={3:(74377460209,112500000000,9985,-40946496,70214677,'.0189','.09','.0004',4),
          4:(28557092642133,51200000000000,9994,-32327674,54527537,'.0166','.076','.00012',8)}
    num,den,sc,a,b,m,j,u,k0=vals[d];m,j,u=map(F,(m,j,u));N=d*d
    w=F(num,den);h=F(1,3)+F(sc,10**12)*(a*(3-F(3,d))+b*(1-F(1,N)))
    return w,u,3*(h-m-j-u),3*(m+j/d),k0
def terms(d,v,k,z):
    w,u,A,B,k0=data(d);N=d*d;t=(1-v)/d;R=1/t-(d-1)
    p=z/k if k else 0;r=(1-z)/(N-k) if k<N else 0
    return (w-v+3*u*v*(z*p+(1-z)*r))*(1+(R-1)*z)+v*(R*z*(A*p*p+B*p)+(1-z)*(A*r*r+B*r))
