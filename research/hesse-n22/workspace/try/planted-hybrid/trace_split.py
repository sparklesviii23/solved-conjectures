"""Unchanged binary score combined with a planted line and a switched column."""
from fractions import Fraction as F
from trace_recovery import prove_cubic

def check(d):
    vals={3:('0.67049760',4,'0.000064','0.00000102',74377460209,112500000000,9985,-40946496,70214677,'.0189','.09','.0004'),
          4:('0.56097364',8,'0.000012','0.000000185',28557092642133,51200000000000,9994,-32327674,54527537,'.0166','.076','.00012')}
    v,k0,gap,loss,num,den,sc,a,b,m,j,u=vals[d]
    v,gap,loss,m,j,u=map(F,(v,gap,loss,m,j,u));N=d*d;t=(1-v)/d;R=1/t-(d-1)
    w=F(num,den);h=F(1,3)+F(sc,10**12)*(a*(3-F(3,d))+b*(1-F(1,N)))
    A=3*(h-m-j-u);B=3*(m+j/d);assert A>0 and B>0
    for k in range(N+1):
        lo=max(F(0),1-F(N-k,d));hi=min(F(1),F(k,d))
        def surplus(z):
            p=z/k if k else 0;q=(1-z)/(N-k) if k<N else 0
            s=1+(R-1)*z
            return (w-v+3*u*v*(z*p+(1-z)*q))*s+v*(R*z*(A*p*p+B*p)+(1-z)*(A*q*q+B*q))
        prove_cubic(lambda z:surplus(z)+(loss if k==k0 else -gap),lo,hi)
    D=(R-1)*loss/(gap+loss)
    eta=(1-(d-2)*t)*D
    assert d*2*(eta+t*D)+4*eta<1,(d,float(D))
    print('Universal',d,v,'trace tolerance',float(D))
    return v
