# Combinatorial search for ALGEBRA-52 counterexamples.
# For I with linear quotients u_1..u_m, set(u_j) = variables generating (u_1..u_{j-1}):u_j, r_j=|set(u_j)|,
# q=max r_j. Top multigraded Betti degrees of I: u_j * prod set(u_j) for r_j=q (Herzog-Takayama).
# Claim holds for I iff some x_i divides all of them (restriction lemma). Candidates re-checked in Singular.
import random, sys
seed,N,n,maxdeg,sq=map(int,sys.argv[1:6]); random.seed(seed)
def divides(a,b): return all(x<=y for x,y in zip(a,b))
def colon(u,v): return tuple(max(x-y,0) for x,y in zip(u,v))
def minimal(gs):
    gs=list(set(gs)); return [g for g in gs if not any(h!=g and divides(h,g) for h in gs)]
def randmono():
    d=random.randint(1,maxdeg); e=[0]*n
    if sq:
        for i in random.sample(range(n),min(d,n)): e[i]=1
    else:
        for _ in range(d): e[random.randrange(n)]+=1
    return tuple(e)
found=0
for t in range(N):
    gens=[randmono()]; sets=[()]
    target=random.randint(3,12); tries=0
    while len(gens)<target and tries<400:
        tries+=1; v=randmono()
        if sum(v)==1 or any(divides(g,v) or divides(v,g) for g in gens): continue
        c=minimal([colon(u,v) for u in gens])
        if all(sum(x)==1 for x in c):
            gens.append(v); sets.append(tuple(x.index(1) for x in c))
    if any(sum(g)==1 for g in gens): continue
    q=max(len(s) for s in sets)
    tops=[]
    for g,s in zip(gens,sets):
        if len(s)==q:
            m=list(g)
            for l in s: m[l]+=1
            tops.append(m)
    common=[i for i in range(n) if all(m[i]>0 for m in tops)]
    if not common:
        found+=1
        if found<=5: print("CANDIDATE gens",gens,"q",q,"tops",tops,flush=True)
print("seed",seed,"done found",found)
