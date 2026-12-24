# Encoding B (row variables): faces of Ind(C_n) of size <= k+1 partitioned into intervals [F,G], G a face, |G| in {k,k+1}.
# One variable per interval; each face covered exactly once (at-least-one clause + sequential-counter at-most-one).
# Option AVOID=v (vertex 0..n-1, or -1): no interval with |G| = k contains v   (hypothesis H(v)).
# WLOG reduction: from any partition with tops >= k, split intervals with |G| > k+1 by Prop 2.2 of the source (with k+1)
# and truncate to sizes <= k+1 (Cor 2.3); k-tops are untouched, so H(v) is preserved.
import sys
n=int(sys.argv[1]); k=int(sys.argv[2]); avoid=int(sys.argv[3]); out=sys.argv[4]
full=(1<<n)-1
indep=lambda x: x & (((x<<1)|(x>>(n-1)))&full)==0
pc=lambda x: bin(x).count('1')
def subs(G):
    s=G
    while True:
        yield s
        if s==0: break
        s=(s-1)&G
tops=[x for x in range(1<<n) if pc(x) in (k,k+1) and indep(x)]
if avoid>=0: tops=[G for G in tops if not (pc(G)==k and G>>avoid&1)]
nv=0; rows=[]; cover={}
for G in tops:
    for F in subs(G):
        if pc(G)==k+1 and pc(F)==k+1: pass
        nv+=1; rows.append((nv,F,G))
        T=G&~F
        for s in subs(T): cover.setdefault(F|s,[]).append(nv)
faces=[x for x in range(1<<n) if indep(x) and pc(x)<=k+1]
cl=[]
for H in faces:
    l=cover.get(H,[])
    cl.append(l)
    if len(l)<=5:
        for i in range(len(l)):
            for j in range(i+1,len(l)): cl.append([-l[i],-l[j]])
    else:
        s=list(range(nv+1,nv+len(l))); nv+=len(l)-1
        for i,x in enumerate(l):
            if i<len(l)-1: cl.append([-x,s[i]])
            if i>0:
                cl.append([-x,-s[i-1]])
                if i<len(l)-1: cl.append([-s[i-1],s[i]])
with open(out,'w') as o:
    o.write(f"p cnf {nv} {len(cl)}\n")
    for x in cl: o.write(' '.join(map(str,x))+' 0\n')
with open(out+'.map','w') as o:
    for v,F,G in rows: o.write(f"{v} {F} {G}\n")
print(n,k,"avoid",avoid,"tops",len(tops),"faces",len(faces),"vars",nv,"clauses",len(cl))
