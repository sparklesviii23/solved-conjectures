"""Integer proof of the ten fixed-visibility direct simulations."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import combinations
from math import comb
import json
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
u=Q(163,200)
v=Q(79313,100000)
def add(x,y,z=1):return tuple(a+z*b for a,b in zip(x,y))
def scale(x,z):return tuple(z*a for a in x)
def outer(z):
    def pair(i,j):
        a,b=z[i];c,d=z[j]
        return a*c+b*d,b*c-a*d
    return tuple([pair(i,i)[0] for i in range(3)]+[k for i,j in combinations(range(3),2)for k in pair(i,j)])
def eye(x):return (x,x,x,0,0,0,0,0,0)
def unpack(d,z):
    return (d+z[0],d+z[1],d-z[0]-z[1],*z[2:])
def positive(x):
    a,b,c,d,e,f,g,h,k=x
    # upper off-diagonals are d+ie, f+ig, h+ik
    det=a*b*c-a*(h*h+k*k)-b*(f*f+g*g)-c*(d*d+e*e)+2*((d*h-e*k)*f+(d*k+e*h)*g)
    return a>0 and a*b>d*d+e*e and det>0
def norm2(x):
    return sum(k*k for k in x[:3])+2*sum(k*k for k in x[3:])
def check(o,solution):
    z=o['z'];n=len(z);L=solution['scale']
    assert L==10**11 and 7<=n<=9
    A=list(map(outer,z));S=eye(0)
    for X in A:S=add(S,X)
    assert norm2(add(S,eye(-10**18)))<(3*10**9)**2
    R=[eye(0) for _ in A]
    triples=list(combinations(range(n),3))
    assert len(solution['weights'])==len(triples)
    margin=Q(4 if n==9 else 8,10**9)
    for row,T in zip(solution['weights'],triples):
        assert len(row)==17 and all(type(x) is int for x in row)
        a=row[1:9];b=row[9:]
        for j,q in zip(T,[a,b,scale(add(a,b),-1)]):
            D=unpack(row[0],q)
            assert positive(add(D,eye(-int(margin*L))))
            R[j]=add(R[j],D)
    for X,Y in zip(A,R):
        # Common denominator 600 * 10^18
        T=add(scale(X,489),eye(37*sum(X[:3])))
        assert norm2(add(T,scale(Y,-600*(10**18//L))))<(1200*10**9)**2
    eps=Q(9,10**9)
    k=(3+Q(2*n,n-1))/comb(n-2,2)+Q(8,n*(n-2))
    assert k*eps<margin
    return len(triples)
def run():
    data=json.loads((here.parent/'qutrit-flag-leakage'/'frames.json').read_text())
    obj=json.loads((here/'strategies.json').read_text())
    assert len(data)==len(obj)==10
    d=Q(3,10**9)
    assert (1+d)**2*(1-d)>1>(1-d)**2*(1+d)
    assert (1+d)*(2*d+d*d)<Q(7,10**9)
    assert Q('.00447')*6<1-v/u
    bad=0;slots=0
    for o in data:
        s=obj[str(o['id'])]
        m=check(o,s);slots+=3*m
        print(o['id'],len(o['z']),'outcomes',m,'positive triples')
        for k,r in [(0,10**12),(1,-10**12),(8,10**12)]:
            s['weights'][0][k]+=r
            try:check(o,s)
            except AssertionError:bad+=1
            s['weights'][0][k]-=r
    assert bad==30
    print(slots,'ternary effects, visibility',u,'relative radius 0.00447 at',v)
    print(bad,'mutations rejected, PASS')
if __name__=='__main__':run()
