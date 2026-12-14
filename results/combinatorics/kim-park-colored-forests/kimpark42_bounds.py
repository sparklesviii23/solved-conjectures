"""All auxiliary numerical inequalities for the continuation and cut bounds.
Rational arithmetic only. Run without -O.
"""
from fractions import Fraction as Q
from math import factorial as fac
from kimpark42_bridge import forest_counts

def exp_lo(x):
    assert 0<=x<=2
    return sum(x**k/fac(k) for k in range(17))
def exp_hi(x):
    return exp_lo(x)+x**17/fac(17)/(1-x/18)
def trig(x):
    # 1-cos x >= x²/2-x⁴/24
    return x*x/2-x**4/24
def P(m,y):
    return sum(Q(1,fac(j))*(y-1)**j for j in range(m+1))
def c(m,j):
    if m==8:return Q(2**j,3*fac(j))  # lower bound for m>=8, j≤6
    return Q(2**j,fac(j))*P(m-j,0) if j<=m else 0
def tails():
    R=Q(1,4);N=32
    F,A=forest_counts(None,N)
    T=[0]+A[:-1]
    # For j>N, i>=2 bound coefficients by 8^j and include factor j.
    # For 1<=j<=N, i>N use same upper bound. Both tails together:
    b=8*R**2;d=8*R**(N+1)
    loss=(b**(N+1)*((N+1)-N*b)/(1-b)**2 + d/(1-d)**2)/(1-R)
    assert loss<Q(1,10**7)
    z=[]
    for H in (T,F):
        for deriv in (0,1):
            z.append(loss+sum(H[j]*(j if deriv else Q(1,i))*R**(i*j)
                 for i in range(2,N+1) for j in range(1,N+1)))
    B,D,C,E=z
    assert B<Q(41,1000) and C<Q(43,1000)
    assert D<Q(95,1000) and E<Q(105,1000)

def contours():
    R=Q(1,4);a=Q(23,100);b=Q(243,1000);h=Q(76,100)
    P2=Q(2);e=Q(272,100)
    assert exp_hi(Q(1))<e
    assert exp_hi(Q(693,1000))<2<exp_lo(Q(694,1000))
    assert exp_hi(h)*Q(46,100)<1
    B=Q(41,1000);C=Q(43,1000);D=Q(95,1000);E=Q(105,1000)
    Z=exp_hi(1+C)
    assert Z<Q(284,100)
    assert R*Z+B<Q(751,1000)
    assert a*exp_hi(1+C*(a/R)**2)+B*(a/R)**2<Q(693,1000)
    # At x=b use a lower function at w0=.612.
    w0=Q(612,1000);y=exp_lo(w0);Y=exp_hi(w0)
    h2=1+b*b+2*b**4+5*b**6;h3=1+b**3+2*b**6
    hB=sum((b**i+b**(2*i)+3*b**(3*i))/i for i in range(2,7))
    assert b*(y**3+3*y*h2+2*h3)/6+hB-w0>Q(7,10000)
    assert -Q(1,500)<b*(y**3+y*h2)/2-1
    assert b*(Y**3+Y*h2)/2-1<Q(1,500)
    assert b*(3+h2)/2>Q(48,100) and Q(7,10000)>Q(1,500)**2/Q(96,100)
    # Bottom and outer arcs
    U=exp_hi(C)*(1+E)-1
    assert P(3,Q(46,100))>D/R+U
    assert D/R+e*U<1
    assert D+R*e*U<Q(201,1000)
    assert R*exp_hi(C)<1
    # Right edge
    theta=Q(51,100);v=Q(21,100);s=Q(58,1000)
    assert a*trig(Q(3,4))>s
    assert Q(3,4)+3*h<Q(314,100)
    assert 2*a*trig(theta)>s
    assert theta+6*Q(2,5)<Q(314,100)
    for m in range(3,9):
        assert sum(c(m,j) for j in range(4))>=2
        assert a*sum(c(m,j)*trig(Q(2*j,5)) for j in range(1,4))>s
        assert a*sum(c(m,j)*trig(j*v) for j in range(1,7))>s
    assert a*(Q(8,3)*(1-theta**2/2)-2*e*theta*v-3*e*v*v)>Q(201,1000)
    assert 5*a-1>v**2*R*Z*22/6
    # Cut and contour integral
    assert R*Q(17,10)*exp_hi(Q(7,10)+C)<1
    assert R*Z*3*Q(68,100)**2<1
    assert 3*Q(17,10)*(1-h*h/6)-1/a>Q(1,10)
    n=640
    assert 1/(b*(1+Q(1,n)))-4>Q(1,10)
    assert Q(47,100)**2<a
    assert e*(1+Q(1,n))<3
    assert Q(68,1000)*Q(2,3)*Q(47,100)/3/Q(22,7)>Q(2,1000)
    assert (R/b)**(2*n)>4500**2*n**3
    assert (R/b)**2>(1+Q(1,n))**3

if __name__=="__main__":
    tails()
    contours()
    print("Tail, real critical point, barrier, jump and coefficient bounds passed.")
