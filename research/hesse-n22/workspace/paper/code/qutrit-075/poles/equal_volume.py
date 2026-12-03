"""Integer Bernstein replay of the archived equal-trace volume inequality."""
from fractions import Fraction as Q
from itertools import combinations, product
from collections import Counter
from math import comb, lcm

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def add(*terms):
    out=Counter()
    for p in terms:out.update(p)
    return dict(out)

def scale(p,a):return {k:v*a for k,v in p.items()}

def times(p,q):
    out=Counter()
    for i,v in p.items():
        for j,w in q.items():out[tuple(a+b for a,b in zip(i,j))]+=v*w
    return dict(out)

def multiply(ps,dim):
    p={(0,)*dim:1}
    for z in ps:p=times(p,z)
    return p

def elementary(ps,k,dim):
    return add(*(multiply(sub,dim) for sub in combinations(ps,k)))

def spectral_minorant(d,a,b,k,c):
    # Coefficients in units of one million. Sort the singular values and
    # normalize the largest to 1. The others are products of successive ratios.
    dim=d-1
    X=[{tuple(int(j>=i) for j in range(dim)):1} for i in range(d)]
    X2=[times(x,x) for x in X]
    R=add(*X2); S=add(*X)
    D=multiply(X2,dim)
    coeff=add(scale(times(D,add(scale(times(S,S),10**6),scale(R,-a))),d**d),
              scale(multiply([elementary(X2,d-1,dim),R,R],dim),-b*d**(d-1)),
              scale(multiply([elementary(X2,d-2,dim),R,R,R],dim),-k*d**(d-2)),
              scale(multiply([R]*(d+1),dim),c))
    # Monomial to tensor Bernstein. Use the same positive denominator
    # for every control and round subsequent de Casteljau splits downward.
    deg=2*(d+1);base=deg+1;tensor=list(product(range(base),repeat=dim))
    den=lcm(*(comb(deg,i) for i in range(base)))
    assert all(max(key)<=deg for key in coeff)
    controls=[coeff.get(key,0) for key in tensor]
    paths=[]
    for j in range(dim):
        stride=base**(dim-1-j)
        lines=[[start+h*stride for h in range(base)] for start,key in enumerate(tensor) if key[j]==0]
        paths.append(lines)
        for line in lines:
            row=[controls[i] for i in line]
            for h,i in enumerate(line):
                controls[i]=sum(row[l]*comb(h,l)*(den//comb(deg,l)) for l in range(h+1))
    stack=[(controls,0)];accepted=0
    while stack:
        net,depth=stack.pop()
        if min(net)>=0:
            accepted+=1
            continue
        assert depth<65 and max(net)>0,(d,depth)
        left=[0]*len(net);right=left.copy()
        for line in paths[depth%dim]:
            row=[net[i] for i in line]
            for i,j in zip(line,reversed(line)):
                left[i],right[j]=row[0],row[-1]
                row=[(a+b)//2 for a,b in zip(row,row[1:])]
        stack.extend(((left,depth+1),(right,depth+1)))
    return accepted


def verify_equal_trace_volume():
    coefficients = (2787600, 51600, 0, 194700)
    leaves = spectral_minorant(3, *coefficients)
    a, b, k, c = [Q(x, 10**6) for x in coefficients]
    assert k == 0 and c*Q(17, 18) > 2*b
    score = a + 7*b - Q(28, 9)*c
    visibility = (score - 1) / 2
    assert visibility == Q(11573, 15000)
    print(f"Equal-trace ordinary volume: {visibility} isotropic, {leaves} Bernstein leaves.")
