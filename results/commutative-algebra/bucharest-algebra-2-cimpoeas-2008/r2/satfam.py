# generic: partition family M (set of bitmasks) into intervals [F,G] contained in M with |G|>=t.
# truncated model: sets of size>=t may be singletons; intervals have |G|==t exactly.
import subprocess, os, sys, itertools
CAD=os.path.expanduser('cadical')
pc=lambda m: bin(m).count('1')
def subsets_of(m):
    s=m
    while True:
        yield s
        if s==0: break
        s=(s-1)&m
def solve(M,t,tmp,extra_clauses=None):
    M=set(M)
    small=[X for X in M if pc(X)<t]
    if not small: return []
    idx={X:i for i,X in enumerate(small)}
    cands=[]  # (F,G)
    tops=[G for G in M if pc(G)==t]
    for G in tops:
        for F in subsets_of(G):
            if pc(F)>=t or F not in M: continue
            ok=True; mem=[]
            for H in subsets_of(G&~F):
                X=F|H
                if X not in M: ok=False;break
                if pc(X)<t: mem.append(idx[X])
            if ok: cands.append((F,G,mem))
    cover=[[] for _ in small]
    for v,(F,G,mem) in enumerate(cands):
        for i in mem: cover[i].append(v+1)
    cls=[]
    for c in cover:
        if not c: return None
        cls.append(c)
        # at most one: pairwise (could be large) -> use sequential counter if big
        if len(c)<=6:
            for a,b in itertools.combinations(c,2): cls.append([-a,-b])
        else:
            pass
    nv=len(cands)
    # sequential AMO for big
    for c in cover:
        if len(c)>6:
            s=[]
            for k in range(len(c)-1):
                nv+=1; s.append(nv)
            n=len(c)
            cls.append([-c[0],s[0]])
            for k in range(1,n-1):
                cls.append([-c[k],s[k]]); cls.append([-s[k-1],s[k]]); cls.append([-c[k],-s[k-1]])
            cls.append([-c[n-1],-s[n-2]])
    with open(tmp,'w') as f:
        f.write('p cnf %d %d\n'%(nv,len(cls)))
        for c in cls: f.write(' '.join(map(str,c))+' 0\n')
    p=subprocess.run([CAD,'-q',tmp],capture_output=True,text=True)
    os.remove(tmp)
    if 'UNSATISFIABLE' in p.stdout: return None
    val=set()
    for line in p.stdout.split('\n'):
        if line.startswith('v'):
            for x in line.split()[1:]:
                x=int(x)
                if x>0: val.add(x)
    return [(cands[v-1][0],cands[v-1][1]) for v in range(1,len(cands)+1) if v in val]
