"""Six icosahedral axes, arithmetic in Q(phi), phi^2=phi+1."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt

def add(x,y):return (x[0]+y[0],x[1]+y[1])
def mul(x,y):
    a,b=x;c,d=y
    return (a*c+b*d,a*d+b*c+b*d)
def dot(x,y):
    acc=(0,0)
    for a,b in zip(x,y):acc=add(acc,mul(a,b))
    return acc
def sign(x): # used only on integer multiples of phi or 1
    a,b=x
    assert a*b>=0
    return 1 if a+b>0 else -1 if a+b<0 else 0
def sqrt_bounds(x):
    S=1<<96
    n=isqrt(x.numerator*S*S//x.denominator)
    return F(n,S),F(n+1,S)
def verify():
    rays=[[(0,0),(1,0),(0,s)] for s in (1,-1)]
    rays=[y[j:]+y[:j] for y in rays for j in range(3)]
    norm=(2,1)
    for j,k in product(range(3),repeat=2):
        assert dot([u[j] for u in rays],[u[k] for u in rays])==(mul((2,0),norm) if j==k else (0,0))
    for u,v in combinations(rays,2):
        x=dot(u,v)
        assert mul((5,0),mul(x,x))==mul(norm,norm)
    signatures=[]
    for a,b,c in combinations(rays,3):
        signatures.append(sign(mul(dot(a,b),mul(dot(b,c),dot(c,a)))))
    assert signatures.count(1)==10 and signatures.count(-1)==10
    lo,hi=sqrt_bounds(F(1,5))
    # Verify the two polar scores and the basis-label comparison.
    gplus=(sqrt_bounds(1+2*lo)[0]+2*sqrt_bounds(1-hi)[0])**2/3
    plus_hi=(sqrt_bounds(1+2*hi)[1]+2*sqrt_bounds(1-lo)[1])**2/3
    minus_hi=(sqrt_bounds(1-2*lo)[1]+2*sqrt_bounds(1+hi)[1])**2/3
    assert gplus>max(minus_hi,2)
    v=(gplus-1)/2
    assert F('0.866485166302')<v<=(plus_hi-1)/2<F('0.866485166303')
    # perturbation relative to central trace, using the inverse noise at 1/3
    w=F('0.86648');v=F('0.79313')
    assert (1-v/w)/3 > (6*v-1)/140
    return "icosahedral POVM threshold between .866485166302 and .866485166303"

if __name__=="__main__":print(verify())
