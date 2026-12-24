import sys
from math import comb
def cnt(n,m,k):
    # number of k-subsets of Z_n with no m cyclically consecutive (brute via transfer is fine for n<=24)
    full=(1<<n)-1; c=0
    import itertools
    for Z in itertools.combinations(range(n),n-k):
        z=sorted(Z); gaps=[(z[(i+1)%len(z)]-z[i]-1)%n for i in range(len(z))]
        if len(z)==1: gaps=[n-1]
        if max(gaps)<=m-1: c+=1
    return c
for n,m,k in [(17,4,11),(16,4,10),(20,5,14),(19,5,13),(15,6,11),(16,6,12)]:
    t=cnt(n,m,k); print(n,m,k,'tops',t,'xvars',t*2**k)
