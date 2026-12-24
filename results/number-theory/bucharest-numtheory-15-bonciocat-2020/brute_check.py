# brute_check.py: naive cross-check of dquad pair/triple/quadruple counts for small N
import sys, math, subprocess
def issq(m): return m>=0 and math.isqrt(m)**2==m
def counts(n,N):
    adj={a:set(b for b in range(a+1,N+1) if issq(a*b+n)) for a in range(1,N+1)}
    pairs=sum(len(v) for v in adj.values())
    tri=quad=0
    for a in adj:
        for b in adj[a]:
            C=sorted(adj[a]&adj[b]); tri+=len(C)
            for i,c in enumerate(C):
                for d in C[i+1:]:
                    if d in adj[c]: quad+=1
    return pairs,tri,quad
N=int(sys.argv[1])
for n in [-3,3,5,8,12,20,1,-1,4,-12,7]:
    p,t,q=counts(n,N)
    out=subprocess.run(['./dquad',str(n),str(N)],capture_output=True,text=True).stdout.split()
    cp=int(out[2].split('=')[1]); ct=int(out[-2].split('=')[1]); cq=int(out[-1].split('=')[1])
    print(n,(p,t,q),(cp,ct,cq),'OK' if (p,t,q)==(cp,ct,cq) else 'MISMATCH')
