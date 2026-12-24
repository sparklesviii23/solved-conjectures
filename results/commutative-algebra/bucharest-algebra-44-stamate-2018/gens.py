# gens.py n1 n2 n3 n4 [perm] : minimal binomial generators of I_H from the squarefree divisor
# complexes; for each Betti-1 degree s print components and all factorizations of s
# (exponent vectors) grouped by component. perm (e.g. 2413) relabels: new var k = old perm[k].
import sys, itertools
g=list(map(int,sys.argv[1:5])); perm=sys.argv[5] if len(sys.argv)>5 else '1234'
g=[g[int(c)-1] for c in perm]
N=sum(g)*6+max(g)**2
S=[False]*(N+1); S[0]=True
for x in range(1,N+1): S[x]=any(x>=a and S[x-a] for a in g)
inn=lambda x: 0<=x<=N and S[x]
F=max(x for x in range(N+1) if not S[x])
def facts(s):
    out=[]
    for a in range(s//g[0]+1):
        for b in range((s-a*g[0])//g[1]+1):
            for c in range((s-a*g[0]-b*g[1])//g[2]+1):
                r=s-a*g[0]-b*g[1]-c*g[2]
                if r%g[3]==0: out.append((a,b,c,r//g[3]))
    return out
print('H(relabelled)=',g,'F=',F)
for s in range(1,F+sum(g)+1):
    if not inn(s): continue
    V=[i for i in range(4) if inn(s-g[i])]
    par=list(range(4))
    def fd(x):
        while par[x]!=x: x=par[x]
        return x
    for i,j in itertools.combinations(V,2):
        if inn(s-g[i]-g[j]): par[fd(i)]=fd(j)
    comps={}
    for i in V: comps.setdefault(fd(i),[]).append(i)
    if len(comps)<2: continue
    fs=facts(s); grp={}
    for u in fs:
        sup=[i for i in range(4) if u[i]>0]; grp.setdefault(fd(sup[0]),[]).append(u)
    print(s, ' | '.join(''.join(str(i+1) for i in c)+':'+str(grp[r]) for r,c in comps.items()))
