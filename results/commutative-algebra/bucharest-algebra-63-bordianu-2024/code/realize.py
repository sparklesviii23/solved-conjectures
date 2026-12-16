# Realize an f-vector by the compressed (colex) complex, list minimal nonfaces = generators of I,
# recount alpha directly from the ideal, and compute hdepth(S/I), hdepth(I) (BKU formula).
import sys, itertools
from math import comb
def betas(al,d): return [sum((-1)**(k-j)*comb(d-j,k-j)*al[j] for j in range(k+1)) for k in range(d+1)]
def hd(al): return max(d for d in range(len(al)) if min(betas(al,d))>=0)
def colex_key(s): return sorted(s,reverse=True)
def realize(n,A):
    faces=set()
    for k in range(1,n+1):
        if A[k]==0: break
        sets=sorted(itertools.combinations(range(1,n+1),k), key=colex_key)[:A[k]]
        faces.update(frozenset(s) for s in sets)
    faces.add(frozenset())
    for F in faces:  # closure check
        for v in F: assert F-{v} in faces, "not a complex"
    return faces
def min_nonfaces(n,faces):
    gens=[]
    for k in range(1,n+1):
        for s in itertools.combinations(range(1,n+1),k):
            S=frozenset(s)
            if S not in faces and all(S-{v} in faces for v in S): gens.append(sorted(S))
    return gens
if __name__=="__main__":
    n=int(sys.argv[1]); A=[int(x) for x in sys.argv[2].split(',')]; A+= [0]*(n+1-len(A))
    faces=realize(n,A); gens=min_nonfaces(n,faces)
    # recount alpha from generators
    inI=lambda S: any(set(g)<=S for g in gens)
    aI=[sum(1 for s in itertools.combinations(range(1,n+1),k) if inI(set(s))) for k in range(n+1)]
    aQ=[comb(n,k)-aI[k] for k in range(n+1)]
    assert aQ==A, (aQ,A)
    print("n",n,"alpha(S/I)",aQ)
    print("generators of I:", ' '.join(''.join('x%d'%i for i in g) for g in gens))
    print("hdepth(S/I) =",hd(aQ)," hdepth(I) =",hd(aI))
