# facet_cert.py NMAX MMAX : Theorem A certificate. For n = p(m+1)+d, ceil((m+1)/2) <= d <= m-1, builds the cyclic word
#   (1^c 0 1^(m-1-c) 0)^p 1^(d-1) 0,  c = floor((m-1)/2),
# and checks with a direct test (no formula) that it is a facet of D(n,m) (no m cyclically consecutive ones; every added
# vertex creates m consecutive ones) of size psi(n,m) = phi(n,m) - 1.  Prints the first cases and a summary.
import sys
def phi(n,m): return n+1-(n+1)//(m+1)-(-(-(n+1)//(m+1)))
def face(w,m):
    n=len(w); return not any(all(w[(i+j)%n] for j in range(m)) for i in range(n))
NMAX,MMAX=map(int,sys.argv[1:3]); ok=bad=0
for m in range(3,MMAX+1):
    c=(m-1)//2
    for n in range(m+1,NMAX+1):
        p,d=divmod(n,m+1)
        if not (-(-(m+1)//2)<=d<=m-1) or p<1: continue
        w=([1]*c+[0]+[1]*(m-1-c)+[0])*p+[1]*(d-1)+[0]
        assert len(w)==n
        isfacet=face(w,m) and all(not face(w[:i]+[1]+w[i+1:],m) for i in range(n) if w[i]==0)
        size=sum(w); good=isfacet and size==phi(n,m)-1
        ok+=good; bad+=not good
        if good and n>=3*(m+1)+1 and n<3*(m+1)+1+(m+1):
            print(f"m={m} n={n} d={d}: facet {''.join(map(str,w))} size {size} < phi={phi(n,m)}  (in conjectured range)")
print(f"certified facets: {ok}, failures: {bad}  (m<= {MMAX}, n <= {NMAX})")
