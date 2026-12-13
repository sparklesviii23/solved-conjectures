"""Independent identity checks and deliberately invalid mini-certificates."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
from triangle import vertex,O,rows
from weights import *
from math import prod,factorial
from itertools import product
assert __debug__
def divisible(f):
    r=X*(X-6)**2-24
    while f and max(i for i,j,k,l in f)>=3:
        n=max(i for i,j,k,l in f)
        f-=f[n,0,0,0]*X**(n-3)*r
    assert not f
theta=X*(X-6)/24
g=X/9; alpha=(1-g)/2; k=3*D0*(X-2)
divisible(theta**2-g*D0)
divisible(27*alpha**2-18*alpha+2-2*theta+Q)
divisible((9-27*alpha-k)*theta-D0)
divisible(theta*X*(X-6)/9-g)
print("four center identities checked modulo the cubic")

# Test the weight expansion with independent variables u_1,u_2,alpha,z.
u=(X,Y,-X-Y);e=sum(a*a for a in u);p=prod(u)
t=[(1+a)/3 for a in u]
assert sum((a*a-e/2)**2 for a in u)==e**2/4
for i in range(3):
    assert (1+u[i-1])**2*(1+u[i-2])**2==1-2*u[i]+3*u[i]**2-e-2*p+(u[i]**2-e/2)**2
L=sum(t[i-1]*t[i-2] for i in range(3))
R=Z**2-2*Z*L+2*(1-D)*prod(t)+Q*sum(t[i-1]**2*t[i-2]**2 for i in range(3))
expected=27*Z**2-18*Z+2*(1-D)+Q+(3*Z-(1-D))*e+(2*(1-D)-2*Q)*p+Q*e**2/12
assert 27*R==expected

# Unpolarize the 15 triangle rows as formal coefficient polynomials.
s=X+Y+Z;b=[s-X,s-Y,s-Z]
U=sum(a**2 for a in b)
A=[b[i-1]**2*b[i-2]**2 for i in range(3)]
want=[16*s**4,-8*s*s*U,U*U-4*sum(A),*(4*a for a in A),-16*s*prod(b)]
powers=[(4-j-k,j,k,0) for k in range(5) for j in range(5-k)]
for f,i in zip(want,range(7)):
    actual=P({p:F(row[i],prod(map(factorial,p))) for p,row in zip(powers,rows)})
    assert f==actual
print("weight expansion and all 105 polarization entries checked")
def reject(name,fn,*args):
    try:fn(*args)
    except AssertionError:print("rejected",name)
    else:raise ArithmeticError(name)
vertex(O//4,O//4,O//4,3*O//8,O*86//100)
reject("excessive Hesse score",vertex,O//4,O//4,O//4,3*O//8,O)
for name,piece in [('empty root',b'E\n'),('missing interval',b'1\n0 1 4\n'),('false local box',b'1\n1 0 %d\n'%O),('bad trivial bound',b'1\n2 0 %d\n'%O)]:
    reject(name,replay.cube,iter(piece.splitlines()),[0]*648,1,0,0,0,O,0)
assert not replay.wall([(-2,0,-1),(1,0,1)],1)
assert replay.wall([(-2,0,-1),(2,0,1)],1)
print("incompatible multipliers rejected and common endpoint accepted")
