"""Exact positive-weight test and isolating boxes in three-label determinant scaling.

b[i][k] is the nonnegative coefficient of w_i/w_k in det(sum w_j M_j)/prod(w_j).
Rational coefficients only. None denotes a nonattained finite scaling.
"""
from fractions import Fraction as F
from verify_directional import Interval

def sign(x):
    return int(x>0)-int(x<0)

def radical_sign(a,h,b):
    if not a or not b or sign(a)==sign(b):return sign(a) or sign(b)
    return sign(a)*sign(a*a*h-b*b)

def balanced_weights(b,bits=80):
    if len(b)!=3 or any(len(row)!=3 for row in b):raise ValueError("Three labels required")
    b=[[F(v) for v in row] for row in b]
    if any(v<0 for row in b for v in row):raise ValueError("Negative coefficient")
    edge=[[i==j or b[i][j]>0 for j in range(3)] for i in range(3)]
    for k in range(3):
        for i in range(3):
            for j in range(3):edge[i][j]|=edge[i][k] and edge[k][j]
    if any(b[i][j] and not edge[j][i] for i in range(3) for j in range(3)):return None
    w=[Interval(1) for _ in range(3)]
    if not all(edge[0]):
        for i in range(3):
            for j in range(i):
                if edge[i][j]:w[i]=Interval(b[j][i]/b[i][j]).sqrt()
        return w
    p,q=b[0][1],b[0][2]
    r,s=b[1][0],b[2][0]
    def slope(x):
        h=(p/x+q)*(r*x+s)
        return radical_sign(b[1][2]*x-b[2][1]/x,h,q*r*x-p*s/x)
    lo=hi=F(1)
    while slope(lo)>0:lo/=2
    while slope(hi)<0:hi*=2
    for _ in range(bits):
        mid=(lo+hi)/2;z=slope(mid)
        if z==0:lo=hi=mid;break
        if z<0:lo=mid
        else:hi=mid
    x=Interval(lo,hi)
    return [((r*x+s)/(p/x+q)).sqrt(),x,w[2]]
