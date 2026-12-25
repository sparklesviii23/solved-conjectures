"""Direct small-range certificates, independent of the character argument."""
from math import isqrt
N=12288
largest=[1]*(N+1)
sign=[1]*(N+1)
for p in range(2,N+1):
    if largest[p]==1:
        for i in range(p,N+1,p):
            largest[i]=p
for i in range(2,N+1):
    sign[i]=-sign[i//largest[i]]
maxa=0
for n in range(163,N+1):
    witness=next((a for a in range(1,n//2+1)
        if sign[a]==sign[n-a] and 4*max(largest[a],largest[n-a])<n),None)
    assert (witness is None)==(n==163),n
    if witness is not None: maxa=max(maxa,witness)
print("163 fails. All 164..12288 pass. Largest least a",maxa)
# Arithmetic of the adjacent fraction step. Check each coprime input for sample p.
from math import gcd
for p in [4099,5003,10007]:
    assert largest[p]==p
    count=0
    for b in range(4,p//4+1):
        for a in range(1,(p-1)//b+1):
            if gcd(a,b)!=1: continue
            d=(p*pow(a,-1,b))%b
            c=(p-a*d)//b
            assert 0<d<b and 0<4*c<p and c*d<p and a*d+b*c==p
            if a*b%2 and 3*a*b>p:
                assert (c*d)%2==0 and 3*c*d<2*p
            count+=1
    print("neighbor checks",p,count)
