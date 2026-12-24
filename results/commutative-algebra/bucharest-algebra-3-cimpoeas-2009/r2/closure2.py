# closure2.py logs D N : lower bounds for T(n,d) (best top size of an interval partition of P(n,d)) from
#   T(n,0) = n; T >= d; tight cases n = d+q(d+1) with q <= 3 (result.md Theorem 3) or 2d >= (q-1)(q-2)
#   (result_r2.md Theorem M); every case checked VALID in the given logs; Lemma R:
#   T(n,d) >= min(T(n-1,d), T(n-1,d-1)+1). Own results only (no d = 1 theorem from the literature).
# Prints, for each d <= D, the largest n0 such that T(n,d) = k(n,d) for all 2d <= n <= n0 (within N).
import sys, re
logs=sys.argv[1].split(','); D=int(sys.argv[2]); N=int(sys.argv[3])
k=lambda n,d: n if d==0 else d+(n-d)//(d+1)
direct={}
for f in logs:
    for line in open(f):
        for mm in re.finditer(r'(?<!IN)VALID n (\d+) d (\d+) k (\d+)',line):
            n,d,kk=map(int,mm.groups()); direct[(n,d)]=max(direct.get((n,d),0),kk)
T={}
for n in range(0,N+1):
    for d in range(0,min(n,D)+1):
        b=n if (d==0 or d==n) else d
        if d>=1 and (n-d)%(d+1)==0:
            q=(n-d)//(d+1)
            if q<=3 or 2*d>=(q-1)*(q-2): b=max(b,k(n,d))
        b=max(b,direct.get((n,d),0))
        if d>=1 and n-1>=d: b=max(b,min(T[(n-1,d)],T[(n-1,d-1)]+1))
        T[(n,d)]=b
print("direct certificates used:",sorted((d,n) for (n,d) in direct))
for d in range(1,D+1):
    n0=2*d
    while n0+1<=N and T[(n0+1,d)]>=k(n0+1,d): n0+=1
    qmax=(n0-d)//(d+1)
    print(f"d={d}: holds for all {2*d}<=n<={n0} (floor q <= {qmax}; 7d+5 = {7*d+5}); first open n = {n0+1 if n0<N else None}")
