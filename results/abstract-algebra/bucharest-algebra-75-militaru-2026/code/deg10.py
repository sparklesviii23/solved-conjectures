# Replay: python3 -I deg10.py
# A5 acting on the 10 two-element subsets of {0..4}. Enumerate all A5-equivariant R: X^2->X^2,
# keep braid solutions, compute Aut(X,R) exactly by backtracking, report solutions with |Aut| = 60.
import itertools, sys
def closure(gens,n):
    G={tuple(range(n))}; fr=list(G)
    while fr:
        new=[]
        for g in fr:
            for h in gens:
                k=tuple(h[g[i]] for i in range(n))
                if k not in G: G.add(k); new.append(k)
        fr=new
    return G
def perm(n,*cycles):
    p=list(range(n))
    for c in cycles:
        for i in range(len(c)): p[c[i]]=c[(i+1)%len(c)]
    return tuple(p)
pairs=[frozenset(s) for s in itertools.combinations(range(5),2)]
idx={p:i for i,p in enumerate(pairs)}; n=10
ind=lambda g: tuple(idx[frozenset(g[i] for i in p)] for p in pairs)
A5=closure([ind(perm(5,(0,1,2))),ind(perm(5,(0,1,2,3,4)))],n)
S5=closure([ind(perm(5,(0,1,2))),ind(perm(5,(0,1,2,3,4))),ind(perm(5,(0,1)))],n)
G=A5
pts=[(x,y) for x in range(n) for y in range(n)]
seen=set(); reps=[]
for p in pts:
    if p in seen: continue
    seen|={(g[p[0]],g[p[1]]) for g in G}
    stab=[g for g in G if g[p[0]]==p[0] and g[p[1]]==p[1]]
    fix=[q for q in pts if all(g[q[0]]==q[0] and g[q[1]]==q[1] for g in stab)]
    reps.append((p,fix,stab))
tot=1
for r in reps: tot*=len(r[1])
print('orbits',len(reps),'fixed-set sizes',[len(r[1]) for r in reps],'equivariant maps',tot,flush=True)
def build(choice):
    R={}
    for (p,_,_),q in zip(reps,choice):
        for g in G: R[(g[p[0]],g[p[1]])]=(g[q[0]],g[q[1]])
    return R
def braid(R):
    for x in range(n):
        for y in range(n):
            u1,v1=R[(x,y)]
            for z in range(n):
                v2,w2=R[(v1,z)]; u3,v3=R[(u1,v2)]
                a,b=R[(y,z)]; c,d=R[(x,a)]; e,f=R[(d,b)]
                if (u3,v3,w2)!=(c,e,f): return False
    return True
def autsize(R):
    cnt=0; sig=[-1]*n; used=[False]*n
    def ok(k):
        for x in range(k+1):
            for y in range(k+1):
                if x!=k and y!=k: continue
                a,b=R[(x,y)]
                if sig[a]>=0 and sig[b]>=0:
                    if R[(sig[x],sig[y])]!=(sig[a],sig[b]): return False
                # also check images computed so far are consistent with preimage side handled at end
        return True
    def full():
        return all(R[(sig[x],sig[y])]==(sig[R[(x,y)][0]],sig[R[(x,y)][1]]) for x in range(n) for y in range(n))
    def dfs(k):
        nonlocal cnt
        if k==n:
            if full(): cnt+=1
            return
        for v in range(n):
            if not used[v]:
                sig[k]=v; used[v]=True
                if ok(k): dfs(k+1)
                used[v]=False; sig[k]=-1
    dfs(0); return cnt
found=0; nb=0; hist={}
for choice in itertools.product(*[r[1] for r in reps]):
    R=build(choice)
    if not braid(R): continue
    nb+=1
    a=autsize(R); hist[a]=hist.get(a,0)+1
    if a==60 and found<3:
        found+=1; print('Aut exactly A5:',{pairs[x].__repr__()+','+pairs[y].__repr__():R[(x,y)] for (x,y) in [reps[i][0] for i in range(len(reps))]},flush=True)
print('braid solutions',nb,'|Aut| histogram',hist)
