from math import comb, factorial, prod
from fractions import Fraction as Q


def multiply(a,b):
    out = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return out


def gaussian(p):
    return sum(c*prod(range(1,i,2)) for i,c in enumerate(p) if i%2 == 0)


H = [[1],[0,1]]
for k in range(1,25):
    a = [0]+H[k]
    for i,c in enumerate(H[k-1]):
        a[i] -= k*c
    H.append(a)
for k,p in enumerate(H):
    for j,q in enumerate(H):
        assert gaussian(multiply(p,q)) == (factorial(j) if j==k else 0)
    square = multiply(p,p)
    assert gaussian(multiply(square,square)) <= prod(range(1,4*k,2))
    for t in (Q(-1),Q(-1,3),Q(0),Q(2,5),Q(1)):
        translated = [sum(p[j]*comb(j,i)*t**(j-i) for j in range(i,k+1))
                      for i in range(k+1)]
        assert gaussian(translated)==t**k
        assert gaussian(multiply(translated,translated))-t**(2*k)>=factorial(k) or k==0
print("Orthogonality, fourth moments and translated moments through degree 25 passed.")
