# like satfam.solve but with a candidate filter allowed(F,G)
import subprocess, os, itertools
from satfam import CAD, pc, subsets_of
def solve2(M,t,tmp,allowed):
    M=set(M)
    small=[X for X in M if pc(X)<t]
    if not small: return []
    idx={X:i for i,X in enumerate(small)}
    cands=[]
    for G in (G for G in M if pc(G)==t):
        for F in subsets_of(G):
            if pc(F)>=t or F not in M or not allowed(F,G): continue
            mem=[]; ok=True
            for H in subsets_of(G&~F):
                X=F|H
                if X not in M: ok=False;break
                if pc(X)<t: mem.append(idx[X])
            if ok: cands.append((F,G,mem))
    cover=[[] for _ in small]
    for v,(F,G,mem) in enumerate(cands):
        for i in mem: cover[i].append(v+1)
    cls=[]; nv=len(cands)
    for c in cover:
        if not c: return 'NOCAND'
        cls.append(c)
        if len(c)<=6:
            for a,b in itertools.combinations(c,2): cls.append([-a,-b])
        else:
            s=list(range(nv+1,nv+len(c))); nv+=len(c)-1; n=len(c)
            cls.append([-c[0],s[0]])
            for k in range(1,n-1):
                cls+= [[-c[k],s[k]],[-s[k-1],s[k]],[-c[k],-s[k-1]]]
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
