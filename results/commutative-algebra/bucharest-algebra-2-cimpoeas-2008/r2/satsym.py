# rotation-symmetric SAT for cyclic families; candidates filtered by allowed(F,G)
import subprocess, os, itertools
from satfam import CAD, pc, subsets_of
def rot(m,r,k): k%=r; return ((m<<k)|(m>>(r-k)))&((1<<r)-1)
def canon(m,r): return min(rot(m,r,k) for k in range(r))
def solve_sym(M,t,r,tmp,allowed,refl=False):
    M=set(M)
    def rr(m):
        return int(format(m,'0%db'%r)[::-1],2)
    def ocanon_pair(F,G):
        c=min((rot(F,r,k),rot(G,r,k)) for k in range(r))
        if refl:
            F2,G2=rr(F),rr(G)
            c=min(c,min((rot(F2,r,k),rot(G2,r,k)) for k in range(r)))
        return c
    def ocanon(X):
        c=canon(X,r)
        if refl: c=min(c,canon(rr(X),r))
        return c
    smallreps=sorted(set(ocanon(X) for X in M if pc(X)<t))
    sidx={X:i for i,X in enumerate(smallreps)}
    orbits={}
    for G in (G for G in M if pc(G)==t):
        for F in subsets_of(G):
            if pc(F)>=t or F not in M or not allowed(F,G): continue
            key=ocanon_pair(F,G)
            if key in orbits: continue
            orbits[key]=None
    orbl=list(orbits.keys())
    # for each orbit, list all its intervals; coverage counts for small reps
    cover=[dict() for _ in smallreps]
    for v,(F,G) in enumerate(orbl):
        ints=set()
        for k in range(r):
            ints.add((rot(F,r,k),rot(G,r,k)))
            if refl:
                ints.add((rot(rr(F),r,k),rot(rr(G),r,k)))
        for (F1,G1) in ints:
            for H in subsets_of(G1&~F1):
                X=F1|H
                if pc(X)<t and X in sidx:
                    cover[sidx[X]][v+1]=cover[sidx[X]].get(v+1,0)+1
    cls=[]; nv=len(orbl)
    for c in cover:
        good=[v for v,m in c.items() if m==1]
        for v,m in c.items():
            if m>1: cls.append([-v])
        if not good: return 'NOCAND'
        cls.append(good)
        n=len(good)
        if n<=6:
            for a,b in itertools.combinations(good,2): cls.append([-a,-b])
        else:
            s=list(range(nv+1,nv+n)); nv+=n-1
            cls.append([-good[0],s[0]])
            for k in range(1,n-1):
                cls+= [[-good[k],s[k]],[-s[k-1],s[k]],[-good[k],-s[k-1]]]
            cls.append([-good[n-1],-s[n-2]])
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
    return [orbl[v-1] for v in range(1,len(orbl)+1) if v in val]
