from itertools import product,combinations

def edges(M,i):
    n=len(M)
    return {(a,b):M[a][b] + i for a,b in combinations(range(n),2)}

def profiles(M,i,extra=0):
    n=len(M)
    B=max(map(max,M))+extra
    E=edges(M,i)
    return {p for p in product(range(B+1),repeat=n)
            if all(abs(p[a]-p[b])<=M[a][b]<=p[a]+p[b] for a,b in E)}

def close(M,i,extra=0,P=None):
    n=len(M)
    E=edges(M,i)
    P=P if P is not None else profiles(M,i,extra)
    steps=[d for d in product((0,-1,1),repeat=n) if -1 in d]
    nbr={p:[] for p in P}
    for p in P:
        forbidden=[(a,b) for (a,b),e in E.items() if p[a]+p[b]>e]
        for d in steps:
            if any(d[a]*d[b]<0 for a,b in forbidden):continue
            pp=tuple(x+y for x,y in zip(p,d))
            if pp in P:nbr[p].append(pp)
    while True:
        bad=set()
        for p in P:
            if any(p[a] and not any(pp in P and pp[a]<p[a] for pp in nbr[p]) for a in range(n)):
                bad.add(p)
        if not bad:return P,nbr
        P-=bad
        if not all(p in P for p in M):return set(),nbr

def model(s,A,B=None):
    if B is None:B=A
    return ((0,s,A,s),(s,0,s,B),(A,s,0,s),(s,B,s,0))

if __name__=='__main__':
    for s in range(3,8):
        for i in [0,1,2,3]:
            M=model(s,s+(i+2+1)//2, s+(i+2)//2)
            P,nbr=close(M,i);print(s,i,len(P), [v for v in nbr[M[0]] if v in P])
