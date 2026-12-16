# Replay: python3 -I q0.py   -- the relative complex Q0 of Duval-Goeckner-Klivans-Martin (Remark 3.6), as I/J
import itertools
V=[1,4,5,7,8,9]
X0f=[{1,5,8,9},{1,4,8,9},{1,4,5,8},{1,4,5,7},{4,5,7,8}]
A0f=[{4,8,9},{5,8,9},{5,7,8},{1,5,7}]
def cl(facets): return {frozenset(s) for f in facets for k in range(len(f)+1) for s in itertools.combinations(sorted(f),k)}
X0=cl(X0f); A0=cl(A0f)
Dp=X0|cl([{7,9}]); Gp=A0|cl([{7,9}])
Q=sorted(X0-A0,key=lambda s:(len(s),sorted(s)))
assert set(Q)==Dp-Gp
f=[sum(1 for F in Q if len(F)==k) for k in range(6)]
print('f-vector of Q0 by size 0..5:',f)
def minnonfaces(C):
    out=[]
    for k in range(1,7):
        for s in itertools.combinations(V,k):
            s=frozenset(s)
            if s not in C and all(s-{x} in C for x in s): out.append(sorted(s))
    return out
print('generators of I = I_Gamma\':',minnonfaces(Gp))
print('generators of J = I_Delta\':',minnonfaces(Dp))
# interval partitions of Q with all tops of size >= k
Qs=set(Q)
def part(k):
    cov=set()
    def dfs():
        rest=[F for F in Q if F not in cov]
        if not rest: return True
        F=rest[0]
        for G in Q:
            if F<=G and len(G)>=k:
                iv=[S for S in Q if F<=S<=G]
                if all(S not in cov for S in iv):
                    cov.update(iv)
                    if dfs(): return True
                    cov.difference_update(iv)
        return False
    return dfs()
print('partition with tops >= 4 exists:',part(4))
print('partition with tops >= 3 exists:',part(3))
# Singular script for depth
def mon(s): return '*'.join('x(%d)'%v for v in sorted(s))
I=','.join(mon(s) for s in minnonfaces(Gp)); J=','.join(mon(s) for s in minnonfaces(Dp))
open('depth.sing','w').write('LIB "homolog.lib";\nring r=0,(x(1..9)),dp;\nideal I=%s;\nideal J=%s;\nmodule N=modulo(I,J);\nprint("depth I/J over K[x1..x9] = "+string(depth(N)));\nquit;\n'%(I,J))
# ALGEBRA-27 (Popescu, arXiv:1406.1398, Question 1): I = (minimal faces of Q0) only (E empty)
edges=[F for F in Q if len(F)==2]
print('minimal faces (degree-2 generators f_j):',[sorted(e) for e in edges])
for i in (1,2):
    deg=2+i
    ok=all(any(frozenset().union(*c)==F for c in itertools.combinations(edges,i+1)) for F in Q if len(F)==deg)
    print('i=%d: every face of size %d is an lcm of %d generators:'%(i,deg,i+1),ok)
# Singular: depth of I3/(I3 cap J) with I3 = edge generators
I3=','.join(mon(s) for s in edges)
s='LIB "homolog.lib";\nring r=0,(x(1..9)),dp;\nideal I=%s;\nideal J=%s;\nideal J3=intersect(I,J);\nmodule N=modulo(I,J3);\nprint("depth I3/(I3 cap J) over 9 vars (3 unused) = "+string(depth(N)));\nquit;\n'%(I3,J)
open('depth27.sing','w').write(s)
