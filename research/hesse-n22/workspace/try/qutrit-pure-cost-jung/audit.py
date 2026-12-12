"""Independent exact tests for the two tilted columns and the plane dilation.
Gaussian rationals are represented by pairs. Unnormalized dilation columns
are rescaled through the rational outer product, avoiding square roots.
"""
from fractions import Fraction as Q
from itertools import product
if not __debug__:raise RuntimeError('Assertions required')
def gauss(x):return x if isinstance(x,tuple) else (Q(x),Q(0))
def add(*xs):
    return tuple(map(sum,zip(*(gauss(x) for x in xs))))
def conj(x):
    a,b=gauss(x)
    return (a,-b)
def m(x,y):
    a,b=gauss(x);c,d=gauss(y)
    return (a*c-b*d,a*d+b*c)
def dot(x,y):
    return add(*(m(conj(a),b) for a,b in zip(x,y)))
def norm(x):return m(conj(x),x)[0]
def circ(j):
    t=Q(j,7)
    return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def tilt():
    count=0
    for j,k,h in product(range(1,4),range(1,7),range(1,6)):
        c,s=circ(j);u,v=circ(k);eta=circ(h)
        # First two columns are multiplied by sqrt(2).
        X=[u,-1,m(-v,eta)];Y=[u,1,m(-v,eta)];Z=[v,0,m(u,eta)]
        for col,n in [(X,2),(Y,2),(Z,1)]:
            assert dot(col,col)==(n,0)
        assert dot(X,Y)==dot(Y,Z)==dot(X,Z)==(0,0)
        assert norm(dot([c,s,0],X))==norm(dot([c,-s,0],Y))==(c*u-s)**2
        # The third amplitude after phase cancellation.
        r,t=circ(j+h)
        assert norm(dot([r,0,m(-t,eta)],Z))==(r*v-t*u)**2
        count+=1
    print('PASS',count,'two-column tests')
def dilation():
    count=0
    for k,j,l in product(range(1,7),range(1,3),range(1,6)):
        a,b=circ(k);c,s=circ(j);x,t=circ(l)
        phases=[(-1,0),(a,b),(a,-b)]
        p=[a/(1+a),1/(2*(1+a)),1/(2*(1+a))]
        assert sum(p)==1 and add(*(m(q,z) for q,z in zip(p,phases)))==(0,0)
        # Each plane column divided by sqrt(p_i) is (1,-phase_i).
        C=[(1,m(-1,z)) for z in phases]
        # Third row after dividing each column by sqrt(p_i). Construct
        # outer products from I - C^* C and check rank one directly.
        G=[[add(Q(i==j1)/p[i],m(-1,dot(C[i],C[j1]))) for j1 in range(3)] for i in range(3)]
        assert all(G[i][i]==(1/p[i]-2,0) and G[i][i][0]>=0 for i in range(3))
        assert G[0][0][0]>0
        for i,j1 in product(range(3),repeat=2):
            assert m(G[i][j1],G[0][0])==m(G[i][0],G[0][j1])
        for i in range(3):
            y=(c,m(s,phases[i]))
            assert dot(y,y)==(1,0)
            z=(m(x,y[0]),m(x,y[1]),m(t,circ(2*i+1)))
            assert dot(z,z)==(1,0)
            observed=p[i]*norm(dot(z[:2],C[i]))+p[i]*G[i][i][0]*norm(z[2])
            assert observed==p[i]*(c-s)**2*(1-t*t)+(1-2*p[i])*t*t
        count+=1
    print('PASS',count,'plane dilations and',count*3,'phase-averaged costs')
if __name__=='__main__':tilt();dilation()
