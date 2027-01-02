"""Fraction-only verification for the two scalar inequalities in polar-weighted.md."""
from fractions import Fraction as Q

T = Q(1989, 250)
m = 1 - T/9
p = m*(1-T)/4
C = 1 - 3*p*p/(m*m-p)
w = 2 - 108/(27+5*T)
L = 1 - 2*C
U = C + w*L
half = Q(1, 2)
assert (C,w) == (Q(200651473,463750000), Q(142,371))
assert 0 < w < C < half and 0 < U and L-U/8 > 0
assert 1-3*L > 0 and 1-3*L+3*U/2 > 1 and L-U/2 > -Q(1,8)


def K(a):
    return 1-3*L-U*(3*a-3*half)


def R(a,x,h):
    return C+w*(1-x/a)*(L+U*(a+h-1))-w*(1-x)*K(a)/(2*a)


def check(x,X,h,H):
    # x <= ell <= X and h <= heaviest <= H
    if X+5*H < 3 or 5*x+h > 3:
        return True
    z = (3-X-H)/4
    Z = (3-x-h)/4
    # ell*(1-ell) increases on [0,1/2]. Allow either sign of 1-ell-heaviest.
    product = min(x*(1-x)*(1-X-H), X*(1-X)*(1-X-H))
    omitted = (C*(4*Z**3+6*H*Z**2)-1+X
               + w/6*(3-3*(x*x+h*h+4*z*z)+2*(X**3+H**3+4*Z**3)-3*product))
    if omitted < 0:
        return True
    if x < Q(3,8):
        return False
    y = max(x,3-4*H-X)
    z = max(x,z)
    if y > H:
        return True
    # c*(c-ell) is convex in c. The other factor z-ell is nonnegative.
    E = (C*(6*Z*Z+4*X*Z)-1 + w/2*(
        max((1-h)*(1-h-x),(1-H)*(1-H-x))
        -4*z*max(0,z-X)*(L+U*(h+z-1))))
    r0 = R(x,x,h)
    r1 = min(R(y,x,h),R(y,X,h))
    return r0 > 0 and r1 > 0 and (max(0,E)*(1-3*w/8))**2 < x*x*y*y*r0*r1


def walk(x,X,h,H,d=0):
    if check(x,X,h,H):
        return 1,d
    if d >= 48:
        raise ArithmeticError((x,X,h,H))
    if X-x >= H-h:
        c = (X+x)/2
        a,m = walk(x,c,h,H,d+1)
        b,n = walk(c,X,h,H,d+1)
    else:
        c = (H+h)/2
        a,m = walk(x,X,h,c,d+1)
        b,n = walk(x,X,c,H,d+1)
    return a+b,max(m,n)


leaves,depth = walk(Q(0),half,half,Q(1))
print('Polar score',T,'verified on',leaves,'boxes, maximum depth',depth)
