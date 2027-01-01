"""Exact arithmetic in the two forbidden-intersection proofs. Standard library."""
from itertools import combinations
from math import comb
from bisect import bisect_right

if not __debug__: raise RuntimeError('Run without -O')
levels=[[x for x in range(512) if x.bit_count()==k] for k in range(10)]
for r,ks,target in [(2,[0,1,6,7,8,9],140),(3,[0,1,2,3],130)]:
    F=[x for k in ks for x in levels[k]]
    assert len(F)==target
    assert all((x&y).bit_count()!=r for x,y in combinations(F,2))
    print('Construction r =',r,'members',target)

def C(a,b):
    return comb(a,b) if 0<=b<=a else 0
def eig(i,j):
    return sum((-1)**(j-t)*C(j,t)*C(4-t,i-t)*C(5-j+t,4-i-j+t)
               for t in range(j+1))

e=[[eig(i,j) for j in range(5)] for i in range(3)]
for i,row in enumerate(e): print('A',i,'eigenvalues',*row)
assert e[2][0]==60 and min(e[2])==-8 and 126*8//68==14
assert [42-14*e[0][j]+7*e[1][j]-252*(j==0) for j in range(5)]==[0,0,0,105,0]
banned={x:{y for y in range(512) if y.bit_count()>=6 and (x&y).bit_count()==2}
        for k in range(2,6) for x in levels[k]}
for k,b in enumerate((64,66,36,10),2):
    assert all(len(banned[x])==b for x in levels[k])
assert min(len(banned[x]|banned[y]) for x,y in combinations(levels[2],2))==86
assert max(len(banned[x]&banned[y]) for x,y in combinations(levels[5],2))==4
assert 86>36+12+14+21 and 64>1+12+14+21 and 66>12+14+21 and 36>14+21
assert all(100>10+4*(m-1) for m in range(1,22))
print('All four exclusion counts and both overlap estimates verified.')

# Triple shadows of colex initial segments, checked directly and by recursion.
def size(k,m):
    if not m: return 0
    if k==3: return m
    a=max(i for i in range(k,10) if C(i,k)<=m)
    # The residual sets have the new maximum point. Their shadow uses pairs.
    return C(a,3)+pairs(k-1,m-C(a,k))
def pairs(k,m):
    if not m: return 0
    a=max(i for i in range(k,10) if C(i,k)<=m)
    t=m-C(a,k)
    return C(a,2)+(min(i for i in range(k-1,10) if C(i,k-1)>=t) if t else 0)
def shadows(k):
    seen=set()
    s=[0]
    for x in levels[k]:  # Increasing bit masks give colex order.
        seen.update(y for y in levels[3] if x&y==y)
        s.append(len(seen))
        assert s[-1]==size(k,len(s)-1)
    return s
shadow={k:shadows(k) for k in range(5,10)}
for caps in [(21,14,19,16,5,1),(0,14,28,26,9,1),(0,0,28,36,9,1)]:
    def limits(u):
        return [min(caps[0],u//4)]+[min(caps[k-4],bisect_right(shadow[k],u)-1)
                                    for k in range(5,10)]
    equal=[]
    for u in range(1,85):
        upper=limits(u)
        assert sum(upper)<=u
        if sum(upper)==u: equal.append((u,upper))
    assert equal==([(56,[14,14,19,8,1,0])] if caps[0] else [])
    j=84
    row=[]
    while j>0:
        t=sum(limits(j))
        row.append((j,t))
        j=t-1
    print(caps,'endpoints',row)
# Equality at u=56 with an eight-set requires every seven-subset of it.
for x in levels[8]:
    for y in levels[4]:
        if x&y==y:
            assert any(z&x==z and (y&z).bit_count()==3 for z in levels[7])
print('The only positive-shadow equality case is impossible.')
