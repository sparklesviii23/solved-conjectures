def gray(r):
    return r ^ (r>>1)
def rank(g):
    r=0
    while g:
        r^=g
        g>>=1
    return r
def rot(g,n,j):
    return ((g<<j)|(g>>(n-j)))&((1<<n)-1)
count=0
for n in range(1,14):
    N=1<<n
    for r in range(1,N,2):
        g=gray(r)
        t=N-r
        m=N+1
        vals=[(t<<j)%m for j in range(n+1)]
        odd=lambda v:v if v&1 else m-v
        assert {odd(v) for v in vals}=={N-rank(rot(g,n,j)) for j in range(n)}
        leader=t==min(min(v,m-v) for v in vals)
        assert leader==(r==max(rank(rot(g,n,j)) for j in range(n)))
        l=min(j for j in range(1,n+1) if vals[j] in (t,m-t))
        assert l==min(j for j in range(1,n+1) if rot(g,n,j)==g)
        if leader:
            assert 3*t<=N+1
            if n%2 and n>=3 and 3*t>=N:
                assert g==N-1
        count+=1
print(f'{count} exact odd-rank vectors, rotation orbits, signed periods and cutoffs passed')
