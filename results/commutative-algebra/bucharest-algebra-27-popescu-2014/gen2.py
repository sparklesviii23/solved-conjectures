import itertools, random, sys
random.seed(int(sys.argv[1])); T=int(sys.argv[2])
cases=[]
out=['LIB "homolog.lib";']
for t in range(T):
    n=random.randint(4,8); d=random.choice([1,2,3]); i=random.choice([1,2,3])
    allm=[frozenset(c) for c in itertools.combinations(range(n),d)]
    r=random.randint(i+1,min(len(allm),6))
    if r<i+1: continue
    fs=random.sample(allm,r)
    def inI(m): return any(f<=m for f in fs)
    lcms=set()
    for S in itertools.combinations(fs,i+1):
        u=frozenset().union(*S)
        if len(u)==d+i: lcms.add(u)
    Jg=[frozenset(c) for c in itertools.combinations(range(n),d+i) if inI(frozenset(c)) and frozenset(c) not in lcms]
    # optional extra generators of degree >= d+1 inside I
    extra=[frozenset(c) for k in range(d+1,n+1) for c in itertools.combinations(range(n),k) if inI(frozenset(c))]
    Jg+= random.sample(extra,min(len(extra),random.randint(0,3)))
    # J must be proper subideal of I generated in degree >= d+1: ok; skip if I == J
    mon=lambda m:'*'.join(f'x({v+1})' for v in sorted(m))
    Is=','.join(mon(f) for f in fs); Js=','.join(mon(m) for m in Jg) if Jg else '0'
    out.append(f'ring r=0,(x(1..{n})),dp; ideal I={Is}; ideal J={Js}; J=J+0; if (size(reduce(I,std(J)))>0) {{ module M=modulo(I,J); int dp=depth(M); print("DEPTH "+string(dp)+" bound {d+i}"); if (dp>{d+i}) {{ print("COUNTEREXAMPLE n={n} d={d} i={i} I=({Is}) J=({Js}) depth="+string(dp)); }} }} kill r;')
out.append('print("done"); quit;')
print('\n'.join(out))
