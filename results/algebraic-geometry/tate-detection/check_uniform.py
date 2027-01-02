"""Independent finite sanity checks for Uniform.md, not the general proof."""
from itertools import product

p = 5
N = 1 + sum((y*y-x*(x-1)*(x-2)) % p == 0 for x,y in product(range(p),repeat=2))
assert N == 8
print('F5 points including infinity:',N,'trace:',p+1-N)
# Mixed diagonal x tensor y - y tensor x. Interleaving 13|24 changes sign.
def eps(i,j):
    return j-i
words = list(product((0,1), repeat=4))
A = {(i,j,k,l): eps(i,j)*eps(k,l) for i,j,k,l in words}
B = {(i,j,k,l): -eps(i,k)*eps(j,l) for i,j,k,l in words}
def pair(a,b):
    return sum(a[w]*b[tuple(1-i for i in w)]*(-1)**sum(w) for w in words)
gram = [[pair(a,b) for b in (A,B)] for a in (A,B)]
assert gram == [[4,-2],[-2,4]]
print('Mixed Gram:',gram)
assert [d[0,1,0,1] for d in (A,B)] == [1,0]
assert [d[0,0,1,1] for d in (A,B)] == [0,-1]
print('n | ambient degree | minimum for A | lower for joint detection | upper for joint detection')
for n in range(1,6):
    q = 5**n
    f = [0,4*n,6*n,8*n]
    cost = lambda i,j: 2*5**((f[j]-f[i])//2)
    a = 18*cost(0,1)*cost(2,3)
    b = 18*cost(0,2)*cost(1,3)
    assert a == 72*q**3 and b == 72*q**5
    print(n, 1944, a, b//2, b, sep=' | ')
