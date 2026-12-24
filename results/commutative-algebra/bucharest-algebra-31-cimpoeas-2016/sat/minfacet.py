# minfacet.py NMAX: brute-force minimum facet size of D(n,m) vs ceil(n(m-1)/(m+1)) and phi(n,m)
import sys
def phi(n,m): return n+1-(n+1)//(m+1)-(-(-(n+1)//(m+1)))
def psi(n,m): return phi(n-1,m)
N=int(sys.argv[1]); bad=0
for m in range(2,7):
    for n in range(2*m,N+1):
        full=(1<<n)-1
        rot=lambda x,r:((x<<r)|(x>>(n-r)))&full if r%n else x
        def face(x):
            a=x
            for i in range(1,m): a&=rot(x,i)
            return a==0
        mf=min(bin(x).count('1') for x in range(1<<n) if face(x) and all(not face(x|1<<v) for v in range(n) if not x>>v&1))
        pred=-(-n*(m-1)//(m+1))
        if mf!=pred: bad+=1
        d=n%(m+1)
        if mf<phi(n,m): print(f"m={m} n={n} d={d} minfacet={mf} phi={phi(n,m)} psi={psi(n,m)} -> sdepth<=minfacet<phi")
print("formula mismatches:",bad)
