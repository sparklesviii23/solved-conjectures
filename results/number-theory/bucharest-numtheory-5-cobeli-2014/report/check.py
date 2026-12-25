"""Independent Farey count and rational certificate for the cutoff."""
from collections import Counter
from math import gcd
from fractions import Fraction
phi=1
s=Fraction(0)
for j in range(2,31):
    phi+=sum(gcd(i,j)==1 for i in range(1,j))
    s+=Fraction(1,phi)
assert s<Fraction(1461,1000)
print("totient sum to 30",s,"< 1461/1000")
Qmax=160
N=Counter()
for Q in range(2,Qmax+1):
    a,b,c,d=0,1,1,Q
    pos=[]
    j=1
    while c<d:
        if d==Q:pos.append(j)
        k=(Q+b)//d
        a,b,c,d=c,d,k*c-a,k*d-b
        j+=1
    for u,v in zip(pos,pos[1:]+[j+pos[0]]):
        if v-u>=3:
            assert Q<8*(v-u-1)
            N[v-u]+=1
def C(r):
    return sum((r+2-g)*N[g] for g in range(3,r+2))-(r-1)
published=[0,3,15,41,84,153,247,367,523,721,961,1251,1588,1983,2437,2963,3548,4219,4954,5761]
assert [C(i) for i in range(1,21)]==published
print("C(1..20)",published)
