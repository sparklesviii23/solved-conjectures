# Local candidate checks independent of the proof in contacts.md.
from itertools import combinations
def binary(M):
    for m in range(1<<(M-1)):
        yield {i+1 for i in range(M-1) if (m>>i)&1}

def variants(M,w):
    if M==0:yield ();return
    for a in range(w,M+1):
        for v in variants(M-a,w):
            yield (a,)+v

def samples(M):
    if M<=17:yield from binary(M)
    else:
        for d in variants(M,2):
            yield {sum(d[:i]) for i in range(1,len(d))}

def energy(M,J):
    def E(x):
        U=(x**(M+1)-1)//(x-1)
        return (U+sum(x**j for j in J))*(U+sum(x**(M-j) for j in J))%(-x)**M
    return E(-3),E(-2)

def orientation(M,A):
    B={M-j for j in A}
    if A==B:return None,A
    h=min(A^B)
    return h,A if h in A else B

def clean(M,A):
    B=A|{0,M}
    return all(j+1 not in B for j in B)

def cluster(M,h,A):
    for w in range(h):
        R=2*h+w+1
        if {j for j in A if min(j,M-j)<=R}!={h}:continue
        if not any(w<abs(i-j)<=R for i,j in combinations(A-{h},2)):return True
    return False

def check(M,A,U):
    h,A=orientation(M,A)
    z,U=orientation(M,U)
    assert z==h and h is not None
    k=min(min(i,M-i) for i in A^U)
    assert h<k and 2*(k+h)<M
    if k not in A:A,U=U,A
    assert k not in U and M-k in U and M-k not in A
    e=k+h
    assert len((A-U)&{e,M-e})==1 and not (U-A)&{e,M-e}
    assert not cluster(M,h,A)
    if clean(M,A) and clean(M,U):
        e+=1
        assert 2*e<=M and (U-A)&{e,M-e}
        return 1
    return 0

def main(N=28):
    total=ties=sparse=0
    for M in range(4,N+1):
        found={}
        for A in samples(M):
            B={M-i for i in A}
            if sorted(A)>sorted(B):continue
            sig=energy(M,A)
            for U in found.get(sig,()):
                sparse+=check(M,A,U)
                ties+=1
            found.setdefault(sig,[]).append(A)
            total+=1
    print('lists, tied pairs, no adjacencies:',total,ties,sparse)

if __name__=='__main__':main()
