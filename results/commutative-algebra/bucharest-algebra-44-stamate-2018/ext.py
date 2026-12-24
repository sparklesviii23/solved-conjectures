# ext.py ENUMLOG : for each NG non-AS H=<n1..n4>, test whether H = L u {n_i} for L = <other three>
# (i.e. n_i in PF(L) with 2 n_i in L), and record type(L), whether n_i = F(L).
import sys, collections
def info(g):
    N=max(g)**2+sum(g); S=[False]*(N+1); S[0]=True
    for x in range(1,N+1): S[x]=any(x>=a and S[x-a] for a in g)
    F=max(x for x in range(N+1) if not S[x])
    inn=lambda x: x>=0 and (x>N or S[x])
    PF=[x for x in range(1,F+1) if not S[x] and all(inn(x+a) for a in g)]
    return inn,F,PF
c=collections.Counter(); ex={}
for line in open(sys.argv[1]):
    if not line.startswith('NG '): continue
    p=line.split(); g=list(map(int,p[1:5])); t=p[7]; B=p[9]
    res=[]
    for i in range(4):
        L=[g[j] for j in range(4) if j!=i]
        from math import gcd
        if gcd(gcd(L[0],L[1]),L[2])!=1: continue
        inn,F,PF=info(L)
        if g[i] in PF and inn(2*g[i]): res.append(('F' if g[i]==F else 'pf')+'t%d'%len(PF))
    key=(t,B,tuple(sorted(set(res))))
    c[key]+=1; ex.setdefault(key,g)
for k,v in sorted(c.items()): print(v,k,ex[k])
