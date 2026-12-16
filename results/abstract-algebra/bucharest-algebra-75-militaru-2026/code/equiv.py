# For a permutation group G on X={0..n-1}: enumerate all G-equivariant maps R: X^2 -> X^2,
# and report for each whether (a) R satisfies the braid equation, (b) Aut(X,R) = G exactly.
# Aut(X,R) is computed by brute force over Sym(X) (n <= 8).
import itertools, sys
def closure(gens,n):
    G={tuple(range(n))}; frontier=list(G)
    while frontier:
        new=[]
        for g in frontier:
            for h in gens:
                k=tuple(h[g[i]] for i in range(n))
                if k not in G: G.add(k); new.append(k)
        frontier=new
    return G
def analyse(name,gens,n,full_aut=True,limit=10**6):
    G=closure(gens,n)
    pts=[(x,y) for x in range(n) for y in range(n)]
    seen=set(); reps=[]
    for p in pts:
        if p in seen: continue
        orb={(g[p[0]],g[p[1]]) for g in G}; seen|=orb
        stab=[g for g in G if g[p[0]]==p[0] and g[p[1]]==p[1]]
        fix=[q for q in pts if all(g[q[0]]==q[0] and g[q[1]]==q[1] for g in stab)]
        reps.append((p,fix))
    total=1
    for _,f in reps: total*=len(f)
    print(f'{name}: |G|={len(G)} n={n} orbits on X^2={len(reps)} equivariant maps={total}')
    if total>limit: print('  too many, skipped'); return
    perms=list(itertools.permutations(range(n)))
    nb=0; exact=0; minaut=None
    for choice in itertools.product(*[f for _,f in reps]):
        R={}
        for (p,_),q in zip(reps,choice):
            for g in G: R[(g[p[0]],g[p[1]])]=(g[q[0]],g[q[1]])
        # braid check
        ok=True
        for x in range(n):
            for y in range(n):
                a,b=R[(x,y)]
                for z in range(n):
                    # R12 R23 R12 (x,y,z)
                    u1,v1=R[(x,y)]; v2,w2=R[(v1,z)]; u3,v3=R[(u1,v2)]; L=(u3,v3,w2)
                    v1b,w1b=R[(y,z)]; u2b,v2b=R[(x,v1b)]; v3b,w3b=R[(v2b,w1b)]; Rr=(u2b,v3b,w3b)
                    if L!=Rr: ok=False; break
                if not ok: break
            if not ok: break
        if not ok: continue
        nb+=1
        if full_aut:
            aut=sum(1 for s in perms if all(R[(s[x],s[y])]==(s[R[(x,y)][0]],s[R[(x,y)][1]]) for x in range(n) for y in range(n)))
            if aut==len(G): exact+=1
            minaut=aut if minaut is None else min(minaut,aut)
    print(f'  braid solutions among them: {nb}; with Aut exactly of order |G|: {exact}; min |Aut| = {minaut}')
c=lambda *cyc,n=0: None
def perm(n,*cycles):
    p=list(range(n))
    for cyc in cycles:
        for i in range(len(cyc)): p[cyc[i]]=cyc[(i+1)%len(cyc)]
    return tuple(p)
which=sys.argv[1] if len(sys.argv)>1 else 'all'
A4=[perm(4,(0,1,2)),perm(4,(1,2,3))]
analyse('A4 natural',A4,4)
A5=lambda n:[perm(n,(0,1,2)),perm(n,(0,1,2,3,4))]
analyse('A5 natural',A5(5),5)
analyse('A5 natural + 1 fixed',A5(6),6)
# PSL(2,5) on projective line {0..4, inf=5}: x->x+1, x->2x, x->-1/x
def mob(f):
    p=[]
    for x in range(6): p.append(f(x))
    return tuple(p)
inv=[0,1,3,2,4]
t=mob(lambda x: 5 if x==5 else (x+1)%5)
m=mob(lambda x: 5 if x==5 else (4*x)%5)   # x->4x = x * square (4=2^2)
s=mob(lambda x: 0 if x==5 else (5 if x==0 else (-inv[x])%5))
analyse('PSL(2,5) on 6 points',[t,m,s],6)
analyse('A5 natural + 2 fixed',A5(7),7,full_aut=False)
s7=tuple(list(s)+[6]); t7=tuple(list(t)+[6]); m7=tuple(list(m)+[6])
analyse('PSL(2,5) on 6 points + 1 fixed',[t7,m7,s7],7,full_aut=False)
