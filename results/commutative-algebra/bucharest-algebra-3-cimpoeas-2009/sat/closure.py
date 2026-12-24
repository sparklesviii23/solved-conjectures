# closure.py log1,log2,... [D] [N]: lower bounds T(n,d) for the best top size of an interval partition of
# P(n,d) = {S subset [n] : |S| >= d}, from
#   base: T >= d (singletons); T(n,0) = n; T(d,d) = d;
#         T(n,d) >= k(n,d) = d + floor((n-d)/(d+1)) in the tight cases n = d + q(d+1), q <= 3 (Theorem L + Theorem 3);
#         T(n,d) >= k(n,d) for every partition checked VALID in run.log (direct computation);
#         mode B only: T(n,1) >= ceil(n/2) for all n (Biro-Howard-Keller-Trotter-Young, published, not re-checked);
#   Lemma R: T(n,d) >= min(T(n-1,d), T(n-1,d-1) + 1).
# Prints, for each d, the n <= N with T(n,d) >= k(n,d) (conjecture lower bound established) and the first failure.
import sys, re
logs=sys.argv[1].split(','); D=int(sys.argv[2]) if len(sys.argv)>2 else 6; N=int(sys.argv[3]) if len(sys.argv)>3 else 40
k=lambda n,d: n if d==0 else d+(n-d)//(d+1)
direct={}
for line in (l for f in logs for l in open(f)):
    m=re.search(r'VALID n (\d+) d (\d+) k (\d+)',line)
    if m:
        n,d,kk=map(int,m.groups()); direct[(n,d)]=max(direct.get((n,d),0),kk)
for mode in ('A','B'):
    T={}
    for n in range(0,N+1):
        for d in range(0,min(n,D)+1):
            b=d
            if d==0 or d==n: b=n
            if d>=1 and (n-d)%(d+1)==0 and 1<=(n-d)//(d+1)<=3: b=max(b,k(n,d))
            b=max(b,direct.get((n,d),0))
            if mode=='B' and d==1: b=max(b,k(n,1))
            if n-1>=d and d>=1: b=max(b,min(T[(n-1,d)],T[(n-1,d-1)]+1))
            T[(n,d)]=b
    print("mode",mode,"(d = 1 assumed for all n)" if mode=='B' else "(own results only)")
    for d in range(1,D+1):
        good=[n for n in range(2*d,N+1) if T[(n,d)]>=k(n,d)]
        bad=[n for n in range(2*d,N+1) if T[(n,d)]<k(n,d)]
        Nd=2*d
        while Nd+1<=N and T[(Nd+1,d)]>=k(Nd+1,d): Nd+=1
        print(f"  d={d}: holds for all {2*d}<=n<={Nd}; also n={[x for x in good if x>Nd][:12]}; first open n={bad[0] if bad else None}")
