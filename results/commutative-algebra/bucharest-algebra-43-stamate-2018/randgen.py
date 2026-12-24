import random, sys
e=int(sys.argv[1]); N=int(sys.argv[2]); m0=int(sys.argv[3]); m1=int(sys.argv[4]); seed=int(sys.argv[5])
random.seed(seed)
for _ in range(N):
    m=random.randint(m0,m1)
    gs=set([m]); res=set([0])
    while len(gs)<e:
        x=random.randint(m+1, 3*m)
        if x%m in res: continue
        res.add(x%m); gs.add(x)
    print(*sorted(gs))
