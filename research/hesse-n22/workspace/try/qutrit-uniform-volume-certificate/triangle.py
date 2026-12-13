"""Independent exact check of each lower bound at an interpolation node."""
from functools import lru_cache
from itertools import product
from math import isqrt
O=2**42
def polarize(i,j,k):
    """24 times a Bernstein coefficient of the homogenized quartic 64F."""
    row=[0]*7
    indices=[0]*i+[1]*j+[2]*k
    assert len(indices)==4
    for bit in product(range(2),repeat=4):
        s=sum(bit)
        a,b,c=(s-sum(v for n,v in zip(indices,bit) if n==t) for t in range(3))
        u=a*a+b*b+c*c
        L=b*b*c*c; M=a*a*c*c; N=a*a*b*b
        terms=[16*s**4,-8*s*s*u,u*u-4*(L+M+N),4*L,4*M,4*N,-16*s*a*b*c]
        row=[p+(-1)**s*q for p,q in zip(row,terms)]
    return row
rows=[polarize(4-k-j,j,k) for k in range(5) for j in range(5-k)]
assert max(row[6] for row in rows)==0
triangles=0
def check(t,depth):
    global triangles
    triangles+=1
    if max(t)<=0:return
    assert depth>0 and max(t[0],t[4],t[14])<=0
    # Bisect the hypotenuse joining the first two vertices.
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p=t
    U=a+4*b+6*c+4*d+e
    V=2*(f+3*g+3*h+i)
    W=4*(j+2*k+l)
    X=8*(m+n)
    check((16*a,16*f,16*j,16*m,16*p,8*(a+b),8*(f+g),8*(j+k),X,
           4*(a+2*b+c),4*(f+2*g+h),W,2*(a+3*b+3*c+d),V,U),depth-1)
    check((16*e,16*i,16*l,16*n,16*p,8*(e+d),8*(i+h),8*(l+k),X,
           4*(e+2*d+c),4*(i+2*h+g),W,2*(e+3*d+3*c+b),V,U),depth-1)

@lru_cache(maxsize=60000)
def vertex(x,y,z,d,g):
    assert 0<=g<=O
    if 3*g<=O:return
    r=isqrt(d*g)
    net=tuple(a*g*g+(b*g+c*O+u*x+v*y+w*z+t*r)*O for a,b,c,u,v,w,t in rows)
    check(net,44)
