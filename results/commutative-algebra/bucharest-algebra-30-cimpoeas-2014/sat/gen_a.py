# Encoding A: partition of faces of size <= k of Ind(C_n) into intervals [F,G], |G| = k (Corollary 2.3 of the source).
# vars f[G,F] (F subset of G) one-hot per G; c[G,H] <-> OR_{F subset H} f[G,F]; each face H: exactly one G with c[G,H].
# Symmetry breaking (optional): interval with F = empty has G in a set of dihedral-orbit representatives.
import sys, itertools
n=int(sys.argv[1]); k=int(sys.argv[2]); sym=int(sys.argv[3]); out=sys.argv[4]
full=(1<<n)-1
def indep(x): return x & (((x<<1)|(x>>(n-1)))&full)==0
pc=lambda x: bin(x).count('1')
def rot(x,r): r%=n; return ((x<<r)|(x>>(n-r)))&full if r else x
def refl(x): return sum(1<<((n-i)%n) for i in range(n) if x>>i&1)
tops=[x for x in range(1<<n) if pc(x)==k and indep(x)]
def subs(G):
    s=G
    while True:
        yield s
        if s==0: break
        s=(s-1)&G
nv=0
def new():
    global nv; nv+=1; return nv
f={}; c={}
for G in tops:
    for F in subs(G): f[G,F]=new()
    for H in subs(G): c[G,H]=new()
cl=[]
def amo(lits):
    # sequential counter for long lists, pairwise for short
    if len(lits)<=6:
        for i in range(len(lits)):
            for j in range(i+1,len(lits)): cl.append([-lits[i],-lits[j]])
        return
    s=[new() for _ in lits[:-1]]
    for i,x in enumerate(lits):
        if i<len(lits)-1: cl.append([-x,s[i]])
        if i>0:
            cl.append([-x,-s[i-1]])
            if i<len(lits)-1: cl.append([-s[i-1],s[i]])
for G in tops:
    Fs=[f[G,F] for F in subs(G)]
    cl.append(Fs); amo(Fs)
    for H in subs(G):
        sub=[f[G,F] for F in subs(H)]
        cl.append([-c[G,H]]+sub)
        for x in sub: cl.append([-x,c[G,H]])
cover={}
for G in tops:
    for H in subs(G): cover.setdefault(H,[]).append(c[G,H])
for H,l in cover.items():
    cl.append(l); amo(l)
if sym:
    reps=set()
    for G in tops:
        orb=[rot(G,r) for r in range(n)]+[rot(refl(G),r) for r in range(n)]
        reps.add(min(orb))
    cl.append([f[G,0] for G in sorted(reps)])
with open(out,'w') as o:
    o.write(f"p cnf {nv} {len(cl)}\n")
    for x in cl: o.write(' '.join(map(str,x))+' 0\n')
with open(out+'.map','w') as o:
    for (G,F),v in f.items(): o.write(f"{v} {F} {G}\n")
print(n,k,"tops",len(tops),"faces",len(cover),"vars",nv,"clauses",len(cl),"reps" if sym else "",len(reps) if sym else "")
