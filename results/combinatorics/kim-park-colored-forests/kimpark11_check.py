"""Signed rooted forests: Question 1.1 arithmetic replay.
Run with Python 3.10+ without -O. No third-party packages required.
"""
from fractions import Fraction as Q

def exp_bounds(x):
    # e^x lies between S_16 and S_16 + t_17/(1-x/18).
    assert 0 < x < 18
    term = total = Q(1)
    for k in range(1, 17):
        term *= x/k
        total += term
    return total, total + term*x/17/(1-x/18)

def h_upper(x):
    return x/2*(1+x*x/(1-4*x*x)) + x*x/(2*(1-x)*(1-4*x*x))

def dh_upper(x):
    v = 1/(1-4*x*x)
    return x/2*(1+x*x*v+2*x*x*v*v) + x*x/(2*(1-x))*(1+v*v)

def h_lower(x):
    return x/2 + x**2/2 + 5*x**3/6

def check_analytic():
    R,a,b = Q(3,10),Q(1,4),Q(13,50)
    assert h_upper(R) < Q(3,10)
    assert dh_upper(R) < Q(46,100)
    assert a*exp_bounds(1+2*h_upper(a))[1] < 1
    assert b*exp_bounds(1+2*h_lower(b))[0] > 1
    assert R*exp_bounds(Q(8,5))[1] < Q(3,2)
    assert b*(1+Q(4,400)) < R
    assert 256*3**7 < 10**6
    assert 54*10**6*400**5*13**399 < 15**399
    assert 13*401**5 < 15*400**5

def signed_counts(N):
    f = [1]+[0]*N
    t = [0]*(N+1)
    sigma = [0]*(N+1)
    for j in range(1,N+1):
        t[j],r = divmod(sum(f[i]*f[j-1-i] for i in range(j))+
                          (f[(j-1)//2] if j%2 else 0),2)
        assert not r
        for d in range(j,N+1,j):
            sigma[d] += j*t[j]
        f[j],r = divmod(sum(sigma[i]*f[j-i] for i in range(1,j+1)),j)
        assert not r
    return f,t

def check_finite():
    f,t = signed_counts(400)
    assert f[:9]==[1,1,2,5,13,37,111,345,1105]
    assert t[:9]==[0,1,1,3,7,21,60,189,595]
    df = {n:f[n-1]*f[n+1]-f[n]**2 for n in range(2,400)}
    dt = {n:t[n-1]*t[n+1]-t[n]**2 for n in range(2,400)}
    assert all(d>0 for d in df.values())
    neg={n:d for n,d in dt.items() if d<=0}
    assert neg == {3:-2,5:-21,7:-21}
    print("signed forests: 398 strictly positive tested determinants")
    print("signed trees: all tested determinants positive except",neg)

if __name__=="__main__":
    check_analytic()
    check_finite()
    print("contour constants, bridge, and induction base passed")
