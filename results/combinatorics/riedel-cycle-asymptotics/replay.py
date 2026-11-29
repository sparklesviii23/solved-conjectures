from itertools import permutations
from collections import Counter
from fractions import Fraction as Q
from math import factorial, isqrt

# Independent exact cycle census vs. generating-function products.
def cycles(p):
    covered=set()
    lengths=[]
    for x in range(len(p)):
        if x not in covered:
            n=0
            while x not in covered:
                covered.add(x)
                n+=1
                x=p[x]
            lengths.append(n)
    return lengths

def generating(n):
    d={(0,0):Q(1)}
    rows={}
    for m in range(1,(isqrt(1+8*n)-1)//2+1):
        res=Counter()
        for (s,c),w in d.items():
            for j in range(1,1+(n-s)//m):
                res[s+j*m,c+j]+=w/Q(m**j*factorial(j))
        d=res
        for (s,c),w in d.items():
            if s==n:
                rows[m,c]=w*factorial(n)
    return rows

for n in range(1,9):
    direct=Counter()
    for p in permutations(range(n)):
        l=cycles(p)
        if set(l)==set(range(1,max(l)+1)):
            direct[max(l),len(l)]+=1
    assert direct==generating(n)

N=20
P=[Q(1)]+[Q(0)]*N
for j in range(1,N+1):
    for i in range(N,j-1,-1):
        P[i]+=P[i-j]/j
Z=[Q(1)]
for n in range(1,N+1):
    Z.append(sum(j*P[j]*Z[n-j] for j in range(1,n+1))/n)
assert [Z[n]*factorial(n) for n in range(11)]==[
    1,1,2,9,44,270,2064,17682,171296,1867968,22470840]
print("Exact replay passed: all restricted permutations up to n=8 and published nested counts through n=10.")
